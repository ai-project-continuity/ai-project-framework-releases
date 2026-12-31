"""Render the verified persistent-settings template; no network or project writes.

The caller establishes actual project facts and permissions and independently
verifies the installed manifest and helper. This program verifies the supplied
template fingerprint again and changes only its five designated fields.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile

FIELDS = {
    "project_location": "[the agreed folder, repository and branch, or named snapshot and revision]",
    "initial_configuration_revision": "[verified initial configuration revision]",
    "approved_runtime": "[verified runtime URL and snapshot version, or trusted Git source and full commit]",
    "project_goal": "[the outcome the team is working toward]",
    "saving_authority": "[who may save and how, or who reviews and applies drafts when access is read-only]",
}
LABELS = (
    "Project location", "Initial configuration revision", "Approved runtime",
    "Project goal", "Saving changes",
)


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate input field")
        result[key] = value
    return result


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def render(template, values):
    """Return exact UTF-8 output, preserving every non-field byte."""
    if not isinstance(values, dict) or set(values) != set(FIELDS):
        raise ValueError("exactly five designated field values required")
    source = template.decode("utf-8", "strict")
    if re.findall(r"\[[^\]\r\n]*\]", source) != list(FIELDS.values()):
        raise ValueError("unexpected, missing, duplicate or reordered template field")
    for (key, marker), label in zip(FIELDS.items(), LABELS):
        if source.count(label + " — " + marker) != 1:
            raise ValueError("unexpected template field placement")
        value = values[key]
        if (not isinstance(value, str) or not value.strip() or value != value.strip()
                or any(ord(c) < 32 or ord(c) == 127 for c in value)
                or any(m in value for m in FIELDS.values())
                or len(value.encode("utf-8", "strict")) > 32768):
            raise ValueError("invalid field: " + key)
    # Build using original spans, not repeated replacement on mutable output.
    # Record exact spans of inserted values so duplicate values and values
    # repeated in the fixed text cannot corrupt the reverse check.
    parts, spans = [], []
    source_pos = output_pos = 0
    for key, marker in FIELDS.items():
        start = source.index(marker, source_pos)
        fixed = source[source_pos:start]
        value = values[key]
        parts.extend((fixed, value))
        output_pos += len(fixed)
        spans.append((output_pos, output_pos + len(value), marker))
        output_pos += len(value)
        source_pos = start + len(marker)
    parts.append(source[source_pos:])
    result = "".join(parts)
    reversed_text = result
    for start, end, marker in reversed(spans):
        reversed_text = reversed_text[:start] + marker + reversed_text[end:]
    if reversed_text.encode("utf-8", "strict") != template:
        raise ValueError("fixed template text changed")
    return result.encode("utf-8", "strict")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--template-sha256", required=True)
    parser.add_argument("--template-bytes", type=int, required=True)
    args = parser.parse_args()
    try:
        if (args.template.is_symlink() or not args.template.is_file()
                or not 0 < args.template_bytes <= 262144
                or not re.fullmatch(r"[0-9a-f]{64}", args.template_sha256)
                or args.template.stat().st_size != args.template_bytes):
            raise ValueError("verified regular template and fingerprint required")
        raw = args.template.read_bytes()
        if len(raw) != args.template_bytes or digest(raw) != args.template_sha256:
            raise ValueError("template fingerprint mismatch")
        values = json.load(sys.stdin, object_pairs_hook=unique)
        rendered = render(raw, values)
        root = Path(tempfile.mkdtemp(prefix="ai-framework-settings-"))
        path = root / "project-instructions.txt"
        with path.open("xb") as stream:
            stream.write(rendered)
        if path.read_bytes() != rendered:
            raise ValueError("rendered file readback mismatch")
        print(json.dumps({"status": "SETTINGS_PASS", "path": str(path.resolve()),
                          "bytes": len(rendered), "sha256": digest(rendered),
                          "template_sha256": args.template_sha256,
                          "fixed_text_verified": True, "project_writes": False}))
    except (OSError, ValueError, TypeError) as exc:
        print(json.dumps({"status": "HOLD", "reason": str(exc)}))
        sys.exit(1)


if __name__ == "__main__":
    main()
