# v0.1.20-candidate-r5 — owner-test plugin candidate

**Candidate only; not stable.** R5 supersedes R4 for new candidate testing. Earlier release records, project format and pinned runtimes remain unchanged. Product source: `60ada8622317467a5132290aa61280aa83a88c24`.

## Changes since R4

- Codex: use the verified host-selected repository and exact intended branch before asking for storage; ask only when unresolved. Selected location is not write authority.
- Codex: use verified native repository instructions and binding when independently approved authority is established; avoid redundant ChatGPT Project settings. Keep existing ChatGPT settings behavior and fail-closed binding checks.
- ChatGPT/Codex cloud: prepare the manifest-listed maintenance helper directly from the actual installed skill resource, with independently approved bytes and hash verified before and after writing a private temporary file. Use the existing maintenance workflow only when appropriate. No startup script execution or GitHub substitute. Filesystem verification and Claude operating logic remain unchanged.
- Both plugin listings use the shared revised user-facing description; OpenAI also exposes the short description. Website, publisher, category and display name remain aligned. Both exact verifiers and records refer to R5.

## Installation

- ChatGPT/Codex: `ai-framework-chatgpt-plugin-v0.1.20-candidate-r5.zip` or `plugins/chatgpt/`.
- Claude: `ai-framework-claude-plugin-v0.1.20-candidate-r5.zip` or `plugins/claude/`.

Disconnect/remove older test plugin installations as appropriate to avoid ambiguous selection, and install only the intended candidate. Explicitly invoke the bundled skill. The separate skill archive and independent record establish package integrity; no separate skill installation is required.

## Evidence and limits

The owner reported that R4 verification matched 22 installed files (21 manifest-listed operating files plus manifest), initialization and branch-specific read-only recovery succeeded, and the actual cloud-installed Python helper could be retrieved and transferred through stdin into an isolated temporary file. Its 19,627 bytes and SHA-256 matched the published record, and Python --help exited 0. No full maintenance workflow was established. R5 package integrity checked both platform archives, wrapper/skill equivalence, exact release identities, and all 21 listed files each, including unchanged shared operating procedures and helper. R5 live behavior, native branch recognition, fresh-session native configuration, and end-to-end maintenance require owner-led validation. No stable promotion or runtime adoption.
