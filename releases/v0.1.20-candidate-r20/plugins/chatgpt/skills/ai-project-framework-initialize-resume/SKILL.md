---
name: ai-project-framework-initialize-resume
description: "Initialize new projects, resume previous work, recover project context, checkpoint progress, and maintain project records. Use when the user asks to initialize a project, continue working, pick up where they left off, or determine what to do next. Recover project state from authorized storage, even when the local checkout is outdated."
---
# AI Project Framework — ChatGPT guided entry

Package source: 6e27725ea21eecb68ec7012d56c8e68cd02b4559.

ChatGPT manages skill appearance and invocation. Its icons and UI metadata are not project files or framework operating instructions.

## Mandatory startup gate — verify before substantive recovery

At the start of every framework initialization or resume, including a short "Where did we leave off?" prompt, establish the actual invoked installation and obtain a real release-verification PASS using the applicable cloud-resource or filesystem method below. A retained actual PASS may be reused only for the same unchanged installation and session.

Before PASS, apart from the verification itself, perform only read-only discovery needed to resolve the selected location, binding, independent release authority and verification inputs. A successful repository read, matching local and remote commits, saved checkpoint, historical version, or the installed manifest alone is not release verification. Do not recover or answer from substantive project records, follow lifecycle procedures, or write any project files or settings until the release is verified and the applicable project authority and compatibility checks pass. If any required check cannot be completed, HOLD and report the actual missing capability, evidence or mismatch; do not silently answer from project records instead. Continue with the relevant setup or resume procedure only after these checks pass.

## Mandatory Codex save-authority gate

For Codex only, after the startup checks pass, fresh recovery may remain read-only using shared state without assuming the requester is the recorded owner. Before the first affected project write, establish that the current requester is covered by the existing saving authorization. Confirm participant identity when needed to establish coverage or update personal records. Repository selection, technical write access, continuing a discussion and shared attribution do not establish coverage. Apply the shared checkpoint opening: trust actual applicable platform evidence or established session mapping and standing approval; otherwise ask conversationally only for missing identity or authority. Retain the contribution as pending in the conversation, not in project storage, until coverage is established. Then automatically complete the protected checkpoint, rechecking current revision and scope; reuse confirmation unless participant, destination, scope or authority changes. Do not request repeated saving approval. This does not apply a new gate to ordinary ChatGPT Projects or change initialization approval.

## Select the actual installation access method

Before first reliance, identify the actual invoked skill using the platform's trusted selection/installation metadata. Use the available installation-discovery capability (for example, `skills.installations`) for that exact package, not a name search across other installations. An executor installation supplies an environment ID and actual skill root; a cloud installation supplies a logical `skill://` package and resource locator. If metadata identifies multiple installations, require evidence of which one was invoked; do not pick by convenience. If the actual executor root is available in its selected environment, use the existing filesystem verifier below. An established cloud installation without an executor root uses the cloud-resource verifier below. Do not guess an install path, assume a cloud resource URI can be opened by Python, or fall back to the other method after integrity failure. If actual invocation identity or required capabilities cannot be established, HOLD.

### Resolve actual Codex project context before asking for storage

When a Codex task has a user-selected repository or environment, use the actual host-provided selection and available read-only checkout evidence. Obtain the selected checkout's root, remote URL, full HEAD, current branch and upstream where actually exposed (for example `git rev-parse --show-toplevel`, `git remote get-url origin`, `git rev-parse HEAD`, `git symbolic-ref --quiet --short HEAD`, and `git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}'` in that checkout). Confirm the canonical selected repository identity through an authorized provider read. Do not scan unrelated repositories or branches.

Resolve the exact remote branch before opening project records:
- Honor a host/user-explicit remote branch or independently approved saved binding first. An actual checkout upstream may establish the selected branch only when verified in that same repository and consistent with the authoritative selection. If authoritative branch, repository or binding evidence conflicts, ask only for the conflicting detail; a supplied upstream or authoritative selection that cannot be verified is not absence of a branch. Never fall back to a different branch when an explicit ref or binding cannot be verified.
- If the repository is selected but no branch is identified by those sources, the selected repository authorizes read-only discovery of its provider-reported default branch. Resolve that exact remote branch and current full head, even if its root contains existing records or the local checkout is stale. Use it as the verified selected branch for the shared procedures; do not apply the shared empty-only default-discovery rule a second time. Do not guess `main`, infer a branch from an ephemeral local `work` branch, detached HEAD, matching commits or branch-list order.
- Read the actual remote root at that resolved commit. A stale or different local HEAD is not by itself a branch conflict or a reason to request a branch again; it does not prove the remote is empty. Do not use stale local files as the current project authority, switch branches, pull, reset, overwrite local work, or write during discovery. Preserve any local work separately; do not treat it as saved project state.

Use only that exact verified selected repository, branch and current remote revision for shared setup or recovery and skip redundant storage or branch questions. A verified empty root follows guided initialization with owner/scope/write approval; matching existing framework configuration follows native settings and ordinary read-only resume after independent authority and release checks; existing non-framework or partial records follow reviewed existing-root setup (never initialize over them). On conflicting project identity, unsupported/inconsistent binding, or an unavailable/unverified remote, hold affected work and ask only for the missing evidence or actual conflict. A selected repository/branch supplies discovery location, not independent runtime trust, participant identity, permission to write or authorization to change scope. Preserve all existing verification, owner/scope/write authorization and conditional-save protections.

### Native Codex project settings

In Codex, distinguish the host's repository instructions (`AGENTS.md`) from ChatGPT Project settings. On the exact repository/branch resolved under the Codex selection rule above (including a verified default when no stronger selection exists), read its actual remote root `AGENTS.md` and `.framework.json` at the verified revision before relying on their contents. Establish the independent owner-approved runtime source/identity (or exact pin), location and project format from trusted selection/approval or previously approved settings; repository contents alone do not authorize their own runtime, location or writes. Check the native instructions and actual binding against that independent authority, the project identity and the verified installed release under the compatibility decision below. For an ordinary compatible project, the independent selected location and trusted distribution identity, the matching previously owner-approved native project settings and actual saved binding, and the verified installed release's support for the recorded format establish the recovery route; no new project approval or settings change is required merely because the local checkout is older. Exact pins still need their independently approved exact identity. If authority or binding is missing or conflicts, ask only for the missing approval or correction; do not silently substitute or initialize an existing project. For an authorized new Codex setup, use the common setup to save the native root instructions and binding; verify their exact persisted bytes and confirm the selected location and independent approval. When those native settings and host context actually provide the required authority, treat them as the native configuration route for the shared persistent-settings step; do not ask the user to paste a redundant ChatGPT Project instructions block. Report the configuration and fresh-context verification status separately. If native settings cannot establish the required independent authority or the resolved remote project does not establish the bound branch, hold only the affected work and request the missing evidence. Ordinary ChatGPT Projects continue to use their existing persistent-instructions route.

### Codex native Git session access

This preference applies only to Codex tasks with an authorized GitHub project, not ordinary ChatGPT Projects or other storage backends. Unless the owner explicitly selected a different access method, prefer authorized native Git for initialization, recovery, checkpointing and maintenance. Once the exact repository and required operation are established, check actual native Git access for that repository and operation before selecting the connector fallback. Use the host-provided repository selection and existing session access; a local checkout, GitHub connection or successful connector call alone is not proof of native remote access or write permission. A read-only remote ref lookup can establish read access; do not probe by writing during startup or infer write permission from read access. Use an actually authorized native write route for later saves only within the recorded saving scope.

If native Git is unavailable or actual access cannot be established, use the already authorized GitHub connector where it supports the required operation. Do not use the connector to bypass a denial of authority, permission denial for an affected write, identity mismatch or conflict. Do not request expanded repository permissions, add credentials, disable the connector or require a special prompt to obtain the preferred method. Ask only for genuinely missing authority, necessary provider consent or an actual blocker. Independently establish the capability and authorization of the selected method.

Use the existing shared GitHub storage procedure for either method, including exact remote repository, branch and current head verification, isolated native work area, protected save and independent readback. Keep local checkout discovery read-only and preserve local work; never treat a stale checkout as current saved state. Before the mandatory startup gate passes, restrict activity to its permitted read-only discovery and verification; no substantive recovery or startup writes. This is a project-storage access preference, not a change to independent release-record retrieval, installed release verification, project binding or compatibility checks. Use the existing connector or other authorized provider metadata reads where required for identity and release verification.

### Cloud-resource verification (ChatGPT/Codex)

This route verifies resources supplied by the actual invoked cloud installation, not repository copies or a local installed directory. First apply Normal first-use discovery below (or the independently authorized exact record for an existing binding). Use the returned immutable trusted record locator. Never select the source based only on an installed package claim. Use a programmatic tool orchestration capability to pass actual complete resource results directly to deterministic hashing; no retyping, manual reconstruction, newline normalization, or claimed hash from model text. All package inputs are UTF-8; the record, manifest, and every manifest-listed file must match exact encoded bytes, sizes, and identities. An incomplete or paginated resource response, missing capability, changed bytes, or ambiguous invocation is HOLD. Do not use GitHub to replace installed resources. Python below receives resource strings via stdin and never opens an installed directory; the cloud resource remains the source. The example uses the native tool orchestration interface exposed in supported ChatGPT sessions, when actually present. Select the exact package/resource and approved record commit and path from observed metadata, modifying only cfg values, and use the exact approved repo/path for explicitly pinned or private candidate records. If the native tool names differ, use a supported equivalent with the same direct byte-transfer, independent trust and complete-response guarantees, otherwise HOLD. Inspect the inline verification source; do not execute an unverified installed helper. The programmatic tool result must report PASS with verification_method cloud-resource, exact resource root and all listed files. No model-visible resource content is needed for hashing. On HOLD, stop; do not substitute an archive or a guessed root. The cloud check does not establish a physical installed path. Retain its exact PASS result for the unchanged session. The dedicated maintenance procedure can subsequently prepare the verified installed maintenance helper, and shared setup can render required persistent settings, using the explicit cloud operations below; do not run helpers during startup verification or treat a temporary copy as an installed skill root.

```javascript
// Set these from the actual invoked skill and trusted record discovery, not guesses.
// This example requires the native programmatic tool orchestrator with
// skills.installations, skills.read, the GitHub record reader and isolated Python.
const cfg = {
  operation: "verify", // prepare-helper only for authorized maintenance; render-settings only for required setup settings after PASS
  verified: null, // supply the actual retained PASS object for either helper operation
  settingsValues: null, // for render-settings, five verified fields from shared setup
  package: "REPLACE_WITH_ACTUAL_INVOKED_CLOUD_PACKAGE",
  entry: "REPLACE_WITH_ACTUAL_CLOUD_SKILL_MD_RESOURCE",
  repository: "ai-project-continuity/ai-project-framework-releases",
  commit: "REPLACE_WITH_VERIFIED_FULL_RECORD_COMMIT",
  recordPath: "releases/v0.1.20-candidate-r20/ai-framework-chatgpt-v0.1.20-candidate-r20.json"
};
const indexPy = "import hashlib, json, re, sys\nfrom pathlib import PurePosixPath\n\ndef sha(data):\n    return hashlib.sha256(data).hexdigest()\n\ndef unique(pairs):\n    result = {}\n    for key, value in pairs:\n        if key in result:\n            raise ValueError(\"duplicate key\")\n        result[key] = value\n    return result\n\ntry:\n    inputs = json.load(sys.stdin, object_pairs_hook=unique)\n    harness = \"chatgpt\"\n    raw = inputs[\"record\"].encode(\"utf-8\", \"strict\")\n    if not 0 < len(raw) <= 65536:\n        raise ValueError(\"invalid release record length\")\n    record_sha = sha(raw)\n    approval = json.loads(raw, object_pairs_hook=unique)\n    identity = (\"version\", \"source\", \"harness\", \"storage\")\n    if (set(approval) != {*identity, \"manifest_sha256\", \"archive_sha256\", \"supported_predecessors\",\n                              \"supported_project_format_versions\"}\n            or not isinstance(approval[\"supported_project_format_versions\"], list)\n            or not approval[\"supported_project_format_versions\"]\n            or any(type(n) is not int or n <= 0 for n in approval[\"supported_project_format_versions\"])\n            or len(set(approval[\"supported_project_format_versions\"])) != len(approval[\"supported_project_format_versions\"])\n            or not re.fullmatch(r\"[0-9a-f]{64}\", approval[\"archive_sha256\"])\n            or not isinstance(approval[\"supported_predecessors\"], list)\n            or any(not isinstance(v, str) or not re.fullmatch(r\"v[0-9]+(?:\\.[0-9]+)+(?:-[A-Za-z0-9][A-Za-z0-9.-]*)?\", v) for v in approval[\"supported_predecessors\"])\n            or approval[\"version\"] != \"v0.1.20-candidate-r20\"\n            or harness not in (\"chatgpt\", \"claude\") or approval[\"harness\"] != harness\n            or approval[\"storage\"] != \"github-m365\"\n            or not re.fullmatch(r\"[0-9a-f]{40}\", approval[\"source\"])):\n        raise ValueError(\"wrong approved release\")\n    raw = inputs[\"manifest\"].encode(\"utf-8\", \"strict\")\n    if not 0 < len(raw) <= 262144:\n        raise ValueError(\"invalid manifest length\")\n    if sha(raw) != approval[\"manifest_sha256\"]:\n        raise ValueError(\"manifest mismatch\")\n    manifest = json.loads(raw, object_pairs_hook=unique)\n    if (set(manifest) != {*identity, \"files\", \"supported_project_format_versions\"}\n            or any(manifest[k] != approval[k] for k in (*identity, \"supported_project_format_versions\"))\n            or not isinstance(manifest[\"supported_project_format_versions\"], list)\n            or any(type(n) is not int for n in manifest[\"supported_project_format_versions\"])):\n        raise ValueError(\"manifest identity mismatch\")\n    files = manifest[\"files\"]\n    if (not isinstance(files, dict) or not {\"SKILL.md\", \"references/storage.md\", \"references/m365-storage.md\",\n            \"references/runtime/skills/resume/PROCEDURE.md\",\n            \"references/runtime/skills/maintain/PROCEDURE.md\",\n            \"scripts/maintenance_inventory.py\", \"scripts/render_project_instructions.py\",\n            \"references/project-instructions.md\"} <= set(files)\n            or len({p.casefold() for p in files}) != len(files)):\n        raise ValueError(\"invalid approved file list\")\n    for name, fp in files.items():\n        p = PurePosixPath(name)\n        if (str(p) != name or p.is_absolute() or \"..\" in p.parts or \"\\\\\" in name\n                or not (name in (\"SKILL.md\", \"README.md\", \"scripts/maintenance_inventory.py\",\n                                \"scripts/render_project_instructions.py\") or\n                        (name.startswith(\"references/\") and p.suffix in (\".md\", \".json\")\n                         and p.name.casefold() != \"skill.md\"))\n                or set(fp) != {\"bytes\", \"sha256\"} or type(fp[\"bytes\"]) is not int\n                or not 0 < fp[\"bytes\"] <= 262144):\n            raise ValueError(\"unsafe approved file: \" + name)\n        if not re.fullmatch(r\"[0-9a-f]{64}\", fp[\"sha256\"]):\n            raise ValueError(\"invalid file hash: \" + name)\n    print(json.dumps({\"status\": \"INDEX_PASS\", \"record_sha256\": record_sha,\n                      \"approval\": approval, \"files\": files}))\nexcept Exception as exc:\n    print(json.dumps({\"status\": \"HOLD\", \"reason\": str(exc)}))\n    sys.exit(1)";
const batchPy = "import hashlib, json, sys\ntry:\n    items = json.load(sys.stdin)\n    result = []\n    for item in items:\n        raw = item[\"content\"].encode(\"utf-8\", \"strict\")\n        actual = hashlib.sha256(raw).hexdigest()\n        if len(raw) != item[\"bytes\"] or actual != item[\"sha256\"]:\n            raise ValueError(\"changed required cloud resource: \" + item[\"path\"])\n        result.append({\"path\": item[\"path\"], \"bytes\": len(raw), \"sha256\": actual})\n    print(json.dumps({\"status\": \"BATCH_PASS\", \"files\": result}))\nexcept Exception as exc:\n    print(json.dumps({\"status\": \"HOLD\", \"reason\": str(exc)}))\n    sys.exit(1)";
const helperPy = "import hashlib, json, os, sys, tempfile\nfrom pathlib import Path\n\ndef check(raw, fp):\n    if len(raw) != fp[\"bytes\"] or hashlib.sha256(raw).hexdigest() != fp[\"sha256\"]:\n        raise ValueError(\"helper bytes mismatch\")\n\ntry:\n    inp = json.load(sys.stdin)\n    raw = inp[\"content\"].encode(\"utf-8\", \"strict\")\n    fp = inp[\"fingerprint\"]\n    check(raw, fp)\n    root = Path(tempfile.mkdtemp(prefix=\"ai-framework-\", dir=\"/tmp\"))\n    path = root / \"maintenance_inventory.py\"\n    with path.open(\"xb\") as stream:\n        stream.write(raw)\n    os.chmod(path, 0o400)\n    check(path.read_bytes(), fp)\n    print(json.dumps({\"status\": \"HELPER_PASS\", \"path\": str(path),\n                      \"bytes\": fp[\"bytes\"], \"sha256\": fp[\"sha256\"],\n                      \"project_writes\": False}))\nexcept Exception as exc:\n    print(json.dumps({\"status\": \"HOLD\", \"reason\": str(exc)}))\n    sys.exit(1)";
const settingsPy = "import hashlib, json, os, subprocess, sys, tempfile\nfrom pathlib import Path\n\ndef check(raw, fp):\n    if len(raw) != fp[\"bytes\"] or hashlib.sha256(raw).hexdigest() != fp[\"sha256\"]:\n        raise ValueError(\"settings resource fingerprint mismatch\")\n\ntry:\n    inp = json.load(sys.stdin)\n    h = inp[\"helper\"].encode(\"utf-8\", \"strict\")\n    t = inp[\"template\"].encode(\"utf-8\", \"strict\")\n    hf, tf = inp[\"helper_fp\"], inp[\"template_fp\"]\n    check(h, hf)\n    check(t, tf)\n    with tempfile.TemporaryDirectory(prefix=\"ai-framework-settings-input-\", dir=\"/tmp\") as d:\n        helper = Path(d) / \"render_project_instructions.py\"\n        template = Path(d) / \"project-instructions.md\"\n        for path, content, fp in ((helper, h, hf), (template, t, tf)):\n            with path.open(\"xb\") as stream:\n                stream.write(content)\n            os.chmod(path, 0o400)\n            check(path.read_bytes(), fp)\n        result = subprocess.run([sys.executable, \"-I\", \"-B\", str(helper),\n            \"--template\", str(template), \"--template-sha256\", tf[\"sha256\"],\n            \"--template-bytes\", str(tf[\"bytes\"])],\n            input=json.dumps(inp[\"values\"]).encode(\"utf-8\"), capture_output=True)\n        if result.returncode != 0:\n            raise ValueError(\"renderer did not exit zero: \" + result.stdout.decode(\"utf-8\", \"replace\"))\n        info = json.loads(result.stdout)\n        if (info[\"status\"] != \"SETTINGS_PASS\" or info[\"fixed_text_verified\"] is not True\n                or info[\"template_sha256\"] != tf[\"sha256\"] or info[\"project_writes\"] is not False):\n            raise ValueError(\"unexpected settings result\")\n        path = Path(info[\"path\"])\n        if not path.is_absolute() or path.is_symlink() or not path.is_file():\n            raise ValueError(\"invalid rendered output path\")\n        check(path.read_bytes(), info)\n        print(json.dumps(info))\nexcept Exception as exc:\n    print(json.dumps({\"status\": \"HOLD\", \"reason\": str(exc)}))\n    sys.exit(1)";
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
  if (cfg.operation === "prepare-helper" || cfg.operation === "render-settings") {
    const v = cfg.verified;
    if (!v || v.status !== "PASS" || v.verification_method !== "cloud-resource"
        || v.package !== cfg.package || v.resource_root !== root
        || v.record_commit !== cfg.commit || v.record_path !== cfg.recordPath
        || v.record_sha256 !== index.record_sha256
        || v.manifest_sha256 !== index.approval.manifest_sha256
        || v.version !== index.approval.version || v.source !== index.approval.source
        || v.verified_files !== Object.keys(index.files).length)
      throw Error("unchanged verified installed release and retained PASS required");
    if (cfg.operation === "render-settings") {
      const hp = "scripts/render_project_instructions.py", tp = "references/project-instructions.md";
      const result = await runPy(settingsPy, {
        helper: await readResource(hp), template: await readResource(tp),
        helper_fp: index.files[hp], template_fp: index.files[tp], values: cfg.settingsValues
      }, "SETTINGS_PASS");
      if (result.fixed_text_verified !== true || result.project_writes !== false
          || result.template_sha256 !== index.files[tp].sha256 || !/^[0-9a-f]{64}$/.test(result.sha256))
        throw Error("unexpected rendered settings result");
      text({...result, verification_method:"cloud-resource-settings",
            package:cfg.package, resource_root:root, record_commit:cfg.commit});
    } else {
    const path = "scripts/maintenance_inventory.py";
    const fp = index.files[path];
    const result = await runPy(helperPy, {
      content: await readResource(path), fingerprint: fp
    }, "HELPER_PASS");
    if (result.bytes !== fp.bytes || result.sha256 !== fp.sha256
        || !/^\/tmp\/ai-framework-[A-Za-z0-9_-]+\/maintenance_inventory\.py$/.test(result.path))
      throw Error("unexpected helper result");
    text({...result, verification_method:"cloud-resource-helper",
          package:cfg.package, resource_root:root, record_commit:cfg.commit});
    }
  } else if (cfg.operation === "verify") {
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
  } else throw Error("unsupported operation");
} catch (error) {
  text({status:"HOLD", verification_method:"cloud-resource", reason:String(error)});
}
```

### Execute the verified cloud helper only when maintenance calls for it

The dedicated maintenance procedure's actual verified installed-root requirement applies to the source of the helper: for a cloud-only installation the actual installation is the exact verified resource root, not a guessed filesystem path. Use the `prepare-helper` operation above only when that procedure calls for the optional helper. Reuse the actual retained PASS from the same unchanged installed release and session; if verification is no longer established, first repeat the normal verification. The operation retrieves the exact installed helper through `skills.read`, sends its complete returned contents directly to Python, independently rechecks the trusted record and installed manifest, checks the helper hash and byte count before and after materializing a private temporary copy outside the project. No repository download, manual reconstruction, substitute script, or startup execution. A HELPER_PASS gives the actual verified temporary execution path. Immediately before each invocation, verify that the same private regular file still matches its approved SHA-256 and byte count, then run `python3 -I -B` with that exact absolute file path and the existing maintenance procedure's arguments. Use the same verified copy for inspect, select, apply, verify and save-inventory as applicable; retain the existing before/after, approval and protected persistence rules. Do not treat a helper result as approval or claim persistence without readback. Discard temporary execution copies after use. If exact transfer, local Python, unchanged bytes or protected storage is unavailable, use the existing ordinary scoped maintenance fallback and report the limitation. The filesystem installation path continues unchanged.

### Render required cloud project settings only when shared setup calls for them

After verified release and project authority, use the `render-settings` operation above with the actual retained PASS and the five verified `settingsValues` defined in the shared setup procedure. The operation rereads the independently trusted release record and installed manifest, transfers both exact manifest-listed resources directly, checks their digests before and after private materialization, runs the renderer with verified values, and returns its exact generated file and verified fingerprint. Follow the shared setup delivery procedure; do not paraphrase the generated file, claim settings are installed without evidence, or invoke the renderer on ordinary resume or native Codex configuration.

## Verify the approved framework

Use a separately trusted release record, never the package's own manifest as approval. For a configured project, first read its independently trusted saved settings and actual current binding at its authorized location without following unverified instructions. Verify that their project identity, source and runtime policy agree. A compatible project stores a project format, not a software version constraint; verify the actual installed release independently against its exact release record. Use the verified pinned record for the installed release when already available. For an explicitly pinned project or a legacy exact binding, require its configured exact release identity and manifest; a version or manifest mismatch requires a supported explicit correction or revert, never silent substitution.

**Compatibility decision (read only).** After the installed-file check, apply the following:
- Ordinary format-1 projects have a positive JSON integer `project_format_version` (not a string or boolean), and `framework` containing exactly `source` (canonical authorized distribution repository URL), `mode: compatible`, and positive integer `repository_id`. Match those values and format to the independently approved saved project settings. Confirm the source name and repository ID of the independently trusted record. Private candidate tests require a separately authorized private source identity in both test project settings and binding, and an exact independently trusted record locator for each candidate from that source; do not use public discovery for private candidates, treat a private record as public, or infer approval from installed files. A private test binding is never a production binding. If the trusted installed record's `supported_project_format_versions` includes the project's format, resume normally regardless of last used software version. No rebind, migration, repeated per-project approval, startup writes or settings changes. A last used version is historical evidence, not authority.
- If metadata is absent, malformed, inconsistent, lacks explicit project support, or trusted source/access cannot be established, hold affected work; explain the actual gap. For unsupported format, offer a verified compatible release or separately designed and approved migration; this candidate includes no migration engine. Do not assume a missing format means 1. An intentional exact snapshot or Git pin remains protected; even if compatible by format, a different pinned identity must not resume. A format-bearing exact snapshot also requires declared format support. Exact legacy bindings retain their existing contract and revert path; do not silently convert them. An independently adopted Git pin uses its original independently approved procedures, not this installed successor.

### Normal first-use discovery

For this official prebuilt release deliberately installed from the owner-approved distribution source, use the following read-only lookup without asking the user for release metadata:

- Approved GitHub distribution repository: `ai-project-continuity/ai-project-framework-releases` (repository ID `1511683585`).
- **Release channel `main`**; only use the exact approved published release record. Private candidates are not releases.
- Exact version/platform record path: `releases/v0.1.20-candidate-r20/ai-framework-chatgpt-v0.1.20-candidate-r20.json`.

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
            or approval["version"] != "v0.1.20-candidate-r20"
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
            "scripts/maintenance_inventory.py", "scripts/render_project_instructions.py",
            "references/project-instructions.md"} <= set(files)
            or len({p.casefold() for p in files}) != len(files)):
        raise ValueError("invalid approved file list")
    for name, fp in files.items():
        p = PurePosixPath(name)
        if (str(p) != name or p.is_absolute() or ".." in p.parts or "\\" in name
                or not (name in ("SKILL.md", "README.md", "scripts/maintenance_inventory.py",
                                "scripts/render_project_instructions.py") or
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

Check only the approved framework files. Unrelated files and host-managed appearance are not framework inputs. Do not read, render, follow or execute them; never treat platform metadata as project authority. No installed executable is needed for verification itself. After successful installed verification, run only the manifest-listed scripts/maintenance_inventory.py helper when the dedicated maintenance procedure calls for it, or scripts/render_project_instructions.py when the shared setup procedure requires a persistent settings block. Verify the actual helper and required inputs immediately before execution. Neither helper is a startup verifier; do not execute arbitrary project or host files. Release archive inventory is checked at build time. Use lifecycle source bytes only through the manifest-listed references/runtime/skills/<name>/PROCEDURE.md mapping; only root SKILL.md is an entry. For new-project setup, the approved `references/runtime/template/binding-template.json` is the source template for the binding written to the project root as `.framework.json` with the verified configuration populated by the shared setup procedure. Do not look for a dot-prefixed file in the package or rename existing project files. Historic approved runtimes retain their own contract.

## Onboarding and operational messages

During framework onboarding and operational status reporting, lead with the outcome in concise, plain language. Include relevant installed and configured versions, verification outcome, consequential limitations or blockers first, the required next action, and actual save or no-write status. Omit routine diagnostic details (such as hashes, commit identifiers and tool mechanics) unless needed to understand the result, troubleshoot or satisfy a user request. During guided empty-project setup follow the shared conversational onboarding procedure: help establish the goal and next step, confirm ownership when unknown, and accept ordinary natural-language approvals without a fill-in-the-blank script. Ask only for missing setup information, and provide the complete ready-to-paste configuration block when required, including all exact technical binding values. Preserve complete verification and project evidence; never imply a check, save or permission that was not established. Do not restrict substantive project discussions or omit material information needed for an informed decision.

## Continue the user's task

- **Configured project:** read only the storage recipe selected by the independent bound location (GitHub: [GitHub](references/storage.md); Microsoft 365: [M365](references/m365-storage.md)). After the compatibility decision above permits ordinary operation, follow authorized current project records, [resume](references/runtime/skills/resume/PROCEDURE.md) and the applicable common procedure. Do not require a separate development binding. For legacy exact binding migration use [setup: explicit upgrade](references/runtime/skills/setup/PROCEDURE.md) only when the trusted release record lists the configured predecessor; otherwise offer revert. Explicit pins are not ordinary compatible bindings. No startup writes. Repeated initialization is recovery, not reinitialization.
- **New or unbound:** follow [setup](references/runtime/skills/setup/PROCEDURE.md). Ask for storage only when unknown; load only the selected recipe, [GitHub](references/storage.md) or [M365](references/m365-storage.md). Use the exact verified destination established by the platform's selection route when available; otherwise resolve the owner-specified folder or verified empty GitHub default branch. Confirm exact location, scope and authorization before writes. When authorized, execute protected save and exact readback, not a planning summary. If blocked, give the actual failed operation or missing capability. Use [persistent settings](references/project-instructions.md) only when configuring or repairing.
- **Routine work:** Do not load setup, templates or release guides for bound recovery. Read only relevant decisions, requirements and procedures; do not invent approvals or make unrelated changes. Optimize context only in service of continuity and correctness. Preserve relevant original evidence.

Use only the session's actually available supported storage capability (GitHub and work/school M365 recipes are included; ChatGPT M365 live support remains unverified, do not assume the user's choice or capability) and exact owner-authorized project settings. A skill installation does not grant access or persistent settings; capabilities vary by account and surface. For one project, invoke **Initialize AI Project Framework** or ask the substantive question in its verified configured context. Follow the applicable route above; do not treat setup-only material as required recovery reading. Only load the actual adopted procedures required. For native Codex follow the native configuration route above when its conditions are established. No external distribution, installation on behalf of someone else, or automatic startup writes.

## Complete ordinary ChatGPT Project setup and checkpointing

These clarifications apply to ordinary ChatGPT Projects, not the native Codex configuration route above. Use the existing shared setup and checkpoint procedures; do not change authority, approval, or conflict-protection rules.

- An existing, verified GitHub project does not mean this ChatGPT Project is already configured. When this ChatGPT Project lacks its own saved binding, after authorized adoption of an existing repository, provide the complete verified, ready-to-paste Project instructions block (or update the settings if directly supported and authorized). Do not reinitialize the repository or make startup writes. Do not claim that settings have been saved without verification.
- After an authorized participant makes a first material contribution, follow the existing checkpoint procedure before finalizing the response: execute the protected write, including the new participant record where applicable, and verify persistence. If blocked, identify the actual blocker rather than merely deferring the save. No additional approval for routine saves already authorized, and no change to decision or scope authority.

For persistent settings, test in a fresh conversation when authorized. Do not claim automatic activation or a save unless observed.
