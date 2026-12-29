# ASTP — Protocol Conformance

**Version:** 1.2.0
**Status:** Stable — 1.2.0 ratified in Episode of Record `26626abd-8932-4a29-b60b-281bcb99be57` ([`docs/RATIFICATION-8.0.0.md`](./docs/RATIFICATION-8.0.0.md)), together with `SPEC.md` 8.0.0. 1.1.0 (Episode of Record `a2aa7ef2-8775-4ad7-964e-9678f712796b`, [`docs/RATIFICATION-7.0.0.md`](./docs/RATIFICATION-7.0.0.md)) remains the conformance definition for `SPEC.md` 7.0.0, and 1.0.1 (Episode of Record `46490010-e8a7-4d79-8092-a1a82de3c93f`) for `SPEC.md` 6.0.2 (§7, §7.1)
**Authors:** Scorched Earth Labs
**Date:** 2026-12-29
**Applies To:** [`SPEC.md`](./SPEC.md) 8.0.0
**Companions:** the per-surface conformance vector documents listed in §4.

---

## 1. What this document is

`SPEC.md` is the normative protocol. The `CONFORMANCE-*.md` documents state test
vectors for individual feature surfaces. Neither answers, in one place, the
question this document answers:

> **What is a Conforming Implementation of ASTP?**

This document is the single referent for that term. It defines conformance,
enumerates the normative requirement set, states how conformance is
demonstrated, and states plainly what conformance does not require and does not
establish.

It is **normative as to the definition of conformance** and non-normative as to
everything else: where this document and `SPEC.md` disagree about a protocol
requirement, `SPEC.md` governs and this document is in error.

This document is the technical referent for the term "Conforming
Implementation" used in [`PATENTS.md`](./PATENTS.md) §4.2. `PATENTS.md` governs
the patent license itself; this document defines the technical requirements for
conformance for each Specification Version. Because the patent license is tied
to a particular Specification Version, a later revision of this document does
not retroactively change whether an implementation qualified under an earlier
Specification Version or terminate or diminish a patent license previously
granted with respect to that implementation. This document is therefore governed
by [`VERSIONING.md`](./VERSIONING.md) and ratified in an Episode of Record like
any other normative change.

---

## 2. Definition

A **Conforming Implementation** is a software or hardware/software system,
service, or library that implements a particular Specification Version and that:

1. implements every **REQUIRED** provision of the conformance profile it claims
   (§3), as those provisions are stated in `SPEC.md` for the particular
   Specification Version it claims (§7);
2. enforces every governance rule in force for that profile (§5);
3. reproduces the pinned digests for every construction its profile exercises
   (§6);
4. states which profile and Specification Version it claims (§8); and
5. does not represent OPTIONAL, RECOMMENDED, or non-normative material as
   REQUIRED, and does not represent a lower profile as a higher one.

For purposes of [`PATENTS.md`](./PATENTS.md) §4.2, the conformance requirements
applicable to an implementation are those in effect for the specific
Specification Version claimed by that implementation. A later Specification
Version or later revision of this document does not retroactively alter whether
an implementation qualified as a Conforming Implementation under an earlier
Specification Version.

An implementation that qualifies under an earlier Specification Version does not
lose that status solely because a later version changes, narrows, supplements,
or replaces the conformance requirements. Any patent license previously granted
under `PATENTS.md` §4.2 remains governed by the Specification Version and
conformance requirements under which that license was granted.

Conformance does **not** require use of the reference implementation, and an
implementation may be proprietary, closed-source, commercial, hosted, or
embedded. No determination, certification, approval, or other act of Scorched
Earth Labs is a condition of an implementation being conforming.

The key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT,
RECOMMENDED, MAY and OPTIONAL are interpreted as in BCP 14 [RFC 2119] [RFC 8174]
when, and only when, they appear in all capitals.

---

## 3. Conformance profiles

ASTP spans feature surfaces that are genuinely independent: an implementation
may commit context without ever branching, or seal Episodes without a Layer 3.
Conformance is therefore defined in profiles.

**Two profiles are REQUIRED of every Conforming Implementation: Core and Context
Commitment.** The remaining surfaces are OPTIONAL to support, subject to §3.8.

The reasoning is stated so that a later reader can weigh it. Core alone would
make conformance cheap to claim while permitting an implementation that cannot
prove what its agents were given — which is the property the protocol exists to
provide, and the one a relying party will assume a conforming implementation
has. Requiring every surface would set a bar almost nothing clears, narrowing
the patent grant to the point of being nominal. Core plus Context Commitment is
the smallest set under which the term means what a relying party would take it
to mean.

### 3.1 Core — REQUIRED

The integrity substrate. No ASTP claim is meaningful without it.

| Surface | `SPEC.md` |
|---|---|
| CognitiveNode, CognitiveEdge, NodePayload interface | §4.1–§4.3 |
| Episode and Segment model, lifecycle | §4.4–§4.5 |
| Canonical field encoding and canonical JSON | §5.1.1–§5.1.2 |
| Domain separation; the prefix registry | §5.1.3, §5.3 |
| Author and reasoner: author commitments, people named by identifier, descriptors, evidence, statements | §4.10 |
| Codicil chain | §4.11 |
| Position-binding leaf hash; Segments written before 8.0.0 | §5.2, §5.2.3 |
| Merkle tree construction | §5.4–§5.5 |
| Spine leaf set | §5.6 |
| Episode root and its manifests | §5.7, §5.7.1 |
| Algorithm and ordering version identifiers; which version an Episode seals under | §5.8, §5.8.2 |
| Delta records | §7 |
| Tamper-evident audit chain | §8 |
| Five-test gate; inclusion proof; reproducibility obligation | §9.1–§9.3 |
| Retrieval side-effect contract | §11 |
| Write intent ledger: entries, recovery, the provisional window, gaps | §12 |
| Adapter requirements | §15 |
| Dual-index invariant; namespace firewall | §3.2–§3.3 |

Governance: **G-1 – G-10, G-37 – G-40.**

Declaring a reasoner is OPTIONAL where §4.10 leaves it so, and a Segment with
none reads as "not declared", which is distinct from erased. Committing the
author of every Segment written under 8.0.0 is not optional.

### 3.2 Context Commitment — REQUIRED

What the Episode's agents were given, and lawful erasure of that and of every
other erasable part of the record. Context commitment is the 6.0.0 surface;
8.0.0 widens erasure to authors, Segment content, reasoner components and gate
text. The two halves are safe only together: a commitment to
context without the non-reversible construction is a permanent, guessable
commitment to personal data.

| Surface | `SPEC.md` |
|---|---|
| ContextEntryNode | §4.8 |
| Erasure — the operation, its witness, its limits | §4.9 |
| Episode root version 3; context manifest | §5.7, §5.7.3 |
| `spine_algorithm_version` 4 | §5.8 |

Governance: **G-41, G-42, G-43.**

An implementation that conforms to this version of the Specification seals under
`spine_algorithm_version` 4. It seals an Episode under version 3 or 1 only where
the table of §5.8.2 requires it, decides so at the Episode's first write, and
stores the reason with the seal, where a verifier can recheck it. The earlier constructions are
retained and seals made under them remain verifiable — that is a property of the
retained constructions, not a conformance claim about the implementation that
made them.

### 3.3 Trust Infrastructure — OPTIONAL

Key hierarchy, transparency-log anchoring, witness signatures, cross-node chain
proofs, and renewal of signatures. `SPEC.md` §16. Governance: **G-11 – G-16.**

An implementation that claims this profile:

- verifies `ed25519` and `ml-dsa-65`, and reports a registered scheme it does not
  implement as "not checked" (§16.6);
- counts only post-quantum witnesses toward the threshold of a node sealed under
  8.0.0, whatever its seal version, never counts a signature it did not check, and stores
  the one exception G-11 allows; and
- anchors every codicil chain head, retries until the anchor succeeds, and states
  the longest time that may take (§4.11.4).

An implementation that does not claim it may still be asked to anchor by a
relying party. Without an anchor, the removal of the newest codicils cannot be
detected from the chain alone, and its claim says so (§8).

### 3.4 Human-in-the-Loop — OPTIONAL

HITLEventNode, its two-phase lifecycle, and the erasure of its text. `SPEC.md`
§4.6. Governance: **G-17, G-18.** An implementation that signs a phase of a gate
raised under 8.0.0 signs it with at least one post-quantum scheme.

### 3.5 Branch / Fork / Merge — OPTIONAL

Branch, fork, departure fork, merge, aside, soliloquy. `SPEC.md` §19.
Governance: **G-19 – G-35.**

### 3.6 Cross-Episode Linking and Grouping — OPTIONAL

`SPEC.md` §20, including its inline rules.

### 3.7 Layer 3 — Workflow and Execution DAG — OPTIONAL

`SPEC.md` §21. Governance: **G-36**, and **G-1** as it applies to Layer 3 writes
(§21 §9, L3-I6). Layer 3 is hash-isolated from the Spine: an implementation with
no Layer 3 is a valid implementation at Layers 1 and 2, and Layer 3's byte form
is not governed by §5.1. Hash isolation is not governance isolation: an
implementation that supports Layer 3 refuses a Layer 3 creation write against a
frozen Episode.

An implementation that supports Layer 3 writes new nodes at `schema_version`
`4.0.0`, with erasable content, stated times and failure fields (§21 §14, §18,
§19). Recording the shape of the work (§21 §15 – §17) is OPTIONAL and is declared
on each workflow: `shape_capture` `NOT_RECORDED` conforms, a workflow without the
field reads as `NOT_RECORDED`, and a false `RECORDED` does not conform.

### 3.8 Optional to support, required to commit

A surface being OPTIONAL means an implementation need not support it. It does
**not** mean an implementation that supports it may record it loosely.

An implementation that writes any node which §5.7.1 makes a structural-manifest
member — a BranchPoint, BranchTerminus, ForkPoint, DepartureForkPoint,
ForkReturn, MergePoint, or a HITL event in a terminal state — MUST commit it as
that section requires. An implementation that writes such nodes without
committing them produces an Episode root that is wrong rather than merely
incomplete, and is non-conforming at Core, because §5.7 is a Core requirement.

The same principle applies generally: a supported surface is held to its
requirements in full. Two provisions of `SPEC.md` bind only an implementation
that does what they govern, and are held to that standard here rather than
listed in any profile:

- **Agent-directed retrieval (§10).** An implementation that serves agent
  retrieval MUST provide the operations of §10 with their node scoping and
  verbatim-content rule, and MUST read each agent turn against a consistent
  snapshot (§10.4). The tail write advisory (§10.5) and the HITL re-validation
  gate (§10.6) bind it at the strength `SPEC.md` gives them, no more. An
  implementation that writes and seals but serves no agent retrieval is not
  bound by §10.
- **Rebalance (§14).** An implementation that rebalances its tree MUST record
  each rebalance as §14 requires and MUST preserve the root across it (§14.1).
  An implementation that never rebalances never triggers §14.

The spine tip cache (§13) is a SHOULD, and `SPEC.md` calls it "a performance
optimization, not a source of truth"; declining it does not affect conformance.
The authoritative spine-tip query that §13 and §15 require is part of Core
through §15.

---

## 4. Conformance vectors by surface

Each document states inputs and the property a conforming implementation must
exhibit, by requirement class (REQUIRED / RECOMMENDED).

| Surface | Document | Pinned digests |
|---|---|---|
| Seal constructions, spine, Episode root, reproducibility | [`CONFORMANCE-REPRODUCIBILITY.md`](./CONFORMANCE-REPRODUCIBILITY.md) | [`vectors/5.0.0/seal-constructions.json`](./vectors/5.0.0/seal-constructions.json) |
| Author and reasoner, seal version 4, codicil chain, erasure | [`CONFORMANCE-AUTHOR.md`](./CONFORMANCE-AUTHOR.md) | [`vectors/8.0.0/author-seal-codicil.json`](./vectors/8.0.0/author-seal-codicil.json) |
| Context commitment | [`CONFORMANCE-CONTEXT.md`](./CONFORMANCE-CONTEXT.md) | [`vectors/6.0.0/context-commitment.json`](./vectors/6.0.0/context-commitment.json) |
| Write intent ledger | [`CONFORMANCE-LEDGER.md`](./CONFORMANCE-LEDGER.md) | — behavioural; an entry has no hash |
| Trust infrastructure (§16); human gates (§4.6) | [`CONFORMANCE-TRUST.md`](./CONFORMANCE-TRUST.md) | [`vectors/5.0.0/seal-constructions.json`](./vectors/5.0.0/seal-constructions.json), [`vectors/8.0.0/signatures.json`](./vectors/8.0.0/signatures.json) |
| Branch / fork / merge / aside / soliloquy (§19) | [`CONFORMANCE-BFM.md`](./CONFORMANCE-BFM.md) | [`vectors/5.0.0/seal-constructions.json`](./vectors/5.0.0/seal-constructions.json) |
| Cross-episode linking and grouping (§20) | [`CONFORMANCE-CROSS-EPISODE-LINKING.md`](./CONFORMANCE-CROSS-EPISODE-LINKING.md) | — byte layouts, not golden values |
| Layer 3 (§21) | [`CONFORMANCE-LAYER3.md`](./CONFORMANCE-LAYER3.md) | [`vectors/8.0.0/layer3.json`](./vectors/8.0.0/layer3.json) for content commitments and the method key; the byte form of a node is the implementation's (§21 §8, §20) |

**Rules without fixed inputs.** Some 8.0.0 vectors state a rule and an expected
reading, and give no input file: AR-005, SV-005, ER-006 to ER-008, WL-001 to
WL-010, SS-003 to SS-005, HG-002, HG-004, RN-002, LC-002, LC-004, SH-003 to SH-005,
SH-007, SH-008, TM-001 and TM-003 to TM-005. The reference suite tests them with
inputs of its own. A claim about them rests on the implementer's own tests, and
says so. Inputs for them change no hash and can be added in a later version of
the conformance documents.

**Human-in-the-Loop alone.** An implementation that claims §3.4 and not §3.3 is
bound by HG-001 to HG-004 and SS-001.

`SPEC.md` §17 additionally states the five-test gate (§17.1), the Phase 3
prescriptive vectors K1–K3 / W1–W9 / T1–T3 / C1–C4 (§17.2), and the
cross-architecture interoperability test (§17.3).

---

## 5. Governance rules

A Conforming Implementation enforces every governance rule in force for its
profile. Rules are normative where defined in `SPEC.md`; this table is an index.

| Rules | Subject | Defined | Profile |
|---|---|---|---|
| G-1 – G-6 | Write guard, reparenting, sequence and clock monotonicity, node-type registration, namespace firewall | §6 | Core (G-1 also Layer 3, §21 §9) |
| G-7 – G-9 | Signal governance | §6 | Core |
| G-10 | Structural delta content invariant | §6 | Core |
| G-11 – G-16 | Witness threshold and validity, chain root, anchoring timing, key version, node type in derivation | §6 | Trust Infrastructure |
| G-17 – G-18 | HITL invocation before resolution; crystallization block | §6 | HITL |
| G-19 – G-35 | Branch, fork, departure fork, merge, aside, soliloquy, fingerprint invariants | §19 | BFM |
| G-36 | CIA declaration | §21 | Layer 3 |
| G-37 – G-39 | Ledgering obligations by operation tier | §12.4 | Core |
| G-40 | Sealed requires a record; Episode identifiers are UUIDs | §6 | Core |
| G-41 | Capture posture and undeclared gaps | §6 | Context Commitment |
| G-42 | Non-reversible commitment for low-entropy personal data | §6 | Context Commitment |
| G-43 | Erasure is content-plane | §6 | Context Commitment |

Some obligations rest on a determination the implementation makes, so the record
alone cannot show that they were met. §5.1 and §5.2 say what is disclosed instead.

### 5.1 G-42 and classification

G-42 requires the `CONTEXT_CONTENT_SALTED:v1:` construction where a context
entry's content is personal data and low-entropy, and the salted form of a
reasoner component, of execution evidence and of Layer 3 content on the same
test. Both are determinations the
implementation makes about its own data. A verifier reading the record can
confirm which construction was used; it cannot confirm that the classification
behind that choice was sound, because the classification is not in the record.

This is a disclosure gap, not a gap in the rule. An implementation that commits
plainly personal, plainly guessable content under the unsalted construction is
non-conforming, and that is observable. What is not observable is where a
borderline line was drawn.

A conformance claim therefore states the implementation's classification
policy — the rule by which it determines that content is personal and
low-entropy — precisely enough that a reader applying it to an entry reaches the
same determination (§8). A relying party evaluates the policy and can check any
entry's construction against it. An implementation that will not state its
policy has not made an evaluable claim.

An implementation MAY apply `CONTEXT_CONTENT_SALTED:v1:` to all context content,
which removes the judgment entirely, at the cost of requiring the salt to verify
any content against its `content_hash`.

Committing the declaration to the record, rather than stating it in
documentation, would make this verifiable rather than merely disclosed. It
requires a new construction. 8.0.0 does not add one (§11).

### 5.2 People, reasoners and captured shape

- **People are named by opaque identifiers** (`SPEC.md` §4.10.3). A verifier
  cannot tell an opaque identifier from a name. The claim states how identifiers
  are assigned and where the link from identifier to person is kept.
- **A reasoner descriptor is a declaration.** The record proves that it was made,
  when, and that it has not changed. It does not prove which model ran, unless
  the descriptor carries evidence a reader can check.
- **`shape_capture` `RECORDED`** says that the writer records every fork, outcome
  and merge. An attempt that nobody declared or wrote leaves no trace, and no
  verifier can find it.


---

## 6. How conformance is demonstrated

**Conformance is demonstrated by reproduction.** An implementation demonstrates
conformance by:

1. **Reproducing the pinned digests.** For every construction its profile
   exercises, computing the construction over the vector inputs in `vectors/`
   and obtaining the pinned value, byte for byte. The pinned values are
   generated by `vectors/*/generate.py` and are checked in the reference test
   suite against a from-prose reference that imports nothing from the package.
2. **Exhibiting the required properties.** For each REQUIRED vector in the
   applicable conformance document, exhibiting the stated property — that a
   tampered record fails, that a threshold rejects, that an erased entry is
   reported as erased rather than failed.
3. **Passing the five-test gate** (§9.1) and, where interoperability is claimed,
   the cross-architecture test (§17.3).
4. **Reproducing an Episode root from stored nodes alone** (§9.3). A
   construction that requires state not present on the nodes — insertion order,
   a store's default sort, a cache — is non-conformant.

> **What does not exist yet.** There is no adapter-parameterized harness that a
> third-party implementation can run against these vectors to produce a
> pass/fail result. Until there is, conformance is self-demonstrated by the
> steps above and is checkable by a relying party only by inspection. This is a
> known gap, stated here rather than papered over, and closing it is the
> highest-priority conformance work.

An independent party can, today, verify a **sealed record** produced by any
implementation, using the reference package alone and without access to the
producing system:

```bash
python -m astp.core.proof_of_record verify <proof-file>
```

That is a different and weaker claim than verifying that an implementation
conforms. It verifies one record; it does not audit a system.

---

## 7. Versioned conformance

Conformance is always to a stated Specification Version and the corresponding
version of this document. This document's `Version:` field identifies the
conformance-definition version; the `Applies To` field identifies the
Specification Version to which it applies. A later revision may define
conformance for a later Specification Version, but does not silently replace the
requirements applicable to an earlier Specification Version.

The binding identification of the protocol text conformed to is the **SHA3-256
digest of `SPEC.md`**, which any party can compute and which `PATENTS.md` §4.1
pledges against. For the conformance requirements themselves, the binding
identification is this document's `Version:` field together with the
Specification Version identified in the `Applies To` field. Where an Episode of
Record records a conformance version, the recorded document digest may
additionally be used to identify the exact conformance text.

### 7.1 Effect of later revisions

Scorched Earth Labs may modify, clarify, supplement, or replace the technical
conformance requirements through publication and ratification of a new
Specification Version or corresponding conformance version. Such changes apply
prospectively. They do not retroactively make an implementation non-conforming
under an earlier Specification Version, and they do not retroactively terminate
or diminish a patent license previously granted with respect to an
implementation that qualified under that earlier version.

### 7.2 No implied expansion

A later Specification Version or later revision of this document does not, by
itself, expand the scope of a patent license previously granted under
`PATENTS.md` §4.2. An implementation of a later Specification Version receives
only the patent license applicable to that later version and only to the extent
provided by `PATENTS.md`.

### 7.3 Pinned versions

```bash
python3 -c "import hashlib,sys; print(hashlib.sha3_256(open(sys.argv[1],'rb').read()).hexdigest())" SPEC.md
```

| Protocol version | SHA3-256 digest of `SPEC.md` | Episode of Record |
|---|---|---|
| 8.0.0 | `a6189aefc27e1800be808ca11f302920f6c73c088abde8c5194dd6835cc396af` | `26626abd-8932-4a29-b60b-281bcb99be57` ([`docs/RATIFICATION-8.0.0.md`](./docs/RATIFICATION-8.0.0.md)) |
| 7.0.0 | `51d1584879142baaee123e732a76310d7f8ccb96f3790001755a79c7a23cb6ab` | `a2aa7ef2-8775-4ad7-964e-9678f712796b` ([`docs/RATIFICATION-7.0.0.md`](./docs/RATIFICATION-7.0.0.md)) |
| 6.0.2 | `fc0a205ad4b7a0a04e1b5f2583ebc02184d3e33885915aef62bed1ec1d38e0cb` | `46490010-e8a7-4d79-8092-a1a82de3c93f` ([`docs/RATIFICATION-SPEC-6.0.2.md`](./docs/RATIFICATION-SPEC-6.0.2.md)); the 6.0.0 amendment: `80e5a2dd-3d9f-45d0-abfb-6489c8caf1b8` ([`docs/RATIFICATION-6.0.0.md`](./docs/RATIFICATION-6.0.0.md)) |
| 5.0.0 | see [`docs/RATIFICATION-5.0.0.md`](./docs/RATIFICATION-5.0.0.md) | `ce3f569c-9cdc-4a3d-913a-b9d8573d9a28` |

> **The 8.0.0 digest is a ratified digest.** Episode of Record
> `26626abd-8932-4a29-b60b-281bcb99be57` ratified `SPEC.md` 8.0.0 as a whole document by the
> digest above, together with this document at 1.2.0 and `PATENTS.md` 1.2.0, and
> none of the three was edited after the seal: for 8.0.0 the ratified digest,
> the digest of the published file and the digest `PATENTS.md` §4.1 pledges
> against are the same.

> **The 7.0.0 digest is a ratified digest.** Episode of Record
> `a2aa7ef2-8775-4ad7-964e-9678f712796b` ratified `SPEC.md` 7.0.0 as a whole document by the
> digest above, together with this document at 1.1.0 and `PATENTS.md` 1.1.0, and
> none of the three was edited after the seal: for 7.0.0 the ratified digest,
> the digest of the published file and the digest `PATENTS.md` §4.1 pledges
> against are the same.

> **The 6.0.2 digest is a ratified digest.** Episode of Record
> `46490010-e8a7-4d79-8092-a1a82de3c93f` ratified `SPEC.md` 6.0.2 as a whole document by the
> digest above, and `SPEC.md` was not edited after the seal: the ratified
> digest, the digest of the published file and the digest `PATENTS.md` §4.1
> pledges against are the same. The 6.0.0 Episode of Record ratified the
> amendment draft (`docs/history/SPEC-6.0.0-DRAFT-context-commitment.md`) as
> proposed text, not `SPEC.md` as a whole document; until the 6.0.2 Episode the
> digest above was a direct content digest only.

---

## 8. Claiming conformance

An implementation claiming conformance states, in documentation a relying party
can read:

- the **profiles** claimed (§3) — at minimum Core and Context Commitment;
- the **Specification Version and conformance-document version** to which it
  conforms (§7);
- the `spine_algorithm_version`, `ordering_version` and `hash_version` it
  **writes** under, and those it can **read and verify**;
- the **date from which it writes under 8.0.0**, and every Episode it has sealed
  since then under a version other than 4, by reason (§5.8.2), or where a reader
  finds that report;
- its **G-42 classification policy**, stated as §5.1 requires;
- **how it assigns identifiers to people** (§5.2);
- its **provisional window**, the interval between its recovery scans, its store
  request timeout, which bounds when the store can still apply a write, and the
  clock difference it allows for (`SPEC.md` §12.7, §12.8);
- the longest timeout a **human gate** can have, since a request to erase the text
  of an open gate waits that long;
- the **signature schemes** it signs with and those it can verify, if it signs or
  verifies;
- whether it **anchors codicil chain heads** and within what time, and if not, that the removal of the
  newest codicils would go unnoticed;
- for Layer 3, whether its workflows declare `shape_capture` `RECORDED`;
- any REQUIRED vector it does not pass, and why, and any it could not test because
  the vector states a rule without fixed inputs (§4);
- for behavioral-tier choices, the audit records it writes in lieu of a mandated
  algorithm (`SPEC.md` §20 §12.2).

> `SPEC.md` §20 §8 defines a `ConformanceDeclaration` node, but it is scoped to
> grouping systems and its capability list is grouping-specific. It is not a
> general conformance declaration, and a claim under this section is made in
> documentation rather than as a protocol artifact. Generalizing that node so a
> conformance claim is itself a verifiable record would be a meaningfully
> stronger position; it is a MAJOR change and is deferred. See §11.

---

## 9. What conformance does not require

- **Use of the reference implementation.** An independent implementation in any
  language, on any storage substrate, is conforming if it meets §2.
- **A particular storage technology.** Graph, relational, key-value, document,
  append-only file — the protocol constrains the hash preimage and the
  governance rules, not the substrate (§2.5.3).
- **A particular cognitive architecture.** BDI, ReAct, chain-of-thought, SOAR,
  or a model not yet devised. ASTP records *that* an agent reasoned and *what*
  resulted, never *how* (§1).
- **Behavioral-tier agreement.** Scoring algorithms, embedding model choice,
  threshold tuning and internal indexing are sovereign (§20 §12.1). The
  protocol mandates the audit record, not the value (§20 §12.2).
- **Drift or coherence detection.** No provision of `SPEC.md` requires an
  implementation to detect topic drift, re-anchor, or maintain a coherence
  fingerprint. §19.5 describes the structures an implementation that chooses to
  do so records; it does not mandate doing so. An implementation that never
  detects drift is fully conforming.
- **Byte-identical hashes across implementations.** Two conforming
  implementations that select different retained construction versions produce
  different digests for the same logical content. Cross-implementation
  *verifiability* is required; cross-implementation hash *equality* is not.
- **Open source.** See [`PATENTS.md`](./PATENTS.md) §7.

---

## 10. What conformance does not establish

Conformance is a statement about the integrity and completeness of a record. By
itself it does not establish that:

- an AI output was correct, complete, or suitable for its use;
- the underlying data or documents were truthful, authentic, or representative;
- a model or system was unbiased, or compliant with any law or regulation;
- a human review recorded at a HITL gate was thoughtful, independent, or
  substantively adequate;
- the implementation captured everything it ought to have captured — the
  context manifest commits the *capture posture* and any *declared* gap (G-41),
  which makes an undeclared gap a conformance violation rather than an
  invisible one, but no cryptographic construction can prove that an
  implementation recorded an input it never recorded. The same holds for G-42:
  the record shows which construction each entry used, not that the
  classification behind it was sound. G-42 is a rule whose
  trigger a verifier cannot check independently, and the claim discloses the
  policy instead (§5.1);
- a person is named only by an opaque identifier: a verifier cannot tell one from a
  name (§5.2);
- a branch was declared before its work was issued, or that no step was held back:
  the record shows only the order in which the writer recorded them;
- a write intent ledger is complete or true beyond the store that holds it: no
  entry is hashed, and a gap recorded late excuses what is missing from it;
- the declared model is the one that ran, or that a declared reason is the real
  one (§5.2);
- a person can no longer be identified after an erasure. The record reports what
  was destroyed and which places it could not reach (`SPEC.md` §4.9.6);
- the thresholds, controls or escalation paths chosen were appropriate.

Each of those requires governance, validation, and human judgment beyond the
integrity of a record. Implementations and relying parties should not represent
protocol conformance as establishing any of them.

---

## 11. Open items

None blocks ratification. The rename of `CONFORMANCE.md` to
`CONFORMANCE-TRUST.md`, which the §4 table assumes, was made when this document
was introduced.

Deferred, tracked, not blocking:

1. **§5.1 — commit the G-42 classification declaration to the record**, so the
   policy in force when an entry was written is verifiable rather than disclosed.
   It needs a new construction. MAJOR. Not part of 8.0.0.
2. **§8 — generalize `ConformanceDeclaration`** so a conformance claim is a
   verifiable protocol artifact rather than a documentation paragraph. MAJOR.
   Not part of 8.0.0.
   Items 1 and 2 both make a claim into a record, and would naturally land in
   the same MAJOR.
3. **§6 — the adapter-parameterized harness.** The highest-priority conformance
   work after ratification.

---

*ASTP (AI State Tree Protocol) is developed by Scorched Earth Labs.*
