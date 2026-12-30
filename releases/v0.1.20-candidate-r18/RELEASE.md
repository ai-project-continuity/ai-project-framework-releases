# v0.1.20-candidate-r18 — explicit ChatGPT/Codex startup verification gate

**Candidate only; not stable.** Product source: `2ba7af01ca9905dc67fa23be0e4a2b370719341d`. Project format 1 remains supported.

## Changes

- The ChatGPT/Codex skill starts with an explicit installed-release verification gate. Read-only project selection and binding discovery remain allowed, but substantive recovery and lifecycle work require an actual verification PASS and applicable authority/compatibility checks. A matching repository revision or historical checkpoint is not verification; report the actual blocker rather than answering from records if a required check is unavailable.
- Existing filesystem and cloud-resource verification mechanisms, shared lifecycle, checkpointing, collaboration, storage and project settings procedures remain unchanged.
- The Claude package is rebuilt for the same candidate version and source; Claude's platform instructions and shared procedures have no behavioral changes. Both packages contain 22 manifest-listed operating files.

## Evidence and limitations

R17 Claude Project setup and ChatGPT cross-platform collaborator onboarding, exact settings delivery, authorized routine save and neutral fresh-session recovery passed. R17 Codex recovered the correct project, but a diagnostic confirmed that it skipped required release verification despite access to the cloud skill. There was no observed verifier failure. R18 improves instruction sequencing; the normal fresh-conversation Codex and ChatGPT Project regressions and remaining Claude Code resume check are pending. No claim that wording alone guarantees compliance, no stable promotion, no migration or reinitialization.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r18.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r18.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r18.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r18.json)

Update the existing plugin in place; both marketplaces point to R18. [Plugin mapping](PLUGIN-RECORDS.json).
