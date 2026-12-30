---
name: maintain
description: Validate structure and identify growth or documentation problems.
---
# Maintain

## Inspect integrity and reconcile in scope

Review relevant project records as work evolves or when requested. Check navigation, register links, IDs, statuses and actual subject anchors, requirement coverage, working and approved deliverable references, participant/workstream links and applicable original evidence. Identify missing, duplicate, stale or conflicting guidance; distinguish structural findings from questions of meaning. Preserve stable IDs, locations, history, sources, rationale and exceptions; flag unresolved meaning or authority. Maintain integrity of affected records and correct unambiguous issues within existing authority as ordinary work. Identify opportunities to compress, consolidate, reorganize or otherwise materially change existing substantive project information; recommend changes with rationale, preservation of meaning and evidence, and unresolved questions. Obtain confirmation from the person authorized to approve the change before applying it, unless that specific scope has already been approved. Preserve existing information until then. Record non-blocking findings with current work in existing records and surface them together at a natural stopping point or when maintenance is requested. Do not interrupt unrelated work or delay safe checkpoints. Raise issues promptly when they materially affect the correctness or authority of current work, and continue independent work. Run validate when available and appropriate; use the optional local audit in COLLABORATION.md when available and reviewed. Check equivalent definitions, scope and exceptions across established locations; never merge on a matching title. Check external references against readable originals and disclose unverified references. Record actual results and limitations.

## Dedicated maintenance — record-level work plan

For a dedicated record-level maintenance review with applicable topical records, retrieve exact relevant
project Markdown through the existing authorized storage route. Materialize the
actual retrieved bytes and verify starting source identities. Do not recreate
source text in the model. Retrieve the authoritative decision and requirement
registers and subject files, affected current navigation and prose and relevant
evidence. No approval or new storage capability is created by this helper.

Use only the actual verified installed skill root and its manifest-listed helper. The helper is optional for projects without the applicable topical register structure or when exact source transfer, local Python, or a protected storage path is unavailable. Use the ordinary scoped maintenance procedure in those cases and disclose the limitation; do not fabricate a compatible register or interrupt routine checkpointing.

Run the bundled `scripts/maintenance_inventory.py inspect --before BEFORE
--revision SNAPSHOT_REVISION --query "actual review topic" --inventory INDEX.json`.
SNAPSHOT_REVISION is the verified storage-specific starting revision or snapshot fingerprint, not necessarily a Git commit. This produces a compact record-level inventory (format 3) and prints structural
findings and a candidate shortlist; it does not reproduce full record contents.
Candidate term overlap or history signals are suggestions, not semantic findings.
Use more focused query terms if useful; assess the relevant original records
(`select --before BEFORE --ids ID ID ...`), relevant untagged prose, later authority
and historical evidence. No forced line-by-line disposition or reading the entire
JSON. Determine actual review scope and exclusions, distinguish structural
correction and semantic decisions. Keep the original authority until an
authorized scoped substantive change is supplied. Record ambiguity as deferred.

For material maintenance changes, apply the shared checkpoint procedure when determining the complete save scope. Include the applicable STATE.md checkpoint, confirmed participant link and affected project navigation in the maintenance plan before finalizing the save inventory.

Where approval is required, present the maintenance and associated checkpoint changes together. Do not request separate approval for routine checkpointing already within authorized scope.

Preserve read-only restrictions and explicit save limitations. Verify actual persistence before reporting completion.

Prepare a plan JSON with `revision`, `inventory_sha256` (inspect output),
`scope` (actual source/record or prose scope and reasons), `deferrals` (list),
and `operations` (list). Each operation includes a nonempty `reason` and
`authority` identifying actual governing evidence or owner instruction. The
helper does not approve anything. Use actual Markdown text as needed, not whole
document copies. Choose stable IDs and human-readable topical subject paths
based on existing organization. Existing records stay in their current location.
Supported operations:
- `add`: id, path (existing or new topical Decisions/ or Requirements/ Markdown),
  title, status, body, summary. Generates detail heading and register row/link.
- `amend`: id, note; optional summary, optional status and mandatory prior_status
  if changing status. Appends lineage/applicability note, synchronizes row and
  preserves former recorded status. No inferred supersession.
- `supersede`: id (predecessor), successor (already recorded as approved), scope,
  partial (boolean), retained_scope (required for partial), summary (the
  predecessor's updated register wording). Mechanically writes exact reciprocal
  links and scope; partial keeps predecessor status. Full only if explicitly
  authorized and all still-active meaning preserved.
- `replace`: path to affected non-topical Markdown, unique exact old and new
  snippet (not bindings); use to update current narrative/checkpoint/participant
  and relevant stale references without recreating documents.
- `create_note`: path to a new non-topical Markdown note, body. Existing
  project documentation conventions and checkpoint authority govern.

Run `apply --before BEFORE --inventory INDEX.json --plan PLAN.json --after AFTER`
using an empty separate prepared directory. Apply acts only on explicit requested
operations, requires exact unchanged source byte hashes, and refuses duplicate
or missing IDs/rows, new inconsistencies or ambiguous exact replacements. Inspect
actual changed Markdown and assess original operative meaning. If a plan is
incomplete, correct it and regenerate the prepared copy, preserving actual
attempt evidence; do not hand-edit prepared files outside the plan. Run
`verify --before BEFORE --inventory INDEX.json --plan PLAN.json --after AFTER
--output AFTER/Evidence/maintenance-inventory.json` for the standard layout, or `--output AFTER/evidence/maintenance-inventory.json` for the existing lowercase legacy location. Materialize the actual verified evidence directory in BEFORE even if empty (for Git, include its exact tracked .gitkeep if present). If both case variants exist, reconcile instead of guessing; if neither exists for an older layout, retain the legacy lowercase convention. The helper binds the selected evidence path to the inventory and independently replays
the plan and checks exact prepared bytes, source identity, preservation of
existing IDs and record/register consistency. PASS is mechanical, not semantic
completeness or persistence. It produces compact evidence of actions, hashes,
scope/deferrals and changed files (not duplicate whole record text). It also
includes the exact save paths, including the fixed evidence path. Preserve
the local index and plan for evidence. Run `save-inventory --before BEFORE
--inventory INDEX.json --plan PLAN.json --after AFTER` to replay and emit the
exact save set with starting revision, path, prior and prepared content
fingerprints and byte lengths, including the evidence file's computed hash.
Use the existing storage adapter to consume that set directly when supported:
one protected save of exactly those final paths with their verified bytes (use the shared temporary pending-save marker when group writes are non-atomic), no model
reselection, renaming, extra file or omitted path. Reconfirm the starting
revision and affected prior versions and independently compare the resulting
changed paths and saved bytes to the emitted set. On divergence stop affected
writes or report the actual mismatch; do not rename evidence to preserve a
previous revision, which remains in provider history. If the platform cannot
consume the set directly, pass exact entries to supported storage tools and
verify the observed result against the set; disclose the limitation.
Verify actual remote saved bytes and authority. If unavailable or interrupted,
preserve pending work and report the limitation. Never treat candidate matching
or a helper PASS as proof of semantic correctness. Do not delay unrelated safe
work, alter permission, storage procedures, ordinary maintenance or approval
boundaries.

## Optimize retrieval when warranted

Optimize record navigation and retrieval when growth, repeated work or observed difficulty warrants it. Preserve useful information; do not split or move records solely for size, omit evidence to satisfy a target, or make unrelated maintenance findings a prerequisite to saving meaningful work.

## Delegate pending saves and identity repair

For unresolved pending changes or inconsistent participant links, use the applicable checkpoint or recovery procedure; do not independently recreate its storage or identity mechanics. Check affected records in ordinary work; use maintenance to find missed or broader issues, not as a mandatory full audit before each save.

## Reassess capability on evidence

Reassess material project capability assumptions when relevant evidence, recurring failures, a changed dependency or a supported alternative warrants it. For a material proposed change, use applicable official guidance, authorized validation and evidence; preserve known-good methods and approval boundaries. Use the applicable validation/promotion procedure for new or changed reusable skills. Framework release, adapter acceptance and scheduled framework dependency review belong to framework development, not ordinary consumer operation. Consult relevant OPERATING.md sections at the adopted pin when detail is needed.
