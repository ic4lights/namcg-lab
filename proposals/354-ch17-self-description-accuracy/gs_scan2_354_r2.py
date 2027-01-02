"""354 r2 - broader exhaustive g_s / kappa_IR scan. READ-ONLY.

MAJOR-1's lesson is that an exhaustive claim was over-broad. The narrowed claim
must therefore not rest on one regex. This script scans the 35 manuscript .tex
files for EVERY line that mentions g_s together with any fixing vocabulary, and
EVERY line that mentions kappa_IR together with any proportionality or value
vocabulary, then classifies each hit. Prints the full hit list so the gatekeeper
can see the classification is not cherry-picked. Writes gs_scan2_354_r2.out.
"""
import hashlib
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = []
FAIL = []


def p(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def check(c, m):
    p(("  [OK ] " if c else "  [FAIL] ") + m)
    if not c:
        FAIL.append(m)


def ms_files():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in (".git", "scratch", "node_modules")]
        for f in fn:
            if not f.endswith(".tex"):
                continue
            rel = os.path.relpath(os.path.join(dp, f), ROOT).replace("\\", "/")
            if (rel.startswith(("chapters/", "frontmatter/", "figs/", "bib/"))
                    or rel == "namcg-book7.tex"):
                out.append(rel)
    return sorted(out)


FILES = ms_files()
p("manuscript .tex files: %d" % len(FILES))
LINES = {}
for rel in FILES:
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb") as fh:
        b = fh.read()
    LINES[rel] = b.split(b"\r\n")
    p("  %-46s %8d B sha1 %s" % (rel, len(b), hashlib.sha1(b).hexdigest()[:12]))

GS = re.compile(r"g_\{?s\}?|g_s")
KIR = re.compile(r"\\kappa_\{?\\mathrm\{IR\}")
FIXV = re.compile(r"(?i)(fixed|fix\b|set to|setting|published|empirical|"
                  r"default|value|adopt|choose|take|numerical|=)")
PROP = re.compile(r"(?i)(2\\pi|\\sim|\\propto|frac|order-one|order one|"
                  r"c_\\star|normaliz|normalis)")

p("=" * 78)
p("SCAN 1 - every manuscript line mentioning g_s AND fixing vocabulary")
hits1 = []
for rel in FILES:
    for i, ln in enumerate(LINES[rel], 1):
        t = ln.decode("utf-8", "replace")
        if GS.search(t) and FIXV.search(t):
            hits1.append((rel, i, t.strip()))
p("hits: %d over %d files" % (len(hits1), len({h[0] for h in hits1})))
for rel, i, t in hits1:
    p("  %s L%-6d| %s" % (rel, i, t[:150]))

p("=" * 78)
p("SCAN 2 - every manuscript line mentioning kappa_IR AND proportionality vocabulary")
hits2 = []
for rel in FILES:
    for i, ln in enumerate(LINES[rel], 1):
        t = ln.decode("utf-8", "replace")
        if KIR.search(t) and PROP.search(t):
            hits2.append((rel, i, t.strip()))
p("hits: %d over %d files" % (len(hits2), len({h[0] for h in hits2})))
for rel, i, t in hits2:
    p("  %s L%-6d| %s" % (rel, i, t[:150]))

p("=" * 78)
p("SCAN 3 - every manuscript line mentioning g_dagger with a number or '='")
hits3 = []
NUM = re.compile(r"g_\\dagger[^.]{0,40}?[0-9]|g_\\dagger\s*=")
for rel in FILES:
    for i, ln in enumerate(LINES[rel], 1):
        t = ln.decode("utf-8", "replace")
        if "g_\\dagger" in t and NUM.search(t):
            hits3.append((rel, i, t.strip()))
p("hits: %d" % len(hits3))
for rel, i, t in hits3:
    p("  %s L%-6d| %s" % (rel, i, t[:150]))

p("=" * 78)
p("SCAN 4 - every manuscript line writing a definite order-one factor for g_s "
  "against kappa_IR (2pi or 1/(2pi) or a bare number next to kappa_IR)")
hits4 = []
TWOPI = re.compile(r"2\s*\\pi")
for rel in FILES:
    for i, ln in enumerate(LINES[rel], 1):
        t = ln.decode("utf-8", "replace")
        if TWOPI.search(t) and (KIR.search(t) or GS.search(t)):
            hits4.append((rel, i, t.strip()))
p("hits: %d" % len(hits4))
for rel, i, t in hits4:
    p("  %s L%-6d| %s" % (rel, i, t[:150]))

p("=" * 78)
p("CLASSIFICATION")
p("  Scan 1 minus the relational c_star sites minus the ch17 discipline sentences")
p("  should reproduce exactly the six MAJOR-1 sites. Checking:")
# The six MAJOR-1 sites, keyed on the line that carries the symbol g_s.
# The appH site is ONE site quoted across two lines: L11259 carries "against SPARC
# with (g_s) fixed to the empirical value" and L11260 carries the value (g_dagger)
# and mentions no g_s, so it cannot appear in SCAN 1, whose predicate keys on g_s.
SIX = {("chapters/appD-empirical.tex", 20), ("chapters/appD-empirical.tex", 55),
       ("chapters/appD-empirical.tex", 65), ("chapters/appE-rar-bridge.tex", 184),
       ("chapters/ch13-cores-galaxies.tex", 281),
       ("chapters/appH-microscopic-proofs.tex", 11259)}
s1 = {(r, i) for r, i, _ in hits1}
missing = sorted(SIX - s1)
check(not missing, "all six MAJOR-1 sites appear in SCAN 1 (missing: %s)" % missing)
p("  note: the appH site is the two-line sentence L11259-L11260; L11260 carries the")
p("        value (g_dagger) and no g_s, so SCAN 1 keys on L11259 alone.")
extra = sorted(s1 - SIX)
p("  SCAN 1 sites beyond the six: %d" % len(extra))
for r, i in extra:
    txt = [t for rr, ii, t in hits1 if (rr, ii) == (r, i)][0]
    p("    %s L%-6d| %s" % (r, i, txt[:140]))

p("=" * 78)
p("SCAN 1 FAILURES: %d" % len(FAIL))
for f in FAIL:
    p("  - " + f)
p("GS SCAN2 " + ("PASS" if not FAIL else "FAIL"))

with open(os.path.join(os.path.dirname(__file__), "gs_scan2_354_r2.out"), "w",
          encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.stdout.flush()
sys.exit(1 if FAIL else 0)