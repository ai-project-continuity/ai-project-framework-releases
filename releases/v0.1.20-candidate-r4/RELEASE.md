# v0.1.20-candidate-r4 — owner-test plugin candidate

**Candidate only; not stable.** R4 supersedes R3 for new candidate testing; prior releases and pinned installations remain unchanged. Product source: `b2610954da9e8ba05b8f62f744582817037dfcc1`.

## Changes since R3

- Shared listing metadata generated at packaging time, with the public release repository as homepage/repository, the display name AI Project Framework and publisher Nathan Lourido.
- ChatGPT/Codex: listing website and Productivity category in the OpenAI interface extension of the portable manifest.
- Claude: homepage, repository and publisher in the Claude manifest; Productivity category in its marketplace entry.
- Both plugin wrappers, marketplace entries, skill manifests, startup verifier version assertions and independent release records aligned to R4. Only the version/source references change in the operating skill; all 19 other operating files are byte-identical to R3.

## Installation

- ChatGPT/Codex: `ai-framework-chatgpt-plugin-v0.1.20-candidate-r4.zip` or `plugins/chatgpt/`.
- Claude: `ai-framework-claude-plugin-v0.1.20-candidate-r4.zip` or `plugins/claude/`.

Use the corresponding plugin, replacing the prior candidate, then explicitly invoke the bundled skill. The separate skill ZIP and independent record are retained for integrity verification; they do not require another skill installation.

## Verification and scope

Each packaged skill has 21 manifest-listed operating files. The same filesystem and cloud-resource verification logic introduced in R3 retains its fail-closed behavior, with R4-specific independent records. `PLUGIN-RECORDS.json` maps each plugin ZIP to the canonical skill release record and hashes. Installation, display of listing metadata on each platform, live cloud initialization and bundled Python script execution are for owner-led validation, not established by package integrity checks. No stable promotion or runtime adoption. 
