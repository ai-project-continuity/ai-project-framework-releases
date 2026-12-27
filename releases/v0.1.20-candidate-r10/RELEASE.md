# v0.1.20-candidate-r10 — owner-test plugin candidate

**Candidate only; not stable.** Product source: `43d6884961176a956a1baf3fc83726f82762c973`. Project format 1 remains supported. Previous distributions and adopted runtimes remain unchanged.

## Changes since R9

- Shared conversational onboarding proposes the authenticated user's available display name as their participant name; confirm the user's role through conversation and ask for the name only if it is unavailable or ambiguous. Account identity or repository access alone does not confer authority.
- Explain automatic routine progress saves and checkpoints within the approved scope, establish that ongoing authority in the same ordinary approval as initialization, honor owner restrictions, and reflect the actual approved authority in persistent instructions.
- Both plugins use the same corrected setup procedure. Checkpoint triggers, maintenance approval, protected save/readback, storage adapters, installed skill names, plugin description and compatibility policy are unchanged. Existing project bindings and saving authority are not modified.

## Evidence and limitations

R9 Codex user-led project A/B switching and natural-prompt recovery were observed without an additional refresh or explicit skill invocation reported during the return to A. R9 Claude verified the installed package, recommended native Git and initialized the dedicated repository on main; 12 files matched a fresh clone. The MCP access failure was traced to the existing token's repository scope and a subsequent read-only MCP check passed after authorized correction. The Claude initialization exposed two onboarding gaps: generic "Project owner" label instead of the user's name and approval required for every save. The R8 conversational onboarding paragraph is the only shared behavior changed here. Account display-name availability to the model is platform-dependent.

R10 package integrity and release mapping are verified; no R10 live acceptance or installation has been performed. Fresh initialization and routine checkpoint behavior remain to be validated under separately approved test gates. No stable promotion.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r10.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r10.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r10.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r10.json)

Use the existing plugin's upload-new-version update flow; see [installation and upgrade guidance](../../README.md#install-or-update-the-chatgptcodex-plugin). Managed marketplace installations use source sync. Both candidate marketplaces point to R10. See [plugin mapping](PLUGIN-RECORDS.json) for package and verification identities.
