"""354 r2 - verify the six g_s fixing sites the gatekeeper names in MAJOR-1.

READ-ONLY. Prints verbatim lines, with sha1/byte pins of every file read, and
runs the exhaustive g_s scan that decides whether "the only numerical relation
in the manuscript" is true. Writes gs_sites_354_r2.out.
"""
import hashlib
import io
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def pin(rel):
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    with open(path, "rb") as fh:
        b = fh.read()
    lines = b.split(b"\r\n")
    bare = b.count(b"\n") - b.count(b"\r\n")
    return (hashlib.sha1(b).hexdigest(), len(b), len(lines) - 1, bare,
            lines[:-1] if b.endswith(b"\r\n") else lines)


def show(rel, lo, hi, note=""):
    h, n, nl, bare, L = pin(rel)
    p("=" * 78)
    p("%s  (%d B, sha1 %s, %d CRLF lines, %d bare LF)" % (rel, n, h, nl, bare))
    if note:
        p("  note: " + note)
    for i in range(lo, min(hi, nl) + 1):
        p("  L%-6d| %s" % (i, L[i - 1]))
    return L


# ---------------------------------------------------------------- part 1
# The six sites the gatekeeper says fix g_s empirically, verbatim.
SITES = [
    ("chapters/appD-empirical.tex", 20, 20),
    ("chapters/appD-empirical.tex", 55, 55),
    ("chapters/appD-empirical.tex", 65, 65),
    ("chapters/appE-rar-bridge.tex", 184, 184),
    ("chapters/ch13-cores-galaxies.tex", 281, 281),
    ("chapters/appH-microscopic-proofs.tex", 11259, 11260),
]
p("PART 1 - the six sites review-r1.md MAJOR-1 names, plus context")
for rel, lo, hi in SITES:
    show(rel, max(1, lo - 3), min(hi + 3, 10 ** 9),
         "MAJOR-1 site(s) L%d-L%d in context" % (lo, hi))

# ---------------------------------------------------------------- part 2
# The three appE passages the corrected wording rests on.
p("=" * 78)
p("PART 2 - the appE passages the narrowed claim rests on")
show("chapters/appE-rar-bridge.tex", 172, 192,
     "L174 (the 1/2pi term), L177-178 (kappa_IR unfixed), L179-180 (working "
     "convention not fixed), L184 (g_s=g_dagger), L185-186 (does not determine "
     "g_s/kappa_IR)")
show("chapters/appE-rar-bridge.tex", 246, 252,
     "L250: g_s=c_star kappa_IR and c_star fixed by the calculation")

# ---------------------------------------------------------------- part 3
# Exhaustive g_s numeric-assignment scan over the 35 manuscript .tex files.
p("=" * 78)
p("PART 3 - exhaustive g_s scan over the manuscript .tex files")

BOOK = []
with open(os.path.join(ROOT, "namcg-book7.tex"), "rb") as fh:
    root = fh.read().decode("utf-8")
BOOK.append("namcg-book7.tex")
for m in re.finditer(r"\\include\{([^}]+)\}", root):
    BOOK.append(m.group(1) + ".tex")


def walk_tex():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames
                       if d not in (".git", "scratch", "node_modules")]
        for fn in filenames:
            if fn.endswith(".tex"):
                yield os.path.join(dirpath, fn)


msc = []
for path in walk_tex():
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    if rel.startswith(("chapters/", "frontmatter/", "figs/", "bib/")) or rel == "namcg-book7.tex":
        msc.append(rel)
p("manuscript .tex files: %d" % len(msc))

PAT_NUM = re.compile(r"g_s\s*=\s*[^\\\s]")
PAT_NUM2 = re.compile(r"g_\{?s\}?\s*=\s*[^\\\s]")
hits = {}
for rel in sorted(msc):
    h, n, nl, bare, L = pin(rel)
    for i, line in enumerate(L, 1):
        t = line.decode("utf-8", "replace")
        if PAT_NUM.search(t) or PAT_NUM2.search(t):
            hits.setdefault(rel, []).append((i, t.strip()))
tot = sum(len(v) for v in hits.values())
p("g_s = <non-backslash, non-space> hits in the manuscript: %d over %d files"
  % (tot, len(hits)))
for rel in sorted(hits):
    for i, t in hits[rel]:
        p("  %s L%-6d| %s" % (rel, i, t))

# g_s = g_dagger occurrences specifically
PAT_GDAG = re.compile(r"g_s\s*=\s*g_\\dagger")
p("-" * 78)
gd = []
for rel in sorted(msc):
    h, n, nl, bare, L = pin(rel)
    for i, line in enumerate(L, 1):
        t = line.decode("utf-8", "replace")
        if PAT_GDAG.search(t):
            gd.append((rel, i, t.strip()))
p("g_s = g_dagger hits: %d" % len(gd))
for rel, i, t in gd:
    p("  %s L%-6d| %s" % (rel, i, t))

# The order-one-factor proportionality
PAT_PROP = re.compile(r"\\kappa_\{?\\mathrm\{IR\}\}?\}\s*/\s*\{?2\\pi")
p("-" * 78)
pr = []
for rel in sorted(msc):
    h, n, nl, bare, L = pin(rel)
    for i, line in enumerate(L, 1):
        t = line.decode("utf-8", "replace")
        if PAT_PROP.search(t):
            pr.append((rel, i, t.strip()))
p("kappa_IR/(2pi) proportionality hits: %d" % len(pr))
for rel, i, t in pr:
    p("  %s L%-6d| %s" % (rel, i, t))

# ---------------------------------------------------------------- part 4
# Does any of the six sites fix a value of c_star?
p("=" * 78)
p("PART 4 - does any site fix c_star? (numeric c_star assignments)")
PAT_CS = re.compile(r"c_\\star\s*(?:=|\\rightarrow)\s*[0-9]")
cs = []
for rel in sorted(msc):
    h, n, nl, bare, L = pin(rel)
    for i, line in enumerate(L, 1):
        t = line.decode("utf-8", "replace")
        if PAT_CS.search(t):
            cs.append((rel, i, t.strip()))
p("numeric c_star assignments in the manuscript: %d" % len(cs))
for rel, i, t in cs:
    p("  %s L%-6d| %s" % (rel, i, t))

# ---------------------------------------------------------------- part 5
# F-13 evidence for the severity discussion: ch17 invoking ass:sqrt-mod, and
# appE's own self-description.
p("=" * 78)
p("PART 5 - F-13 severity evidence")
show("chapters/ch17-agenda.tex", 583, 590,
     "the discipline sentences ch17 prints, incl. the Assumption~\\ref invocation")
show("chapters/appE-rar-bridge.tex", 1, 12,
     "appE self-description, L4-L10; L9 'replaces an unspecified mu_ent with a "
     "single modular conjecture'")
show("chapters/appE-rar-bridge.tex", 158, 165, "L161 the only \\begin{assumption}")
show("chapters/appE-rar-bridge.tex", 187, 192, "L189-190 the missing sentence of Problem H")
show("chapters/ch17-agenda.tex", 799, 811, "the Bridge section, enumeration + universal + norm")

p("=" * 78)
p("PART 6 - appH pin, to confirm the MAJOR-1 line numbers are on the live file")
show("chapters/appH-microscopic-proofs.tex", 11255, 11265)

with open(os.path.join(os.path.dirname(__file__), "gs_sites_354_r2.out"), "w",
          encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.stdout.flush()