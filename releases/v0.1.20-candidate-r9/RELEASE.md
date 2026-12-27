# v0.1.20-candidate-r9 — owner-test plugin candidate

**Candidate only; not stable.** Product source: `8ad214d0b098f44538e4f9eee62f78ecdfdedd3a`. Project format 1 remains supported. Previous distributions and adopted runtimes remain unchanged.

## Changes since R8

- ChatGPT/Codex skill name: `ai-framework-chatgpt` → `ai-project-framework-initialize-resume`. Plugin display name and package identity remain AI Project Framework / `ai-project-framework`.
- Revised ChatGPT/Codex skill description: Initialize new projects, resume previous work, recover project context, checkpoint progress, and maintain project records. Use when the user asks to initialize a project, continue working, pick up where they left off, or determine what to do next. Recover project state from authorized storage, even when the local checkout is outdated.
- Skill directory, package builder, existing integrity-check references, version-specific release records, manifests and plugin mappings agree with the new identity. The existing release filenames retain their platform-based naming.
- Incorporates the previously approved in-place plugin updating instructions in the package README. No shared runtime, helper, storage, authority, checkpoint, compatibility-policy or Claude skill-name/description changes. Claude is rebuilt with R9 identity and version only; its behavior is unchanged.

## Owner test and limitations

R8 Project A initialization and explicitly invoked recovery succeeded. Ordinary fresh-conversation recovery was intermittent; a stale local checkout without AGENTS.md was observed, and a later natural request recovered correctly after an environment refresh. OpenAI documents implicit skill invocation, but the exact first-pass metadata used by Codex Cloud has not been verified. R9 targets skill discovery; a successful build does not prove automatic invocation or eliminate stale environments.

After updating the existing ChatGPT/Codex plugin in place, select the original Project A environment, open a fresh conversation without refreshing it, and ask **Where did we leave off?** Do not tag the skill, supply a branch or project link, change personalization, reinitialize, or refresh the environment before the test. A correct response should recover the saved CP01 objective and next decision from the selected repository, without writing. A correct answer alone is not proof of automatic skill invocation if the activity trace does not establish that R9 was used. Record actual observed behavior and limitations. Multi-project isolation remains pending.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r9.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r9.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r9.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r9.json)

For ChatGPT/Codex, update the existing manually uploaded plugin in place using **Plugins → existing plugin → Edit (if needed) → Upload new version**. Reopen it and confirm R9. Do not delete and re-upload merely to upgrade; use source sync for managed marketplace installations. See [installation and upgrade guidance](../../README.md#install-or-update-the-chatgptcodex-plugin). Both candidate marketplace manifests point to R9. See [plugin mapping](PLUGIN-RECORDS.json) for package and verification identities.
