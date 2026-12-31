# AI Project Framework

An AI-neutral framework for preserving knowledge, maintaining continuity and advancing meaningful work across initiatives within a single project.

This is the official public distribution for approved installation packages, independently verifiable release records and consumer documentation. Private development and acceptance testing are separate; explicitly authorized public candidates are identified separately from stable releases.

## Install or update the ChatGPT/Codex plugin

Use the platform-specific plugin ZIP from the approved release below. For first-time import, use the ZIP upload available in your permitted workspace. For an existing manually uploaded plugin, follow the in-place update route.

### Updating an existing ChatGPT/Codex plugin

For a manually uploaded plugin, update the existing listing in place, not by deleting and importing another copy.

1. On ChatGPT web, open **Plugins** and select the existing AI Project Framework plugin in the intended workspace.
2. Open its details (use **Edit** if needed to expose the upload control).
3. Select **Upload new version** and choose the approved ChatGPT/Codex plugin ZIP.
4. Reopen the plugin, confirm the intended version, and verify the installed release in a fresh conversation. For a compatible configured project, resume normally; a plugin update does not require creating or reinitializing a project.

The update option requires the appropriate creator, editor or workspace administrator permissions. If the plugin is managed from GitHub, use the marketplace's source-sync process instead. See OpenAI's [Plugins in ChatGPT — Update a manually uploaded plugin](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) and [GitHub marketplace import and sync](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github). Do not delete or duplicate a plugin just to upgrade it. If the update option is unavailable, check the workspace, permissions and source type before using a different route.

## Set up and configure a ChatGPT Project

For ChatGPT Projects, create a private (unshared) project and choose **Default memory** when creating it. If an existing unshared project uses project-only memory, open its project settings and select Default memory where that option is available. Keep account-level memory settings unchanged.

- **Project-only memory is not a supported configuration** for the framework in ChatGPT Projects. OpenAI documents restrictions on Work capabilities in that mode; the required installation-verification capabilities were unavailable in the tested project-only configuration.
- **Shared ChatGPT Projects are not supported.** Sharing a ChatGPT Project sets it to project-only memory. Shared ChatGPT Project support is outside the framework's scope.
- Collaboration does not require a shared ChatGPT Project. Participants can use their own private projects with the same authorized shared project storage (for example, a GitHub repository), subject to its access and saving permissions. The saved project records, not cross-project chat memory, remain the source of truth.
- Once the supported project configuration and approved plugin are in place, start a new conversation and ask “Initialize AI Project Framework.” Follow the normal storage and project setup prompts.

See OpenAI's [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) and [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes). This configuration requirement applies to ChatGPT Projects, not Codex environments or Claude Projects.

## Version 0.1.20-candidate-r21 — current ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate for testing.** R21 fixes maintenance discovery for short and historical record IDs. It reads plain and bold status labels and reports unrecognized records for review. Both plugins retain project format 1.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r21/ai-framework-chatgpt-plugin-v0.1.20-candidate-r21.zip) | [JSON](releases/v0.1.20-candidate-r21/ai-framework-chatgpt-v0.1.20-candidate-r21.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r21/ai-framework-claude-plugin-v0.1.20-candidate-r21.zip) | [JSON](releases/v0.1.20-candidate-r21/ai-framework-claude-v0.1.20-candidate-r21.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r21/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r21/PLUGIN-RECORDS.json)

Both marketplaces point to R21. Automated regression and package checks passed. Live acceptance is pending.

## Version 0.1.20-candidate-r20 — previous ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate only; not stable.** R20 clarifies current-requester coverage under standing saving authorization before the first affected project write. The Codex-specific gate is prominent in its startup instructions; both plugins include the shared checkpoint opening and corrected shared-attribution rule. Automatic saving within established authority remains unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r20/ai-framework-chatgpt-plugin-v0.1.20-candidate-r20.zip) | [JSON](releases/v0.1.20-candidate-r20/ai-framework-chatgpt-v0.1.20-candidate-r20.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r20/ai-framework-claude-plugin-v0.1.20-candidate-r20.zip) | [JSON](releases/v0.1.20-candidate-r20/ai-framework-claude-v0.1.20-candidate-r20.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r20/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r20/PLUGIN-RECORDS.json)

R21 supersedes R20 after live review revealed that the maintenance helper skipped a short decision ID. R20 remains available for historical verification.

## Version 0.1.20-candidate-r19 — previous ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate only; not stable.** R19 explicitly prefers authorized native Git for Codex GitHub project storage, with the already authorized connector as fallback. Ordinary ChatGPT Projects, Claude, shared storage, startup verification and format 1 remain unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r19/ai-framework-chatgpt-plugin-v0.1.20-candidate-r19.zip) | [JSON](releases/v0.1.20-candidate-r19/ai-framework-chatgpt-v0.1.20-candidate-r19.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r19/ai-framework-claude-plugin-v0.1.20-candidate-r19.zip) | [JSON](releases/v0.1.20-candidate-r19/ai-framework-claude-v0.1.20-candidate-r19.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r19/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r19/PLUGIN-RECORDS.json)

R19 full automated and package checks passed. Codex live initialization (with connector write fallback), fresh recovery and native Git saves were observed, but current-requester authorization was not established before two fresh-session shared checkpoints. R20 supersedes this candidate; no stable promotion.

## Version 0.1.20-candidate-r18 — previous ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate only; not stable.** R18 places the mandatory installed-release verification gate before ChatGPT/Codex substantive project recovery. Existing verification mechanisms and shared procedures are unchanged; the Claude package has no behavioral change. Project format 1 remains supported.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r18/ai-framework-chatgpt-plugin-v0.1.20-candidate-r18.zip) | [JSON](releases/v0.1.20-candidate-r18/ai-framework-chatgpt-v0.1.20-candidate-r18.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r18/ai-framework-claude-plugin-v0.1.20-candidate-r18.zip) | [JSON](releases/v0.1.20-candidate-r18/ai-framework-claude-v0.1.20-candidate-r18.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r18/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r18/PLUGIN-RECORDS.json)

R18 targeted live resume regressions passed with the owner-accepted Codex sequencing exception. R19 supersedes this candidate; no stable promotion.

## Version 0.1.20-candidate-r17 — previous ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate only; not stable.** R17 makes continuing routine saving approval explicitly cover the owner and authorized project collaborators when approved, and generates the exact project instructions using a verified five-field template renderer. Native Codex/Claude Code configuration, existing project authority, storage adapters and format 1 remain unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r17/ai-framework-chatgpt-plugin-v0.1.20-candidate-r17.zip) | [JSON](releases/v0.1.20-candidate-r17/ai-framework-chatgpt-v0.1.20-candidate-r17.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r17/ai-framework-claude-plugin-v0.1.20-candidate-r17.zip) | [JSON](releases/v0.1.20-candidate-r17/ai-framework-claude-v0.1.20-candidate-r17.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r17/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r17/PLUGIN-RECORDS.json)

R17 Claude Project setup and ChatGPT collaborator acceptance passed. Codex recovered the correct project but skipped installed-release verification; remaining Claude Code check pending. R18 supersedes this candidate; no stable promotion.

## Version 0.1.20-candidate-r16 — previous ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate only; not stable.** R16 clarifies neutral project-specific identity confirmation during adoption of an existing project, in the shared setup procedure. Confirmed identity, scope and routine saving authority are unchanged; both R15 ChatGPT corrections are retained.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r16/ai-framework-chatgpt-plugin-v0.1.20-candidate-r16.zip) | [JSON](releases/v0.1.20-candidate-r16/ai-framework-chatgpt-v0.1.20-candidate-r16.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r16/ai-framework-claude-plugin-v0.1.20-candidate-r16.zip) | [JSON](releases/v0.1.20-candidate-r16/ai-framework-claude-v0.1.20-candidate-r16.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r16/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r16/PLUGIN-RECORDS.json)

R16 Claude Projects/Code initialization, ordinary saves and fresh resume passed. ChatGPT collaborator recovery and persistence worked, but original settings generation and inferred collaborator saving coverage require correction in R17.

## Version 0.1.20-candidate-r15 — previous ChatGPT/Codex owner-test plugin candidate

**Candidate only; not stable.** R15 clarifies persistent ChatGPT Project configuration when adopting an existing repository and immediate protected checkpointing after the first authorized material contribution. Native Codex behavior, shared procedures and authorization rules are unchanged. Claude stays on R14.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r15/ai-framework-chatgpt-plugin-v0.1.20-candidate-r15.zip) | [JSON](releases/v0.1.20-candidate-r15/ai-framework-chatgpt-v0.1.20-candidate-r15.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r15/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r15/PLUGIN-RECORDS.json)

R15 ChatGPT startup integrity and existing-project discovery passed. The test stopped after a non-neutral owner identity suggestion; the two R15 behavioral corrections were not yet assessed end to end. R16 corrects the shared adoption wording.

## Version 0.1.20-candidate-r14 — previous ChatGPT/Codex and Claude owner-test plugin candidate

**Candidate only; not stable.** R14 clarifies verified standing routine-save authority across sessions and authorized participants, without granting decision authority or overriding actual platform restrictions. Project format and storage protections are unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r14/ai-framework-chatgpt-plugin-v0.1.20-candidate-r14.zip) | [JSON](releases/v0.1.20-candidate-r14/ai-framework-chatgpt-v0.1.20-candidate-r14.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r14/ai-framework-claude-plugin-v0.1.20-candidate-r14.zip) | [JSON](releases/v0.1.20-candidate-r14/ai-framework-claude-v0.1.20-candidate-r14.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r14/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r14/PLUGIN-RECORDS.json)

R14 Claude owner resume and save passed. ChatGPT Project collaborator adoption verified the package and repository but omitted the persistent settings block and first material checkpoint. R15 addresses these execution omissions.

## Version 0.1.20-candidate-r13 — previous Claude owner-test plugin candidate

**Candidate only; not stable.** R13 adds a permitted read-only exact GitHub repository search fallback for Claude release identity discovery. Repository identity and all independent release and package verification checks remain required. Common procedures and format unchanged; ChatGPT/Codex stays on R11.

| Platform | Plugin package | Verification record |
|---|---|---|
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r13/ai-framework-claude-plugin-v0.1.20-candidate-r13.zip) | [JSON](releases/v0.1.20-candidate-r13/ai-framework-claude-v0.1.20-candidate-r13.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r13/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r13/PLUGIN-RECORDS.json)

R13 ordinary fresh Claude Code recovery and exact public repository-ID lookup passed. A separate incorrect assigned-branch save suggestion prompted the standing-authority clarification in R14; no actual push denial was demonstrated.

## Version 0.1.20-candidate-r12 — previous Claude owner-test plugin candidate

**Candidate only; not stable.** R12 removes the redundant settings-block request in Claude Code when the verified repository's native configuration already establishes the project. Ordinary Claude Projects keep their existing settings procedure. Common procedures and project format are unchanged; ChatGPT/Codex stays on R11.

| Platform | Plugin package | Verification record |
|---|---|---|
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r12/ai-framework-claude-plugin-v0.1.20-candidate-r12.zip) | [JSON](releases/v0.1.20-candidate-r12/ai-framework-claude-v0.1.20-candidate-r12.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r12/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r12/PLUGIN-RECORDS.json)

R12 ordinary Claude Projects and Code A/B initialization, automatic saving and fresh recovery passed. A numeric release repository-ID lookup gap was diagnosed; R13 addresses the retrieval method.

## Version 0.1.20-candidate-r11 — previous ChatGPT/Codex and Claude owner-test candidate

**Candidate only; not stable.** R11 clarifies participant naming: use a reliably available AI-platform preferred name or user-provided name, otherwise ask; never substitute a storage account username, email address, or generic role. R10's routine saving authority, operating procedures, storage adapters, permissions and bindings are unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r11/ai-framework-chatgpt-plugin-v0.1.20-candidate-r11.zip) | [JSON](releases/v0.1.20-candidate-r11/ai-framework-chatgpt-v0.1.20-candidate-r11.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r11/ai-framework-claude-plugin-v0.1.20-candidate-r11.zip) | [JSON](releases/v0.1.20-candidate-r11/ai-framework-claude-v0.1.20-candidate-r11.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r11/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r11/PLUGIN-RECORDS.json)

The ChatGPT/Codex marketplace previously remained on R11 until R14. R11 Claude Projects initialization, automatic saving and fresh recovery passed. R11 Claude Code initialization and automatic saving passed with a redundant settings-block suggestion; R12 corrects that onboarding issue.

## Version 0.1.20-candidate-r10 — previous owner-test plugin candidate

**Candidate only; not stable.** R10 clarifies participant naming and ongoing routine saving authorization during conversational onboarding on both platforms. Existing bindings, checkpoint procedures, storage adapters and permissions are unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r10/ai-framework-chatgpt-plugin-v0.1.20-candidate-r10.zip) | [JSON](releases/v0.1.20-candidate-r10/ai-framework-chatgpt-v0.1.20-candidate-r10.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r10/ai-framework-claude-plugin-v0.1.20-candidate-r10.zip) | [JSON](releases/v0.1.20-candidate-r10/ai-framework-claude-v0.1.20-candidate-r10.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r10/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r10/PLUGIN-RECORDS.json)

Both candidate marketplace manifests previously pointed to R10. Claude verified R10 and proposed automatic routine saves during natural onboarding; no initialization approval or persistence followed. R11 clarifies the name fallback.

## Version 0.1.20-candidate-r9 — previous owner-test plugin candidate

**Candidate only; not stable.** R9 renames the bundled ChatGPT/Codex skill to `ai-project-framework-initialize-resume` and revises its description for natural initialization and recovery requests. The plugin name and operating procedures are unchanged. Automatic invocation in Codex Cloud remains unverified.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r9/ai-framework-chatgpt-plugin-v0.1.20-candidate-r9.zip) | [JSON](releases/v0.1.20-candidate-r9/ai-framework-chatgpt-v0.1.20-candidate-r9.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r9/ai-framework-claude-plugin-v0.1.20-candidate-r9.zip) | [JSON](releases/v0.1.20-candidate-r9/ai-framework-claude-v0.1.20-candidate-r9.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r9/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r9/PLUGIN-RECORDS.json)

Both candidate marketplace manifests previously pointed to R9. Owner-led Codex project switching and ordinary recovery passed in practice; Claude native Git initialization passed, with participant-label and routine save authority issues addressed by R10.

## Version 0.1.20-candidate-r8 — previous owner-test plugin candidate

**Candidate only; not stable.** R8 corrects Codex remote project discovery and conversational setup on both platforms. Explicit branches, runtime trust, format checks and protected saves remain unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r8/ai-framework-chatgpt-plugin-v0.1.20-candidate-r8.zip) | [JSON](releases/v0.1.20-candidate-r8/ai-framework-chatgpt-v0.1.20-candidate-r8.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r8/ai-framework-claude-plugin-v0.1.20-candidate-r8.zip) | [JSON](releases/v0.1.20-candidate-r8/ai-framework-claude-v0.1.20-candidate-r8.json) |

[Release notes and scenario review](releases/v0.1.20-candidate-r8/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r8/PLUGIN-RECORDS.json)

Both candidate marketplace manifests previously pointed to R8. Owner-led Project A initialization and explicit recovery passed; ordinary fresh-session recovery remained intermittent. R9 targets discovery reliability. Multi-project isolation is pending.

## Version 0.1.20-candidate-r7 — previous owner-test plugin candidate

**Candidate only; not stable.** R7 includes applicable authorized continuity records in the maintenance save plan and preserves the existing single verified save procedure. No helper, storage adapter, checkpoint trigger, or architecture change.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r7/ai-framework-chatgpt-plugin-v0.1.20-candidate-r7.zip) | [JSON](releases/v0.1.20-candidate-r7/ai-framework-chatgpt-v0.1.20-candidate-r7.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r7/ai-framework-claude-plugin-v0.1.20-candidate-r7.zip) | [JSON](releases/v0.1.20-candidate-r7/ai-framework-claude-v0.1.20-candidate-r7.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r7/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r7/PLUGIN-RECORDS.json)

Both candidate marketplace manifests previously pointed to R7. R7 Claude automatic maintenance checkpointing was observed; Codex Project A initialization saved successfully, but fresh-session resume stopped at branch selection. R8 addresses that issue.

## Version 0.1.20-candidate-r6 — previous Claude candidate

**Candidate only; not stable.** R6 explicitly requests authorized native Git session access in Claude before falling back to the connector. Common procedures, storage adapters and helper are unchanged. ChatGPT/Codex remains on R5.

| Platform | Plugin package | Verification record |
|---|---|---|
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r6/ai-framework-claude-plugin-v0.1.20-candidate-r6.zip) | [JSON](releases/v0.1.20-candidate-r6/ai-framework-claude-v0.1.20-candidate-r6.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r6/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r6/PLUGIN-RECORDS.json)

R6 Claude initialization, native Git maintenance and protected saves passed; automatic maintenance checkpointing was omitted. Explicit checkpointing passed. R7 addresses that omission.

## Version 0.1.20-candidate-r5 — previous ChatGPT/Codex and Claude candidate

**Candidate only; not stable.** R5 improves Codex destination recognition, native project configuration and verified cloud delivery of the bundled maintenance helper. Both plugin listings have revised descriptions. The common lifecycle, helper source and storage adapters remain unchanged.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r5/ai-framework-chatgpt-plugin-v0.1.20-candidate-r5.zip) | [JSON](releases/v0.1.20-candidate-r5/ai-framework-chatgpt-v0.1.20-candidate-r5.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r5/ai-framework-claude-plugin-v0.1.20-candidate-r5.zip) | [JSON](releases/v0.1.20-candidate-r5/ai-framework-claude-v0.1.20-candidate-r5.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r5/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r5/PLUGIN-RECORDS.json)

The ChatGPT/Codex marketplace pointed to R5 until R7. R5 owner-led Codex initialization, branch-specific recovery, checkpoint and scoped maintenance/save passed. Claude R5 initialization and read-only recovery passed via the connector; native session registration is the R6 correction.

## Version 0.1.20-candidate-r4 — previous public plugin candidate

**Candidate only; not stable.** R4 adds consistent plugin website, publisher, display name and category metadata generated by the common packager. The public release repository is the plugin website. R3 verification logic is unchanged except for R4 version and source identity references.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r4/ai-framework-chatgpt-plugin-v0.1.20-candidate-r4.zip) | [JSON](releases/v0.1.20-candidate-r4/ai-framework-chatgpt-v0.1.20-candidate-r4.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r4/ai-framework-claude-plugin-v0.1.20-candidate-r4.zip) | [JSON](releases/v0.1.20-candidate-r4/ai-framework-claude-v0.1.20-candidate-r4.json) |

[Release notes and limitations](releases/v0.1.20-candidate-r4/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r4/PLUGIN-RECORDS.json)

The root marketplace manifests pointed to R4 when published. The owner subsequently reported successful cloud verification, initialization and branch-specific read-only recovery, and verified temporary helper delivery with Python --help; end-to-end maintenance remained unvalidated.

## Version 0.1.20-candidate-r3 — previous public plugin candidate

**Candidate only; not stable.** R3 adds cloud-resource verification to the ChatGPT/Codex entry, selected by actual installation metadata. Filesystem verification remains available; Claude retains its filesystem verification. Both plugins reference their own exact R3 release records. No separate skill installation is required.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r3/ai-framework-chatgpt-plugin-v0.1.20-candidate-r3.zip) | [JSON](releases/v0.1.20-candidate-r3/ai-framework-chatgpt-v0.1.20-candidate-r3.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r3/ai-framework-claude-plugin-v0.1.20-candidate-r3.zip) | [JSON](releases/v0.1.20-candidate-r3/ai-framework-claude-v0.1.20-candidate-r3.json) |

[Candidate release scope and limitations](releases/v0.1.20-candidate-r3/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r3/PLUGIN-RECORDS.json)

The root platform marketplaces pointed to R3 when published. Live cloud verification and initialization are unvalidated and left to the owner; executable bundled script delivery remains a separate unresolved gate.

## Version 0.1.20-candidate-r2 — previous public plugin candidate

**Candidate only; not stable.** For ChatGPT/Codex and Claude, each plugin contains the original verified R2 skill. No second standalone skill installation is required. The original skill release records remain the installed verifier's canonical inputs.

| Platform | Plugin package | Verification record |
|---|---|---|
| ChatGPT/Codex | [Plugin ZIP](releases/v0.1.20-candidate-r2/ai-framework-chatgpt-plugin-v0.1.20-candidate-r2.zip) | [JSON](releases/v0.1.20-candidate-r2/ai-framework-chatgpt-v0.1.20-candidate-r2.json) |
| Claude | [Plugin ZIP](releases/v0.1.20-candidate-r2/ai-framework-claude-plugin-v0.1.20-candidate-r2.zip) | [JSON](releases/v0.1.20-candidate-r2/ai-framework-claude-v0.1.20-candidate-r2.json) |

[Candidate release scope and limitations](releases/v0.1.20-candidate-r2/RELEASE.md) · [Plugin-to-skill verification mapping](releases/v0.1.20-candidate-r2/PLUGIN-RECORDS.json)

Codex Cloud delivery of executable bundled scripts into a separately selected virtual environment remains unresolved; publication does not certify cloud execution.

## Version 0.1.18 — historical release

Previously approved for new GitHub-backed projects in ChatGPT and Claude. The original packages and verification records are retained byte-for-byte for historical reference. Their installed verification logic identifies the former private distribution repository, so first-use automatic release discovery does not work against this replacement repository. **Do not use v0.1.18 for a new installation without an independently approved compatible verification record.** Do not bypass verification or silently change an existing project's binding. The next approved release will use this public repository identity.

| Platform | Original package | Original verification record |
|---|---|---|
| ChatGPT | [ZIP](releases/v0.1.18/ai-framework-chatgpt-v0.1.18.zip) | [JSON](releases/v0.1.18/ai-framework-chatgpt-v0.1.18.json) |
| Claude | [ZIP](releases/v0.1.18/ai-framework-claude-v0.1.18.zip) | [JSON](releases/v0.1.18/ai-framework-claude-v0.1.18.json) |

[Original release scope and limitations](releases/v0.1.18/RELEASE.md)

## How it works

The framework keeps project objectives, decisions, requirements, evidence and progress in the user's authorized project storage. It resumes from those records, preserves meaningful work, verifies saves and proposes discretionary consolidation for human approval. One shared lifecycle is used with platform and storage adaptations.

Install only an approved release with its matching external verification record; use the documented setup and recovery route for the selected platform and storage. Installation does not grant access to project data. No automatic upgrade, migration, simultaneous editing or universal connector availability is implied.
