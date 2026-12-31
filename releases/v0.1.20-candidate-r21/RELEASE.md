# v0.1.20-candidate-r21 — maintenance record discovery

**Candidate for testing.** Product source `2726a1c28fe6143f382be44677b2be2e92acd44c`. Both plugins continue to support project format 1.

## Changes

- The shared maintenance helper recognizes the same decision and requirement IDs as the format-1 record validator, including D01, D001, R02 and R15-03. Existing IDs, anchors and history stay intact.
- Maintenance reads both plain and bold Status labels. Newly generated records keep the standard plain label. Ambiguous statuses require review.
- Inspection reports record counts by type and flags unreadable record headings and register entries so a skipped entry cannot silently count as a successful review. A malformed adjacent section cannot supply another record’s status.
- No changes to project setup, saving permissions, storage adapters or checkpoint policy. Existing compatible projects need no migration.

## Verification and limits

The full automated workflow passed, including the historical controls and ten new record tests. Independent packaging matched all eight CI assets. Both plugins passed all 22 operating-file checks. The R20 omission was reproduced on an unchanged project copy, then the corrected helper recovered the short ID and agreed status. Both packaged helpers completed inspect, select, apply, verify and save-inventory on isolated copies, including a historical sample of 57 decisions and 17 requirements. Targeted live acceptance is pending. This candidate does not promote a stable release.

## Installation

- [ChatGPT/Codex plugin ZIP](ai-framework-chatgpt-plugin-v0.1.20-candidate-r21.zip) · [Verification record](ai-framework-chatgpt-v0.1.20-candidate-r21.json)
- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r21.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r21.json)

Update the existing plugin in place; both marketplaces point to R21. [Plugin mapping](PLUGIN-RECORDS.json). Check the actual installed version in the selected Codex session before acceptance; a workspace listing may update before a cached executor installation.
