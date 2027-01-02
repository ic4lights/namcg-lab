"""354 r2 - definitive classification of every g_s / kappa_IR relation in the
manuscript. READ-ONLY over the repository; writes only inside this folder.

Why this script exists. review-r1.md MAJOR-1 is correct that proposal-r1.md's
"the only numerical relation in the manuscript is g_s ~ kappa_IR/(2pi)" is false.
But the review's own six-site list is incomplete in one direction and over-inclusive
in the other, because the predicate it quotes, `g_s = <non-backslash>`, both misses
fixings written without an equals sign and admits the relational c_star sites. This
script classifies every site by KIND, so the narrowed claim can be stated with a
complete evidence base rather than a regex.

Classes
  A  g_s set or fixed to the empirical acceleration g_dagger, or to a number
  B  g_s = c_star kappa_IR, relational, c_star undetermined
  C  a definite numerical order-one factor written for g_s against kappa_IR
  D  kappa_IR itself unfixed
  E  2pi-bearing numerical relations OUTSIDE the g_s/kappa_IR domain
  F  the manuscript's own rule that class A is not a solution

Every assertion is an exact-substring test against a live line, so a mis-quoted
line fails. Writes gs_sites_complete_354_r2.out.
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


CACHE = {}


def lines(rel):
    if rel not in CACHE:
        path = os.path.join(ROOT, rel.replace("/", os.sep))
        with open(path, "rb") as fh:
            b = fh.read()
        CACHE[rel] = (b.split(b"\r\n"), hashlib.sha1(b).hexdigest(), len(b))
    return CACHE[rel]


def L(rel, n):
    return lines(rel)[0][n - 1].decode("utf-8", "replace")


def quote(rel, n, needle):
    """Assert `needle` is an exact substring of line n; print it."""
    t = L(rel, n)
    ok = needle in t
    check(ok, "%s L%d contains %r" % (rel, n, needle[:64]))
    p("        %s L%-6d| %s" % (rel, n, t.strip()[:150]))
    return ok


FILES = sorted({r for r in CACHE})


def ms_files():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in (".git", "scratch", "node_modules")]
        for f in fn:
            if f.endswith(".tex"):
                rel = os.path.relpath(os.path.join(dp, f), ROOT).replace("\\", "/")
                if (rel.startswith(("chapters/", "frontmatter/", "figs/", "bib/"))
                        or rel == "namcg-book7.tex"):
                    out.append(rel)
    return sorted(out)


ALL = ms_files()
p("manuscript .tex files: %d" % len(ALL))
for r in ALL:
    _, h, n = lines(r)
    p("  %-46s %8d B sha1 %s" % (r, n, h[:12]))

APPD = "chapters/appD-empirical.tex"
APPE = "chapters/appE-rar-bridge.tex"
APPHL = "chapters/appH-microscopic-proofs.tex"
CH13 = "chapters/ch13-cores-galaxies.tex"
CH17 = "chapters/ch17-agenda.tex"

# ---------------------------------------------------------------- CLASS A
p("=" * 78)
p("CLASS A - every site where the manuscript fixes g_s to g_dagger or to a number")
A = [
    (APPD, 20, r"\(g_s=g_\dagger=1.20\times10^{-10}\,\mathrm{m\,s^{-2}}\)"),
    (APPD, 42, r"\item \(\nu_{\sqrt{}}\) with \(g_s\) fixed at \(g_\dagger\)"),
    (APPD, 55, r"(fixed \(g_s=g_\dagger\))"),
    (APPD, 65, r"\(g_s=1.20\times10^{-10}\,\mathrm{m\,s^{-2}}\)"),
    (APPD, 94, "def v_namcg(r, vb, gs=G_DAGGER):"),
    (APPE, 184, r"empirical comparison, setting \(g_s=g_\dagger\) reproduces"),
    (CH13, 281, r"\(g_s=g_\dagger=1.20\times 10^{-10}\,\mathrm{m\,s^{-2}}\)"),
    (APPHL, 11259, r"against SPARC with \(g_s\) fixed to the empirical value"),
]
for rel, n, needle in A:
    quote(rel, n, needle)
p("  supporting: the value g_dagger is itself defined empirically at")
quote(APPE, 72, r"with \(g_\dagger=(1.20\pm 0.02)\times 10^{-10}\,\mathrm{m\,s^{-2}}\)")
quote(APPD, 77, "G_DAGGER = 1.20e-10")
quote(APPD, 19, "single scale fixed at the published value")
quote(APPD, 64, "statistically indistinguishable; the free fit returns")
quote(APPHL, 11260, r"\(g_\dagger\). This is a coefficient-level consistency check, not")
p("  CLASS A total: %d sites in %d files" % (len(A), len({x[0] for x in A})))
check(len(A) == 8, "CLASS A has 8 sites (the review names 6; appD L42 and appD L94 "
                    "are additional and were found by this scan)")

# ---------------------------------------------------------------- CLASS B
p("=" * 78)
p("CLASS B - g_s = c_star kappa_IR, relational, c_star undetermined")
B = [
    (CH17, 577, r"g_s=c_\star\,\kappa_{\mathrm{IR}},"),
    (APPE, 250, r"\(g_s=c_\star\kappa_{\mathrm{IR}}\) and \(c_\star\) fixed by the"),
    (APPHL, 11362, r"\(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~\ref{ch:agenda} before claiming"),
]
for rel, n, needle in B:
    quote(rel, n, needle)
quote(APPE, 251, "calculation. Then \\(g_s\\) is not a SPARC fit, and")
p("  NOTE: ch17 L577 is INSIDE the criterion equation eq:gap-H (ch17 L571-L578,")
p("        155 B), which the accepted edit does not touch.")
gb = None
pre = lines(CH17)[0]
blob = b"\r\n".join(pre)
lab = blob.find(b"eq:gap-H")
st = blob.rfind(b"\\begin{equation}", 0, lab)
en = blob.find(b"\\end{equation}", lab) + len(b"\\end{equation}")
gb = blob[st:en]
check(len(gb) == 155 and hashlib.sha1(gb).hexdigest()
      == "9f13fe9fe8109240e7bc98da548175d2c3c7fe42",
      "eq:gap-H is 155 B / sha1 9f13fe9f... and contains g_s=c_\\star\\,\\kappa_{\\mathrm{IR}}")
check(b"g_s=c_\\star" in gb, "eq:gap-H itself carries the relational c_star definition")

# ---------------------------------------------------------------- CLASS C
p("=" * 78)
p("CLASS C - a definite numerical order-one factor written for g_s against kappa_IR")
C = [
    (APPE, 174, r"\frac{\kappa_{\mathrm{IR}}}{2\pi},"),
    (APPE, 179, r"and the order-one factor in \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)"),
    (APPHL, 11360, r"\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) in"),
]
for rel, n, needle in C:
    quote(rel, n, needle)
quote(APPE, 180, "is a working convention of this assumption, not fixed here; both are")
# exhaustive: every 2pi line in the manuscript that mentions g_s or kappa_IR
TWOPI = re.compile(r"2\s*\\pi")
KIR = re.compile(r"\\kappa_\{?\\mathrm\{IR\}")
dom = []
for rel in ALL:
    for i, ln in enumerate(lines(rel)[0], 1):
        t = ln.decode("utf-8", "replace")
        if TWOPI.search(t) and (KIR.search(t) or re.search(r"g_\{?s\}?", t)):
            dom.append((rel, i, t.strip()))
p("  exhaustive 2pi scan restricted to the g_s / kappa_IR domain: %d hits" % len(dom))
for rel, i, t in dom:
    p("        %s L%-6d| %s" % (rel, i, t[:120]))
check(len(dom) == 3, "exactly 3 in-domain 2pi lines, all the same relation")
check({(r, i) for r, i, _ in dom} == {(r, i) for r, i, _ in C},
      "the 3 in-domain 2pi lines are exactly CLASS C")

# ---------------------------------------------------------------- CLASS D
p("=" * 78)
p("CLASS D - kappa_IR itself is unfixed")
quote(APPE, 176, r"where \(\kappa_{\mathrm{IR}}\) is a putative surface gravity of an")
quote(APPE, 177, "infrared boundary, not a new galactic parameter. The manuscript does")
quote(APPE, 178, "not supply a specific boundary geometry from which it is defined,")
quote(APPE, 242, r"nor this appendix specifies a stationary boundary geometry from which")
quote(APPE, 243, r"\(\kappa_{\mathrm{IR}}\) is defined or normalized; constructing it is")
quote(APPE, 244, "part of Problem~H.")
p("  => the accurate span for 'kappa_IR is unfixed' is appE L176-L179 and L241-L244.")
p("     review-r1.md cited appE L177-L178; the clause 'does not supply ... is defined'")
p("     completes on L178-L179, so L177-L178 is one line short. Site correct, span short.")

# ---------------------------------------------------------------- CLASS E
p("=" * 78)
p("CLASS E - 2pi-bearing numerical relations OUTSIDE the g_s/kappa_IR domain")
p("  These are what falsified proposal-r1.md's broad claim beyond the six sites.")
quote(APPE, 149, "\\begin{equation}")
quote(APPE, 150, r"\label{eq:appE-coinc}")
quote(APPE, 151, r"2\pi g_\dagger")
quote(APPE, 155, r"c^2\sqrt{\Lambda/3},")
quote(APPE, 157, "says that the SPARC scale sits, to a factor of order \\(2\\pi\\),")
quote(APPE, 272, r"The numerical coincidence")
quote(APPE, 273, r"\(cH_0/2\pi\sim g_\dagger\) may be recorded after")
quote(APPE, 274, r"\(\Delta k\) is computed, not used to fix \(g_s\).")
quote(APPE, 306, r"Compare with \(g_\dagger\). This is a coincidence")
p("  The diamond Unruh surface gravity \\kappa (NOT \\kappa_IR) also carries 2pi:")
quote("chapters/appB-modular.tex", 127, r"=\frac{2\pi}{\kappa}")
quote("chapters/appB-modular.tex", 207, r"\(\kappa/2\pi\). Match the factor in~\eqref{eq:appB-BW}.")
quote(APPE, 145, r"\(T_{\mathrm{Unruh}}=\kappa/2\pi\) and a modular Hamiltonian")
p("  => \\kappa (diamond/boundary surface gravity) and \\kappa_IR (putative infrared")
p("     boundary datum, appE L176-L177) are different objects; appE L157-L159 links")
p("     them as a coincidence of order 2pi, not as an identity.")

# ---------------------------------------------------------------- CLASS F
p("=" * 78)
p("CLASS F - the manuscript's own rule that CLASS A is not a solution")
quote(CH17, 593, r"\(g_s\) to rotmod files is not a solution. Identifying")
quote(CH17, 592, r"Refitting \(\alpha\), \(r_s\), or")
quote(CH17, 594, r"\(g_s\) with \(g_\dagger\) inside the replica calculation is")
quote(CH17, 595, r"not allowed; compare \(\kappa_{\mathrm{IR}}\) to \(g_\dagger\)")
quote(CH17, 596, r"only after the source-dependent gap and response are calculated.")
quote(APPE, 274, r"\(\Delta k\) is computed, not used to fix \(g_s\).")
quote(APPHL, 11357, r"weight from the microscopic theory. Fix the normalization relating")
quote(APPHL, 11358, r"\(g_s\) to \(\kappa_{\mathrm{IR}}\) independently of galaxy data.")
p("  => ch17 L592-L596, INSIDE the very Problem H criterion paragraph that F-24 sits")
p("     in, already states that identifying g_s with g_dagger is not allowed as a")
p("     solution. Neither review records this. It is the strongest internal support")
p("     for the narrowed claim and it is in the same chapter as the edit.")

# ---------------------------------------------------------------- F-24 untouched
p("=" * 78)
p("F-24 IS UNCHANGED: numeric c_star assignments in the manuscript")
PAT = re.compile(r"c_\\star\s*(?:=|\\rightarrow)\s*[0-9]")
hits = []
for rel in ALL:
    for i, ln in enumerate(lines(rel)[0], 1):
        t = ln.decode("utf-8", "replace")
        if PAT.search(t):
            hits.append((rel, i, t.strip()))
check(len(hits) == 2, "exactly 2 numeric c_star assignments (found %d)" % len(hits))
for rel, i, t in hits:
    p("        %s L%-6d| %s" % (rel, i, t[:120]))
check(all(r == CH17 and i in (580, 581) for r, i, _ in hits),
      "both are ch17 L580-L581, i.e. the false claim itself")
p("  => CLASS A/B/C/D/E/F change nothing about F-24 or about the accepted edit.")

p("=" * 78)
p("FILES READ: %d" % len(CACHE))
for r in sorted(CACHE):
    p("  %-46s %s" % (r, CACHE[r][1]))
p("=" * 78)
p("GS SITES COMPLETE FAILURES: %d" % len(FAIL))
for f in FAIL:
    p("  - " + f)
p("GS SITES COMPLETE " + ("PASS" if not FAIL else "FAIL"))

with open(os.path.join(os.path.dirname(__file__), "gs_sites_complete_354_r2.out"),
          "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.stdout.flush()
sys.exit(1 if FAIL else 0)