# Returning to shared work

One project, several discussions. The initial four records use two on-demand register patterns. Follow [Registers and subjects](OPERATING.md#registers-and-subjects) for new projects. New standard layouts use Initiatives/ and Artifacts/ with exact casing. The example below retains existing legacy links to illustrate compatibility; preserve those paths in established projects. At the first authorized checkpoint with confirmed identity and real work, link one PARTICIPANTS.md in root STATE.md. This applies even to a single person. Add rows as people start work. Never move the file or create per-person folders. Until then, use shared state without inventing a participant. Everyone with project access may see it. Use confirmed identifiers and brief labels. Keep personal or sensitive details out.

## Follow a discussion

1. Use the participant's confirmed ID and the one row marked **last**. Follow the link. For an explicit switch follow the requested workstream without changing saved focus. Read newer entries for the same thread back to the linked checkpoint. Project-level threads link straight to root STATE.md. Use the actual current task if one was given.
2. Check what changed in the working version, supporting evidence and applicable rules. Compare exact versions. Preserve the original open question unless newer work settled it. A missing comparison, broken chain or pending save needs reconciliation before dependent work. Do not silently use the latest editor's task.
3. Continue with the question and any relevant change. If the work is complete, say so. No menu, special command or automatic save. A new person gets the objective and current shared work. Ask for identity only when necessary.

## Example records

These synthetic snippets show one optional local convention. Preserve existing names and links. Identifiers are stable within their parent. A checkpoint is located by its state path and anchor. Use short unique IDs, descriptive link labels and subject-based folders.

In root STATE.md put the project and initiative links above the checkpoints.

```md
Project: P001
[Participants](PARTICIPANTS.md)
- I002 [Assessment](initiatives/assessment/STATE.md)
```

In PARTICIPANTS.md use one row per active thread. Only one last row per participant. The same person can have other rows. Use the project ID in Scope for project-level work.

```md
Project: P001

| ID | Name | Focus | Scope | Thread | Checkpoint |
| --- | --- | --- | --- | --- | --- |
| U001 | Alex | last | I002 | scoring | [Scoring](initiatives/assessment/STATE.md#cp038) |
| U002 | Sam | last | I002 | scoring | [Scoring](initiatives/assessment/STATE.md#cp047) |
```

In initiatives/assessment/STATE.md keep current guidance first. Each new checkpoint names the prior one for that thread. Omit Previous for the first. Use open, complete or superseded. Record the outcome and successor when closed. Keep headings and history in place.

```md
## CP047
Thread: scoring
Previous: CP038
Status: open
Artifact: [A008@4](../../artifacts/four.md)
Next: Confirm the exception before scoring.
See [availability](../../REQUIREMENTS.md#r1-availability) and [decision](../../DECISIONS.md#d1-weight).
The new draft includes the pilot provisionally. The owner has not ruled on it.

## CP038
Thread: scoring
Status: open
Artifact: [A008@3](../../artifacts/three.md)
Question: Does a pilot count for availability?
Next: Score revision 3.
Compare both weightings. Trial treatment remains open under R1.
```

In PROJECT.md keep the current working reference on its own line, e.g. `Working: [A008@4](artifacts/four.md)`. Identify the last approval and permitted use separately. Record each affected artifact on its own line in the checkpoint. Preserve evidence and the original approved bytes. In this example Alex returns to “Revision 4 includes the pilot provisionally. Should it count toward availability?” Any decision still requires the appropriate authority.

## Save and recover

Follow checkpoint at the same pin. Append new history by inserting a fresh block above the previous one. Use one conditional commit where possible. With separate saves, first put a **Pending save:** line in root STATE.md with affected paths, versions, intended changes and a durable recovery reference. Verify that marker. Save and verify the working records, then change just the returning participant's row and focus. Verify every result before removing the marker conditionally and reading back the final state. If a save stops, reopen the affected originals, compare expected and observed versions and content, preserve others' changes and reconcile before completing the batch. Never infer group success from a single write. Use a single coordinated writer without proven conflict protection.

## Optional local review

Use only a reviewed copy of scripts/resume.py at the approved procedure pin, in a trusted snapshot. The helper uses Python 3.9+ and the standard library. It does not write, use the network, authenticate a user or grant access. The assistant or adapter supplies the confirmed ID. Ordinary participants need no command.

- `python scripts/resume.py ROOT --confirmed U001` previews the linked and current records, intervening work and version changes. Add both --scope and --thread to preview another registered workstream for that person. A review list highlights direct topical links omitted from Governs. Always check relevant register subjects for unlinked rules. Reopen the actual evidence before acting. No ID with a linked register means clarification. An unknown ID gets orientation.
- `python scripts/resume.py ROOT --audit` checks all listed links and flags duplicate IDs or matching subjects in root and indexed initiative registers with level-two headings such as `## R1 Availability` and `## D1 Weight`. Review paraphrases, nested or external definitions and scope by hand. Never merge on title alone.
- `reconcile(plan, readback)` classifies each planned record from starting version, original and intended content versus observed version and content. It checks persistence only. Unknown, pending or conflicting results require review. It neither performs nor authorizes retries.

The helper recognizes the illustrated syntax, local relative paths and CP headings only. It checks the linked revision and presence of local artifact files, without certifying their content, access on another platform, semantic equivalence, approvals or atomicity. For existing formats, external records or unavailable tools follow the links manually and disclose which checks were unavailable. Never migrate just to run the helper.
