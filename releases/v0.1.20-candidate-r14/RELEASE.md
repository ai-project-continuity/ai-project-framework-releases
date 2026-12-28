# v0.1.20-candidate-r14 — ChatGPT/Codex and Claude owner-test candidate

**Candidate only; not stable.** Product source: `e0f59dfb6a2bcffd8c72823f69ee676bf362fa0c`. Project format 1 remains supported; no predecessor migration is declared.

## Changes

- Clarify that the verified project owner's actual standing approval for routine saving remains effective across sessions, applies to confirmed authorized participants within the documented scope when approved, and does not itself grant decision-making or administrative authority.
- Record the actual permission and restrictions in PROJECT.md, the general interpretation rule in AGENTS.md, and the approved scope in persistent project settings where applicable. Obtain ordinary explicit approval at setup; do not require a second approval or an additional step. Do not infer authorization from a template, participant identity or provider access.
- Use verified existing standing approval for routine protected checkpointing when the platform permits it. The session-assigned working branch does not by itself change the authorized destination. Do not silently switch branches; hold if actual authorization is inadequate or changed, or platform consent or restrictions require it. Do not automatically rewrite existing project records/settings just because a compatible release changed.

No changes to storage adapters, project/participant schema, routine save mechanics, conflict protection, readback, release identity or integrity verification. R12 Claude Code native configuration and R13 Claude release-ID lookup remain unchanged.

## Evidence and limitations

In R13 Claude Code's ordinary fresh recovery succeeded and public release identity was confirmed, but it proposed the session working branch instead of the explicitly authorized main. The subsequent read-only diagnostic showed a session instruction requiring explicit permission, not a demonstrated provider write denial. Both Claude and ChatGPT agreed in separate hypothetical interpretation discussions that verified standing approval can satisfy a generic explicit-permission requirement and can cover authorized collaborators, subject to actual platform requirements, approved scope and existing conflict protection. This does not demonstrate R14 live saving behavior or collaborator access. No live R14 testing, installation or stable promotion has occurred.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r14.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r14.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r14.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r14.json)

Update existing plugins in place through the platform's upload-new-version control or sync a managed marketplace source. Both marketplaces point to R14. Verify the installed release in a fresh conversation when live testing is separately authorized. [Plugin mapping](PLUGIN-RECORDS.json).
