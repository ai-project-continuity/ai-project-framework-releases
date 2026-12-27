# v0.1.20-candidate-r6 — Claude-only candidate

**Candidate only; not stable.** R6 supersedes R5 for Claude candidate testing only. ChatGPT/Codex remains on R5. Earlier distributions, project format, common storage and lifecycle procedures, helper, and pinned runtimes remain unchanged. Product source: `d3f8ded6a4c9068a34995d5411e9d8865862ff7f`.

## Changes since R5

- Claude: before falling back to the GitHub connector, check and request the provider's native session-level repository grant when supported and within existing authorization. Verify actual native access; use read access for startup/recovery and separately authorized write access only for saves. Honor an explicit method preference, provider consent and denials; do not expand permissions or bypass a denial.
- R6 updates the exact Claude package version, source and independent verification record. The common runtime and the maintenance helper are unchanged.

## Installation

Install [the Claude plugin ZIP](ai-framework-claude-plugin-v0.1.20-candidate-r6.zip) or the Claude plugin folder. Replace the older candidate rather than keeping a duplicate. The [matching verification record](ai-framework-claude-v0.1.20-candidate-r6.json) and [plugin mapping](PLUGIN-RECORDS.json) identify the exact installed bytes. The Claude marketplace points to R6; the ChatGPT/Codex marketplace remains on R5.

## Evidence and limits

R5's actual Claude plugin verified all 21 operating files and recovered an existing project through the GitHub connector after a native authentication probe failed. Earlier native Git evaluations established that Claude could request a session-level grant after the owner's scoped GitHub account/App setup. R6 makes that request explicit without changing authority. R6 package verification confirms all 21 operating files and plugin/skill archive equivalence, with 19 operating files unchanged from R5. Live R6 native registration/recovery remains pending owner-approved validation using the ordinary prompt `Initialize AI Project Framework`. No stable promotion, adoption or new project writes.
