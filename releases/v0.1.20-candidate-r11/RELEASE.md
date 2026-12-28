# v0.1.20-candidate-r11 — owner-test plugin candidate

**Candidate only; not stable.** Product source: `49ef57bc791323c2bd2fadbacbfe042f970dfbcc`. Project format 1 remains supported. Previous distributions and adopted runtimes remain unchanged.

## Changes since R10

- Shared conversational onboarding uses the user's preferred name only when reliably available from the AI platform or explicitly provided by the user. Otherwise ask what name to record. Do not substitute a storage provider username, email address, or generic role; confirm role separately through conversation.
- Both plugins use the same corrected setup procedure. R10's automatic routine progress and checkpoint saving authority, owner approval boundaries, checkpoint triggers, maintenance approval, protected save/readback, storage adapters, skill names, plugin descriptions and compatibility policy are unchanged. Existing project bindings and saving authority are not modified.

## Evidence and limitations

Both R10 plugins were updated in place. In a fresh isolated Claude Project (project-only memory, global account memory unchanged, Auto mode), the ordinary initialization prompt invoked the skill and Claude reported R10 verification, recommended native Git, and asked for an empty repository. On the owner-approved response supplying the existing empty fixture, ownership and workforce-plan goal, Claude reported native Git read access, proposed a useful first step and explicitly proposed automatic routine progress and checkpoints as part of setup approval. It asked for the owner name but offered the GitHub username as a default. No R10 initialization approval or project write followed. The owner confirmed the onboarding presentation was acceptable; only the name fallback requires correction. Platform account display names are not guaranteed to reach every model/session; do not infer identity from a connector account.

R11 package integrity and release mapping are verified. Behavior is not yet live-validated; repeat fresh initialization with ordinary prompts under owner-approved gates, then verify routine saving and recovery. No stable promotion.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r11.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r11.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r11.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r11.json)

Use the existing plugin's upload-new-version update flow; see [installation and upgrade guidance](../../README.md#install-or-update-the-chatgptcodex-plugin). Managed marketplace installations use source sync. Both candidate marketplaces point to R11. See [plugin mapping](PLUGIN-RECORDS.json) for package and verification identities.
