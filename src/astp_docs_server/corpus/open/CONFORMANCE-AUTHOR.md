# ASTP — Author, Seal, Codicil and Erasure Conformance Test Vectors

**Version:** 1.0.0
**Status:** Stable — follows SPEC 8.0.0
**Authors:** Scorched Earth Labs
**Date:** 2026-12-29
**Applies To:** SPEC.md 8.0.0 — §4.3.1, §4.9 Erasure, §4.10 Author and Reasoner, §4.11 Codicil Chain, §5.2 `hash_version` 3, §5.2.2–§5.2.3, §5.7 `EXCLUSION:v3:`, §5.8 `spine_algorithm_version` 4, §9.2 Segment excerpt, §9.3, G-1, G-42, G-43
**Companions:** [CONFORMANCE-CONTEXT.md](CONFORMANCE-CONTEXT.md) (context entries), [CONFORMANCE-REPRODUCIBILITY.md](CONFORMANCE-REPRODUCIBILITY.md) (`spine_algorithm_version` 0–2), [CONFORMANCE-TRUST.md](CONFORMANCE-TRUST.md) (signatures, human gates and their renewal), [CONFORMANCE-LAYER3.md](CONFORMANCE-LAYER3.md) (erasable Layer 3 content), [CONFORMANCE-LEDGER.md](CONFORMANCE-LEDGER.md) (the ledger entries an erasure writes).

---

## 1. Overview

These vectors test what 8.0.0 adds to a sealed Episode: who wrote each Segment, what its runtime declared about the reasoner behind it, and that a person can still be erased without moving a sealed value.

Every expected value is in [`vectors/8.0.0/author-seal-codicil.json`](./vectors/8.0.0/author-seal-codicil.json), written by `vectors/8.0.0/generate.py` and never edited by hand. `tests/conformance/test_draft_8_0_0_vectors.py` reproduces each one twice: with the reference package, and with a second implementation that imports nothing from `astp`. A conforming implementation MUST pass every vector marked **REQUIRED**. The format follows [CONFORMANCE-TRUST.md §1](CONFORMANCE-TRUST.md).

**Fixture.** The Episode of the 5.0.0 and 6.0.0 vectors (`550e8400-e29b-41d4-a716-446655440000`), with its five Signals, seven structural members and seven context entries. It has eight non-ephemeral Segments, some written before 8.0.0 and one a `reasoner_statement`, and two ephemeral ones. Salts and identifiers are fixed so that the values can be reproduced. In use they MUST be random.

| Author | Form | `salt_id` | `author_commitment` |
|---|---|---|---|
| `human` | salted | `554bc01278347ef3a32729b1287f3ac6624ea24c72a0bb3cd968864990b0ed7d` | `39b6bed03218e176d055c721193fd97a8310a918db3e7cbe80cae3a7b76a047f` |
| `agent` | salted | `779159a9bd055dffa14597e6502db4fc268d5dd302a833eaf7c24ac43c40a912` | `b80b564ed9fc659b714c7b91db7740f2c54be870e11ee9dab8390ace1cfdf300` |
| `system` | plain | NULL | `bfb7bbfa0ed6b97fdb3b9e8a08e9883a0dbe0b56e9934418f328a213a7a84cbc` |
| `eraser` | salted | `bad1c5b71d781f7809c3bb8f0102e8855d6d324fa65930cd5cedb7aa23c56d20` | `d6c3d4775a8c9736a2c0b84c1ffe9d0351ebbf165bf87dcf362d68cc51b4038e` |

---

## 2. Author and Reasoner (§4.10)

**AR-001** — Author Commitment and Salt Identifier
- **Class:** REQUIRED
- **Spec Reference:** §4.10.1, §4.10.2
- **Description:** The plain and salted author commitments and the salt identifier, over the `authored_by` and `salt_hex` values in the vector file.
- **Expected Output:** the table in §1.
- **Note:** An agent with older Segments in an Episode stays salted there, so one author never has both forms in one Episode (§5.2.3).
- **Failure Condition:** Any other value; `author_kind` committed in place of `authored_by`; a salt that is not 32 bytes accepted; one author given two salts in one Episode while neither is erased; one salt used for two authors, two Episodes or a component.

**AR-002** — A Person Is Never Committed Plain
- **Class:** REQUIRED
- **Spec Reference:** §4.10.2 rule 2
- **Description:** A leaf with a NULL `author_salt_id` MUST name a descriptor whose `author_kind` is `agent` or `system`.
- **Expected Output:** With NULL `author_salt_id`: a NULL `descriptor_hash` is refused, a `human` descriptor is refused, and an `agent` or `system` descriptor is accepted.
- **Failure Condition:** A plain author commitment accepted where nothing shows that the author is not a person.

**AR-003** — Reasoner Descriptor
- **Class:** REQUIRED
- **Spec Reference:** §4.10.4
- **Description:** The component entry hashes and the descriptor hash, for a hosted agent (weights unknown), a local agent (weights digested), a human and a system.
- **Expected Output:**
  ```
  hosted_agent: 239133083538042a7e4c54e117aacffc02617f7257fed308e63c8747c9c7c7ca
  local_agent:  bd49b03868f982377a9c4661c0a5568917d35dfe3360a0c58c7fce6e96bb0a84
  human:        109a9159914ce3aada0c6a06b99e07b3a2981204ea08fe0ce9f919620963dc6a
  system:       53c8f7caf2dd8c2ee3a7789710e2b927490add8da9e0b025af05f6f8f121b72f
  ```
- **Failure Condition:** Any other value; a hash that depends on the order in which components were supplied; an `agent` descriptor without all six core types, a duplicate type, or a `human` or `system` descriptor with a component accepted; `captured` accepted with no commitment; a commitment accepted on an `absent` or `declared_incomplete` component.

**AR-004** — Execution Evidence
- **Class:** REQUIRED for implementations that record evidence. Any other writes a NULL `evidence_hash`, and as a verifier reports another writer's evidence as presented, not verified.
- **Spec Reference:** §4.10.5
- **Expected Output:** `evidence_hash` `7cbc89e1e75d56f119b124567c91ff8956d59830d6e26510a7d2519f7373fac4` for the entry in the vector file.
- **Failure Condition:** Any other value; an empty list hashed; a type with no namespace accepted; evidence reported as "verified", or raising a component's `strength`.

**AR-005** — Reading a Change
- **Class:** REQUIRED for a verifier that reports reasoner changes
- **Spec Reference:** §4.10.7
- **Description:** Two descriptors by one author are compared component by component, by the first row of the §4.10.7 table that applies.
- **Expected Output:** each row of that table gives its stated report.
- **Failure Condition:** Commitments under different salts or digest schemes reported as a change; `declared_incomplete` read as `absent`; a change of `strength` alone reported as a change of the component.

**AR-006** — Reasoner Statement
- **Class:** REQUIRED for implementations that write or read statements
- **Spec Reference:** §4.10.6
- **Expected Output:** `content_hash` `e7fb4ab206653bda85e2c7bd58ecb3f7c505fb646a497968a22912ff40a41bbb` for the statement in the vector file.
- **Failure Condition:** Any other value; a statement accepted whose range is reversed, leaves the Episode or, for a statement carried by a Segment, does not come before it; a statement that changes how an existing descriptor is read.

**AR-007** — Content Does Not Name Its Author
- **Class:** REQUIRED
- **Spec Reference:** §4.3.1
- **Description:** The `content_hash` of a Segment written under 8.0.0 is recomputed with no author input. For the reference form `segment/2`, the value is in [`vectors/8.0.0/signatures.json`](./vectors/8.0.0/signatures.json), under `segment_payload`.
- **Expected Output:** `6786193cc1c4f76ef366d23b41caec07305d89d4ad1def6940c4d9d083d7002c`
- **Failure Condition:** Two Segments that differ only in author have different `content_hash` values; `content_hash_form` enters a preimage.

---

## 3. Leaf and Seal (§5.2, §5.7, §5.8)

**SV-001** — `hash_version` 3 Leaf
- **Class:** REQUIRED
- **Spec Reference:** §5.2
- **Description:** The version 2 fields, then `author_commitment`, `author_salt_id`, `descriptor_hash` and `evidence_hash`.
- **Expected Output:** segment 0: `b34db9b44d7d5dc89120d23a555a0e9d98d46079a7c70847123f5af3f028bfda`. The vector file has all ten.
- **Failure Condition:** Any other value; a leaf that does not change when any of the ten fields does; a leaf computed from a stored version 2 leaf hash.

**SV-002** — Segments Written Before 8.0.0
- **Class:** REQUIRED
- **Spec Reference:** §5.2.3
- **Description:** On an Episode's first write under 8.0.0, every older Segment gets a salted author commitment, one salt for each author, in one operation.
- **Verification Protocol:** Assign twice and from two writers at once. Assign an Episode in which one Segment has no stored author. Assign a sealed Episode.
- **Expected Output:** One assignment succeeds and its values stand. Each node keeps its own `hash_version` and `leaf_hash`; the version 3 leaf is the seal's. The missing author fails the whole assignment, puts the Episode on version 3 and is reported. The write that triggered it proceeds unless it is a Segment (SV-004). The sealed Episode is refused.
- **Failure Condition:** A partial assignment; a second set of values; a leaf computed before the values are stored; an `AUTHOR_COMMITMENT_ASSIGNED` record that names a person.

**SV-003** — Seal Version 4
- **Class:** REQUIRED
- **Spec Reference:** §5.6, §5.7, §5.8
- **Expected Output:**
  ```
  spine_root:               43ef3bc9c983b8236698efb80e20fc9e895d4a2aca285ae72cf19f552babd8e0
  signal_manifest_hash:     70dbc8e8f2e87b63e49187979b14ad56ba11219b42be132015c23dcad36acb43   (as in vectors/5.0.0)
  structural_manifest_hash: 0a4b777227b87ee0d6c8efd5b2e9a5fc05c02e61d677f2460f868ab06779b537   (as in vectors/5.0.0)
  exclusion_hash (v3):      3112e55f96859106d64628c88fb0fb03e3abf15cbc2323879f0e61c40caa82c1
  context_manifest_hash:    94e7681209cb0315427622aee9b22abf832e5e35ba653cf7e692faa413e75df7   (as in vectors/6.0.0)
  episode_root_hash:        bcc8ca0f3c3b0a8705ae894402fdddcf49e40540e7a072dd38e579f516a6c41e
  identifiers:              spine_algorithm_version 4, ordering_version 2, hash_version 3
  ```
- **Failure Condition:** Any other value; two ephemeral Segments with equal content collapsing into one member of the exclusion set; a changed author, descriptor or evidence hash that leaves the root unchanged; a seal that reads `authored_by`; a seal with no `capture_posture`.

**SV-004** — Which Version an Episode Seals Under
- **Class:** REQUIRED
- **Spec Reference:** §5.8.2, G-40
- **Inputs:** `seal_versions.cases` in the vector file, one for each row and one where two rows apply; `seal_versions.checks`, eight seals made under 8.0.0.
- **Verification Protocol:** For each case, make the Episode's first write under 8.0.0, then try to commit a Segment that has an author commitment. Remove the cause and try again.
- **Expected Output:** Each case gives its `seal_version` and its `reasons`, every one that applies. The Segment is accepted only where `takes_a_new_segment` is true, and removing the cause changes nothing. Each check gives its `report`. A seal under version 1 uses `ordering_version` 2. Of two first writes that race, both follow what the first stored, and a first write that is refused fixes the version too. An ephemeral Segment with no stored author also gives version 3. An Episode on version 1 refuses a new context entry, merge or gate. An open gate in an Episode on version 1 can still be concluded.
- **Failure Condition:** The row decided at the seal and not at the write; an Episode sealed under an earlier version for any other reason or with none recorded; only one of two reasons recorded; a Segment written under 8.0.0 with no author commitment accepted, or used as the reason for version 3; an Episode re-sealed.

**SV-005** — Segment Excerpt
- **Class:** REQUIRED for implementations that export one
- **Spec Reference:** §9.2
- **Description:** One Segment's leaf fields, its descriptor and one inclusion proof give the spine root, and that with the other root fields gives the Episode's known `episode_root_hash`. No other Segment is disclosed.
- **Failure Condition:** The excerpt verifies after any leaf field is changed; a spine root carried in the excerpt is accepted without checking it against the Episode root; it is presented as showing who the author is when neither the identifier nor the salt was disclosed.

**SV-006** — Structure Written Under 8.0.0
- **Class:** REQUIRED for implementations that write branches or gates
- **Spec Reference:** §4.6, §5.7.1
- **Description:** The Episode of SV-003 with two more members: a BranchPoint whose snapshot is the version 4 live root through segment 4, and a gate that timed out with no signature.
- **Expected Output:**
  ```
  live spine root (version 4): 685dcbcc1ce3ae82de09906ee2acdd468b69fa2c2f71d76d0910a3ec04207dd5
  branch point member:         59856194e819d587c2617b158852284e0dbb4e72ade52a029cdbbd419513c6a8
  gate member (HITL_NODE:v3):  861ce647ae5422b4d35f91f6065f4682fc6e95bf45749f40549b10d329293e1c
  structural_manifest_hash:    4e5e7d62b5edd40bf8f365365bbc05ce904ae103cd82687e9ce4fac349724825
  episode_root_hash:           e76abfee9e58cba22a610eacb8ef691dde90cc4019c0ed3e9b23e80899f48e29
  ```
- **Failure Condition:** Any other value; a snapshot computed over version 2 leaves and labelled 4; a gate that timed out or was not signed left out of the manifest.

---

## 4. Codicil Chain (§4.11)

**CDL-001** — Codicil Hash and Chain
- **Class:** REQUIRED
- **Spec Reference:** §4.11.1, §4.11.2
- **Expected Output:**
  ```
  adoption record_hash:    b80f71fd441a5f4451ee9163e13b242c1a57a4cf985b0fa4e7e14f463c3ed766
  codicil 1 (adoption):    87efa2af968b2a42bef7d406f02d0f07a02e7cb05a527ee37a8a6139bcac7e7d
  codicil 2 (erasure_tombstone): 9617875920e28e84cbee3e3aa26f241219b99b9f12cd7f5bd289b02eea16bf5b
  codicil 3 (reasoner_statement): 3c906ea7ff035f72d22dffc65a5abd4c4f12b9954bc1024152e77b1077662247
  codicil 4 (text): 71ebfecf2c5215947ac64b75cbe66ad8dcb2c1ca7c5e0fbd47f2754f274fdbe6
  ```
- **Failure Condition:** Any other value; `author` or `content` in the preimage.

**CDL-002** — A Broken Chain Is Reported Where It Breaks
- **Class:** REQUIRED
- **Spec Reference:** §4.11.2, §4.11.3
- **Inputs:** the chain with one codicil removed from the middle, two exchanged, one altered, a second codicil at sequence 1, and a second adoption record.
- **Expected Output:** Each fails, and the first failing sequence is reported. Two codicils at sequence 1 are reported as a fork, and neither is chosen. A `content` that no longer matches its `content_hash` is reported by a check of its own, because `content` is outside the preimage.
- **Failure Condition:** Any of the five verifies.

**CDL-003** — The End of the Chain
- **Class:** REQUIRED for a verifier. An implementation that does not anchor still never reports a chain as complete.
- **Spec Reference:** §4.11.4
- **Inputs:** the chain with its last codicil removed, with and without a receipt for the removed head; a codicil replaced before a newer anchored head; a receipt that matches nothing, on a log that cannot authenticate its submitters.
- **Expected Output:** With no receipt, the shortened chain verifies and is reported as unanchored after the last match. With one, the receipt that matches no codicil is a failure. The replacement is found. On the unauthenticated log the result is "unexplained receipt", not proof of removal.
- **Failure Condition:** Only the latest receipt is checked; receipts are read from the store instead of the log; a shortened chain with no receipt is reported as complete.

**CDL-004** — Appending
- **Class:** REQUIRED
- **Spec Reference:** §4.11.2, G-1
- **Description:** An append succeeds in `CLOSED`, `SEALED` and `ARCHIVED` only, and only against the current head. A repeat with the same `codicil_id` and content changes nothing.
- **Failure Condition:** Two codicils with one sequence number; a repeat with the same `codicil_id` and different content accepted; an append while the Episode is sealing; a writer that cannot read the head and appends anyway.

---

## 5. Erasure (§4.9)

**ER-001** — Tombstone Version 2
- **Class:** REQUIRED
- **Spec Reference:** §4.9.3
- **Expected Output:**
  ```
  author:                     856167485b5b33b1eb43dc916d100a4914c939b0505139847b2efdef60dfc4da
  author, sealed before 8.0.0: 444351aaed25e49d7a5afdbfa9b9301a1237c7f1897d8aca61b60cce3f79348d
  context_entry:              4db8bc1dac442868d6997cefc983bac525cffcbb9290d0dea892f2af13a047d3
  component:                  2cfce08a8248e8f02c5862dfdb35260c593b22c0e5a6ac0e74d1ddcd8fe0dfe7
  segment_content:            0e7ed5bd513bd19415fcbd75c4323c4016368f9846688392d9ebd84f529f9bbf
  ```
  `author, sealed before 8.0.0` also applies to an Episode on seal version 1 or 3. The `gate_text` form is in [CONFORMANCE-TRUST.md](CONFORMANCE-TRUST.md) HG-003.
- **Failure Condition:** Any other value; a tombstone whose `erased_by_salt_id` is the salt it says was destroyed; an eraser named in the preimage.

**ER-002** — No Sealed Value Moves
- **Class:** REQUIRED
- **Spec Reference:** §4.9.2, §9.3, G-43
- **Description:** Erase the `human` author of the sealed fixture. Rebuild the seal from stored fields.
- **Expected Output:** Every leaf hash and every value of SV-003 is unchanged. What was achieved is reported for each Segment, as ER-007 says. G-12's author check reads what the erasure recorded (SS-004), and a self-witness record is cleared.
- **Failure Condition:** Any hash moves; the erasure is reported as an integrity failure.

**ER-003** — An Interrupted Erasure Is Finished
- **Class:** REQUIRED
- **Spec Reference:** §4.9.2 items 1, 3 and 4
- **Verification Protocol:** Stop the operation after each write in turn, then repeat it with the same identifier. Do so in an open and in a sealed Episode, and with the Episode sealed between the two runs.
- **Expected Output:** Each time, the repeat finishes: the salt and content are gone, no stored copy remains, and there is exactly one tombstone. Until then the erasure is reported as in progress.
- **Failure Condition:** The stored job or a ledger entry still holds the erased name afterwards; a second tombstone; an erasure undone; one reported as done with a step outstanding; a tombstone written while an earlier step is not finished; a store that could not be reached treated as having destroyed its copy.

**ER-004** — Intent First
- **Class:** REQUIRED
- **Spec Reference:** §4.9.2 item 1, §12.6
- **Description:** The `CONTENT_ERASE` entry exists before anything is destroyed, and the stored copies stop being served in the same write.
- **Failure Condition:** Anything destroyed with no entry declared; the erased name served after the start; a `CONTENT_ERASE` entry concluded as `NOT_PERFORMED` after a salt or content was destroyed.

**ER-005** — Nothing Escapes the List
- **Class:** REQUIRED
- **Spec Reference:** §4.9.2 items 1 and 2
- **Inputs:** the author commits a Segment while the erasure is being prepared, and one after it has started under the old salt; the same with a codicil; the author erases themself.
- **Expected Output:** The write during preparation makes the start fail, to be tried again. The write under the retired salt is refused, and content already stored for it is destroyed. The author's own tombstone is written under a new salt.
- **Failure Condition:** A record that names a retired salt is committed; content is left behind by a refused Segment; the tombstone reveals that the eraser is the erased author.

**ER-006** — Carrier
- **Class:** REQUIRED
- **Spec Reference:** §4.9.2
- **Expected Output:** A non-ephemeral `erasure_tombstone` Segment while G-1 allows Segments, and a codicil in `CLOSED`, `SEALED` or `ARCHIVED`. In every other state, and in an open Episode on seal version 1 or 3, the erasure starts and destroys at once, and only its tombstone waits. The carrier is chosen when the tombstone is appended, because an Episode can go back from `CRYSTALLIZATION_PENDING` to `ACTIVE`.
- **Failure Condition:** An ephemeral or branch tombstone counted as a witness; an erasure refused outright because of the state or the seal version of its Episode.

**ER-007** — What Was Achieved
- **Class:** REQUIRED
- **Spec Reference:** §4.9.2 items 7 and 8, §4.9.6
- **Expected Output:** A Segment that never had an author salt, or whose `content_hash` may contain its author, is reported as "name removed, hash still open to guessing". The limits of §4.9.6 that apply to the Episode are reported with the erasure.
- **Failure Condition:** Such a Segment reported as erased; `content_hash_form` taken at its word while the content is still there to recompute the hash from.

**ER-008** — An Unwitnessed Erasure Is Reported
- **Class:** REQUIRED
- **Spec Reference:** §4.11.4 item 1, G-43
- **Description:** Three mismatches: a Segment or entry marked `tombstoned` that no tombstone names; a tombstone naming a Segment whose salt still exists; a missing salt with no mark, no tombstone and no ledger entry.
- **Expected Output:** in turn, an unwitnessed erasure; an incomplete erasure; unexplained, and not erased.
- **Failure Condition:** It passes silently, or is reported as an integrity failure of the seal.

---

## 6. People Are Named by Identifier (§4.10.3)

A verifier cannot tell an opaque identifier from a name, so no vector tests this rule. An implementation documents how it assigns identifiers to people, and where the link from identifier to person is kept, in its conformance claim ([`PROTOCOL-CONFORMANCE.md`](./PROTOCOL-CONFORMANCE.md) §5.2).

---

## 7. Requirement Matrix

| Requirement | Vectors |
|---|---|
| §4.10 author and reasoner | AR-001 – AR-007 |
| §5.2, §5.7, §5.8 leaf and seal | SV-001 – SV-006 |
| §4.11 codicil chain | CDL-001 – CDL-004 |
| §4.9 erasure, G-43 | ER-001 – ER-008; context entries also CM-006 |
| G-1, codicils and frozen states | CDL-004, ER-006 |
| G-40, which version seals | SV-004 |

---

*ASTP Conformance Test Vectors are maintained by Scorched Earth Labs.*
