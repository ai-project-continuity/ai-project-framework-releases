# v0.1.20-candidate-r16 — shared existing-project onboarding candidate

**Candidate only; not stable.** Product source: `5db01e3ab8bd97b812da033912571b04fcfa1a52`. Project format 1 remains supported.

## Change

- In shared setup, distinguish the recorded project owner from the requester during adoption of an existing project. If project-specific identity is unestablished, neutrally ask whether the requester is the owner, another registered participant or a new collaborator. Never suggest a mapping based solely on account names, repository/storage access or previous activity. Establish verified identity or confirmed mapping before applying existing authority.
- Reuse confirmed identity and valid approvals for ordinary configured recovery. Preserve existing role, saving authority, participant record and no-startup-write rules.

No changes to the underlying identity/authority model, storage adapters, project format, resume, checkpoint, or maintenance procedures. R15 ChatGPT-specific persistent configuration and first authorized checkpoint clarifications are retained.

## Evidence and limitations

R15 verified package integrity and discovered an existing project, but proposed the recorded owner as the expected identity instead of asking neutrally. The target's diagnostic attributed its proposal to matching account context and the existing adoption procedure's ambiguity; no participant assignment or write occurred. This is an observed onboarding regression relative to R14, not proof of a deterministic model cause. The shared procedure applies equally to both platforms. Live R16 acceptance remains pending.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r16.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r16.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r16.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r16.json)

Update each existing plugin in place; both marketplaces point to R16. [Plugin mapping](PLUGIN-RECORDS.json).
