"""Proposal 354 verification: F-24 (c_star) and F-13 (appendix universal) in ch17.

Read-only. Prints measurements. Run:
    python -I proposals/354-ch17-self-description-accuracy/verify_354.py
"""
import os
import re
import sys
import hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = []


def emit(s=""):
    OUT.append(s)
    print(s)


# ---------------------------------------------------------------- file inventory
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "build", "out", "node_modules"}
MANUSCRIPT_TOP = ("chapters", "frontmatter", "figs", "bib")


def all_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in filenames:
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, ROOT).replace("\\", "/")
            out.append(rel)
    return sorted(out)


def read_lines(rel):
    p = os.path.join(ROOT, rel)
    with open(p, "rb") as f:
        b = f.read()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        return None, b
    return t.split("\r\n") if "\r\n" in t else t.split("\n"), b


files = all_files()
emit("REPO ROOT: " + ROOT)
emit("TOTAL FILES WALKED (excluding hidden/build dirs): %d" % len(files))

tex_files = [f for f in files if f.endswith(".tex")]
emit("FILES ENDING .tex: %d" % len(tex_files))

ms_tex = [f for f in tex_files if f.split("/")[0] in MANUSCRIPT_TOP or f == "namcg-book7.tex"]
prop_tex = [f for f in tex_files if f.split("/")[0] == "proposals"]
other_tex = [f for f in tex_files if f not in ms_tex and f not in prop_tex]
emit("  manuscript .tex (chapters/ frontmatter/ figs/ bib/ + root book): %d" % len(ms_tex))
emit("  proposals/ .tex (NOT manuscript): %d" % len(prop_tex))
emit("  other .tex: %d %s" % (len(other_tex), other_tex[:10]))

# guard: a check that parsed nothing must not report success
assert len(ms_tex) > 20, "manuscript .tex inventory too small; check path logic"
assert len(prop_tex) > 100, "proposal .tex inventory too small; check path logic"

emit()
emit("=" * 72)
emit("PART 1 - F-24: every c_star occurrence in the repository")
emit("=" * 72)

# broad symbol patterns for "c star"
PATS = [
    ("c_\\star", r"c_\\star"),
    ("c_{\\star}", r"c_\{\\star\}"),
    ("c_\\ast", r"c_\\ast"),
    ("c^{\\star}", r"c\^\{?\\star\}?"),
    ("cstar (word)", r"(?i)c\s*_?\s*star"),
    ("c_star literal", r"c_star"),
]

hits = {}
for rel in files:
    lines, raw = read_lines(rel)
    if lines is None:
        continue
    for i, ln in enumerate(lines, 1):
        for name, pat in PATS:
            for m in re.finditer(pat, ln):
                hits.setdefault(rel, []).append((i, name, m.start(), ln.strip()))

emit()
emit("--- Occurrences of any 'c star' symbol pattern, by file ---")
total = 0
for rel in sorted(hits):
    tot = len(hits[rel])
    total += tot
    cls = "MANUSCRIPT" if rel in ms_tex else ("proposal" if rel.startswith("proposals/") else "OTHER")
    emit("[%s] %-55s %d hits" % (cls, rel, tot))
emit("TOTAL 'c star' pattern hits repository-wide (all file types): %d" % total)
assert total > 0, "pattern set matched nothing - broken"

emit()
emit("--- FULL CONTEXT of every c_star hit inside MANUSCRIPT files ---")
ms_hits_total = 0
for rel in sorted(hits):
    if rel not in ms_tex:
        continue
    lines, _ = read_lines(rel)
    for (i, name, col, _s) in hits[rel]:
        ms_hits_total += 1
        emit("%s L%d  (%s)" % (rel, i, name))
        emit("    RAW: %r" % lines[i - 1])
emit("MANUSCRIPT 'c star' hits total: %d" % ms_hits_total)

emit()
emit("--- TEST 1: does the string 'c_\\star=1' occur ANYWHERE in the repo? ---")
needle = "c_\\star=1"
found = []
for rel in files:
    lines, raw = read_lines(rel)
    if lines is None:
        continue
    for i, ln in enumerate(lines, 1):
        if needle in ln:
            found.append((rel, i, ln.strip()))
emit("needle (no spaces): %r -> %d hits" % (needle, len(found)))
for rel, i, ln in found:
    emit("    %s L%d: %s" % (rel, i, ln[:150]))

# a spaced / braced variant
needle2 = "c_\\star = 1"
found2 = []
for rel in files:
    lines, raw = read_lines(rel)
    if lines is None:
        continue
    for i, ln in enumerate(lines, 1):
        if needle2 in ln:
            found2.append((rel, i, ln.strip()))
emit("needle (spaced)    : %r -> %d hits" % (needle2, len(found2)))
for rel, i, ln in found2:
    emit("    %s L%d: %s" % (rel, i, ln[:150]))

emit()
emit("--- TEST 2: every line that assigns a NUMERIC value to c_star anywhere ---")
assign = re.compile(r"c_\\star\s*(=|\\equiv|:)\s*(-?\d|[0-9])")
nhits = 0
for rel in files:
    lines, raw = read_lines(rel)
    if lines is None:
        continue
    for i, ln in enumerate(lines, 1):
        if assign.search(ln):
            nhits += 1
            emit("    NUMERIC ASSIGN %s L%d: %s" % (rel, i, ln.strip()[:150]))
emit("numeric-assignment lines repository-wide: %d" % nhits)
emit("  (each such line is listed above; a bare 'c_\\star=1' inside prose is listed too)")

emit()
emit("--- TEST 3: every line anywhere mentioning 1/(2\\pi) or /2\\pi next to c_star or g_s ---")
p2 = re.compile(r"(c_\\star|g_s)\S*\s*.{0,40}(2\\pi)")
for rel in files:
    lines, raw = read_lines(rel)
    if lines is None or not rel.startswith(("chapters/", "bib/", "frontmatter/")):
        continue
    for i, ln in enumerate(lines, 1):
        if p2.search(ln):
            emit("    %s L%d: %s" % (rel, i, ln.strip()[:150]))

emit()
emit("=" * 72)
emit("PART 2 - F-13: the appendix universal at ch17 L808-L809")
emit("=" * 72)

appchaps = sorted([f for f in ms_tex if re.match(r"chapters/app[A-L]", f)])
emit("Appendix chapter files (chapters/app[A-L]*.tex): %d" % len(appchaps))
for a in appchaps:
    lines, _ = read_lines(a)
    emit("    %-45s L1: %s" % (a, lines[0][:110] if lines else "?"))

# count of \chapter in each
nch = 0
for a in appchaps:
    lines, _ = read_lines(a)
    k = sum(1 for ln in lines if ln.startswith("\\chapter"))
    nch += k
    emit("    %-45s \\chapter count = %d" % (a, k))
emit("TOTAL \\chapter across appA-appL files: %d" % nch)
assert nch == len(appchaps), "chapter-count mismatch; inspect"

emit()
emit("--- ch17 bridge section, L799-L811 verbatim (the enumeration under test) ---")
c17, _ = read_lines("chapters/ch17-agenda.tex")
for i in range(799, 812):
    emit("ch17 L%d: %r" % (i, c17[i - 1]))
emit("ch17-agenda.tex total lines: %d" % len(c17))

emit()
emit("--- appE ass:sqrt-mod block, L158-L195 ---")
appE, _ = read_lines("chapters/appE-rar-bridge.tex")
for i in range(158, min(196, len(appE) + 1)):
    emit("appE L%d: %s" % (i, appE[i - 1]))

emit()
emit("--- appL L1-L25 ---")
appL, _ = read_lines("chapters/appL-coupling.tex")
for i in range(1, min(26, len(appL) + 1)):
    emit("appL L%d: %s" % (i, appL[i - 1]))

emit()
emit("--- Does ch17 cite ass:sqrt-mod anywhere? ---")
for i, ln in enumerate(c17, 1):
    if "sqrt-mod" in ln:
        emit("ch17 L%d: %s" % (i, ln.strip()))

emit()
emit("--- appE L246-L256 (c_star fixed by the calculation) ---")
for i in range(246, 257):
    emit("appE L%d: %s" % (i, appE[i - 1]))

emit()
emit("--- appH c_star context (NOTE: current line numbers; verify report cited 11350/11352) ---")
appH, _ = read_lines("chapters/appH-microscopic-proofs.tex")
emit("appH total lines: %d" % len(appH))
for i, ln in enumerate(appH, 1):
    if "c_\\star" in ln:
        for j in range(max(1, i - 3), min(len(appH), i + 2) + 1):
            emit("appH L%d: %s" % (j, appH[j - 1]))
        emit("    ...")

emit()
emit("=" * 72)
emit("PART 3 - hash / line-count record of the three files touched")
emit("=" * 72)
for rel in ["chapters/ch17-agenda.tex", "chapters/appE-rar-bridge.tex",
            "chapters/appL-coupling.tex", "chapters/appH-microscopic-proofs.tex"]:
    with open(os.path.join(ROOT, rel), "rb") as f:
        b = f.read()
    crlf = b.count(b"\r\n")
    bare = len(re.findall(rb"(?<!\r)\n", b))
    emit("%-45s bytes=%d sha1=%s CRLF=%d bareLF=%d" %
         (rel, len(b), hashlib.sha1(b).hexdigest(), crlf, bare))

emit()
emit("GUARD: emitted %d lines; %d c_star pattern hits; %d appchapters" %
     (len(OUT), total, len(appchaps)))
assert total > 0 and len(appchaps) == 12, "guard failed"

with open(os.path.join(os.path.dirname(__file__), "verify_354.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(OUT) + "\n")