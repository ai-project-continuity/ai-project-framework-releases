# v0.1.20-candidate-r2 — plugin candidate

This is a public **candidate**, not a stable release. The ChatGPT/Codex and Claude plugins bundle the unchanged, independently verified R2 skills from source `486b5dccf72462ed5c246bfa35db3432512b2dd9`. Each skill retains its original integrity manifest and all 21 operating files. The existing standalone skill ZIPs and canonical release JSON files are included unchanged for release verification, not as a requirement to install an additional standalone skill.

## Installation sources

- ChatGPT/Codex: `plugins/chatgpt/` or `ai-framework-chatgpt-plugin-v0.1.20-candidate-r2.zip`.
- Claude: `plugins/claude/` or `ai-framework-claude-plugin-v0.1.20-candidate-r2.zip`.

The repository root contains separate platform marketplace manifests. Candidate availability does not constitute stable acceptance, automatic installation, or workspace approval.

## Verification

The installed skills retain their exact version-specific release record paths and the original records' source, harness, storage, manifest and project-format identities. `PLUGIN-RECORDS.json` independently maps each plugin archive and source directory to its original skill release record and SHA-256, exact skill manifest, and plugin archive SHA-256. Archive verification establishes package identity; installed verification must still check every listed operating file in the actual installed skill root using the existing entry procedure. Do not replace that with the plugin archive checksum or claim verification without executor access.

## Scope and limitations

Format 1 compatible projects only. The published candidate does not migrate legacy exact bindings or supersede explicitly pinned runtimes. Codex Cloud native script delivery into a named virtual environment is unresolved; this publication does not certify execution or initialization there. No stable promotion is implied.
