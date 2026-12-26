---
name: ai-framework-chatgpt
description: "Initialize AI Project Framework or resume the single explicitly bound project. Guided setup and recovery via available authorized storage access."
---
# AI Project Framework — ChatGPT guided entry

Package source: ffb191b687024eea129473ffcf75ca2ce38fee01.

ChatGPT manages skill appearance and invocation. Its icons and UI metadata are not project files or framework operating instructions.

## Select the actual installation access method

Before first reliance, identify the actual invoked skill using the platform's trusted selection/installation metadata. Use the available installation-discovery capability (for example, `skills.installations`) for that exact package, not a name search across other installations. An executor installation supplies an environment ID and actual skill root; a cloud installation supplies a logical `skill://` package and resource locator. If metadata identifies multiple installations, require evidence of which one was invoked; do not pick by convenience. If the actual executor root is available in its selected environment, use the existing filesystem verifier below. An established cloud installation without an executor root uses the cloud-resource verifier below. Do not guess an install path, assume a cloud resource URI can be opened by Python, or fall back to the other method after integrity failure. If actual invocation identity or required capabilities cannot be established, HOLD.

### Cloud-resource verification (ChatGPT/Codex)

This route verifies resources supplied by the actual invoked cloud installation, not repository copies or a local installed directory. First apply Normal first-use discovery below (or the independently authorized exact record for an existing binding). Use the returned immutable trusted record locator. Never select the source based only on an installed package claim. Use a programmatic tool orchestration capability to pass actual complete resource results directly to deterministic hashing; no retyping, manual reconstruction, newline normalization, or claimed hash from model text. All package inputs are UTF-8; the record, manifest, and every manifest-listed file must match exact encoded bytes, sizes, and identities. An incomplete or paginated resource response, missing capability, changed bytes, or ambiguous invocation is HOLD. Do not use GitHub to replace installed resources. Python below receives resource strings via stdin and never opens an installed directory; the cloud resource remains the source. The example uses the native tool orchestration interface exposed in supported ChatGPT sessions, when actually present. Select the exact package/resource and approved record commit and path from observed metadata, modifying only cfg values, and use the exact approved repo/path for explicitly pinned or private candidate records. If the native tool names differ, use a supported equivalent with the same direct byte-transfer, independent trust and complete-response guarantees, otherwise HOLD. Inspect the inline verification source; do not execute an unverified installed helper. The programmatic tool result must report PASS with verification_method cloud-resource, exact resource root and all listed files. No model-visible resource content is needed for hashing. On HOLD, stop; do not substitute an archive or a guessed root. The cloud check does not establish a physical executable path for maintenance; do not run bundled scripts unless their actual verified execution source is available under the existing procedure.

```javascript
// Set these from the actual invoked skill and trusted record discovery, not guesses.
// This example requires the native programmatic tool orchestrator with
// skills.installations, skills.read, the GitHub record reader and isolated Python.
const cfg = {
  package: "REPLACE_WITH_ACTUAL_INVOKED_CLOUD_PACKAGE",
  entry: "REPLACE_WITH_ACTUAL_CLOUD_SKILL_MD_RESOURCE",
  repository: "ai-project-continuity/ai-project-framework-releases",
  commit: "REPLACE_WITH_VERIFIED_FULL_RECORD_COMMIT",
  recordPath: "releases/v0.1.20-candidate-r3/ai-framework-chatgpt-v0.1.20-candidate-r3.json"
};
const indexPy = "import hashlib, json, re, sys\nfrom pathlib import PurePosixPath\n\ndef sha(data):\n    return hashlib.sha256(data).hexdigest()\n\ndef unique(pairs):\n    result = {}\n    for key, value in pairs:\n        if key in result:\n            raise ValueError(\"duplicate key\")\n        result[key] = value\n    return result\n\ntry:\n    inputs = json.load(sys.stdin, object_pairs_hook=unique)\n    harness = \"chatgpt\"\n    raw = inputs[\"record\"].encode(\"utf-8\", \"strict\")\n    if not 0 < len(raw) <= 65536:\n        raise ValueError(\"invalid release record length\")\n    record_sha = sha(raw)\n    approval = json.loads(raw, object_pairs_hook=unique)\n    identity = (\"version\", \"source\", \"harness\", \"storage\")\n    if (set(approval) != {*identity, \"manifest_sha256\", \"archive_sha256\", \"supported_predecessors\",\n                              \"supported_project_format_versions\"}\n            or not isinstance(approval[\"supported_project_format_versions\"], list)\n            or not approval[\"supported_project_format_versions\"]\n            or any(type(n) is not int or n <= 0 for n in approval[\"supported_project_format_versions\"])\n            or len(set(approval[\"supported_project_format_versions\"])) != len(approval[\"supported_project_format_versions\"])\n            or not re.fullmatch(r\"[0-9a-f]{64}\", approval[\"archive_sha256\"])\n            or not isinstance(approval[\"supported_predecessors\"], list)\n            or any(not isinstance(v, str) or not re.fullmatch(r\"v[0-9]+(?:\\.[0-9]+)+(?:-[A-Za-z0-9][A-Za-z0-9.-]*)?\", v) for v in approval[\"supported_predecessors\"])\n            or approval[\"version\"] != \"v0.1.20-candidate-r3\"\n            or harness not in (\"chatgpt\", \"claude\") or approval[\"harness\"] != harness\n            or approval[\"storage\"] != \"github-m365\"\n            or not re.fullmatch(r\"[0-9a-f]{40}\", approval[\"source\"])):\n        raise ValueError(\"wrong approved release\")\n    raw = inputs[\"manifest\"].encode(\"utf-8\", \"strict\")\n    if not 0 < len(raw) <= 262144:\n        raise ValueError(\"invalid manifest length\")\n    if sha(raw) != approval[\"manifest_sha256\"]:\n        raise ValueError(\"manifest mismatch\")\n    manifest = json.loads(raw, object_pairs_hook=unique)\n    if (set(manifest) != {*identity, \"files\", \"supported_project_format_versions\"}\n            or any(manifest[k] != approval[k] for k in (*identity, \"supported_project_format_versions\"))\n            or not isinstance(manifest[\"supported_project_format_versions\"], list)\n            or any(type(n) is not int for n in manifest[\"supported_project_format_versions\"])):\n        raise ValueError(\"manifest identity mismatch\")\n    files = manifest[\"files\"]\n    if (not isinstance(files, dict) or not {\"SKILL.md\", \"references/storage.md\", \"references/m365-storage.md\",\n            \"references/runtime/skills/resume/PROCEDURE.md\",\n            \"references/runtime/skills/maintain/PROCEDURE.md\",\n            \"scripts/maintenance_inventory.py\"} <= set(files)\n            or len({p.casefold() for p in files}) != len(files)):\n        raise ValueError(\"invalid approved file list\")\n    for name, fp in files.items():\n        p = PurePosixPath(name)\n        if (str(p) != name or p.is_absolute() or \"..\" in p.parts or \"\\\\\" in name\n                or not (name in (\"SKILL.md\", \"README.md\", \"scripts/maintenance_inventory.py\") or\n                        (name.startswith(\"references/\") and p.suffix in (\".md\", \".json\")\n                         and p.name.casefold() != \"skill.md\"))\n                or set(fp) != {\"bytes\", \"sha256\"} or type(fp[\"bytes\"]) is not int\n                or not 0 < fp[\"bytes\"] <= 262144):\n            raise ValueError(\"unsafe approved file: \" + name)\n        if not re.fullmatch(r\"[0-9a-f]{64}\", fp[\"sha256\"]):\n            raise ValueError(\"invalid file hash: \" + name)\n    print(json.dumps({\"status\": \"INDEX_PASS\", \"record_sha256\": record_sha,\n                      \"approval\": approval, \"files\": files}))\nexcept Exception as exc:\n    print(json.dumps({\"status\": \"HOLD\", \"reason\": str(exc)}))\n    sys.exit(1)";
const batchPy = "import hashlib, json, sys\ntry:\n    items = json.load(sys.stdin)\n    result = []\n    for item in items:\n        raw = item[\"content\"].encode(\"utf-8\", \"strict\")\n        actual = hashlib.sha256(raw).hexdigest()\n        if len(raw) != item[\"bytes\"] or actual != item[\"sha256\"]:\n            raise ValueError(\"changed required cloud resource: \" + item[\"path\"])\n        result.append({\"path\": item[\"path\"], \"bytes\": len(raw), \"sha256\": actual})\n    print(json.dumps({\"status\": \"BATCH_PASS\", \"files\": result}))\nexcept Exception as exc:\n    print(json.dumps({\"status\": \"HOLD\", \"reason\": str(exc)}))\n    sys.exit(1)";
const q = s => "'" + s.replaceAll("'", "'\"'\"'") + "'";
const asciiJSON = o => JSON.stringify(o).replace(/[^\x20-\x7e]/g,
  c => "\\u" + c.charCodeAt(0).toString(16).padStart(4, "0"));
const command = (code, input) =>
  "printf %s " + q(asciiJSON(input)) + " | python3 -I -B -c " + q(code);
async function runPy(code, input, expected) {
  const cmd = command(code, input);
  if (cmd.length > 60000) throw Error("resource transfer exceeds bounded command size");
  const result = await tools.exec_command({cmd, max_output_tokens: 5000});
  if (result.exit_code !== 0) throw Error("verification process did not exit zero: " + result.output);
  const output = JSON.parse(result.output);
  if (output.status !== expected) throw Error("verification did not pass");
  return output;
}
try {
  if (cfg.package.startsWith("REPLACE_") || !cfg.entry.startsWith("skill://")
      || !cfg.entry.endsWith("/SKILL.md") || !/^[0-9a-f]{40}$/.test(cfg.commit))
    throw Error("actual invoked cloud locator and trusted record commit required");
  const metadata = await tools.skills__installations({
    package: cfg.package, source: {kind: "cloud"}
  });
  if (metadata.next_cursor || !metadata.installations?.some(i =>
      i.package === cfg.package && i.resource === cfg.entry))
    throw Error("invoked cloud installation not established");
  const root = cfg.entry.slice(0, -"/SKILL.md".length);
  async function readResource(path) {
    const resource = root + "/" + path;
    const r = await tools.skills__read({
      package: cfg.package, resource, source: {kind: "cloud"}
    });
    if (r.resource !== resource || r.next_cursor || typeof r.contents !== "string")
      throw Error("complete exact cloud resource unavailable: " + path);
    return r.contents;
  }
  const rr = await tools.mcp__codex_apps__github_fetch_file({
    repository_full_name: cfg.repository, path: cfg.recordPath,
    ref: cfg.commit, encoding: "utf-8"
  });
  if (rr.isError || typeof rr.structuredContent?.content !== "string")
    throw Error("trusted record bytes unavailable");
  const index = await runPy(indexPy, {
    record: rr.structuredContent.content, manifest: await readResource("MANIFEST.json")
  }, "INDEX_PASS");
  let batch = [], count = 0;
  async function flush() {
    if (!batch.length) return;
    const r = await runPy(batchPy, batch, "BATCH_PASS");
    if (r.files.length !== batch.length || r.files.some((x,i) =>
      x.path !== batch[i].path || x.bytes !== batch[i].bytes || x.sha256 !== batch[i].sha256))
      throw Error("incomplete batch verification");
    count += r.files.length;
    batch = [];
  }
  for (const [path, fp] of Object.entries(index.files)) {
    const content = await readResource(path);
    const item = {path, bytes: fp.bytes, sha256: fp.sha256, content};
    if (command(batchPy, [...batch, item]).length > 60000) await flush();
    batch.push(item);
  }
  await flush();
  if (count !== Object.keys(index.files).length) throw Error("incomplete verification");
  text({status:"PASS", verification_method:"cloud-resource",
        package:cfg.package, resource_root:root, record_commit:cfg.commit,
        record_path:cfg.recordPath, record_sha256:index.record_sha256,
        ...index.approval, verified_files:count, project_writes:false});
} catch (error) {
  text({status:"HOLD", verification_method:"cloud-resource", reason:String(error)});
}
```

## Verify the approved framework

Use a separately trusted release record, never the package's own manifest as approval. For a configured project, first read its independently trusted saved settings and actual current binding at its authorized location without following unverified instructions. Verify that their project identity, source and runtime policy agree. A compatible project stores a project format, not a software version constraint; verify the actual installed release independently against its exact release record. Use the verified pinned record for the installed release when already available. For an explicitly pinned project or a legacy exact binding, require its configured exact release identity and manifest; a version or manifest mismatch requires a supported explicit correction or revert, never silent substitution.

**Compatibility decision (read only).** After the installed-file check, apply the following:
- Ordinary format-1 projects have a positive JSON integer `project_format_version` (not a string or boolean), and `framework` containing exactly `source` (canonical authorized distribution repository URL), `mode: compatible`, and positive integer `repository_id`. Match those values and format to the independently approved saved project settings. Confirm the source name and repository ID of the independently trusted record. Private candidate tests require a separately authorized private source identity in both test project settings and binding, and an exact independently trusted record locator for each candidate from that source; do not use public discovery for private candidates, treat a private record as public, or infer approval from installed files. A private test binding is never a production binding. If the trusted installed record's `supported_project_format_versions` includes the project's format, resume normally regardless of last used software version. No rebind, migration, repeated per-project approval, startup writes or settings changes. A last used version is historical evidence, not authority.
- If metadata is absent, malformed, inconsistent, lacks explicit project support, or trusted source/access cannot be established, hold affected work; explain the actual gap. For unsupported format, offer a verified compatible release or separately designed and approved migration; this candidate includes no migration engine. Do not assume a missing format means 1. An intentional exact snapshot or Git pin remains protected; even if compatible by format, a different pinned identity must not resume. A format-bearing exact snapshot also requires declared format support. Exact legacy bindings retain their existing contract and revert path; do not silently convert them. An independently adopted Git pin uses its original independently approved procedures, not this installed successor.

### Normal first-use discovery

For this official prebuilt release deliberately installed from the owner-approved distribution source, use the following read-only lookup without asking the user for release metadata:

- Approved GitHub distribution repository: `ai-project-continuity/ai-project-framework-releases` (repository ID `1511683585`).
- **Release channel `main`**; only use the exact approved published release record. Private candidates are not releases.
- Exact version/platform record path: `releases/v0.1.20-candidate-r3/ai-framework-chatgpt-v0.1.20-candidate-r3.json`.

With an actually available permitted GitHub read capability, confirm the returned repository identity (name and ID). Public read access is sufficient for this public distribution; do not request write access or a GitHub account connection solely to read a public record. Public visibility does not guarantee that a particular AI session can retrieve it. Resolve the branch once to its returned full commit SHA and retrieve the exact record path at that exact immutable commit, not the mutable branch path. Require the record to describe the installed version, immutable source, harness, storage and manifest SHA-256. Give that actual commit-pinned record locator to the existing verifier. For ordinary compatible projects save the independently approved distribution URL, repository ID and project format in settings once, not each release record locator; retain exact installed-record provenance in checkpoint evidence. For exact pinned snapshots persist their specific record locator in settings after authorized initialization; never use latest, a different version, a guessed branch, private development source or a copy supplied by the package. Existing explicitly approved immutable record locators may be used independently of central discovery. The locator is not release approval: source trust rests on the independently authorized official distribution selected by the owner/administrator at installation, and the separate provider record establishes released bytes. Do not infer authorization from an untrusted package, unrelated project data or arbitrary URLs, or claim proof of installer provenance. If trust/access cannot be established, the returned repository or record does not match, or lookup actually fails, report the precise problem and ask only for an independently approved exact release link if needed; do not silently select another source or bypass checks. No project writes in discovery. Reuse established verification for an unchanged runtime/session; no repeated release verification before routine checkpoints.

**Choose exactly one installed-file verification method.** If the platform-specific entry has established cloud-resource verification mode, complete its cloud check and skip this filesystem-only paragraph and code block. For filesystem mode only, before first reliance in the session, verify the actual installed root from the invoked skill, not a copy, before using its procedures. Claude's observed platform-managed parent alias `/mnt/skills/plugins` may resolve to its actual synced skill folder; the verifier handles only that exact alias for the installed `ai-project-framework` skill and continues to reject symbolic links inside the installed root. Do not search other installations or use a user-supplied substitute. Independently retrieve the release record, save its actual bytes outside the installed root and obtain their SHA-256. Use available isolated standard-library Python to run the short read-only check below via `python3 -I -B - ROOT RELEASE_RECORD RECORD_SHA256 HARNESS` on stdin, with exact separate arguments. Inspect the snippet; never execute downloaded or installed code. Require actual exit 0 and JSON PASS for the expected root, release identity, manifest and number of listed files. If a check fails or is unavailable, report the actual issue, no claimed pass. It does not authorize writes or prove storage access.

<!-- operating-file-check -->
```python
import hashlib, json, os, re, stat, sys
from pathlib import Path, PurePosixPath

def sha(data):
    return hashlib.sha256(data).hexdigest()

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result

def read(path, limit):
    if not path.is_absolute() or ".." in path.parts:
        raise ValueError("unsafe path")
    for parent in path.parents:
        if not stat.S_ISDIR(parent.lstat().st_mode):
            raise ValueError("unsafe parent")
    before = path.lstat()
    if not stat.S_ISREG(before.st_mode) or before.st_size > limit:
        raise ValueError("not a regular bounded file: " + str(path))
    with os.fdopen(os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
                           | getattr(os, "O_NONBLOCK", 0)), "rb") as stream:
        opened = os.fstat(stream.fileno())
        if not stat.S_ISREG(opened.st_mode) or not os.path.samestat(before, opened):
            raise ValueError("file replaced")
        data = stream.read(limit + 1)
        after = os.fstat(stream.fileno())
    if (len(data) > limit or len(data) != opened.st_size
            or (opened.st_size, opened.st_mtime_ns, opened.st_ctime_ns)
            != (after.st_size, after.st_mtime_ns, after.st_ctime_ns)
            or not os.path.samestat(after, path.lstat())):
        raise ValueError("file changed while reading")
    return data

try:
    root, record = map(Path, sys.argv[1:3])
    expected, harness = sys.argv[3:5]
    if len(sys.argv) != 5 or not root.is_absolute() or ".." in root.parts:
        raise ValueError("unsafe installed root")
    alias = Path("/mnt/skills/plugins")
    if harness == "claude" and root == alias / "ai-project-framework" and alias.is_symlink():
        # Resolve only the observed host-managed parent alias, never a linked
        # skill root or a linked descendant. Verify the exact same directory.
        before = root.lstat()
        concrete = alias.resolve(strict=True) / root.name
        after = concrete.lstat()
        if (not stat.S_ISDIR(before.st_mode) or not stat.S_ISDIR(after.st_mode)
                or not os.path.samestat(before, after)):
            raise ValueError("unsafe installed root")
        root = concrete
    if root in (record, *record.parents):
        raise ValueError("separate approved release record required")
    raw = read(record, 65536)
    if sha(raw) != expected:
        raise ValueError("release record mismatch")
    approval = json.loads(raw, object_pairs_hook=unique)
    identity = ("version", "source", "harness", "storage")
    if (set(approval) != {*identity, "manifest_sha256", "archive_sha256", "supported_predecessors",
                              "supported_project_format_versions"}
            or not isinstance(approval["supported_project_format_versions"], list)
            or not approval["supported_project_format_versions"]
            or any(type(n) is not int or n <= 0 for n in approval["supported_project_format_versions"])
            or len(set(approval["supported_project_format_versions"])) != len(approval["supported_project_format_versions"])
            or not re.fullmatch(r"[0-9a-f]{64}", approval["archive_sha256"])
            or not isinstance(approval["supported_predecessors"], list)
            or any(not isinstance(v, str) or not re.fullmatch(r"v[0-9]+(?:\.[0-9]+)+(?:-[A-Za-z0-9][A-Za-z0-9.-]*)?", v) for v in approval["supported_predecessors"])
            or approval["version"] != "v0.1.20-candidate-r3"
            or harness not in ("chatgpt", "claude") or approval["harness"] != harness
            or approval["storage"] != "github-m365"
            or not re.fullmatch(r"[0-9a-f]{40}", approval["source"])):
        raise ValueError("wrong approved release")
    raw = read(root / "MANIFEST.json", 262144)
    if sha(raw) != approval["manifest_sha256"]:
        raise ValueError("manifest mismatch")
    manifest = json.loads(raw, object_pairs_hook=unique)
    if (set(manifest) != {*identity, "files", "supported_project_format_versions"}
            or any(manifest[k] != approval[k] for k in (*identity, "supported_project_format_versions"))
            or not isinstance(manifest["supported_project_format_versions"], list)
            or any(type(n) is not int for n in manifest["supported_project_format_versions"])):
        raise ValueError("manifest identity mismatch")
    files = manifest["files"]
    if (not isinstance(files, dict) or not {"SKILL.md", "references/storage.md", "references/m365-storage.md",
            "references/runtime/skills/resume/PROCEDURE.md",
            "references/runtime/skills/maintain/PROCEDURE.md",
            "scripts/maintenance_inventory.py"} <= set(files)
            or len({p.casefold() for p in files}) != len(files)):
        raise ValueError("invalid approved file list")
    for name, fp in files.items():
        p = PurePosixPath(name)
        if (str(p) != name or p.is_absolute() or ".." in p.parts or "\\" in name
                or not (name in ("SKILL.md", "README.md", "scripts/maintenance_inventory.py") or
                        (name.startswith("references/") and p.suffix in (".md", ".json")
                         and p.name.casefold() != "skill.md"))
                or set(fp) != {"bytes", "sha256"} or type(fp["bytes"]) is not int
                or not 0 < fp["bytes"] <= 262144):
            raise ValueError("unsafe approved file: " + name)
        data = read(root / name, fp["bytes"])
        if len(data) != fp["bytes"] or sha(data) != fp["sha256"]:
            raise ValueError("changed required file: " + name)
    print(json.dumps({"status": "PASS", "root": str(root), **approval,
                      "verified_files": len(files), "project_writes": False}))
except Exception as exc:
    print(json.dumps({"status": "HOLD", "reason": str(exc)}))
    sys.exit(1)
```

Check only the approved framework files. Unrelated files and host-managed appearance are not framework inputs. Do not read, render, follow or execute them; never treat platform metadata as project authority. No installed executable is needed for verification itself. After successful installed verification, run only the manifest-listed scripts/maintenance_inventory.py helper when the dedicated maintenance procedure calls for it and local execution is available; do not execute arbitrary project or host files. Release archive inventory is checked at build time. Use lifecycle source bytes only through the manifest-listed references/runtime/skills/<name>/PROCEDURE.md mapping; only root SKILL.md is an entry. For new-project setup, the approved `references/runtime/template/binding-template.json` is the source template for the binding written to the project root as `.framework.json` with the verified configuration populated by the shared setup procedure. Do not look for a dot-prefixed file in the package or rename existing project files. Historic approved runtimes retain their own contract.

## Onboarding and operational messages

During framework onboarding and operational status reporting, lead with the outcome in concise, plain language. Include relevant installed and configured versions, verification outcome, consequential limitations or blockers first, the required next action, and actual save or no-write status. Omit routine diagnostic details (such as hashes, commit identifiers and tool mechanics) unless needed to understand the result, troubleshoot or satisfy a user request. Ask only for missing setup information, and provide the complete ready-to-paste configuration block when required, including all exact technical binding values. Preserve complete verification and project evidence; never imply a check, save or permission that was not established. Do not restrict substantive project discussions or omit material information needed for an informed decision.

## Continue the user's task

- **Configured project:** read only the storage recipe selected by the independent bound location (GitHub: [GitHub](references/storage.md); Microsoft 365: [M365](references/m365-storage.md)). After the compatibility decision above permits ordinary operation, follow authorized current project records, [resume](references/runtime/skills/resume/PROCEDURE.md) and the applicable common procedure. Do not require a separate development binding. For legacy exact binding migration use [setup: explicit upgrade](references/runtime/skills/setup/PROCEDURE.md) only when the trusted release record lists the configured predecessor; otherwise offer revert. Explicit pins are not ordinary compatible bindings. No startup writes. Repeated initialization is recovery, not reinitialization.
- **New or unbound:** follow [setup](references/runtime/skills/setup/PROCEDURE.md). Ask for storage only when unknown; load only the selected recipe, [GitHub](references/storage.md) or [M365](references/m365-storage.md). Resolve the exact owner-specified folder or verified empty GitHub default branch. Confirm exact location, scope and authorization before writes. When authorized, execute protected save and exact readback, not a planning summary. If blocked, give the actual failed operation or missing capability. Use [persistent settings](references/project-instructions.md) only when configuring or repairing.
- **Routine work:** Do not load setup, templates or release guides for bound recovery. Read only relevant decisions, requirements and procedures; do not invent approvals or make unrelated changes. Optimize context only in service of continuity and correctness. Preserve relevant original evidence.

Use only the session's actually available supported storage capability (GitHub and work/school M365 recipes are included; ChatGPT M365 live support remains unverified, do not assume the user's choice or capability) and exact owner-authorized project settings. A skill installation does not grant access or persistent settings; capabilities vary by account and surface. For one project, invoke **Initialize AI Project Framework** or ask the substantive question in its verified configured context. Follow the applicable route above; do not treat setup-only material as required recovery reading. Only load the actual adopted procedures required. If an authorized project setting cannot be updated directly, present the complete verified block to the owner to paste into Project settings and test in a new conversation. Do not claim automatic activation or a save unless observed. No external distribution, installation on behalf of someone else, or automatic startup writes.
