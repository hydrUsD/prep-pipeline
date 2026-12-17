#!/usr/bin/env python3
"""
list_catalog.py — Routing-Helfer für prep-pipeline.

Durchsucht ein oder mehrere Verzeichnisse nach Skills (SKILL.md) und gibt deren
Name + Beschreibung als Markdown-Tabelle aus. Damit lässt sich der vollständige
Katalog der Plugins academic-research und education-agent-skills (oder beliebiger
anderer) programmatisch sichten — als Grundlage für die Skill-Auswahl in Phase 1.

Keine externen Abhängigkeiten. Pfade werden als Argumente übergeben (nie hardcodieren).

Beispiel:
    python3 list_catalog.py /pfad/zu/academic-research /pfad/zu/education-agent-skills
    python3 list_catalog.py --grep join /pfad/zu/plugins      # nur passende Skills
"""
import argparse
import os
import sys


def parse_frontmatter(path):
    """Liest name + description aus dem YAML-Frontmatter einer SKILL.md."""
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError:
        return None, None
    if not text.lstrip().startswith("---"):
        return None, None
    body = text.lstrip()[3:]
    end = body.find("\n---")
    if end == -1:
        return None, None
    fm = body[:end]

    name, desc, in_desc, desc_lines = None, None, False, []
    for line in fm.splitlines():
        stripped = line.strip()
        if in_desc:
            # Folded/Block-Scalar-Zeilen sind eingerückt; sonst Ende der description.
            if line.startswith((" ", "\t")) and stripped:
                desc_lines.append(stripped)
                continue
            in_desc = False
        if stripped.startswith("name:"):
            name = stripped[5:].strip().strip("\"'")
        elif stripped.startswith("description:"):
            rest = stripped[12:].strip()
            if rest in (">", "|", ">-", "|-", ">+", "|+"):
                in_desc = True
            elif rest:
                desc = rest.strip("\"'")
    if desc is None and desc_lines:
        desc = " ".join(desc_lines)
    return name, desc


def find_skills(roots):
    seen = set()
    for root in roots:
        for dirpath, _dirs, files in os.walk(root):
            if "SKILL.md" in files:
                p = os.path.join(dirpath, "SKILL.md")
                name, desc = parse_frontmatter(p)
                if not name:
                    name = os.path.basename(dirpath)
                if name in seen:
                    continue
                seen.add(name)
                yield name, (desc or "").replace("|", "/").strip()


def main():
    ap = argparse.ArgumentParser(description="Skill-Katalog als Markdown-Tabelle ausgeben.")
    ap.add_argument("roots", nargs="+", help="Verzeichnis(se), die nach SKILL.md durchsucht werden")
    ap.add_argument("--grep", default=None, help="nur Skills, deren Name/Beschreibung den Begriff enthält")
    args = ap.parse_args()

    rows = sorted(find_skills(args.roots), key=lambda r: r[0])
    if args.grep:
        q = args.grep.lower()
        rows = [r for r in rows if q in r[0].lower() or q in r[1].lower()]

    if not rows:
        print("Keine Skills gefunden.", file=sys.stderr)
        return 1

    print("| Skill | Beschreibung |")
    print("|---|---|")
    for name, desc in rows:
        if len(desc) > 240:
            desc = desc[:237] + "..."
        print(f"| `{name}` | {desc} |")
    print(f"\n_{len(rows)} Skills._")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
