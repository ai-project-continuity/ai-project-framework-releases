# v0.1.20-candidate-r8 — owner-test plugin candidate

**Candidate only; not stable.** Product source: `22eae9ea9419571bece735555d515ee795c8d3c4`. Previous distributions and adopted runtimes remain unchanged. Format 1 remains supported.

## Changes since R7

- Codex selected-repository discovery: when an explicit verified branch or approved binding is available, honor it; otherwise resolve the provider-reported default branch of the selected repository, including populated roots and stale local checkouts. Read the current remote revision, not stale local files. Use the resolved selection for native configuration and recovery without repeating empty-only default discovery.
- Empty roots use guided initialization; valid matching framework roots use ordinary resume; existing non-framework or partial records use reviewed setup; conflicting authority, unsupported binding or unverified remote access hold affected work. No startup writes or local resets, no inferred write authority or cross-repository scanning.
- Both platforms collect missing owner, project goal, first action and setup approval conversationally, reuse previously established facts, help refine the objective and recommend next steps, and accept ordinary natural-language approvals without a scripted form.
- Shared entry/setup handoff acknowledges platform-verified branch selection; Claude native Git and storage behavior, existing write protections, format, checkpoints, helper and plugin listing descriptions are unchanged. Verification records, manifests, wrappers and marketplace entries reference R8.

## Scenario review (instruction-level, not observed live behavior)

| Case | Intended behavior |
|---|---|
| Fresh repository, verified empty default | Initialize after ordinary owner/scope/write approval. |
| Fresh conversation, stale checkout, initialized remote default | Recover latest remote checkpoint without asking for branch or resetting checkout. |
| Current checkout, initialized remote default | Same recovery route, no startup writes. |
| Explicit branch or approved binding / verified upstream | Honor exact branch, never substitute default if verification fails. |
| Existing non-framework or partial root | Review without writes; do not overwrite. |
| Missing permission, unsupported binding, conflicting location or identity | Hold affected work and ask for the specific missing detail. |
| Repeated initialization on bound project | Resume rather than reinitialize. |
| Different selected repository | Read only its own project configuration; no cross-project discovery. |

R7 Project A initialization persisted CP01 on main, but a fresh conversation reported the older empty checkout and asked for a branch. R8 addresses that instruction conflict. R7's prior live maintenance results are retained. Candidate build and package byte verification do not prove live R8 recovery or conversational behavior. Owner-led initialization/resume, multi-project isolation and the revised onboarding behavior remain pending.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r8.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r8.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r8.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r8.json)

For ChatGPT/Codex, update the existing manually uploaded plugin in place using **Plugins → existing plugin → Edit (if needed) → Upload new version**. Reopen it and confirm R8. Do not delete and re-upload merely to upgrade; use the source update process for managed marketplace installations. See [official installation and upgrade guidance](../../README.md#install-or-update-the-chatgptcodex-plugin). Use the applicable Claude plugin update process for Claude; avoid duplicate installations. Both candidate marketplace manifests point to R8. See [plugin mapping](PLUGIN-RECORDS.json) for exact package and verification identities.
