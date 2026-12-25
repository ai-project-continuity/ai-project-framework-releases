# AI Project Framework v0.1.18 — release scope and limitations

## Supported use

- New GitHub-backed projects in ChatGPT or Claude.
- One authorized writer unless the selected environment's stale-write rejection and preservation behavior have been independently validated.
- Native Git is recommended for Claude when actually available and authorized. GitHub connectors remain supported; larger maintenance saves may require more individual operations and have encountered persistence rejections. The release makes no claim of native Git improvement on ChatGPT.

Use the separately published exact version and platform release record on `main`. Install the prebuilt skill, authorize the exact project location, and verify actual setup, persistence and recovery in your own account and session.

## Compatibility and limitations

This is an initial release for new projects, not an upgrade or migration. The release records declare no supported predecessors. Keep or revert an existing configured project to its compatible skill version; do not reinitialize it or silently change its binding.

Maintenance evaluations demonstrated useful recurring maintenance and verified saves but also found model omissions and access/persistence failures. These are not guarantees of semantic completeness, successful writes, or universal reliability. Final packages were mechanically verified; an independent recipient's access, exact final-package live onboarding, automatic hook delivery and concurrent-writer protection have not been established for all environments. No OneDrive or separate Codex adapter is included. A skill installation does not grant repository access or change permissions.

If a required access or write fails, report the actual result, preserve pending work and reconcile from the current authorized revision. Never treat local files or a successful command response alone as a verified remote save.
