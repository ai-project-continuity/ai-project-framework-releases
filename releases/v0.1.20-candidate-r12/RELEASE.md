# v0.1.20-candidate-r12 — Claude-only owner-test candidate

**Candidate only; not stable.** Product source: `461276a4472aa40e5c9e14231a3094cf05f9f926`. Project format 1 remains supported. ChatGPT/Codex remains at R11; prior published assets and adopted runtimes are unchanged.

## Change since R11

- Claude Code uses the independently verified selected repository's existing root AGENTS.md and .framework.json as its native project configuration when the required authority and binding are established. Do not ask for a duplicate settings block or redundant CLAUDE.md. Preserve the existing authority, release verification, storage, saving, recovery, and compaction protections.
- Ordinary Claude Projects retain their previous persistent project settings procedure. No change to shared onboarding, participant naming, routine saving authority, checkpoint or maintenance procedures, storage adapters, or project format.

## Evidence and limitations

R11 completed the ordinary isolated Claude Projects initialization, participant naming, automatic draft/checkpoint save, and fresh-session read-only recovery sequence. R11 Claude Code Project A also initialized and automatically saved its draft/checkpoint directly to main using native Git, without an additional save prompt, but suggested a duplicate CLAUDE.md settings block. The owner classified that as an onboarding soft failure. No settings block was installed for Code A; fresh Code recovery and A/B switching remain pending. R12 package integrity and Claude-only scope are verified; live R12 regression testing is pending. No stable promotion.

## Installation

- [Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r12.zip) · [Verification record](ai-framework-claude-v0.1.20-candidate-r12.json)

Update the existing Claude plugin in place through its upload-new-version control, or sync the managed marketplace source. The Claude candidate marketplace points to R12; the ChatGPT/Codex marketplace stays on R11. [Plugin mapping](PLUGIN-RECORDS.json).
