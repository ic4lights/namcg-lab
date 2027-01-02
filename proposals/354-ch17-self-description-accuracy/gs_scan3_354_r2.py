"""354 r2 - exhaustive 2pi / proportionality scan. READ-ONLY.

gs_scan2_354_r2.py SCAN 4 required "2\\pi AND (kappa_IR OR g_s)". That predicate is
too narrow: it misses chapters/appE-rar-bridge.tex L273, which writes the numerical
coincidence cH_0/2pi ~ g_dagger. MAJOR-1 is about an over-broad exhaustive claim, so
the narrowed claim must be tested against an exhaustive predicate, not a clever one.
This script lists EVERY manuscript line containing 2\\pi, and EVERY line containing
g_s with a relation symbol, and classifies each. Writes gs_scan3_354_r2.out.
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


FILES = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in (".git", "scratch", "node_modules")]
    for f in fn:
        if f.endswith(".tex"):
            rel = os.path.relpath(os.path.join(dp, f), ROOT).replace("\\", "/")
            if (rel.startswith(("chapters/", "frontmatter/", "figs/", "bib/"))
                    or rel == "namcg-book7.tex"):
                FILES.append(rel)
FILES.sort()
LINES = {}
for rel in FILES:
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb") as fh:
        LINES[rel] = fh.read().split(b"\r\n")
p("manuscript .tex files scanned: %d" % len(FILES))

TWOPI = re.compile(r"2\s*\\pi|2\\pi")
REL = re.compile(r"g_?s\s*(\\sim|\\propto|\\to|\\rightarrow|=)")
GSANY = re.compile(r"g_\{?s\}?|g_s")

p("=" * 78)
p("SCAN 5 - EVERY manuscript line containing 2\\pi (exhaustive, no second predicate)")
h5 = []
for rel in FILES:
    for i, ln in enumerate(LINES[rel], 1):
        t = ln.decode("utf-8", "replace")
        if TWOPI.search(t):
            h5.append((rel, i, t.strip()))
p("hits: %d over %d files" % (len(h5), len({x[0] for x in h5})))
for rel, i, t in h5:
    p("  %s L%-6d| %s" % (rel, i, t[:160]))

p("=" * 78)
p("SCAN 6 - EVERY manuscript line with g_s followed by a relation symbol")
h6 = []
for rel in FILES:
    for i, ln in enumerate(LINES[rel], 1):
        t = ln.decode("utf-8", "replace")
        if REL.search(t):
            h6.append((rel, i, t.strip()))
p("hits: %d over %d files" % (len(h6), len({x[0] for x in h6})))
for rel, i, t in h6:
    p("  %s L%-6d| %s" % (rel, i, t[:160]))

p("=" * 78)
p("SCAN 7 - of SCAN 5, which lines relate g_s to kappa_IR (the narrowed claim's domain)?")
KIR = re.compile(r"\\kappa_\{?\\mathrm\{IR\}")
dom = [(r, i, t) for r, i, t in h5 if KIR.search(t) or GSANY.search(t)]
p("SCAN 5 hits inside the g_s / kappa_IR domain: %d" % len(dom))
for rel, i, t in dom:
    p("  %s L%-6d| %s" % (rel, i, t[:160]))
out_dom = [(r, i, t) for r, i, t in h5 if (r, i, t) not in dom]
p("SCAN 5 hits OUTSIDE that domain (these are what falsified the r1 broad claim): %d"
  % len(out_dom))
for rel, i, t in out_dom:
    p("  %s L%-6d| %s" % (rel, i, t[:160]))

p("=" * 78)
p("DECISION TESTS for the narrowed claim")
check(len(dom) == 3,
      "exactly 3 manuscript lines write a 2pi factor inside the g_s/kappa_IR domain "
      "(found %d)" % len(dom))
check(all("kappa" in t for _, _, t in dom),
      "all 3 in-domain 2pi lines mention kappa_IR")
check(len(out_dom) >= 1,
      "at least one 2pi line lies outside the domain, so the r1 broad claim was "
      "false for more than one reason (found %d)" % len(out_dom))
# appD L42 is a seventh empirical fixing site the review does not name
seventh = [(r, i, t) for r, i, t in h6 if "appD" in r and i == 42]
check(len(seventh) == 1,
      "appD L42 'g_s fixed at g_dagger' is caught by the relation-symbol scan "
      "(found %d)" % len(seventh))

p("=" * 78)
p("SCAN3 FAILURES: %d" % len(FAIL))
for f in FAIL:
    p("  - " + f)
p("GS SCAN3 " + ("PASS" if not FAIL else "FAIL"))

with open(os.path.join(os.path.dirname(__file__), "gs_scan3_354_r2.out"), "w",
          encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.stdout.flush()
sys.exit(1 if FAIL else 0)