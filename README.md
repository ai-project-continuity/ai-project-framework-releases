# AI Project Framework

An AI-neutral framework for preserving knowledge, maintaining continuity and advancing meaningful work across initiatives within a single project.

This is the official public distribution for approved installation packages, independently verifiable release records and consumer documentation. Private development and acceptance testing are separate; explicitly authorized public candidates are identified separately from stable releases.

## Version 0.1.20-candidate-r3 — current owner-test plugin candidate

**Candidate only; not stable.** R3 adds cloud-resource verification to the ChatGPT/Codex entry, selected by actual installation metadata. Filesystem verification remains available; Claude retains its filesystem verification. Both plugins reference their own exact R3 release records. No separate skill installation is required.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r3/ai-framework-chatgpt-plugin-v0.1.20-candidate-r3.zip) | [JSON](releases/v0.1.20-candidate-r3/ai-framework-chatgpt-v0.1.20-candidate-r3.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r3/ai-framework-claude-plugin-v0.1.20-candidate-r3.zip) | [JSON](releases/v0.1.20-candidate-r3/ai-framework-claude-v0.1.20-candidate-r3.json) |

[Candidate release scope and limitations](releases/v0.1.20-candidate-r3/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r3/PLUGIN-RECORDS.json)

The root platform marketplaces now point to R3. Live cloud verification and initialization are unvalidated and left to the owner; executable bundled script delivery remains a separate unresolved gate.

## Version 0.1.20-candidate-r2 — previous public plugin candidate

**Candidate only; not stable.** For ChatGPT/Codex and Claude, each plugin contains the original verified R2 skill. No second standalone skill installation is required. The original skill release records remain the installed verifier's canonical inputs.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r2/ai-framework-chatgpt-plugin-v0.1.20-candidate-r2.zip) | [JSON](releases/v0.1.20-candidate-r2/ai-framework-chatgpt-v0.1.20-candidate-r2.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r2/ai-framework-claude-plugin-v0.1.20-candidate-r2.zip) | [JSON](releases/v0.1.20-candidate-r2/ai-framework-claude-v0.1.20-candidate-r2.json) |

[Candidate release scope and limitations](releases/v0.1.20-candidate-r2/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r2/PLUGIN-RECORDS.json)

Codex Cloud delivery of executable bundled scripts into a separately selected virtual environment remains unresolved; publication does not certify cloud execution.

## Version 0.1.18 — historical release

Previously approved for new GitHub-backed projects in ChatGPT and Claude. The original packages and verification records are retained byte-for-byte for historical reference. Their installed verification logic identifies the former private distribution repository, so first-use automatic release discovery does not work against this replacement repository. **Do not use v0.1.18 for a new installation without an independently approved compatible verification record.** Do not bypass verification or silently change an existing project's binding. The next approved release will use this public repository identity.

| Platform | Original package | Original verification record |
|---|---|---|
| ChatGPT | [ZIP](releases/v0.1.18/ai-framework-chatgpt-v0.1.18.zip) | [JSON](releases/v0.1.18/ai-framework-chatgpt-v0.1.18.json) |
| Claude | [ZIP](releases/v0.1.18/ai-framework-claude-v0.1.18.zip) | [JSON](releases/v0.1.18/ai-framework-claude-v0.1.18.json) |

[Original release scope and limitations](releases/v0.1.18/RELEASE.md)

## How it works

The framework keeps project objectives, decisions, requirements, evidence and progress in the user's authorized project storage. It resumes from those records, preserves meaningful work, verifies saves and proposes discretionary consolidation for human approval. One shared lifecycle is used with platform and storage adaptations.

Install only an approved release with its matching external verification record; use the documented setup and recovery route for the selected platform and storage. Installation does not grant access to project data. No automatic upgrade, migration, simultaneous editing or universal connector availability is implied.
