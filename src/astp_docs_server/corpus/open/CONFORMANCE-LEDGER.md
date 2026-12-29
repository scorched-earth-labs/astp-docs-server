# ASTP — Write Intent Ledger Conformance Test Vectors

**Version:** 1.0.0
**Status:** Stable — follows SPEC 8.0.0
**Authors:** Scorched Earth Labs
**Date:** 2026-12-29
**Applies To:** SPEC.md 8.0.0 — §12.2, §12.4.2, §12.5–§12.9, G-37–G-39
**Companions:** [CONFORMANCE-AUTHOR.md](CONFORMANCE-AUTHOR.md) (ER-003 and ER-004, the ledger of an erasure).

---

## 1. Overview

A ledger entry is evidence about an attempt to write. These vectors test that it says what happened, including when the write did not happen or nobody knows. The entry has no hash, so they are behavioural: each states a stored situation and the one correct reading or action. The reference implementation is `astp/core/ledger_v2.py`, tested in `tests/unit/core/test_ledger_v2.py`. A conforming implementation MUST pass every vector marked **REQUIRED**.

`W` is the provisional window.

---

## 2. Vectors

**WL-001** — Entry Consistency
- **Class:** REQUIRED
- **Spec Reference:** §12.5
- **Expected Output:** `completed_at` is set with `COMPLETE` and with nothing else. `concluded_at` is set with `COMPLETE` and `NOT_PERFORMED` and with nothing else. `FAILED` and `NOT_PERFORMED` have a `reason`, which is a documented code. `subject_id` is NULL only for a namespaced extension. `unresolved` is true only with `FAILED`. `group_id` and `group_size` are set together.
- **Failure Condition:** An entry that breaks one of these is written; an exception message, a person's name or content is stored in an entry.

**WL-002** — Hashes Are the Ones the Register Names
- **Class:** REQUIRED
- **Spec Reference:** §12.6
- **Expected Output:** For each operation, `pre_state_hash` and `post_state_hash` hold the hash the §12.6 table names, computed before the first store write, or NULL where it says NULL. Stop the writer after the intent: the hash is already there. Where the hash covers `sequence_index`, the index is the next one at that moment, and the store refuses the write if it no longer is. A fork of three alternatives writes three entries with one `group_id` and a `group_size` of 3.
- **Failure Condition:** A hash filled in after the write; an identifier or any other value stored in either field; a NULL where the table names a hash.

**WL-003** — Recovery Candidates
- **Class:** REQUIRED
- **Spec Reference:** §12.7 rules 4, 6 and 7
- **Expected Output:** A Tier 1 `PENDING` entry older than `W` is a candidate, as is a `FAILED` one older than `W` and not `unresolved`, and a `REPLAYING` one whose `recovery_started_at` is older than `W`. Nothing else is: not an entry inside `W`, a concluded entry, a running recovery, an `unresolved` entry, or a Tier 2 entry. For an entry from before 8.0.0 the test is a NULL `completed_at` (§12.9), so a completed one is not selected, and such an entry is concluded without passing through `REPLAYING`.
- **Failure Condition:** Any other selection.

**WL-004** — One Winner
- **Class:** REQUIRED
- **Spec Reference:** §12.7 rule 8
- **Inputs:** Two recoveries read one stalled entry. A recovery is superseded and then tries to conclude.
- **Expected Output:** One claims the entry and the other stops. The superseded recovery cannot change the status.
- **Failure Condition:** Both proceed; a change succeeds on the status alone, without comparing `recovery_started_at`.

**WL-005** — The Deadline
- **Class:** REQUIRED
- **Spec Reference:** §12.7 rule 9
- **Expected Output:** Let `L` be `W` less the store request timeout and the clock difference. A writer sends no store write later than `L` after `initiated_at`, and a recovery none later than `L` after its own `recovery_started_at`. The store does not apply a request after its timeout.
- **Failure Condition:** A write lands after a recovery was allowed to start; a timeout that ends only the client's wait; a conformance claim that does not state all three values.

**WL-006** — What Recovery Does
- **Class:** REQUIRED
- **Spec Reference:** §12.7
- **Expected Output:**

  | Structural store | Action |
  |---|---|
  | Record present, hash equal | Finish the other stores, `COMPLETE` |
  | Record present, hash equal, subject erased since | `FAILED`, unresolved; nothing is indexed |
  | Record present, hash different | `FAILED`, unresolved; the record is not touched |
  | Absent, the exact record can be reproduced | Write it through the normal checks; refused by a check is `NOT_PERFORMED` |
  | Absent, it cannot | `NOT_PERFORMED` |
  | A `CONTENT_ERASE` whose tombstone is absent and whose fields are stored | Resume the erasure (§4.9.2). `COMPLETE` once the tombstone is in the record; back to `PENDING`, with its `recovery_started_at`, while its carrier must wait |
  | A `CONTENT_ERASE` whose fields are lost | `FAILED`, unresolved |

  A seal whose stored `intent_id` is another entry's is `NOT_PERFORMED`.

- **Failure Condition:** A `CONTENT_ERASE` concluded as `NOT_PERFORMED`, or no longer retried while its fields are stored; content left behind by a write concluded as `NOT_PERFORMED`, or destroyed while another open entry may still name it; two seal entries for one seal both concluded `COMPLETE`; a record replayed after its subject was erased; a different record overwritten or replayed; a record with another hash written in its place.

**WL-007** — Where There Is No Hash
- **Class:** REQUIRED
- **Spec Reference:** §12.7
- **Inputs:** `EPISODE_CLOSE` on an Episode still `ACTIVE`; two stalled `EPISODE_CLOSE` entries on an Episode that is `CLOSED`; a consultation with its node and two of three exchanges.
- **Expected Output:** The first close did not land. Of the two, the one whose `intent_id` the Episode stores is `COMPLETE` and the other `NOT_PERFORMED`. The consultation landed in part. The recovery that finds this either appends exactly the missing records and concludes `COMPLETE`, or concludes `FAILED`, `unresolved`, with a `reason` that says so. Without its node, only the second is open.
- **Failure Condition:** The Episode's existence taken as proof that it was closed; a part-written consultation concluded either way or written again from the start.

**WL-008** — What an Entry Shows
- **Class:** REQUIRED for a verifier that reads the ledger
- **Spec Reference:** §12.4.2, §12.8, §12.9
- **Expected Output:** the §12.4.2 conclusion table. A missing entry inside a gap, or from before the implementation conformed, shows nothing. For a `FORK_RESOLVE` a missing entry shows only that it did not finish. An `unresolved` entry stays unknown for good. An unknown status reads as "outcome unknown". A record present under the hash of a `NOT_PERFORMED` entry, with no other entry to account for it, is a violation.
- **Failure Condition:** "It did not happen" concluded for a time a gap record covers; an entry without `schema_version` compared with a protocol hash.

**WL-009** — A Lost Coordinator Leaves a Gap
- **Class:** REQUIRED
- **Spec Reference:** §12.8
- **Expected Output:** The gap starts no later than the start of the last completed persistence scan, minus `W`, minus the clock difference. While `ended_at` is NULL it covers everything since then.
- **Failure Condition:** The gap starts at the time of the loss or of the last scan, which leaves out entries that scan left behind.

**WL-010** — Not Performed Is Not Complete
- **Class:** REQUIRED
- **Spec Reference:** §12.7 rules 1 and 2, G-37
- **Inputs:** A writer declares an intent, the store refuses the write, and the writer returns without an error. A second writer loses its connection and cannot tell whether the write landed.
- **Expected Output:** `NOT_PERFORMED` for the first, `FAILED` for the second.
- **Failure Condition:** `COMPLETE` for either; `NOT_PERFORMED` for the second.

---

## 3. Requirement Matrix

| Requirement | Vectors |
|---|---|
| G-37, intent and outcome | WL-001, WL-010; ER-004 |
| G-38, Tier 2 | WL-003 |
| G-39, coverage | WL-008, WL-009 |
| §12.6 state hashes | WL-002, WL-006 |
| §12.7 recovery | WL-003 – WL-007 |

---

*ASTP Conformance Test Vectors are maintained by Scorched Earth Labs.*
