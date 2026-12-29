# ASTP — Layer 3 (Workflow & Execution DAG) Conformance Test Vectors

**Version:** 2.0.0
**Status:** Stable — follows SPEC 8.0.0; 1.3.0 is the version for SPEC 7.0.1
**Authors:** Scorched Earth Labs
**Date:** 2026-12-29
**Applies To:** SPEC.md §21 (Layer 3 — Workflow & Execution DAG), 8.0.0. Nodes of `schema_version` `3.0.0` keep the field lists and rules they had under 7.x (see the note in §1)

---

## 1. Overview

> **SPEC 8.0.0 note.** Every node written under 8.0.0 has `schema_version` `4.0.0`: erasable content, stated times and failure fields, and, where the workflow records its shape, goals, branches, forks, outcomes and merges (SPEC §21 Part V). Where a vector gives two rules, the node's own `schema_version` decides which applies. The `LC-`, `SH-` and `TM-` vectors of §7 are new. Their values are in [`vectors/8.0.0/layer3.json`](./vectors/8.0.0/layer3.json).

> **SPEC 7.0.0 note.** 7.0.0 extends G-1 to Layer 3: a creation write whose Episode is frozen is refused, checked on each write (SPEC §21 §9, L3-I6). Vectors L3-009 and L3-010 test it. Every other vector is unchanged.

> **SPEC 5.0.0 / 5.1.0 note.** Layer 3 is unchanged by 5.0.0: its byte form is governed by SPEC §21 Part III §8 and is deliberately outside the §5.1 single-encoding statement (§5.1 says so). What did change around it: the audit records Layer 3 events write are the version 2 audit record of SPEC §8; and, under the 5.1.0 adapter failure contract, a Layer 3 writer that cannot complete raises rather than returning a default.

This document specifies the conformance test vectors for **Layer 3 — the Workflow & Execution DAG** of ASTP (the AI State Tree Protocol). A conforming implementation MUST pass all vectors marked **REQUIRED**. Vectors marked **RECOMMENDED** test behaviors that conforming implementations SHOULD support.

Layer 3 is the forensic provenance layer: `WorkflowDeclaration`, `ExecutionNode`, and `SkillInvocation` record *how* an Episode's cognition was carried out. Its defining property is **cryptographic isolation from the Merkle Spine** — Layer 3 nodes reference Layers 1/2 by `node_id` only and MUST NOT participate in Spine hashing (Invariant L3-I1). This isolation is a first-class conformance concern; see the `L3-` vectors of §6.

These vectors are **cross-implementation-consistency** vectors: they assert canonical *field inclusion and ordering* and behavioral invariants, not hardcoded golden-hash values. The two exceptions are the content commitments and the method key of `4.0.0`, which are fixed SHA3-256 constructions (LC-001, SH-006). Per SPEC §21 §8, the hash **byte-form is left open at the protocol layer** — each implementation chooses a serialization (SHA3-256 length-prefixed concatenation, SHA-256 canonical JSON, or other) and MUST be internally consistent. Two conforming implementations that adopt the *same* documented serialization MUST produce identical bytes for identical inputs; two implementations that adopt *different* serializations legitimately produce different hashes. What every conforming implementation MUST agree on is **which fields contribute, in what order** (W-L3-2).

Vectors are organized by the part of SPEC §21 they test:

| Scope | Description | Vector Prefix |
|-------|-------------|---------------|
| WorkflowDeclaration | Schema, hash preimage, mutation surface, state machine | `WF-` |
| ExecutionNode | Schema, hash preimage, terminal-on-write, error consistency | `EX-` |
| SkillInvocation | Schema, hash preimage, `registry_id` deferral | `SK-` |
| Sole-writer (CIA) | G-36 sole-writer principle + audit attribution | `CIA-` |
| Layer invariants | Spine isolation, immutability, retry-by-new-node, frozen-Episode refusal | `L3-` |
| Erasable content | Commitments, erasure and its audit event (`4.0.0`) | `LC-` |
| Shape and failure | Goals, branches, forks, outcomes, merges, failed work (`4.0.0`) | `SH-` |
| Time and order | Times, precedence edges, declared observation (`4.0.0`) | `TM-` |

All hex values lowercase. All string fields UTF-8.

---

## 2. WorkflowDeclaration Vectors (§21 §4)

### 2.1 Hash Canonicalization

**WF-001** — `WorkflowDeclaration` content hash — field order
- **Class:** REQUIRED
- **Spec Reference:** §21 §4, §21 §8 (W-L3-1, W-L3-2)
- **Description:** The `WorkflowDeclaration` content-hash input MUST contain, in this exact order: `node_id`, `node_type`, `schema_version`, `episode_id`, `intention_id`, `mandate_id`, `workflow_name`, `workflow_version`, `declared_by`, `declared_at`, `input_context`, `expected_outputs`, `timeout_ms`. It MUST NOT contain `status`, `status_updated_at`, `error_detail`, or `content_hash` itself. That list is for `3.0.0`. **From `4.0.0`** it is: `node_id`, `node_type`, `schema_version`, `episode_id`, `intention_id`, `mandate_id`, `workflow_name`, `workflow_version`, `declared_by`, `declared_at`, `input_context`, `expected_outputs`, `timeout_ms`, `serves_branch`, `shape_capture`. The same four are left out, and so is the `ref` inside every `Committed` field.
- **Verification Protocol:** Cross-implementation consistency check. Two implementations sharing a documented serialization MUST produce identical bytes for the same input tuple; every conforming implementation MUST agree on the field set and order.
- **Failure Condition:** Any excluded field contributes to the hash; any listed field is missing or reordered; wrong integer/UUID/datetime encoding.

**WF-002** — Nullable provenance fields are hash-included
- **Class:** REQUIRED
- **Spec Reference:** §21 §4 (hash preimage note)
- **Description:** `intention_id` and `mandate_id` MUST contribute to the preimage even when null. A `WorkflowDeclaration` with `mandate_id = null` MUST produce a different `content_hash` than one with a non-null `mandate_id`, all other fields equal. Nullability is part of the immutable record.
- **Failure Condition:** A null `mandate_id` (or `intention_id`) hashes identically to the field's absence, or to a distinct non-null value.

**WF-003** — Mutation surface is hash-stable
- **Class:** REQUIRED
- **Spec Reference:** §21 §4, §21 §9 (L3-I4)
- **Description:** Mutating any of `status`, `status_updated_at`, `error_detail` and recomputing MUST yield the **same** `content_hash`. The mutation surface is excluded from the preimage precisely so that lawful terminal-state transitions never alter the declaration's content identity.
- **Verification Protocol:** Stamp a declaration; mutate the trio; re-stamp; assert equal hashes.
- **Failure Condition:** A permitted mutation changes the content hash.

### 2.2 State Machine

**WF-004** — Status transition legality
- **Class:** REQUIRED
- **Spec Reference:** §21 §10
- **Description:** `WorkflowDeclaration.status` (SPEC §21 §10) MUST permit exactly these transitions: `DECLARED → {IN_PROGRESS, INTERRUPTED}` and `IN_PROGRESS → {COMPLETED, FAILED, INTERRUPTED}`. `COMPLETED`, `FAILED`, and `INTERRUPTED` are terminal — no outbound transition is permitted. Any other transition MUST be refused. The refusal MUST be reported to the caller as a failure, and the refused transition writes nothing. It MUST NOT be treated silently as a no-op. The one exception is a repeat close that asks for the status already stored, which the paragraphs below cover.
- **Verification Protocol:** For each (from, to) pair of `WorkflowStatus` values, attempt the transition. Assert that each permitted pair succeeds. Assert that every other pair is refused: the caller receives a failure, the stored `status`, `status_updated_at` and `error_detail` are unchanged, and no audit event is emitted for the attempt. A repeat close that asks for the status already stored is checked under the paragraphs below instead.
- **Failure Condition:** A transition out of a terminal state is admitted, or a non-listed transition succeeds.

`close_workflow` MUST accept only `COMPLETED`, `FAILED` or `INTERRUPTED` as `final_status`. A close requesting any other status MUST be refused. A close against a workflow already in a terminal state MUST NOT change `status`, `status_updated_at` or `error_detail`, and MUST NOT emit a second `WORKFLOW_CLOSED` event. Whether a repeat close with the same status is reported as a no-op or refused is implementation-defined. A different status MUST be refused.

**Failure Condition (added):** A terminal workflow's mutable fields change, or more than one `WORKFLOW_CLOSED` event exists for a `workflow_id`.

The result of an accepted `close_workflow` MUST let the caller tell a close that took effect from a repeat close reported as a no-op. When the close takes effect, the result carries the `final_status` and `status_updated_at` written in the same transaction as the `WORKFLOW_CLOSED` event. When a repeat close with the same status is reported as a no-op, the result MUST mark it as such (for example, `already_closed: true`) and MUST carry the stored `final_status` and the stored `status_updated_at`, not the time of the repeat request. A refused close returns the refusal and no close result. A caller or verifier MUST NOT treat a no-op result as evidence of a second close.

**Failure Condition (added):** A repeat close is reported in a form indistinguishable from a close that took effect, or reports a `status_updated_at` other than the stored one.

**WF-005** — Auto-transition on first execution write
- **Class:** REQUIRED
- **Spec Reference:** §21 §10
- **Description:** The first `ExecutionNode` write for a given `workflow_id` MUST atomically transition that workflow's `status` from `DECLARED` to `IN_PROGRESS`. A workspace whose `WorkflowDeclaration.status == DECLARED` while ExecutionNodes for it exist is non-conforming.
- **Failure Condition:** A workflow remains `DECLARED` after an ExecutionNode is recorded against it.

**WF-006** — Two distinct `INTERRUPTED` states are distinguishable
- **Class:** RECOMMENDED
- **Spec Reference:** §21 §10
- **Description:** A conforming verifier SHOULD distinguish `status == INTERRUPTED` with **zero** ExecutionNodes ("declared, never started") from `status == INTERRUPTED` with **one or more** ExecutionNodes ("started, terminated mid-execution"). Neither is a schema violation; both are valid forensic states. A conforming verifier SHOULD report a workflow whose status is not one of the terminal states defined in WF-004 (`COMPLETED`, `FAILED`, `INTERRUPTED`), and which has no `WORKFLOW_CLOSED` event, as **open**, with its age, and not as a violation. Age is reported for visibility only and MUST NOT affect any verdict, so that verification results do not depend on when the verifier runs. Being open is a valid state. Leaving it open indefinitely is an operational matter, not a wire-tier one.

---

## 3. ExecutionNode Vectors (§21 §5)

### 3.1 Hash Canonicalization

**EX-001** — `ExecutionNode` content hash — field order
- **Class:** REQUIRED
- **Spec Reference:** §21 §5, §21 §8 (W-L3-1, W-L3-2)
- **Description:** The `ExecutionNode` content-hash input MUST contain, in this exact order: `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `sequence_index`, `step_name`, `agent_id`, `executed_at`, `duration_ms`, `input_state`, `output_state`, `status`, `error_detail`, `error_type`. It MUST NOT contain `content_hash` itself, and it MUST NOT leave out any other field. That list is for `3.0.0`. **From `4.0.0`** it is: `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `sequence_index`, `step_name`, `agent_id`, `executed_at`, `duration_ms`, `issued_at`, `started_at`, `finished_at`, `input_state`, `output_state`, `status`, `error_detail`, `error_type`, `branch_id`, `batch_id`, `issue_index`, `retry_of`, `late_result_of`, `depends_on`, `depends_on_complete`, `descriptor_hash`, `evidence_hash`, `failure_reason`, `failure_scope`, `conditions`. Only `content_hash` and each `ref` are left out.
- **Verification Protocol:** Cross-implementation consistency check; field set + order agreement.
- **Failure Condition:** Any field except `content_hash` is excluded; wrong order.

**EX-002** — `status` is hash-included
- **Class:** REQUIRED
- **Spec Reference:** §21 §5 (hash preimage note)
- **Description:** Unlike `WorkflowDeclaration`, `ExecutionNode.status` MUST contribute to the content hash. Because the node is terminal-on-write, its status is a permanent forensic fact — two ExecutionNodes identical but for `status` MUST hash differently.
- **Failure Condition:** `status` is excluded from the ExecutionNode preimage, or two nodes differing only in `status` hash identically.

### 3.2 Error Consistency

**EX-003** — Error field / status coupling
- **Class:** REQUIRED
- **Spec Reference:** §21 §5
- **Description:** `enforce_execution_error_consistency()` MUST reject a `COMPLETED` node with non-null `error_type` or non-null `error_detail`, and MUST reject a `FAILED`/`INTERRUPTED` node with null `error_type`. (`error_detail` on a failed node is RECOMMENDED, not enforced.) `error_type ∈ {AGENT_ERROR, TIMEOUT, DEPENDENCY_FAILURE, SKILL_ERROR, UNKNOWN}`. From `4.0.0` the same rules cover `SkillInvocation`, four more values exist, and SH-008 adds what they require.
- **Failure Condition:** A `COMPLETED` node carries error fields, or a failed/interrupted node omits `error_type`.

---

## 4. SkillInvocation Vectors (§21 §6)

### 4.1 Hash Canonicalization

**SK-001** — `SkillInvocation` content hash — field order
- **Class:** REQUIRED
- **Spec Reference:** §21 §6, §21 §8 (W-L3-1, W-L3-2)
- **Description:** The `SkillInvocation` content-hash input MUST contain, in this exact order: `node_id`, `node_type`, `schema_version`, `execution_node_id`, `workflow_id`, `episode_id`, `skill_id`, `skill_source`, `skill_version`, `invoked_by`, `invoked_at`, `duration_ms`, `input_parameters`, `output_result`, `status`, `error_detail`. It MUST NOT contain `registry_id` or `content_hash` itself. That list is for `3.0.0`. **From `4.0.0`** it is: `node_id`, `node_type`, `schema_version`, `execution_node_id`, `workflow_id`, `episode_id`, `skill_id`, `skill_source`, `skill_version`, `invoked_by`, `invoked_at`, `duration_ms`, `input_parameters`, `output_result`, `status`, `error_detail`, `error_type`, `failure_reason`, `failure_scope`, `conditions`. `registry_id`, `content_hash` and each `ref` are left out.
- **Verification Protocol:** Cross-implementation consistency check; field set + order agreement.
- **Failure Condition:** `registry_id` contributes to the hash; any listed field is missing or reordered.

**SK-002** — `registry_id` backfill is hash-stable
- **Class:** REQUIRED
- **Spec Reference:** §21 §6, §21 §13.2
- **Description:** Populating `registry_id` on an existing `SkillInvocation` (a future Skill Registry backfill) MUST NOT change its `content_hash`. `registry_id` is the only Layer 3 field excluded from a content hash for a reason other than mutation — a deliberate forward-compatibility provision.
- **Verification Protocol:** Stamp with `registry_id = null`; populate `registry_id`; re-stamp; assert equal hashes.
- **Failure Condition:** Setting `registry_id` alters the content hash.

**SK-003** — `registry_id` left null pending Skill Registry
- **Class:** REQUIRED
- **Spec Reference:** §21 §13.2
- **Description:** A conforming implementation MUST leave `SkillInvocation.registry_id` null until the future Skill Registry amendment defines its semantics.
- **Failure Condition:** An implementation populates `registry_id` under its own ad-hoc semantics.

### 4.2 Open Behavioral Surface

**SK-004** — Skill taxonomy is recorded, not validated
- **Class:** REQUIRED
- **Spec Reference:** §21 §6, §21 §12 (audit-the-decision)
- **Description:** `skill_id` and `skill_source` are open, implementation-defined strings. The protocol does not constrain their vocabulary; it commits only that whatever value the implementation chose is recorded immutably and contributes to `content_hash`. An implementation MUST document its `skill_source` vocabulary in its `ConformanceDeclaration`.
- **Failure Condition:** An implementation drops `skill_id`/`skill_source` from the hash, or claims a fixed protocol-level skill vocabulary.

---

## 5. Sole-Writer / CIA Vectors (§21 §3, G-36)

**CIA-001** — Sole-writer enforcement (G-36)
- **Class:** REQUIRED
- **Spec Reference:** §21 §3 (L3-I2), G-36, §21 §12
- **Description:** For each Layer 3 node type in a workspace, exactly one entity — the Cognitive Implementation Authority — MUST be authorized to issue creation writes. Writes from any other principal MUST be rejected at the wire tier (or, under the audit-detection enforcement style, admitted but flagged `WIRE_VIOLATION`, which conforming verifiers reject). The `ConformanceDeclaration` MUST name the CIA per node type and identify the enforcement mechanism. One CIA MAY write through more than one write path. Every such path MUST apply the declared enforcement mechanism, and every audit event emitted on any of them MUST carry the same `cia_identifier`. A `cia_identifier` declares which principal wrote a record; it does not prove where the write came from. If the declared enforcement mechanism does not itself stop principals other than the CIA from writing to the Layer 3 store (for example, application-layer guards or audit detection while processes other than the CIA can reach the store's write credentials), the `ConformanceDeclaration` MUST say so, and any conformance claim made under that mechanism MUST state it.
- **Verification Protocol:** Attempt a Layer 3 creation write from a non-CIA principal; assert rejection (or `WIRE_VIOLATION` flag). Confirm the `ConformanceDeclaration` names a unique CIA per node type.
- **Failure Condition:** A non-CIA principal's Layer 3 write is admitted and unflagged; or the `ConformanceDeclaration` omits/duplicates the CIA for a node type; or the declared enforcement mechanism does not stop principals other than the CIA from writing to the Layer 3 store, and the `ConformanceDeclaration` or a conformance claim made under it does not say so.

**CIA-002** — `cia_identifier` mandatory in every audit event
- **Class:** REQUIRED
- **Spec Reference:** §21 §11
- **Description:** Every Layer 3 audit event, those of `4.0.0` included, MUST carry a non-null `cia_identifier` naming the principal that performed the write. This is what makes sole-writer verifiable: a verifier walking the chain confirms every L3 write came from the declared CIA. A verifier establishes the principal by comparing each event's `cia_identifier` with the CIA that the `ConformanceDeclaration` names for that node type. It MUST NOT derive the principal from any other field, including a workspace attribute carried on an Episode or a node. If an implementation's `cia_identifier` includes a workspace qualifier (for example, `<name>@<workspace_id>`), that qualifier MUST identify the workspace the `ConformanceDeclaration` covers, which has one value per declaration. It is not a per-Episode workspace attribute, which may vary between Episodes or be absent.
- **Failure Condition:** Any Layer 3 audit event lacks `cia_identifier`.

**CIA-003** — Audit event emission before durability (W-L3-4)
- **Class:** REQUIRED
- **Spec Reference:** §21 §11 (W-L3-4)
- **Description:** Each Layer 3 node creation, each `WorkflowDeclaration.status` mutation and each erasure of Layer 3 content MUST emit its corresponding audit event into the append-only, hash-chained log **before** the operation is considered durable. Each record hash-chains via `prev_audit_hash`; the chain-key dimension is an implementation choice, which the `ConformanceDeclaration` documents (SPEC §21 §11). The `DECLARED → IN_PROGRESS` auto-transition (WF-005) is atomic with the workflow's first `ExecutionNode` write, and its corresponding audit event is that write's `EXECUTION_RECORDED`. No separate event is emitted for it. Under `shape_capture` `RECORDED`, the chain key MUST put all of a workflow's events in one chain (SPEC §21 §15 item 6). A verifier MUST treat the first `EXECUTION_RECORDED` for a `workflow_id` as the record of the transition.
- **Failure Condition:** A durable Layer 3 write with no preceding audit event, or an audit chain whose recomputed `prev_audit_hash` linkage is broken; a workflow that records its shape has its events in more than one chain.

**CIA-004** — Audit event required-field completeness
- **Class:** REQUIRED
- **Spec Reference:** §21 §11
- **Description:** Each audit event type MUST carry its §11 required fields: `WORKFLOW_DECLARED` (`workflow_id`, `episode_id`, `intention_id?`, `mandate_id?`, `declared_by`, `declared_at`, `content_hash`, `cia_identifier`); `EXECUTION_RECORDED` (`execution_node_id`, `workflow_id`, `episode_id`, `sequence_index`, `agent_id`, `status`, `executed_at`, `content_hash`, `cia_identifier`); `SKILL_INVOKED` (`skill_invocation_id`, `execution_node_id`, `workflow_id`, `episode_id`, `skill_id`, `skill_source`, `invoked_by`, `invoked_at`, `status`, `content_hash`, `cia_identifier`); `WORKFLOW_CLOSED` (`workflow_id`, `final_status`, `status_updated_at`, `error_detail?`, `cia_identifier`). For nodes of `4.0.0`: `EXECUTION_RECORDED` also carries `branch_id`, `preceded_by` and `observation_declaration`; `invoked_at` may be NULL in `SKILL_INVOKED`; `WORKFLOW_CLOSED` carries the commitment of `error_detail`; and the seven events SPEC §21 §11 adds each carry the fields listed there.
- **Failure Condition:** Any required field is absent from its event; an event for a `4.0.0` node carries erasable content or a `ref`.

---

## 6. Layer-Invariant Vectors (§21 §2, §9)

**L3-001** — Spine isolation (L3-I1) — first-class conformance
- **Class:** REQUIRED
- **Spec Reference:** §21 §2 (L3-I1)
- **Description:** No field of any Layer 3 node or edge may appear in the preimage of any Layer 1 or Layer 2 hash, and no Layer 1/2 node may embed a Layer 3 `node_id` by value in its hash preimage. **Layer 3 is cryptographically isolated from the Spine — Layer 3 data MUST NEVER enter Spine hash computation.** All Layer 3 → Layer 1/2 references are by `node_id` (UUID) only.
- **Verification Protocol:** Freeze a Spine fingerprint; perform arbitrary Layer 3 writes; recompute the Spine fingerprint and assert it is byte-identical. Independently, inspect every Layer 1/2 hash preimage and confirm no Layer 3 `node_id` appears.
- **Failure Condition:** Any Layer 3 write alters any Spine hash; any Spine/Layer-2 preimage contains a Layer 3 field or `node_id`. This is a cryptographic-chain-corrupting defect.

**L3-002** — Layer 3 absence/corruption does not invalidate Layers 1/2
- **Class:** REQUIRED
- **Spec Reference:** §21 §2 (consequence 2)
- **Description:** A workspace whose Layer 3 is entirely absent or entirely corrupt MUST remain a valid ASTP workspace at Layers 1 and 2. Layer 3 is a strict augmentation, never a dependency.
- **Verification Protocol:** Delete/corrupt all Layer 3 records; assert Layer 1 and Layer 2 verification still pass.
- **Failure Condition:** Layer 1/2 verification depends on Layer 3 state.

**L3-003** — Independent Layer 3 verification chain
- **Class:** REQUIRED
- **Spec Reference:** §21 §2 (consequence 3), §21 §11
- **Description:** Layer 3 integrity MUST be verifiable against its own audit chain (§11), independently of walking the Spine. Layer 3 verification confirms execution-record integrity; Layer 1 verification confirms cognitive integrity; the two are independent.
- **Failure Condition:** Layer 3 verification requires Spine traversal, or vice versa.

**L3-004** — Terminal-on-write immutability (L3-I3)
- **Class:** REQUIRED
- **Spec Reference:** §21 §9 (L3-I3)
- **Description:** `ExecutionNode` and `SkillInvocation` are fully immutable after creation. Every mutation attempt on any field of either type MUST be rejected. Neither type has a write-after-create path. The same holds for the five types of `4.0.0`. The one exception, from `4.0.0`, is clearing the `ref` of a `Committed` field for an erasure (LC-003).
- **Failure Condition:** Any field of a created `ExecutionNode` or `SkillInvocation` is successfully mutated.

**L3-005** — WorkflowDeclaration mutation surface (L3-I4)
- **Class:** REQUIRED
- **Spec Reference:** §21 §9 (L3-I4)
- **Description:** The only mutable fields on `WorkflowDeclaration` are `status`, `status_updated_at`, and `error_detail`. Any attempt to mutate any other field MUST be rejected as a wire-tier violation; the permitted three are further constrained by the §10 state machine. From `4.0.0` an erasure may also clear the `ref` of a `Committed` field, whatever the status.
- **Failure Condition:** Any field outside the permitted trio is mutated.

**L3-006** — Retry-by-new-node (L3-I5)
- **Class:** REQUIRED
- **Spec Reference:** §21 §9 (L3-I5)
- **Description:** A retried execution step MUST produce a **new** `ExecutionNode` with a new `node_id` and a new `sequence_index`; the prior (failed) node MUST be preserved unchanged. Implementations MUST NOT provide a "retry" surface that mutates a prior node. From `4.0.0` the new node names the earlier one in `retry_of`, which is in the same workflow and is not `COMPLETED`.
- **Verification Protocol:** Record a `FAILED` step; retry; assert two distinct nodes exist, the original unchanged, sharing `step_name` but differing in `node_id` and `sequence_index`.
- **Failure Condition:** A retry mutates the prior ExecutionNode, or reuses its `node_id`/`sequence_index`; `retry_of` names a completed step, one in another workflow, or one on another branch; from `4.0.0`, a retry whose input is comparable and differs is not reported.

**L3-007** — Edge names present and correctly directed
- **Class:** REQUIRED
- **Spec Reference:** §21 §7
- **Description:** The implementation MUST expose query paths equivalent to the seven edges: `DECLARED_WITHIN` (Workflow→Episode, REQUIRED), `SERVES_INTENTION` (Workflow→Intention, OPTIONAL), `SPAWNED_BY_MANDATE` (Workflow→Mandate, OPTIONAL), `EXECUTES_WITHIN` (Execution→Workflow, REQUIRED), `PRECEDES` (Execution→Execution, OPTIONAL; absent on first step), `INVOKED_WITHIN` (Skill→Execution, REQUIRED), `SKILL_PRECEDES` (Skill→Skill, OPTIONAL). For the `4.0.0` types and fields it writes, it MUST also expose `TOWARD_GOAL`, `BRANCH_OF`, `FORKS_FROM`, `ON_BRANCH`, `COVERS`, `RETRIES`, `DEPENDS_ON`, `OUTCOME_OF`, `MERGES` and `SERVES_BRANCH`, each derived from a hashed field. Edge *names* are normative; storage form is not.
- **Failure Condition:** A required edge is unqueryable, misdirected, or renamed.

**L3-008** — `PRECEDES` edge-type property
- **Class:** RECOMMENDED
- **Spec Reference:** §21 §7
- **Description:** Where the `PRECEDES` edge is stored, it SHOULD carry the normative property `edge_type ∈ {SEQUENTIAL, CONDITIONAL, PARALLEL}` (the `PrecedesEdgeType` enum), and `sequence_gap: Integer`. For an edge into a `3.0.0` node, `SEQUENTIAL` was the default and was recorded as such. **From `4.0.0` there is no default:** `SEQUENTIAL` MUST NOT be recorded unless the constraint was applied (TM-003). Additional implementation-specific edge properties are permitted but MUST NOT alter the semantics of the named edges.

**L3-009** — Declaration refused against a frozen Episode (L3-I6, G-1)
- **Class:** REQUIRED
- **Spec Reference:** §21 §9 (L3-I6); §6 G-1
- **Description:** A `WorkflowDeclaration` whose Episode is in a G-1 frozen state, or has a non-null `sealed_at`, MUST be refused, and the refusal MUST be distinguishable from any other write failure.
- **Verification Protocol:** For each of `CLOSING_PENDING_SEAL`, `CLOSED`, `CRYSTALLIZATION_PENDING`, `SEALING`, `SEALED` and `ARCHIVED`, attempt a declaration and assert it is refused with the distinguishable condition, carrying the `episode_id` and the `episode_status`, and that no `WorkflowDeclaration` exists for the Episode afterwards. Repeat with an Episode whose status is `ACTIVE` but whose `sealed_at` is set; assert the same. Control: a declaration against `ACTIVE`, `CLOSING` and `CRYSTALLIZED` succeeds. A declaration against an Episode that does not exist fails as not found, not as a frozen-Episode refusal.
- **Failure Condition:** Any declaration against a frozen Episode is written; the refusal is indistinguishable from a generic write failure; an open Episode refuses a declaration.

**L3-010** — Writes refused after the Episode freezes mid-run (L3-I6, L3-I3)
- **Class:** REQUIRED
- **Spec Reference:** §21 §9 (L3-I6, L3-I3); §21 §10
- **Description:** The check is made on each write. A workflow declared while its Episode was open gets no exemption: once the Episode freezes, further creation writes of every Layer 3 type MUST be refused, nodes written before the freeze MUST be unchanged, and closing the workflow MUST still succeed. A close against a workflow whose Episode does not exist fails as not found, not as a frozen-Episode refusal, and writes nothing: no status change and no `WORKFLOW_CLOSED` event. This is not a refusal of the kind L3-I6 forbids, which concerns only the Episode's lifecycle state.
- **Verification Protocol:** Declare a workflow against an `ACTIVE` Episode; record one step and one skill invocation; record their `content_hash` values. Move the Episode to a frozen state (once with `CLOSED`, once with `SEALED`). Attempt a further step and a further skill invocation against the earlier step; assert each is refused with the distinguishable condition. Assert exactly one `ExecutionNode` and one `SkillInvocation` exist, with their original `content_hash` values. Close the workflow with a terminal status; assert the status transition is written. After the close, assert that exactly one `WORKFLOW_CLOSED` event for the workflow exists in the Layer 3 audit chain, carrying the requested `final_status` and the `cia_identifier`. Freezing or sealing the Episode does not close or freeze its Layer 3 chain (L3-I1).
- **Failure Condition:** A step or skill invocation is written after the freeze; an earlier node is altered or removed; `close_workflow` is refused; the close is written without its `WORKFLOW_CLOSED` event.

---

## 7. Vectors of `4.0.0` (§21 Part V)

The node hashes in the vector file are in the reference byte form (SPEC §21 §20). An implementation with another documented form reproduces the field lists and not those hashes. The commitments, the `salt_id`s and the method key are the same for everyone.

### 7.1 Erasable Content (§14)

**LC-001** — Content Commitment
- **Class:** REQUIRED
- **Spec Reference:** §21 §14
- **Expected Output:** for example, `ExecutionNode` `input_state`, salted: `625c4e29a8df3a7383a4b320fd40267cb21228b1eee265ca2613da9c605bbec2`; `ExecutionBranch` `method`, plain: `946a3b0d499683329e7531bc9d834f28ee5c396c0ef196fa7aa4f0387a672d3e`. The vector file has sixteen. A nested field is named by its path, as in `conditions[0].value`. JSON is in the canonical form of §5.1.2, which includes NFC, and text is not normalized.
- **Failure Condition:** Any other value; text normalized before hashing; a nested field named without its position; content stored in a form that no longer gives the committed bytes; the same bytes giving one hash under two node types or two fields.

**LC-002** — Salted by Default
- **Class:** REQUIRED
- **Spec Reference:** §21 §14 rules 2, 4 and 5, G-42
- **Expected Output:** Each field has its own salt. The shared ones are a retry's `input_state` with the `input_state` it retries, and the method key's, which covers one goal. Once the retried input is erased, a retry draws a new salt and reads "not comparable".
- **Failure Condition:** Content that may be personal, or any commitment of a `Conflict`, committed plain; two `ref`s to the same stored bytes; two fields that share a salt for any other reason; commitments under different salts compared.

**LC-003** — Erasure Moves No Hash
- **Class:** REQUIRED
- **Spec Reference:** §21 §14 rules 6 to 10, L3-I3, L3-I4
- **Verification Protocol:** Erase one committed field, on an open and on a frozen Episode. Recompute the node's hash and walk its audit chain. Then stop the operation after each step in turn, and repeat it.
- **Expected Output:** The content and salt are gone and `ref` is NULL. Every field that shared the salt is erased with it. Nothing else changes. `LAYER3_ERASURE_STARTED` comes before anything is destroyed and lists every field. The salt goes first, then the content, then each `ref`. One `LAYER3_CONTENT_ERASED` event for each field names the node, the field and the unchanged `hash`, and is written last. Until all are there the erasure reads "in progress", and a repeat writes only the missing ones. A plain commitment is reported as still open to guessing.
- **Failure Condition:** A hash moves; content destroyed with no start event; lost content reported as erased; the event is written before the content is gone, or twice; a `ref` changed to another value, or cleared with no erasure; the erasure is refused because the Episode is frozen; it is witnessed by an Episode codicil; it is reported as an integrity failure.

**LC-004** — Nothing Erasable in the Audit Chain
- **Class:** REQUIRED
- **Spec Reference:** §21 §11, §14
- **Failure Condition:** An audit event for a `4.0.0` node carries content or a `ref`; `workflow_name`, `step_name`, `skill_id`, `skill_version`, `trigger_context` or `explicit_reason` carries content or a person's name.

### 7.2 Shape (§15 to §17)

REQUIRED of an implementation that declares `shape_capture` `RECORDED`.

**SH-001** — Field Lists of the Five Types
- **Class:** REQUIRED
- **Spec Reference:** §21 §15, §16, §20
- **Expected Output:** each input contains exactly these fields, in this order, without any `ref`:

  | Type | Fields |
  |---|---|
  | `ExecutionGoal` | `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `declared_by`, `declared_at`, `statement`, `required`, `constraints`, `parent_branch_id` |
  | `ExecutionBranch` | `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `declared_by`, `declared_at`, `goal_id`, `fork_id`, `branch_index`, `origin`, `method`, `method_key`, `delivers`, `condition`, `condition_branch`, `trigger`, `covers_steps`, `covers_workflows` |
  | `ExecutionFork` | `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `declared_by`, `declared_at`, `fork_kind`, `sufficiency`, `forked_from`, `initial_branches`, `reason_code`, `reason_text` |
  | `BranchOutcome` | `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `declared_by`, `declared_at`, `branch_id`, `state`, `decided_by_kind`, `hitl_event_id`, `trigger`, `reason_code`, `reason_text`, `evidence` |
  | `ExecutionMerge` | `node_id`, `node_type`, `schema_version`, `workflow_id`, `episode_id`, `declared_by`, `declared_at`, `goal_id`, `resolves`, `branches`, `resolution`, `conflicts`, `trigger`, `reason_code`, `reason_text` |

  Reference byte form: goal `47336b3158fa8e4f2fa8a28d199823f832b8e760aab75df47bb9390ef019a4bc`, branch `1d3ae4aecd95504eff52512b7372710173191229ecfba52e2c95a8a0a194cdd3`, fork `3f8445ecaa412ded0b349b87b1c210ce60bdf241d861601782060f81504e85be`, outcome `d025c182409ec9904c411835a1311d7b36520b741748aa5e7512db38ab727165`, merge `f27b07e6ec15a1f0a85813fccb31187ad070571de6f402726cbac1160f9be219`.
- **Failure Condition:** A field missing, added or reordered.

**SH-002** — A Fork Is Written Whole
- **Class:** REQUIRED
- **Spec Reference:** §21 §15 items 2 and 3
- **Expected Output:** A fork commits with every branch in `initial_branches` or not at all. Fewer than two branches, a duplicate, a branch that names another fork, a wrong `branch_index`, and a `DIVISION` that is not `ALL_OF` are each refused. `branch_index` starts at 0. Branches of one fork with different goals, added ones included, are reported.
- **Failure Condition:** A fork exists with one of its branches missing.

**SH-003** — Declared Before Any of Its Steps Was Recorded
- **Class:** REQUIRED for a verifier
- **Spec Reference:** §21 §15 items 5 and 6
- **Expected Output:** Yes, where the branch's event precedes every step of the branch in one chain, or a serving workflow names the branch by its hash. No, where a step came first or is claimed by `covers_steps` or `covers_workflows`, which is labelled retroactive. "Not determinable" where the events are not in one chain.
- **Failure Condition:** "Yes" reported as declared before the call was issued; `declared_at` used to decide; "not determinable" reported as yes or no.

**SH-004** — Every Branch Is Accounted For, or Reported
- **Class:** REQUIRED for a verifier
- **Spec Reference:** §21 §17
- **Expected Output:** A branch with no outcome is always reported. "Every declared approach is accounted for" is claimed for a goal only when it has a merge, every workflow involved declares `RECORDED` and is closed with `unrecorded_calls` 0, every step in them belongs to a declared branch, SH-003 gives "yes" for every branch, and each has an outcome. The claim says that an attempt nobody declared or wrote leaves no trace.
- **Failure Condition:** A completeness claim without all of these; a workflow refused its close because a branch is unaccounted for.

**SH-005** — Outcomes and Merges Agree With the Record
- **Class:** REQUIRED
- **Spec Reference:** §21 §16, §17
- **Expected Output:** A verifier reports each of these: an outcome that contradicts its branch's steps; `SELECTED` without exactly one `USED` branch, `COMBINED` with fewer than two, `NONE` with any; a merge that omits a branch of its goal; a second merge that does not settle an `UNRESOLVED` one; an `ALL_OF` branch not used in a `SELECTED` or `COMBINED` merge, unless its condition did not come about; a workflow in another Episode with no source, or an unverifiable one; an outcome written after the merge; an added branch with no trigger; `agreement` between branches that share a `DATA` dependency, directly or through their sources; a `hitl_event_id` whose gate is not `RESOLVED`, with the gate's status; and, as a lesser finding, `FAILED` where every step completed. A second outcome for one branch, a step on two branches, a branch added after the merge, a second merge that settles no open one (neither is chosen), a second late result for one step, and a retry of a step on another branch are refused by the writer, and reported by a verifier that finds one. Steps in an Episode that cannot be reached give "not determinable".
- **Failure Condition:** Any of these passes silently; a gate that timed out read as a human decision; a fallback that was never needed reported; an outcome or merge with neither `reason_code` nor `trigger` accepted; a `RUNNER` outcome read as the agent's decision; an unreachable source reported as a mismatch.

**SH-006** — Method Key
- **Class:** REQUIRED
- **Spec Reference:** §21 §15 items 6 and 7
- **Expected Output:** `766aae929c2533b65cc8466ae65de8882eb5f538efdcd0005aea89eab02dd69a` with `salt_id` `97ad09f02d108583f78dfff3905948f6ad84d8e575cff92838d4f7c6021cb543`. Two branches of one goal with equal keys are reported, unless both are parts of one `DIVISION`, and as contradicting the plan where the first was planned to run always and the second is conditional. Keys with different `salt_id`s are "not comparable".
- **Failure Condition:** Any other value; a plain method key; the salt surviving the erasure of a `method`; different salts read as different methods.

**SH-007** — A Merge Keeps the Disagreement
- **Class:** REQUIRED
- **Spec Reference:** §21 §16 item 5
- **Expected Output:** A conflict holds one value for each branch in `between`, in order, each with its own salt. With a NULL `resolution` the merge is `UNRESOLVED`. A merge that settles it is not `UNRESOLVED`, and repeats its conflicts first, in order and with the same `between`. An erased value keeps its place.
- **Failure Condition:** A conflict with a missing value or fewer than two branches accepted; one left open under another resolution.

**SH-008** — Failed Work Says Why
- **Class:** REQUIRED of every implementation, for `4.0.0` nodes
- **Spec Reference:** §21 §19
- **Expected Output:** A step or skill that is not `COMPLETED` has `error_type` and `failure_reason`. `CAPTURED` requires `error_detail`. `AUTHORIZATION_DENIED` and `INVALID_INPUT` go with `FAILED`; `OUTCOME_UNKNOWN` with `INTERRUPTED`; `UNKNOWN` with `FAILED`; `CANCELLED`, `TIMEOUT`, `AGENT_ERROR`, `DEPENDENCY_FAILURE` and `SKILL_ERROR` with either. A `COMPLETED` one has none of the failure fields. A partial `output_state` is accepted on a step that failed. A call lost when the Episode froze has no step, and `unrecorded_calls` in the close of its workflow counts it. `conditions` are accepted on a `COMPLETED` step.
- **Failure Condition:** Any other pairing accepted; any other issued call that was refused, cancelled or lost has no step; a missing reason not stated.

### 7.3 Time and Order (§18)

**TM-001** — A Time Is Observed or NULL
- **Class:** REQUIRED
- **Spec Reference:** §21 §18
- **Expected Output:** `issued_at`, `started_at`, `finished_at` and a skill's `invoked_at` may each be NULL. `duration_ms` requires an observed issue and is NULL on an interrupted call. A timestamp with no UTC offset is refused.
- **Failure Condition:** A time derived from another field; `issued_at` presented as a start; NULL read as "did not happen".

**TM-002** — Giving Up Is Not Failing
- **Class:** REQUIRED
- **Spec Reference:** §21 §18 item 4
- **Inputs:** a timeout reported from where the call ran; a writer that stops waiting while the call may still be running.
- **Expected Output:** `FAILED` with `TIMEOUT`; `INTERRUPTED` with `TIMEOUT` and no `finished_at`. If the second call's result arrives later, it is a new step that names the first in `late_result_of`.
- **Failure Condition:** The second is recorded as `FAILED`; a result that arrives after its step was written is dropped, changes that step, or is recorded as a retry.

**TM-003** — Edges Are What the Event Lists
- **Class:** REQUIRED
- **Spec Reference:** §21 §18
- **Expected Output:** `preceded_by` in `EXECUTION_RECORDED` is authoritative, and each source has an earlier event in the same chain. A verifier reports a stored edge that the event does not list, a listed one that is not stored, and a different `edge_type`.
- **Failure Condition:** A `PARALLEL` edge refused because the call issued later finished first; `SEQUENTIAL` recorded where no constraint was applied; an empty list read as "first step"; the rule applied to an edge into a `3.0.0` node.

**TM-004** — A Declaration Governs the Events That Name It
- **Class:** REQUIRED for implementations that declare observation
- **Spec Reference:** §21 §18
- **Expected Output:** A reference is valid only to an earlier `OBSERVATION_DECLARED` in the same chain, by the same `cia_identifier`, that covers `ExecutionNode`. An invalid one is reported and treated as none. `issue_observed_before_start` stands as declared. Where the step has both times and they are comparable, it is tested, and an issue later than the start by more than the bound is reported as a contradiction. A conclusion that rests on an untested one is labelled "declared, not tested".
- **Failure Condition:** A true declaration read as false because it cannot be tested; two clocks under one identifier; an event governed by a later declaration, or by one it does not name.

**TM-005** — What Times Show
- **Class:** REQUIRED for a verifier that draws conclusions from times
- **Spec Reference:** §21 §18
- **Expected Output:** Each conclusion of the §18 table is given only when everything it needs is present, on one declared clock source or across two with a declared bound that the gap exceeds. Equal times order nothing. Otherwise the result is "unstated".
- **Failure Condition:** "Unstated" reported as "no"; two calls said to have run at the same time because their issue-to-outcome intervals overlap; an order between skills concluded from their times.

---

## 8. Governance Rule Enforcement Matrix

Layer 3 governance centers on the single numbered SPEC rule **G-36 (CIA Declaration)** — renumbered from its authoring numeral G-19 during the v3.2.1 integration (the original G-19 collided with the §19 Branch/Fork/Merge taxonomy). Since 7.0.0 G-1 also governs Layer 3 writes (L3-I6). The remaining Layer 3 requirements are stated as **invariants** (L3-I1 … L3-I6) and **wire-tier conformance rules** (W-L3-1 … W-L3-4) rather than G-numbers.

| Rule / Invariant | Scope | Vector(s) |
|------------------|-------|-----------|
| **G-36** | CIA sole-writer declaration + enforcement | CIA-001 |
| L3-I1 | Spine isolation — no Layer 3 data in Spine hash | L3-001, L3-002, L3-003 |
| L3-I2 | Sole writer (one CIA per node type) | CIA-001 |
| L3-I3 | Terminal-on-write immutability | L3-004 |
| L3-I4 | WorkflowDeclaration mutation surface | L3-005, WF-003 |
| L3-I5 | Retry-by-new-node | L3-006 |
| L3-I6 / G-1 | Frozen-Episode refusal, checked on each write | L3-009, L3-010 |
| W-L3-1 | Hash determinism | WF-001, EX-001, SK-001 |
| W-L3-2 | Hash field inclusion/exclusion | WF-001/002, EX-001/002, SK-001/002 |
| W-L3-3 | Documented serialization | (declared in `ConformanceDeclaration`; see §9) |
| W-L3-4 | Audit emission before durability | CIA-002, CIA-003, CIA-004 |
| §10 state machine | Status transitions + auto-transition | WF-004, WF-005, WF-006 |
| §5, §19 error consistency | Error and status coupling, failure fields | EX-003, SH-008 |
| §7 edges | Cross-layer edges and those of `4.0.0` | L3-007, L3-008, TM-003 |
| §14 erasable content | Commitments, erasure, no content in audit | LC-001 – LC-004 |
| §15 – §17 shape | Goal, branch, fork, outcome, merge, conclusions | SH-001 – SH-007 |
| §18 time | Times, observation, conclusions | TM-001 – TM-005 |
| §13.2 deferral | `registry_id` null + hash-excluded | SK-002, SK-003 |

---

## 9. Conformance Levels

### Level 1: Protocol Conformance (Wire + State tiers)

Implementation passes all **REQUIRED** vectors in sections 2–7 and the governance matrix of section 8. A vector for shape is REQUIRED of an implementation that declares `shape_capture` `RECORDED`; one that declares `NOT_RECORDED` writes none of the five shape types and still conforms. This covers the SPEC §21 §12 **Wire tier** (node schemas §4–§6, edge names §7, hash preimage rules §8, immutability and the frozen-Episode refusal §9, state machine §10, audit events §11, CIA sole-writer §3) and **State tier** (status-transition semantics, retry-by-new-node, the two-`INTERRUPTED` distinction). No claim is made about storage layout, hash byte-form, or performance.

### Level 2: Full Conformance (+ Behavioral tier documentation)

Level 1 plus all **RECOMMENDED** vectors, plus the SPEC §21 §12 **Behavioral tier** audit-the-decision documentation obligations: the implementation MUST document, in its `ConformanceDeclaration`, its chosen **hash byte serialization** (W-L3-3, in enough detail that an independent verifier can reproduce any node's hash from its field values), its **`skill_source` vocabulary**, its **CIA enforcement mechanism**, its **audit chain-key dimension**, and its **edge storage representation**. These choices are unconstrained by the protocol but MUST be recorded.

The Behavioral tier is **NOT REQUIRED** for protocol conformance; the audit-the-decision pattern requires only that each choice be documented, not that any particular choice be made. The Ignis OS reference chooses: SHA3-256 over field-ordered canonical JSON (SPEC §21 §8, Form B); a single CIA for all three Layer 3 node types, written through two write paths, with `cia_identifier = ignis_layer3_writer@<workspace_id>`; application-layer guards with audit detection as the CIA enforcement mechanism; `episode_id` as the audit chain-key dimension, with each Episode's Layer 3 chain keyed `layer3:<episode_id>` so that it is kept apart from the Episode's Layer 1/2 chains; and native graph relationships for the seven edges of `3.0.0`.

---

## 10. Cross-Reference

- **SPEC.md §21** — normative protocol surface; §2 Spine isolation, §3 CIA / G-36, §4–§6 schemas, §7 edges, §8 hash preimages, §9 immutability, §10 state machine, §11 audit registry, §12 three-tier conformance, §14 erasable content, §15–§17 shape, §18 time, §19 failed work, Appendix 21-B conformance checklist.
- **IMPLEMENTATION-LAYER3.md** — the reference deployment's adapter guide (non-normative; shipped with that adapter, not with the protocol). It describes one storage layout and one way of designating and enforcing a CIA. The hash-input field orders it uses are the ones WF-001, EX-001 and SK-001 require; where it and this document differ, this document governs.
- **CONFORMANCE-BFM.md** — Branch/Fork/Merge conformance vectors (§19).
- Reference implementation (non-normative): `astp/core/workflow_execution.py` (Layer 3 schemas and content-hash functions), `astp/core/hash_canonical.py` (canonicalizer), `astp/core/branching.py` (the Layer 3 `CognitiveDeltaType` audit values); for `4.0.0`, `astp/core/layer3_v4.py`, `layer3_shape.py` and `layer3_timing.py`. Where the code and this document differ, this document governs.

---

*ASTP Layer 3 Conformance Test Vectors are maintained by Scorched Earth Labs.*
