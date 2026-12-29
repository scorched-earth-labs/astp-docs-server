# Ratification — SPEC.md 8.0.0 (Whole Document), PROTOCOL-CONFORMANCE.md 1.2.0, PATENTS.md 1.2.0

**Episode of Record:** 26626abd-8932-4a29-b60b-281bcb99be57
**Ratified by:** the maintainers, with the Clotho faculty.
**Status:** Ratified as an Episode of Record. The governing text is Segment 1; the maintainers' ratification is Segment 4. §1 to §5 are the governing text, with the two corrections marked in them. The record table (§6) is written after the seal and is filled from it.
**Date:** 2026-12-29
**Authority:** GOVERNANCE.md — a MAJOR release is ratified in an Episode of Record, and an Episode of Record may ratify `SPEC.md` as a whole document. Each version of a self-versioned companion document (`PROTOCOL-CONFORMANCE.md`, `PATENTS.md`) is ratified in an Episode of Record.

---

## 1. What is ratified

Three texts, each by content digest. None of the three files is edited after the seal, header included, so for each the ratified digest and the published digest are one value.

| Document | SHA3-256 (ratified = published) | git blob | Size |
|---|---|---|---|
| `SPEC.md` 8.0.0, as a whole document | `a6189aefc27e1800be808ca11f302920f6c73c088abde8c5194dd6835cc396af` | `88683998ee5567af6a5521b7eb0c9bc8ac76ab8b` | 366,760 bytes |
| `PROTOCOL-CONFORMANCE.md` 1.2.0 | `c510a6245a5ec0d1e145d4fa49464476245f592515fee256de66ecca9b2918b5` | `c1f0f4efad5fc5c63aca26cb1481391f4d5b11cc` | 31,175 bytes |
| `PATENTS.md` 1.2.0 | `5eaaf8cd7ca436c59c89b824ac8a27350e410492df90d369273ccf06ddc32f82` | `58b9c76e86751995731687da2749c7a70d70e14d` | 16,020 bytes |

Both companions pin the `SPEC.md` digest above: `PROTOCOL-CONFORMANCE.md` in §7.3, `PATENTS.md` in §4.1. For 8.0.0 the ratified digest, the published digest and the digest `PATENTS.md` §4.1 pledges against are one value.

**Cited, not separately ratified:** the reference vectors and the conformance documents that 8.0.0 adds or changes.

| File | SHA3-256 |
|---|---|
| `vectors/8.0.0/author-seal-codicil.json` | `5c17ff4f6983e5b8ad847e2e2a4dc5bcfcaa6b19ae3474f06faadf3969a7d41e` |
| `vectors/8.0.0/layer3.json` | `18e7e3a1b23145c1c445a4df7d6bfd7f3f23c44206c474aed435f0f29b214464` |
| `vectors/8.0.0/signatures.json` | `b155f0f3aa10c506c7c124a5a504183c983504c7900530f60c8618ef424ccb47` |
| `CONFORMANCE-AUTHOR.md` | `ddf6a3bb49037e04ce1bb9b50969ba9072d64fcac1b352393fe3332fc1f49162` |
| `CONFORMANCE-LEDGER.md` | `0f27219378195923e1574d9b5a8edf010dfd58afbc06b33f5b3b4aa22c93ca9f` |
| `CONFORMANCE-LAYER3.md` | `7a78d7bed0d2f3af1a4b656b4a8fa2a2ea4e0e2e73cdecfc9c64942377894342` |
| `CONFORMANCE-TRUST.md` | `da5012f34fb292a31462bcce8aa367b03ec83369d4f07643aec87cea6d5678ec` |
| `CONFORMANCE-CONTEXT.md` | `9337d6e2e01a7025b3a72303b8ff06db3a610e292ed2b20e62bcbfb241335af3` |
| `CONFORMANCE-REPRODUCIBILITY.md` | `46038ca8f89a7b88291d458b840e2dd86c0bfaa06081b475f54079da08744a13` |

**Retained:** `docs/history/SPEC-v7.md` is 7.0.1 byte for byte (SHA3-256 `36509ae730ed7581a3525d70fcdbae082847a0e75f835b2867dae7cc3becaedf`).

---

## 2. The accounting

Last whole-document ratification of `SPEC.md`: **7.0.0**, Episode of Record `a2aa7ef2-8775-4ad7-964e-9678f712796b`. The changes since:

- **7.0.1**, commit `a37409a` (#108), 2026-12-11. A PATCH: §21 names no implementation. No requirement changed. It was released by pull request, as `GOVERNANCE.md` provides, and is not separately ratified.
- **8.0.0**, branch `spec/next-major`: seventeen commits, `b08e5c6` to `851d04b`, and one, `1913fda`, that applies the ratification edits (§4). `1913fda` holds the ratified bytes.

The companions' last ratified texts are `PROTOCOL-CONFORMANCE.md` 1.1.0 and `PATENTS.md` 1.1.0, both in Episode `a2aa7ef2`.

---

## 3. Rulings

1. **Change class: MAJOR.** 8.0.0 changes hash preimages: Segment leaves (`hash_version` 3) and the seal (`spine_algorithm_version` 4).
2. **No retroactive effect.** Each change is a new versioned construction. Every earlier construction is retained as the definition of its own version, and nothing sealed under one changes.
3. **Companion classes.** `PROTOCOL-CONFORMANCE.md` 1.2.0 and `PATENTS.md` 1.2.0 are MINOR: each adds coverage of a new Specification Version. 1.1.0 of `PROTOCOL-CONFORMANCE.md` remains the conformance definition for 7.0.0, and 1.0.1 for 6.0.2. `PATENTS.md` keeps every earlier statement.
4. **The patent pledge covers 8.0.0.** The 8.0.0 row in `PATENTS.md` §4.1 extends the pledge to the whole of 8.0.0. The maintainer approved that row on 2026-12-29. The wording of `PROTOCOL-CONFORMANCE.md` §8 and `PATENTS.md` §4.1 as revised here was not reviewed by counsel.
5. **7.0.1** was correctly classed as a PATCH.

---

## 4. What the faculty reviewed

8.0.0 was deliberated and reviewed in design Episode `18839395-c21c-4168-9af7-ad57be578e9c`. Clotho's recommendation is in Segments 542 and 544: nothing is open that must change before the Episode of Record, and 8.0.0 is recommended for ratification at `851d04b` plus the ratification edits.

**What Clotho checked:** seven packets of extracted text at `0d54971`, read in full; the answers to them at `4638083`, judged from quoted sentences; one further packet at `4638083`, read in full; and the last corrections at `851d04b`, as quoted. The review read packets and quoted sentences, not the repository.

**What Clotho did not check** (Segments 542 and 544):

- The commits: whether the packets are faithful to the repository, and whether `851d04b` changes text only.
- The tests and vector checks. Clotho ran nothing and recomputed no hash or digest.
- The vector files themselves, and the reference code.
- Several findings closed on report, not on the text. Segment 542 lists them; Segment 544 closes four of them on quoted sentences.
- The conformance claim (`PROTOCOL-CONFORMANCE.md` §8).
- The whole text at once. Clotho never read 8.0.0 end to end at one commit, so a contradiction between sections in different packets cannot be ruled out.

**Correction to that record.** Segment 544 calls the package version "the only code change since `0d54971`". It was not: `4638083` also added `erasure_mismatches` to `astp/core/erasure_v2.py` and renamed a parameter in `astp/core/layer3_v4.py`.

**Clotho's three conditions.** The conditions are Clotho's. The statements that they are met are the maintainers', and Clotho verified none of them (Segment 3).

1. **Only the agreed edits after `851d04b`:** the version, status and date lines; the Episode of Record paragraph; the digest rows and the ratified-digest paragraphs; the `-draft` and "not ratified" removals; the `CHANGELOG.md` heading; the `README.md` status and version table; the package version; and this record. `VERSIONING.md` needed no edit.
2. **No vector value changes.** The three 8.0.0 vector files were regenerated and differ from `851d04b` in their `status` field only. The full test suite and all five vector checks pass on the ratified text, and no test was edited.
3. **Digests last.** They were computed from the final files.

---

## 5. Known gaps, recorded for the next revision

- The three items `PROTOCOL-CONFORMANCE.md` §11 defers stay deferred. (The text put to the Episode at Segment 1 said two; Clotho corrected the count at Segment 3.)
- §12.4.2 does not say that a gap record discharges G-39 for its period, does not point to the gap record's definition (§12.8 rule 4), and has no table row for a `PENDING` entry inside the window.
- No vector tests method keys under two goals.
- The reference package implements `ml-dsa-65` and not `slh-dsa-shake-192s`, which it reports as "not checked" (§16.6).

---

## 6. Record table (filled from the seal)

| Field | Value |
|---|---|
| Episode identifier | `26626abd-8932-4a29-b60b-281bcb99be57` |
| Commit ratified | `1913fda372c3c0a4455d56df6933158797d8840c` |
| `spine_algorithm_version` | **3** (`ordering_version` 2, `hash_version` 2). The deployment that sealed it does not yet write under 8.0.0. |
| Capture posture | `declared_only`: an absent entry means only that none was declared. 45 context entries (6 attachment, 39 retrieval; 10 verifiable, 35 attested), none declared incomplete; context manifest `2c2aafa3d9add638dec59dcd5a188ee359363cc27de96b554cac9545d5a72307` |
| Segment count | 6 (governing text at Segment 1; Clotho's concurrence at Segment 3; the maintainers' ratification at Segment 4; Clotho's acknowledgement at Segment 5) |
| Sealed at | `2026-12-29T17:36:13.286166+00:00` (closed at the same time) |
| `episode_root_hash` | `8aa45b985c7830ce00fc5f30cf56a89f3d5d4f1a2681c7b00fa1aaae351f7cd2` |
| Proof of record | [`docs/proofs/episode-of-record-8.0.0.26626abd.full.json`](./proofs/episode-of-record-8.0.0.26626abd.full.json), verified with `python -m astp.core.proof_of_record verify`: spine root, signal manifest, exclusion set, structural manifest, context manifest and Episode root all reproduce |

**What Clotho read in this Episode** (Segment 3): `PATENTS.md` and `PROTOCOL-CONFORMANCE.md` whole, and `SPEC.md` from its header to part-way through §12.4.2, the first 180,000 of 363,010 characters. Clotho did not read `SPEC.md` from §12.5 on in this Episode. The context manifest agrees: the content commitments of both companions and of the three 60,000-character `SPEC.md` pages were recomputed from the files at `1913fda`, and they match the entries.

The values in this table were written after the seal, drawn from the seal. The Episode is the anchor; this file trails it.
