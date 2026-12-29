# ASTP — AI State Tree Protocol Specification

**Version:** 8.0.0
**Status:** Stable — ratified in Episode of Record `26626abd-8932-4a29-b60b-281bcb99be57` (below)
**Authors:** Scorched Earth Labs
**Date:** 2026-12-29
**Supersedes:** [`SPEC-v7.md`](./docs/history/SPEC-v7.md) (7.0.1); earlier, [`SPEC-v6.md`](./docs/history/SPEC-v6.md) (6.0.2), [`SPEC-v5.md`](./docs/history/SPEC-v5.md) (5.2.0), [`SPEC-v4.md`](./docs/history/SPEC-v4.md) (4.5.0), [`SPEC-v3.md`](./docs/history/SPEC-v3.md) (3.5.1) and [`SPEC-v1.md`](./docs/history/SPEC-v1.md) (0.1.0-draft)
**Change history:** [`CHANGELOG.md`](./CHANGELOG.md)
**Versioning policy:** [`VERSIONING.md`](./VERSIONING.md)
**Term definitions:** [`GLOSSARY.md`](./GLOSSARY.md)

The full normative protocol is defined in this document's body. The `Version` field above is the protocol version; what changed in each release is recorded in `CHANGELOG.md` and is not restated here.

**Former amendment documents.** Cross-episode linking and grouping, and the Layer 3 Workflow & Execution DAG, were first written as standalone amendments and were folded into this document at 3.2.1 as §20 and §21. §20 and §21 are normative. The amendment documents ([`AMENDMENT-v2.0-CROSS-EPISODE-LINKING.md`](./docs/history/AMENDMENT-v2.0-CROSS-EPISODE-LINKING.md), [`AMENDMENT-v3.0-WORKFLOW-EXECUTION-DAG.md`](./docs/history/AMENDMENT-v3.0-WORKFLOW-EXECUTION-DAG.md)) are retained under `docs/history/` for provenance only; do not implement from them. Their filenames keep their authoring numerals; under `VERSIONING.md` they correspond to SPEC 3.0.0 and 3.1.0 respectively.

**What 5.0.0 is.** Every construction the 4.x line built — leaf hash, spine, Episode root, inclusion proof, audit record, the side-channel and cross-Episode content hashes, witness and anchor commitments — is replaced by a **new versioned construction**, and every rule written for a human reader is restated as one a verifier can execute against stored state. The discipline the constructions now share: **every commitment binds exactly its claim, and every rule is executable against stored state.** Nothing sealed under 4.x becomes unverifiable: the 4.x constructions are retained in this document as the definitions of the versions that produced those seals, selected by the §5.8 identifiers. The deliberation is recorded in design Episode `4b9a779e-be46-4d61-872e-fd76545aa901`; the reference vectors are [`vectors/5.0.0/seal-constructions.json`](./vectors/5.0.0/seal-constructions.json).

**What 6.0.0 is.** A sealed Episode could prove what its agents wrote, what structure it took and which human decisions concluded inside it; it could not prove what its agents were *given*. 6.0.0 adds a **context manifest** — a sixth field of the Episode root (§5.7, `spine_algorithm_version` 3) committing every external input provided to an agent during the Episode — attachments, retrieved knowledge, external content, tool output — as typed context entries (§4.8), each a stored node with its own hash construction, with inclusion proofs so that one entry can be proven without disclosing the others. It states that **the seal proves history, not retention**: the seal commits to hashes and pointers, never to content, which is what lets presence be bound into the root and content be lawfully erased from behind it (§4.9, G-43) without contradiction. Where the content is low-entropy personal data its commitment is non-reversible by construction (G-42), so that erasing the content also destroys the means of confirming a guess at it. The two halves are safe only together. Nothing sealed under `spine_algorithm_version` 0, 1 or 2 changes.

**What 7.0.0 is.** Layer 3 is outside every Spine hash, and 6.0.2 let that cryptographic isolation stand in for a governance one: G-1 refused Segment and Signal commits against a frozen Episode but was silent on Layer 3, so a workflow could be declared, and its steps recorded, against an Episode that had already closed. 7.0.0 extends G-1 to every Layer 3 creation write, checked on each write (G-1; §21 §9, L3-I6), and states in §21 §2 that hash isolation is not governance isolation. It is MAJOR because an implementation that accepted such writes was conformant to the letter of 6.0.2 and is not conformant to 7.0.0. No construction, preimage or vector of Layers 1 and 2 changes, and nothing sealed under any earlier version is affected. Nodes written under 6.0.2 against a frozen Episode remain where they are (L3-I3).

**What 8.0.0 is.** A sealed Episode could prove what was written and what its agents were given. It could not prove who wrote each part, or what its runtime declared about the reasoner behind it. 8.0.0 binds both into the leaf hash (§4.10; `hash_version` 3, `spine_algorithm_version` 4), and does it so that a person can still be erased: a person is named only by an opaque identifier, and committed only under a salt that can be destroyed (§4.9, §4.10.3). It chains codicils, so that removing one leaves a trace (§4.11). It adds post-quantum signatures and a way to renew the old ones (§16.6, §16.7), and makes the text of a human approval gate erasable (§4.6). It gives Layer 3 a shape: goals, the branches tried for each, what became of them and why, failures with their causes, and times whose meaning is stated (§21 Part V). It defines what a ledger entry says about a write that did not happen (§12.5 to §12.9). It is MAJOR because it changes hash preimages. Every earlier construction is retained as the definition of its own version, and nothing sealed under one changes.

**Episode of Record.** `VERSIONING.md` requires a ratifying Episode of Record for each MAJOR release. The Episode of Record for 8.0.0 is `26626abd-8932-4a29-b60b-281bcb99be57` ("SPEC.md 8.0.0 Episode of Record"). It ratifies this document as a whole by content digest, together with `PROTOCOL-CONFORMANCE.md` 1.2.0 and `PATENTS.md` 1.2.0, and none of the three is edited after the seal, so the ratified digest, the digest of this file and the digest `PATENTS.md` §4.1 pledges against are one value ([`docs/RATIFICATION-8.0.0.md`](./docs/RATIFICATION-8.0.0.md)). The Episode of Record for 7.0.0 is `a2aa7ef2-8775-4ad7-964e-9678f712796b` ("SPEC.md 7.0.0 Episode of Record"). It ratified the 7.0.0 text of this document in the same way, together with `PROTOCOL-CONFORMANCE.md` 1.1.0 and `PATENTS.md` 1.1.0, and none of the three was edited after the seal, so for 7.0.0 the ratified, published and pledged digests are one value ([`docs/RATIFICATION-7.0.0.md`](./docs/RATIFICATION-7.0.0.md)). The Episode of Record for 6.0.0 is `80e5a2dd-3d9f-45d0-abfb-6489c8caf1b8` ("6.0.0 Episode of Record", sealed 2026-09-22 under `spine_algorithm_version` 2, `episode_root_hash` `45cd50c5d34c6d1ec49fa9a6fd7989036e2d91d624f66e9eb8e93c9904f27d3e`). It ratifies the amendment text [`docs/history/SPEC-6.0.0-DRAFT-context-commitment.md`](./docs/history/SPEC-6.0.0-DRAFT-context-commitment.md) (draft.2) at commit `4ec1de1` by content digest — SHA3-256 `2d96f27949715118a3c9b6a2a431ff6df009de37bf8c9d2a39907cd6d9c5647c` — together with the reference vectors [`vectors/6.0.0/context-commitment.json`](./vectors/6.0.0/context-commitment.json) (SHA3-256 `f493080713fc1de58ae11e5c4891e524ba98c70510a93f3eb045eeeb1ba4e3ae`); the ratification statement is Segment 18 of the Episode, completed by codicil `9bcc9240-4221-4ab6-a63c-3172e65815fe`, and the amendment was folded into this document after the seal ([`docs/RATIFICATION-6.0.0.md`](./docs/RATIFICATION-6.0.0.md)). An exported proof of record, verifiable with this package alone, is published under [`docs/proofs/`](./docs/proofs/). The Episode of Record for 5.0.0 is `ce3f569c-9cdc-4a3d-913a-b9d8573d9a28` ("5.0.0 Episode of Record", sealed 2026-09-18 under `spine_algorithm_version` 1, `episode_root_hash` `3649bff4b96a17c99bb108ec23f4e6f8e41a455d9d38c98d6f32111800afe48a`). It ratifies the text of this document at commit `44f764e` by content digest — SHA3-256 `c2e13d0ee60f7db95d185ec2f8079d38c9f087f7168a3b613aada6bc0a6b8a8d` of the `-draft`-suffixed file; the suffix was stripped and this paragraph written after the seal, and no normative sentence changed ([`docs/RATIFICATION-5.0.0.md`](./docs/RATIFICATION-5.0.0.md)). The Episode of Record for 4.0.0 is `458fb62b-faee-4e42-9f92-c63187c1b59a` ("Episode of Record — ASTP 4.0.0 ledgering obligations (G-39)", sealed 2026-08-22 under `spine_algorithm_version` 1, `ordering_version` 1). Its sealed root reproduces from its stored nodes. Exported proofs of record for both Episodes, verifiable with this package alone, are published under [`docs/proofs/`](./docs/proofs/).

**What 7.0.1 is.** Errata to 7.0.0: wording in §21 only (§3, §7, §8, §11 and the names of §21's appendices), so that the normative text names no implementation. No requirement changes, so an implementation conformant to 7.0.1 is conformant to 7.0.0 and the reverse. As a PATCH it is released by pull request under `GOVERNANCE.md` and is not separately ratified. The statement above that the ratified, published and pledged digests are one value is a statement about 7.0.0: `PATENTS.md` §4.1 and `PROTOCOL-CONFORMANCE.md` identify 7.0.0 by its digest and do not list 7.0.1.

**Conventions.** The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [RFC 2119] [RFC 8174] when, and only when, they appear in all capitals, as shown here.

## 1. Abstract

ASTP (the AI State Tree Protocol) is a cognitive persistence protocol for multi-agent AI systems. It provides a standardized, verifiable record of agent state transitions — what agents did, what state resulted, and cryptographic proof that the record hasn't been tampered with. ASTP is developed internally as Project Ariadne; that name persists in the reference implementation's code and identifiers.

The protocol is agnostic to both cognitive architecture and node type. A system using BDI, ReAct, chain-of-thought, SOAR, or any other reasoning model can implement ASTP without inheriting assumptions about how agents think. ASTP records *that* agents reasoned and *what* resulted — not *how* they reasoned.

**v2 core change:** The protocol primitive is `CognitiveNode`, not `Episode`. Episodes are the first *parameterization* of the protocol, not a precondition of it. Future node types (signals, agents, artifacts) slot into the same framework with zero protocol-layer changes.

## 2. Terminology

| Term | Definition |
|------|-----------|
| **CognitiveNode** | The universal protocol primitive. All cognitive state is represented as CognitiveNodes with type-specific payloads. |
| **NodePayload** | Abstract interface for node-type-specific data. The protocol calls `validate()` and `to_content_hash_input()` — never inspects internals. |
| **Episode** | A bounded unit of agent work. The Phase 1 node type. Implemented as `CognitiveNode` with `node_type="episode"` and `EpisodePayload`. |
| **Segment** | An ordered, immutable content unit within an episode. |
| **Spine** | The ordered hash chain of leaf hashes within a cognitive node tree. The Merkle root of the spine is the node's integrity fingerprint. |
| **Seal** | A cryptographic commitment that freezes a cognitive node. |
| **Crystallization** | A protocol-level state transition that captures a point-in-time integrity snapshot. Immutable once written. |
| **WIL** | Write Intent Log. A coordination protocol for multi-store writes that guarantees ordering and recoverability. |
| **Dual Index** | The separation of `sequence_index` (immutable temporal position, in hash) from `tree_leaf_index` (mutable structural position, NOT in hash). The epistemological core of v2. |
| **HITLEventNode** | A first-class node representing a human-in-the-loop decision gate. Two-phase lifecycle: INVOKED (gate raised) → RESOLVED/TIMED_OUT/ESCALATED (concluded). Its `node_hash` commits the decision (§4.6); it is not a spine leaf, and in a terminal state it is a structural-manifest member (§5.7.1). |
| **HITL Gate** | An edge from an Episode to an HITLEventNode. Typed as BLOCKS (approval required) or FOLLOWS (advisory review). |
| **Causal Anchor** | A node whose hash records an authorization that later Segments rely on. A resolved `HITLEventNode` is a causal anchor: its `node_hash` binds the invocation context to the human decision (§4.6), and Segments written under a pending gate reference it by ID. A causal anchor is not a spine leaf. Under `spine_algorithm_version` 2 a concluded HITL event is a structural-manifest member (§5.7.1), so the anchor is committed into the Episode root; under `spine_algorithm_version` 0 and 1 no sealed root commits to it (§5.6, retained form). |
| **Adapter** | A database-specific implementation of persistence operations. |
| **ASI** | Adapter Service Interface. The abstract contract any conforming adapter must implement. |
| **Governance Rule** | A protocol invariant that any conforming implementation must enforce. |
| **Namespace Firewall** | The inviolable rule that the protocol layer (`astp.protocol.*`) never imports from node-type layers (`astp.nodes.*`). |
| **Protocol Surface** | The set of primitives, invariants, and interfaces where no differential is permitted across conforming implementations. |
| **Implementation Space** | Architectural choices where conforming implementations MAY differ (payload schemas, storage adapters, signing algorithms, etc.). |
| **Context entry** | A stored node (`ContextEntryNode`, §4.8) recording that external content was provided to an agent's context during the Episode, or that a provision was attempted and its content not captured. |
| **Context manifest** | The Episode-root component committing the Episode's context entries: a Merkle tree over their entry hashes in canonical order, bound with the capture posture (§5.7.3). |
| **Provided** | Content is *provided* when it enters the context window of an agent whose reasoning is recorded as Segments in this Episode. What a retriever or fetcher returned but did not place before such an agent is not provided; it stays in the §11.1 audit. The claim of a context entry is "what the agent was given," never "what it relied on." |
| **Capture posture** | The Episode's sealed declaration of what it undertook to capture: `all_external`, `declared_only` or `none` (§5.7.3). It bounds what the absence of an entry may be read to mean. |
| **Verifiability at seal** | Of a captured entry: `verifiable` — a retained copy of the provided bytes existed at seal and re-hashes to `content_hash`; `attested` — the commitment exists but no retained copy did. Fixed at seal; a later erasure is recorded by tombstone, not by changing it. |
| **Declared incomplete** | A context entry whose provision was attempted and whose content was not captured. A positive member of the manifest: a gap that cannot be stripped. |
| **Erasure tombstone** | The record that witnesses an erasure (§4.9.3). A Segment carries it while the Episode takes Segments, and a codicil afterwards. |
| **Codicil chain** | The hash-chained sequence of codicils appended to one Episode under 8.0.0 (§4.11). |
| **Author commitment** | The commitment in a Segment's leaf hash to who wrote it (§4.10.2). |
| **Reasoner descriptor** | The record of what the runtime declared about the reasoner behind a Segment or step (§4.10.4). |
| **Salt identifier** | A hash that names a salt without revealing it, so that two salted commitments can be known to be comparable (§4.10.1). |
| **Content plane / integrity plane** | Content lives behind `content_ref` and `salt_ref` (content plane). Hashes, entries, manifests and roots (integrity plane) never bind content, only its commitment. Right-to-delete acts on the content plane alone. |

### 2.5 Protocol vs. Implementation Boundary

ASTP is a **protocol**, not an implementation. This distinction is load-bearing.

#### 2.5.1 The Differential Principle

A conforming ASTP implementation may make architectural choices — about agent reasoning models, storage backends, key management infrastructure, payload schemas, and operational policies — that differ from other conforming implementations. These are **implementation differentials**: legitimate variation that the protocol explicitly accommodates.

The protocol surface is the set of primitives, invariants, and interfaces where no differential is permitted. Deviation from the protocol surface produces a non-conforming implementation that cannot interoperate with or be verified by other conforming implementations.

#### 2.5.2 Protocol Surface (Non-Negotiable)

| Element | Constraint |
|---------|-----------|
| `CognitiveNode` schema (core fields) | Fixed. Field names, types, and semantics are immutable within a major version. |
| `NodePayload` interface | `validate()` and `to_content_hash_input()` are the only protocol-layer calls. The protocol NEVER inspects payload internals. |
| Leaf hash construction | SHA3-256 over the canonical field encoding of §5.1.1 with the position-binding preimage of §5.2. Field order, encoding and algorithm are fixed per `hash_version`. |
| Spine Merkle algorithm | SHA3-256 binary Merkle tree with per-version domain prefixes (§5.3) and deterministic leaf ordering by `sequence_index`, selected by `spine_algorithm_version`. |
| `spine_root` semantics | The Merkle root of the Episode's non-ephemeral Segments' leaf hashes in `sequence_index` order (§5.6). |
| `ContentDelta` / `StructuralDelta` structure | Core fields (`pre_root`, `post_root`, `delta_type`) are fixed. |
| Governance rules — every rule defined in §6, §12.4, §19 and §21 | All conforming implementations enforce all protocol-mandatory governance rules. Which rules are mandatory for a given implementation follows from the conformance profiles it claims ([`PROTOCOL-CONFORMANCE.md`](./PROTOCOL-CONFORMANCE.md) §3, §5). |
| Dual Index semantics | `sequence_index` is immutable and in the leaf hash. `tree_leaf_index` is mutable and NOT in the leaf hash. |
| Namespace Firewall | Protocol layer never imports from node-type layers. |

#### 2.5.3 Implementation Space (Differential-Permitted)

| Element | Permitted Variation |
|---------|-------------------|
| `NodePayload` schemas | Each node type defines its own payload schema. The protocol does not constrain payload content beyond the interface contract. |
| Storage adapter | Any conforming ASI implementation. |
| Key management infrastructure | HSM, KMS, software keystore, distributed threshold — implementation choice. |
| Signing algorithms | The protocol specifies the data to be signed, the 32 raw bytes of the commitment (§4.6, §16.4), **and** the registered schemes (§16.6). The registry is extensible by amendment. |
| Transparency log target | Abstract `TransparencyLogAdapter` interface. Implementations choose the log. |
| Counter-signature policy | `min_counter_signatures` is a workspace-level configuration, not a protocol invariant. |
| Logical clock implementation | The protocol requires monotonic logical timestamps; the clock mechanism is implementation-defined. |
| Agent identity representation | The protocol requires an `agent_id` string; the identity system behind it is implementation-defined. A person is named only by an opaque identifier (§4.10.3). |
| Cognitive architecture | BDI, ReAct, chain-of-thought, SOAR, or any other model. The protocol records outcomes, not reasoning mechanics. A reasoner descriptor (§4.10.4) says which reasoner wrote a record, not how it reasoned. |

#### 2.5.4 Cross-Architecture Interoperability Guarantee

Two conforming implementations from different AI architectures MUST be able to:

1. **Verify each other's proofs.** An `InclusionProof` generated by Implementation A is verifiable by Implementation B using only protocol surface primitives.
2. **Traverse cross-node chains.** A proof chain linking nodes across implementations is valid if each link satisfies the leaf hash and spine root constraints.
3. **Agree on node identity.** `node_id` is a stable, architecture-independent identifier.

Interoperability does NOT require that implementations can read each other's payload content — only that they can verify the integrity and provenance of the node structure.

## 3. Architecture

### 3.1 The Three-Layer Model

```
PROTOCOL LAYER — Node-Generic (astp.protocol.*)
  CognitiveNode, CognitiveEdge, NodePayload ABC
  Position-binding leaf hash, Merkle tree, delta records, audit chain
  Governance rules, verification, version vectors
  → No Episode symbols. No episode_id. No session_bounds.

INSTANTIATION LAYER — Node Type Registry
  NodeTypeDefinition, open enum registration
  "episode" ← Phase 1    "signal" ← Phase 2    "agent" ← Phase 2

NODE TYPE LAYER — Type-Specific Extensions (astp.nodes.*)
  EpisodePayload implements NodePayload
  Episode lifecycle state machine
  → Dependency: Node Type Layer → Protocol Layer only. Never reverse.
```

### 3.2 The Namespace Firewall

The protocol layer MUST NOT import from any node-type layer. This boundary is enforced by automated testing (AST scan of all protocol-layer imports). Violations are CI failures, not warnings.

### 3.3 The Dual-Index Invariant

| Index | Type | Mutability | Meaning | In Hash Preimage |
|-------|------|-----------|---------|-----------------|
| `sequence_index` | `int` | **Immutable** | Nth cognitive event in this context | Yes |
| `tree_leaf_index` | `int` | Mutable | Current physical position in Merkle tree | **No** |

This separation enables tree rebalancing without breaking integrity. Changing `sequence_index` is equivalent to rewriting history — it is a protocol violation. Changing `tree_leaf_index` is a structural optimization with no integrity impact.

### 3.4 The Persistence Layer Model

The protocol defines three **persistence layers** — distinct from the code-architecture layering of §3.1. Each persistence layer is a separate cryptographic surface, owned by a distinct authority, and isolated from the others' hash integrity:

| Layer | Contents | Owner | Hash Participation |
|-------|----------|-------|-------------------|
| **Layer 1 — Merkle Spine** | EpisodeNode, IntentionNode, BeliefNode, SignalNode, and other cognitive primitives | Protocol kernel | Hash-chained, witness-signable, authoritative cognitive record |
| **Layer 2 — Episode Content** | Segments, BranchPoints, HITLEventNodes; the Episode spine tree (§5.6) | Protocol kernel | Anchored to Layer 1 via parent references |
| **Layer 3 — Workflow & Execution DAG** | WorkflowDeclaration, ExecutionNode, SkillInvocation, and the five shape types of §21 §15–§16 | Cognitive Implementation Authority (per workspace, per node type — see §21 §3) | **Isolated**: Layer 3 nodes do NOT participate in Spine hash computation. Cross-layer references are by ID only. Their writes are still governed by the Episode lifecycle (G-1; §21 §2). |

**Layer 3 is specified in §21 of this document.** The full Layer 3 surface — node schemas, hash preimage rules, immutability invariants, state machine, sole-writer principle (Cognitive Implementation Authority), and audit event types (§21 §11) — is normatively specified there. This section names Layer 3's existence and position in the persistence model; §21 is the authoritative reference for its semantics.

The two three-layer models — code-architecture (§3.1) and persistence (§3.4) — are **orthogonal**. The code-architecture layering governs what can import what (Protocol → Instantiation → Node Type, never reverse). The persistence layering governs what participates in which cryptographic structure. A given node type (e.g., `WorkflowDeclaration`) sits in the Node Type code-architecture layer AND in Persistence Layer 3 simultaneously; the two memberships describe different properties.

#### 3.4.1 Segment parentage is upward (to the episode), never lateral (to a sibling)

A Segment is Layer 2 content anchored to its Layer 1 `EpisodeNode`: a segment's `parent_node_id` is the **episode's** `node_id`. Segments therefore fan out from their episode — one parent reference each — and their relative order is carried entirely by `sequence_index`, which is immutable, part of the leaf-hash preimage (§5.2), and the key the Merkle spine orders by (§5.4).

There is **no segment→segment parent edge**, and none is needed. A `parent_node_id` pointing at the *preceding* segment would (a) bind a sibling, not the node's origin, into the immutable leaf hash — making "ordering" a hash-committed claim that diverges from `sequence_index` after any out-of-order insert, repair, or rebalance; and (b) hard-code a single successor, which a branch or fork cannot honor (a segment may have more than one successor across branches). Ordering already lives, authoritatively and twice, in `sequence_index` (on the node, in the leaf hash) — a parent chain can only ever be a third, un-hashed copy that is redundant-when-right and wrong-when-divergent.

A conforming implementation materializes this as one ordered containment edge per segment — e.g. `(Episode)-[:CONTAINS {sequence_index}]->(Segment)` — i.e. an ordered fan-out, not a linked list. If an explicit next/prev adjacency is wanted (e.g. for a visualization), **derive it at read time** by ordering on `sequence_index`; do not persist it as authoritative state.

> **Do not confuse this with proof-chain parentage (§16.5.3).** The chain-verification rule `B.parent_node_id == A.node_id` links *distinct cognitive nodes* into a causal proof chain (e.g. episode→episode) and is a cross-node construct. It says nothing about how segments order *within* an episode. Within-episode order is `sequence_index`; cross-node causal order is parent/cross-reference. These are two different uses of `parent_node_id` — keep them separate.

## 4. Data Model

### 4.1 CognitiveNode

The universal protocol primitive.

```
CognitiveNode {
  node_id:          UUID         (unique, immutable)
  node_type:        string       (open enum, validated via registry)
  schema_version:   string       ("2.0.0")
  sequence_index:   int          (IMMUTABLE — cognitive timeline position)
  tree_leaf_index:  int          (mutable — physical Merkle position)
  content_hash:     string       (SHA3-256 of payload)
  authored_by:      string?      (author identifier; NULL only after erasure, §4.9)
  created_at:       datetime     (UTC)
  sealed_at:        datetime?    (null = unsealed)
  parent_node_id:   UUID?        (graph position anchor, IMMUTABLE)
  payload:          dict         (serialized NodePayload)
  leaf_hash:        string?      (computed once at creation, cached)
}
```

**Fields a Segment carries from 8.0.0.** They are stored beside the fields above.

| Field | In the leaf hash (§5.2) | Mutability |
|---|---|---|
| `author_commitment` | Yes | Written once |
| `author_salt_id` | Yes | Written once |
| `descriptor_hash` | Yes | Written once |
| `evidence_hash` | Yes | Written once |
| `author_salt_ref` | No | Nulled on erasure |
| `author_erasure_state` | No | `present`, then `tombstoned` |
| `authored_by` | No | Nulled on erasure |
| `content_hash_form` | No | Written once; names the byte form behind `content_hash` (§4.3.1) |

A NULL `authored_by` is valid only when `author_erasure_state` is `tombstoned`. The author MUST also be erasable from every other stored copy on the Segment, including its payload.

One salt covers all of an author's Segments in an Episode, so erasure is per author per Episode and covers all of those Segments together.

**Mutation rules.** The assignment of §5.2.3 is a single first write of an absent field, not a change to a node. `authored_by`, `author_salt_ref` and `author_erasure_state` are side-channel fields on the footing of §4.8.6, so nulling them in a sealed Episode is permitted for erasure and for nothing else.

### 4.2 CognitiveEdge

A typed, directed edge between cognitive nodes.

```
CognitiveEdge {
  edge_id:          UUID
  edge_type:        string
  source_node_id:   UUID
  target_node_id:   UUID
  source_type:      string
  target_type:      string
  weight:           float
  created_at:       datetime
}
```

### 4.3 NodePayload Interface

Protocol code interacts with payloads through three methods only:

- `validate() -> None` — check type-specific invariants
- `to_content_hash_input() -> bytes` — deterministic byte representation
- `to_dict() -> dict` — serialization for storage

The protocol MUST NOT inspect payload fields directly.

#### 4.3.1 What a Segment's `content_hash` may contain (8.0.0)

For a Segment written under 8.0.0, the `content_hash` preimage MUST NOT contain the author's identity as a field. The leaf is the only binding. Otherwise anyone holding the content could test a guess at the author, and destroying the salt would erase nothing.

- Which form was used is stored in `content_hash_form`. It is outside the preimage: a wrong value can only make a genuine check fail. A Segment without it uses the form its payload type had before 8.0.0.
- The byte form stays the payload type's, and has no prefix in the registry of §5.1.3. The implementation documents it, and a verifier recomputes `content_hash` with no author input.
- A payload type that includes the author today needs a new versioned form beside the old one. The old form stays the definition of existing hashes.
- The rule is not retroactive. An older Segment whose `content_hash` contains its author seals under version 4, but its author cannot be fully erased. The implementation MUST report that when an erasure is requested.
- The reference `SegmentPayload` form is `segment/2`: the canonical JSON (§5.1.2) of `form`, `segment_type` and `content`.

### 4.4 Episode (Phase 1 Node Type)

`EpisodePayload` implements `NodePayload` with fields: title, context_note, episode_type, episode_mode, workspace_id, participants, segment_count, signal_reads.

#### 4.4.1 Episode Lifecycle States

An Episode is in exactly one of the following states. The set is closed: an
implementation MUST NOT persist an `episode_status` outside it.

| State | Meaning |
|-------|---------|
| `CREATED` | Node written; no content committed yet. |
| `ACTIVE` | Accepting segments and signals. The ordinary working state. |
| `PENDING_HITL` | A blocking human-in-the-loop gate is unresolved (§4.6). Advisory gates do not enter this state. |
| `CLOSING` | Closure initiated; final contributions still permitted. |
| `CLOSING_PENDING_SEAL` | All contributions in; grace period active before the record is fixed. |
| `CLOSED` | Closure recorded. Further content is admissible only as a codicil (§4.11). |
| `CRYSTALLIZATION_PENDING` | The crystallization lock is held. A transient state, not a resting one. |
| `CRYSTALLIZED` | A crystallization completed and the episode was left in this state. |
| `SEALING` | Seal in progress. |
| `SEALED` | Sealed; the record is cryptographically fixed. |
| `ARCHIVED` | Retired from active use. Terminal. |

**Crystallization is a fact, not a state.** Whether an episode is crystallized
is determined by the existence of a `CrystallizationDelta`, not by
`episode_status`. An implementation MUST NOT infer crystallization from the
status field. `CRYSTALLIZED` therefore records only that a crystallization
concluded while the episode was in no other pending state; an implementation
MAY instead restore the status the episode held before acquiring the lock,
which is the correct behaviour when crystallizing mid-closure — an episode
being sealed must return to `CLOSING`, not to `CRYSTALLIZED`.

`CRYSTALLIZATION_PENDING` is the one state that blocks all content writes
without being a closure state; see §4.6 and G-18 for the HITL guard that refuses
to enter it.


### 4.5 Segment Metadata: signal_versions_read

Every segment carries an optional `signal_versions_read` field: a list of signal IDs that were visible in the Episode when the segment was written. This enables post-hoc stale-read detection — if a REASONING segment was written while referencing a signal that had already been superseded, the version mismatch is auditable after the fact.

`signal_versions_read` is **side-channel metadata**. It is NOT included in `content_hash` computation. The content hash covers only the segment's actual content; the signal version snapshot is recorded for audit purposes but does not affect integrity verification.

A conforming adapter SHOULD populate `signal_versions_read` at segment write time by querying current signal state for the Episode. Adapters MAY leave it empty if signal tracking is not supported.

### 4.6 HITLEventNode (Phase 4 — Human-in-the-Loop)

A first-class node type representing a human oversight decision within an episode. HITL events have a two-phase temporal structure — the gate is raised (INVOKED), a pending interval occurs, and the human resolves (RESOLVED/TIMED_OUT/ESCALATED).

```
HITLEventNode {
  hitl_event_id:          UUID         (unique, immutable)
  episode_id:             UUID
  hitl_request_id:        string       (FK to operational HITL store)
  schema_version:         string

  // Gate classification
  gate_type:              HITLGateType (APPROVAL_REQUIRED | REVIEW_ADVISORY | ESCALATION |
                                        COMPLIANCE_CHECKPOINT | MODIFICATION_REQUEST)
  status:                 HITLNodeStatus (INVOKED | RESOLVED | TIMED_OUT | ESCALATED)
  requesting_agent:       string

  // Phase 1 — Invocation (immutable after creation)
  invoked_at:             datetime (ms precision)
  timeout_at:             datetime?
  spine_snapshot_index:   int?         (spine state when gate was raised)

  // Phase 2 — Resolution (written on resolution)
  resolved_at:            datetime?
  decision:               HITLDecision (APPROVED | REJECTED | MODIFIED | DEFERRED | ESCALATED)
  resolved_by:            string?      (human principal identifier)
  rationale:              string?
  pending_duration_ms:    int?         (computed: resolved_at - invoked_at)

  // Integrity
  context_hash:           string       (SHA3-256 of invocation context)
  resolution_hash:        string?      (SHA3-256 of resolution payload)
  node_hash:              string?      (see Hash computation below)

  // Cryptographic attestation — a gate raised before 8.0.0
  invocation_signature:   string?      (Ed25519 sig over context_hash, hex-encoded)
  invocation_key_fingerprint: string?  (SHA3-256 of agent public key)
  resolution_signature:   string?      (Ed25519 sig over resolution_hash, hex-encoded)
  resolution_key_fingerprint: string?  (SHA3-256 of human public key)
  key_derivation_version: int?         (§16.2.1: the derivation the signing keys used; 1 when absent)

  // A gate raised under 8.0.0
  hitl_schema:            int?         (2 or 3: the constructions the node uses; 2 when absent)
  context_commitment:     HASH?        (written at invocation)
  rationale_commitment:   HASH?        (written in the resolution transition; NULL if no rationale was given)
  invocation_signatures:  SignatureEntry[]
  resolution_signatures:  SignatureEntry[]

  // A gate raised before 8.0.0, written once by an erasure (§4.9.6); outside every hash
  context_hash_v2:        HASH?
  resolution_hash_v2:     HASH?

  // Outside every hash; cleared by erasure (§4.9)
  context_json:           string?
  context_salt:           bytes?
  rationale_salt:         bytes?       (rationale itself is the field above)
}
```

**Hash computation, gates raised under 8.0.0.** Each phase has a list of signatures in place of one signature and one fingerprint, and the context and rationale enter as salted commitments, so that both can be erased.

```
SignatureEntry { signature_scheme, public_key, signature, key_derivation_version }

text_commitment = SHA3-256( "HITL_TEXT:v1:" ‖ UUID(hitl_event_id) ‖ STRING(field) ‖ BYTES(salt) ‖ STRING(content) )
context_hash    = SHA3-256( "HITL_CONTEXT:v3:" ‖ UUID(hitl_event_id) ‖ STRING(hitl_request_id) ‖ UUID(episode_id)
                            ‖ STRING(gate_type) ‖ STRING(requesting_agent) ‖ TIMESTAMP(invoked_at)
                            ‖ HASH(text_commitment of context_json) )
resolution_hash = SHA3-256( "HITL_RESOLUTION:v3:" ‖ UUID(hitl_event_id) ‖ STRING(decision) ‖ STRING(resolved_by)
                            ‖ TIMESTAMP(resolved_at) ‖ HASH|NULL(text_commitment of rationale) )

signature_entry = SHA3-256( "SIGNATURE_ENTRY:v1:" ‖ HASH(signed_hash) ‖ STRING(signature_scheme)
                            ‖ BYTES|NULL(public_key) ‖ BYTES(signature) ‖ UINT|NULL(key_derivation_version) )
node_hash       = SHA3-256( "HITL_NODE:v3:" ‖ HASH(context_hash) ‖ HASH(resolution_hash)
                            ‖ LIST(HASH invocation entries, bytewise) ‖ LIST(HASH resolution entries, bytewise) )
```

Rules for signatures:

1. Signing stays optional. An empty list states that the phase was not signed. A list that is not empty has at least one post-quantum entry. Every entry MUST verify. The phase is invalid if any entry is invalid, otherwise "not checked" if any entry uses an unimplemented scheme, and otherwise valid. All keys in one phase belong to one signer. `public_key` is NULL only in an excluded entry of a renewal (§16.7). `hitl_schema` on the node, `2` or `3`, names the constructions it uses; an absent value reads as `2`.
2. **The Episode root commits the signatures** of every gate that is concluded at the seal. Once the root is anchored, hashes alone show that they existed by then, and they need no renewal. A gate still `INVOKED` at the seal is not in the manifest (§5.7.1), so its signatures are renewed like any other (§16.7).
3. `context_hash` and `resolution_hash` are version 3. Each phase's signatures sign that phase's hash. A resolution signature is written in the same single transition as the resolution (G-17).
4. A gate raised earlier keeps `HITL_NODE:v2:` and both version 2 phase hashes, its single signature and its fingerprint, even if it is resolved later.

Rules for the text:

1. `field` is `context_json` or `rationale`, and `content` is its UTF-8 text. Each has a random 32-byte salt of its own. There is no plain form.
2. The commitments are stored on the node, are written once, and are hashed. The context's salt and commitment are written at invocation, and the rationale's in the resolution transition, each before its phase is signed. The two texts and two salts may stay on the node as properties outside every hash. An empty rationale is stored as NULL.
3. `resolved_by` stays in the preimage. It is an opaque identifier (§4.10.3).
4. **Erasure** destroys the salt first, then the text, in every stored copy, the operational HITL store included, and then writes the tombstone. A request that reaches a gate still `INVOKED` is accepted and reported as pending, and is carried out when the gate concludes, because it cannot be concluded without its context. The conformance claim states the longest timeout a gate can have. It is witnessed by a `gate_text` tombstone, carried as §4.9.2 says. No hash, signature or root moves. G-17 permits clearing the two texts and two salts on a concluded gate, and nothing else.
5. **The seal never needs the text.** It computes both phase hashes from the stored fields and commitments (§5.7.1).
   - Where a text and its salt are present, the seal and the verifier recompute the commitment. The seal MUST refuse on a mismatch. A verifier reports "text does not match its commitment", and still checks the hashes and signatures on their own.
   - Where the text is absent, a verifier reports "content no longer available" if a tombstone exists, and "content missing, no erasure recorded" if none does. Neither is an integrity failure.
6. The gate, its decision, its times and its signatures survive. A non-NULL commitment still shows that a rationale was given.
7. No audit record or other hashed record may carry either text. It carries the commitment.

**Hash computation (5.0.0), gates raised before 8.0.0.** The three constructions are those of the version 2 member row of §5.7.1, built from the field encoding of §5.1.1, each under its own prefix in the §5.1.3 registry:

- `context_hash = SHA3-256("HITL_CONTEXT:v2:" ‖ STRING(hitl_request_id) ‖ UUID(episode_id) ‖ STRING(gate_type) ‖ STRING(requesting_agent) ‖ TIMESTAMP(invoked_at) ‖ STRING(context_json))`
- `resolution_hash = SHA3-256("HITL_RESOLUTION:v2:" ‖ UUID(hitl_event_id) ‖ STRING(decision) ‖ STRING(resolved_by) ‖ TIMESTAMP(resolved_at) ‖ STRING|NULL(rationale))`
- `node_hash = SHA3-256("HITL_NODE:v2:" ‖ HASH(context_hash) ‖ HASH(resolution_hash))`

`node_hash` so computed is the structural-manifest member hash of a concluded event (§5.7.1). A version 2 seal computes it from the event's **stored fields** at seal time; it does not read a stored hash value, and an event stored without the fields the construction needs (its `context_json`, for one) cannot be sealed under version 2 (§15). The exception is a field cleared by an erasure under 8.0.0: that phase uses the hash the erasure stored (§4.9.6).

**4.x constructions (retained).** Events written under 4.x carry `context_hash = SHA3-256("HITL_CTX:" || request_id || episode_id || gate_type || agent || invoked_at || context_json)`, `resolution_hash = SHA3-256("HITL_RES:" || event_id || decision || resolved_by || resolved_at || rationale)` and `node_hash = SHA3-256("NODE:" || context_hash || resolution_hash)`, `||` being the 4.x text concatenation. They are retained as the definitions of those stored values and are never reused (§5.1.3); `NODE:` was shared with the 4.x Merkle interior node and the version 1 Episode root, a reuse 5.0.0 removed. No 4.x seal commits to any of them (§5.6, retained form).

**Two-layer signing model.** The scheme is Ed25519 for a gate raised before 8.0.0, and a registered scheme (§16.6) for one raised under it:

1. **Agent invocation signature:** `Sign(agent_private_key, bytes.fromhex(context_hash))` — proves the agent created the gate.
2. **Human resolution signature:** `Sign(human_private_key, bytes.fromhex(resolution_hash))` — proves the human made the decision.

Both use the HKDF key hierarchy (§16.2) with `entity_type` parameter distinguishing agent from user key derivation paths.

**HITL_GATE edge:**

A directed edge from Episode to HITLEventNode with properties:
- `gate_type`: Classification of the HITL gate
- `blocking`: Boolean — whether the gate blocks episode progression
- `dependency`: `"BLOCKS"` (approval required) or `"FOLLOWS"` (advisory review)

**Spine participation:**

A resolved HITL event's `node_hash` is the record of the human decision. It is **not** a spine leaf: the spine is the Episode's non-ephemeral Segments and nothing else (§5.6), and resolving a gate does not change the spine root. Under `spine_algorithm_version` 2 and later a concluded event — `RESOLVED`, `TIMED_OUT` or `ESCALATED` — is a structural-manifest member, so its `node_hash` is committed into the Episode root and removing it changes that root (§5.7.1); an event still `INVOKED` is not a member. Under `spine_algorithm_version` 0 and 1 no sealed root commits to HITL events; §5.6 (retained form) states what that means for a verifier of a 4.x seal.

**Crystallization guard:**

An episode in `PENDING_HITL` status (blocking HITL gate open) cannot be crystallized. `acquire_crystallization_lock()` queries for unresolved HITLEventNode nodes before acquiring the lock. This is a hard protocol invariant — an episode with an outstanding human decision is an open episode.

**Advisory gates and CONDITIONALLY_VALID:**

Segments written while a `REVIEW_ADVISORY` gate is pending are tagged with `pending_hitl_ref` (the HITLEventNode ID). These segments are `CONDITIONALLY_VALID` — included in the spine but with a governance caveat. The advisory gate does not block episode progression.

**HITLEventNode is the only node type that permits post-creation mutation** — but only during the INVOKED → RESOLVED transition. Clearing erased text and salts (above) and the first write of an absent author commitment on a Segment (§5.2.3) are not changes to what a node claims. All other transitions are immutable. This exception is enforced by G-17.

**Escalation concludes the gate.** `ESCALATED` is a terminal status: the resolution recorded is the escalation decision, and any further deliberation happens at a distinct gate raised with the higher authority, which references this one. `ESCALATED` and `RESOLVED` MUST remain distinguishable — whether a human decided here or passed the decision up is a fact about how the gate concluded — and a resolution writer MUST NOT record an escalation as `RESOLVED`.

**Timeout is a recorded event.** `TIMED_OUT` is a valid terminal status treated as implicit rejection. Orphaned pending decisions are not permitted — all HITL invocations must specify a timeout policy.

### 4.7 AttachmentNode

External content injected into an Episode's context — a file, an image, a
transcript, a fetched page — recorded so that the injection is verifiable after
the fact.

The protocol's concern is narrow: an Episode's reasoning was influenced by
content the Episode does not itself contain, and the record must show *what*
that content was, in a form that detects later change. Everything else about
the artifact is an implementation matter.

```
AttachmentNode {
  attachment_id:  UUID
  episode_id:     UUID
  content_hash:   string       (SHA3-256 of the attached content)
  media_type:     string?      (IANA media type, e.g. "image/png")
  content_ref:    string?      (implementation-defined locator)
  attached_by:    string       (agent_id or user_id)
  attached_at:    datetime
  schema_version: string
}
```

**Kind is a property, not a node type.** A document, an image and an audio file
are one node type distinguished by `media_type`. Defining separate node types
per artifact kind would contradict §1 — the protocol is agnostic to node type —
and would require a protocol revision for every new format an implementation
wants to attach.

**`content_hash` is over the attached content as received**, not over any
extraction of it. Text pulled out of a PDF is a derived representation; hashing
it would prove the extraction unchanged while leaving the PDF unverified.
Implementations that store an extraction MUST keep it separate from the hashed
content.

**`content_ref` is implementation-defined**, exactly as on a Segment.
The protocol does not constrain locator schemes and MUST NOT be read as
endorsing any particular storage or vendor.

An implementation MAY carry additional fields on its own attachment records —
original filename, byte size, source system, retrieval URL. Those are
implementation surface. They MUST NOT be relied upon by a verifier, and their
absence MUST NOT affect conformance.

Attaching produces an `ATTACHMENT_COMMIT` ledger entry (§12.4.1).

**What the seal covers.** Under `spine_algorithm_version` 3 and later an attachment that was provided to an agent is a context entry (§4.8) and a member of the context manifest (§5.7.3): its presence is committed by the Episode root, and adding or removing one after the seal changes that root. Under versions 0–2 an AttachmentNode is a member of no root component: `content_hash` detects substitution of the bytes, and nothing detects addition or omission after the seal — retained as the property of those constructions. An `AttachmentNode` that was attached but never provided to an agent is still not a manifest member: the manifest commits what agents were given, not what the Episode holds.

`AttachmentNode` itself is unchanged. The context entry references it by `attachment_id` (provenance, outside the entry preimage) and carries its own commitment to the bytes as provided.

### 4.8 ContextEntryNode

A stored node recording one provision of external content to one agent — or one attempted provision whose content was not captured. Kind is a property, not a node type (§4.7's rule, one level up): one node type, `entry_type` discriminates.

```
ContextEntryNode {
  entry_id:                        UUID
  episode_id:                      UUID
  entry_type:                      "attachment" | "retrieval" | "external" | "tool_output"
  provided_to:                     string        (agent_id whose context received it)
  provided_at:                     datetime
  provided_before_sequence_index:  int?          (§4.8.2 — the spine position the provision preceded)
  capture_state:                   "captured" | "declared_incomplete"
  content_hash:                    HASH?         (§4.8.3; NULL when declared_incomplete)
  salted:                          bool          (which construction produced content_hash; false when declared_incomplete)
  verifiability_at_seal:           "verifiable" | "attested" | null   (null when declared_incomplete)
  media_type:                      string?       (IANA media type of the bytes as provided)
  source_version_hash:             HASH?         (§4.8.1)
  resolves:                        UUID?         (entry_id of the declared_incomplete entry this entry fills — §4.8.5)
  schema_version:                  string

  // provenance and content plane — outside the preimage; see §4.8.6
  source_ref:                      string?
  content_ref:                     string?
  salt_ref:                        string?
  erasure_state:                   "present" | "tombstoned"
}
```

#### 4.8.1 Entry types

| `entry_type` | What was provided | `source_ref` (provenance) | `source_version_hash` |
|---|---|---|---|
| `attachment` | An `AttachmentNode`'s content, as provided | `attachment_id` | NULL |
| `retrieval` | Content from a knowledge source the implementation controls — a Segment of another Episode, a document store, an index | the source's identifier (a `node_id`, a document key) | a hash identifying the **version** of the source that was read (its `content_hash`, its Episode root, a snapshot digest) — so "the September 1 guidance, not the September 10 bulletin" is a claim of the entry |
| `external` | Content from a source the implementation does not control — a web page, a third-party API | the URI or endpoint, and the fetch metadata the implementation keeps (status, ETag, Last-Modified) | NULL (an external pointer cannot be re-resolved to a version) |
| `tool_output` | The rendering of a Layer 3 `SkillInvocation`'s `output_result` that entered context (§21) | the `SkillInvocation.node_id` | the `SkillInvocation.content_hash` — binding the invocation record, which committed the result once, at Layer 3 |

A `SkillInvocation` is committed when its result was produced *by* the agent's action; a context entry is committed when content was provided *to* the agent's context. A pricing-engine call is both — one invocation, one entry, an explicit hash-bound reference between them. A static attachment is only the latter. Nothing is committed twice under the same claim.

#### 4.8.2 The spine-position binding

`provided_before_sequence_index` is the `sequence_index` of the first non-ephemeral Segment authored by `provided_to` after `provided_at`, or NULL if none had been written when the Episode sealed. It is what makes an entry mean *then*: an agent traversing the Episode later — or a verifier reconstructing what the agent knew when it wrote Segment *n* — reads the entries whose bound position is ≤ *n*. It is a claim of the entry and is in its preimage. It is not an ordering key of the manifest (§5.7.3), exactly as a Segment's `sequence_index` is in its leaf preimage and not re-derived from any set.

#### 4.8.3 The content commitment — two constructions, one bit

`content_hash` is over the bytes **as provided** — what entered context after any chunking, extraction or formatting — never over the source artifact (§4.7's rule applies to the provided form: an extraction is hashed as what it is, the thing the agent was given).

```
plain    content_hash = SHA3-256( "CONTEXT_CONTENT:v1:"        ‖ BYTES(content) )
salted   content_hash = SHA3-256( "CONTEXT_CONTENT_SALTED:v1:" ‖ BYTES(salt) ‖ BYTES(content) )
                        salt: 32 bytes from a CSPRNG at write time, stored at salt_ref,
                        in a namespace separate from the content's
```

`salted` records which construction was used and is in the entry preimage. The **pointer** to the salt is not (§4.8.6): erasure destroys the salt and nulls the pointer, and the entry's preimage does not move. A plain-hashed entry cannot later present itself as salted, nor a salted one as plain — the bit is sealed.

**When salting is required — G-42.** Content that is personal data and low-entropy — a value whose space of possibilities is small enough that a commitment to it confirms a guess: an identifier, a date of birth, an account number, a short structured field — MUST commit through the salted construction. A plain commitment to such content is a disclosure that survives its own deletion. High-entropy content (a document, a transcript, an image) MAY commit plain; the implementation classifies at write time (§4.9.1) and the classification's quality is the implementation's residual risk (§4.9.5).

#### 4.8.4 Verifiability at seal

A captured entry is `verifiable` at seal if a copy of the provided bytes was retained (at `content_ref`) and re-hashes to `content_hash` (with the salt, for a salted entry); `attested` if the commitment was made and no retained copy existed at seal. Retention is RECOMMENDED, not required: an implementation may be obliged not to retain (copyright; personal data in a fetched page). What is required is the declaration — an implementation MUST NOT report an `attested` entry as verified.

The field is fixed at seal. A retained copy later erased under §4.9 does not change it; the tombstone records the erasure, and a verifier reading `verifiable` with a `tombstoned` erasure state knows exactly what happened and when.

For an `external` entry the `source_ref` URI is provenance the seal deliberately does not vouch for: a verifier MUST NOT re-fetch it and treat a difference as an integrity failure. The entry proves *these bytes entered this agent's context at this time, tagged with this provenance*; it proves nothing about what the source serves now.

#### 4.8.5 Declared-incomplete entries and append-only repair

An implementation that attempted a provision and could not capture its content writes the entry with `capture_state = declared_incomplete`, `content_hash = NULL`, and whatever provenance it holds (the query, the result count, the source). It is a positive member of the manifest: the gap is committed with the same tamper-evidence as content, and a silent hole is impossible by construction.

An Episode can seal over any number of declared-incomplete entries; it is not claiming a completeness it lacks. **It cannot seal over an undeclared one**: an entry whose write did not complete blocks the seal until the write completes — as `captured` if the content is still in hand, as `declared_incomplete` if not (G-41). Completing an incomplete write is not rewriting history.

A declared-incomplete entry is never mutated. If its content is recovered later, a **new** entry is written at the current position with `resolves = <the incomplete entry's entry_id>`; the incomplete entry stays exactly as sealed — permanently true that at seal time the content was not held. Resolution is a relationship between two entries, discoverable by following `resolves`, never a state change on the old one. The resolving entry's preimage binds the resolved entry's hash (§5.7.3), so the relationship is itself committed.

#### 4.8.6 Side-channel fields

`source_ref`, `content_ref`, `salt_ref` and `erasure_state` are outside the entry preimage and outside every root, on the footing of §11's access counters. `content_ref` and `salt_ref` are nulled by erasure (§4.9); `erasure_state` records it; `source_ref` is provenance. None of them can be used to alter a sealed claim, and none is needed to reproduce one.

### 4.9 Erasure — content plane and tombstone

#### 4.9.1 Classification at write time

An implementation classifies each captured entry's content at write time as personal data or not, and as low- or high-entropy (`pii_classification`, an implementation field). The classification selects the construction (§4.8.3, G-42). Automated detection is out of scope for the protocol; the classifier is the implementation's and its quality is the implementation's residual risk (§4.9.5). Persistence-coefficient tagging and inference-residue quantification (Episode `531a045b`) are instruments an implementation may place above this classification; the protocol does not define them.

#### 4.9.2 The erasure operation

One operation covers every kind of erasure: a context entry, an author, a reasoner component, a Segment's content and a gate's text. The seal commits to hashes and never to content, so erasure moves no sealed preimage. `content_hash`, `salted`, `verifiability_at_seal`, every entry hash, leaf hash, manifest hash and Episode root are unchanged. G-1 and §5.8's re-seal prohibition are preserved, not excepted. Afterwards a salted commitment cannot be opened or tested against a guess. A plain one is exactly as open to guessing as it always was, which is why G-42 forbids the plain form where erasure may be owed.

**Where the tombstone goes:**

| Episode state | Carrier | Bound by |
|---|---|---|
| Any state in which G-1 allows a Segment, in an Episode on seal version 4 | A non-ephemeral Segment, `node_type` `erasure_tombstone`, whose `content_hash` is the tombstone hash. It is written on the main spine, never on a branch that could be abandoned. | The seal |
| The same states, in an Episode on seal version 1 or 3 (§5.8.2) | A codicil, once the Episode is `CLOSED`. The destruction does not wait for it, and the witness is reported as pending. | The codicil chain |
| `CLOSED`, `SEALED`, `ARCHIVED` | A codicil | The codicil chain |
| `CLOSING_PENDING_SEAL`, `CRYSTALLIZATION_PENDING`, `SEALING`, and any state not named here | None yet. The erasure starts and destroys as usual. Only the tombstone waits, until the state allows a carrier. | — |

**Running it.** An erasure is reported as done only when all of its steps are done. If it is interrupted, it is completed, never undone; storing the tombstone's fields first is what makes that possible. The steps are given here for an author, whose name is nulled in every stored copy on that author's Segments and codicils and whose Segments are marked in `author_erasure_state`:

1. **Start.** One indivisible write to the authoritative structural store, which declares the intent directly there, stores the tombstone's fields and the ledger entry `CONTENT_ERASE` (§12.6), retires the author's salt, and clears the stored copies. From then on nothing listed is served. Any record of any kind that still names the retired salt is refused in the write that would commit it, so the tombstone's list is final. Content already stored for a refused record MUST be destroyed. If the author wrote anything between the list being made and the start, under any salt, the start fails and is tried again. After one failed start the implementation holds that author's writes until the erasure has started. The same write sets `author_check` (§16.4.3) on each existing witness record on a node by that author, because nobody can make that comparison afterwards. A record marked `self` names the author, so it is cleared like any other copy of the name: `witness_id`, `public_key`, `public_key_fingerprint` and `signature` become NULL and the commitment stays. It then no longer recomputes, which is right for a record that was never valid.
2. **Eraser.** If the eraser is the erased author, their new salt is drawn before the start and takes force with it.
3. **Order.** Salts are destroyed first, then content, then any copy left in other stores, then the tombstone is appended. The run is ordered and is always finished; it is not one atomic write. Each step may be repeated. A store that cannot be reached has not destroyed anything. **A tombstone means that every earlier step is finished.**
4. **Resuming.** Once started, an erasure only goes forward. The tombstone's identifier is also its carrier's. A repeat looks for that carrier among Segments and codicils alike, whatever state the Episode is now in, and never writes a second. The carrier's kind follows the Episode's state at the time of the append.
5. **Seals.** A seal may start in mid-erasure, and an erasure during a seal. The seal reads commitments only, so nothing it commits depends on how far the erasure has gone. The tombstone then waits and goes in a codicil. Until it is there the `CONTENT_ERASE` entry stays `PENDING`, however long that takes, and a verifier reports an erasure in progress.
6. **Names.** Whatever is kept to resume the operation, and every ledger entry it makes, MUST NOT hold the erased name after it is done.
7. **What was achieved.** This is reported for each Segment. One that never had an author salt, or whose `content_hash` may contain its author, is reported as "name removed, hash still open to guessing", never as erased.
8. **Codicils before 8.0.0.** Their `author` is cleared. No hash covers it: they have no chain, and an adoption record (§4.11.3) lists only identifiers, content hashes and times. Their content stays on the node and is outside the operation.

**Pending, never refused.** An erasure that cannot run yet, as for the text of an open gate (§4.6), or cannot be witnessed yet, is reported as pending. It is not refused because of the state its Episode or gate is in.

Every other `target_kind` uses the same operation, with its own content and salt in place of the author's. For a context entry it nulls `content_ref` and `salt_ref` and sets `erasure_state` to `tombstoned`.

**An erased author who writes again** in the same Episode gets a new salt. A verifier cannot compare the two commitments and reports them as "not comparable", never as different authors. That it cannot link them is the intended result of the erasure.

#### 4.9.3 ErasureTombstone

**Version 2 (current):**

```
tombstone_hash = SHA3-256( "ERASURE_TOMBSTONE:v2:"
                 ‖ UUID(tombstone_id) ‖ UUID(episode_id)
                 ‖ STRING(target_kind) ‖ UUID|NULL(entry_id) ‖ HASH|NULL(target_hash) ‖ LIST(UUID)(segment_ids)
                 ‖ TIMESTAMP(erased_at) ‖ STRING(erasure_authority) ‖ STRING(erasure_request_id)
                 ‖ HASH(erased_by_commitment) ‖ HASH|NULL(erased_by_salt_id) )
```

| `target_kind` | `entry_id` | `target_hash` | `segment_ids` |
|---|---|---|---|
| `context_entry` | The entry | Its `entry_hash` | Empty |
| `author` | NULL | The destroyed salt's `salt_id` | Every Segment by that author, ascending |
| `component` | NULL | The destroyed salt's `salt_id` | Empty |
| `segment_content` | NULL | The Segment's `content_hash` | That one Segment |
| `gate_text` | The `hitl_event_id` | The erased text's commitment. For a gate raised before 8.0.0, which has none, the version 2 hash of the phase the cleared field belongs to (§4.9.6). | Empty |

- **Seal version 3 or lower.** This covers every Episode sealed before 8.0.0, and one that is on version 1 or 3 under §5.8.2. Its Segments have no author salt. The erasure nulls `authored_by`, lists them in `segment_ids`, and `target_hash` is NULL. If the author also wrote codicils in the chain there, those have a salt, and `target_hash` is its `salt_id`.
- **Who erased.** The eraser is named by a commitment, so the tombstone does not name a person in a hash. It uses that person's one salt in the Episode. If that is the salt being destroyed, a new one is drawn first, so the record does not reveal that the eraser is the erased author. The Segment or codicil that carries the tombstone is then written under the new salt, and is outside the erasure.
- **Components.** A tombstone is required for a salt confined to one Episode, which every personal-data salt is. Destroying a wider confidentiality salt has no witness.
- **`erasure_authority`** names the obligation invoked, for example "GDPR-Art17" or "CCPA-1798.105".
- **Edge.** `TOMBSTONE_WITNESSES`, from the carrying node to the erased one.

**Version 1 (retained).** The definition of tombstones written before 8.0.0, each the content of an unchained codicil:

```
ErasureTombstone {
  tombstone_id, episode_id, entry_id, entry_hash, erased_at, erasure_authority, erasure_request_id, erased_by
}
tombstone_hash = SHA3-256( "ERASURE_TOMBSTONE:v1:" ‖ UUID(tombstone_id) ‖ UUID(episode_id) ‖ UUID(entry_id)
                           ‖ HASH(entry_hash) ‖ TIMESTAMP(erased_at) ‖ STRING(erasure_authority)
                           ‖ STRING(erasure_request_id) ‖ STRING(erased_by) )
```

#### 4.9.4 Erasure of a Segment's content

The same discipline applies to a Segment: its content lives behind `content_ref`; `content_hash` and the leaf hash are in the spine and never move. There is no salted form of a Segment's `content_hash` (§5.6, stated as a property): the `node_id` in the leaf preimage is what protects a published leaf list, not the content hash. A future amendment may address Segments carrying low-entropy personal data; §4.9.5 records it. The erasure is witnessed by a `segment_content` tombstone.

#### 4.9.5 Known limitations of the context commitment

- **Classification is only as good as the classifier.** `pii_classification` is set at write time; a low-entropy value classified as high-entropy gets a plain, reversible commitment. This is the principal residual risk and belongs in the implementation's conformance declaration.
- **Segments** carrying low-entropy personal data are not given a salted construction here (§4.9.4).
- **Verifiability of salted entries needs the salt.** Independent verification of an un-erased salted entry requires disclosure of that one entry's salt to the verifier — the inherent trade of "verifiable by anyone" against "truly deletable," made per entry rather than per Episode.
- **Nothing is retroactive.** No existing seal gains a context manifest; no record is re-sealed; the 4.x and 5.x constructions are retained as the definitions of the seals made under them.

#### 4.9.6 Limits of author erasure

Destroying the salt removes the author from the Segments. These places still hold a person's identity inside a hash. In a record written under 8.0.0 it is an opaque identifier (§4.10.3), and destroying the link from it to the person is what separates them:

| Place | Field | In the Episode root |
|---|---|---|
| Human gate raised before 8.0.0 (§4.6) | `resolved_by`, and any name in `rationale` or `context_json` | **Yes** |
| Human gate raised under 8.0.0 (§4.6) | `resolved_by`, `requesting_agent` if it identifies a person, and the signer's `public_key` | **Yes** |
| Aside (§19.4) | `initiated_by_human` | No |
| Audit record (§8.1) | `human_actor`, and `agent_id` or `session_id` if they identify a person | No |
| Witness record (§16.4.2) by someone else | `witness_id`; the record also carries the public key. An `author_check` of `not_self` tells a reader one person who the erased author is not. | No |
| Codicil written before 8.0.0 (§4.11.3) | Any name in its content, which is stored in plain | No |
| Layer 3 nodes and their audit events (§21) | `declared_by`, `agent_id`, `invoked_by`, where one identifies a person | No |
| Context entry tombstone written before 8.0.0 (§4.9.3) | `erased_by` | No |

In a gate raised before 8.0.0 `rationale` and `context_json` enter their preimages as text, with no content hash in between, so they cannot be erased as content. An implementation MUST report the limits that apply when an erasure is requested. The gate's texts are cleared from the store all the same, and so is its `resolved_by` when that person is erased. Its version 2 hashes can then no longer be computed, so:

- Each cleared field has a `gate_text` tombstone, whose `target_hash` is the version 2 `context_hash` (for `context_json`) or `resolution_hash` (for `rationale` and `resolved_by`). The erasure's start computes that hash from the stored fields. It writes it to `context_hash_v2` or `resolution_hash_v2` on the node, which are outside every hash. The stored `context_hash` and `resolution_hash` are not changed, because a gate raised under 4.x holds 4.x hashes there, and its signatures are over them.
- Where the phase's version 2 value is already stored, a later erasure on that phase uses it as its `target_hash` and computes nothing. The value is stored in the write that starts the erasure, before any field is cleared.
- From the start on, a seal or verifier takes that phase's hash from the stored version 2 value. It does so only where such an erasure has started for that gate and hash; every other phase is still computed from its fields. The member hash (§5.7.1) is therefore the same before and after.
- A verifier reports the member as "not recomputable, text erased". A tombstone names the phase and not the field, so where both `rationale` and `resolved_by` were cleared, the two tombstones do not say which is which. Where no erasure accounts for a missing field, the gate is one that cannot be sealed under version 2 or later (§5.8.2).
- While the gate is `INVOKED` the erasure does not start. The request is accepted and reported as pending, as in §4.6.

`author_salt_id` survives. The name is gone, but which Segments one author wrote in that Episode remains visible.

An author who erases themself and writes on does so under a new salt. Their later Segments share it with the tombstone, so a reader can link those Segments to whoever requested the erasure.

A name written in a Segment's own text is content, and is erased as content (§4.9.4).

### 4.10 Author and Reasoner

A sealed Segment binds who wrote it and what its runtime declared about the reasoner that wrote it. A descriptor proves what was declared at commit and that it has not changed since. It does not prove that the declaration was true, or that the named model ran.

#### 4.10.1 Salts

```
salt_id = SHA3-256( "COMMITMENT_SALT_ID:v1:" ‖ BYTES(salt) )        salt: 32 bytes from a CSPRNG
```

- Two salted commitments are comparable only when their `salt_id`s are equal.
- `salt_id` is hashed and survives the salt's destruction. The pointer to the salt is side-channel, stored apart from the value, as in §4.8.6.
- Where a commitment is set, `salt_id` is NULL if and only if the plain construction was used, so no separate `salted` bit is needed. Where there is no commitment, `salt_id` is NULL.
- A salt's scope is its unit of both comparison and erasure. An author salt covers one author in one Episode (§4.10.2). A component salted as personal data uses a salt confined to one Episode and shared with nothing else. The scope of a confidentiality salt is the implementation's choice.
- This does not cover the context entry salts of §4.8.3, which are drawn per entry and have no identifier.

#### 4.10.2 Author commitment

```
plain   = SHA3-256( "AUTHOR_COMMITMENT:v1:"        ‖ STRING(authored_by) )
salted  = SHA3-256( "AUTHOR_COMMITMENT_SALTED:v1:" ‖ BYTES(salt) ‖ STRING(authored_by) )
```

1. Every Segment under the version 3 leaf has an author commitment. It is never NULL.
2. **The salted form is the default.** The plain form is allowed only when the author is known to be an `agent` or `system` and its identifier is not personal data. A `human` author MUST be salted: a leaf with a NULL `author_salt_id` MUST name a descriptor whose `author_kind` is `agent` or `system`, and otherwise fails verification.
3. An author salt is used for one author in one Episode. It groups that author's Segments within the Episode and links nothing across Episodes. An author who writes again after being erased draws a new salt. Commitments under different `salt_id`s are "not comparable", never "different authors". Once an author is erased, the check in G-12 that a witness is not the author reads "not checkable", never invalid, unless the erasure recorded its result (`author_check`, §16.4.3).
4. An author salt MUST NOT be used for a component. Destroying it must erase one author and nothing else.
5. **Older Segments.** The commitment is computed from the stored `authored_by` and assigned as §5.2.3 says. Their author's kind was never recorded, and they have no descriptor, so the salted form is always used.
6. **New Segments.** The salt is drawn within the commit of that author's first Segment in the Episode.

#### 4.10.3 People are named by identifier

This applies to every field in the protocol that identifies who did something, in every layer, including audit records, HITL events, witness records and Layer 3.

1. In a record written under 8.0.0, a person MUST be named by an opaque identifier. It MUST NOT be a name, email address, account handle or other value that identifies the person by itself.
2. The identifier MUST NOT be derived from such a value. A hash of an email address can be tested against a guess.
3. The link from identifier to person is kept outside the protocol's records. Destroying it is part of erasing that person. A public key identifies its holder too, so its entry in the key registry is part of the link.
4. An implementation documents how it assigns identifiers. A verifier cannot tell an opaque identifier from a name, so this is a declared obligation and not a check on the record.
5. An identifier still groups what one person did. That is why an author commitment is salted as well (§4.10.2 rule 2).
6. Fields that name a thing or give a reason code, such as the Layer 3 names listed in §21 §14 and `trigger_context` and `explicit_reason` in audit records, MUST NOT name a person either.
7. Agents and systems may be named directly. Records written before 8.0.0 do not change.

#### 4.10.4 Reasoner descriptor

```
ReasonerComponent {
  component_type:  string
  capture_state:   "captured" | "absent" | "declared_incomplete"
  digest_scheme:   string?     (weights and adapter only)
  strength:        "verifiable" | "attested" | null
  commitment:      HASH?
  salt_id:         HASH?
}
ReasonerDescriptor {
  descriptor_hash: HASH        (its key)
  author_kind:     "agent" | "human" | "system"
  components:      ReasonerComponent[]
}
```

```
plain   = SHA3-256( "REASONER_COMPONENT:v1:"        ‖ STRING(component_type) ‖ STRING|NULL(digest_scheme) ‖ BYTES(value) )
salted  = SHA3-256( "REASONER_COMPONENT_SALTED:v1:" ‖ STRING(component_type) ‖ STRING|NULL(digest_scheme) ‖ BYTES(salt) ‖ BYTES(value) )

component_hash  = SHA3-256( "REASONER_COMPONENT_ENTRY:v1:" ‖ STRING(component_type) ‖ STRING(capture_state)
                  ‖ STRING|NULL(digest_scheme) ‖ STRING|NULL(strength) ‖ HASH|NULL(commitment) ‖ HASH|NULL(salt_id) )
descriptor_hash = SHA3-256( "REASONER_DESCRIPTOR:v1:" ‖ STRING(author_kind) ‖ LIST(HASH component_hash) )
```

The list is ordered by `component_type`, bytewise on its UTF-8 form. A type appears at most once.

**Component types.** The first six are the core types.

| `component_type` | `value` |
|---|---|
| `model_identifier` | UTF-8 text the runtime used to select the model |
| `instructions` | The standing instructions as the runtime holds them before insertion, with placeholders unexpanded |
| `tool_definitions` | Canonical JSON (§5.1.2) |
| `sampling_parameters` | Canonical JSON (§5.1.2) |
| `base_weights` | Digest of the weights as loaded, under `digest_scheme` |
| `adapter` | Digest of the adapter as loaded, under `digest_scheme` |
| `quantization` (optional) | UTF-8 text |
| `inference_runtime` (optional) | UTF-8 text |
| `model_reported` (optional) | Canonical JSON (§5.1.2): the sorted list of distinct names the serving side returned for the calls behind the record, a list even when there is one |

An implementation MAY add types under its own namespace, written `namespace/name`. Digest schemes are registered names, because sharded and quantised files have no single obvious digest.

`model_identifier` is the name used to select the model, and `model_reported` the name that came back. An alias that is silently moved shows as a change in the second and not in the first.

**Digest scheme registry.** Two digests are compared only under the same scheme. The first entry is `file-set-sha3-256`:

```
file-set-sha3-256 = SHA3-256( "WEIGHTS_FILE_SET:v1:" ‖ LIST(STRING path) ‖ LIST(HASH file_hash) )
```

- It covers every file that holds weight tensors of the loaded model, and no other. Configuration and tokenizer files are left out. Which files count depends on the files loaded and not on the runtime. A release that ships two weight formats gives two digests.
- `path` is relative to the model root, separated by `/`, NFC-normalized, with no `.` or `..` part. Two files whose paths are equal after normalization are refused.
- A link is followed and hashed as the file it points to, under the link's own path.
- Both lists are in bytewise order of `path`. `file_hash` is the SHA3-256 of the file's bytes.
- It identifies one packaging. Converting or requantising the weights gives a different digest.

Other schemes are added by amendment, or as `namespace/name`.

**Capture states:**

| State | Meaning | `commitment` | `strength` |
|---|---|---|---|
| `captured` | The runtime had the value | Set | Set |
| `absent` | The runtime knows there is none, for example no adapter | NULL | NULL |
| `declared_incomplete` | The runtime does not know, for example weights behind an API | NULL | NULL |

`captured` requires a value. An empty list or object, such as no tools, is `absent`.

`verifiable` means a retained copy existed at commit and reproduces the commitment. `attested` means none did. Descriptors are reused, so a runtime may name a descriptor with a `verifiable` component only if it holds the copy at that Segment's commit.

**Rules:**

1. An `agent` descriptor lists all six core types. What to capture is elective; saying so is not.
2. A `human` or `system` descriptor lists no components.
3. A component whose value is low-entropy personal data MUST be salted, extending G-42. Salting for confidentiality is permitted for any component. A plain commitment to a model name discloses the name to anyone who guesses it. A plain digest of unreleased weights links every record made with them.
4. A descriptor has no identifier, time or Episode in its preimage, so the same configuration under the same salts always gives the same hash. It is stored once under that hash, before the first Segment that names it, as part of that Segment's `SEGMENT_COMMIT`. A repeat write changes nothing.
5. A descriptor is never changed. A fact learned later produces a new descriptor for later Segments. A claim about earlier Segments is a separate statement record.
6. A NULL `descriptor_hash` in a leaf states that none was recorded.
7. A descriptor record is kept while any leaf names it, and it travels with an exported Episode.
8. The copy behind a `verifiable` component is found by its commitment. If it is later lost or erased, a verifier reports "content no longer available", as in G-43, and never an integrity failure. Retained instructions that may be erased use the salted form.
9. A Layer 3 step may name a descriptor that no Segment names (§21 §5). The descriptor is stored in the same place and under the same key before the step is written, and is kept while any leaf or step names it. Its write is part of that step's own write and needs no ledger operation.

#### 4.10.5 Evidence of execution

Evidence, such as a hardware attestation, belongs to one run. Inside the descriptor it would make every hash unique and end comparison, so it is bound on the record it concerns:

```
evidence_entry = SHA3-256( "EXECUTION_EVIDENCE_ENTRY:v1:" ‖ STRING(evidence_type) ‖ HASH(commitment) ‖ HASH|NULL(salt_id) )
evidence_hash  = SHA3-256( "EXECUTION_EVIDENCE:v1:" ‖ LIST(HASH evidence_entry, ordered bytewise) )
```

- The version 3 leaf and `ExecutionNode` `4.0.0` each have an `evidence_hash`, nullable and hashed. NULL states that none was recorded, so an empty list is refused.
- `commitment` is plain or salted as a component is, with `evidence_type` as its `component_type`. Low-entropy personal data is salted.
- Types are `namespace/name` only. 8.0.0 registers none, because ASTP does not vouch for any format.
- Evidence that arrives after the leaf is hashed goes in a statement record (§4.10.6), with `component_type` `execution_evidence` and the `evidence_hash` as its commitment.
- A verifier reports it as "presented", never "verified". It enters no comparison and raises no component's `strength`.

#### 4.10.6 Statement records

A claim about earlier Segments. In an Episode that takes Segments it is a non-ephemeral Segment with its own registered `node_type`, `reasoner_statement` (G-5), and its `content_hash` is the hash below. After closure it is a codicil with that hash as its `record_hash` (§4.11.1).

```
content_hash = SHA3-256( "REASONER_STATEMENT:v1:"
               ‖ UUID(first_segment_id) ‖ UUID(last_segment_id)
               ‖ HASH(subject_author_commitment) ‖ HASH|NULL(subject_author_salt_id)
               ‖ STRING(component_type) ‖ STRING|NULL(digest_scheme) ‖ STRING(strength)
               ‖ HASH(commitment) ‖ HASH|NULL(salt_id) )
```

- **Range.** Both ends are Segments of the same Episode, in order, and both come before the statement. The range is inclusive.
- **Subject.** A range can hold several authors' Segments. The statement covers only those with the subject's author commitment.
- **Recognition.** The leaf binds `node_type`, so the label cannot be changed. The verifier then recomputes this hash to validate the record.
- **Leaf set.** `reasoner_statement` and `erasure_tombstone` (§4.9.2) are Segments for §5.6 and G-1.
- **Standing.** It is reported as a later claim by the statement's own author. It never changes how a descriptor or a change between Segments is read.
- **Late evidence.** `component_type` may also be `execution_evidence` (§4.10.5).

#### 4.10.7 Reading a change

A verifier compares consecutive Segments with the same author commitment and `author_salt_id`. If `descriptor_hash` is equal, nothing declared has changed. If it differs, each component is read by the first row that applies:

| Comparison | Report |
|---|---|
| Either Segment has a NULL `descriptor_hash` | Nothing was recorded on that side; not comparable |
| An optional or namespaced type is in only one descriptor | Declared on one side only; not comparable |
| Either state is `declared_incomplete` | Unknown. If the states differ, the runtime's knowledge changed, which does not show that the component did. |
| One is `captured`, the other `absent` | The component changed |
| Both are `absent` | No change |
| `salt_id` or `digest_scheme` differs | Not comparable |
| Commitments differ | The component changed, whatever the strengths |
| Commitments are equal, strength differs | The component did not change; the evidence kept for it did |
| Commitments and strength are equal | No change |

#### 4.10.8 Limits

- `instructions` proves that the standing part did not change. It does not prove that the model received nothing else. Inserted external content is a context entry (§4.8). An inserted date or session value is not external content and is not committed.
- Weights behind an API are invisible to the runtime. A provider can change them under a constant model name, and no descriptor will show it.
- Erasing an author does not remove `human_actor` from audit records (§8.1). Under §4.10.3 it holds only an opaque identifier, for records written from 8.0.0.
- Author erasure holds only if `content_hash` does not contain the author. §4.3.1 makes that rule. It cannot be made true for Segments already written with the author inside.
- `agent_id` and `session_id` in an audit record are also hashed and are not erased. The records of §4.11.4 and §5.2.3 name a component there, never a person.
- A descriptor identifies a reasoner and does not make a run repeatable. It does not show runs that were left out.

### 4.11 Codicil Chain

A codicil is the one sanctioned addition to an Episode after closure. From 8.0.0 each names the one before it, so a removed codicil leaves a trace.

#### 4.11.1 CodicilNode and its hash

```
CodicilNode {
  codicil_id:          UUID
  episode_id:          UUID
  codicil_sequence:    int
  prior_codicil_hash:  HASH?
  episode_root_hash:   HASH?
  content_kind:        string
  record_hash:         HASH
  author_commitment:   HASH
  author_salt_id:      HASH?
  created_at:          datetime
  schema_version:      string
  codicil_hash:        HASH

  // outside the preimage
  author:              string?       (NULL only after erasure)
  content:             string        (stored on the node)
  content_hash:        HASH          (SHA3-256 of content; a protocol input only for `text`)
}
```

```
codicil_hash = SHA3-256( "CODICIL:v1:"
               ‖ UUID(codicil_id) ‖ UUID(episode_id)
               ‖ UINT(codicil_sequence) ‖ HASH|NULL(prior_codicil_hash)
               ‖ HASH|NULL(episode_root_hash)
               ‖ STRING(content_kind) ‖ HASH(record_hash)
               ‖ HASH(author_commitment) ‖ HASH|NULL(author_salt_id)
               ‖ TIMESTAMP(created_at) ‖ STRING(schema_version) )
```

`author` is side-channel, like a Segment's `authored_by`. The author commitment is that of §4.10.2, with the one salt that author has in the Episode. Where the Episode has no assignment (§5.2.3), as when it was sealed before 8.0.0, the salt is drawn at that author's first codicil.

| `content_kind` | `record_hash` |
|---|---|
| `text` | `content_hash`: SHA3-256 of `content` |
| `erasure_tombstone` | `ERASURE_TOMBSTONE:v2:` (§4.9.3) |
| `reasoner_statement` | `REASONER_STATEMENT:v1:` (§4.10.6) |
| `adoption` | `CODICIL_ADOPTION:v1:` (§4.11.3) |
| `signature_renewal` | `SIGNATURE_RENEWAL:v1:` (§16.7) |

`episode_root_hash` is the Episode's sealed root, or NULL if the Episode is closed and not yet sealed.

**Statements.** A `reasoner_statement` codicil is allowed only in an Episode whose Segments carry author commitments. If its root is NULL, the verifier checks after the seal that both Segment identifiers are leaves of the sealed spine. If they are not, the statement is invalid and the chain still verifies.

#### 4.11.2 Chain rules

1. There is one chain per Episode. `codicil_sequence` runs 1, 2, 3 without a gap. The first codicil's `prior_codicil_hash` is NULL; every later one names the codicil before it.
2. A codicil may be appended when the Episode is `CLOSED`, `SEALED` or `ARCHIVED`, and in no other state.
3. An append succeeds only against the current head. A writer that loses a race reads the new head and tries again. A writer that cannot read the head fails; it never guesses.
4. A retry with the same `codicil_id` and the same content changes nothing.
5. A codicil is never changed or removed. A correction is a new codicil.

A verifier walks the chain from sequence 1, recomputes every hash, and reports the first codicil that fails, the chain's length and its head.

#### 4.11.3 Codicils written before 8.0.0

Such a codicil has `codicil_id`, `episode_id`, `author`, `content`, `content_hash`, `created_at` and `schema_version`, and no predecessor. These codicils stay as they are. If an Episode holds any, the first codicil appended under 8.0.0 is an adoption record:

```
record_hash = SHA3-256( "CODICIL_ADOPTION:v1:" ‖ LIST(UUID)(codicil_ids)
              ‖ LIST(HASH)(content_hashes) ‖ LIST(TIMESTAMP)(created_ats) )
```

The lists are in the same order: by `created_at`, then by `codicil_id`. The record shows what the store held at adoption. It cannot show whether a codicil was removed before then. Adoption happens once, at sequence 1; a second adoption record fails. A codicil listed in the adoption record counts as in the chain. One in an Episode that has no chain yet is reported as "unchained, before 8.0.0", which is not a failure. Once a chain exists, a codicil that is neither in it nor listed fails. Its author is the author of the codicil that triggered it.

#### 4.11.4 What protects the end of the chain

The sealed root cannot commit codicils written after it, and a hash chain cannot show that its last record was removed. Three things narrow the gap:

1. **State on the target.** An entry or Segment marked `tombstoned` with no tombstone is reported as an unwitnessed erasure. A tombstone that names a Segment whose salt still exists is reported as an incomplete erasure. A missing salt with no mark, no tombstone and no ledger entry is reported as unexplained, never as erased.
2. **Audit record.** Each append writes `CODICIL_APPENDED`, carrying the sequence and `codicil_hash`. It leaves `human_actor` unset, and its `agent_id` and `session_id` name the writing component, never a person. Hiding a removed codicil then means also cutting the audit chain.
3. **External anchor.** The chain, not the codicil, is what is anchored or witnessed. A verifier cannot look up a receipt for a codicil it does not know was removed.

| Existing field | Value for a codicil chain |
|---|---|
| `node_id`, `node_type` | The `episode_id`, and `codicil_chain` |
| `root`, `root_version` | The head's `codicil_hash`, and 1 |
| `crystallization_sequence`, or `sequence_index` for a witness | The head's `codicil_sequence` |
| `logical_clock` | The `episode_time` of that append's `CODICIL_APPENDED` record (§8.1) |

For a chain, §16.3 and §16.4 then read:

- **`root`** is a node's outermost sealed commitment or, for a codicil chain, the hash of its head. A chain head is not sealed.
- **Stored with each anchored head:** `anchored_at`, `logical_clock` and `workspace_id`. The receipt holds only the commitment's hash, so a verifier needs them to recompute it.
- **Lookup.** §16.3.3 has one that returns every receipt for a `node_id` and `node_type`. It returns only receipts from the workspace's authenticated submitter. Otherwise anyone who can write to the log could plant one.
- **Witnesses.** G-12 compares the witness with the author of the codicil whose hash is the witnessed `root`, by opening that author's commitment. After an erasure the check is reported as "not checkable", unless `author_check` records its result (§16.4.3). G-11 does not apply, because a chain has no seal transition.

Anchoring a chain head is a separate obligation from G-14, which concerns crystallization. Neither satisfies the other.

**What a verifier reports.** It takes every receipt from the log, never from the store, and matches each to a stored codicil. Checking only the latest would miss a codicil replaced earlier in the chain.

| Finding | Report |
|---|---|
| Every receipt matches a stored codicil, and one matches the head | Anchored |
| Every receipt matches, but none matches the head, or there are none | Unanchored after the last match |
| A receipt matches no stored codicil | **Failure:** a codicil was removed or replaced |
| The same, on a log that cannot authenticate submitters | Unexplained receipt; not proof of removal |

**Who must anchor.** An implementation SHOULD anchor each head. One that claims the trust profile (`PROTOCOL-CONFORMANCE.md` §3.3) MUST: its writer retries until the anchor succeeds, its claim states the longest time that may take, and a verifier reports an unanchored tail as pending within that time and as overdue after it, never as a pass. The anchor follows the append and is never a condition of it: an erasure must not fail because an outside log is down.

## 5. Hash Chain

### 5.1 Hash Algorithm

Every digest in this protocol is **SHA3-256** (FIPS 202): 32 bytes. In a preimage a digest is its 32 raw bytes (HASH, §5.1.1); in text — a stored `content_hash`, a seal record, a proof file — it is 64 lowercase hexadecimal characters, and a reader that meets uppercase normalizes before comparing. There is no other hash function, no truncation and no keyed variant. Every 5.0.0 construction — those with a prefix in §5.1.3 — is built from the field encoding of §5.1.1: **a construction differs from another only by its domain prefix and its fields.** The 4.x constructions retained in this document keep their own byte forms as the definitions of their versions. Two families of hash are outside this statement by judgment, not oversight: Layer 3's byte form is governed by §21 Part III §8, which does not lock a byte form and therefore claims no digest for §5.1 to govern; and the `MembershipRecord` and `ConformanceDeclaration` hashes of §20, which were not among the constructions 5.0.0 examined and are unchanged. The two non-digest primitives are named where they are used and nowhere else: HKDF-SHA3-256 for key derivation (§16.2) and the registered signature schemes (§16.6), over 32 raw digest bytes, for every signature (§4.6, §16.4). From 8.0.0 Layer 3 also uses three fixed SHA3-256 constructions, for its erasable content and method keys (§21 §14, §15). Changing any of this is a MAJOR change ([`VERSIONING.md`](./VERSIONING.md)).

#### 5.1.1 Canonical field encoding

A construction built from named fields is `SHA3-256(prefix ‖ enc(f₁) ‖ … ‖ enc(fₙ))`: a domain prefix (the ASCII bytes shown, e.g. `LEAF_HASH:v2:`), then the fields in the order the construction lists them. Each field is a one-byte type tag followed by its payload:

| Tag | Type | Payload |
|---|---|---|
| `0x00` | NULL | none — an absent optional field |
| `0x01` | BYTES | `u32be(length)` ‖ bytes |
| `0x02` | STRING | `u32be(length)` ‖ UTF-8 of the text after Unicode NFC normalization |
| `0x03` | UINT | 8 bytes big-endian, 0 ≤ n < 2⁶⁴ |
| `0x04` | UUID | 16 bytes |
| `0x05` | TIMESTAMP | 8 bytes big-endian: whole milliseconds since 1970-01-01T00:00:00Z |
| `0x06` | HASH | 32 bytes — a SHA3-256 value, raw, never its hex text |
| `0x07` | LIST | `u32be(count)` ‖ the items in order, each encoded as a field of the one type the construction states for the list |
| `0x08` | BOOL | one byte: `0x00` false, `0x01` true |
| `0x09` | FLOAT | 8 bytes: IEEE 754 binary64, big-endian. The admissible set is exhaustive: NaN and ±∞ are refused before encoding (so no NaN payload ever enters a preimage), subnormals are encoded as-is, and −0 → +0 is the *only* normalization performed; the encoding is otherwise bit-faithful |

A TIMESTAMP MUST be computed from a timezone-aware instant, converted to UTC, in integer arithmetic; a value with no timezone MUST be refused. Sub-millisecond precision is truncated, and a record stores the timestamp at the precision it hashed. An absent optional field is NULL, which is distinct from an empty STRING and from the nil UUID. A field count is fixed by its construction, every field is self-delimiting, and no domain prefix in this document is a prefix of another, so distinct inputs cannot encode to the same bytes.

An order-independent **set of hashes** is `SHA3-256(prefix ‖ u32be(n) ‖ h₁ ‖ … ‖ hₙ)` over the distinct members, 32 raw bytes each, sorted ascending bytewise. The empty set is `n = 0`; there is no sentinel.

#### 5.1.2 Canonical JSON

Where a 5.0.0 construction's preimage contains a JSON document — an audit record's deltas (§8) — the bytes hashed are the document's canonical form: **RFC 8785** (JSON Canonicalization Scheme), with every string, object keys and values alike, first normalized to Unicode NFC. Concretely: object members sorted by key, keys compared as sequences of UTF-16 code units (RFC 8785 §3.2.3), no whitespace; strings in UTF-8 with only `"`, `\` and control characters below U+0020 escaped (the two-character escapes for backspace, form feed, newline, carriage return and tab, otherwise lowercase `\u00xx`); integers as digits; other numbers as ECMAScript `Number::toString` (RFC 8785 §3.2.2.3) — shortest round-tripping digits, negative zero as `0`, NaN and infinities refused; the literals `true`, `false`, `null`. Two keys that become equal after NFC make the document invalid; it MUST be refused, not merged.

**The canonical form is what is hashed and what is stored.** A record that hashes canonical JSON stores canonical JSON; a reader that hashes what it reads gets the writer's digest with no re-serialization step. A canonical document is a fixed point — canonicalizing it again yields the same bytes — and that is the check a verifier applies to a stored document before hashing it.

#### 5.1.3 Domain prefix registry

Each construction has exactly one prefix, used by no other construction. No prefix introduced from 5.0.0 onward is a prefix of another. 5.0.0: `LEAF_HASH:v2:` · `TREE_LEAF:v2:` · `TREE_NODE:v2:` · `SIGNAL_MANIFEST:v2:` · `EXCLUSION:v2:` · `STRUCTURAL_MANIFEST:v1:` · `EPISODE_ROOT:v2:` · `BRANCH_POINT:v2:` · `BRANCH_TERMINUS:v2:` · `FORK_POINT:v2:` · `DEPARTURE_FORK_POINT:v2:` · `FORK_RETURN:v2:` · `MERGE_POINT:v2:` · `HITL_CONTEXT:v2:` · `HITL_RESOLUTION:v2:` · `HITL_NODE:v2:` · `AUDIT_RECORD:v2:` · `ASIDE:v2:` · `ASIDE_TERMINUS:v2:` · `SOLILOQUY:v2:` · `DELIBERATION_CHAIN:v2:` · `SOLILOQUY_CONCLUSION:v2:` · `LINK_SIGNAL:v2:` · `EPISODE_LINK:v2:` · `WITNESS_COMMITMENT:v2:` · `ANCHOR_COMMITMENT:v2:`. 6.0.0: `CONTEXT_ENTRY:v1:` · `CONTEXT_CONTENT:v1:` · `CONTEXT_CONTENT_SALTED:v1:` · `CONTEXT_MANIFEST:v1:` · `EPISODE_ROOT:v3:` · `ERASURE_TOMBSTONE:v1:`. 8.0.0: `LEAF_HASH:v3:` · `AUTHOR_COMMITMENT:v1:` · `AUTHOR_COMMITMENT_SALTED:v1:` · `COMMITMENT_SALT_ID:v1:` · `REASONER_COMPONENT:v1:` · `REASONER_COMPONENT_SALTED:v1:` · `REASONER_COMPONENT_ENTRY:v1:` · `REASONER_DESCRIPTOR:v1:` · `REASONER_STATEMENT:v1:` · `CODICIL:v1:` · `CODICIL_ADOPTION:v1:` · `ERASURE_TOMBSTONE:v2:` · `EXCLUSION:v3:` · `WEIGHTS_FILE_SET:v1:` · `EXECUTION_EVIDENCE_ENTRY:v1:` · `EXECUTION_EVIDENCE:v1:` · `LAYER3_CONTENT:v1:` · `LAYER3_CONTENT_SALTED:v1:` · `LAYER3_METHOD_KEY:v1:` · `SIGNATURE_ENTRY:v1:` · `HITL_NODE:v3:` · `HITL_CONTEXT:v3:` · `HITL_RESOLUTION:v3:` · `HITL_TEXT:v1:` · `SIGNATURE_RENEWAL:v1:` · `SIGNATURE_RENEWAL_BATCH:v1:`. The 4.x prefixes (`LEAF:`, `NODE:`, `SIGNAL_MANIFEST:v1:`, `EXCLUSION:v1:`, `AUDIT:`, `ASIDE:`, `SOLILOQUY_PLACEHOLDER:`, `SOLILOQUY_FULL:`, `DELIBERATION_CHAIN:`, `SOLILOQUY_CONCLUSION:`, …) remain the prefixes of the 4.x constructions and are never reused; some of them begin a later prefix (`ASIDE:` and `ASIDE:v2:`). A version 4 seal uses `EPISODE_ROOT:v3:` (§5.8). The content hash of a Layer 3 node has no prefix here, because its byte form is the implementation's (§21 §8). `FINGERPRINT:` is retired with no successor (§19.5).

### 5.2 Position-Binding Leaf Hash

The leaf hash binds identity, type, schema, position, content and graph position into a single commitment. It is computed once, at node creation, and never recomputed. `tree_leaf_index` is excluded (dual-index invariant, §3.3).

**`hash_version` 3 (Segments, current).** Every Segment written under 8.0.0 gets this leaf at creation:

```
leaf_hash = SHA3-256( "LEAF_HASH:v3:"
                      ‖ UUID(node_id) ‖ STRING(node_type) ‖ STRING(schema_version)
                      ‖ UINT(sequence_index) ‖ HASH(content_hash) ‖ UUID|NULL(parent_node_id)
                      ‖ HASH(author_commitment) ‖ HASH|NULL(author_salt_id) ‖ HASH|NULL(descriptor_hash)
                      ‖ HASH|NULL(evidence_hash) )
```

The first six fields are version 2's, unchanged. The last four are defined in §4.10. Version 3 applies to Segments only, including `reasoner_statement` and `erasure_tombstone` Segments. Other node types keep `hash_version` 2.

**`hash_version` 2 (every other node type, and Segments written under 5.0.0 to 7.x):**

```
leaf_hash = SHA3-256( "LEAF_HASH:v2:"
                      ‖ UUID(node_id) ‖ STRING(node_type) ‖ STRING(schema_version)
                      ‖ UINT(sequence_index) ‖ HASH(content_hash) ‖ UUID|NULL(parent_node_id) )
```

An absent parent is NULL, which cannot be confused with the nil UUID. `sealed_at` is not in the preimage: a leaf hash is computed at creation, when a node is unsealed; the seal record binds the seal.

**Segments created before 5.0.0.** A leaf hash is a function of a node's immutable fields, so an Episode containing Segments that predate 5.0.0 is sealed under 5.0.0 by computing their `hash_version` 2 leaf hashes **from their stored fields** at seal time. It MUST NOT be computed from a stored version 1 leaf hash: re-hashing a hash reproduces nothing.

**`node_id` MUST be generated with at least 122 bits of randomness** (UUIDv4 or equivalent) and MUST NOT be derived from the node's content or any other guessable input. This requirement is new in 5.0.0 and takes effect on ratification. `content_hash` is an unsalted hash of content; it is the unguessable `node_id` in this preimage that makes a published leaf hash useless for testing a guess at a Segment's content. From ratification on, the requirement reaches back through a seal that includes older Segments: if their `node_id`s do not meet it, the Episode's leaf hashes are not safe to publish.

#### 5.2.1 `hash_version` 1 (retained)

The construction every 4.x node carries. Retained as the definition of `hash_version` 1; nodes are never re-hashed.

```
leaf_hash = SHA3-256(
  node_id                              (16 bytes, UUID)
  len(node_type).to_bytes(4, "big")    (4 bytes, length prefix)
  node_type                            (variable, UTF-8)
  len(schema_version).to_bytes(4, "big")  (4 bytes, length prefix)
  schema_version                       (variable, UTF-8)
  sequence_index.to_bytes(8, "big")    (8 bytes, big-endian)
  content_hash                         (32 bytes, hex-decoded)
  sealed_at_ms.to_bytes(8, "big")      (8 bytes, Unix ms or 0)
  parent_node_id                       (16 bytes, UUID or 16 zero bytes)
)
```

Variable fields are length-prefixed; `sealed_at_ms` is 0 for an unsealed node and an absent parent is 16 zero bytes — which is why version 1 cannot distinguish "no parent" from "parent is the nil UUID", and why version 2 re-encodes the leaf rather than deleting a field. Because `sealed_at` is in the preimage and a node is unsealed at creation, every version 1 leaf hash of a later-sealed node fails to recompute from the sealed node's fields; a verifier of a 4.x seal computes it with `sealed_at_ms = 0`.

#### 5.2.2 Which leaf a seal uses

A leaf hash is a function of a node's stored fields. A seal computes the leaf its `spine_algorithm_version` names (§5.8), whatever `hash_version` the node carries, and never from an older leaf hash.

#### 5.2.3 Segments written before 8.0.0

Every version 3 leaf input has a defined value:

| Input | Value for an older Segment |
|---|---|
| The six version 2 fields | As stored |
| `author_commitment` | Computed from the stored `authored_by` |
| `author_salt_id` | From that author's one salt in this Episode; never NULL |
| `descriptor_hash`, `evidence_hash` | NULL |

**One assignment per Episode.** The author values of all its older Segments, ephemeral ones included, are assigned together at the Episode's first write under 8.0.0. That write may be a Segment, a structural node, a codicil, an erasure or the seal.

1. **One salt per author.** Older Segments always use the salted form. The author's new Segments in that Episode use the same salt, so an agent or system with older Segments there stays salted.
2. **Stored before use.** The values are stored before any version 4 root is computed. A retry reuses them.
3. **Exclusive.** Only one assignment can succeed for an Episode. A concurrent writer uses the stored result.
4. **Recorded.** It writes an audit record, `AUTHOR_COMMITMENT_ASSIGNED`, listing Segment identifiers, commitments and salt identifiers. It leaves `human_actor` unset, and its `agent_id` and `session_id` name the writing component, never a person.
5. **Until the seal.** A closed, unsealed Episode may still be assigned, as part of its seal, a codicil or an erasure. Once `sealed_at` is set, never.
6. **Nothing is rewritten.** The node keeps its own `hash_version` and `leaf_hash`. The version 3 leaf is computed from fields, never from an older leaf hash (§5.2).
7. **What it proves.** The commitment shows what the store held at the time in the audit record, not who wrote the Segment.

**No stored author.** §4.1 requires `authored_by`, so an older Segment without one is a defect in the store. The assignment then fails as a whole and the Episode is on version 3 (§5.8.2), which binds no author and so claims nothing false. A new Segment is refused there, because version 3 would leave its author uncommitted. Structural nodes, gates, codicils and erasures proceed. The implementation MUST report this. It never applies to a Segment written under 8.0.0: one without an author commitment is refused.

### 5.3 Domain Separation

Leaves and interior nodes of a tree are hashed under different prefixes, and every construction in this document has its own (§5.1.3). Under `spine_algorithm_version` 2 and later the tree prefixes are `TREE_LEAF:v2:` and `TREE_NODE:v2:`, and every hash value enters as **32 raw bytes**.

**`spine_algorithm_version` 0 and 1 (retained).** Leaf level `SHA3-256("LEAF:" ‖ x)`, interior `SHA3-256("NODE:" ‖ left ‖ right)`, where at every level a hash value is carried as its **64-character lowercase hexadecimal string** and what is concatenated is the ASCII encoding of that string — not the raw bytes. A leaf is SHA3-256 over 5 + 64 bytes and an interior node over 5 + 64 + 64 bytes. A verifier MUST derive the encoding from the version identifier — hex text under 0 and 1, raw bytes from 2 on — never assume it.

### 5.4 Merkle Tree

A binary Merkle tree over a list of leaf inputs, in the order given. The algorithm is the same under every `spine_algorithm_version`; the versions differ in leaf input, encoding and prefixes (§5.3, §5.6):

1. Hash each input at the leaf level (§5.3). This is level 0.
2. To form the next level, take the current level's nodes in pairs from the left and hash each pair as an interior node. If the level has an odd number of nodes, the last node is **carried up unchanged** — it is not duplicated and not re-hashed.
3. Repeat until one node remains. That node is the root.

A tree with a single leaf has that leaf's level-0 hash as its root. **The root of an empty list is undefined**: an implementation MUST refuse to compute one, and an Episode with no spine leaf cannot be sealed.

```
spine_algorithm_version ≥ 2: level 0   SHA3-256( "TREE_LEAF:v2:" ‖ input )         input: 32 raw bytes
                             interior  SHA3-256( "TREE_NODE:v2:" ‖ left ‖ right )   left, right: 32 raw bytes
```

The tree supports full construction from a leaf list, incremental append (O(log n)) and inclusion proofs (§9.2). It is node-type-agnostic: it operates on hash values only.

**One tree.** Under `spine_algorithm_version` 2 and later the Episode spine (§5.6), the tree of the five-test gate (§9) and the tree of chain-proof inclusion proofs (§16.5) are **the same tree over the same inputs** — the §5.2 leaf hashes — so an inclusion proof proves position in the sealed spine. Under versions 0 and 1 they were not: the spine took Segment *content hashes* while the proof tree took leaf hashes, and a 4.x `spine_root` is never a root over §5.2 leaf hashes.

### 5.5 Type Isolation Property

A CognitiveNode with `node_type="episode"` and one with `node_type="signal"` at the same `sequence_index` produce **different leaf hashes** because `node_type` is in the preimage.

### 5.6 Episode Spine Leaf Set

The spine of an Episode is the Merkle tree (§5.4) whose leaf inputs are the **leaf hashes (§5.2) of the Episode's non-ephemeral Segments**, ordered by `sequence_index` (`ordering_version` 2). They are `hash_version` 3 leaves under `spine_algorithm_version` 4, and `hash_version` 2 leaves under 2 and 3. There is no other leaf.

- Segments whose `retention_tier` is `EPHEMERAL` (the epistemic record — PASS decisions, evaluation metadata) are **not** leaves; they enter the exclusion set (§5.7), by leaf hash under `spine_algorithm_version` 4 and by content hash before it, so that what was left out is itself committed.
- **Signals are not spine leaves.** A signal is cross-episode linkage, not spine content; it commits through the signal manifest (§5.7).
- **Structural nodes are not spine leaves.** Branch, fork, departure-fork and merge points, and concluded human-in-the-loop events, commit through the structural manifest (§5.7.1). They have no `sequence_index`; as leaves they would need an ordering key they do not reliably have, which is the defect behind the 4.x tie-order seals. As a set, removing one changes the root and no ordering question arises.
- `sequence_index` is the **only** ordering key. It is unique per Episode by construction (§3.3; G-3), so the leaf order is total and needs no tiebreak.
- **No Episode-identifier leaf.** Each leaf binds its parent — the Episode — and the Episode root binds `episode_id` explicitly (§5.7). Under `spine_algorithm_version` 1 the leaf was the only thing that stopped a spine being transplanted; under 2 it is redundant and is dropped.
- `reasoner_statement` and `erasure_tombstone` Segments are Segments, and are leaves.

A verifier MUST be able to rebuild the spine root from the stored Segment nodes alone. Any construction that requires state not present on the nodes — insertion order, a store's default sort, a cache — is non-conformant (§9.3).

**What the spine root binds.** From version 2 the spine root commits to each non-ephemeral Segment's identity, type, schema version, position, content and parent, and to their order; under version 4 also to its author commitment and to what was declared about its reasoner — the leaf hash is the spine's input. `content_hash` remains an unsalted SHA3-256 of content; the leaf's unguessable `node_id` (§5.2) is what makes a published leaf hash safe.

**`spine_algorithm_version` 0 and 1 (retained).** The leaf inputs are the Segments' bare `content_hash` values (hex text, §5.3), in the order given by `ordering_version` (§5.8). Under version 1 the leaf list is preceded by one input that is not a node — `SHA3-256(episode_id)`, where `episode_id` is the Episode's identifier in its canonical string form, UTF-8 encoded, carried as a hex string like any other input, always first — which binds the root to the Episode; version 0 has no such leaf. **These roots commit to content and order only**: not to a Segment's `node_id`, `node_type`, `schema_version` or parent, so a Segment's identity is neither recoverable from nor protected by a 4.x spine root, and a published 4.x leaf list lets anyone test a guess at a Segment's content. Resolved HITL events, BranchPoints and the other structural nodes are not committed into any 4.x root: removing one changes no 4.x sealed root. These are properties of those constructions and are stated so that verifiers of 4.x seals do not assume otherwise.

### 5.7 Episode Root

The integrity commitment of a sealed Episode. **Version 3 (`spine_algorithm_version` 3 and 4, current):**

```
episode_root_hash = SHA3-256( "EPISODE_ROOT:v3:" ‖ UUID(episode_id)
                              ‖ HASH(spine_root) ‖ HASH(signal_manifest_hash)
                              ‖ HASH(structural_manifest_hash) ‖ HASH(exclusion_hash)
                              ‖ HASH(context_manifest_hash) )

context_manifest_hash    = §5.7.3 — the context manifest, over the Episode's context entries (§4.8)
```

**Under `spine_algorithm_version` 4** the six fields and the prefix are the same. The spine root is over `hash_version` 3 leaves, and the exclusion set is over leaf hashes:

```
exclusion_hash = set( "EXCLUSION:v3:", hash_version 3 leaf hash of each EPHEMERAL Segment )
```

The leaf binds `node_id`, so no two Segments collapse into one member, and a published member list no longer lets anyone test a guess at an ephemeral Segment's content. §5.2.3 applies to older ephemeral Segments too. Root version 3 therefore appears under seal versions 3 and 4, and the seal version is the one a verifier reads.

Under `spine_algorithm_version` 3 the first five fields are the version 2 construction unchanged; the spine root of an Episode sealed under version 3 is byte-identical to the one it would have under version 2, and a version 2 seal of an Episode that holds context entries reproduces under version 2 (the entries are members of no version 2 root). Nothing is re-sealed.

**Version 2 (`spine_algorithm_version` 2, retained):**

```
episode_root_hash = SHA3-256( "EPISODE_ROOT:v2:" ‖ UUID(episode_id)
                              ‖ HASH(spine_root) ‖ HASH(signal_manifest_hash)
                              ‖ HASH(structural_manifest_hash) ‖ HASH(exclusion_hash) )

signal_manifest_hash     = set( "SIGNAL_MANIFEST:v2:",     content_hash of each SPINE-placed Signal )
exclusion_hash           = set( "EXCLUSION:v2:",           content_hash of each EPHEMERAL Segment )
structural_manifest_hash = set( "STRUCTURAL_MANIFEST:v1:", member hashes — §5.7.1 )
```

`set(…)` is the order-independent set of §5.1.1. The manifests and the exclusion set are **sets**: membership binds, order does not; duplicated hashes collapse. `episode_id` is a UUID, as §4.1 requires; the root does not admit a string identifier, because identity bound by string equality is only as strong as the strings' encoding. An Episode whose identifier is not a UUID cannot be sealed under this construction and must say so (G-40).

`sealed_chain_root` on a `CrystallizationDelta` records the `spine_root`; `episode_root_hash` on the Episode records the composed root. Both MUST be persisted at seal, with the §5.8 identifiers.

#### 5.7.1 Structural manifest

**Membership rule.** A structural node is a member if and only if removing it would let a verifier be deceived about the Episode's branch, fork, merge or termination structure. The same rule decides fields: a field that makes a structural claim is in a member's preimage; commentary is not. `spine_merkle_snapshot` binds a divergence to the history it left from, and `merge_type` says how two histories combined — both are in. A `branch_label`, a `merge_summary` or a `synthesis_summary` is commentary: binding it would make an honest edit break a seal while proving nothing. Who initiated a branch, fork or merge, and who returned a fork, is provenance: binding actor identity is the audit chain's job (§8), and the manifest binding it for some nodes and not others, as 4.x did, has no principled defence. All of these are out. A `ForkOrphanMarker` (§19.3.7) is a diagnostic satellite and is not a member; a `CoherenceFingerprint` (§19.5) likewise.

**Named exception to the actor rule.** Actor identity *is* bound where the actor constitutes the construction's defining claim rather than the provenance of an operation on a structure that exists without them: the aside binds both of its parties (G-25 makes the human's presence its defining claim) and the soliloquy binds `initiated_by_agent` (§19.4). A later reader tightening this rule must not strip those: doing so hashes a weaker claim than the node makes.

Members, each under its own prefix (so the set needs no per-member type tag):

| Node | Member hash | Fields, in order |
|---|---|---|
| BranchPoint | `BRANCH_POINT:v2:` | UUID `branch_point_id`, UUID `episode_id`, UUID `branch_id`, UUID `source_segment_id`, HASH `spine_merkle_snapshot`, STRING `branch_type`, STRING `declaration_type`, TIMESTAMP `created_at`, HASH\|NULL `parent_hash` |
| BranchTerminus | `BRANCH_TERMINUS:v2:` | UUID `terminus_id`, UUID `branch_id`, STRING `terminus_type`, HASH `branch_point_hash`, HASH\|NULL `final_merkle_root`, TIMESTAMP `created_at` |
| ForkPoint | `FORK_POINT:v2:` | UUID `fork_point_id`, UUID `fork_id`, UUID `episode_id`, UUID `origin_episode_id`, UUID `origin_segment_id`, STRING `fork_objective`, UINT `sibling_index`, TIMESTAMP `created_at`, HASH\|NULL `parent_hash` |
| DepartureForkPoint | `DEPARTURE_FORK_POINT:v2:` | UUID `fork_point_id`, UUID `fork_id`, UUID `fork_episode_id`, UUID `origin_episode_id`, UUID `origin_segment_id`, STRING `fork_objective`, STRING `fork_creation_trigger`, HASH `spine_tip_hash_at_departure`, TIMESTAMP `created_at`, HASH\|NULL `parent_hash` |
| ForkReturn | `FORK_RETURN:v2:` | UUID `fork_return_id`, UUID `fork_id`, UUID `fork_episode_id`, UUID `origin_episode_id`, STRING `return_type`, HASH `fork_final_spine_tip_hash`, TIMESTAMP `created_at`, HASH\|NULL `parent_hash` |
| MergePoint | `MERGE_POINT:v2:` | UUID `merge_point_id`, UUID `merge_id`, UUID `source_episode_id`, UUID `target_episode_id`, HASH `source_merkle_root`, HASH `target_merkle_root_pre`, HASH `target_merkle_root_post`, UUID\|NULL `common_ancestor_id`, STRING `merge_type`, TIMESTAMP `created_at`, HASH\|NULL `parent_hash` |
| HITL event raised under 8.0.0, in a terminal state | `HITL_NODE:v3:` | HASH `context_hash`, HASH `resolution_hash`, and the two lists of signature entries, all as §4.6 defines them. Computed from stored fields and text commitments; the texts are not needed. |
| HITL event raised before 8.0.0, in a terminal state — `RESOLVED`, `TIMED_OUT` or `ESCALATED` | `HITL_NODE:v2:` | HASH `context_hash`, HASH `resolution_hash` — where `context_hash` = `HITL_CONTEXT:v2:` over STRING `hitl_request_id`, UUID `episode_id`, STRING `gate_type`, STRING `requesting_agent`, TIMESTAMP `invoked_at`, STRING `context_json`; and `resolution_hash` = `HITL_RESOLUTION:v2:` over UUID `hitl_event_id`, STRING `decision`, STRING `resolved_by`, TIMESTAMP `resolved_at`, STRING\|NULL `rationale`. Where an erasure under 8.0.0 cleared a field of a phase, that phase's stored version 2 hash is used (§4.9.6). |

Relative to the 4.x node hashes the lists add `spine_merkle_snapshot` and `merge_type` and drop `initiated_by`, `initiator`, `returned_by` and `synthesis_summary`; the remaining fields keep their 4.x order. `parent_hash` is NULL at the head of a chain (4.x used the text `GENESIS`). A HITL event still `INVOKED` is not a member. `ESCALATED` is terminal: escalation concludes *this* gate — its resolution is the escalation decision — and any further deliberation happens at a distinct gate raised with the higher authority; `ESCALATED` and `RESOLVED` MUST remain distinguishable (§4.6). Removing any member changes `structural_manifest_hash` and therefore the Episode root. This is the anchoring path for human decisions: a concluded HITL event is not a spine leaf, and it is committed.

**Spine-state fields.** `spine_merkle_snapshot`, a MergePoint's `source_merkle_root` and `target_merkle_root_pre`, and a BranchTerminus's `final_merkle_root` bind the spine as it stood when the node was created — normally before the Episode is sealed, when no stored spine root exists yet. Each is the Episode's **live spine root** at that moment: the Merkle root (§5.4) over the leaves (§5.2) of the Episode's non-ephemeral Segments (§5.6) in `sequence_index` order — for a BranchPoint, through its `source_segment_id` inclusive; for the others, all of them. Over the same Segments it equals the spine root under the version the node records. It is bound, not recomputed: a verifier checks the member hash over the stored value.

**Version label.** From 8.0.0 each spine-state field carries the seal version whose spine-root construction produced its value: 4 for a node written under 8.0.0, or 3 where the spine belongs to an Episode that §5.8.2 seals under version 3. The label is stored outside the preimage, and a node without one reads as version 2. It is checked, never trusted, as in §5.8.1: a wrong label can only make a genuine cross-check fail. A MergePoint's `source_merkle_root` and `target_merkle_root_pre` each carry their own, because the two Episodes may be on different versions; the sealing Episode's own construction decides its seal version. `target_merkle_root_post` is not a spine root and needs none (§19.3.3), nor do `spine_tip_hash_at_departure` and `fork_final_spine_tip_hash`, which name the spine tip (§19.3.5). A member written before 8.0.0 stays valid under seal version 4, because its hash binds the stored value.
A node whose non-nullable spine-state field is not a 32-byte hash cannot be a version 2 member, and an Episode holding one cannot seal under version 2, 3 or 4.

**A structural node created after a seal.** A sealed Episode root is immutable, so a node created after a seal is never a member of that seal's manifest. It is committed by the Episode's **next** crystallization — deltas chain — and it MUST carry a reference to the earlier seal it post-dates (its `episode_root_hash` and `sealed_at`). It is a member of the later root that *references* the earlier one, never of the earlier one, and the two MUST NOT be conflated. A structural node that is never committed into any root is not permitted: it would assert structure while bound to nothing. This governs the one retroactive write of §19.3.7.

#### 5.7.2 Episode root, version 1 (retained)

Under `spine_algorithm_version` 0 and 1 the Episode root is three-component:

```
episode_root_hash = SHA3-256("NODE:" || spine_root || signal_manifest_hash || exclusion_hash)
```

| Component | Over | Construction |
|---|---|---|
| `spine_root` | non-ephemeral Segments (§5.6, retained form) | Merkle root, `ordering_version` order |
| `signal_manifest_hash` | the Episode's SPINE-placed Signals | `SHA3-256("SIGNAL_MANIFEST:v1:" || sorted(content_hash) joined by "\|")`; empty set → `SHA3-256("SIGNAL_MANIFEST:v1:EMPTY")` |
| `exclusion_hash` | Segments excluded from the spine | `SHA3-256("EXCLUSION:v1:" || sorted(content_hash) joined by "\|")`; empty set → `SHA3-256("EXCLUSION:v1:EMPTY")` |

In all three a hash value is its 64-character lowercase hex string, ASCII-encoded, as in §5.3 (retained form). "sorted" is lexicographic order of those strings after de-duplication; the separator is the single byte `|`; the empty-set form hashes the prefix followed by the five bytes `EMPTY`. There is no structural manifest: no structural node is committed into a version 1 root.

#### 5.7.3 Context manifest

The context manifest commits the Episode's context entries (§4.8) — what its agents were given — as a set, together with the Episode's sealed capture posture. It is the sixth field of Episode root version 3.

**Entry hash.**

```
entry_hash = SHA3-256( "CONTEXT_ENTRY:v1:"
             ‖ UUID(entry_id) ‖ UUID(episode_id) ‖ STRING(entry_type)
             ‖ STRING(provided_to) ‖ TIMESTAMP(provided_at) ‖ UINT|NULL(provided_before_sequence_index)
             ‖ STRING(capture_state) ‖ HASH|NULL(content_hash) ‖ BOOL(salted)
             ‖ STRING|NULL(verifiability_at_seal) ‖ STRING|NULL(media_type)
             ‖ HASH|NULL(source_version_hash) ‖ HASH|NULL(resolves_entry_hash) )
```

`resolves_entry_hash` is the entry hash of the entry named by `resolves`, or NULL. Every field is recomputable from the stored node alone (§9.3).

**Manifest hash.**

```
context_tree_root      = MerkleRoot_v2( sorted ascending bytewise ( entry_hash of every context entry ) )
                         — the §5.4 tree, TREE_LEAF:v2: / TREE_NODE:v2:, raw bytes; undefined for zero entries
context_manifest_hash  = SHA3-256( "CONTEXT_MANIFEST:v1:" ‖ STRING(capture_posture) ‖ UINT(n) ‖ HASH|NULL(context_tree_root) )
                         — n = number of entries; the root is NULL when n = 0
```

Sorting the leaves makes the tree a function of the **set** of entries: membership binds, insertion order does not, duplicated hashes are distinct entries only if their `entry_id`s differ (repeated provision of the same content is separate entries with the same `content_hash` and different hashes). The tree, rather than a §5.1.1 set hash, is what gives §9.2 inclusion proofs over the manifest: an examiner can be shown one entry's presence without the other entries — data minimisation is a property of the construction. The empty manifest is defined and is load-bearing: every Episode with no context entries composes `n = 0`, root NULL.

Every entry is a member — captured or declared-incomplete, present or tombstoned, resolved or not. A verifier MUST be able to rebuild `context_manifest_hash` from the stored context entries and the Episode's posture alone (§9.3).

**Capture posture (G-41).**

The Episode declares, before it seals, what it undertook to capture:

| `capture_posture` | Meaning of an absent entry |
|---|---|
| `all_external` | Every provision of external content to a recorded agent has an entry (captured or declared-incomplete). Absence means no such provision occurred. |
| `declared_only` | Entries exist for the provisions the implementation elected to commit. Absence means "not committed," not "did not happen." |
| `none` | The Episode committed no context. Absence means nothing. |

The posture is in the manifest preimage, so the interpretation-governing field is sealed with the entries it governs: a manifest sealed `declared_only` cannot later claim `all_external`. Capture is agent-elective (a seal cannot bind an obligation §11 permits an implementation to skip); the posture is what makes elective capture legible rather than silently ambiguous. Verifier semantics, once: an entry proves *this content entered context at this time*; the posture bounds what the absence of an entry is permitted to mean.

### 5.8 Algorithm and Ordering Versions

Hash functions are never modified in place ([`VERSIONING.md`](./VERSIONING.md)); they are versioned, and a record says which version produced it. Three identifiers carry that:

| Field | On | Values | Meaning |
|---|---|---|---|
| `hash_version` | `CognitiveNode` | `1` · `2` · `3` (current for Segments) | which leaf-hash construction produced the node's leaf hash (§5.2). A node that lacks it is `1` |
| `spine_algorithm_version` | `CrystallizationDelta` | `0` · `1` · `2` · `3` · `4` (current) | which **seal construction** produced `sealed_chain_root` and `episode_root_hash` |
| `ordering_version` | `CrystallizationDelta` | `1` · `2` (current) | which leaf set and ordering produced `sealed_chain_root` |

**`spine_algorithm_version` 2 selects the entire seal construction** — leaf hash (`hash_version` 2), tree (§5.4), encoding (§5.3), sets and Episode root (§5.7) — not the tree alone. There is deliberately no separate identifier for the Episode root: a second identifier would make an invalid combination representable, and one identifier makes it unrepresentable. Read the name as *seal construction version*. Under version 2, `ordering_version` is necessarily 2.

**`spine_algorithm_version` 3 (6.0.0) selects, in the same way, the whole construction**: leaf hash `hash_version` 2, the §5.4 tree, raw-byte encoding, `ordering_version` 2, the sets and manifests of §5.7, the context manifest of §5.7.3, and Episode root version 3. One identifier, one construction; an invalid combination remains unrepresentable. Records lacking the identifier read as before. A seal made under 2 reproduces forever under 2; nothing is re-sealed.

**`spine_algorithm_version` 4 (8.0.0) selects** `hash_version` 3 leaves, the §5.4 tree, raw-byte encoding, `ordering_version` 2, the signal, structural and context manifests unchanged, the exclusion set over leaf hashes, and Episode root version 3. It verifies from stored fields alone, before and after an erasure.

| `spine_algorithm_version` | Leaf input | Encoding | Episode-identifier leaf | Episode root |
|---|---|---|---|---|
| `0` | Segment `content_hash`, ordered by `ordering_version` | hex text, `LEAF:` / `NODE:` | none | version 1 (§5.7.2) |
| `1` | Segment `content_hash`, ordered by `ordering_version` | hex text, `LEAF:` / `NODE:` | `SHA3-256(episode_id)` first | version 1 (§5.7.2) |
| `2` | `hash_version` 2 leaf hash, `sequence_index` order | raw bytes, `TREE_LEAF:v2:` / `TREE_NODE:v2:` | none | version 2 (§5.7, retained) |
| `3` | `hash_version` 2 leaf hash, `sequence_index` order | raw bytes, `TREE_LEAF:v2:` / `TREE_NODE:v2:` | none | **version 3** (§5.7, with the context manifest §5.7.3) |
| `4` | `hash_version` 3 leaf hash, `sequence_index` order | raw bytes, `TREE_LEAF:v2:` / `TREE_NODE:v2:` | none | version 3, with `EXCLUSION:v3:` (§5.7) |

**`ordering_version`.**

| Value | Ordered inputs |
|---|---|
| `1` | the `content_hash` of each non-ephemeral Segment in `sequence_index` order, **followed by** the `content_hash` of each SPINE-placed Signal in order of arrival time |
| `2` | each non-ephemeral Segment in `sequence_index` order. Signals commit through the manifest (§5.7) |

`ordering_version` 1 does not determine a leaf order. Arrival time is not a total order — Signals can share a timestamp — and the order in which tied Signals were folded in at seal time is not recorded on any node. A seal made under `ordering_version` 1 whose Signals include such a tie can be reproduced only by trying the orderings of each tied group until one yields the stored root, or from a checked `resolved_signal_order` annotation (§5.8.1). That is the defect `ordering_version` 2 removes, and it is why §9.3 does not hold unconditionally for `ordering_version` 1 seals.

These identifiers are diagnostic metadata **outside every hash preimage**: a verifier reads them to select the reproduction function; altering them cannot make a tampered root verify, only cause a genuine one to fail. A record that lacks them was written before 4.3.0 and MUST be read as `spine_algorithm_version = 1`, `ordering_version = 1` unless the implementation's history says otherwise — the reference implementation's own seals before 2026-04-01 are version `0`. A verifier MUST refuse identifiers it does not know.

#### 5.8.1 `resolved_signal_order` (annotation)

A seal made under `ordering_version` 1 may depend on an order of same-timestamp Signals that no stored node records (above). An implementation that has established that order — typically by search, during a verification run — MAY record it on the `CrystallizationDelta` as `resolved_signal_order`: the `content_hash` values of the Episode's SPINE-placed Signals, in the order that reproduces `sealed_chain_root`.

This is an **annotation**, not a version identifier. An identifier names a construction; the annotation supplies an input that the named construction left undetermined. The rules that make it safe:

- **Outside every preimage.** It is not hashed, not signed and not part of any root. It cannot change what a seal proves.
- **Written by a verification run, never by a re-seal.** It records an observation about a seal that already exists.
- **Checked, never trusted.** A verifier MUST NOT use a `resolved_signal_order` unless (a) the listed hashes are exactly the Episode's stored SPINE-placed Signal hashes, in some order, and (b) recomputing the spine under the seal's §5.8 identifiers with that order reproduces `sealed_chain_root`. An annotation that fails either test MUST be ignored; the verifier proceeds as if none were present. A false annotation therefore cannot make a root verify — it can only fail to help.
- **`ordering_version` 1 only.** Under `ordering_version` 2 Signals are not spine leaves, so the annotation has no meaning: a verifier MUST ignore one found on such a seal.
- **No inference from absence.** The annotation saves a search; it adds no strength. A seal whose order is found by search is reproduced to exactly the same root as one whose order is recorded. A seal that reproduces under *no* order is a different matter — that is a root that cannot be rebuilt (§9.3), and no annotation can or should repair it.
- **Not for publication alongside roots alone.** The listed values are unsalted content hashes (§5.6). An exported proof that withholds the leaf list MUST withhold this annotation too.

Conforming implementations MUST write these fields on every new seal and MAY
backfill them on historical records from a verification run; a backfill is an
annotation, never a re-seal (a re-seal would itself be a post-closure mutation).

#### 5.8.2 Which version an Episode seals under (8.0.0)

| Episode | Seal version |
|---|---|
| Already sealed | Its own, permanently. Nothing is re-sealed. |
| Unsealed | 4. Leaves of older Segments are computed as §5.2.3 says. |
| Unsealed, with a Segment written before 8.0.0 that has no stored author | 3 |
| Unsealed, created before 8.0.0, with an identifier that is not a UUID | 1 (G-40) |
| Unsealed, holding a structural node written before 8.0.0 that cannot be a manifest member: a spine-state field that is not a hash (§5.7.1), or a gate, concluded or not, stored without the fields its hash needs (§4.6). A gate whose field was cleared by an erasure under 8.0.0 is not one of these (§4.9.6). | 1 |

Where more than one row applies, the last one decides. No other Episode is sealed under an earlier version. A seal made under version 1 by an 8.0.0 implementation uses `ordering_version` 2.

A Segment with no stored author puts its Episode on version 3 even if it is ephemeral or on an abandoned branch, because version 4 commits those authors too.

**Decided at the write.** An Episode's row is fixed at its first write under 8.0.0, or at the seal if there is none, and never changes. A first write that is then refused fixes it too. Deciding only at the seal would let an Episode accept a Segment under 8.0.0 and then leave part of it uncommitted. The Episode stores the row in two fields, both outside every preimage:

- **`seal_version`**: 1, 3 or 4.
- **`seal_version_reasons`**: every reason that applies, each as `{ reason, subjects }`. Empty for version 4.

They are set by one conditional write that succeeds only where nothing is stored. If two first writes race, the later one reads and follows what the earlier one stored.

| New record | On version 4 | On version 3 | On version 1 |
|---|---|---|---|
| Segment | Accepted | Refused | Refused |
| Structural node | Accepted | Accepted | Refused, except the terminus that abandons a branch already open. A merge is refused: it writes a merge point. |
| Gate | Accepted | Accepted | A new one is refused. One already raised may be concluded, so that it cannot block the seal for good (G-18). |
| Signal | Accepted | Accepted | Accepted. The root commits its `content_hash` and nothing else about it. |
| Context entry | Accepted | Accepted | Refused: version 1 commits none. |
| Codicil, Layer 3 node | Accepted | Accepted | Accepted. The seal commits neither under any version. |

A structural node or gate written under 8.0.0 has the same member hash in a version 3 manifest as in a version 4 one, `HITL_NODE:v3:` included. Only a spine state differs: it is a version 3 root, and its label is 3.

**Reported and checked.** A seal under version 1 or 3 copies `seal_version_reasons` to its `CrystallizationDelta`, outside every preimage:

| Reason | Version | Subjects |
|---|---|---|
| `segment_without_author` | 3 | The Segments |
| `structural_node_not_committable` | 1 | The structural nodes and gates |
| `episode_id_not_uuid` | 1 | The Episode identifier |

A verifier works out the reasons from the stored Episode, and reports as unjustified a version 1 or 3 seal made under 8.0.0 that has none, or whose list differs. A Segment whose `authored_by` was cleared by an erasure is not one without a stored author, so it is left out. Whether a seal was made under 8.0.0 is judged from its `sealed_at` and the date from which the implementation states that it writes under 8.0.0. Both checks have limits. The date is the implementation's own statement. "Justified" shows only that the store agrees now: a writer that deleted one old `authored_by` first would get a justified version 3. For a version 1 seal the implementation also reports what the root leaves out: the author and position of each Segment, and every structural node and gate.

## 6. Governance Rules

These invariants MUST be enforced by any conforming implementation.

Rules are numbered in the order they were adopted and are filed with the subject they govern, so not every rule is in this section: G-19–G-35 are in §19, G-36 in §21, and G-37–G-39 in §12.4. Every other rule is below.

### G-1: Write Guard

No modifications to sealed nodes, **and no new children appended to them.** A
node with non-null `sealed_at` is frozen. For an Episode the record is fixed from
`CLOSING_PENDING_SEAL` onward (§4.4.1): an implementation MUST refuse a Segment
or Signal commit against an Episode in `CLOSING_PENDING_SEAL`, `CLOSED`,
`CRYSTALLIZATION_PENDING`, `SEALING`, `SEALED` or `ARCHIVED`. The codicil
(§4.11) is the sole sanctioned post-closure append and uses its own path. It is
refused in `CLOSING_PENDING_SEAL`, `CRYSTALLIZATION_PENDING` and `SEALING`. A refused commit is a governance event; if the implementation
ledgers refusals it does so outside the §12.4 register.

The same states freeze Layer 3 (§21). An implementation MUST refuse a Layer 3
creation write — a node of any Layer 3 type (§21) —
whose Episode is in any of those states or has a non-null `sealed_at`. The check
is made on each write, not once when a workflow is declared: a workflow declared
while its Episode was open has its further steps and skill invocations refused
once the Episode freezes. Nodes already written stay (L3-I3). Closing a workflow
(§21 §10) changes the status of an existing node and creates none, so it remains
permitted. The refusal and its form are specified in §21 §9 (L3-I6).

Two writes to an existing node are not modifications under this rule: the one
assignment of author commitments to older Segments, until `sealed_at` is set
(§5.2.3), and what an erasure does (§4.9), sealed or not: it clears stored content, salts and copies of a name, sets the state fields that say so, and writes `author_check` and the two hashes of §4.9.6. It changes no hash that a seal commits.

A seal MAY be established at any time at or after close (G-40): the write guard
takes effect at closure, not at the seal.

### G-2: Reparenting Prohibition

`parent_node_id` is immutable after creation. Reparenting is a governance violation, not a valid operation. A node's parentage is a fact about its origin.

**Correction path:** Create a new node with correct parentage. Issue a deprecation record on the original. The original's hash and position remain permanently in the audit trail.

### G-3: Sequence Monotonicity

New `sequence_index` values must be strictly greater than the current maximum. Non-monotonic sequence indices indicate either a bug or an insertion attack.

### G-4: Logical Clock Monotonicity

Logical clock values must be strictly monotonically increasing across audit records. A decreasing clock indicates backdating — either tampering or out-of-order insertion.

### G-5: Node Type Registration

`node_type` must be registered in the `NodeTypeRegistry` before a node can be created. Unregistered types are rejected.

### G-6: Namespace Firewall

The protocol layer (`astp.protocol.*`) MUST NOT import from any node-type layer (`astp.nodes.*`). This is enforced by automated testing.

### G-7 through G-9: Signal Governance (inherited from v1)

- **G-7:** Causal signals require a TRIGGERED edge to at least one segment
- **G-8:** Exchange entries require a prior initiation_hash on the consultation node
- **G-9:** Consultation resolution requires at least one exchange entry

### G-10: Structural Delta Content Invariant

A structural delta (rebalancing) that sets `sequence_indices_unchanged: false` is an integrity violation. Rebalancing must never alter logical ordering.

### G-11: Witness Threshold (Phase 3)

If a workspace declares `min_counter_signatures > 0` for a `node_type`, a node of that type MUST have at least that many **valid** (G-12) `WitnessRecord` entries before transitioning to SEALED state, counted as follows: the count is the size of a **maximum bipartite matching between distinct `witness_id` values and distinct `public_key_fingerprint` values over the valid records** — not a deduplication of names, not a deduplication of keys, and not a greedy pass, each of which under-counts and (for a greedy pass) depends on record order. One key cannot count twice under two names; one name cannot count twice under two keys. (A under k₁, A under k₂ and B under k₁ admit two witnesses — A/k₂ and B/k₁; a greedy pass that takes A/k₁ first finds one.) The protocol does not mandate a threshold value — this is workspace-configured (§16.4.5). For a node sealed under 8.0.0, whatever its seal version, the matching is over records with a post-quantum scheme only (§16.4.2). A record that was not checked never counts. A verifier counts twice, once without the records that were not checked and once as if they were valid. If both counts fall on the same side of the threshold, that is the result. Otherwise the result is "not determinable" and the seal MUST NOT proceed. **One exception.** A witness record written after the node's author was erased can never be compared with that author. It is stored with `author_check` `not_possible` and is never counted. Where a first seal is short of its threshold only because of such records, it proceeds, because an erasure would otherwise make the Episode unsealable. The `CrystallizationDelta` then lists the node, the reason `author_erased` and the commitments not counted in `witness_threshold_exceptions`, outside every preimage, and a verifier reports the threshold as "not re-established" (G-12), never as met. G-11 does not apply to a codicil chain, which has no seal transition.

### G-12: Witness Validity (Phase 3)

A `WitnessRecord` is **valid** if and only if all of: its `commitment_hash` recomputes from its fields (§16.4.2); its `public_key_fingerprint` is the SHA3-256 of its `public_key`; its `signature` verifies under `public_key` over the 32 raw bytes of the commitment, under the registered scheme it names; and its `witness_id` is not the node's author (`authored_by`) — a party cannot witness its own claim, and a self-witness is not an attestation, not merely an uncounted one. For a codicil chain the author is that of the codicil whose hash is the witnessed `root`, and of no earlier one, so the author of an earlier codicil may witness the chain; and for a renewal batch the party that wrote it (§16.7). A witness is compared with the author by opening the author's commitment; once the author is erased, the `author_check` recorded by the erasure is used instead (§4.9.2). `not_self` passes and `self` is invalid. With `not_possible` or nothing recorded, the check is reported as "not checkable" and never as failed, the record does not count, and a threshold that needed it is reported as "not re-established", which is distinct from failed. `author_check` is outside every hash, so it is as strong as the store that holds it. A record failing any condition is recorded but never valid, and MUST NOT count toward any threshold. A verifier reports the first condition that failed. Whether the named key belongs to the named witness is the workspace key registry's question, outside this rule.

### G-13: Chain Root Integrity (Phase 3)

A `ProofChain` `chain_root` must equal `SHA3-256` of the concatenated `spine_root` values of all links in order. A chain with an incorrect `chain_root` is invalid regardless of individual link validity.

### G-14: Transparency Log Anchoring Timing (Phase 3)

Transparency log anchoring MUST occur at crystallization. Anchoring at other times is permitted but does not satisfy G-14. The anchor of a codicil chain head has its own rule (§4.11.4).

### G-15: Key Version Monotonicity (Phase 3)

`NodeKeyRecord.key_version` MUST be monotonically non-decreasing for a given `node_id`. Key version rollback is a governance violation.

### G-16: Node Type in Key Derivation (Phase 3)

The HKDF `info` string for node key derivation MUST include `node_type`. Keys derived without `node_type` in the context are non-conforming. This prevents cross-type key confusion.

### G-17: HITL Invocation Before Resolution (Phase 4)

`resolution_hash` MUST NOT be set on an HITLEventNode in `INVOKED` status. Resolution data may only be written during the `INVOKED → RESOLVED/TIMED_OUT/ESCALATED` transition. An HITLEventNode is the only node type that permits post-creation mutation, and this mutation is constrained to the single-phase transition. The resolution's signatures and text commitment are written in that same transition. On a concluded gate raised under 8.0.0, an erasure MAY clear the two texts and their two salts, and nothing else (§4.6). On one raised earlier it MAY clear `context_json`, `rationale` and `resolved_by`, and write `context_hash_v2` and `resolution_hash_v2` once each (§4.9.6).

### G-18: HITL Crystallization Block (Phase 4)

An episode with any HITLEventNode in `INVOKED` status (for blocking gate types: `APPROVAL_REQUIRED`, `COMPLIANCE_CHECKPOINT`) MUST NOT transition to `CRYSTALLIZATION_PENDING`. The crystallization lock acquisition MUST query for pending HITL events and refuse if any exist. Advisory gates (`REVIEW_ADVISORY`) do not block crystallization.

### G-40: Sealed Requires a Record; Episode Identifiers Are UUIDs (5.0.0)

**Outcome-state invariant.** A node whose `sealed_at` is non-null MUST have a crystallization record bound to it: the `CrystallizationDelta` from which its roots reproduce under its recorded §5.8 identifiers. A `sealed_at` with no bound record is not a seal — it is a claim of fixity with nothing fixed — and a verifier MUST report it as `NO_CRYSTAL`, never as sealed. The rule is stated on the stored outcome, not on a code path: the case that produced it was application code swallowing a failed crystallization after the seal flag had been written, and a rule a verifier enforces against stored state catches that whatever path wrote it.

**Late seal.** A seal MAY be established at any time at or after close. `closed_at` records when the Episode was closed; `sealed_at` records when fixity was computed and is never back-dated; `sealed_at ≥ closed_at` is the only ordering constraint. A non-zero gap is valid and carries no adverse inference: the record was fixed later, and says so. An Episode closed with no Segments and no Signals is closed and unsealed, with nothing to fix.

**Episode identifiers.** An Episode identifier that is not a UUID MUST be refused where Episodes are created (§4.1). An Episode created under an earlier version with a non-UUID identifier is a well-formed `spine_algorithm_version` 1 Episode — version 1 hashes the identifier as text — and is sealed under version 1; it cannot be sealed under version 2 or any later version (§5.7). An implementation that holds such an Episode MUST seal it under version 1 before it closes the write boundary, because closing it first would strand the Episode unsealable.

### G-41: Capture Posture and Undeclared Gaps (6.0.0)

An Episode sealed under `spine_algorithm_version` 3 or 4 MUST carry a `capture_posture` (§5.7.3). A context entry whose write did not complete blocks the seal until it completes as `captured` or `declared_incomplete`. A declared-incomplete entry is a member of the manifest and MUST NOT be mutated; recovery of its content is a new entry that `resolves` it (§4.8.5).

### G-42: Non-Reversible Commitment for Low-Entropy Personal Data (6.0.0)

A context entry whose content is personal data and low-entropy MUST use `CONTEXT_CONTENT_SALTED:v1:` (§4.8.3). The same holds for a reasoner component (§4.10.4), for execution evidence (§4.10.5) and for Layer 3 content (§21 §14), each through its own salted construction. An implementation that commits context without implementing this rule is not conformant to 6.0.0 ([`CONFORMANCE-CONTEXT.md`](./CONFORMANCE-CONTEXT.md) CM-009).

### G-43: Erasure Is Content-Plane (6.0.0)

An erasure under §4.9 MUST destroy the salt and then the content, MUST be finished once it has started, MUST append an erasure tombstone in the carrier §4.9.2 names, and MUST NOT alter any `content_hash`, commitment, entry hash, leaf hash, manifest hash, any Episode root, or any sealed record. An implementation MUST NOT report erased content as an integrity failure; it reports it as erased and witnessed. Content marked `tombstoned` with no tombstone is reported as an unwitnessed erasure.

## 7. Delta Records

Every state transition is recorded as a delta.

### 7.1 Content Delta

Records content mutations (segment appends, updates):
```
ContentDelta {
  delta_id, node_id, segment_id,
  sequence_index,                    (for verification)
  previous_content_hash, new_content_hash,
  pre_root, post_root,              (the CAS condition and result)
  wall_clock, logical_clock, author
}
```

### 7.2 Structural Delta

Records structural mutations (rebalancing):
```
StructuralDelta {
  delta_id, node_id, delta_type,
  sequence_indices_unchanged: bool,  (INVARIANT — must be true)
  pre_rebalance_root, post_rebalance_root,
  wall_clock, logical_clock, author
}
```

## 8. Tamper-Evident Audit Chain

The audit trail is a first-class data structure, independent of every seal: an integrity structure over what was *done* to a node, verified on its own. Each record links to the prior record's hash, so the trail is tamper-evident independently of the delta chain.

### 8.1 Audit record, version 2

One schema and one preimage, for every audit record in the protocol (the taxonomy records of §19.1.1 included):

```
record_hash = SHA3-256( "AUDIT_RECORD:v2:"
    ‖ UUID(audit_id)
    ‖ STRING(chain_key)                  the chain: an Episode's UUID as text, or a declared synthetic key
    ‖ UINT(delta_sequence)               1 for the first record of a chain, +1 per record, never reset
    ‖ STRING(delta_type)
    ‖ STRING(agent_id)
    ‖ STRING(session_id)
    ‖ STRING(human_actor) | NULL
    ‖ TIMESTAMP(wall_clock_time)         UTC, whole milliseconds — stored at that precision
    ‖ UINT(episode_time)                 logical clock
    ‖ BYTES(forward_delta)               canonical JSON (§5.1.2), UTF-8 — stored in that form
    ‖ BYTES(reverse_delta)               canonical JSON (§5.1.2), UTF-8 — stored in that form
    ‖ LIST(STRING)(affected_nodes)       identifiers as canonical text, in the order written
    ‖ STRING(trigger_context)
    ‖ STRING(explicit_reason) | NULL
    ‖ STRING(caught_by)
    ‖ BOOL(detection_window_open)
    ‖ HASH(prior_audit_hash) | NULL      NULL for the first record of a chain; there is no text sentinel
)
```

`chain_key` and `affected_nodes` are `STRING` and `LIST(STRING)` deliberately, not by oversight: the audit chain is outside every seal, and its integrity rests on the `record_hash` recurrence below, not on the identity-canonicality that §5.7's string-identity argument requires inside a seal. A synthetic key such as `declaration:<system>:<group>` is a conformant `chain_key`, and `affected_nodes` may list Episode identifiers beside node identifiers because that is what an operation touches. A `chain_key` is hashed as its `STRING` bytes like every other string: a UUID-shaped key gets no UUID treatment in the preimage — an Episode's chain is keyed by the UUID's canonical text, hashed as text.

Every field is bound. An absent optional field encodes as NULL, which is distinct from an empty string — `human_actor` unset and `human_actor` `""` are different records. The deltas enter as BYTES, not STRING: they are documents already in canonical form, hashed byte-exact, and a writer MUST refuse a delta text that is not its own canonical form. There is no `schema_version` field: the prefix carries the schema.

### 8.2 Chain verification

A chain is identified by `chain_key` and verified from its first record: `delta_sequence` runs 1, 2, 3, … without gap; the first record's `prior_audit_hash` is NULL; every later record's is the previous record's `record_hash`; every `record_hash` recomputes from the stored fields. A verifier reports the first record that fails and why. An empty chain verifies. Deletion, insertion, reordering and alteration of any field are each detected at the first affected record; the sequence rule makes a deletion visible even to a reader holding only sequence numbers, and the hash rule makes it visible to a reader holding only hashes.

A writer that cannot read the chain head MUST NOT emit a record with a guessed `prior_audit_hash` or `delta_sequence`; it fails the operation (§15). The 4.x reference helpers fell through to `1` and `"GENESIS"` on a query error, which manufactures a second genesis mid-chain; that fall-through is retired with them.

**Invariant.** Rollback creates a new forward record. The log is never edited in place — a reverse delta is written as a new audit record that references the original.

### 8.3 Audit records, 4.x (retained)

4.x carried two audit record forms — `AuditRecord { record_id, node_id, delta_id, delta_type, actor, actor_role, wall_clock, logical_clock, pre_state_hash, post_state_hash, delta_hash, prev_audit_hash, reason }` hashed as sorted JSON, and the §19.1.1 taxonomy record hashed as `SHA3-256("AUDIT:" ‖ colon-joined fields)` — both with the text `"GENESIS"` as the first link. Both are superseded by §8.1. Chains written under them remain verifiable by the 4.x constructions that wrote them, and are not rewritten; new chains are written under §8.1.

## 9. Verification

### 9.1 The Five-Test Gate

Any conforming implementation MUST detect all five classes of tampering:

| # | Attack | Detection Mechanism |
|---|--------|-------------------|
| 1 | Content tampering | `content_hash` changes → `leaf_hash` mismatch → root mismatch |
| 2 | Sequence index modification | `sequence_index` in leaf hash preimage → `leaf_hash` changes |
| 3 | Segment insertion/deletion | Leaf count changes → root mismatch; position gaps detected |
| 4 | Audit chain tampering | `prev_audit_hash` chain breaks at tampered record |
| 5 | Backdated wall_clock | Logical clock monotonicity violation |

A verifier catching only test 1 is a *content* integrity verifier. Tests 2-5 are required for *temporal* integrity. All five must pass.

### 9.2 Inclusion Proof

Under `spine_algorithm_version` 2 and later the spine and the proof tree are one tree (§5.4), so a position-binding inclusion proof proves position *in the sealed spine*.

```
InclusionProof {
  leaf_index    UINT     position of the leaf in the spine's leaf list
  leaf_count    UINT     number of leaves in that list
  leaf_hash     HASH     the leaf hash being proven, of the hash_version the seal selects
  siblings      HASH[]   the sibling at each level where one exists, leaf level first
  spine_root    HASH     the root being proven against
}
```

**The prover does not state the path's shape.** From `leaf_index` and `leaf_count` a verifier derives, level by level, whether the node has a sibling (it has none exactly when it is the unpaired last node of its level, which is carried up unchanged) and on which side that sibling sits (a node at an even position is the left child). The verifier then: rejects the proof if `leaf_index` is out of range or the number of siblings is not the number the shape requires; hashes the leaf under `TREE_LEAF:v2:`; and at each level with a sibling computes `TREE_NODE:v2:` over left ‖ right in the derived order. The proof is valid if and only if the result equals `spine_root`.

**What a proof commits to.** The leaf, and its position: a sibling list verifies at no position other than the one the tree gave it, and no sibling can be altered. It does **not** commit to the tree's size — a `leaf_count` that yields the same path shape verifies too — so the number of leaves in a sealed spine is a claim of the seal record, not of any proof. This is deliberate: the seal record already makes that claim, reproducibly, and two mechanisms binding one fact can disagree; binding the count into the leaf hash would also make every leaf hash depend on the tree's eventual size, so no leaf hash could be final when its Segment was written. Each mechanism makes exactly one claim. A proof carries no content and no identifiers; it is safe to publish wherever the leaf hash it proves is.

`leaf_index` is not `sequence_index`: ephemeral Segments have a `sequence_index` but are not leaves. The leaf hash binds `sequence_index`; the path binds `leaf_index`; a verifier holding the Segment checks both.

**Proofs over `spine_algorithm_version` 0 and 1 trees (retained).** A proof over a 4.x tree is the 4.x form — `{ sequence_index, leaf_hash, merkle_path: Hash[], path_directions: str[], spine_root }` with hex-ASCII values, `LEAF:` and `NODE:`, and the Episode-identifier leaf — frozen, and never re-issued in the version 2 form. The two are different formats because they make different claims: a version 2 proof proves position in the sealed spine, while a 4.x proof proves position in a proof tree that was a separate structure from the spine the seal recorded, and re-issuing one in the version 2 form would claim a guarantee the 4.x seal never made. A verifier of a 4.x proof MUST use its stated `path_directions` rather than derive them: the derivation rule is earned by the version 2 tree's discipline and was never stated for the 4.x tree. The version identifier selects which claim a proof makes, not merely how it is encoded.

**Proofs over the context manifest (6.0.0).** The same form over the context tree of §5.7.3: `{ leaf_index, leaf_count, leaf_hash = entry_hash, siblings, context_tree_root }`, then `context_manifest_hash` from the root, the capture posture and the entry count, then the Episode root. One entry is proven without disclosing the others; `leaf_index` here is the entry's position in the sorted leaf list and carries no meaning beyond the proof.

**Segment excerpt (8.0.0).** A named form, apart from the bare proof: one Segment's leaf fields, its descriptor and one inclusion proof. It shows the author commitment and what was declared about the reasoner, as of the seal. The author's identifier is shown only if it and the salt are disclosed too. Codicils appended since are not shown, and plain commitments let a holder test guesses.

### 9.3 Reproducibility Obligation

A verifier holding only the stored nodes of a sealed Episode — its identifier,
its Segments, Signals and the seal record with its §5.8 version identifiers — MUST be able to
recompute `spine_root` and `episode_root_hash` and compare them to the sealed
values, with no out-of-band state. The Five-Test Gate is only as strong as this
obligation: a root that cannot be rebuilt cannot be tested.

This holds for every seal made under `spine_algorithm_version` 2 or later, and for every seal made under
`ordering_version` 2. For a seal made under `ordering_version` 1 it holds only up to the order of same-timestamp Signals, which
no stored node records (§5.8): a verifier may have to search those orderings — or use a
`resolved_signal_order` annotation, after checking it (§5.8.1) — and a seal whose tied groups
are too large to search, and which carries no admissible annotation, cannot be reproduced at all.

An endpoint or tool that returns a *stored* root is an anchor lookup, not a
verification, and MUST NOT be described as one.

**The sixth field (6.0.0).** For a seal made under `spine_algorithm_version` 3 or 4 the obligation extends to `context_manifest_hash`: a verifier holding the stored context entries and the Episode's capture posture rebuilds it with no out-of-band state — no live source, no fetch, no cache. The root is stable across erasure: an Episode root verifies identically before and after any erasure (§4.9.2); a `tombstoned` entry verifies its entry hash from stored fields, and the verifier looks for the tombstone in the spine and the codicil chain and reports the erasure as witnessed, not as a failure. `attested` entries verify to the commitment only; a salted entry whose salt is destroyed can no longer be independently re-derived from content, by design. `external` entries are never re-fetched for verification (§4.8.4). Absence is read against the posture, never as a fact of its own.

**Author and reasoner (8.0.0).** For a seal made under `spine_algorithm_version` 4 the root is rebuilt from stored fields alone. If an author's salt still exists, the verifier also checks that each author commitment opens to the stored `authored_by`, and reports a mismatch as an author-binding failure, separate from a root failure. It checks that a named descriptor record rehashes to `descriptor_hash`; a missing record is reported and does not fail the root.

Conformance is tested by the `RP-*` family in
[`CONFORMANCE-REPRODUCIBILITY.md`](./CONFORMANCE-REPRODUCIBILITY.md) and, for the context manifest, by the `CM-*` family in
[`CONFORMANCE-CONTEXT.md`](./CONFORMANCE-CONTEXT.md).

## 10. Agent-Directed Retrieval

> **Node-Type Scope Note:** The retrieval operations defined below are the Episode-parameterized retrieval contract — the Phase 1 instantiation for `node_type="episode"`. Future node types (signals, agents, artifacts) will define their own retrieval contracts appropriate to their structure and access patterns. The protocol-level invariants — snapshot isolation (10.4), tail write advisory (10.5), HITL re-validation (10.6), and the side-effect contract (Section 11) — apply to ALL node-type retrieval contracts, not just Episode retrieval.

A conforming adapter implementing Episode retrieval MUST provide three operations:

**get_segment_by_id** — single segment by ID, node-scoped. Node scoping MUST be enforced at the query level — a query against node A must never return content belonging to node B.

**get_segment_range** — contiguous range by sequence_index (inclusive). Supports filtering by segment_type and author. Returns ordered by sequence_index ASC.

**get_episode_spine** — most recent N segments from an Episode's spine. Supports before_index scoping, segment_type filter, retention_tier filter. Returns ordered by sequence_index ASC.

`content_text` MUST be returned verbatim — no truncation, summarization, or modification. The retrieval layer does not decide what content is relevant.

### 10.4 Snapshot Isolation

All retrieval operations within a single agent turn MUST read against a consistent spine snapshot, not live database state. This prevents parallel branches from observing divergent Episode content due to concurrent writes by other agents.

**Snapshot capture:** At the start of each agent turn, the system queries the current `max(sequence_index)` for the active Episode and pins all retrieval to that boundary. Segments written after the snapshot are invisible to that turn's retrieval calls.

**Snapshot lifecycle:**
1. Turn begins → capture `max_sequence_index` from the authoritative store
2. All retrieval tool calls within the turn pass `max_sequence_index` to the query layer
3. Query layer filters: only segments at or below the snapshot index are returned
4. Turn ends → snapshot is cleared; next turn captures a fresh snapshot

**Parallel branch guarantee:** If multiple agents or specialists execute in parallel (e.g., fan-out patterns), and all share the same snapshot boundary, they are guaranteed to reason from identical Episode context. Divergence between branches is task-driven, not memory-driven.

A conforming adapter MUST support `max_sequence_index` as an optional parameter on all three retrieval operations (`get_segment_by_id`, `get_segment_range`, `get_episode_spine`). When provided, results MUST be filtered to segments at or below that index.

**Snapshot capture function:** A conforming adapter MUST implement `get_spine_snapshot_index(episode_id) -> Optional[int]` which returns the current maximum `sequence_index` for an Episode, or None if no segments exist.

### 10.5 Tail Write Advisory

When an agent is actively writing segments to the Episode spine, other agents capturing snapshots during that write window may observe a partially-committed state. The tail write advisory is a coordination signal that protects snapshot capture.

**Protocol:**
1. Before writing segments to the authoritative store, the writing agent sets a tail write advisory for the Episode
2. Any agent capturing a spine snapshot checks the advisory; if active, the snapshot index is reduced by one (excluding the in-progress tail)
3. After the write completes (success or failure), the advisory is cleared

**Scope:** The advisory is a soft coordination signal, not a hard lock. It does not prevent writes or reads — it adjusts snapshot boundaries to avoid phantom reads of uncommitted segments.

**Implementation note:** The advisory is in-process state (not persisted to the ephemeral coordinator) when all agents run in the same process. Distributed deployments require the advisory to be stored in the ephemeral coordinator with a short TTL as a safety bound.

### 10.6 HITL Re-Validation Gate

Write operations that require human-in-the-loop (HITL) approval introduce a temporal gap between when the action is requested and when it is executed. During this gap, the Episode spine may advance, making the approval context stale.

**Protocol:**
1. When a write capability requests HITL approval, the current `spine_snapshot_index` is stored in the approval request context
2. When the approved action is executed, the system queries the current `max(sequence_index)` for the Episode
3. If the spine has advanced beyond the stored snapshot index, the execution is rejected with a `stale_approval` error
4. The requesting agent must re-evaluate the action against current Episode state and re-request if still appropriate

**Rationale:** A stale approval is worse than a rejected one. An action approved based on Episode state at index 42 may be semantically incorrect at index 47 — five new segments may have introduced context that contradicts the action's premise. The re-validation gate surfaces this conflict rather than silently executing.

**Failure mode:** If the re-validation check itself fails (e.g., database unavailable), the system SHOULD log a warning and proceed with execution. The re-validation gate is a safety mechanism, not a hard blocker — availability takes precedence over stale-detection in degraded conditions.

## 11. Retrieval Side-Effect Contract

Retrieval operations MUST NOT modify the Episode spine. Retrieval is a read-only operation — no segment creation, no hash updates, no state transitions.

If an implementation adds access logging (e.g., `last_retrieved_at`, `retrieval_count` on segments), these fields MUST be stored as **side-channel data** explicitly excluded from `content_hash` and `leaf_hash` computation. A retrieval that updates an access counter must not invalidate the Merkle tree.

**The invariant:** A retrieval tool call, followed by a full Merkle verification, MUST produce the same result as the verification without the retrieval. Retrieval is observationally transparent to the integrity layer.

**Context entries (6.0.0).** §11 and §11.1 are unchanged by the context commitment. The retrieval audit records the *act* of reading, best-effort, outside every hash; it MUST still never fail a retrieval. A context entry (§4.8) records the *thing* read, committed into the Episode root. Two objects, deliberately separate; the audit is not promoted into the seal.

### 11.1 Retrieval Audit Records

Every retrieval tool call SHOULD produce a `RetrievalAuditRecord` — a side-channel record capturing what an agent read, when, and through which snapshot boundary.

```
RetrievalAuditRecord {
  record_id:       UUID
  node_id:         string       (the CognitiveNode being read from)
  actor:           string       (agent_id performing the retrieval)
  tool_name:       string       (which retrieval tool was called)
  parameters:      dict         (from_index, to_index, limit, filters, etc.)
  segment_count:   int          (number of segments returned)
  segment_ids:     list[string] (UUIDs of returned segments)
  snapshot_index:  int?         (spine snapshot boundary at retrieval time)
  wall_clock:      datetime
}
```

Retrieval audit records are stored on separate nodes (not on segment nodes), linked to the source CognitiveNode via dedicated edges. They are NOT included in any hash computation. A conforming adapter SHOULD persist retrieval audit records but MUST NOT fail a retrieval if audit persistence fails — retrieval availability takes precedence over audit completeness.

Retrieval audit records enable post-hoc analysis: which agents read what content, at what point in the node's spine, and whether their snapshot was current or stale. This is the read-path complement to the WIL's write-path observability.

## 12. Write Intent Log (WIL)

### 12.1 Three Storage Invariants

1. **The ephemeral coordinator is not a persistent store.** Loss of coordinator state is recoverable from the authoritative store, except for an intent that is neither concluded nor persisted. That loss is recorded as a gap (§12.8).
2. **Write ordering is a formal invariant.** Durable content store → authoritative structural store → ephemeral coordinator → semantic search index.
3. **Provisional content never enters persistent storage as a record.** A write is part of the record once it is in the authoritative structural store. The intent to write is not provisional content: it is a fact about an attempt, and it is kept.

**Roles are named by role.** Wherever a storage role is recorded — a WIL entry's `stores_involved`, a conformance declaration — its value is `durable_content`, `authoritative_structural`, `ephemeral_coordinator` or `semantic_index`. A provider is a deployment's choice and is never named in normative text. Ledger entries written under 4.x carry the reference deployment's provider names; they are stored data and are not rewritten. A reader maps them to roles by the fixed correspondence the reference implementation publishes (`store_role_of`) and refuses any other value.

### 12.2 Three-Phase Write Protocol

**Phase 1 — INTENT_DECLARED:** Create a WIL entry (§12.5) with status `PENDING`.
**Phase 2 — WRITE_EXECUTION:** Execute writes in mandatory order, recording each store completion.
**Phase 3 — CONCLUSION:** Mark `COMPLETE` or `NOT_PERFORMED` (§12.7) and move the entry from the ephemeral coordinator to the authoritative store. An entry not concluded when the provisional window passes moves there too (§12.8).

### 12.3 Ephemeral Coordinator TTL Policy

Every coordinator key MUST carry an explicit TTL. Keys without a TTL policy entry are a governance violation. Alternative coordinator implementations MUST define equivalent TTL policies. A ledger entry's key MUST NOT expire before the entry is in the authoritative store (§12.8).

### 12.4 Ledgered Operations

§12.2 defines *how* a write intent is recorded. This section defines the
operation vocabulary and the two forms an entry can take. §12.4.2 addresses the
separate question of which operations an implementation is obliged to ledger.

Without a registered vocabulary the WIL is unfalsifiable. An implementer cannot
know what to ledger; a consumer cannot know what the absence of an entry means
— whether the operation is not ledgered by design, or was ledgered and lost.
"The ledger is silent here" has to mean something specific for the ledger to be
evidence.

Operations divide into two tiers by whether there is anything to coordinate.

**Tier 1 — Coordinated write.** The operation writes to more than one store.
Partial failure is possible and recoverable, so the full three-phase protocol
of §12.2 applies: intent declared before the first store write, each store
completion recorded as it lands, completion marked only once every declared
store has confirmed. An entry whose `concluded_at` is NULL past the provisional
window is a recovery candidate, unless it is marked unresolved (§12.7).

**Tier 2 — Ledger record.** The operation writes to exactly one authoritative
store. There is no cross-store ordering to protect and nothing to replay, so
the three-phase protocol would record ceremony rather than information. A
single completed entry is written when the store write commits:
`initiated_at == completed_at`, `status = COMPLETE`, `stores_involved` naming
the one store.

The distinction is not stylistic. A Tier 2 entry is a provenance breadcrumb; a
Tier 1 entry is a recovery instrument. Treating a Tier 2 entry as a recovery
candidate would replay an operation that never failed.

**The tier turns on whether an interruption leaves recoverable work, not on
store count.** Multiple stores are the common reason it does, and the usual
case, but not the test. An operation that writes several dependent records to
one store — a consultation and its ordered exchange chain, where a partial
write leaves a chain that stops mid-sequence — is Tier 1, because
an unconcluded entry says something true and useful about it. An operation that
commits indivisibly to one store is Tier 2 however important it is, because
there is no partial state for an incomplete entry to describe.

**G-37.** An implementation that ledgers a Tier 1 operation MUST declare the
write intent before the first store write, and MUST NOT mark completion before
every store named in `stores_involved` has recorded completion. A `CONTENT_ERASE`
declares it in the one write that starts the erasure (§4.9.2), so that no intent
exists without the fields needed to finish it.

**G-38.** An implementation that ledgers a Tier 2 operation MUST write a
completed entry naming exactly one store, and MUST NOT select that entry as a
recovery candidate in a replay scan.

G-37 and G-38 govern the *form* of an entry, and apply whenever an entry is
written. Neither compels an entry to exist — see §12.4.2.

#### 12.4.1 Operation Register

`SEGMENT_COMMIT` and `SIGNAL_COMMIT` are distinct operations: a segment is
spine content, a signal is cross-episode linkage. They are not interchangeable,
and an implementation MUST NOT ledger one under the other's name.

| Operation | Tier |
|-----------|------|
| `EPISODE_CREATE` | 1 |
| `SEGMENT_COMMIT` | 1 |
| `SIGNAL_COMMIT` | 1 |
| `EPISODE_SEAL` | 1 |
| `MANIFEST_FINALIZE` | 1 |
| `CRYSTALLIZATION` | 1 |
| `EPISODE_ARCHIVE` | 1 |
| `EPISODE_CLOSE` | 1 |
| `CODICIL_APPEND` | 1 |
| `CONTENT_ERASE` | 1 |
| `ATTACHMENT_COMMIT` | 1 |
| `CONTEXT_COMMIT` | 1 |
| `CONSULTATION_COMMIT` | 1 |
| `BRANCH_CREATE` | 2 |
| `BRANCH_ABANDON` | 2 |
| `FORK_CREATE` | 2 |
| `FORK_RESOLVE` | 2 |
| `DEPARTURE_FORK_CREATE` | 2 |
| `MERGE_EXECUTE` | 2 |
| `ASIDE_OPEN` | 2 |
| `ASIDE_CLOSE` | 2 |
| `SOLILOQUY_INIT` | 2 |
| `SOLILOQUY_CONCLUDE` | 2 |

The register is closed with respect to its names. An implementation MUST NOT
write an operation value absent from this table unless that value carries an
implementation-specific namespace prefix, so protocol operations and extension
operations remain distinguishable at read time without out-of-band knowledge.

`CONTEXT_COMMIT` (6.0.0) is the write of a context entry (§4.8): providing content to an agent's context is a ledgered operation when, and because, it writes an entry. A provision that writes no context entry is not a `CONTEXT_COMMIT` and is not ledgered under it. `CONTENT_ERASE` (8.0.0) is a whole erasure (§4.9.2); the write that carries its tombstone is a `SEGMENT_COMMIT` or `CODICIL_APPEND` of its own. `ATTACHMENT_COMMIT` remains the ledger entry for attaching; providing an attachment to an agent is a `CONTEXT_COMMIT`.

`CONSULTATION_COMMIT` covers the whole consultation write — the consultation
node, its ordered exchange entries and the consulted agent's participation
record. They commit together, so they are one operation rather than three.

Consultation is protocol surface, governed by G-8 and G-9 since v1. A previous
release removed this operation on the stated ground that "the protocol does not
define" consultation, which contradicted the governance section in the same
document; §12.4.1 and G-8/G-9 now agree.

`MANIFEST_FINALIZE` is the write of one manifest of §5.7 as a stored record, apart from the seal. An implementation that only computes its manifests inside the seal does not perform it, and owes no entry for it.

Two gaps in the register are recorded here and are not fixed in 8.0.0. `FORK_RESOLVE` changes several ForkPoints and writes one audit record, but is listed as Tier 2, although §12.4's own test makes that Tier 1 unless they commit indivisibly. No registered operation covers writing a `ForkReturn`; `FORK_RESOLVE` does not write one.

A *collaborative* consultation has no separate operation. Collaboration is a
`ConsultationType`, so a collaborative session commits as a consultation and
the type distinguishes it — a second operation name would encode in the
register what the node already records.

Interaction patterns the protocol genuinely does not define — an
implementation's own routing, escalation or session semantics — are namespaced
under the prefix rule above rather than registered here.

#### 12.4.2 Ledgering Obligations

A conforming implementation MUST write a ledger entry for every operation in
the §12.4.1 register that it performs, in the form that operation's tier
requires (G-37, G-38).

**G-39.** An implementation that performs a registered operation MUST record a
ledger entry for it. Performing a registered operation without an entry is a
conformance violation, not a degraded mode.

This is what makes the ledger evidence. Until an implementation is obliged to
record what it does, a missing entry has two readings — "it did not happen" and
"nobody wrote it down" — and a record that cannot distinguish those is not a
record of anything. §12.4.1 closed the vocabulary so entries mean the same
thing everywhere; this closes the coverage so their absence does too.

##### Operations an implementation does not perform

The obligation is on operations performed, not on the register as a whole. An
implementation that never crystallizes owes no `CRYSTALLIZATION` entries. This
is deliberate: the register describes what the protocol can express, not a
feature checklist every implementation must implement.

##### Best-effort writes

An implementation MAY treat its ledger writes as best-effort with respect to
availability — a coordinator outage need not fail the operation it was meant to
record. What it MUST NOT do is silently proceed as though the entry existed. An
operation performed while the ledger was unavailable leaves the same gap as one
never ledgered, and the implementation MUST surface that rather than absorb it.

The distinction is between an implementation that cannot record and knows it,
and one that does not record and cannot tell.

##### What a verifier may conclude

| Found | Conclusion |
|---|---|
| `COMPLETE` | The operation happened |
| `NOT_PERFORMED` | It was attempted and did not happen |
| `PENDING` past the window, `REPLAYING`, or `FAILED` | It was attempted; the outcome is unknown, until recovered or, where `unresolved` is true, for good |
| No entry | It did not happen, if the implementation conformed then and no gap record covers that time (G-39). For a `FORK_RESOLVE` it shows only that the operation did not finish: an interrupted one can have changed the status of some ForkPoints. |

Each conclusion is about one entry, which is one attempt. A `subject_id` can have a `NOT_PERFORMED` entry and a later `COMPLETE` one. Where §12.6 gives NULL, a `COMPLETE` reached by recovery shows that the result exists, not that this entry produced it.

The deadline in §12.7 cannot be atomic with the structural write. A record that carries the hash declared by a `NOT_PERFORMED` entry, with no other entry to account for it, is reported as a violation.

The ledger is in no hash, so a conclusion is only as strong as the store that holds it.

The inference from a missing entry is unavailable for records written by an
implementation that was not conforming at the time of writing, including every record written before 4.0.0. An implementation MUST NOT retroactively assert coverage over a period
it did not have it. Where the distinction matters, a verifier needs the
implementation's conformance claim for the period in question, not merely the
absence of an entry.

##### Incomplete entries

A Tier 1 entry written under 8.0.0 with `concluded_at` NULL past the provisional window (for older ones see §12.9) records an
interrupted write, not a missing one. It is evidence the operation was
attempted and that its outcome is unknown — which is strictly more than either
a completed entry or no entry conveys, and is why Tier 1 exists.

### 12.5 Entry Schema (8.0.0)

```
WriteIntentEntry {
  schema_version:        string      ("8.0.0"; absent on entries from before it)
  intent_id:             UUID
  operation:             string      (§12.4.1 register, or a namespaced extension)
  episode_id:            UUID
  subject_id:            string?     (the record written or changed; NULL only for a namespaced extension)
  stores_involved:       string[]    (roles, §12.1)
  last_completed_store:  string?     (a role)
  pre_state_hash:        HASH?       (§12.6)
  post_state_hash:       HASH?       (§12.6)
  status:                "PENDING" | "REPLAYING" | "COMPLETE" | "FAILED" | "NOT_PERFORMED"
  initiated_at:          datetime
  completed_at:          datetime?   (set only with COMPLETE)
  concluded_at:          datetime?   (set with COMPLETE and NOT_PERFORMED)
  recovery_started_at:   datetime?   (set on each move to REPLAYING)
  reason:                string?     (a code; required with FAILED and NOT_PERFORMED)
  unresolved:            boolean     (true only with FAILED: no recovery will try again; for a CONTENT_ERASE, only where its tombstone's fields are lost or the tombstone in the record does not match)
  group_id:              string?     (shared by the entries of one operation that writes several records)
  group_size:            int?        (how many there are; set with group_id)
}
```

The entry is outside every seal and has no hash of its own. It carries no author name and no content. `reason` is a code from a list the implementation documents, never an exception message, which could quote either. All fields are present, with NULL where allowed.

### 12.6 Pre and Post State

They answer one question for recovery: **did this write land?**

- `post_state_hash` is the protocol hash of the record the operation writes, computed before the first store write for a Tier 1 operation.
- `pre_state_hash` is the hash of what that record replaces or extends, where there is one.
- Either is NULL where the table says so. An identifier, or any other value that is not the named hash, MUST NOT be stored there.

| Operation | `pre_state_hash` | `post_state_hash` |
|---|---|---|
| `SEGMENT_COMMIT` | NULL | The Segment's leaf hash |
| `SIGNAL_COMMIT`, `ATTACHMENT_COMMIT` | NULL | The record's `content_hash` |
| `CONTEXT_COMMIT` | NULL | The `entry_hash` (§5.7.3). `capture_state` is settled before the intent is declared. A capture that succeeds later is a new entry that `resolves` this one (§4.8.5). |
| `CODICIL_APPEND` | The prior `codicil_hash`, or NULL for the first | The new `codicil_hash` |
| `CONTENT_ERASE` | What is erased: the tombstone's `target_hash`, NULL where that is NULL (§4.9.3) | The tombstone hash. Never `NOT_PERFORMED` (§12.7). |
| `EPISODE_SEAL`, `CRYSTALLIZATION` | The prior `episode_root_hash`, where one exists | The `episode_root_hash` |
| `BRANCH_ABANDON` | The `branch_point_hash` | The terminus's member hash |
| `BRANCH_CREATE`, `FORK_CREATE`, `DEPARTURE_FORK_CREATE` | NULL | The structural node's member hash (§5.7.1) |
| `MERGE_EXECUTE` | `target_merkle_root_pre` | The merge point's member hash |
| `ASIDE_OPEN`, `SOLILOQUY_INIT` | NULL | The `ASIDE:v2:` or `SOLILOQUY:v2:` hash |
| `ASIDE_CLOSE`, `SOLILOQUY_CONCLUDE` | The hash of the aside or soliloquy | The terminus or conclusion hash |
| `MANIFEST_FINALIZE` | NULL | The hash of the manifest it writes (§5.7). `subject_id` is the identifier of that stored record, so each manifest has its own. |
| `EPISODE_CREATE`, `EPISODE_CLOSE`, `EPISODE_ARCHIVE`, `CONSULTATION_COMMIT` | NULL | NULL: the protocol defines no hash for the record. Recovery reads the record named by `subject_id`. |
| `FORK_RESOLVE` | NULL | The `record_hash` of its `FORK_RESOLVED` audit record, which is written after the status of every ForkPoint. `subject_id` is the `fork_id`. |

`FORK_CREATE` writes one ForkPoint for each alternative. Each has its own entry, with the `fork_id` as `group_id` and the number of alternatives as `group_size`, so a fork that landed in part is visible even if its last ForkPoint is the one missing.

A hash that covers `sequence_index` needs the index before the write. The writer takes the next index, declares the intent with it, and the store refuses the write if the index is no longer the next one. For `CONTENT_ERASE`, `subject_id` is the tombstone's identifier, never the person's. The write that carries the tombstone has an entry of its own, which can end `NOT_PERFORMED` while the `CONTENT_ERASE` stays open.

Tier 2 operations are never recovered. Their hashes only tie the entry to its record.

### 12.7 Outcomes and Recovery

| Status | Meaning | Recovery candidate |
|---|---|---|
| `PENDING` | Declared; not concluded | Yes, once the provisional window has passed |
| `REPLAYING` | Recovery is running. It ends in `COMPLETE`, `NOT_PERFORMED` or `FAILED`, or, for a `CONTENT_ERASE` whose carrier must wait, in `PENDING`. | Only once `recovery_started_at` is older than the window |
| `COMPLETE` | Every store in `stores_involved` confirmed | No |
| `FAILED` | The write stopped, and the record is in the structural store without every store confirmed, or it is not known whether it is there | Yes, once the provisional window has passed, unless `unresolved` is true. A write whose connection was lost can still land. |
| `NOT_PERFORMED` | The record is not in the authoritative structural store, and will not be written under this intent | No |

1. **Returning is not completing.** A writer that returns without an error but did not perform the operation MUST NOT record `COMPLETE`.
2. `NOT_PERFORMED` needs knowledge, not assumption. If the writer cannot tell whether the record is in that store, the outcome is `FAILED`. Durable content is written first (§12.1), so a write that is then refused can leave unreferenced content; `last_completed_store` shows it.
3. An operation refused before it was declared has no entry. A refusal is a governance event, outside the register (G-1).
4. `NOT_PERFORMED` applies to Tier 1 only. A Tier 2 entry is written when the store commits, so it is always `COMPLETE`.
5. The five statuses are a closed set, with no namespaced additions. A reader that meets an unknown one treats the outcome as unknown.
6. `COMPLETE` and `NOT_PERFORMED` are final. `FAILED` stays open until recovery reaches one of them, unless `unresolved` is true: then it stays as it is, and is reported. A new attempt is a new entry.
7. **Candidates.** A recovery candidate is a Tier 1 entry whose `concluded_at` is NULL, once the provisional window has passed, except a running recovery or an entry with `unresolved` true.
8. **Conditional changes.** Every status change succeeds only if both the status and `recovery_started_at` are what the changer last read or set. A writer or recovery that loses this stops. The move to `REPLAYING` sets `recovery_started_at`. A recovery that has run longer than the window counts as stopped.
9. **Deadline.** A write must have been applied or refused before a recovery may conclude that it is absent. So the last moment to send one is the window, less the store request timeout, less the largest clock difference between writers. A writer or recovery MUST NOT send a store write after that moment. A writer counts from `initiated_at`, and a recovery from its own `recovery_started_at`. The timeout MUST bound when the store can still apply the write, not only how long the client waits: a store that may apply an abandoned request later does not satisfy it. The conformance claim states the window, the timeout and the clock difference.

**Recovery** compares the structural store with `post_state_hash`. A `CONTENT_ERASE` is never `NOT_PERFORMED`: once started, it only goes forward (§4.9.2).

| Found | Action |
|---|---|
| The record is present and matches | Check that its content is stored and matches too, finish the remaining stores, then `COMPLETE` |
| It matches, but what it is about has been erased since (not for a `CONTENT_ERASE`) | `FAILED`, unresolved. The index is not written, so `COMPLETE` would be false (G-37), and the record is there, so `NOT_PERFORMED` would be too. |
| The record is present and does not match | `FAILED`, unresolved. Never overwrite the record, and never replay the entry again; it stays reported. |
| Absent, and the recovery can reproduce a record with that exact hash | Write it through the operation's normal checks, then `COMPLETE`. If a check refuses it, `NOT_PERFORMED`. |
| Absent, and it cannot | `NOT_PERFORMED` |
| **For a `CONTENT_ERASE`,** in place of the two rows above: the tombstone is absent and its fields are stored | Resume the steps of §4.9.2 from those fields. `COMPLETE` when the tombstone is in the record. Where only the carrier has to wait, because of the state of its Episode or gate, the entry goes back to `PENDING`, and a later scan takes it up again. It keeps its `recovery_started_at`, so that a superseded recovery still fails the test of rule 8. |
| For a `CONTENT_ERASE`: absent, and its fields are lost | `FAILED`, unresolved. Recovery looks for the content and salts themselves and reports what it finds, because a NULL `last_completed_store` does not show that nothing was destroyed. |

Where the table in §12.6 gives NULL, the implementation documents the test it uses, and an entry whose result cannot be established stays `FAILED`. Finding `subject_id` is not enough:

- **`EPISODE_CREATE`:** the Episode's presence is the test.
- **`EPISODE_CLOSE`, `EPISODE_ARCHIVE`:** the Episode always exists. Recovery checks the status the operation produces. The Episode stores the `intent_id` of the entry that closed it and of the one that archived it, in the same write as the status. A second stalled entry finds another `intent_id` there and is `NOT_PERFORMED`.
- **`CONSULTATION_COMMIT`:** recovery checks the node, every exchange and the participation record. All present means it landed, and none means it did not. A part of it is neither. The recovery that finds this does one of two things in that same pass. Where the node is there, it MAY append exactly the missing exchanges and participation record, each through its normal checks, and conclude `COMPLETE`. Otherwise it concludes `FAILED` with `unresolved` true and a `reason` that says it landed in part, and no later recovery takes the entry up. Where the node itself is missing, only the second is open. It never writes again what is already there.

**Content without a record.** Content is written before the record (§12.1). Before an entry is concluded as `NOT_PERFORMED`, content that was stored for it is destroyed, unless another record names it or another entry not yet concluded may still do so: a second attempt may have stored the same content and not yet written its record. Whatever a recovery uses to reproduce a record is kept where an erasure reaches it. If the subject was erased, or its salt retired, in the meantime, the write is refused and nothing is indexed.

**For a seal:** the root is computed first, then the intent is declared with it, then the stores are written. An Episode with nothing to seal is refused before any intent is declared. If the seal is abandoned after declaration before the seal is in the structural store, it is `NOT_PERFORMED`. Two stalled entries for one seal declare the same root, so a matching root does not say which one made it. The seal stores the `intent_id` of its `EPISODE_SEAL` entry and of its `CRYSTALLIZATION` entry, in the same write, and recovery compares it as for a close.

### 12.8 The Provisional Window and Gaps

1. **Window.** The provisional window is a period the implementation declares in its conformance declaration. It is shorter than the entry's coordinator key lifetime (§12.3) by at least the declared interval between recovery scans.
2. **Persistence.** An entry not concluded when the window passes is written to the `authoritative_structural` role before its key expires. From then on that copy is the entry: every conditional change (§12.7 rule 8) is made against it, and the coordinator's copy is not read again. This does not break invariant 3 of §12.1, which concerns the content of a write and not the intent. A `NOT_PERFORMED` entry moves there on conclusion, as a `COMPLETE` one does.
3. **Coordinator loss.** An entry that is neither concluded nor persisted is lost with the coordinator (§12.1, invariant 1).
4. **Gap record.** Any period in which entries may have been lost or not written is recorded in the same store: `gap_id`, `started_at`, `ended_at` and `cause`, a code. `ended_at` is NULL while the gap is open, and an open gap covers everything since `started_at`. For a coordinator loss, `started_at` is no later than the start of the last completed persistence scan, minus the provisional window, minus the clock difference of §12.7 rule 9. That scan persisted only entries whose window had passed, so a younger one is lost with the coordinator. Causes include coordinator loss, ledger unavailability, and a recovery scan that stopped for longer than the margin in rule 1.

### 12.9 Entries Written Before 8.0.0

They are not rewritten, and are recognised by having no `schema_version`.

- **Pre and post state.** They had no defined meaning, so a reader MUST NOT compare them with a protocol hash.
- **`COMPLETE`.** G-37 already forbade marking completion early, so the status keeps its meaning. But through 7.0.1 a declared operation that did not happen had no status of its own, and a writer may have recorded it as `COMPLETE`. Where it matters, a reader confirms that the record exists.
- **Recovery candidates.** They have no `concluded_at`, so the test of §12.7 rule 7 would select completed ones. The test for them is a Tier 1 entry whose `completed_at` is NULL and whose window has passed, unless recovery has already marked it `unresolved`.
- **Recovering one.** Recovery looks for the record by the identifier the entry holds, and compares no hash. If every store has it, the entry becomes `COMPLETE` with its `completed_at`. If not, it becomes `FAILED` with `unresolved` true, the one field such an entry can gain, and stays reported. That is one conditional change on its status and `completed_at`. The entry never passes through `REPLAYING`, which would need a field it does not have. It is never replayed and never `NOT_PERFORMED`, because its writer had no deadline.

## 13. Spine Tip Cache

Segment append and snapshot capture both need to know the current `max(sequence_index)` for an Episode. Without caching, every such operation requires a database traversal.

A conforming implementation SHOULD maintain a cached spine tip per Episode in the ephemeral coordinator. The cache lifecycle:

1. **Invalidate** before any segment write begins (ensures no stale reads during the write window)
2. **Update** after segment write commits (sets cache to the new max sequence_index)
3. **Read** during snapshot capture — cache hit avoids database traversal
4. **TTL** as safety bound — cached entries expire if not refreshed (handles crashed writes that never reach the update step)

**The spine tip cache is a performance optimization, not a source of truth.** The authoritative max_sequence_index is always in the structural store. If the cache is empty, unavailable, or suspected of being stale, the system falls back to querying the structural store directly.

A conforming adapter MUST implement `get_spine_snapshot_index()` which returns the authoritative max_sequence_index from the structural store. The cache layer sits above this function and is implementation-defined.

## 14. Rebalance Events

Tree rebalancing modifies `tree_leaf_index` values without changing content. Without an audit trail, a legitimate rebalance is indistinguishable from tampering. The `RebalanceEventNode` is the forensic record that proves a rebalance was legitimate.

### 14.1 Root-Preservation Invariant

A correct rebalance MUST NOT change the spine root hash. The root is computed from leaf hashes, and leaf hashes are computed from `sequence_index` (immutable) and `content_hash` (unchanged by rebalancing). Therefore, `pre_rebalance_root` MUST equal `post_rebalance_root`.

A `RebalanceEventNode` where these values differ indicates the rebalance modified content — this is a governance violation and MUST be rejected at creation time.

### 14.2 Rebalance Event Record

```
RebalanceEventNode {
  event_id:              UUID
  node_id:               UUID         (the CognitiveNode being rebalanced)
  rebalance_generation:  int          (increments on each rebalance)
  triggered_by:          string       ("SIZE_THRESHOLD" | "MANUAL" | "SEAL_OPTIMIZATION")
  pre_rebalance_root:    string       (spine root before — MUST equal post)
  post_rebalance_root:   string       (spine root after — MUST equal pre)
  leaf_index_delta:      dict?        (optional: {segment_id: {old: N, new: M}})
  affected_leaf_count:   int
  executed_at:           datetime
  executor_id:           string
}
```

A conforming adapter MUST persist rebalance events and link them to the rebalanced node. The `rebalance_generation` counter enables detection of stale `tree_leaf_index` values — any `tree_leaf_index` from a prior generation may be incorrect.

## 15. Adapter Requirements

A conforming adapter MUST:

1. Implement the `ASTPAdapter` interface
2. Enforce all governance rules
3. Preserve hash chain integrity — never modify leaf_hash, spine_root, or content_hash after creation
4. Enforce the dual-index invariant: `tree_leaf_index` never in any hash preimage
5. Respect write ordering invariants across stores
6. Support idempotent writes for WIL recovery
7. Fail loudly on errors — never silently swallow writes. A writer or reader that cannot complete raises a typed error to the host, chained to the store's; it does not return a default, log and continue, or gate itself on a feature flag — whether to call the adapter is the host's decision, and an operation the host asked for either happened or raised. A ledger entry is never written as `COMPLETE` for a write that did not happen (§12.7), and an audit writer that cannot read its chain head fails rather than guesses (§8.2).
8. Implement `get_spine_snapshot_index()` for authoritative spine tip queries
9. Persist rebalance events with root-preservation invariant enforcement
10. Implement `TransparencyLogAdapter` interface if transparency log anchoring is supported
11. Persist `WitnessRecord` entries and enforce workspace-level witness policies

## 16. Trust Infrastructure (Phase 3)

### 16.1 Overview

Phase 3 adds cryptographic trust infrastructure to the `CognitiveNode` primitive. All Phase 3 machinery operates at the protocol surface — designed against `CognitiveNode`, not against any specific node type.

| Capability | Protocol-Mandatory | Implementation-Defined |
|-----------|-------------------|----------------------|
| Node Key Hierarchy | HKDF derivation path and context string format | Key material source, KMS integration |
| Transparency Log Anchoring | Anchor data structure, anchor timing (at crystallization) | Log target, submission mechanism |
| Node Witness Signatures | Witness record schema, what is signed | Signing algorithm, key management, threshold policy |
| Cross-Node Chain Proof | Proof chain data structure, verification algorithm | Chain traversal strategy, caching |

### 16.2 Node Key Hierarchy

#### 16.2.1 Derivation Path

All node keys are derived using HKDF-SHA3-256. A derivation is named by its `info` string, and the string carries a **derivation version**; changing a string changes every key it derives, so a string is never edited — a new version is added and the old one retained. **Derivation version 3 (current):**

```
Root Key Material
    └── Workspace Key: HKDF(RKM, salt=workspace_id, info="astp.workspace.v3")
            └── Node Key: HKDF(WK, salt=node_id, info="astp.node.v3:{node_type}:{scheme}")
                    └── Seal Key: HKDF(NK, salt=spine_root_at_seal, info="astp.seal.v3:{scheme}")
```

`scheme` is the registered signature scheme (§16.6), so one secret is never used under two. For `ed25519` and `ml-dsa-65` the output is 32 bytes; for `ml-dsa-65` it is the FIPS 204 key generation seed. `slh-dsa-shake-192s` needs 72 bytes, so its HKDF output length is 72: `SK.seed`, `SK.prf` and `PK.seed`, 24 bytes each, in that order (FIPS 205).

**Derivation version 2 (retained, `ed25519` only):**

```
Root Key Material
    └── Workspace Key: HKDF(RKM, salt=workspace_id, info="astp.workspace.v2")
            └── Node Key: HKDF(WK, salt=node_id, info="astp.node.v2:{node_type}")
                    └── Seal Key: HKDF(NK, salt=spine_root_at_seal, info="astp.seal.v2")
```

**Derivation version 1 (retained, `ed25519` only).** Keys derived before 5.2.0 used `info="ariadne.workspace.v1"`, `"ariadne.node.v1:{node_type}"` and `"ariadne.seal.v1"`, with the same salts and the same HKDF-SHA3-256. Version 1 is retained as the definition of those keys: a record that carries a signature also carries the `derivation_version` of the key that made it (§16.2.4; `key_derivation_version` on a `HITLEventNode`, §4.6), a record that lacks it is version 1, and a verifier that re-derives a key to check a fingerprint selects the derivation the record names. An implementation MAY continue to derive under version 1 or 2 for a workspace whose Ed25519 keys it does not wish to rotate; every new key under another scheme, and every new workspace, derives under 3.

The `node_type` participates in the HKDF `info` string at the Node Key level. Keys derived for `node_type="episode"` are cryptographically distinct from keys derived for `node_type="signal"` or `node_type="artifact"`. New node types automatically receive distinct key spaces without protocol changes.

#### 16.2.2 Two Cryptographic Identities

| Identity | Key | Derived From | Semantics |
|----------|-----|-------------|-----------|
| **Node Identity Key** | `NK` | `node_id` + `node_type` + `workspace_id` | "This is the node." Available from creation. |
| **Seal Commitment Key** | `SK` | `NK` + `spine_root_at_seal` | "This is the node at seal." Available only after sealing. |

The Seal Commitment Key binds the key to the sealed state. A signature under `SK` is a commitment to a specific `spine_root`, not just a node identity.

#### 16.2.3 Key Scope

Node keys support **signing only** at the protocol layer. Encryption (confidentiality of segment content) is implementation-defined and outside the protocol surface. This keeps the protocol surface minimal and avoids key escrow and rotation complexity at the protocol layer.

#### 16.2.4 Schema: NodeKeyRecord

```
NodeKeyRecord {
  node_id:                 string
  node_type:               string    (participates in HKDF context)
  workspace_id:            string
  key_version:             int       (monotonically increasing — G-15)
  public_key_fingerprint:  string    (SHA3-256 of public key bytes)
  derivation_version:      int       (§16.2.1: 1 · 2 · 3 (current); a stored record without it is 1)
  signature_scheme:        string    (§16.6; a stored record without it is "ed25519")
  derivation_path:         string    (human-readable: "workspace/{wid}/node/{nid}")
  created_at:              datetime
}
```

### 16.3 Transparency Log Anchoring

#### 16.3.1 Anchor Timing

Transparency log anchoring MUST occur at **crystallization boundaries** (G-14). Crystallization is already a protocol-level state transition producing an immutable snapshot — the natural anchor point. Anchoring provides external temporal proof that the crystallization existed at wall-clock time T and was not backdated.

#### 16.3.2 Anchor Data

What is submitted to a transparency log at crystallization (G-14): that this node, in this workspace, had this root at this sequence and clock, at this time. No payload internals.

```
anchor_commitment = SHA3-256( "ANCHOR_COMMITMENT:v2:" ‖ UUID(node_id) ‖ STRING(node_type) ‖ STRING(workspace_id)
                              ‖ HASH(root) ‖ UINT(root_version)
                              ‖ UINT(crystallization_sequence) ‖ UINT(logical_clock) ‖ TIMESTAMP(anchored_at) )
```

`root` is the node's outermost sealed commitment and `root_version` the version of the construction that produced it, exactly as for the witness commitment (§16.4.2), so that a log receipt and a witness record attest the same object for the same crystallization. For an Episode, `root_version` is the seal's `spine_algorithm_version`, not the number in the Episode root's prefix. The values for a codicil chain are in §4.11.4, and for a renewal batch in §16.7. The 4.x `AnchorCommitment` — a sorted-JSON document carrying a `protocol_version` string that defaulted to a literal and a timestamp truncated to the second — is superseded by `ANCHOR_COMMITMENT:v2:` above and retained only as the definition of receipts already issued under 4.x; neither retired field was a claim about the node.

#### 16.3.3 TransparencyLogAdapter Interface

The protocol defines an abstract interface. Implementations provide a concrete adapter:

- `submit(commitment) -> AnchorReceipt` — submit an anchor commitment, receive a receipt with log proof
- `verify(receipt) -> bool` — verify a receipt is valid for its claimed log
- `retrieve(node_id, crystallization_root) -> AnchorReceipt?` — retrieve a previously submitted receipt
- `retrieve_all(node_id, node_type) -> AnchorReceipt[]` — every receipt for a node from the workspace's authenticated submitter (§4.11.4)

```
AnchorReceipt {
  log_id:             string    (identifies the transparency log)
  log_entry_id:       string    (log-specific entry identifier)
  commitment_hash:    string    (the anchor_commitment of §16.3.2; for a receipt issued under 4.x, that of its AnchorCommitment)
  log_timestamp:      datetime  (timestamp assigned by the log)
  inclusion_proof:    bytes?    (log's own inclusion proof)
  submitted_at:       datetime
  log_signature_scheme: string? (the scheme the log signs with; NULL reads "not stated")
}
```

#### 16.3.4 Hybrid Temporal Reasoning

The transparency log receipt's `log_timestamp` provides an **external monotonicity anchor** that the logical clock alone cannot provide. Conforming implementations SHOULD record the `log_timestamp` alongside the logical clock value, enabling: logical clock for intra-system ordering, log timestamp for cross-system and cross-architecture temporal proof.

### 16.4 Node Witness Signatures

#### 16.4.1 Purpose

A witness signature is a statement by a party that it observed a specific sealed root for a specific `CognitiveNode` at a specific time, in a specific role. It is additive evidence — it does not alter the node's state or hash chain.

#### 16.4.2 Witness Commitment

A witness record is a claim by one party about what it saw: **this witness** saw **this root** for **this node** at **this time**, in **this role**. The commitment binds all five.

```
witness_commitment = SHA3-256( "WITNESS_COMMITMENT:v2:" ‖ STRING(witness_id) ‖ UUID(node_id) ‖ STRING(node_type)
                               ‖ HASH(root) ‖ UINT(root_version)
                               ‖ UINT(sequence_index) ‖ UINT(logical_clock) ‖ TIMESTAMP(witnessed_at)
                               ‖ STRING(role) ‖ STRING(role_detail) | NULL )
```

`root` is defined by construction, not by enumeration: **the node's outermost sealed commitment** — whatever construction commits everything under the node's seal — or, for a codicil chain, the hash of its head (§4.11.4). For an Episode that is the Episode root (§5.7), which commits the spine and both manifests; for a node type with no manifests it is the spine root; a future node type with manifests inherits the right binding without being added to a list. `root_version` is the version of the construction that produced it — for an Episode, the seal's `spine_algorithm_version` — so a verifier knows what kind of object the witnessed digest is before it compares. `sequence_index` and `logical_clock` are the node's position claims at the moment of witnessing. `role_detail` is bound so that a `CUSTOM` role says what it was.

The 4.x commitment (`node_id|node_type|spine_root|sequence_index|logical_clock|role`, pipe-joined UTF-8) bound neither the witness nor the time: every witness of a root shared one commitment, and a record copied under a second `witness_id` counted again. It is superseded by `WITNESS_COMMITMENT:v2:` above and retained only as the definition of witness records already written under 4.x.

**Signature.** A registered scheme (§16.6) over the 32 raw bytes of the commitment, `Sign(sk, bytes.fromhex(commitment_hash))`, the same form §4.6 fixes for HITL signatures, carried with the public key and `public_key_fingerprint = SHA3-256(public_key)`. A record naming an unregistered scheme is not valid. The commitment does not depend on the scheme. The protocol verifies that a record was signed by the key it names; whether that key belongs to the named `witness_id` is the workspace key registry's question, outside the preimage. Validity is G-12; the threshold count is G-11.

- **Two schemes are two records.** A party that signs under both writes two records with the same `witness_id`, and G-11 counts it once.
- **New seals need post-quantum witnesses.** For a node sealed under 8.0.0, including an Episode that §5.8.2 seals under version 1 or 3, G-11 matches over records with a post-quantum scheme only. An `ed25519` record there can still be valid under G-12, and is not counted. Thresholds met by earlier seals are not judged again.

#### 16.4.3 Schema: WitnessRecord

```
WitnessRecord {
  witness_id:              string?   (agent_id of the witness)
  node_id:                 UUID
  node_type:               string
  root:                    Hash      (the outermost sealed commitment witnessed)
  root_version:            int
  sequence_index:          int
  logical_clock:           int
  witnessed_at:            datetime  (stored at the millisecond precision it is hashed at)
  role:                    WitnessRole
  role_detail:             string?   (for CUSTOM)
  commitment_hash:         Hash      (§16.4.2)
  signature_scheme:        string    (§16.6)
  signature:               bytes?    (over the raw commitment; length fixed by the scheme)
  public_key:              bytes?    (length fixed by the scheme)
  public_key_fingerprint:  Hash?     (SHA3-256 of public_key)
  author_check:            string?   ("self", "not_self" or "not_possible"; not in the commitment)
}
```

`author_check` is NULL until the node's author is erased. The erasure sets it once on each existing record, and clears a record marked `self` (§4.9.2). Only then are `witness_id`, `signature`, `public_key` and `public_key_fingerprint` NULL. A record written later is stored with `not_possible`.

#### 16.4.4 Witness Roles

- `REVIEWER` — reviewed node content and attests to accuracy
- `AUDITOR` — audited node for compliance or correctness
- `SEAL_WITNESS` — witnessed the sealing event
- `CHAIN_ANCHOR` — attests to cross-node chain integrity
- `CUSTOM` — implementation-defined role (the differential hook for architectures with witness semantics the protocol hasn't anticipated)

#### 16.4.5 Witness Policy

The `min_counter_signatures` threshold is workspace-level configuration, not a protocol governance rule. The protocol defines the witness record schema and verification semantics; the threshold policy is an implementation differential (G-11).

### 16.5 Cross-Node Chain Proof

#### 16.5.1 Purpose

A cross-node chain proof answers: "Prove that Node B's state at sequence index N was causally downstream of Node A's state at sequence index M." This is the protocol-level mechanism for verifying causal relationships across node boundaries, node types, and AI architectures.

#### 16.5.2 ProofChain Data Structure

```
ProofLink {
  node_id:           string
  node_type:         string
  spine_root:        string
  sequence_index:    int
  inclusion_proof:   InclusionProof    (from Section 9.2)
  parent_node_id:    string?           (graph anchor)
  anchor_receipt:    AnchorReceipt?    (transparency log receipt, if available)
  witness_records:   WitnessRecord[]   (witness signatures at this link)
}

ProofChain {
  chain_id:          string
  links:             ProofLink[]       (ordered: root cause → effect)
  chain_root:        string            (SHA3-256 of concatenated link spine_roots)
  created_at:        datetime
  protocol_version:  string
}
```

#### 16.5.3 Chain Verification Algorithm

A `ProofChain` is valid if and only if:

1. **Each link is internally valid:** `link.inclusion_proof` verifies against `link.spine_root` using the inclusion proof algorithm from Section 9.2.
2. **The chain is causally ordered:** For consecutive links (A, B), either `B.parent_node_id == A.node_id` (direct parentage) or a valid cross-reference exists. This causal-ordering rule links **distinct cognitive nodes** (e.g. episode→episode); it does **not** describe how segments order within an episode — a segment's `parent_node_id` is its episode, and segments order by `sequence_index`, not by a parent chain (§3.4.1).
3. **Logical clock monotonicity:** Ordering is consistent with causal direction. Where chains cross architecture boundaries with independent clocks, transparency log timestamps resolve ordering.
4. **Chain root integrity:** `chain_root == SHA3-256(links[0].spine_root ‖ links[1].spine_root ‖ ... ‖ links[n].spine_root)` (G-13).

#### 16.5.4 Cross-Architecture Chain Proof

When a `ProofChain` spans nodes from different conforming implementations, the chain is valid if all links satisfy the verification algorithm above, each link's `inclusion_proof` is verifiable using only protocol-surface primitives, and `anchor_receipt` entries provide temporal ordering where logical clocks are incommensurable.

This is the concrete expression of the cross-architecture interoperability guarantee in Section 2.5.4.

### 16.6 Signature Schemes (8.0.0)

Hashes, trees, seals, chains and key derivation rest on SHA3-256 and need no change for quantum computers. Signatures do. A quantum computer cannot rewrite a sealed record, but it could forge who vouched for it or approved it, or when a log received it. NIST IR 8547, §4.1.1, Table 2, lists EdDSA as deprecated after 2030 and disallowed after 2035.

| `signature_scheme` | Standard | Public key | Signature | Role |
|---|---|---|---|---|
| `ed25519` | RFC 8032 | 32 bytes | 64 bytes | Existing records; new ones only beside a post-quantum signature |
| `ml-dsa-65` | FIPS 204 | 1,952 bytes | 3,309 bytes | **Default for new signatures** |
| `slh-dsa-shake-192s` | FIPS 205 | 48 bytes | 16,224 bytes | Optional, for the longest-lived records |

1. The message is unchanged: the 32 raw bytes of the commitment. ML-DSA and SLH-DSA are used in their pure form with an empty context string.
2. **Two families on purpose.** ML-DSA rests on lattice problems. SLH-DSA rests only on hash functions, which every other ASTP guarantee already needs. An implementation without SLH-DSA has a fallback that rests on hashes alone: the anchor (§16.7).
3. A verifier MUST support `ed25519` and `ml-dsa-65`. A registered scheme it does not implement is reported as "not checked", never "valid" or "invalid", and never counts toward a threshold. Where such a record could decide a threshold, the result is "not determinable", and a seal MUST NOT proceed on it (G-11).
4. Key and signature lengths are fixed by the scheme. A wrong length is invalid.
5. `ml-dsa-87` can be registered later without another change.

### 16.7 Renewing Signatures (8.0.0)

A new witness signature on an old root protects the root. It does not protect the old signatures, because no root contains them. Once Ed25519 can be forged, a genuine old signature and a forged one look alike, unless something shows that the genuine one existed before then.

```
renewal = SHA3-256( "SIGNATURE_RENEWAL:v1:" ‖ UUID(renewal_id)
                    ‖ UUID(node_id) ‖ STRING(node_type) ‖ HASH(root) ‖ UINT(root_version)
                    ‖ LIST(HASH covered entries, bytewise)
                    ‖ LIST(HASH excluded entries, bytewise) ‖ LIST(STRING exclusion reasons, same order)
                    ‖ TIMESTAMP(renewed_at) )
```

1. **What it covers.** Every signature that no sealed root commits: witness records, gates written under version 2, version 3 gates not concluded at the seal, and the witness signatures on earlier renewals. Each is a `signature_entry`.
2. **Checked first.** The renewing party verifies each signature. One that fails goes in the excluded list with a reason: `invalid`, `key_not_found` or `scheme_not_implemented`.
3. **Carried in full.** The renewal is a codicil with `content_kind` `signature_renewal`. Its content holds each entry complete, with the public key. An entry excluded as `key_not_found` has a NULL `public_key` and carries the stored fingerprint. For a version 2 gate the key comes from the workspace key registry and must match the stored fingerprint.
4. **Additive.** Any party may write one, including an original witness who was left out. A verifier takes the union. No renewal can prove that it covered everything.
5. **Where it lives.** A renewal names its own node, so any Episode's chain may carry it. For a node that is not an Episode, the workspace designates one.
6. **What is signed and anchored.** The head of the carrying codicil chain, which has a `root` of its own (§4.11.4). The witness MUST use a post-quantum scheme.
7. **The anchor is the evidence of time.** `renewed_at` and `witnessed_at` are the parties' own statements, and a dishonest one can backdate. A verifier reports, **for each signature**, the earliest evidence among the renewals that cover it. A signature first covered by a late renewal gains nothing from an earlier one:

| Finding | Report |
|---|---|
| A receipt covers the chain head, or a batch root with an inclusion proof | Renewed, anchored; with the log, its time and its signature scheme |
| A post-quantum witness only | Renewed, attested by that witness |
| Neither | Renewed, no evidence of time |
| No renewal found | None found. Any Episode's chain may carry one, so this is not proof that none exists. |

8. **It works only while the covered scheme is still trusted.** When that ends is the verifier's policy, not the protocol's. The verifier reports the times and never changes a threshold that was settled at seal.
9. A log whose receipts rest on a hash tree with a published head gives evidence that does not depend on its signature. Such a log is RECOMMENDED. The receipt records the log's own scheme in `log_signature_scheme` (§16.3.3).
10. Nothing is re-sealed.

The first row of the table applies to a signature only if the verifier finds it in the covered list. A covered signature that does not verify gains nothing.

**Many nodes at once.** A workspace may renew many nodes with one witness and one anchor:

```
batch_root = SHA3-256( "SIGNATURE_RENEWAL_BATCH:v1:" ‖ UUID(batch_id) ‖ UINT(count) ‖ HASH(tree root over the renewals, §5.4) )
```

The batch is witnessed and anchored as a node of type `renewal_batch`, with `batch_id` as `node_id`, `batch_root` as `root` and 1 as `root_version`. Its `workspace_id` is the workspace's own. It has no position, so `sequence_index`, `crystallization_sequence` and `logical_clock` are 0. For G-12 its author is the party that wrote it, stored as `created_by`. Each codicil carries its own renewal and an inclusion proof, so one Episode's proof reveals nothing about another's.

## 17. Conformance Testing

The `astp.protocol.verification` module provides the `DeltaVerifier` — the five-test gate that any conforming implementation must pass.

### 17.1 Phase 1-2 Conformance (Five-Test Gate)

| Layer | Verifies |
|-------|----------|
| **Structural** | Hash chain integrity, leaf hash correctness, Merkle root consistency |
| **Temporal** | Sequence monotonicity, logical clock monotonicity, position-binding |
| **Audit** | Tamper-evident chain integrity, delta record consistency |

The five specific test cases are defined in Section 9.1. A conforming implementation MUST detect all five tampering classes.

### 17.2 Phase 3 Conformance Test Vectors

Phase 3 adds the following prescriptive test vectors. Implementors claiming Phase 3 conformance MUST pass all of them:

**Key Derivation Tests:**

| # | Test | Expected |
|---|------|----------|
| K1 | Derive Node Key with `node_type="episode"` and again with `node_type="signal"` using same `node_id` | Keys MUST differ (G-16) |
| K2 | Derive Seal Key with two different `spine_root` values for same node | Keys MUST differ |
| K3 | Attempt to create `NodeKeyRecord` with `key_version` less than existing | MUST reject (G-15) |

**Witness Verification Tests:**

| # | Test | Expected |
|---|------|----------|
| W1 | Create `WitnessRecord` with correct `commitment_hash` | Verification passes |
| W2 | Create `WitnessRecord` with tampered `commitment_hash` | Verification MUST fail (G-12) |
| W3 | Set `min_counter_signatures=2`, attempt seal with 1 valid witness | MUST reject (G-11) |
| W4 | Set `min_counter_signatures=2`, attempt seal with 2 witnesses but same `witness_id` | MUST reject (G-11 requires distinct names) |
| W5 | Set `min_counter_signatures=2`, two valid records with distinct `witness_id` signed by the same key | MUST reject (G-11 requires distinct keys) |
| W6 | A valid record copied under a second `witness_id`, with its commitment recomputed for the new name | Invalid — signature does not verify (G-12); the copy is cryptographically invalid, not merely uncounted |
| W7 | A record with an empty or unverifiable `signature` | Invalid (G-12); MUST NOT count |
| W8 | A record whose `witness_id` is the node's `authored_by` | Invalid (G-12) |
| W9 | Records A/k₁, A/k₂, B/k₁ (two names, two keys) with threshold 2 | MUST accept — the maximum matching is 2 (G-11) |

**Transparency Log Tests:**

| # | Test | Expected |
|---|------|----------|
| T1 | Submit `AnchorCommitment` at crystallization | Receipt returned with valid `commitment_hash` |
| T2 | Verify receipt against `AnchorCommitment` | Passes |
| T3 | Tamper with `AnchorCommitment` after receipt | Verification MUST fail (`commitment_hash` mismatch) |

**Chain Proof Tests:**

| # | Test | Expected |
|---|------|----------|
| C1 | Build 3-link `ProofChain` with valid links and parentage | `chain_root` verification passes |
| C2 | Tamper with one link's `spine_root` without updating `chain_root` | Verification MUST fail (G-13) |
| C3 | Reorder links in chain (break causal order) | Verification MUST fail (causality check) |
| C4 | Cross-architecture chain: two implementations, valid links | Verification passes using only protocol-surface primitives |

**8.0.0 vectors.** The constructions of 8.0.0 have reference vectors under [`vectors/8.0.0/`](./vectors/8.0.0/): authors, seals and codicils; Layer 3; and signatures.

### 17.3 Cross-Architecture Interoperability Test

The definitive conformance test for two implementations claiming interoperability:

1. Implementation A creates a `CognitiveNode`, appends segments, seals, and generates an `InclusionProof`
2. Implementation B receives only the proof and the `spine_root` (no payload, no internal state)
3. Implementation B verifies the proof using protocol-surface primitives
4. Result: proof MUST verify. If it does not, at least one implementation is non-conforming.

This test should be run bidirectionally (A→B and B→A).

## 18. Version History

The change history of this specification is maintained in [`CHANGELOG.md`](./CHANGELOG.md), one entry per released version, under the policy in [`VERSIONING.md`](./VERSIONING.md). It is not restated here, so the two cannot drift. The text of prior MAJOR versions is retained under [`docs/history/`](./docs/history/).

## 19. Branch/Fork/Merge Taxonomy

This section specifies the node types, governance rules, delta types, and
state transitions that model non-linear cognitive work: when an agent (or
human) diverges from a single coherent thread and later reconciles (or
terminates) the divergence. The taxonomy is orthogonal to §4–§16 — it
adds new node types on top of the `CognitiveNode` primitive.

**Governing principle.** Every state transition in this taxonomy
simultaneously produces (a) a structural node, (b) a cognitive delta, and
(c) an append-only audit record. If any of the three writes is absent or
fails, the transition is incomplete. A partial transition is worse than
no transition — it produces ghost state the system cannot reason about.

### 19.1 Foundation Layer

#### 19.1.1 AuditRecord

The taxonomy's tamper-evident append-only log is the audit chain of §8: one record schema, one preimage (`AUDIT_RECORD:v2:`), one chain per `chain_key` (an Episode's UUID as text, or a declared synthetic key such as `declaration:<system>:<group>`), verified per §8.2. The fields the taxonomy relies on — `delta_type` (§19.1.2), `trigger_context`, `forward_delta` / `reverse_delta` written simultaneously as canonical JSON, `affected_nodes`, `caught_by` (AGENT / HUMAN / SYSTEM / UNCAUGHT) and `detection_window_open` — are all bound. Records written under the 4.x taxonomy form (`sha3_256(b"AUDIT:" + …)`, `"GENESIS"`) remain verifiable by it (§8.3).

**Invariant.** Rollback creates a new forward record. The log is never edited in place — a reverse delta is written as a new audit record that references the original.

#### 19.1.2 CognitiveDelta Registry — Taxonomy Types

| Delta Type | Phase | Writer |
|-----------|-------|--------|
| `BRANCH_CREATED` | 1 | `create_branch()` |
| `BRANCH_ABANDONED` | 1 | `abandon_branch()` |
| `FORK_CREATED` | 2 | `create_fork()` |
| `FORK_RESOLVED` | 2 | `resolve_fork()` |
| `MERGE_EXECUTED` | 2 | `execute_merge()` |
| `ASIDE_OPENED` | 3 | `create_aside()` |
| `ASIDE_CLOSED` | 3 | `close_aside()` |
| `SOLILOQUY_INITIATED` | 3 | `create_soliloquy()` |
| `SOLILOQUY_CONCLUDED` | 3 | `conclude_soliloquy()` |

All types register at protocol load time. Functions reference the
registry — the registry never references functions.

#### 19.1.3 AccessPolicy

Per-resource read/write policy. Default resource types: `BRANCH`, `FORK`,
`ASIDE`, `SOLILOQUY`. Defaults:

| Resource | `other_agents_read` | `audit_on_access` |
|----------|--------------------|--------------------|
| `BRANCH` / `FORK` / `ASIDE` | `OPEN` | false |
| `SOLILOQUY` | `ESCALATION_ONLY` | true |

**Enforcement rule:** fail-closed. If a policy cannot be evaluated,
access is denied and a denial is written to the audit chain.

#### 19.1.4 IntentRecord

Prevents concurrent duplicate creation. Idempotency
key: `SHA3-256("INTENT:" + source_episode_id + source_segment_id + intent_hash)`.
An `acquire_intent_sync` lookup with a COMPLETE status returns the prior
result; a PENDING status short-circuits; a new intent is written
atomically.

### 19.2 Phase 1 — Branch Lifecycle

#### 19.2.1 BranchPointNode

Created by `create_branch()` at the exact divergence point on the spine.
Immutable after creation; lifecycle state is derived from the presence
or absence of a matching `BranchTerminusNode`.

Key fields: `branch_id` (stable UUID), `parent_episode_id`,
`source_segment_id`, `branch_type`, `branch_depth` (soft max 4),
`declaration_type` (`EXPLICIT` / `INFERRED` / `RETROACTIVE`),
`spine_merkle_snapshot` (immutable coherence anchor), `content_hash`
(domain prefix `BRANCH_POINT:`).

Retroactive declarations additionally carry
`pre_declaration_merkle_root`, `declared_retroactively_at`, `declared_by`.

#### 19.2.2 BranchTerminusNode

Created by `abandon_branch()` (type `ABANDONED`) or `execute_merge()`
(type `MERGED`). Terminal — the branch cannot be reopened.

Integrity link: `branch_point_hash` MUST equal the originating
`BranchPointNode.content_hash`. The terminus hash uses domain prefix
`BRANCH_TERMINUS:`.

#### 19.2.3 Dual Hash Chain

Branches create non-linear Episode graphs that must remain verifiable:

- **Spine chain.** The spine is self-contained and verifiable without
  branch contents. The `BranchPointNode` anchors to the spine by reference
  — `source_segment_id` and `spine_merkle_snapshot` — and carries its own
  `content_hash`; it is **not** a spine leaf. Under `spine_algorithm_version` 2
  it is a structural-manifest member, committed into the Episode root under
  `BRANCH_POINT:v2:` (§5.7.1); under versions 0 and 1 no sealed root commits
  to it (§5.6, retained form).
- **Branch chain.** Starts at `BranchPointNode` and ends at
  `BranchTerminusNode`. Verifiable independently of the spine.
- **Merge verification (Phase 2).** Requires three Merkle roots — see §19.3.3.

**Depth constraint.** `branch_depth` maximum of 4 (soft). Exceeding it
raises `ASTPGovernanceError`; callers may catch and record an
override in the audit trail.

#### 19.2.4 Derived Lifecycle State

Lifecycle state is always recomputed from the log — never stored as a
mutable field:

```
IF BranchPointNode(branch_id) missing             → ERROR
IF BranchTerminusNode(branch_id, MERGED) exists   → MERGED
IF BranchTerminusNode(branch_id, ABANDONED) exists → ABANDONED
ELSE                                              → ACTIVE
```

### 19.3 Phase 2 — Resolution Primitives

#### 19.3.1 ForkPointNode

Forks differ from branches: a fork produces a new Episode with a
distinct objective. A single `create_fork()` call writes N ForkPointNodes
sharing the same `fork_id`; each ForkPoint anchors a new Episode.
Domain prefix: `FORK_POINT:`.

Governance:
- **G-19.** `fork_objective` non-empty. A fork without an objective is
  indistinguishable from a branch.
- **G-20.** At least 2 alternatives per fork. Single-path divergence is
  a branch.

`resolve_fork()` marks one sibling `PROMOTED` and all others `DISCARDED`,
writing `FORK_RESOLVED`. `resolution_rationale` is required (G-21).

#### 19.3.2 MergePointNode

Created by `execute_merge()` on the target spine. Carries three Merkle
roots: `source_merkle_root` (branch state at merge),
`target_merkle_root_pre` (spine before merge), `target_merkle_root_post`
(derived from the two pre-merge roots and the resolutions; it is not a spine
root — §19.7, known limitation 1). Domain prefix: `MERGE_POINT:v2:`
binds all three roots into the content hash.

**G-22.** `merge_summary` non-empty. The synthesis is the audit trail.

**G-23 (Conflict Surface Invariant).** `execute_merge()` never resolves
conflicts silently. When conflicts exist without matching
`ConflictResolution` entries, or when `merge_strategy == AUTO` and any
conflicts exist, the function returns a `ConflictManifest` and writes
NO merge records. The manifest carries `source_merkle_root`,
`target_merkle_root_pre`, the common ancestor, and all conflict
segments; callers must re-invoke with resolutions.

**G-24.** The three integrity assertions of §19.3.3
must pass before `MergePointNode` is written. On failure the merge is
aborted and a SYSTEM-caught failure audit record is written.

#### 19.3.3 Merge Integrity Verification

```
source_valid      := merge.source_merkle_root      == branch.merkle_root at merge time
target_pre_valid  := merge.target_merkle_root_pre  == spine.merkle_root before merge
target_post_valid := merge.target_merkle_root_post == the value re-derived from the two roots and the resolutions
integrity_holds   := all three
```

`verify_merge_integrity(merge_id)` returns a `MergeIntegrityResult`.
Any `false` in `integrity_holds` is a critical health metric
(`merge_integrity_failures`, target: 0).

#### 19.3.4 BranchReturnEdge

On merge, a `BRANCH_RETURN` edge connects `BranchTerminusNode(MERGED)`
to the `MergePointNode` on the target spine. Carries
`synthesis_summary` and `nodes_integrated`.

#### 19.3.5 DepartureForkPointNode (Phase D — Departure Fork Lifecycle)

A **departure fork** is distinct from the speculative fork of §19.3.1. It is a
single **directional departure**: one topic diverges into a new Episode while the
originating Episode *continues* uninterrupted. There are no siblings and no
resolve/promote/discard — a departure fork, if not abandoned, *is* an Episode
("fork is a verb, not a noun"). Created by `create_departure_fork()`.
Domain prefix: `DEPARTURE_FORK_POINT:v2:`.

`create_departure_fork()` writes atomically: the new fork Episode (status ACTIVE,
carrying the immutable fork provenance of §19.3.6), a single
`DepartureForkPointNode` on the *originating* spine (`FORK_ORIGIN` edge), and a
`DEPARTURE_FORK_CREATED` audit record.

**G-30 (Backdating integrity invariant).**
`DepartureForkPointNode.spine_tip_hash_at_departure` == the fork Episode's
`fork_origin_spine_tip_hash`. Both are the originating spine tip at the departure
moment — the `record_hash` of that Episode's latest audit record (§8.1), not a spine
root, and unaffected by the leaf version; a mismatch is a fatal integrity violation at creation. The branch point
records where divergence *began*, cross-verifiable across the two independent spines.

Governance:
- **G-31.** `fork_objective` non-empty (as G-19).
- **G-32.** `fork_creation_trigger ∈ {TOPIC_SHIFT, PARALLEL_THREAD, EXPLICIT_FORK,
  AGENT_ESCALATION}`. `EXPLORATORY_THREAD` routes to the speculative `create_fork()`,
  not here.
- **G-33.** `fork_trigger_segment_id` required when `fork_creation_trigger ==
  AGENT_ESCALATION`.

**Lifecycle FSM.** States `ACTIVE → COMPLETED | ABANDONED`, a distinct vocabulary
from the speculative fork's `PROMOTED | DISCARDED` (an abandoned departure is not a
discarded alternative). `ACTIVE` covers both in-progress and *parked*;
**resumption** — re-entering the origin while the fork stays ACTIVE — is a
non-event: no node, no declaration.

- `complete_departure_fork()` — `ACTIVE → COMPLETED`. A first-person declaration by
  the fork Episode's own agent. Writes `DEPARTURE_FORK_COMPLETED`.
- `abandon_departure_fork()` — `ACTIVE → ABANDONED` (terminal). By the originating
  agent, or system cleanup of a never-entered stub. A COMPLETED fork returns; it is
  not abandoned. Writes `DEPARTURE_FORK_ABANDONED`.

**Formal return.** `declare_fork_return()` (authority: the originating agent) writes
a `ForkReturnNode` to the *originating* spine (`FORK_RETURN` edge) plus a
`RETURNED_FROM` edge to the fork Episode, and a `DEPARTURE_FORK_RETURNED` audit.
`fork_final_spine_tip_hash` is the
`record_hash` of the fork Episode's latest audit record (§8.1) when the return is
declared. Domain prefix: `FORK_RETURN:v2:`. A fork return is **declarative** — the origin asserts
incorporation across two independent spines — never the branch's *structural*
merge; integration content is written as subsequent origin-spine segments.
`return_type ∈ {INCORPORATED, ACKNOWLEDGED, SUPERSEDED}`.
- **G-34.** The fork must be `COMPLETED` before a return may be declared.
- **G-35.** At most one return declaration per `fork_id`.

Resumption requires no node; only a formal return writes to the spine.

#### 19.3.6 Departure-fork Episode provenance

An Episode created via `create_departure_fork()` carries immutable provenance
fields, set once at creation and never mutated: `fork_origin_episode_id`,
`fork_anchor_index`, `fork_id`, `fork_created_at`, `fork_creation_trigger`,
`fork_trigger_confidence`, `fork_trigger_segment_id`, `fork_origin_spine_tip_hash`,
`fork_origin_active_branch_ids`, `fork_status`, `fork_return_type`. This is
provenance — "how did this Episode come to exist" — not identity, analogous to
`continuation_of`. Null on non-fork Episodes.

#### 19.3.7 Departure-fork Orphan Recovery

The two-write departure-fork producer (§19.3.5) and the declarative return (§19.3.5)
each hold a cross-verifiable integrity invariant at write time. **Orphan recovery is
the runtime enforcement of those invariants after a partial failure** — the producers
enforce them at write time; orphan recovery catches the cases where enforcement failed
(a crash between the two writes, a rolled-back status). This section defines the
**normative recovery surface**: the `ForkOrphanMarker` node, the recovery field
mutations, and the one permitted retroactive spine write. **The detection cadence — how
often an implementation scans for orphans, and whether it scans at all — is NOT
normative** (it is operational hygiene); only the shape of a *conformant recovery* is.

**Orphan classes.** Four structurally-impossible-under-normal-writes states:

| Class | Definition | Severity |
|-------|------------|----------|
| **A** — Dangling point | A `DepartureForkPointNode` exists on the origin spine with no Episode carrying its `fork_id`. | High |
| **B** — Unanchored episode | An Episode has `fork_origin_episode_id` set (and thus, per §19.3.6, `fork_anchor_index`) but no `DepartureForkPointNode` with a matching `fork_id` exists on the origin spine. | High |
| **C** — Return/status mismatch | A `ForkReturnNode` exists for a `fork_id` whose fork Episode is not `COMPLETED`. | Medium |
| **D** — Stale ACTIVE fork | An `ACTIVE` fork with no spine activity past an implementation-defined staleness threshold. | Low |

A **non-null `fork_anchor_index` with no corresponding `DepartureForkPointNode`** is the defining corruption signature of Class B (the producer patches `fork_anchor_index` only *after* the point write — §19.3.5).

**`ForkOrphanMarker`** — a **non-chained diagnostic satellite** recording a detection
event. Written to the origin spine (linked by an `ORPHAN_MARKER` edge from the origin
Episode), it is **self-hashed** for tamper-evidence with domain prefix
`FORK_ORPHAN_MARKER:` but is **NOT a member of the origin spine's Merkle chain** — it
carries no `parent_hash`, and writing it MUST NOT alter the origin Episode's spine
root/tip. Fields: `fork_orphan_marker_id`, `fork_id`, `origin_episode_id`,
`orphan_class` (`CLASS_A`…`CLASS_D`), `sequence_index`, `detection_run_id`,
`recovery_action`, `requires_operator_review`, `detected_at`. It is **read-only after
write**, **deduplicated one-per-orphaned-fork** (keyed on `fork_id` — a re-detection
sweep MUST NOT write a duplicate), and **excluded from departure-registry queries**
(which match `DepartureForkPointNode` / `ForkReturnNode` only).

**Recovery actions** (the producer exposes the writes; an orchestrator decides which to run):

- **Class A** — flag the dangling `DepartureForkPointNode` `orphaned = true` (append-only — the point is **never deleted**; spine nodes are append-only) and write a `ForkOrphanMarker` (`requires_operator_review = true` — a dangling point may reference an Episode in a storage layer the detection query cannot reach).
- **Class B** — validate that the fork Episode's `fork_origin_spine_tip_hash` is consistent with the origin spine at `fork_anchor_index`. **If consistent**, perform the **one permitted retroactive spine write** (below). **If inconsistent**, escalate to an operator — do NOT auto-write. **If the origin Episode is unreachable**, mark the fork Episode `fork_orphaned = true`, `fork_orphan_class = UNANCHORED`.
- **Class C** — if the fork Episode is `ACTIVE`, the `ForkReturnNode` is authoritative: set `fork_status = COMPLETED`, `status_corrected_by_orphan_recovery = true`, `status_corrected_at`. If the fork Episode is `ABANDONED`, this is a data-integrity violation requiring operator review — do NOT auto-correct.
- **Class D** — notification only. An implementation MAY, after a longer abandonment threshold, invoke `abandon_departure_fork()` via the system/housekeeping actor (§19.3.5). It MUST NOT auto-abandon on staleness alone.

**The retroactive `DepartureForkPointNode` write (Class B).** The point was *supposed*
to be on the spine — its absence is a write failure, not a design choice — so its
recovery is the one place a fork point is written after the fact. It is an **append**,
governed by the same discipline as a RETROACTIVE branch declaration (§19.2):

1. It **records the backdated anchor**: the point's `spine_tip_hash_at_departure` MUST be the fork Episode's stored `fork_origin_spine_tip_hash`, so the cross-verifiable invariant `DepartureForkPointNode.spine_tip_hash_at_departure == fork Episode.fork_origin_spine_tip_hash` holds by construction.
2. It **MUST NOT recompute or mutate any existing spine node or chain hash** — it only creates the missing point.
3. The point's `content_hash` is computed exactly as an on-time write, so a recovered point is **byte-identical** to one written on time; the recovery flags `retroactive = true` and `orphan_recovery_timestamp` are diagnostic metadata **outside** the hash preimage.
4. The consistency check of the preceding paragraph is the **gate**: on mismatch, escalate — never write.

**Invariants.** (a) Spine nodes are append-only — orphan recovery never deletes.
(b) The `ForkOrphanMarker` never enters any root — a diagnostic write
never alters an Episode's cryptographic fingerprint. (c) The retroactive point write
preserves the §19.3.5 cross-verifiable anchor by construction.

**A recovered point written after a seal (§5.7.1).** The one permitted retroactive write is a structural node, and if the origin Episode has already been sealed the recovered point is never a member of that seal's manifest. It is committed by the Episode's **next** crystallization and MUST reference the earlier seal it post-dates (its `episode_root_hash` and `sealed_at`). Before that crystallization it is a node the current seal does not commit and says nothing about; after it, it is a member of the successor's structural manifest. It is never an unbound phantom between two seals. Invariant (b) is unchanged: the `ForkOrphanMarker` is not a member; the recovered point is.

### 19.4 Phase 3 — Social/Internal Primitives

#### 19.4.1 AsideSegmentNode

Human-initiated side channel with a target agent. The aside's content hash and its terminus hash are its own commitments — the claim each node makes, bound so it cannot be altered afterwards — and are not seal inputs.

```
aside_hash = SHA3-256( "ASIDE:v2:" ‖ UUID(aside_id) ‖ UUID(parent_episode_id) ‖ UUID(parent_segment_id)
                       ‖ HASH(parent_segment_content_hash) ‖ STRING(initiated_by_human) ‖ STRING(target_agent_id)
                       ‖ TIMESTAMP(opened_at) )

aside_terminus_hash = SHA3-256( "ASIDE_TERMINUS:v2:" ‖ UUID(aside_terminus_id) ‖ UUID(aside_id) ‖ UUID(parent_episode_id)
                       ‖ HASH(aside_hash) ‖ LIST(HASH)(produced_content_hashes) ‖ STRING(close_reason)
                       ‖ BOOL(reference_scan_passed) ‖ LIST(UUID)(external_references_found)
                       ‖ STRING(termination_status) ‖ TIMESTAMP(closed_at) )
```

An aside is a channel between one human and one agent, opened from one Segment. **The two parties are bound** — the named exception of §5.7.1: the human and the agent *are* the channel, and G-25 makes the human's presence the node's defining claim. The Segment it opened from is bound by identity and by content hash. `aside_label` is commentary and is not bound. The terminus binds what the channel produced — the content hashes of the Segments written inside it, in the order written — the close reason, the reference-scan outcome and the Segments outside the aside found holding references into it; notification targets and duration are not bound. (4.x: `ASIDE:` bound a `parent_hash` that was never populated, and the terminus hash was an unprefixed SHA3 over the identifier, the sorted reference list and the close reason. Both are superseded by the `ASIDE:v2:` and `ASIDE_TERMINUS:v2:` constructions above and are retained only as the definitions of nodes already written under 4.x.)

**G-25 (Aside Human-Initiation Invariant).** Asides are ALWAYS
human-initiated. `initiated_by_human` is required; an attempt to create
an aside without a human actor raises `ASTPGovernanceError`.
Agent-initiated internal branches are soliloquies (§19.4.2).

**G-26 (Aside Return Obligation).** An aside that remains OPEN at
episode seal is an audit violation. `check_aside_return_obligation()`
enforces this at seal time.

**Asymmetric merge on close.** `close_aside()` runs a reference scan:
external segments that hold references to aside-internal segments are
recorded in the `AsideTerminusNode` and `ASIDE_CLOSED` audit record as
`external_references_found`, and bound into the terminus hash. The close proceeds — the scan is a
disclosure mechanism, not a block — but the leak is part of the
permanent, committed record.

#### 19.4.2 SoliloquySegmentNode

Agent-initiated private deliberation.

```
soliloquy_hash = SHA3-256( "SOLILOQUY:v2:" ‖ UUID(soliloquy_id) ‖ UUID(parent_episode_id) ‖ UUID(parent_segment_id)
                           ‖ HASH(parent_segment_content_hash) ‖ STRING(initiated_by_agent) ‖ TIMESTAMP(opened_at) )

deliberation_chain_hash = SHA3-256( "DELIBERATION_CHAIN:v2:" ‖ UUID(soliloquy_id) ‖ LIST(HASH)(deliberation_content_hashes) )

conclusion_hash = SHA3-256( "SOLILOQUY_CONCLUSION:v2:" ‖ UUID(conclusion_id) ‖ UUID(soliloquy_id) ‖ UUID(parent_episode_id)
                            ‖ HASH(deliberation_chain_hash) ‖ STRING(conclusion_summary) ‖ UUID(merged_into_segment_id)
                            ‖ STRING(termination_status) ‖ TIMESTAMP(concluded_at) )
```

The soliloquy node binds what is true at open: who opened it (`initiated_by_agent`, bound under the §5.7.1 named exception — whose deliberation it is, is what it is), from which Segment, with what content there, when. `soliloquy_purpose` is commentary and is not bound; the visibility policy governs access and is not a hash input.

**G-27 (Soliloquy Human Accessibility Invariant).** Humans
ALWAYS have read access. `SoliloquyVisibilityPolicy.human_accessible`
defaulting or being set to `false` raises `ASTPGovernanceError`.
Deliberation content can be private to other agents, never private to
humans.

**G-28 (Soliloquy Return Obligation).** Soliloquies left ACTIVE at
episode seal are audit violations. Coherence monitoring continues
inside the soliloquy — the agent cannot use soliloquy to escape the
framework.

**Conclusion merges, chain stays.** `conclude_soliloquy()` writes a
`SoliloquyConclusionNode` carrying `conclusion_content_hash` (public)
and `deliberation_chain_hash`. Only the conclusion is absorbed into the spine; the
deliberation chain remains sealed inside the `SoliloquySegmentNode`.

#### 19.4.3 Deliberation Chain Binding

**The deliberation chain is bound by content, not by name.** `deliberation_chain_hash` is over the deliberation Segments' content hashes in order — order is meaning in a deliberation — so a human auditor with access (G-27) verifies the chain against the conclusion without the content being in the hash. An empty chain is a valid chain. The conclusion binds the chain hash, the public summary, the spine Segment it merged into and how it terminated; duration is derived and is not bound.

The 4.x soliloquy's two constructions collapsed to the single one above. 4.x offered two content-hash policies, `HASH_PLACEHOLDER` (identity and time) and `FULL_CONTENT` (identity, time and the deliberation chain as written at open); the chain does not exist when a soliloquy opens, so the two differed in nothing a verifier could use, and the 4.x chain hash was over the Segments' *identifiers* joined by `|`, which binds nothing about what was thought. `SoliloquyContentHashPolicy` is retired; the 4.x forms (`SOLILOQUY_PLACEHOLDER:`, `SOLILOQUY_FULL:`, `DELIBERATION_CHAIN:`, `SOLILOQUY_CONCLUSION:`) are superseded by §19.4.2 and retained only as the definitions of nodes already written under 4.x.

### 19.5 Phase 4 — Prescriptive Enforcement

Detection moves from descriptive (retroactive analysis) to prescriptive
(active, at segment write time).

#### 19.5.1 CoherenceFingerprint

Embedded per segment at write time:

| Field | Purpose |
|-------|---------|
| `topic_vector` | Caller-supplied embedding |
| `intent_class` | CONTINUE / EXPAND / SHIFT / RESOLVE / INTRODUCE |
| `objective_hash` | `sha3_256("OBJECTIVE:" + canonicalized objective)` |
| `drift_from_spine` | 0.0–1.0 cosine distance |
| `consecutive_drift_count` | Persisted across turns |
| `detection_state` | NOMINAL / WATCHING / CANDIDATE / MATERIALIZED |

A `CoherenceFingerprint` has **no content hash**. It is a diagnostic satellite in the sense of §5.7.1: it records a detector's reading and never enters a seal or a chain. The 4.x `FINGERPRINT:` prefix is retired with no successor; a fingerprint that needs to be attested is attested by the audit record of the transition it triggered.

**G-29 (Write-Time Fingerprint Invariant).** Fingerprints must be
computed at segment write time. `enforce_write_time_fingerprint(None)`
raises — retroactive fingerprinting defeats the detection window.

#### 19.5.2 Detection State Machine

`advance_detection_state(prior_state, prior_count, drift, obj_changed, intent, thresholds)`
is a pure function. Default thresholds match the spec:

| Target state | Drift ≥ | Consecutive turns ≥ |
|--------------|--------|---------------------|
| WATCHING | 0.3 | 1 |
| CANDIDATE | 0.3 | 3 |
| MATERIALIZED | 0.5 | 5 |

Two overrides force immediate CANDIDATE regardless of drift:
- `objective_hash` changed between consecutive observations
- `intent_class == INTRODUCE`

Drift below `watching_drift` resets the count to 0 and returns state to
NOMINAL. Thresholds are tunable per-episode-type via
`DetectionThresholds`.

#### 19.5.3 Write Intercept Protocol

`intercept_segment_write()` is the application hook. Sequence:

1. Compute `objective_hash` from the current episode objective.
2. Call `detect_branch_candidate()` — reads last fingerprint, advances
   state, computes `materialized_recommendation` if the state
   transitions to MATERIALIZED for the first time.
3. Persist the new fingerprint via the registry.
4. Return `DetectionResult`. If the result carries a
   `materialized_recommendation`, the caller SHOULD invoke
   `create_branch(declaration_type=RETROACTIVE, source_segment_id=rec.source_segment_id)`.
   The recommendation anchors at the last NOMINAL segment — the point
   before drift began.

`detect_branch_candidate()` is pure-read; only
`intercept_segment_write()` persists.

#### 19.5.4 ConfirmationCache

Prevents the confirmation loop when a detected candidate is confirmed
as a legitimate branch. TTL is measured in episode turns:

```
confirmation_valid_until = confirmed_at_turn + valid_for_turns
```

Lookup is case- and whitespace-insensitive on the action description.
Expiry is checked at read time; expired entries are discarded.

### 19.6 Edge and Relationship Summary

| Edge | From → To | Phase |
|------|-----------|-------|
| `BRANCH_ORIGIN` | Episode → BranchPoint | 1 |
| `BRANCH_TERMINUS` | BranchPoint → BranchTerminus | 1 |
| `AUDIT_TRAIL` | Episode → AuditRecord | 1 |
| `FORK_ORIGIN` | Episode → ForkPoint | 2 |
| `MERGE_INTO` | Source Episode → MergePoint | 2 |
| `MERGE_TARGET` | MergePoint → Target Episode | 2 |
| `BRANCH_RETURN` | BranchTerminus(MERGED) → MergePoint | 2 |
| `ASIDE_OPEN` | Episode → Aside | 3 |
| `ASIDE_CLOSED` | Aside → AsideTerminus | 3 |
| `SOLILOQUY_OPEN` | Episode → Soliloquy | 3 |
| `SOLILOQUY_CONCLUDED` | Soliloquy → SoliloquyConclusion | 3 |
| `FINGERPRINTS` | Episode → CoherenceFingerprint | 4 |
| `FORK_ORIGIN` (departure) | Origin Episode → DepartureForkPoint | D |
| `FORK_RETURN` | Origin Episode → ForkReturn | D |
| `RETURNED_FROM` | ForkReturn → Fork Episode | D |

### 19.7 Implementation Status

All four BFM phases **plus the Phase D departure-fork lifecycle** are implemented
and covered by unit tests against the reference adapter (mocked driver). See
`tests/unit/protocol/test_phase2_*.py`, `test_phase3_*.py`, `test_phase4_*.py`, and
the departure-fork suites in `test_phase2_operations.py` (`TestCreateDepartureFork`,
`TestDepartureForkFSM`).

The following are **known limitations / forward-compatible extensions** —
deliberately scoped out of this version, non-breaking to add later, and safe to
build on:

1. **`target_merkle_root_post`** in `execute_merge()` is computed
   deterministically from pre-merge roots and resolutions rather than
   from full spine recomputation. Full recomputation requires a
   branch-aware segment model (segments tagged with `branch_id`), which
   is a forward-compatible extension.
2. **`find_common_ancestor()`** walks one level — from the branch's
   originating BranchPoint to the target spine. Multi-level nested
   merges require iterative traversal (forward-compatible).
3. **Return-obligation checks** (`check_aside_return_obligation`,
   `check_soliloquy_return_obligation`) are available as callable
   guards but are not yet invoked from the episode-seal path; the
   integration is owned by the seal implementation.
4. **Access-policy runtime enforcement** (audit on ESCALATION_ONLY reads)
   is spec'd at the coordination layer and left to the application.

## 20. Cross-Episode Linking & Grouping

This section defines cross-episode linking and grouping — how Episodes connect and relate across time (continuation, supersession, branching, informing, references, spawning). It integrates the normative content first published as **Amendment v2.0** (SPEC v3.0.0); that amendment file is now historical-reference only. The internal §1–§12 numbering below is the amendment's original scheme, scoped within §20.

### Part I — Cross-Episode Linking

#### §1 Protocol Constants

Named constants replace magic numbers throughout the inference pipeline. These values are protocol-level defaults; calibration is implementation-side (see §12 — behavioral tier).

```
DISCOVERY_THRESHOLD    = 0.75   // minimum composite score to surface a candidate to human review
AUTO_ACCEPT_THRESHOLD  = 0.90   // composite score above which a link may be auto-accepted without human review
```

**Calibration narrative:** Begin conservative. The rejection signal produced by `CANDIDATE_REJECTED` audit events (§5) is the primary input for threshold tuning. A high rejection rate at scores near `DISCOVERY_THRESHOLD` indicates the threshold should be raised; a low proposal rate with known missed links indicates it should be lowered. Threshold adjustment is an implementation decision (§12 behavioral tier); the protocol records the threshold value at the time of each inference event (§12 audit-the-decision pattern).

---

#### §2 `EpisodeLink` Node — Amended Schema

```
EpisodeLink {
  // Identity — immutable
  link_id:               UUID
  source_episode:        EpisodeID
  target_episode:        EpisodeID
  created_at:            Timestamp
  created_by:            AgentID

  // Semantic characterization
  link_type:             LinkType              // see §3
  link_strength:         Float [0.0, 1.0]      // semantic similarity score; 0.0 = no semantic relationship, 1.0 = near-identical
  is_inferred:           Boolean               // true = system-generated candidate; false = human-asserted

  // Inference provenance — immutable once set
  inference_signals:     Signal[]              // see §4
  inference_threshold:   Float                 // value of DISCOVERY_THRESHOLD at inference time
  retroactive:           Boolean               // true = link created after source episode crystallization

  // Health state — mutable
  health_state:          LinkHealthState        // VALID | STALE | FROZEN | BROKEN | QUARANTINED
  health_checked_at:     Timestamp
  source_version:        SemVer                // version of source episode at link creation
  target_version:        SemVer                // version of target episode at link creation

  // Quarantine
  quarantine_reason:     Optional<String>
  quarantined_at:        Optional<Timestamp>
  quarantine_resolved_at:    Optional<Timestamp>    // set when quarantine exits
  quarantine_resolution:     Optional<QuarantineResolution>  // CONFIRMED | DISSOLVED | ESCALATED

  // Binding to the two ends' sealed states at link creation (5.0.0)
  source_episode_root:   Optional<Hash>        // Episode root of the source when it was sealed at link creation; null otherwise
  target_episode_root:   Optional<Hash>        // likewise for the target

  // Integrity
  content_hash:          Hash                  // EPISODE_LINK:v2: — see below
}
```

**Content hash.** A link is a claim about a relationship between two Episodes in *specific states*, and its hash binds exactly that claim:

```
signal_hash = SHA3-256( "LINK_SIGNAL:v2:" ‖ STRING(signal_type) ‖ FLOAT(signal_weight) ‖ FLOAT(signal_value) ‖ TIMESTAMP(computed_at) )

content_hash = SHA3-256( "EPISODE_LINK:v2:" ‖ UUID(link_id) ‖ UUID(source_episode) ‖ UUID(target_episode)
                         ‖ HASH(source_episode_root) | NULL ‖ HASH(target_episode_root) | NULL
                         ‖ TIMESTAMP(created_at) ‖ STRING(link_type) ‖ FLOAT(link_strength) ‖ BOOL(is_inferred)
                         ‖ LIST(HASH)(inference_signal_hashes) ‖ FLOAT(inference_threshold) | NULL ‖ BOOL(retroactive)
                         ‖ STRING(source_version) | NULL ‖ STRING(target_version) | NULL )
```

**What a link binds on each end.** The end's Episode identifier, always; and the end's Episode root at link creation when that end was sealed then, NULL when it was not. A link from or to a sealed Episode is therefore a claim about a specific sealed state, not merely a name: if the source is later re-sealed under a successor, the link says which state it was made against. A sealed end with a NULL root is nonconformant — the writer had the root and declined to bind it — and a verifier holding the seal records checks this; `retroactive` (the source was crystallized before the link) therefore implies a non-NULL `source_episode_root`. The version strings remain as the human-readable form of the same claim.

**What a link binds about itself.** Its type, its strength as an exact real number, whether it was inferred, and if so every signal that contributed — each hashed on its own with its type, weight, value and time, listed in the order recorded — and the threshold in force: §12.2's audit-the-decision, made a commitment.

**What a link does not bind.** `created_by` — provenance, by the §5.7.1 rule, the audit chain's. `health_state`, `health_checked_at`, `quarantine_reason`, `quarantined_at`, `quarantine_resolved_at` and `quarantine_resolution` — lifecycle, whose integrity is the audit chain's (§8). The hash is fixed at creation and never re-stamped. (4.x bound the four health and quarantine fields, so a 4.x link's `content_hash` changed whenever its health did and committed to no stable claim; the 4.x `LINK_INTEGRITY` proof, recomputing from current fields, could detect only a row whose hash had not been re-stamped. The 4.x form is superseded by `EPISODE_LINK:v2:` above and retained only as the definition of links already written under 4.x.)

---

#### §3 Link Type Taxonomy

| Type | Semantics | Mutual Exclusivity |
|------|-----------|-------------------|
| `CONTINUES_FROM` | Direct continuation of prior episode | ⊕ `SUPERSEDES`, ⊕ `BRANCHES_FROM` |
| `SUPERSEDES` | This episode replaces target | ⊕ `CONTINUES_FROM` |
| `BRANCHES_FROM` | Divergent thread from target | ⊕ `CONTINUES_FROM` |
| `INFORMED_BY` | Prior knowledge dependency, not continuation | — |
| `REFERENCES` | Audit-only citation; non-loading on resumption | — |
| `SPAWNED_FROM` | Task/sub-episode origin | — |
| `MERGED_INTO` | Convergence record | — |
| `PEER_REVIEWED_BY` | Cross-agent review relationship | — |

**Resumption isolation rule:** On episode resumption, the loader MUST follow `CONTINUES_FROM` and `SUPERSEDES` links (spine traversal) and MAY follow `INFORMED_BY` and `SPAWNED_FROM` links up to one hop. `REFERENCES` links are non-loading — they are available for audit but do not trigger episode content retrieval.

---

#### §4 Inference Signal Specification

Signal combination is implementation-side (§12 behavioral tier). The protocol requires that all signals contributing to a candidate's composite score be recorded in `inference_signals` at the time of candidate proposal.

```
Signal {
  signal_type:    SignalType    // SEMANTIC_SIMILARITY | PARTICIPANT_OVERLAP | TEMPORAL_PROXIMITY | EXPLICIT_REFERENCE | SHARED_ARTIFACT
  signal_weight:  Float         // weight applied to this signal in composite score computation
  signal_value:   Float         // raw signal value before weighting
  computed_at:    Timestamp
}
```

**Audit-the-decision pattern (§12):** The protocol does not mandate how signals are combined. It mandates that the combination — which signals, which weights, which threshold — is recorded. This record is the basis for calibration and retrospective audit.

---

#### §5 Audit Event Types — Cross-Episode Linking

```
AuditEventType (linking):
  LINK_PROPOSED          // inference candidate surfaced; score >= DISCOVERY_THRESHOLD
  LINK_ACCEPTED          // human-confirmed or auto-accepted (score >= AUTO_ACCEPT_THRESHOLD)
  LINK_REJECTED          // human-rejected candidate
  CANDIDATE_REJECTED     // inference candidate below threshold, not surfaced
  LINK_HEALTH_CHANGED    // health state transition recorded
  LINK_QUARANTINED       // link moved to QUARANTINED state
  LINK_QUARANTINE_RESOLVED   // quarantine exited (CONFIRMED | DISSOLVED | ESCALATED)
  QUARANTINE_ESCALATED   // quarantine escalated to human review after TTL — §11.3.3
```

**`CANDIDATE_REJECTED` note:** This event fires when an inference candidate is computed but falls below `DISCOVERY_THRESHOLD` and is therefore not surfaced for human review. Recording it enables retrospective analysis of the threshold calibration — if known-good links were suppressed, the threshold was too high.

---

#### §6 Link Health State Machine

```
LinkHealthState:
  VALID        // target episode exists and version delta is within tolerance
  STALE        // target episode has advanced by minor/patch version since link creation
  FROZEN       // target episode is crystallized; link is permanently anchored to crystallized version
  BROKEN       // target episode unreachable or deleted
  QUARANTINED  // link flagged for integrity review; excluded from active traversal
```

**State transitions:**

```
VALID       → STALE        (target minor/patch version advance)
VALID       → FROZEN       (target episode crystallizes)
VALID       → BROKEN       (target episode deleted or unreachable)
VALID       → QUARANTINED  (orphan detection or integrity flag)
STALE       → BROKEN       (target episode deleted)
STALE       → QUARANTINED  (orphan detection)
QUARANTINED → VALID        (quarantine resolved: CONFIRMED)
QUARANTINED → BROKEN       (quarantine resolved: DISSOLVED — link invalid)
QUARANTINED → ESCALATED    (quarantine TTL exceeded; human review required — §11.3.3)
BROKEN      → QUARANTINED  (re-evaluation triggered)
```

**Major version advance:** A link where the target episode has advanced by a major version since link creation MUST be routed to human review. The link remains `VALID` or `STALE` during review; it does not automatically transition to `BROKEN`.

---

### Part II — Episode Grouping Interface

#### §7 `MembershipRecord` Node — Amended Schema

```
MembershipRecord {
  // Identity — immutable
  record_id:             UUID
  episode_id:            EpisodeID
  group_id:              GroupID
  group_system:          String           // "claude_project" | "notion_database" | "astp_native" | ...
  asserted_at:           Timestamp
  asserted_by:           AgentID

  // Membership characterization — included in content_hash
  membership_role:       MembershipRole   // PRIMARY | SUPPORTING | REFERENCE | ARCHIVED

  // Succession
  supersedes_record_id:  Optional<UUID>   // prior MembershipRecord this record replaces
  succession_reason:     Optional<String> // why this record supersedes the prior

  // Integrity — immutable once set
  content_hash:          Hash             // SHA3-256 of: record_id + episode_id + group_id + group_system + asserted_at + asserted_by + membership_role + supersedes_record_id + succession_reason
}
```

**Immutability rule:** `MembershipRecord` nodes are append-only. Membership changes are recorded by creating a new `MembershipRecord` with `supersedes_record_id` pointing to the prior record. The prior record is never modified or deleted. The active record for a `(episode_id, group_id)` pair is the record with no `superseded_by_record_id` in the succession chain.

---

#### §8 `ConformanceDeclaration` Node — Amended Schema

```
ConformanceDeclaration {
  // Identity — immutable
  declaration_id:        UUID
  group_id:              GroupID
  group_system:          String
  declared_at:           Timestamp
  declared_by:           AgentID

  // Versioning
  declaration_version:   SemVer           // major.minor.patch

  // Capabilities — included in content_hash
  capabilities:          Capability[]

  // Succession — excluded from content_hash
  superseded_by:         Optional<UUID>   // declaration_id of successor

  // Integrity
  declaration_hash:      Hash             // SHA3-256 of: declaration_id + group_id + group_system + declared_at + declared_by + declaration_version + capabilities
}
```

**Version semantics:**

| Change type | Version bump | Effect |
|-------------|-------------|--------|
| Field rename, type change, removal | Major | Breaking — existing `MembershipRecord` hashes may be invalid; re-verification required |
| New optional field | Minor | Compatible — existing records remain valid |
| Documentation, threshold change | Patch | Compatible — no schema effect |

**Succession rule:** When a `ConformanceDeclaration` is superseded, the prior declaration is updated with `superseded_by` pointing to the new declaration. The `superseded_by` field is excluded from `declaration_hash` — it is a lifecycle annotation, not a content field.

---

#### §9 Phase Label Scoping

Phase labels in this amendment are scoped to their document. There is no global phase namespace.

- **Cross-Episode Linking phases** are labeled: Linking Phase 1, Linking Phase 2, etc.
- **Grouping Interface phases** are labeled: Grouping Phase 1, Grouping Phase 2, etc.

Implementations referencing phases in documentation or tooling MUST use scoped labels. Bare phase numbers (e.g., "Phase 3") without document scope are non-conforming in any context where ambiguity is possible.

---

### Part III — Implementation Coordination, Verification & Lifecycle Governance

#### §11 Implementation Architecture

> This section is normative. §11.1–§11.3 specify storage architecture, verification requirements, and lifecycle governance that implementations must honor to claim conformance with Amendment v2.0. §11.4 is the canonical audit event registry. §11.5 specifies consistency requirements.

---

#### §11.1 Storage Architecture

##### 11.1.1 Consistency Model

The protocol names four storage **roles**. They are roles, not products: the provider that fills each role is the implementer's choice (§2.5.3), and one system MAY fill more than one role provided it meets the obligations of each. The role names are those of §12.1.

| Role | Holds | Consistency obligation |
|------|-------|------------------------|
| **Authoritative structural store** | Structural ground truth — links, membership records, declarations, and their relationships | Written synchronously. The single source of truth for structural state. |
| **Append-only audit store** | The audit history | Written synchronously. Authoritative for the event log. Never modified, never deleted. |
| **Semantic search index** | Vectors used to discover link candidates | Eventually consistent with the structural store. Derived; never authoritative. |
| **Ephemeral coordinator** | Working state — caches and queues | Eventually consistent. Always reconstructable from the structural and audit stores. |

**The authoritative structural store is the single source of truth for structural state.** No read operation on structural data (link health, membership records, declaration versions) may serve a response that contradicts it. Divergence of the semantic search index or the ephemeral coordinator from the structural store is a consistency error, not an alternative view.

##### 11.1.2 Structural Records

New record types and relationships introduced in Amendment v2.0. The notation is illustrative — it names what must be recorded and how records relate, not how an adapter represents them:

```
// Record types
EpisodeLink {
  link_id,
  link_strength,              // Float [0.0, 1.0]
  is_inferred,                // Boolean
  health_state,               // LinkHealthState enum
  quarantine_reason,          // Optional<String>
  quarantined_at,             // Optional<Timestamp>
  quarantine_resolved_at,     // Optional<Timestamp>
  quarantine_resolution       // Optional<QuarantineResolution>
}

MembershipRecord {
  record_id,
  membership_role,            // included in content_hash
  content_hash,
  supersedes_record_id        // Optional — succession
}

ConformanceDeclaration {
  declaration_id,
  declaration_version,        // SemVer
  declaration_hash,
  superseded_by               // Optional — succession; excluded from hash
}

// Relationships
Episode            —LINKED_TO {via: link_id}→   Episode
MembershipRecord   —SUPERSEDES→                 MembershipRecord (prior)
ConformanceDeclaration —SUPERSEDED_BY→          ConformanceDeclaration (successor)
Episode            —MEMBER_OF {record_id}→      EpisodeGroup
```

**Active-record index:** Implementations MUST maintain a materialized index for the active `MembershipRecord` per `(episode_id, group_id)` pair — defined as the record with no `superseded_by_record_id`. This is a storage-layer obligation, not a protocol mandate on query strategy.

##### 11.1.3 Semantic Search Index

Discovery uses two vector spaces, which MUST be kept separate:

| Vector space | One entry per | Required payload |
|--------------|---------------|------------------|
| **Episode content** | Episode | `episode_id`, `spine_version`, `indexed_at`, `discovery_threshold_at_index`, `auto_accept_threshold_at_index` |
| **Participant context** | (Episode, participant) | `episode_id`, `participant_id`, `context_type` |

The index stores per-Episode vectors. Link candidates are the *result* of a similarity query over them; candidates are not stored objects.

**Threshold payload fields:** `discovery_threshold_at_index` and `auto_accept_threshold_at_index` record the protocol threshold values in effect at the time this vector was indexed. This enables retrospective comparison — if thresholds were recalibrated between index time and query time, the stored values allow an auditor to determine whether a link would have been proposed under the prior regime. This is an audit-the-decision application (§12).

**Embedding model, dimensionality and distance metric are implementation choices**, and the two vector spaces need not share them — participant identity signals occupy a smaller semantic space than full episode content, and a lower-dimensional model is appropriate there. Implementations MUST NOT mix embeddings from different model families within the same vector space.

##### 11.1.4 Ephemeral Coordinator (Working State)

The coordinator holds three kinds of working state:

| State | Scope | Notes |
|-------|-------|-------|
| **Quarantine queue** | One per Episode, ordered by quarantine deadline | The default quarantine TTL is implementation-configurable. |
| **Threshold calibration state** | Workspace | Current `DISCOVERY_THRESHOLD` and `AUTO_ACCEPT_THRESHOLD`, with a history of calibration snapshots. |
| **Link health cache** | One per link | Cached `health_state` and the time it was checked. |

Key names, data structures and encodings are implementation choices.

**Quarantine queue scope:** The quarantine queue MUST be scoped per Episode. A single global queue across all Episodes would create scaling problems and scope confusion — a quarantine event in one Episode would be processed in the context of another. Implementations using a single global queue are non-conforming.

**The coordinator is always reconstructable.** All coordinator state can be rebuilt from the structural store and the audit store. Coordinator failure does not constitute data loss; it constitutes a consistency window until reconstruction completes.

---

#### §11.2 Verification Architecture

##### 11.2.1 Proof Types

Four proof types are defined for this amendment. A fifth (non-existence proof) is flagged as a known gap.

| Proof Type | What It Proves | Verified Against |
|------------|---------------|-----------------|
| `LINK_INTEGRITY` | `content_hash` matches canonical field set | Structural store |
| `MEMBERSHIP_CHAIN` | Succession chain is unbroken and hashes are valid | Structural store |
| `DECLARATION_COMPATIBILITY` | Version transition is compatible (minor/patch) or breaking (major) | Structural store |
| `AUDIT_COMPLETENESS` | All required audit events are present for a lifecycle | Audit store |

**Known gap — non-existence proof:** Proof that no `EpisodeLink` exists between Episode A and Episode B is not specified in this amendment. This is a meaningful proof type — "we never connected these two episodes" is an auditable claim — but specifying it requires additional Merkle commitments not introduced here. Implementations requiring negative-space proofs should treat this as a future amendment item.

##### 11.2.2 `LINK_INTEGRITY` Proof

```
Proof {
  proof_type:     LINK_INTEGRITY
  link_id:        UUID
  claimed_hash:   Hash           // hash stored in EpisodeLink.content_hash
  computed_hash:  Hash           // hash recomputed from canonical fields at proof time
  field_snapshot: {              // the bound fields (§2) at proof time
    link_id, source_episode, target_episode, source_episode_root, target_episode_root,
    created_at, link_type, link_strength, is_inferred, inference_signals,
    inference_threshold, retroactive, source_version, target_version
  }
  verified_at:    Timestamp
  verified_by:    AgentID
  result:         VALID | INVALID
}
```

##### 11.2.3 `MEMBERSHIP_CHAIN` Proof

```
Proof {
  proof_type:       MEMBERSHIP_CHAIN
  episode_id:       EpisodeID
  group_id:         GroupID
  chain_length:     Integer        // number of MembershipRecord nodes in succession chain
  chain_hashes:     Hash[]         // content_hash of each record, oldest first
  active_record_id: UUID           // record_id of the active (terminal) record
  verified_at:      Timestamp
  verified_by:      AgentID
  result:           VALID | INVALID | BROKEN_CHAIN
}
```

##### 11.2.4 `DECLARATION_COMPATIBILITY` Proof

```
Proof {
  proof_type:          DECLARATION_COMPATIBILITY
  prior_version:       SemVer
  new_version:         SemVer
  change_classification: COMPATIBLE | BREAKING
  affected_records:    UUID[]      // MembershipRecord IDs requiring re-verification if BREAKING
  verified_at:         Timestamp
  verified_by:         AgentID
  result:              VALID | INVALID
}
```

##### 11.2.5 `AUDIT_COMPLETENESS` Proof

```
Proof {
  proof_type:       AUDIT_COMPLETENESS
  subject_id:       UUID           // link_id or record_id
  subject_type:     EPISODE_LINK | MEMBERSHIP_RECORD
  required_events:  AuditEventType[]
  present_events:   AuditEventType[]
  missing_events:   AuditEventType[]
  verified_at:      Timestamp
  verified_by:      AgentID
  result:           COMPLETE | INCOMPLETE
}
```

##### 11.2.6 Human Ratification Verification

Human ratification of a link or membership record is verified against the crystallization chain entry in the Episode of Record.

**Session record definition:** The session record is the crystallization chain entry in the Episode of Record — the sealed spine position produced by the ratifying agent's ratification commit, verifiable against the Episode's Merkle root. For approvals by the ratifying human principal within the Episode of Record, the session record is the sealed spine position at the crystallization event, counter-signed by the ratifying human principal's approval key.

##### 11.2.7 Encryption at Rest

`MembershipRecord` content is encrypted at rest with a per-Episode key.

**Key derivation dependency:** Per-Episode encryption key derivation is not fully specified in this amendment. Implementations should treat key derivation as a future amendment item; this clause is aspirational pending that specification. The encryption-at-rest requirement stands; the key derivation mechanism is deferred.

---

#### §11.3 Lifecycle Governance

##### 11.3.1 Quarantine Lifecycle

```
Quarantine entry:
  1. Orphan detection OR integrity flag triggers LINK_QUARANTINED audit event
  2. EpisodeLink.health_state → QUARANTINED
  3. Link added to ariadne:quarantine:queue:{episode_id} with deadline = now() + ariadne:quarantine:ttl
  4. Link excluded from active traversal during quarantine

Quarantine resolution (before TTL):
  CONFIRMED:  Link validated; health_state → VALID; quarantine_resolved_at + quarantine_resolution set; LINK_QUARANTINE_RESOLVED audit event
  DISSOLVED:  Link invalid; health_state → BROKEN; quarantine_resolved_at + quarantine_resolution set; LINK_QUARANTINE_RESOLVED audit event

Quarantine escalation (TTL exceeded — §11.3.3):
  ESCALATED:  health_state remains QUARANTINED; QUARANTINE_ESCALATED audit event; human review required
```

##### 11.3.2 MembershipRecord Succession Lifecycle

```
Succession entry:
  1. New MembershipRecord created with supersedes_record_id = prior record_id
  2. Prior record updated: superseded_by_record_id = new record_id (lifecycle annotation only; excluded from content_hash)
  3. Active-record index updated to point to new record
  4. Audit event recorded

Succession is irreversible. Prior records are never deleted.
```

##### 11.3.3 Quarantine Escalation

```
AuditEvent: QUARANTINE_ESCALATED {
  link_id:           UUID
  episode_id:        EpisodeID
  quarantined_at:    Timestamp
  ttl_deadline:      Timestamp
  escalated_at:      Timestamp
  escalation_reason: String      // "TTL_EXCEEDED" | "INTEGRITY_UNRESOLVABLE" | "HUMAN_REQUIRED"
}
```

Escalated links remain in `QUARANTINED` state. They are not auto-resolved. Human review is required to transition to `CONFIRMED` or `DISSOLVED`.

---

#### §11.4 Audit Event Registry

Complete registry of all audit events introduced in Amendment v2.0:

| Event Type | Trigger | Required Fields | Storage |
|------------|---------|-----------------|---------|
| `LINK_PROPOSED` | Candidate score >= DISCOVERY_THRESHOLD | link_id, score, signals, threshold | Audit store |
| `LINK_ACCEPTED` | Human confirmation or auto-accept | link_id, accepted_by, method | Audit store |
| `LINK_REJECTED` | Human rejection of proposed candidate | link_id, rejected_by, reason | Audit store |
| `CANDIDATE_REJECTED` | Candidate below DISCOVERY_THRESHOLD | episode_pair, score, threshold | Audit store |
| `LINK_HEALTH_CHANGED` | Health state transition | link_id, prior_state, new_state | Audit store |
| `LINK_QUARANTINED` | Link moved to QUARANTINED | link_id, reason, ttl_deadline | Audit store |
| `LINK_QUARANTINE_RESOLVED` | Quarantine exited | link_id, resolution, resolved_by | Audit store |
| `QUARANTINE_ESCALATED` | Quarantine TTL exceeded | link_id, escalation_reason | Audit store |
| `MEMBERSHIP_RECORD_CREATED` | New MembershipRecord asserted | record_id, episode_id, group_id | Audit store |
| `MEMBERSHIP_RECORD_SUPERSEDED` | Succession recorded | prior_record_id, new_record_id | Audit store |
| `DECLARATION_VERSION_BUMPED` | ConformanceDeclaration versioned | declaration_id, prior_version, new_version, classification | Audit store |
| `DECLARATION_SUPERSEDED` | Declaration succeeded | prior_declaration_id, new_declaration_id | Audit store |

All audit events are stored in the append-only audit store. Audit events are never modified or deleted.

---

#### §11.5 Consistency Requirements

##### 11.5.1 Write Path

```
1. Write to the authoritative structural store (synchronous — must succeed before continuing)
2. Append to the audit store (synchronous — must succeed before continuing)
3. Propagate to the semantic search index (asynchronous — within consistency window)
4. Update the ephemeral coordinator's caches and queues (asynchronous — within consistency window)
```

Steps 1 and 2 are atomic from the protocol's perspective. A write that succeeds in the structural store but fails in the audit store is a partial write and MUST be retried or rolled back.

##### 11.5.2 Consistency Window SLA

Implementations MUST define a maximum consistency window for propagation to the semantic search index and the ephemeral coordinator.

**Required SLA:**
- Typical propagation: < 60 seconds
- Maximum propagation: 5 minutes

Implementations exceeding the maximum propagation window without a documented exception are non-conforming at the state tier (§12). Implementations MUST expose a consistency status endpoint or mechanism that allows callers to determine whether the semantic search index and the ephemeral coordinator are within the consistency window.

##### 11.5.3 Sequence Numbers and Timestamps

Two ordering mechanisms are used in this amendment. They are complementary, not redundant:

- **Sequence numbers** are scoped per-Episode and are the basis for completeness proofs within an Episode. A sequence gap within an Episode's audit log indicates a missing event.
- **Timestamps assigned by a workspace-wide monotonic timestamp authority** are the basis for ordering across Episodes. Cross-Episode temporal ordering uses timestamps, not sequence numbers, because sequence scopes do not extend across Episode boundaries.

Implementations MUST NOT use sequence numbers for cross-Episode ordering. Implementations MUST NOT use timestamps as the sole basis for within-Episode completeness proofs.

---

### §12 Protocol Scope and Conformance Boundaries

#### 12.1 The Three-Tier Taxonomy

This protocol is a contract about externalities. Internal implementation choices are sovereign.

| Tier | What it covers | Conformance |
|------|---------------|-------------|
| **Wire tier** | Schemas, edge types, hash preimages | **Required** |
| **State tier** | Lifecycle enums, audit event types, consistency SLAs | **Required** |
| **Behavioral tier** | Scoring algorithms, embedding choices, threshold tuning, internal indexing | **Not required** |

**Wire tier** conformance makes two implementations interoperable — they can exchange `EpisodeLink`, `MembershipRecord`, and `ConformanceDeclaration` structures and verify each other's hashes.

**State tier** conformance makes audit logs comparable across implementations — a third party can verify lifecycle events and consistency guarantees without knowing implementation internals.

**Behavioral tier** is sovereign. The protocol does not mandate how signals are combined, which embedding model is used, or how thresholds are tuned. These are implementation decisions.

#### 12.2 The Audit-the-Decision Pattern

Where implementation choice is permitted at the behavioral tier, the protocol mandates the audit record — what was computed, with which threshold, by which signal — not the value.

This pattern resolves all behavioral-tier questions in this amendment:

| Question | Resolution |
|----------|-----------|
| How are signals combined? | Implementation-side. Record: which signals, which weights, which composite score. |
| Which embedding model? | Implementation-side. Record: model identifier at index time. |
| What threshold values? | Implementation-side. Record: threshold values at inference time. |
| When to recalibrate? | Implementation-side. Record: prior and new threshold values, calibration event. |

**The audit record is the protocol artifact.** The decision is the implementation artifact.

#### 12.3 Future Amendment Guidance

Gaps deferred from this amendment that future amendments should address:

1. **Non-existence proofs** — Proof that no `EpisodeLink` exists between two Episodes (§11.2.1)
2. **Per-Episode encryption key derivation** — Key derivation mechanism for `MembershipRecord` encryption at rest (§11.2.7)
3. **Behavioral tier calibration protocol** — Optional (non-required) standard for threshold calibration reporting, enabling cross-implementation comparison without mandating algorithm

---

### Appendix A — Breaking Change Reference

Changes that constitute major version bumps to `ConformanceDeclaration`:

- Renaming any field in `EpisodeLink`, `MembershipRecord`, or `ConformanceDeclaration` that appears in a `content_hash` preimage
- Changing the type of any such field
- Removing any such field
- Changing the hash algorithm or canonical serialization format

Changes that constitute minor version bumps:

- Adding a new optional field to any schema node
- Adding a new `LinkType` value
- Adding a new `AuditEventType`
- Adding a new `LinkHealthState` value

Changes that constitute patch version bumps:

- Documentation corrections
- Threshold default value changes (behavioral tier)
- Editorial clarifications with no schema effect

---

### Appendix B — Conformance Checklist

An implementation claiming conformance with Amendment v2.0 MUST:

**Wire tier:**
- [ ] Implement `EpisodeLink` with all fields in §2, including `link_strength`, `is_inferred`, quarantine fields
- [ ] Implement `MembershipRecord` with `membership_role` in content_hash and succession fields
- [ ] Implement `ConformanceDeclaration` with `declaration_version` and succession fields
- [ ] Compute `content_hash` and `declaration_hash` using specified canonical field sets

**State tier:**
- [ ] Implement all `LinkHealthState` values including `QUARANTINED`
- [ ] Implement all `AuditEventType` values in §11.4
- [ ] Implement quarantine lifecycle including TTL and escalation (§11.3.1, §11.3.3)
- [ ] Scope the quarantine queue per Episode (§11.1.4); a single global queue is non-conforming
- [ ] Define and publish consistency window SLA within bounds specified in §11.5.2
- [ ] Use sequence numbers for within-Episode completeness proofs; timestamps assigned by a workspace-wide monotonic timestamp authority for cross-Episode ordering

**Behavioral tier (sovereign — no conformance requirement):**
- Signal combination algorithm
- Embedding model selection
- Threshold calibration strategy
- Internal indexing implementation


## 21. Layer 3 — Workflow & Execution DAG

This section defines **Layer 3** — the Workflow & Execution DAG, the provenance record of *how* an Episode's cognition was carried out (workflow declarations, execution steps, skill invocations). Layer 3 is cryptographically isolated from the Spine: it references Layers 1/2 by ID only and never participates in Spine hashing. It integrates the normative content first published as **Amendment v3.0** (SPEC v3.1.0); that amendment file is now historical-reference only. The CIA Declaration conformance rule (originally numbered G-19, which collided with the §19 Branch/Fork/Merge taxonomy) is **renumbered G-36** here. The internal §1–§13 numbering below is the amendment's original scheme, scoped within §21.

### Part I — Layer 3 Architecture

#### §1 Three-Layer Cognitive Model

The ASTP protocol now defines **three layers** of cryptographic persistence, each owned by a distinct authority and each isolated from the others' hash integrity:

```
┌──────────────────────────────────────────────────────────────┐
│  LAYER 1 — Merkle Spine (kernel-owned, hash-chained)         │
│  EpisodeNode, IntentionNode, BeliefNode, SignalNode, …       │
│  → Authoritative cognitive record. Owned by the protocol     │
│    kernel implementation. Hash-chained. Witness-signable.    │
└────────────────────────┬─────────────────────────────────────┘
                         │ referenced by ID only
┌────────────────────────▼─────────────────────────────────────┐
│  LAYER 2 — Episode Content (Episode spine tree)              │
│  Segments, BranchPoints, HITLEventNodes                      │
│  → Episode body. Adaptive tree under the Spine.              │
└────────────────────────┬─────────────────────────────────────┘
                         │ referenced by ID only
┌────────────────────────▼─────────────────────────────────────┐
│  LAYER 3 — Workflow & Execution DAG (CIA-owned)              │
│  WorkflowDeclaration, ExecutionNode, SkillInvocation         │
│  and, from 8.0.0, the shape types of §15 and §16             │
│  → What was done. Written by the workspace's Cognitive       │
│    Implementation Authority. Hash-isolated from Spine.       │
└──────────────────────────────────────────────────────────────┘
```

**Layer 3's purpose** is to answer the questions that Layers 1 and 2 cannot:

- *What did the agent (or its delegates) actually do to act on this intention?*
- *Which discrete steps composed that execution?*
- *Which skills were invoked, by whom, with what parameters, with what result?*
- *Where did execution fail, and what state preceded that failure?*
- *Which approaches were planned or tried for a goal, and what became of each?* (Part V)

These questions are forensic; their answers must survive arbitrary failure modes (process kill, partial writes, retries) without contaminating the cognitive record above them.

#### §2 Layer Isolation and the Spine Firewall

The defining invariant of Layer 3 is **isolation from Spine hash computation**:

> **Invariant L3-I1 (Spine Isolation).** No field of any Layer 3 node, and no field of any Layer 3 edge, shall be included in the preimage of any Layer 1 or Layer 2 hash. Layer 3 nodes reference Layer 1/2 nodes by `node_id` (UUID) only. Layer 1/2 nodes shall not contain references to Layer 3 `node_id` values in their hash preimage.

This invariant has three consequences that conforming implementations MUST guarantee:

1. **No write to Layer 3, under any circumstance, can invalidate any Spine hash.** The kernel may freeze, the Spine may seal, the Spine fingerprint may be witness-signed — none of these states are altered by Layer 3 activity.
2. **A workspace whose Layer 3 is entirely absent or entirely corrupt remains a valid ASTP workspace** at Layers 1 and 2. Layer 3 is a strict augmentation, never a dependency.
3. **Layer 3 verification is performed against its own audit chain** (§11), not by walking the Spine. Verification at Layer 3 confirms execution-record integrity; verification at Layer 1 confirms cognitive integrity. The two verifications are independent.

The protocol layer makes no claim about whether Layer 3 storage and Layer 1/2 storage share infrastructure. They MAY share a database, a blob store, an index. Adapter choices are unconstrained. What is constrained is the **hash preimage** — never crosses the layer boundary.

Hash isolation is not governance isolation. Layer 3's exclusion from Spine hashing does not exempt Layer 3 writes from the Episode lifecycle: the write boundary of G-1 applies to them (§9, L3-I6). The seal's integrity and the integrity of the provenance record are distinct properties, and each needs its own enforcement. An intact seal says nothing about whether Layer 3 writes respected the boundary.

#### §3 The Sole-Writer Principle — Cognitive Implementation Authority (CIA)

A second invariant governs **who** may write Layer 3:

> **Invariant L3-I2 (Sole Writer).** For each Layer 3 node type within a workspace, exactly one entity — the **Cognitive Implementation Authority** (CIA) for that node type in that workspace — is authorized to issue creation writes. Writes from any other source MUST be rejected at the wire tier.

A CIA is a protocol-level role, not a specific implementation technology. The CIA for `WorkflowDeclaration` in a workspace may be:

- A server process that agents reach over a tool protocol such as MCP,
- An in-process module of a single-process implementation,
- A network-attached daemon with cryptographic identity,
- Any other entity that the workspace's `ConformanceDeclaration` names.

What matters is that **the CIA is unique** for a given (workspace, node type) pair, and that the implementation demonstrates enforcement. Enforcement may take any of the following forms (this list is illustrative, not exhaustive):

- Database-level access control (only the CIA's principal has INSERT on the relevant tables/collections).
- Application-layer guards (all write paths route through the CIA, no parallel ingestion).
- Cryptographic identity (writes are signed by the CIA's key; non-CIA writes fail signature verification).
- Audit-detection (writes by non-CIA principals are admitted but flagged in the audit chain as `WIRE_VIOLATION`, which conforming verifiers reject).

A workspace MAY designate **the same CIA for all Layer 3 node types**. A workspace MAY also designate **distinct CIAs per node type** — for example, one authority writes WorkflowDeclarations under organizational policy review, while another writes ExecutionNodes from a high-throughput operational substrate. The protocol permits either; the audit chain records which CIA wrote each record (§11).

> **Conformance G-36 (CIA Declaration).** Every conforming workspace's `ConformanceDeclaration` MUST name the CIA for each Layer 3 node type, identify the enforcement mechanism, and commit to the chosen mechanism in the wire tier. Changes to CIA assignment are protocol events that MUST be recorded in the audit chain (event type: `CIA_DESIGNATION_CHANGED`, deferred to a future amendment if/when CIA changes prove non-rare).

The sole-writer principle is what makes verifiable cognition extend across the execution layer. Without it, an attacker (or an unaware sibling process) could inject forged execution records whose audit chain would still verify cryptographically. The CIA designation is the protocol's commitment that *only one principal* could have written a given record, and the audit chain's job is to prove the chain of those writes is unbroken.

---

### Part II — Data Model

**Schema versions.** The schemas of §4 to §6 are those of `schema_version` `3.0.0`, each followed by what `4.0.0` changes. Every Layer 3 node written under 8.0.0 has `schema_version` `4.0.0`. Existing nodes keep their field lists and hashes, and gain nothing after the fact.

#### §4 WorkflowDeclaration

A `WorkflowDeclaration` is the intent-record for a discrete autonomous agentic workflow. It is created at workflow initiation — before any execution step writes — and it persists independently of whether execution completes. A WorkflowDeclaration with zero child ExecutionNodes is a valid forensic state ("workflow declared but never started"), and the protocol assigns it no different treatment from a fully-executed workflow.

```
WorkflowDeclaration {
  // Identity
  node_id            UUID            [primary key, immutable]
  node_type          "WorkflowDeclaration"  [literal, immutable]
  schema_version     String          [semver, immutable]

  // Spine References (Layer 1, by ID only)
  episode_id         UUID            [→ EpisodeNode, REQUIRED, immutable]
  intention_id       UUID            [→ IntentionNode, NULLABLE, immutable]

  // Mandate Provenance — see §13 for Mandate's deferred protocol surface
  mandate_id         UUID            [→ Mandate, NULLABLE, immutable]

  // Declaration Content
  workflow_name      String          [human-readable identifier, immutable]
  workflow_version   String          [semver, default "1.0.0", immutable]
  declared_by        String          [agent or CIA identifier, immutable]
  declared_at        ISO8601         [immutable]

  // Execution Parameters
  input_context      JSON            [parameters at declaration, immutable]
  expected_outputs   JSON            [success criteria, NULLABLE, immutable]
  timeout_ms         Integer         [NULLABLE — absent = no timeout, immutable]

  // Mutable Terminal State (the only mutation surface in Layer 3)
  status             WorkflowStatus  [DECLARED | IN_PROGRESS | COMPLETED | FAILED | INTERRUPTED]
  status_updated_at  ISO8601         [updated on every status transition]
  error_detail       JSON            [NULLABLE, populated on FAILED/INTERRUPTED close]

  // Integrity
  content_hash       String          [hash of all IMMUTABLE fields; see §8]
}
```

**Immutability**: every field above is immutable after creation **except** `status`, `status_updated_at`, and `error_detail`. The mutable trio constitutes the controlled mutation surface; no other mutation is permitted. The state machine governing valid `status` transitions is given in §10.

**Hash preimage note (§8 governs the byte form):** `status`, `status_updated_at`, `error_detail`, and `content_hash` itself are **excluded** from the preimage. `mandate_id` and `intention_id`, though nullable, are **included** — they are immutable provenance fields, and their nullability is itself part of the immutable record. A WorkflowDeclaration declared with `mandate_id = null` produces a different hash than one declared with a non-null `mandate_id`, even if no other field differs.

**From `4.0.0`.** `input_context`, `expected_outputs` and `error_detail` are `Committed` fields (§14). `workflow_name` MUST NOT carry content or name a person. Two immutable, hashed fields are added:

- **`serves_branch`**: `{ episode_id, branch_id, content_hash }`, nullable, for a branch carried out by its own workflow. `episode_id` is the branch's Episode, which may not be the workflow's. Audit order does not exist between chains, so the hash is what shows that the branch existed first.
- **`shape_capture`**: `RECORDED` or `NOT_RECORDED`. Under `RECORDED`, every split MUST be recorded, and only then does the absence of a fork mean that nothing split. This follows G-41.

#### §5 ExecutionNode

An `ExecutionNode` is the atomic record of one discrete execution step within a workflow. **ExecutionNodes are terminal-on-write**: the `status` field is final at the moment of creation, and no update path exists. A failed step that is retried produces a *new* ExecutionNode with the same `step_name`, a new `node_id`, and a new `sequence_index`; the original failed node is preserved unchanged. This guarantees that the failure trace is a permanent forensic record, not erasable by retry.

```
ExecutionNode {
  // Identity
  node_id            UUID            [primary key, immutable]
  node_type          "ExecutionNode" [literal, immutable]
  schema_version     String          [semver, immutable]

  // Workflow & Episode References (Layer 3 and Layer 1, by ID only)
  workflow_id        UUID            [→ WorkflowDeclaration, REQUIRED, immutable]
  episode_id         UUID            [→ EpisodeNode, REQUIRED, immutable; denormalized for query speed]

  // Sequence
  sequence_index     Integer         [0-based position in workflow, immutable]
  step_name          String          [human-readable step identifier, immutable]

  // Execution Record
  agent_id           String          [executing agent identifier, immutable]
  executed_at        ISO8601         [immutable]
  duration_ms        Integer         [NULLABLE if interrupted, immutable]

  // Input / Output State
  input_state        JSON            [REQUIRED — may be {}, immutable]
  output_state       JSON            [NULLABLE if failed or interrupted, immutable]

  // Terminal Status (written once, never updated)
  status             ExecutionStatus [COMPLETED | FAILED | INTERRUPTED]
  error_detail       JSON            [NULLABLE — when status ≠ COMPLETED, populated; from 4.0.0, only where it was captured, §19]
  error_type         ErrorType       [NULLABLE — required when status ≠ COMPLETED]

  // Integrity
  content_hash       String          [hash of all fields except content_hash; see §8]
}
```

**Immutability**: every field is immutable. There is no write-after-create path of any kind.

**Hash preimage note:** all fields except `content_hash` itself contribute to the preimage. Unlike WorkflowDeclaration, `status` is **included** in the ExecutionNode hash — because it is terminal-on-write, never mutated, and forensically meaningful (the hash binds the agent's record of *what status was written*, not just *what data*).

**The retry pattern is a protocol commitment, not an adapter choice.** If an implementation provides a "retry" surface that mutates the prior ExecutionNode, it is non-conforming. Retry creates a new node.

**From `4.0.0`.** `input_state`, `output_state` and `error_detail` are `Committed` fields (§14). `step_name` MUST NOT carry content or name a person. `issued_at`, `started_at` and `finished_at` are added, and `executed_at` and `duration_ms` are defined (§18). `failure_reason`, `failure_scope` and `conditions` are added, and `ErrorType` gains four values (§19). These immutable, hashed fields are also added:

| Field | Meaning | NULL means |
|---|---|---|
| `branch_id` | The branch the step belongs to | On no branch declared at that time |
| `batch_id`, `issue_index` | Calls issued together, and their order in that issue | Not observed |
| `retry_of` | The step this one repeats by the same method | Not declared a retry |
| `late_result_of` | The `INTERRUPTED` step whose call this result belongs to (§18) | Not a late result |
| `depends_on` | Steps it depended on, each `DATA` (used its result) or `CONTROL` (exists because of its outcome) | Not stated |
| `depends_on_complete` | Whether that list is everything it depended on | Not stated |
| `descriptor_hash` | The reasoner behind `agent_id`, which carried out the step | None recorded |
| `evidence_hash` | Evidence about that run (§4.10.5) | None recorded |

1. L3-I5 linked a retry to its original only by a shared `step_name`. `retry_of` states it. The earlier step is in the same workflow and is not `COMPLETED`.
2. The same method with a different input is a new attempt on the same branch, not a retry. Another method is another branch. So `retry_of` names a step on the same branch, wherever both are on one, and a verifier reports a `retry_of` that names a step on another branch as an invalid reference. Where the two `input_state` commitments are comparable and differ, it reports "retry with a different input". In both cases the node stays valid.
   `late_result_of` names an `INTERRUPTED` step of the same workflow and branch, and is never set together with `retry_of`. The two steps are one call, and a count of calls counts them once. One step has at most one late result. A late result may be written after its workflow closes, until the Episode freezes; it does not change `unrecorded_calls`, because its call already had a step. It changes neither the outcome of its branch nor a merge.
3. An empty `depends_on` with `depends_on_complete` true states that the step depended on nothing. Without that flag a missing dependency means "unknown", never "independent".
4. Dependencies are optional. A goal, its branches, their outcomes and the reasons are what a reader of one trace needs first.
5. `PRECEDES` keeps its meaning: a scheduling constraint, not a cause.
6. A reasoner descriptor is a record keyed by its own hash, not a Layer 1 or 2 node, so naming it by hash does not touch L3-I1.

#### §6 SkillInvocation

A `SkillInvocation` records a single skill invocation performed within an ExecutionNode. It is the protocol surface for capturing what skills (in any sense the workspace's CIA defines that term — markdown-driven, capability-registry-resolved, tool-call-style, model-context-protocol-tool, or otherwise) were invoked in service of a step. SkillInvocation is **optional**: an ExecutionNode may complete without any SkillInvocation children (a step that consists entirely of native agent reasoning, for instance).

```
SkillInvocation {
  // Identity
  node_id            UUID            [primary key, immutable]
  node_type          "SkillInvocation" [literal, immutable]
  schema_version     String          [semver, immutable]

  // Parent References (Layer 3 and Layer 1, by ID only)
  execution_node_id  UUID            [→ ExecutionNode, REQUIRED, immutable]
  workflow_id        UUID            [→ WorkflowDeclaration, REQUIRED, immutable; denormalized]
  episode_id         UUID            [→ EpisodeNode, REQUIRED, immutable; denormalized]

  // Skill Identity — open behavioral-tier surface (§12)
  skill_id           String          [implementation-defined string, immutable]
  skill_source       String          [implementation-defined enum value, immutable]
  skill_version      String          [NULLABLE, implementation-defined, immutable]

  // Invocation Record
  invoked_by         String          [agent or CIA identifier, immutable]
  invoked_at         ISO8601         [immutable]
  duration_ms        Integer         [NULLABLE, immutable]

  // Parameters & Result
  input_parameters   JSON            [REQUIRED — may be {}, immutable]
  output_result      JSON            [NULLABLE if failed, immutable]

  // Terminal Status
  status             SkillStatus     [COMPLETED | FAILED | INTERRUPTED]
  error_detail       JSON            [NULLABLE, immutable]

  // Reserved — Skill Registry bridge (deferred; see §13)
  registry_id        UUID            [NULLABLE, EXCLUDED from content_hash]

  // Integrity
  content_hash       String          [hash of all fields except content_hash and registry_id; see §8]
}
```

**Immutability**: all fields immutable except `registry_id` (a deferred field; see §13). `registry_id` may be populated later by a backfill operation **without** invalidating `content_hash`, because it is excluded from the preimage by design.

**Hash preimage note:** `registry_id` is the **only** Layer 3 field excluded from a content hash for reasons other than mutation. Its exclusion is a forward-compatibility provision (see §13).

**On `skill_id` and `skill_source`:** these fields are deliberately open. The protocol does not constrain what counts as a "skill," what counts as a "source," or how implementations choose between sources. The protocol's commitment is that *whatever the implementation chose, it is recorded immutably and contributes to the content hash.* This is the **audit-the-decision pattern** (§12) applied to skill taxonomy.

**From `4.0.0`.** `input_parameters`, `output_result` and `error_detail` are `Committed` fields (§14). `skill_id` and `skill_version` MUST NOT carry content or name a person. `invoked_at` is nullable and is defined in §18. `error_type`, `failure_reason`, `failure_scope` and `conditions` are added (§19).

#### §7 Cross-Layer References

All Layer 3 → Layer 1/2 references are by `node_id` (UUID). No Layer 3 field is embedded by value in any Layer 1/2 hash. The seven edges of `3.0.0` are:

| Edge | From | To | Cardinality | Required? | Purpose |
|------|------|-----|-------------|-----------|---------|
| `DECLARED_WITHIN` | `WorkflowDeclaration` | `EpisodeNode` | many-to-one | REQUIRED | Workflow's episode anchor |
| `SERVES_INTENTION` | `WorkflowDeclaration` | `IntentionNode` | many-to-one | OPTIONAL | BDI-spawned workflow's intention link |
| `SPAWNED_BY_MANDATE` | `WorkflowDeclaration` | `Mandate` | many-to-one | OPTIONAL | Faculty-delegation provenance |
| `EXECUTES_WITHIN` | `ExecutionNode` | `WorkflowDeclaration` | many-to-one | REQUIRED | Step's workflow parent |
| `PRECEDES` | `ExecutionNode` | `ExecutionNode` | flexible | OPTIONAL | Scheduling constraint; absent where none is stated (§18) |
| `INVOKED_WITHIN` | `SkillInvocation` | `ExecutionNode` | many-to-one | REQUIRED | Skill's step parent |
| `SKILL_PRECEDES` | `SkillInvocation` | `SkillInvocation` | one-to-one | OPTIONAL | Skill chaining within a step |

**Edges of `4.0.0`.** Each is derived from a hashed field: `TOWARD_GOAL`, `BRANCH_OF`, `SPLITS_INTO` (from a branch to a goal beneath it), `FORKS_FROM`, `ON_BRANCH`, `COVERS`, `RETRIES`, `LATE_RESULT_OF`, `DEPENDS_ON`, `OUTCOME_OF`, `MERGES`, `SERVES_BRANCH`.

The edge **names** above are normative at the protocol level. Edge **storage format** is adapter-defined: implementations using a graph database MAY store them as native edges; implementations using a relational database MAY store them as foreign keys; implementations using a document store MAY store them as embedded reference arrays. Whatever the storage, conforming implementations MUST expose query paths equivalent to the edges of the node types they write. (Appendix 21-A, which is non-normative, points to one adapter's query patterns.)

**Edge property normativity.** Edge property *names* are normative where given (e.g., `PRECEDES` carries `sequence_gap: Integer` and `edge_type: SEQUENTIAL | CONDITIONAL | PARALLEL`). Edge property *types* are normative. Additional implementation-specific edge properties are permitted but MUST NOT alter the semantics of the edges named here. What a `PRECEDES` label means from `4.0.0` is defined in §18.

---

### Part III — Integrity and Lifecycle

#### §8 Hash Preimages — Deterministic Serialization Requirement

The protocol does not lock Layer 3 implementations to a specific byte-form for hash preimages. It does, however, impose three normative requirements:

> **Conformance W-L3-1 (Determinism).** Each Layer 3 node type's `content_hash` MUST be computed from a deterministic byte serialization of its immutable-and-hashable field set. The same field values MUST always produce the same hash, on any conforming implementation.

> **Conformance W-L3-2 (Field Inclusion).** The byte serialization MUST include every field marked immutable-and-hashable in §4 to §6 and, from `4.0.0`, §15 and §16 exactly once. It MUST exclude every field marked excluded-from-hash, the `ref` of a `Committed` field included. No additional fields may contribute to the hash.

> **Conformance W-L3-3 (Documentation).** The implementation MUST document its chosen byte serialization in its `ConformanceDeclaration`, in sufficient detail that an independent verifier can reproduce any node's hash from its field values.

Two valid byte-serialization forms are illustrated here:

**Form A — Length-prefixed concatenation (Spine-style, SHA3-256), modeled on SPEC.md §5.2:**

```
preimage = (
  node_id                              (16 bytes, UUID)
  len(node_type).to_bytes(4, "big")    (4 bytes, length prefix)
  node_type                            (variable, UTF-8)
  len(schema_version).to_bytes(4, "big")
  schema_version                       (variable, UTF-8)
  …                                    (remaining immutable fields, in declared order)
)
content_hash = SHA3-256(preimage).hex()
```

**Form B — Ordered JSON (SHA3-256).** This is the reference implementation's choice, shown for illustration only.

```
payload      = JSON object of the immutable-and-hashable fields, keys in the declared preimage order
canonical    = UTF-8 bytes of payload, no insignificant whitespace, non-ASCII characters unescaped
content_hash = SHA3-256(canonical), lowercase hex
```

(Neither form is normative. SPEC §5.1 does not govern Layer 3 digests: under this section the byte form, including the hash function, is the implementation's to choose and to document under W-L3-3. Another conforming implementation MAY use, for example, SHA-256 or key-sorted JSON, provided it is internally consistent.)

Both forms satisfy W-L3-1, W-L3-2, and W-L3-3. An implementation choosing Form A and an implementation choosing Form B will produce **different hashes for the same field values** — this is intentional and acceptable. Cross-implementation hash equivalence is not a protocol requirement at Layer 3; cross-implementation *verifiability* is, and is achieved via the documented serialization, not via a single canonical hash function.

**Excluded fields** (per §4–§6, summarized):

| Node | Excluded from `content_hash` |
|------|------------------------------|
| `WorkflowDeclaration` | `status`, `status_updated_at`, `error_detail`, `content_hash` itself |
| `ExecutionNode` | `content_hash` itself |
| `SkillInvocation` | `registry_id`, `content_hash` itself |
| Every type, from `4.0.0` | also the `ref` inside each `Committed` field (§14) |

**One exception to the open byte form.** The content commitments of §14 and the method key of §15 are fixed SHA3-256 constructions. The field order of the reference byte form from `4.0.0` is in §20.

#### §9 Immutability Invariants

> **Invariant L3-I3 (Terminal-on-Write).** `ExecutionNode`, `SkillInvocation` and the five types of §15 and §16 are fully immutable after creation. No field may be altered. Implementations MUST reject any update operation. There are two exceptions, both outside the content hash: clearing the `ref` of a `Committed` field for an erasure (§14), and `SkillInvocation.registry_id` (§6, §13).

> **Invariant L3-I4 (WorkflowDeclaration Mutation Surface).** The only mutable fields on `WorkflowDeclaration` are `status`, `status_updated_at`, and `error_detail`. Any mutation to any other field is a wire-tier violation. Mutations to the permitted three are constrained by the state machine of §10. An erasure (§14) MAY also clear the `ref` of the three `Committed` fields, at any status.

> **Invariant L3-I5 (Retry-by-New-Node).** A retried execution step MUST produce a new `ExecutionNode` with a new `node_id` and a new `sequence_index`. The prior `ExecutionNode` is preserved unchanged. From `4.0.0` the new node names it in `retry_of`. Implementations MUST NOT provide a "retry" surface that mutates a prior node.

> **Invariant L3-I6 (Frozen Episode).** A Layer 3 creation write — a node of any of the eight types — whose Episode is in a G-1 frozen state, or has a non-null `sealed_at`, MUST be refused. The Episode is the one the node's workflow is declared within (`DECLARED_WITHIN`, §7). The check is made on each write: a `WorkflowDeclaration` created while its Episode was open gives its later `ExecutionNode` and `SkillInvocation` writes no exemption. A refused write writes nothing, and nodes written before the Episode froze are unchanged (L3-I3). `close_workflow` and an erasure (§14) create no node and are not refused. The Episode seal does not protect against a violation of this invariant, because Layer 3 is outside its preimage (L3-I1); the guard is the only enforcement.
>
> A refusal MUST surface as a condition the caller can distinguish from any other write failure (RECOMMENDED identifier: `L3_EPISODE_FROZEN`), carrying the `episode_id`, the `episode_status` at refusal, and whether `sealed_at` was set, so that a runner can stop the workflow and close it rather than retry. A refusal is a governance event (G-1); if the implementation ledgers refusals it does so outside the §12.4 register.

#### §10 Workflow Status State Machine

`WorkflowDeclaration.status` follows this transition graph:

```
                                    ┌─────────────┐
            ┌─────────────────────► │ INTERRUPTED │  (process killed before
            │                       └─────────────┘   any ExecutionNode written)
            │
   ┌──────────────┐  first ExecutionNode write   ┌─────────────┐
   │   DECLARED   │ ───────────────────────────► │ IN_PROGRESS │
   └──────────────┘                              └──────┬──────┘
                                                        │
                                                        ▼
                                       ┌──────────────────────────────┐
                                       │  close_workflow(COMPLETED)   │ ──► COMPLETED
                                       │  close_workflow(FAILED)      │ ──► FAILED
                                       │  close_workflow(INTERRUPTED) │ ──► INTERRUPTED
                                       └──────────────────────────────┘
```

**Auto-transition rule:** the first creation of an `ExecutionNode` with a given `workflow_id` MUST transition that workflow's `status` from `DECLARED` to `IN_PROGRESS` atomically with the ExecutionNode write. The transition is a wire-tier guarantee: a workspace whose `WorkflowDeclaration.status` is `DECLARED` while ExecutionNodes for it exist is non-conforming.

**Terminal states:** `COMPLETED`, `FAILED`, and `INTERRUPTED` are terminal. No transition out of these states is permitted. A workflow in any terminal state is closed permanently. Erasing its content (§14) is not a transition.

**Two distinct `INTERRUPTED` states are observable**, both valid:
- WorkflowDeclaration with `status = INTERRUPTED` and zero ExecutionNodes — declared, never started.
- WorkflowDeclaration with `status = INTERRUPTED` and one or more ExecutionNodes (the last of which may itself have status `INTERRUPTED`) — started, terminated mid-execution.

Neither is a schema violation. Conforming verifiers MUST distinguish them in forensic output.

#### §11 Audit Event Registry

Layer 3 writes are anchored to the protocol's audit chain by these `CognitiveDeltaType` values:

| Event Type | Trigger | Required Fields | Storage |
|------------|---------|-----------------|---------|
| `WORKFLOW_DECLARED` | `WorkflowDeclaration` creation | `workflow_id`, `episode_id`, `intention_id` (nullable), `mandate_id` (nullable), `declared_by`, `declared_at`, `content_hash`, `cia_identifier` | Audit store, append-only |
| `EXECUTION_RECORDED` | `ExecutionNode` creation | `execution_node_id`, `workflow_id`, `episode_id`, `sequence_index`, `agent_id`, `status`, `executed_at`, `content_hash`, `cia_identifier` | Audit store, append-only |
| `SKILL_INVOKED` | `SkillInvocation` creation | `skill_invocation_id`, `execution_node_id`, `workflow_id`, `episode_id`, `skill_id`, `skill_source`, `invoked_by`, `invoked_at`, `status`, `content_hash`, `cia_identifier` | Audit store, append-only |
| `WORKFLOW_CLOSED` | `close_workflow` operation (§10) | `workflow_id`, `final_status`, `status_updated_at`, `error_detail` (nullable), `cia_identifier` | Audit store, append-only |

**Events of `4.0.0`.** Each carries `cia_identifier` and the node's `content_hash`, and also:

| Event | Also carries |
|---|---|
| `OBSERVATION_DECLARED` (names no node, so it has no `content_hash`) | The fields of §18 |
| `GOAL_DECLARED` | `goal_id`, `workflow_id`, `episode_id`, `required`, `parent_branch_id` |
| `EXECUTION_BRANCH_DECLARED` | `branch_id`, `goal_id`, `fork_id`, `workflow_id`, `episode_id`, `origin`, `condition_branch`, `covers_steps`, `covers_workflows` |
| `EXECUTION_FORK_DECLARED` | `fork_id`, `workflow_id`, `episode_id`, `initial_branches` |
| `BRANCH_OUTCOME_RECORDED` | `outcome_id`, `branch_id`, `workflow_id`, `episode_id`, `state`, `decided_by_kind`, `reason_code` |
| `EXECUTION_MERGED` | `merge_id`, `goal_id`, `workflow_id`, `episode_id`, `resolution`, `resolves`, `reason_code` |
| `LAYER3_ERASURE_STARTED` (no `content_hash`) | `erasure_id`, `targets` (a list of `{ node_id, field, hash }`), `started_at`, `erasure_authority`, `erasure_request_id` |
| `LAYER3_CONTENT_ERASED` (no `content_hash`) | `erasure_id`, `node_id`, `field`, `hash`, `erased_at`, `erasure_authority`, `erasure_request_id` |

From `4.0.0` three events above change, and one rule applies to them all:

- `EXECUTION_RECORDED` also carries `branch_id`, `preceded_by` and `observation_declaration` (§18).
- `SKILL_INVOKED` allows a NULL `invoked_at`.
- `WORKFLOW_CLOSED` carries the commitment of `error_detail` and never the content. It also carries `unrecorded_calls`: how many calls the workflow issued that have no step (§19), or NULL for "not known".
- No Layer 3 event carries erasable content.

**Audit chain integrity.** Each Layer 3 audit event is hash-chained per the existing protocol convention: each record carries `prev_audit_hash` pointing at the preceding record in its chain, and records form an append-only sequence per workspace (or per chain-key as the implementation declares). The chain key for Layer 3 events is an implementation choice (for example, the workspace or the `episode_id`), provided the implementation documents the choice in its `ConformanceDeclaration` and is consistent within a workspace. From `4.0.0`, an Episode in which any workflow declares `shape_capture` `RECORDED` has all its Layer 3 events in one chain, so a key narrower than the Episode is not allowed there: goals and branches can span workflows, and order exists only within one chain.

**`cia_identifier` is mandatory in every Layer 3 audit event.** The principal that performed the write — the workspace's designated CIA for that node type — MUST be recorded. This is what makes the sole-writer principle (§3) verifiable: a verifier walking the audit chain can confirm that every L3 write was performed by the declared CIA, and that no other principal contributed.

**Conformance W-L3-4 (Audit Emission).** Every Layer 3 node creation, every `WorkflowDeclaration.status` mutation and every erasure under §14 MUST emit the corresponding audit event into the chain **before** the operation is considered durable. Implementations MAY order these writes audit store → structural store → index, in which case the audit-event write precedes the node creation in the structural store. For an erasure the event this rule needs first is `LAYER3_ERASURE_STARTED`; `LAYER3_CONTENT_ERASED` comes last, as §14 says.

---

### Part IV — Conformance and Governance

#### §12 Three-Tier Conformance

This amendment slots into the conformance taxonomy established by Amendment v2.0 §12:

| Tier | What Layer 3 covers at this tier | Required? |
|------|----------------------------------|-----------|
| **Wire** | Node schemas (§4–§6 and, for the types an implementation writes, §15 and §16), content commitments and their erasure (§14), the times and declarations of §18, the failure fields of §19, edge names (§7), hash preimage rules (§8), immutability invariants (§9), state machine (§10), audit event types and required fields (§11), CIA sole-writer enforcement (§3) | **REQUIRED** |
| **State** | Status transition semantics, retry-by-new-node, distinction between the two `INTERRUPTED` states | **REQUIRED** |
| **Behavioral** | Hash byte-form choice (Form A / Form B / other), `skill_id` and `skill_source` vocabularies, CIA enforcement mechanism, audit-chain chain-key choice, edge storage representation, denormalization choices | **NOT REQUIRED** — but the audit-the-decision pattern applies: the choice MUST be documented in the `ConformanceDeclaration`. |

**Audit-the-decision pattern applied to Layer 3:**

| Question | Where the protocol commits | Where the implementation chooses |
|----------|---------------------------|----------------------------------|
| What hash algorithm? | Result MUST be deterministic | Implementation picks (SHA3-256 / SHA-256 / other). The commitments and keys of §14 and §15 are fixed. |
| What byte form? | Field inclusion is fixed | Implementation picks (concatenation / canonical JSON / other) |
| What `skill_source` values are valid? | Field is recorded immutably | Implementation defines its enum |
| Who is the CIA? | Sole-writer principle | Workspace names the entity in its `ConformanceDeclaration` |
| How is CIA enforcement implemented? | Enforcement at wire tier required | Implementation picks (DB ACL / app guard / signing / audit-detection) |
| What is the audit chain key? | Append-only, hash-chained, per-chain-key | Implementation picks the key dimension, but an Episode with a workflow that declares `RECORDED` has one chain (§11) |

#### §13 Deferred Items

Three protocol surfaces touched by this amendment are explicitly deferred to future amendments:

1. **Mandate — full protocol surface.** This amendment introduces `mandate_id` as an optional, immutable, hash-included field on `WorkflowDeclaration`, and the `SPAWNED_BY_MANDATE` edge to a `Mandate` node. The `Mandate` node type itself — its fields, its hash preimage, its lifecycle, its position in the layer hierarchy (Mandate is most naturally a Layer 1 or Layer 2 cognitive primitive, not Layer 3) — is **not specified by this amendment**. Conforming implementations MAY treat `Mandate` as an opaque reference for the purposes of Layer 3 conformance. A future amendment will define the full Mandate surface.

2. **Skill Registry.** The `SkillInvocation.registry_id` field is reserved for a future protocol surface that catalogues skills as first-class addressable entities. Until that surface is defined, conforming implementations MUST leave `registry_id` null. The field's exclusion from `content_hash` is a deliberate forward-compatibility provision: when the Skill Registry amendment ships, a backfill operation MAY populate `registry_id` on existing `SkillInvocation` records without invalidating their content hashes.

3. **SkillInvocation as Spine-resident node.** Some implementations may eventually want SkillInvocation to participate in Spine hashing — turning skill invocation into a cryptographically-anchored cognitive primitive for ecosystems where agent cognition is substantially composed of skill chains rather than native reasoning. This amendment **declines** that promotion: SkillInvocation remains a Layer 3 node. A future major amendment may revisit this decision once production usage of Layer 3 has informed the design.

---

### Part V — Shape, Time and Failed Work (8.0.0)

Part V applies to nodes with `schema_version` `4.0.0`. A workflow that declares `NOT_RECORDED` in `shape_capture` (§4) has none of the types of §15 and §16 written for it. An implementation all of whose workflows do so still conforms.

**These are not the §19 primitives.** An execution fork creates no Episode, and an execution merge joins no cognitive record. All five new types are Layer 3 nodes, and L3-I1, L3-I2 and G-36 apply to each.

#### §14 Erasable Content

Free text and JSON never enter a Layer 3 preimage or audit record directly. A field marked `Committed` is stored as `{ hash, salt_id, ref }`:

```
plain   = SHA3-256( "LAYER3_CONTENT:v1:"        ‖ STRING(node_type) ‖ STRING(field) ‖ BYTES(content) )
salted  = SHA3-256( "LAYER3_CONTENT_SALTED:v1:" ‖ STRING(node_type) ‖ STRING(field) ‖ BYTES(salt) ‖ BYTES(content) )
```

These constructions and `method_key` are fixed SHA3-256. They are the one exception to §8, which leaves a node's own byte form and hash function to the implementation.

1. **What is hashed is what is stored.** Text is hashed as its UTF-8 bytes, unchanged and without Unicode normalization. JSON is first put into the canonical form of §5.1.2, which includes NFC, and those bytes are both hashed and stored. A store that re-serializes JSON keeps a byte copy. In a node's preimage a hashed `Committed` field enters as `hash` and `salt_id`, and every other field as its value. (A workflow's `error_detail` is `Committed` but not hashed, §4.) NULL and an empty list or text are different values and hash differently. `ref`, the pointer to the content and any salt, is never hashed.
2. **Salted is the default.** The plain form is allowed only where the implementation knows that the content holds no personal data. Low-entropy personal data MUST be salted, as in G-42. The commitments of a `Conflict` (§16) MUST be salted. A salt is 32 bytes from a CSPRNG, stored in a namespace separate from the content's, as in §4.8.3.
3. **`field` is a path.** `STRING(field)` is the field's name, and for a nested one its path with positions from 0: `input_state`, `conditions[0].value`, `conflicts[1].values[0]`, `conflicts[1].subject`. An erasure event uses the same string.
4. **One salt for each field.** There are two exceptions. A retry's `input_state` MAY reuse the salt of the `input_state` it retries, so that a verifier can tell whether the input was the same; once that input is erased, the retry draws a new salt and reads "not comparable". The other is the method key (§15). Two commitments are comparable when both are plain, or when their `salt_id`s are equal, and otherwise not.
5. **No shared bytes.** Two `ref`s never name the same stored bytes, because erasing one field would destroy the other with nothing to show it. Equal content is stored once for each field.
6. **Erasure** runs in this order. Each step may be repeated, and an erasure is always finished, never undone.
   1. The audit event `LAYER3_ERASURE_STARTED` is written, with an `erasure_id` and every node, field and `hash` it covers. That is each field under the same salt or, for a plain commitment, each field with the same `hash`. From then on the content is not served.
   2. The salt is destroyed, then the content.
   3. Each `ref` is cleared.
   4. One `LAYER3_CONTENT_ERASED` is written for each field, with the same `erasure_id`. It means that every earlier step is finished. This is the one exception to the write order of §11. A repeat writes only the events that are missing.
7. **What a verifier finds.** A NULL `ref` with its event reads "erased". A started erasure with an event missing reads "erasure in progress". Content that is gone with neither reads "content missing, no erasure recorded".
8. The node's hash does not move. Identifiers, codes, states and times are never erased, so the shape survives. A plain commitment stays open to guessing, and the report says so. The same content is often committed again elsewhere, as when one step's output is the next step's input. The report names each field that was erased, and says that copies in other fields are not searched for.
9. An erasure is not witnessed by an Episode codicil: L3-I1 forbids a Layer 1 or 2 hash from naming a Layer 3 node.
10. Erasure is allowed on a frozen Episode. It creates no node, so L3-I6 does not refuse it, as it does not refuse `close_workflow`. It clears `ref` and nothing else (L3-I3, L3-I4).

**The committed fields of the existing types:**

| Node | Fields |
|---|---|
| `WorkflowDeclaration` | `input_context`, `expected_outputs`, `error_detail` |
| `ExecutionNode` | `input_state`, `output_state`, `error_detail` |
| `SkillInvocation` | `input_parameters`, `output_result`, `error_detail` |

- A workflow's `error_detail` stays outside the node's hash, but `WORKFLOW_CLOSED` copies it into the audit chain, which is hashed. From `4.0.0` that event carries the commitment and never the content.
- NULL still means what it meant. A verifier can see that a result or a reason existed after its content is erased.
- Nodes written before `4.0.0`, and their events, keep their content in their hashes. It cannot be erased, and the specification says so.
- `agent_id`, `declared_by`, `invoked_by` and similar fields stay as they are. The identifier rule (§4.10.3) applies to them.
- `workflow_name`, `step_name`, `skill_id` and `skill_version` are identifiers or codes, as are `trigger_context` and `explicit_reason` on a Layer 3 audit event (§8.1). From `4.0.0` they MUST NOT carry content or name a person.

#### §15 Goal, Branch and Fork

Every type also has `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `declared_by`, `declared_at` and `content_hash`. All fields are immutable and hashed, except `content_hash` itself and the `ref` inside a `Committed` field.

```
ExecutionGoal {
  statement          Committed
  required           Boolean
  constraints        Committed?
  parent_branch_id   UUID?       (the branch that split into this goal)
}
ExecutionBranch {
  goal_id            UUID        (→ ExecutionGoal)
  fork_id            UUID?       (→ ExecutionFork; NULL if nothing split)
  branch_index       Integer?    (from 0; INITIAL on a fork only; else NULL)
  origin             INITIAL | ADDED
  method             Committed   (tool, settings, assumptions)
  method_key         { hash, salt_id }   (equal for equal methods under one salt)
  delivers           Boolean     (expected to produce the goal's deliverable)
  condition          ALWAYS | ON_FAILURE_OF | ON_SUCCESS_OF
  condition_branch   UUID?       (REQUIRED unless ALWAYS)
  trigger            Trigger?    (when ADDED: the step that led to it, if there was one)
  covers_steps       UUID[]      (steps already written, same workflow)
  covers_workflows   WorkflowRef[]
}
ExecutionFork {
  fork_kind          ALTERNATIVES | DIVISION
  sufficiency        ANY_OF | ALL_OF | FIRST_WINS
  forked_from        UUID[]      (the steps it follows; empty at the start)
  initial_branches   UUID[]      (at least two)
  reason_code        String?
  reason_text        Committed?
}
Trigger     { subject: UUID, status: COMPLETED | FAILED | INTERRUPTED }
WorkflowRef { episode_id, workflow_id, content_hash }
```

1. **A branch is one planned approach to one goal.** It needs no fork. A workflow with a single approach may still declare it, which is the only way to say beforehand which call `delivers`.
2. `ALTERNATIVES` means different approaches, and `DIVISION` different parts of one job. The allowed pairs are `ALTERNATIVES` with `ANY_OF`, `FIRST_WINS` or `ALL_OF`, and `DIVISION` with `ALL_OF`. A goal may have several forks or none, but every branch that names one fork, `ADDED` ones included, has the same `goal_id`, and a verifier reports a fork that spans goals.
   - `ANY_OF`: any one result is enough, and the others may still finish.
   - `FIRST_WINS`: the first result is taken, and the others are stopped.
   - `ALL_OF`: every branch is needed, except one whose `condition` did not come about (§16 rule 3).

   **A branch that splits** declares a new goal beneath it, with `parent_branch_id`, even if that goal has a single branch. So a part of a division that needs a fallback has its own goal, with the approaches to it as branches.
3. A fork commits together with every branch in `initial_branches`, which has no duplicates, or not at all. A verifier checks that each exists, names the fork, is `INITIAL`, and has as `branch_index` its position in the list. The index is a position, not a priority. An `ADDED` branch has none; the audit chain orders it.
4. A branch thought of later is `ADDED`. Its `trigger` names the step and status that led to it. Where no step did, as when a person asked for it, `trigger` is NULL and a verifier reports "added, no trigger given". A `condition` is a plan; a `trigger` is a reason given afterwards. Neither is read as the other.
5. **Work that was already done.** Steps already written carry a NULL `branch_id` and cannot change. A later branch lists them in `covers_steps`. A step belongs directly to at most one branch, and a workflow to at most one, by one route (rule 10). A verifier labels membership through `covers_steps` or `covers_workflows` retroactive.
6. **Declared first.** This is judged for each branch, not each fork. For the steps of a workflow that serves the branch, a `serves_branch` whose `content_hash` matches the branch shows it, in any chain: the workflow could not have named that hash before the branch existed. For every other step it is judged only where both events are in one audit chain. A step is written when its outcome is known, so the order shows that the branch was **declared before any of its steps was recorded**. It does not show that the branch was declared before the call was issued, and a writer that holds back a step's record cannot be detected. 8.0.0 has no event for the issue of a call. Under `shape_capture` `RECORDED`, all Layer 3 events of the Episode are in one chain (§11). The branch's audit event precedes the `EXECUTION_RECORDED` of all its steps. A `condition` counts as plan-time only if the branch's event also precedes every step of `condition_branch`. A later branch of the same goal with an equal `method_key` and a `condition` that is not `ALWAYS`, where the earlier branch was a plan-time `ALWAYS`, is reported as contradicting the plan. It is "not comparable" where the keys have different salts, and "not determinable" where the two events are not in one chain. Any other second branch by an equal method is reported as "method declared twice for one goal", because one method is one branch (§5). None of this applies between two branches of one `DIVISION` fork: parts of one job often share a tool and settings. These are reports; both branches stay valid.
7. `method_key.hash` = `SHA3-256( "LAYER3_METHOD_KEY:v1:" ‖ BYTES(salt) ‖ BYTES(canonical method) )`. The canonical method is the content of `method`, as canonical JSON (§5.1.2) where it is structured, so equal methods give equal keys. It is always salted, with one salt for each goal, used for nothing else, because keys are only ever compared within a goal. The salt keeps equal methods in different goals and Episodes from being linked, and protects a method whose own commitment is salted. Where `method` is plain it hides nothing about that method. Erasing the `method` of any branch of the goal also destroys that salt. Keys already written still compare, and none can be tested against a guess. A branch of that goal declared afterwards uses a new salt. Two limits follow: the keys written under the destroyed salt can no longer be checked against their methods, and a method declared both before and after reads "not comparable", so an erasure can hide a contradiction. `hash` and `salt_id` are both in the preimage, and keys with different `salt_id`s are reported as "not comparable", never as different methods.
8. **The steps of a branch** are the steps that name it, those in its `covers_steps`, every step of a workflow that serves it or is covered by it, and the steps of every branch of a goal whose `parent_branch_id` names it.
9. No branch is added to a goal that already has a merge.
10. **Refused when written, reported when found.** A writer MUST refuse a second outcome for a branch, a step or workflow claimed by a second branch, a branch on a goal that has a merge, a second late result for one step (§5), a `retry_of` that names a step on another branch, and a merge on a goal that has one, unless it names in `resolves` an `UNRESOLVED` merge of that goal that no other merge resolves. A verifier that finds one in a record reports it, and the nodes stay valid.

#### §16 Outcome and Merge

```
BranchOutcome {
  branch_id          UUID        (at most one outcome per branch)
  state              USED | DISCARDED | REJECTED | ABANDONED | FAILED | NOT_RUN
  decided_by_kind    AGENT | HUMAN | RUNNER   (declared_by names the writer)
  hitl_event_id      UUID?       (the gate at which a human decided)
  trigger            Trigger?
  reason_code        String?     (this, trigger or both)
  reason_text        Committed?
  evidence           UUID[]      (the steps relied on)
}
ExecutionMerge {
  goal_id            UUID
  resolves           UUID?       (→ an UNRESOLVED merge of the same goal)
  branches           MergeInput[]   (every branch of the goal)
  resolution         SELECTED | COMBINED | NONE | UNRESOLVED
  conflicts          Conflict[]
  trigger            Trigger?
  reason_code        String?     (this, trigger or both)
  reason_text        Committed?
}
MergeInput { branch_id, outcome_id?, sources: Source[] }
Source     { episode_id, node_id, content_hash, audit_head }   (an ExecutionNode or WorkflowDeclaration)
Conflict   { between: UUID[], subject: Committed, values: Committed[], resolution: Committed? }
```

| State | Meaning |
|---|---|
| `USED` | Its result was used |
| `DISCARDED` | It gave a valid result that was not needed |
| `REJECTED` | It gave a result that was judged wrong or weaker |
| `ABANDONED` | It was stopped before it gave a result |
| `FAILED` | It was tried, and no attempt gave a result |
| `NOT_RUN` | It was declared and deliberately never started |

1. An outcome is written when the decision is made and never changed. The reason lives here, not in a workflow's mutable `error_detail`.
2. **A merge closes a goal.** `NONE` closes one with nothing used, for example a goal dropped as `not_required`. That needs no fork.
3. **The two agree.** `SELECTED` has exactly one `USED` branch, `COMBINED` two or more, `NONE` none. A verifier reports any other combination. `UNRESOLVED` is not constrained: what was used is read from the outcomes. All of this is judged over the outcomes the merge names. Where a fork is `ALL_OF`, a `SELECTED` or `COMBINED` merge is reported once for each branch of that fork that is not `USED`. A branch whose `condition` did not come about is left out. `ON_FAILURE_OF` comes about when the outcome of `condition_branch` is `FAILED`, and `ON_SUCCESS_OF` when it is `USED`, `DISCARDED` or `REJECTED`. Where that outcome is missing, the branch is not left out.
4. A branch with no outcome is listed with a NULL `outcome_id`. An outcome written for it later is reported as "decided after the merge" and does not change what the merge says.
5. **A merge never hides a disagreement.** Each conflict keeps one value for each branch in `between`, in that order. `between` holds at least two different branches of the merge; one that gave no value on the subject is left out. An erased value keeps its place, and loses only its `ref`. `subject`, `values` and `resolution` are salted, each value under its own salt, because equal commitments would show which branches agreed. One with a NULL `resolution` was left open, and the merge is then `UNRESOLVED`. This follows G-23's principle and not its mechanism: G-23 refuses such a merge, and this one records it.
6. A `RUNNER` outcome is never read as the agent's decision. A `HUMAN` one names the person only through the gate. With no gate, it says that a person decided and not who.
7. **A goal has one merge,** with one exception: a single further merge may settle an `UNRESOLVED` one by naming it in `resolves`. A writer refuses any other (§15 rule 10). The first is unchanged. The settling merge MUST NOT be `UNRESOLVED` itself. Its `conflicts` begin with those of the first, in the same order and with the same `between`: the position ties the two together, because new salts make the commitments unmatchable. Any new conflicts follow. Two merges that name the same one are reported, and neither is chosen.
8. An outcome or merge may be written after its workflow closes, until the Episode freezes. A goal with no merge in a frozen Episode is "open at freeze", which is a state and not a defect.

**Across Episodes.** The merge lives in the reconciling Episode and points outward only, because the others may be frozen.

- For a branch carried out elsewhere, `sources` has one entry for each of its workflows in another Episode. `node_id` names the step whose result was judged, or the `WorkflowDeclaration` where no single step gave it. `audit_head` is the hash of the last record, when it was judged, in the chain that holds that node's creation event, so it fixes the point in that chain.
- **Nobody planned it together.** Where separate Episodes reached conflicting results with no shared declaration, the reconciling Episode declares the goal and branches afterwards, with `covers_workflows`. The disagreement is recorded, and no completeness is claimed.
- A source that cannot be reached, or does not match, is reported as unverifiable. An `EpisodeLink` of type `REFERENCES` is RECOMMENDED. Linking is an optional profile, and Layer 3 does not depend on it.

`reason_code` is a registered vocabulary, extensible as `namespace/name`: `first_returned`, `fresher`, `more_authoritative`, `agreement`, `goal_required`, `not_required`, `result_sufficient`, `stream_ended`, `operator_decision`, `other`; and for forks `hedge`, `compare`, `divide_work`. A failure that led to a decision is a `trigger`, not a reason code, so `reason_code` may be NULL where `trigger` is set. One of the two is REQUIRED on an outcome and on a merge.

#### §17 What a Verifier Can Conclude

State is derived, never stored. A branch cannot have given a result unless one of its steps has a non-NULL `output_state`. The reverse does not hold: a partial output may not be a result, and the outcome says which it was.

| Finding | Shown by |
|---|---|
| **Branch unaccounted for** | It has no outcome. Always reported. |
| Outcome contradicts the steps | `USED`, `DISCARDED` or `REJECTED` where no step has an output; `FAILED` with no step; `NOT_RUN` with a step. "Not determinable" where any of the steps are in an Episode that cannot be reached. |
| Failed, though every step completed | `FAILED` where every step is `COMPLETED`. A lesser finding: a search that completes and finds nothing is truthfully `FAILED`. |
| Every declared approach is accounted for | Judged for one goal, which has a merge. Every branch has an outcome and is shown to have been declared before any of its steps was recorded. Every workflow involved declares `RECORDED`, is closed with `unrecorded_calls` 0, and has no step outside a declared branch. |
| No human decision at the gate | A `hitl_event_id` that names a gate that is not `RESOLVED`. The gate's status is reported: `TIMED_OUT` means nobody decided, and `ESCALATED` that the decision was passed on. |
| The same input succeeded on retry | A `COMPLETED` step whose `retry_of` names one that is not `COMPLETED`, where both are on one branch and the two `input_state` commitments are comparable and equal. It names no cause. Derived only, never declared. |
| Agreement may not be independent | A merge whose reason is `agreement`, where two of its `USED` and `DISCARDED` branches share a `DATA` dependency, directly or through the steps their sources depend on. Values under different salts cannot be compared, so the agreement itself is the writer's declaration. That there is no finding does not show independence. |

The **workflows involved** in a goal are the one that declared it, those that declared its branches, those that serve or are covered by a branch, and those of every step of its branches, nested ones included (§15 rule 8). A branch claimed retroactively never counts as declared first, so it is listed separately and the claim is not made.

A workflow may close with branches unaccounted for: a stopped runner cannot record them, and refusing the close would hide that. No record can show an attempt that nobody declared or wrote. That limit is stated wherever completeness is claimed.

#### §18 Time and Order

`issued_at`, `started_at` and `finished_at` are optional, immutable and hashed.

| Field | Meaning | NULL when |
|---|---|---|
| `issued_at` | When the writer observed the call being issued | Not observed |
| `started_at` | When the call started, observed where it ran | Not observed |
| `finished_at` | When the call finished, observed where it ran | Not observed |

Two existing fields get definitions:

| Field | Meaning | NULL when |
|---|---|---|
| `executed_at` | The writer's wall-clock time when it wrote the node. It MUST NOT be earlier than its observation of the final outcome. | Never |
| `duration_ms` | From observing the issue to observing the final outcome, including any time spent queued. It says nothing about how long the call itself ran. | The call was interrupted, or its issue was not observed |

1. NULL means "not observed". It never means "did not happen".
2. No time is derived from another field. In particular, `executed_at` minus `duration_ms` is not a start time: the two may come from different clocks.
3. A call whose issue was not observed is still recorded, with the outcome the writer did observe.
4. An interrupted call may have `started_at` and no `finished_at`. Its interval is open, so whether it overlaps a later call is unstated. From `4.0.0`, `FAILED` means the writer observed the call end. A timeout reported from where the call ran is an observed end, so `FAILED` is allowed. A writer that stops waiting first records `INTERRUPTED`: with `TIMEOUT` where its own time limit made it stop, with the cause where it knows one, and with `OUTCOME_UNKNOWN` where it knows none. §19 lists which causes may go with `INTERRUPTED`. A result that arrives after the step is written is a new step with its own times. It names the first in `late_result_of`, and is never a change to it or a `retry_of` it. `error_type` `TIMEOUT` pairs with either status.
5. A `duration_ms` that is not NULL requires an `issued_at` that is not NULL. Both ends of `duration_ms` come from one clock source. It need not equal `finished_at` minus `issued_at`, because the writer may observe the outcome later than the call finished.
6. Every timestamp on a node with the new `schema_version` MUST carry a UTC offset.

`issued_at` is not a start time and MUST NOT be read as one.

**Skill invocations.**

- `invoked_at` is when the writer observed the invocation being issued. It is nullable, and NULL means "not observed".
- `duration_ms` has the definition and NULL rules above, with `invoked_at` in place of `issued_at`.
- A skill records no outcome time and no write time, so nothing below licenses any ordering between skills. `SKILL_PRECEDES` is in no hash and is not evidence in 8.0.0.
- `SKILL_INVOKED` names no declaration, so one that lists `SkillInvocation` governs nothing in 8.0.0.

**Precedence edges.**

| `edge_type` | Meaning |
|---|---|
| `SEQUENTIAL` | The target was not allowed to start until the source finished |
| `PARALLEL` | The two were allowed to run at the same time. It does not say that they did. |
| `CONDITIONAL` | Whether the target could run depended on the source's outcome. The target therefore also had to wait for the source to finish, as in `SEQUENTIAL`. |
| Absent | No constraint is stated, the same as having no edge |

- **No default.** An implementation MUST NOT record `SEQUENTIAL` unless the constraint was applied.
- **Committed in the audit chain.** `EXECUTION_RECORDED` has a required field, `preceded_by`: a list of source node identifiers with their `edge_type`, stored in `forward_delta`, which §8.1 hashes. An empty list states nothing; it does not mean "first step".
- **The list is authoritative.** A stored edge that the target's event does not list is not evidence, and a verifier reports the mismatch. `sequence_gap` is not listed, is not evidence, and is ignored by that check.
- **Sources come first.** Each source already has an earlier `EXECUTION_RECORDED` in the same chain. A `PARALLEL` edge runs from the earlier event to the later one, whichever call was issued first, and claims no order between them.
- **Older edges.** The definitions apply only to an edge whose target node has the new `schema_version`.

**Declared observation.** The audit event `OBSERVATION_DECLARED` is written by the principal it describes. Its fields are in `forward_delta`:

| Field | Content |
|---|---|
| `cia_identifier` | The principal |
| `node_types` | The Layer 3 node types it covers |
| `issue_observed_before_start` | Boolean: whether the principal observes every issue no later than the call starts |
| `clocks` | The clock source for each of issue, outcome, start, finish and write. Issue and outcome MUST share one, as `duration_ms` requires. An identifier names one clock: where several hosts have a clock called `system`, each is named with its host. |
| `clock_bounds` | Pairs of clock sources, with the largest difference between them in milliseconds |
| `observers` | Any component that observes for the principal, what it observes, and its clock |

1. **`true` is the writer's declaration, and it stands.** Where an event's node has both `issued_at` and `started_at`, on one clock source or with a declared bound, a verifier tests it: an issue later than the start by more than the bound is reported as contradicting the declaration, and nothing is concluded from it for that step. Everywhere else a conclusion that rests on it is labelled "declared, not tested". A writer that issues a call itself often cannot see it start.
2. `EXECUTION_RECORDED` has a field, `observation_declaration`: the `delta_sequence` of the governing declaration in the same chain, or NULL. It too is in `forward_delta`. A declaration governs the events that name it. Each chain needs its own declaration.
3. **A valid reference** names an `OBSERVATION_DECLARED` record that is earlier in the same chain, has the event's `cia_identifier` and covers `ExecutionNode`. A verifier reports an invalid one, and treats it as none.
4. An event that names no declaration licenses no conclusion from timing. If the declaration says `false`, only the first row of the next table is unavailable.
5. For a call in flight when a declaration changes, the event names the declaration under which the call was observed.
6. It changes no node and no node hash.

**What a reader may conclude:**

| Conclusion | Needs |
|---|---|
| A finished before B started, from the writer's view | A's `status` is not `INTERRUPTED`, A's `executed_at` is earlier than B's `issued_at`, and B's writer declares `issue_observed_before_start`, not contradicted by B's own times |
| A finished before B started, from execution times | A's `finished_at` is earlier than B's `started_at` |
| A and B overlapped | Each one's `started_at` is earlier than the other's `finished_at` |
| B was not allowed to start before A finished | A `SEQUENTIAL` or `CONDITIONAL` edge from A to B, listed in B's event. It shows B did not start early only if the executor obeyed it. |

Equal times order nothing. Every comparison needs both times to come from one declared clock source, or from two with a declared bound. With a bound, the gap must exceed it. If A and B name different declarations, both must use the same clock source identifier, or both must declare the bound. Without a match, the result is "unstated", not "no". Overlapping issue-to-outcome intervals never show that two calls ran at the same time.

#### §19 Failed Work

1. **Every issued call has a step,** even if it was refused, cancelled or lost. The one exception is a call still in flight when the Episode froze, whose step L3-I6 refuses. `close_workflow` then records it: the final status is `INTERRUPTED`, and `unrecorded_calls` in its event says how many calls had no step, or NULL if that is not known. A workflow in which every issued call has a step closes with 0.
2. **More precise causes.** From `4.0.0`, `ErrorType` gains four values. The existing five keep their meaning.

| Value | Meaning | Pairs with |
|---|---|---|
| `AUTHORIZATION_DENIED` | Refused for lack of permission | `FAILED` |
| `INVALID_INPUT` | Refused because the input was unacceptable | `FAILED` |
| `CANCELLED` | Stopped by a decision | Either: `FAILED` where the writer observed the call end, as when the cancellation was acknowledged, `INTERRUPTED` where it did not |
| `OUTCOME_UNKNOWN` | The writer does not know how the call ended | `INTERRUPTED` |
| `UNKNOWN` (existing) | The call is known to have failed, and the cause is not known | `FAILED` |
| `TIMEOUT`, `AGENT_ERROR`, `DEPENDENCY_FAILURE`, `SKILL_ERROR` (existing) | As before | Either: `FAILED` where the writer observed the call end, `INTERRUPTED` where it did not |

   These pairings bind `4.0.0` nodes only.

3. **A missing reason is stated.** A step that is not `COMPLETED` carries `failure_reason`: `CAPTURED` or `NOT_CAPTURED`. `CAPTURED` requires `error_detail`.
4. **Where the fault lay.** `failure_scope`: `METHOD`, `ENVIRONMENT` or `UNKNOWN`. It is a judgement made when the step was written. NULL means that none was made, and it is NULL on a `COMPLETED` step.
5. **What was observed.** `conditions`, on a step or skill of any status, `COMPLETED` included. NULL means that nothing is stated, and an empty list that the writer looked and observed none. It is a list of `{ name, value: Committed, observed_at }` describing the environment, such as a rate limit or an unreachable host. `name` is from a registered vocabulary: `rate_limited`, `host_unreachable`, `service_error`, `resource_exhausted`, `credential_expired`, or `namespace/name`. `observed_at` is on the writer's `write` clock (§18). It is an observation, kept apart from the judgement.
6. **Partial results.** `output_state` may be set on a step that is not `COMPLETED`.
7. `SkillInvocation` `4.0.0` gains `error_type`, `failure_reason`, `failure_scope` and `conditions` with the same rules.
8. An L3-I6 refusal still writes no node. The refusal is not a step.

#### §20 Field Order of the Reference Byte Form

This section binds the reference byte form and no other (§8). In it, fields are hashed in this order. `ref` is never included.

| Node | Fields |
|---|---|
| All | `node_id`, `node_type`, `schema_version`, then: |
| `WorkflowDeclaration` | As in 3.0.0, then `serves_branch`, `shape_capture` |
| `ExecutionNode` | As in 3.0.0 with the three times after `duration_ms`, then the fields of the table in §5 in row order, a row with two fields in the order given, then `failure_reason`, `failure_scope`, `conditions` |
| `SkillInvocation` | As in 3.0.0, then `error_type`, `failure_reason`, `failure_scope`, `conditions` |
| The five new types | `workflow_id`, `episode_id`, `declared_by`, `declared_at`, then the fields of §15 or §16 in order |

Inside a node, a nested record has its fields in the order the specification lists them: `Committed` and `method_key` as `{ hash, salt_id }`, with a NULL `salt_id` for the plain form; `Trigger`, `WorkflowRef`, `MergeInput`, `Source` and `Conflict` as in §15 and §16; `serves_branch` as in §4; an entry of `depends_on` as `{ node_id, kind }`; and an entry of `conditions` as in §19. Lists keep the order in which the writer gave them.

---

### Appendix 21-A — Reference Adapter Notes (Non-Normative)

This specification does not describe any particular storage provider. One complete adapter path for Layer 3 — edge storage, suggested indexes, forensic query patterns, and how a deployment designates and enforces its Cognitive Implementation Authority — is described in the reference deployment's adapter guide (`IMPLEMENTATION-LAYER3.md` §6), which ships with that adapter rather than with this specification. That material is non-normative: conforming implementations need not adopt any of it.

---

### Appendix 21-B — Conformance Checklist

A conforming Layer 3 implementation MUST:

- [ ] Implement `WorkflowDeclaration`, `ExecutionNode`, and `SkillInvocation` with the fields specified in §4–§6, respecting all immutability constraints; and, where it declares `shape_capture` `RECORDED`, the five types of §15 and §16.
- [ ] Support the edge types named in §7 for every node type it writes (storage form is unconstrained).
- [ ] Compute `content_hash` from a documented deterministic serialization per §8, including only the fields marked immutable-and-hashable and excluding all fields marked excluded-from-hash.
- [ ] Enforce the immutability invariants of §9 — reject all mutation attempts on every type but WorkflowDeclaration; permit only `status`, `status_updated_at`, `error_detail` mutations on that one; and permit clearing a `ref` for an erasure (§14).
- [ ] Enforce the WorkflowDeclaration state machine of §10, including the atomic auto-transition `DECLARED → IN_PROGRESS` on first ExecutionNode write.
- [ ] Refuse every Layer 3 creation write against a frozen Episode, checked on each write, with a distinguishable refusal (§9, L3-I6, G-1).
- [ ] Emit the audit events of §11, with `cia_identifier` populated, into a documented append-only hash-chained audit log.
- [ ] Designate, in its `ConformanceDeclaration`, exactly one Cognitive Implementation Authority per Layer 3 node type, identify the enforcement mechanism, and demonstrate enforcement at the wire tier (§3, §12).
- [ ] Document its chosen hash byte serialization in sufficient detail that an independent verifier can reproduce any Layer 3 node's hash from its field values (§8, W-L3-3).
- [ ] Document its `skill_source` vocabulary, its audit chain-key dimension, and its CIA enforcement mechanism in its `ConformanceDeclaration` (§12, audit-the-decision pattern).
- [ ] Leave `SkillInvocation.registry_id` null pending the future Skill Registry amendment (§13 item 2).

A conforming Layer 3 implementation MUST NOT:

- [ ] Include any Layer 3 field in the preimage of any Layer 1 or Layer 2 hash (§2, L3-I1).
- [ ] Mutate any field of a Layer 3 node other than a `WorkflowDeclaration` after creation, except to clear a `ref` for an erasure (§9, L3-I3; §14).
- [ ] Mutate any field of a `WorkflowDeclaration` other than the three permitted, with the same exception (§9, L3-I4).
- [ ] Provide a "retry" surface that updates a prior `ExecutionNode` (§9, L3-I5).
- [ ] Admit Layer 3 writes from any principal other than the designated CIA for the relevant node type (§3, L3-I2).
- [ ] Populate `SkillInvocation.registry_id` until the future Skill Registry amendment defines its semantics (§13 item 2).
- [ ] Write a Layer 3 node of any type whose Episode is in a G-1 frozen state or has a non-null `sealed_at`, whether or not the workflow was declared before the Episode froze (§9, L3-I6, G-1).

Compliance with L3-I6 cannot be checked by verifying the Episode seal, which commits no Layer 3 data. It is checked against the Layer 3 record itself: no `WorkflowDeclaration` has a `declared_at`, and no `ExecutionNode` or `SkillInvocation` an `executed_at` or `invoked_at`, later than the time its Episode froze, as the implementation records that time (its `EPISODE_CLOSE` ledger entry, §12.4, where it ledgers one, or `sealed_at`). For a `4.0.0` `SkillInvocation`, whose `invoked_at` is an issue time and may be NULL, and for the types of §15 and §16, the check uses the `wall_clock_time` of the node's creation event (§11).

### Relation to context entries (6.0.0)

Context entries change nothing in `SkillInvocation`. A `tool_output` context entry binds an invocation by its `content_hash` (§4.8.1). A conforming implementation writes the entry when the rendered result enters an agent's context; the invocation alone does not put the result under the Episode seal, and the entry alone does not record that the agent performed the action.

## 22. References

Public standards this document relies on:

| Reference | Title | Used in |
|-----------|-------|---------|
| FIPS 202 | *SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*, NIST, August 2015 | SHA3-256, all hashing (§5.1) |
| RFC 2119 | *Key words for use in RFCs to Indicate Requirement Levels*, BCP 14, March 1997 | Requirement keywords (Conventions) |
| RFC 8174 | *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words*, BCP 14, May 2017 | Requirement keywords (Conventions) |
| RFC 5869 | *HMAC-based Extract-and-Expand Key Derivation Function (HKDF)*, May 2010 | Node key hierarchy (§16.2) |
| RFC 8032 | *Edwards-Curve Digital Signature Algorithm (EdDSA)*, January 2017 | Ed25519 signatures (§16.6) |
| FIPS 204 | *Module-Lattice-Based Digital Signature Standard*, NIST, August 2024 | ML-DSA signatures (§16.6) |
| FIPS 205 | *Stateless Hash-Based Digital Signature Standard*, NIST, August 2024 | SLH-DSA signatures (§16.6) |
| NIST IR 8547 | *Transition to Post-Quantum Cryptography Standards*, NIST | Dates for classical signatures (§16.6) |
| RFC 9562 | *Universally Unique IDentifiers (UUIDs)*, May 2024 (obsoletes RFC 4122) | `node_id` and other UUID-typed identifiers (§4.1, §5.2) |
| SemVer 2.0.0 | *Semantic Versioning 2.0.0*, https://semver.org/ | Protocol and declaration version numbers ([`VERSIONING.md`](./VERSIONING.md), §20) |

---

*ASTP (AI State Tree Protocol) is developed by Scorched Earth Labs.*
