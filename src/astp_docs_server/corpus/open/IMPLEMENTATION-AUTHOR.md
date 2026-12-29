# ASTP — Author, Erasure and Ledger Implementation Guide

**Version:** 1.0.0
**Status:** Stable — follows SPEC 8.0.0
**Authors:** Scorched Earth Labs
**Date:** 2026-12-29
**Applies To:** [`SPEC.md`](./SPEC.md) 8.0.0 — §4.6, §4.9–§4.11, §5.2–§5.8, §12.5–§12.9, §21 Part V
**Companions:** [CONFORMANCE-AUTHOR.md](CONFORMANCE-AUTHOR.md), [CONFORMANCE-LEDGER.md](CONFORMANCE-LEDGER.md), [CONFORMANCE-LAYER3.md](CONFORMANCE-LAYER3.md), [`vectors/8.0.0/`](./vectors/8.0.0/), [IMPLEMENTATION-PHASE3.md](IMPLEMENTATION-PHASE3.md) (signatures), [IMPLEMENTATION-CONTEXT.md](IMPLEMENTATION-CONTEXT.md) (context entries)

---

## 1. What this guide is for

It tells an implementer who already conforms to 7.x what to build for 8.0.0, and in what order. Nothing here is normative.

The one sentence to carry: **the record commits to a person without containing them.** The seal holds commitments. The name and the salt that opens the commitment are stored beside the record, and destroying them moves no sealed value.

## 2. Before you start

- **Give people opaque identifiers.** Every layer names a person by an identifier that reveals nothing by itself (§4.10.3). Keep the link from identifier to person outside the record. Do this first: a name written into a hash before the change stays there.
- **Have a place for salts** that is separate from content, that can destroy a value for good, and that fails loudly when it cannot be reached. Backups are part of it: a salt that survives in a backup has not been destroyed.
- **Python users need `cryptography` 48 or later,** for ML-DSA.

## 3. The reference package surface

| Need | Where |
|---|---|
| Author commitments, descriptors, evidence, the leaf and the seal | `astp.core.seal_v4` |
| Codicil chain, adoption record, tombstone version 2 | `astp.core.codicil_v1` |
| Author assignment and erasure, as whole operations | `astp.core.erasure_v2` |
| Ledger entries, recovery decisions, what an entry shows | `astp.core.ledger_v2` |
| Human gates | `astp.core.hitl_v3` |
| Signature schemes, witnesses, renewal | `astp.protocol.signatures`, `astp.protocol.witness_v3`, `astp.core.signature_renewal` |
| Layer 3 nodes, shape conclusions, time conclusions | `astp.core.layer3_v4`, `layer3_shape`, `layer3_timing` |
| The store contracts, and in-memory versions of them | `astp.adapters.base_v8`, `astp.adapters.memory_v8` |
| Export and third-party verification of a version 4 seal | `astp.core.proof_of_record` |

**Your adapter decides.** A store that implements both `StructuralStore` and `RecordStoreV8` is on 8.0.0, and the branch, merge and context operations then write version 4 spine states with their labels, and ledger entries with the hashes §12.6 names. A store that implements only `StructuralStore` gets exactly the records it got before. `InMemoryStoreV8` implements both.

`RecordStoreV8` is the authoritative structural store and `Vault` holds content and salts. Each store method is atomic and safe to repeat. The guarantees of §4.9 rest on that, so an adapter that splits one of them into two writes loses them.

## 4. Writing a Segment

1. Store the content.
2. Get the author's commitment. The first call in an Episode draws the salt; later calls reuse it.
3. Compute `content_hash` without the author (§4.3.1), and the descriptor and evidence hashes if the runtime has something to declare.
4. Commit. The store refuses if the author was erased since step 2.

```python
from astp.core.erasure_v2 import author_commitment, commit_segment
from astp.core.seal_v4 import ReasonerComponent, compute_descriptor_hash_v1, CORE_COMPONENT_TYPES
from astp.adapters.base_v8 import SegmentRow

vault.put(content_ref, content)
commitment, salt_id = author_commitment(store, vault, episode_id, "agent-7")
descriptor = [ReasonerComponent(component_type=t, capture_state="declared_incomplete") for t in CORE_COMPONENT_TYPES]
committed = commit_segment(store, vault, SegmentRow(
    node_id=node_id, episode_id=episode_id, schema_version="8.0.0", sequence_index=0, content_hash=content_hash,
    authored_by="agent-7", author_commitment=commitment, author_salt_id=salt_id,
    descriptor_hash=compute_descriptor_hash_v1("agent", descriptor)), refs=[content_ref])
```

**Declare only what the runtime knows.** `declared_incomplete` says "there is one and I could not capture it". `absent` says "there is none". A model name read from configuration is weaker than one the provider returned, and `strength` is where that is said (§4.10.4). A declaration is evidence of what was claimed, not proof of which model ran.

## 5. Episodes that were open before the change

On an Episode's first write under 8.0.0, call `assign_older_authors` once. It gives every older Segment a salted commitment and records that it did so. Their `hash_version` and `leaf_hash` do not change; the version 3 leaf is computed at seal.

It raises `NoStoredAuthor` if any older Segment has no stored author. That Episode is on version 3. `astp.core.seal_version.episode_seal_version(store, episode_id, fix=True)` decides which version an Episode is on, and the shared operations call it before their first write. The answer is stored and never changes. An Episode on version 3 takes structure and no further Segment; one on version 1 takes neither, nor a context entry (§5.8.2). Copy its `reasons` to `seal_version_reasons` on the `CrystallizationDelta` at the seal. Sealed Episodes are left alone.

## 6. Sealing

`compute_episode_seal_v4` takes stored fields and no author names. Three things differ from version 3:

- Leaves are `hash_version` 3.
- The exclusion set is over the **leaf hashes** of ephemeral Segments, so pass the Segments and not their content hashes.
- Concluded gates raised under 8.0.0 are manifest members through `hitl_v3.gate_member_hash`, which refuses a gate whose text does not match its commitment.

Stamp the crystallization record from the result, never from a module constant.

## 7. Erasure

`erase_author` and `erase_content` start an erasure and run it as far as it will go. Repeat the call with the same `job_id` until it returns `done`.

The order is fixed: the intent is ledgered and the target stops being served, in one write; then salts are destroyed, then content; then stored copies are cleared; then the tombstone is written. Salts go first because a short text can be guessed while its salt survives.

- **`pending` is not an error.** An Episode that is sealing takes neither a Segment nor a codicil, so the tombstone waits. A started erasure only goes forward.
- **Do not catch an unreachable vault.** Not reached is not the same as destroyed.
- **Report the reach.** `author_erasure_reach` says whether a Segment's hash is still open to guessing. Tell the person who asked, together with the limits in §4.9.6.
- **Erase the link from identifier to person as well.** The protocol cannot see it.

`erase_author` takes the witness records of nodes the author wrote. Store each result as `author_check`, clear those marked `self` with `clear_self_witness`, and store any later one as `not_possible`.

After erasure an integrity check still passes. The author check reads "erased", never "failed" (G-43).

## 8. Codicils

Each codicil names the hash of the one before it. Append with a compare-and-set on the current head; on a conflict, read the head and try again. If the Episode has codicils from before 8.0.0, the first chained codicil is an adoption record that lists them.

A chain shows that nothing was removed from the middle. Only an anchored head shows that nothing was removed from the end, so anchor heads on a log outside your control, and check **every** receipt rather than the latest (`check_anchored_heads`).

## 9. The ledger

Write the intent before the first store write, with the hashes §12.6 names. Then:

- a write that was refused is `NOT_PERFORMED`, never `COMPLETE`;
- a write whose result is unknown is `FAILED`, and recovery decides once the window has passed;
- a writer sends nothing after `may_write_store` says no. That is before the window closes, by the store's request timeout and the clock difference, because a request already sent can still land;
- a `reason` is a documented code, never an exception message, which may hold content.

`recovery_action` and `is_recovery_candidate` make the §12.7 decisions. Entries from before 8.0.0 need `is_older_recovery_candidate`; the other test would select completed ones. If the coordinator loses entries, record a gap that starts at `coordinator_loss_gap_start`, not at the time of the loss.

## 10. Human gates

Raise with `raise_gate` and conclude with `resolve_gate`. Each text gets its own salt. Sign `context_hash` when the gate is raised and `resolution_hash` when it is concluded, with at least one post-quantum signature on each phase that is signed. A gate raised before 8.0.0 keeps its version 2 hashes, even if it is resolved later. Erase from one with `erase_older_gate_field`, which stores the hash of that phase before clearing the field, and take its member hash from `older_gate_member`.

The text can be erased once the gate is concluded. The decision, its time and its signatures stay.

## 11. Layer 3

Write nodes at `schema_version` `4.0.0`. Moving to it is required. Recording the shape is not: declare `shape_capture` `NOT_RECORDED` until your runner writes every fork, outcome and merge. A false `RECORDED` is worse than an honest `NOT_RECORDED`.

- Commit content with `commit_content` and a fresh salt for each field. For a nested field pass its path, such as `conditions[0].value`. Never let two `ref`s share stored bytes. A retry's `input_state` reuses the first attempt's salt, which is what lets a reader see that the input was the same.
- Write a fork together with all of its first branches, **before** any of them runs. A branch written afterwards is still kept, and is reported as retroactive.
- Leave a time NULL if you did not observe it. Never fill one in from another.
- Use `SEQUENTIAL` only where the later step really had to wait.
- A branch that splits declares a goal of its own beneath it (`parent_branch_id`), even for a single approach.
- Erase with `LAYER3_ERASURE_STARTED` first and `LAYER3_CONTENT_ERASED` last. `unfinished_erasure` says what is left.
- Close a workflow with `unrecorded_calls`. Write 0 only if every call has a step, and NULL if you do not know.
- When a call fails, record the step with its cause. If nobody captured the cause, say so in `failure_reason`.

## 12. Cutover order

1. Opaque identifiers for people, and the vault for salts.
2. The new stores' fields, nullable, beside the old ones.
3. Readers and verifiers for version 4, before any writer. Keep every older version; nothing sealed is migrated.
4. Writers: Segments, gates, codicils, the ledger and Layer 3.
5. Sealing under version 4.
6. Erasure, tested against a sealed copy: the root must not move.
7. Post-quantum witness keys, before the first version 4 seal that has a witness threshold. Without them the threshold cannot be met (G-11).

---

*ASTP Implementation Guide is maintained by Scorched Earth Labs.*
