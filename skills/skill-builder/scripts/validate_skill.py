#!/usr/bin/env python3
"""Validate an Agent Skills folder. Zero dependencies (Python stdlib only).

Usage:
    python3 validate_skill.py <path-to-skill-folder>

Checks (based on the Agent Skills open standard, https://agentskills.io):
  1. SKILL.md exists in the folder
  2. Frontmatter is present and parseable (simple key: value lines)
  3. `name` matches the folder name
  4. `name` format: 1-64 chars, lowercase letters/digits/hyphens,
     no leading/trailing/consecutive hyphens
  5. `description` present, non-empty, <= 1024 characters
  6. SKILL.md body (after frontmatter) is under 500 lines
  7. Every references/... or assets/... file mentioned in SKILL.md exists

Prints PASS/FAIL per check. Exit code 0 if all pass, 1 otherwise.
"""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_RE = re.compile(r"(?:references|assets|scripts)/[A-Za-z0-9_.\-/]+")

results = []


def check(label, ok, detail=""):
    results.append(ok)
    status = "PASS" if ok else "FAIL"
    line = f"[{status}] {label}"
    if detail:
        line += f" — {detail}"
    print(line)
    return ok


def parse_frontmatter(text):
    """Return (dict, body) or (None, text) if no valid frontmatter block."""
    if not text.startswith("---"):
        return None, text
    lines = text.splitlines()
    # first line is ---, find closing ---
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm_lines = lines[1:i]
            body = "\n".join(lines[i + 1:])
            data = {}
            current_key = None
            for raw in fm_lines:
                if not raw.strip():
                    continue
                # continuation of a folded/literal value
                if raw[0] in " \t" and current_key:
                    data[current_key] = (data[current_key] + " " + raw.strip()).strip()
                    continue
                m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
                if m:
                    current_key = m.group(1)
                    value = m.group(2).strip().strip('"').strip("'")
                    data[current_key] = value
                else:
                    current_key = None
            return data, body
    return None, text


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 validate_skill.py <path-to-skill-folder>")
        return 2
    folder = Path(argv[1]).expanduser().resolve()
    print(f"Validating: {folder}\n")

    if not check("Skill folder exists", folder.is_dir(), str(folder)):
        print("\nResult: FAIL (folder not found)")
        return 1

    skill_md = folder / "SKILL.md"
    if not check("SKILL.md exists", skill_md.is_file()):
        print("\nResult: FAIL (no SKILL.md, cannot continue)")
        return 1

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm, body = parse_frontmatter(text)
    if not check("Frontmatter present and parseable", fm is not None):
        print("\nResult: FAIL (fix frontmatter first)")
        return 1

    name = fm.get("name", "")
    check("Frontmatter has `name`", bool(name), name or "missing")
    check("`name` matches folder name", name == folder.name,
          f"name={name!r}, folder={folder.name!r}")
    check("`name` format (lowercase-hyphen, <=64 chars)",
          bool(NAME_RE.match(name)) and len(name) <= 64,
          f"{len(name)} chars" if name else "empty")

    desc = fm.get("description", "")
    check("Frontmatter has `description`", bool(desc))
    check("`description` <= 1024 chars", 0 < len(desc) <= 1024,
          f"{len(desc)} chars")
    if len(desc) > 500:
        print("       note: description over ~500 chars; some chat surfaces "
              "truncate earlier — front-load trigger keywords.")

    body_lines = len(body.splitlines())
    check("Body under 500 lines", body_lines < 500, f"{body_lines} lines")

    # Referenced files must exist (strip trailing punctuation from matches)
    refs = sorted({r.rstrip(".,;:)`\"'") for r in REF_RE.findall(text)})
    if refs:
        missing = [r for r in refs if not (folder / r).exists()]
        check(f"Referenced files exist ({len(refs)} referenced)",
              not missing,
              "missing: " + ", ".join(missing) if missing else "all present")
    else:
        check("Referenced files exist (none referenced)", True)

    passed = sum(results)
    total = len(results)
    print(f"\nResult: {'PASS' if all(results) else 'FAIL'} "
          f"({passed}/{total} checks passed)")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
