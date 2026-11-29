#!/usr/bin/env python3
"""Deterministic label dependency index: where each \\label is defined and every place it is referenced.

Writes scratch/label-index.md (git-ignored). Read-only on chapters/. Pointers only - an index entry is a place to
read, never evidence; the passage itself must still be read in full (CLAUDE.md source-reading protocol).

Usage:
    python scripts/label_index.py                 -- rebuild scratch/label-index.md
    python scripts/label_index.py ass:EE def:x    -- print definition + reference sites for the given labels
    python scripts/label_index.py --prefix ass:   -- print every label with that prefix and its use count
    python scripts/label_index.py --unused        -- labels defined but never referenced
"""
import hashlib
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
files = sorted((root / "chapters").rglob("*.tex"), key=lambda p: p.as_posix())
REF = re.compile(r"\\(?:ref|eqref|autoref|cref|Cref|pageref|nameref)\{([^}]+)\}")
LAB = re.compile(r"\\label\{([^}]+)\}")
SEC = re.compile(r"\\(chapter|section|subsection|paragraph)\*?\{([^}]*)")


def build():
    defs, refs = {}, {}
    h = hashlib.sha256()
    for path in files:
        data = path.read_bytes()
        h.update(path.relative_to(root).as_posix().encode() + data)
        sec = ""
        for n, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            m = SEC.search(line)
            if m:
                sec = m.group(2)[:60]
            where = "%s:%d" % (path.relative_to(root).as_posix(), n)
            for lab in LAB.findall(line):
                defs.setdefault(lab, []).append(where)
            for grp in REF.findall(line):
                for lab in grp.split(","):
                    refs.setdefault(lab.strip(), []).append((where, sec))
    return defs, refs, h.hexdigest()[:16]


def show(lab, defs, refs):
    print("%s  defined: %s" % (lab, ", ".join(defs.get(lab, ["UNDEFINED"]))))
    for where, sec in refs.get(lab, []):
        print("    used %s  [%s]" % (where, sec))


def main(argv):
    defs, refs, chash = build()
    if "--unused" in argv:
        for lab in sorted(defs):
            if lab not in refs:
                print(lab, defs[lab][0])
        return 0
    if "--prefix" in argv:
        pre = argv[argv.index("--prefix") + 1]
        for lab in sorted(l for l in defs if l.startswith(pre)):
            print("%-40s %3d uses  %s" % (lab, len(refs.get(lab, [])), defs[lab][0]))
        return 0
    if len(argv) > 1:
        for lab in argv[1:]:
            show(lab, defs, refs)
        return 0
    out = ["# Label index", "", "content-hash: %s (sha256 of chapters/**/*.tex, first 16 hex)" % chash,
           "labels: %d, referenced: %d, undefined-but-referenced: %d, duplicates: %d" % (
               len(defs), sum(1 for l in defs if l in refs), sum(1 for l in refs if l not in defs),
               sum(1 for l in defs if len(defs[l]) > 1)), ""]
    bad = sorted(l for l in refs if l not in defs)
    if bad:
        out += ["## Referenced but undefined"] + ["- %s at %s" % (l, refs[l][0][0]) for l in bad] + [""]
    out.append("## Labels (definition; then each reference site with its enclosing heading)")
    for lab in sorted(defs):
        out.append("- `%s` %s (%d uses)" % (lab, ", ".join(defs[lab]), len(refs.get(lab, []))))
        for where, sec in refs.get(lab, []):
            out.append("    - %s [%s]" % (where, sec))
    dest = root / "scratch" / "label-index.md"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("LABEL INDEX written: %s (%d labels, content-hash %s)" % (dest.relative_to(root).as_posix(), len(defs), chash))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
