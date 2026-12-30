# v0.1.20-candidate-r19 — prefer native Git in Codex

**Candidate only; not stable.** Product source: `ff9b7b7fc7807088f1ffe43948e9fe91a4144922`. Project format 1 remains supported.

## Changes

- Codex tasks with an authorized GitHub project prefer authorized native Git for initialization, recovery, checkpointing and maintenance, unless the owner selected a different method. Establish actual native access for the exact repository and operation before using the authorized connector fallback.
- Preserve the existing independent startup release verification, exact project binding, read-only discovery, scope and permission checks, protected saves, readback and stale-checkout safeguards. Do not bypass denials, expand access, disable the connector or require special prompts.
- Ordinary ChatGPT Projects, Claude, shared storage/lifecycle procedures, Microsoft 365 and the maintenance helper have no behavioral change. Both plugins contain 22 manifest-listed operating files.

## Evidence and limitations

R18 targeted fresh-resume regression was accepted across Codex, ChatGPT Projects and Claude Code. R19 passed the full automated historical/current CI workflow, including the new Codex-specific preference assertion; both private CI builds matched independently verified packages byte-for-byte. Nine historical R6-specific tests in the frozen R7 control were expected skips. Native Git preference in actual R19 Codex initialization, ordinary resume, checkpoint and maintenance remains pending live acceptance. No claim of model compliance from automated contract assertions alone, no stable promotion or project migration.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r19.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r19.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r19.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r19.json)

Update the existing plugin in place; both marketplaces point to R19. [Plugin mapping](PLUGIN-RECORDS.json).
