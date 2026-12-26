# v0.1.20-candidate-r3 — owner-test plugin candidate

**Candidate only; not stable.** This replaces R2 for new candidate testing, not for pinned installations. R2 and prior releases remain available unchanged. Both plugins bundle the original format-1 framework procedures and storage adapters from immutable product source `ffb191b687024eea129473ffcf75ca2ce38fee01`. Each platform retains a version-specific canonical skill ZIP and release JSON for verification, not a requirement to install a second standalone skill.

## Installation

- ChatGPT/Codex: `ai-framework-chatgpt-plugin-v0.1.20-candidate-r3.zip` or `plugins/chatgpt/`.
- Claude: `ai-framework-claude-plugin-v0.1.20-candidate-r3.zip` or `plugins/claude/`.

The repository root platform marketplace manifests point to R3. Install the platform matching your session, explicitly select the bundled skill, then invoke it in the intended project. Do not install both R2 and R3 into the same skill identity.

## Verification change

The ChatGPT entry now selects the actual invoked installation access method from the platform's installation metadata, preserving the existing filesystem verifier where a real installed root is supplied. For cloud-only installations it defines a distinct resource-verification route that retrieves the actual invoked cloud resources, transfers the returned UTF-8 text programmatically into bounded deterministic SHA-256 checks and verifies the independent commit-pinned record, manifest and all listed operating files. It must HOLD on missing capability, ambiguous invocation or mismatched bytes. The Claude filesystem verification logic is retained. Both methods reference this candidate's exact version-specific trusted record. The independent `PLUGIN-RECORDS.json` maps each plugin wrapper to its canonical skill record and hashes.

## Scope

The release package integrity has been checked; live cloud verification and initialization are deliberately left for the owner to validate. Bundled Python helper execution in a selected Codex Cloud VM remains a separate unresolved gate. Do not interpret publication as verified cloud support or stable promotion. No change to format-1 compatibility or existing pinned runtime.
