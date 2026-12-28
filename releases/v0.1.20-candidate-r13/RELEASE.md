# v0.1.20-candidate-r13 — Claude-only owner-test candidate

**Candidate only; not stable.** Product source: `7705d2e1a305e536b8fb416e47ee22d2bf4886b7`. Project format 1 remains supported. ChatGPT/Codex remains at R11.

## Change since R12

Claude release identity discovery now explicitly uses an already permitted, read-only, exact GitHub repository search if direct repository metadata retrieval is unavailable. The result must be unique and match the independently approved full name, URL and numeric ID. Mismatch, ambiguity, missing authority or unavailable identity still holds affected work. Do not request additional permissions to read the public release record. The independent release record, immutable revision and all installed-package integrity checks remain required.

No change to shared onboarding, saving, checkpoint, maintenance, storage adapters, project format, or native Code settings behavior.

## Evidence and limitations

R12 ordinary Claude Projects and Code A/B initialization, automatic draft saves and fresh project switching passed. During R12 Code resume the direct GitHub repository metadata route did not return the numeric release repository ID. A subsequent read-only diagnostic in Code A returned the exact approved public repository ID 1511683585 through GitHub search with existing access. This establishes a viable alternative lookup, not automatic fallback behavior in R13. R13 live resume validation is pending.

## Installation

- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r13.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r13.json)

Update the existing Claude plugin in place through its upload-new-version control, or sync the managed marketplace source. Claude marketplace points to R13; ChatGPT/Codex remains on R11. [Plugin mapping](PLUGIN-RECORDS.json).
