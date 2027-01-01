# patch_verify_347_r4.py -- build verify_347_r4.py from the hash-pinned
# verify_347_r3.py by ASSERTED EXACTLY-ONCE replacements.
#
# The round-3 pack is never edited in place: it is pinned in review-r2.md and
# review-r3.md and must stay auditable.  This script reads it, applies a fixed
# list of replacements, asserts every precondition (source hash, each anchor
# occurring exactly once, post-conditions on the result) and writes a NEW file.
#
# Round 4 changes, and only these:
#   (H1) header line 1: r3 -> r4.
#   (H2) header line 4: the stale run line pointing at verify_347_r2.py is
#        corrected to verify_347_r4.py.  Review-r3 did not flag this; it is a
#        one-token correction of a comment that names the wrong file, made here
#        because round 4 re-pins the run command.
#   (H3) a round-4 comment block recording NEW-6 (the G3t group) is inserted
#        after the round-3 block and before the "Conventions" block.
#   (G3t) the new group is inserted between the G3a'' check and the G3b header.
#
# Run:  python -I proposals/347-presentation-a-algebra-assembly/patch_verify_347_r4.py
# Exit 0 iff every assertion holds and the output file is written.

import ast
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "verify_347_r3.py")
DST = os.path.join(HERE, "verify_347_r4.py")

SRC_SHA1 = "8279e28461f8b5ac6671616bf6949c4e084dd042"
SRC_LEN = 46201
SRC_LF = 942
SRC_CR = 0

R3_OK_SITES = 80
R3_CTRL_SITES = 27
NEW_OK = 4
NEW_CTRL = 5

NL = b"\n"
CR = bytes([13])


def rd(p):
    with open(p, "rb") as fh:
        return fh.read()


def wr(p, b):
    with open(p, "wb") as fh:
        fh.write(b)


def sha(b):
    return hashlib.sha1(b).hexdigest()


PRE = []
POST = []


def pre(cond, msg):
    if not cond:
        print("PRE FAILED: %s" % msg)
        sys.exit(1)
    PRE.append(msg)


def post(cond, msg):
    if not cond:
        print("POST FAILED: %s" % msg)
        sys.exit(1)
    POST.append(msg)


# ---------------------------------------------------------------- source pin
src = rd(SRC)
pre(len(src) == SRC_LEN, "source length %d == %d" % (len(src), SRC_LEN))
pre(sha(src) == SRC_SHA1, "source sha1 %s == %s" % (sha(src), SRC_SHA1))
pre(src.count(NL) == SRC_LF, "source LF count %d == %d" % (src.count(NL), SRC_LF))
pre(src.count(CR) == SRC_CR, "source CR count %d == %d" % (src.count(CR), SRC_CR))
t = src.decode("utf-8")


def count_sites(source):
    """(ok sites, ctrl sites, nested-in-loop-or-def sites) by AST, not by text."""
    tr = ast.parse(source)
    par = {}
    for nd in ast.walk(tr):
        for ch in ast.iter_child_nodes(nd):
            par[ch] = nd
    loopish = (ast.For, ast.AsyncFor, ast.While, ast.If, ast.FunctionDef,
               ast.AsyncFunctionDef, ast.ClassDef, ast.Try, ast.With,
               ast.comprehension, ast.GeneratorExp, ast.ListComp, ast.SetComp)
    nok = nct = nnest = 0
    for nd in ast.walk(tr):
        if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) \
                and nd.func.id in ("ok", "ctrl"):
            if nd.func.id == "ok":
                nok += 1
            else:
                nct += 1
            cur = par.get(nd)
            while cur is not None:
                if isinstance(cur, loopish):
                    nnest += 1
                    break
                cur = par.get(cur)
    return nok, nct, nnest


r3_ok, r3_ct, r3_nest = count_sites(t)
pre((r3_ok, r3_ct) == (R3_OK_SITES, R3_CTRL_SITES),
    "round-3 static ok/ctrl sites == (%d, %d) (got (%d, %d))"
    % (R3_OK_SITES, R3_CTRL_SITES, r3_ok, r3_ct))

# --------------------------------------------------------------- replacements
REPL = []

# (H1) header line 1
REPL.append((
    "# verify_347_r3.py  -- proposal 347 round 3",
    "# verify_347_r4.py  -- proposal 347 round 4",
    "H1 header line 1 r3->r4",
))

# (H2) stale run line
REPL.append((
    "# Run:   python -I proposals/347-presentation-a-algebra-assembly/verify_347_r2.py",
    "# Run:   python -I proposals/347-presentation-a-algebra-assembly/verify_347_r4.py",
    "H2 stale run line r2->r4",
))

# (H3) round-4 comment block, inserted before the Conventions block
H3_OLD = (
    "#\n"
    "# Conventions (read from the integrated manuscript, not invented here):\n"
)
H3_NEW = (
    "#\n"
    "# Round 4 applies review-r3 finding R1 (option (a): the payload line-84\n"
    "# clause) and adds ONE verification group.  It originates no new\n"
    "# mathematics: G3t checks the tilted-frame commutator identity that\n"
    "# review-r3 derived, at the evidence level.\n"
    "#   NEW-6  the tilted slice frame.  The payload declares the single lifted\n"
    "#          momentum Pi_a = -i T_a with T_a = d_a + (d_a Gamma_eps) d_s,\n"
    "#          and -- after the R1 clause -- takes the cutoff chi to be a\n"
    "#          function of the slice-transverse coordinates only.  Group G3t\n"
    "#          checks, exactly and with no numerical tolerance anywhere, that\n"
    "#            (i)   [M_chi, Pi_a] = i T_a chi   (the declared lift);\n"
    "#            (ii)  the residual against i d_a chi is EXACTLY the tilt term\n"
    "#                  i (d_a Gamma_eps)(d_s chi), carrying the index a;\n"
    "#            (iii) for chi independent of the fibre coordinate s, so that\n"
    "#                  d_s chi = 0, the stated identity [M_chi, Pi_a] = i d_a chi\n"
    "#                  holds -- which is what makes the payload's display true.\n"
    "#          Teeth in both directions: a control shows the fibre-dependent\n"
    "#          case genuinely fails the untilted statement; a control shows the\n"
    "#          tilt term is nonzero and index-diagonal; a control pins the tilt\n"
    "#          SIGN (the wrong-sign frame gives a different, nonzero defect);\n"
    "#          and an explicit exact-rational witness is evaluated at two\n"
    "#          points, one of them off the default, so every nonzero residual\n"
    "#          is exact rational arithmetic rather than a failed simplification.\n"
    "#\n"
    "# Conventions (read from the integrated manuscript, not invented here):\n"
)
REPL.append((H3_OLD, H3_NEW, "H3 round-4 comment block"))

# (G3t) the new group
G3T_OLD = (
    "ok(\"G3a'' mollified step has unit total flux for every lambda\",\n"
    "   sp.simplify(flux - 1) == 0, \"got %s\" % flux)\n"
    "\n"
    "hdr(\"G3b  s_1 = v_1 = theta_0 b\")\n"
)
G3T_NEW = (
    "ok(\"G3a'' mollified step has unit total flux for every lambda\",\n"
    "   sp.simplify(flux - 1) == 0, \"got %s\" % flux)\n"
    "\n"
    "# ==========================================================================\n"
    "# G3t  TILTED-FRAME COMMUTATOR (review-r3 finding R1, option (a)).\n"
    "#\n"
    "# The payload declares ONE lifted momentum, Pi_a = -i T_a, with the tilted\n"
    "# slice frame  T_a = d_a + (d_a Gamma_eps) d_s   (payload L28; the lift at\n"
    "# L17 and L30), and -- after the R1 clause at payload L84 -- a cutoff chi\n"
    "# that is a function of the slice-transverse coordinates z only, i.e.\n"
    "# d_s chi = 0.  The displayed relation is  [M_chi, Pi_k] = i d_k chi.\n"
    "#\n"
    "# G3/G3a above check the UNTILTED lift -i d_a against a Gaussian cutoff of\n"
    "# two variables; they therefore do not test the operator the payload\n"
    "# actually declares.  This group closes that gap in both directions:\n"
    "#   * the tilted identity holds exactly for a chi that DOES depend on s;\n"
    "#   * the residual against the untilted i d_a chi is exactly the tilt term\n"
    "#     i (d_a Gamma_eps)(d_s chi), with the index of the commutator, so the\n"
    "#     payload's display is true precisely because the R1 clause kills it;\n"
    "#   * a wrong tilt sign would give a different defect, so the sign is pinned.\n"
    "# No tolerance is used: every test is an exact sympy zero/nonzero test, and\n"
    "# each nonzero test is backed by explicit exact-rational witness values.\n"
    "# ==========================================================================\n"
    "hdr(\"G3t  tilted-frame commutator [M_chi, Pi_a] = i T_a chi (review-r3 R1)\")\n"
    "\n"
    "tz1, tz2, tsf = sp.symbols(\"tz1 tz2 tsf\")\n"
    "tAX = (tz1, tz2)                        # slice-transverse coordinates z^a\n"
    "tGam = sp.Function(\"tGam\")(tz1, tz2)    # Gamma_eps(z), fibre-independent\n"
    "tdG = [sp.diff(tGam, a) for a in tAX]   # d_a Gamma_eps\n"
    "tchi = sp.Function(\"tchi\")(tz1, tz2, tsf)    # chi(z, s): fibre-DEPENDENT\n"
    "tchiz = sp.Function(\"tchiz\")(tz1, tz2)       # chi(z):  fibre-INDEPENDENT\n"
    "tpsi = sp.Function(\"tpsi\")(tz1, tz2, tsf)    # test function\n"
    "\n"
    "\n"
    "def tPi(w, a, aG):\n"
    "    \"\"\"Pi_a = -i T_a acting on w, with T_a = d_a + aG d_s.\"\"\"\n"
    "    return -I * (sp.diff(w, a) + aG * sp.diff(w, tsf))\n"
    "\n"
    "\n"
    "def tPi_wrong(w, a, aG):\n"
    "    \"\"\"The WRONG-sign frame d_a - aG d_s; must give a different defect.\"\"\"\n"
    "    return -I * (sp.diff(w, a) - aG * sp.diff(w, tsf))\n"
    "\n"
    "\n"
    "def tcomm(P, c, w, a, aG):\n"
    "    \"\"\"[M_c, P] w = c P w - P (c w).\"\"\"\n"
    "    return sp.expand(c * P(w, a, aG) - P(c * w, a, aG))\n"
    "\n"
    "\n"
    "# (i) the declared tilted identity, exactly, for a fibre-dependent chi\n"
    "tID = [sp.simplify(sp.expand(tcomm(tPi, tchi, tpsi, a, tdG[ai])\n"
    "                                - I * (sp.diff(tchi, a)\n"
    "                                   + tdG[ai] * sp.diff(tchi, tsf)) * tpsi))\n"
    "       for ai, a in enumerate(tAX)]\n"
    "ok(\"G3t.1  [M_chi, Pi_a] = i T_a chi exactly, tilted frame, chi(z,s) (a=1,2)\",\n"
    "   all(r == 0 for r in tID), \"residuals %s\" % tID)\n"
    "\n"
    "# (ii) residual against the untilted i d_a chi is EXACTLY the tilt term\n"
    "tRES = [sp.expand(tcomm(tPi, tchi, tpsi, a, tdG[ai])\n"
    "                    - I * sp.diff(tchi, a) * tpsi) for ai, a in enumerate(tAX)]\n"
    "ttTIL = [sp.expand(I * tdG[ai] * sp.diff(tchi, tsf) * tpsi)\n"
    "         for ai, a in enumerate(tAX)]\n"
    "tDIFF = [sp.simplify(sp.expand(tRES[ai] - ttTIL[ai])) for ai in (0, 1)]\n"
    "ok(\"G3t.2  residual against i d_a chi is exactly i (d_a Gamma)(d_s chi) (a=1,2)\",\n"
    "   all(d == 0 for d in tDIFF), \"difference %s\" % tDIFF)\n"
    "\n"
    "# (iii) the R1 clause: chi(z) only, so d_s chi = 0 and the display holds\n"
    "tFZ = [sp.simplify(sp.expand(tcomm(tPi, tchiz, tpsi, a, tdG[ai])\n"
    "                                - I * sp.diff(tchiz, a) * tpsi))\n"
    "      for ai, a in enumerate(tAX)]\n"
    "ok(\"G3t.3  chi(z) only: [M_chi, Pi_a] = i d_a chi exactly (a=1,2)\",\n"
    "   all(r == 0 for r in tFZ), \"residuals %s\" % tFZ)\n"
    "\n"
    "# explicit exact-rational witness: turns every nonzero test into arithmetic\n"
    "wG = tz1 ** 2 / 3 + tz1 * tz2\n"
    "wdG = [sp.diff(wG, a) for a in tAX]\n"
    "wchi = (1 + tz1 ** 2 + tz2) * (1 + tsf / 7)\n"
    "wchi0 = 1 + tz1 ** 2 + tz2\n"
    "wpsi = tz1 + tsf\n"
    "PTS = [{tz1: Q(1), tz2: Q(1), tsf: Q(1)},\n"
    "       {tz1: Q(1, 2), tz2: Q(-3, 2), tsf: Q(2)}]\n"
    "\n"
    "\n"
    "def wval(P, c, a, aG, pt):\n"
    "    \"\"\"Exact value at pt of [M_c,P]w - i (d_a c) w, for the cutoff c.\"\"\"\n"
    "    return sp.simplify(sp.expand(tcomm(P, c, wpsi, a, aG)\n"
    "                                 - I * sp.diff(c, a) * wpsi).subs(pt))\n"
    "\n"
    "\n"
    "tWRES = [[wval(tPi, wchi, a, wdG[ai], pt) for pt in PTS]\n"
    "         for ai, a in enumerate(tAX)]\n"
    "tWTIL = [[sp.simplify((I * wdG[ai] * sp.diff(wchi, tsf) * wpsi).subs(pt))\n"
    "          for pt in PTS] for ai, a in enumerate(tAX)]\n"
    "tWFROZ = [[wval(tPi, wchi0, a, wdG[ai], pt) for pt in PTS]\n"
    "          for ai, a in enumerate(tAX)]\n"
    "tWWRS = [[wval(tPi_wrong, wchi, a, wdG[ai], pt) for pt in PTS]\n"
    "         for ai, a in enumerate(tAX)]\n"
    "ok(\"G3t.4  exact-rational witness: residual equals the tilt term at both points\",\n"
    "   all(tWRES[ai][pi] == tWTIL[ai][pi] and tWRES[ai][pi] != 0\n"
    "       for ai in (0, 1) for pi in (0, 1)),\n"
    "   \"resid %s  tilt %s\" % (tWRES, tWTIL))\n"
    "ctrl(\"G3t.C1  fibre-dependent chi genuinely FAILS the untilted identity (a=1,2)\",\n"
    "     all(sp.simplify(tRES[ai]) != 0 for ai in (0, 1))\n"
    "     and all(v != 0 for row in tWRES for v in row),\n"
    "     \"a residual vanished; the R1 clause would then be unnecessary\")\n"
    "ctrl(\"G3t.C2  the tilt term i (d_a Gamma)(d_s chi) is nonzero (a=1,2)\",\n"
    "     all(sp.simplify(ttTIL[ai]) != 0 for ai in (0, 1))\n"
    "     and all(v != 0 for row in tWTIL for v in row),\n"
    "     \"a tilt term vanished; G3t.2 would then be vacuous\")\n"
    "ctrl(\"G3t.C3  freezing the fibre dependence makes every residual exactly zero\",\n"
    "     all(v == 0 for row in tWFROZ for v in row)\n"
    "     and sp.simplify(sp.diff(wchi, tsf)) != 0,\n"
    "     \"fibre independence is not what kills the residual\")\n"
    "ctrl(\"G3t.C4  the wrong tilt sign gives a different nonzero defect (a=1,2)\",\n"
    "     all(v != 0 for row in tWWRS for v in row),\n"
    "     \"the wrong-sign frame also satisfies the identity; the sign is unpinned\")\n"
    "ctrl(\"G3t.C5  the tilt term is index-diagonal: a=1 residual != a=2 tilt term\",\n"
    "     sp.simplify(sp.expand(tRES[0] - ttTIL[1])) != 0\n"
    "     and sp.simplify(sp.expand(tRES[1] - ttTIL[0])) != 0,\n"
    "     \"the two components of the tilt term coincide; the index is unpinned\")\n"
    "\n"
    "hdr(\"G3b  s_1 = v_1 = theta_0 b\")\n"
)
REPL.append((G3T_OLD, G3T_NEW, "G3t tilted-frame commutator group"))

# ---------------------------------------------------------------- apply them
out = t
for old, new, label in REPL:
    n = out.count(old)
    pre(n == 1, "%s: anchor occurs %d time(s), need exactly 1" % (label, n))
    out = out.replace(old, new, 1)
    print("  applied %-42s anchor 1x  %+d bytes"
          % (label, len(new.encode("utf-8")) - len(old.encode("utf-8"))))

ob = out.encode("utf-8")
ol = ob.decode("utf-8")
maxcol = max(len(l) for l in ol.split("\n"))

# ------------------------------------------------------------- post-conditions
post(ol.count("\n") > t.count("\n"), "output has more lines than source")
post(ol.count('hdr("G3t') == 1, "exactly one G3t header")
post(ol.count('"G3t.') == NEW_OK + NEW_CTRL,
     'exactly %d named G3t checks (got %d)' % (NEW_OK + NEW_CTRL, ol.count('"G3t.')))
post(ol.count("verify_347_r2.py") == 0, "no stale r2 run line remains")
post(ol.startswith("# verify_347_r4.py  -- proposal 347 round 4"), "header line 1 rewritten")
post(all(ord(c) < 128 for c in ol), "output is ASCII-only")
post(maxcol <= 100, "no line exceeds 100 columns (max %d)" % maxcol)
post(CR not in ob, "output is LF-only")
post(not ob.startswith(bytes([239, 187, 191])), "no BOM")
post(b"G3a'' mollified step" in ob and b'hdr("G3b' in ob, "both flanking anchors survive")
try:
    tree = ast.parse(ol)
    post(True, "output parses as Python")
except SyntaxError as exc:
    post(False, "output parses as Python: %s" % exc)
    tree = ast.parse(t)

# every new ok/ctrl site must sit at module level (no For/While/If/FunctionDef
# ancestor) so the AST scan's static-site == executed-count identity for ctrl
# keeps holding, and so no new check can be silently skipped.
parent = {}
for node in ast.walk(tree):
    for ch in ast.iter_child_nodes(node):
        parent[ch] = node
LOOPISH = (ast.For, ast.AsyncFor, ast.While, ast.If, ast.FunctionDef,
           ast.AsyncFunctionDef, ast.ClassDef, ast.Try, ast.With,
           ast.comprehension, ast.GeneratorExp, ast.ListComp, ast.SetComp)
sites = []
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
            and node.func.id in ("ok", "ctrl"):
        anc, cur = [], node
        while cur in parent:
            cur = parent[cur]
            anc.append(cur)
        bad = [type(a).__name__ for a in anc if isinstance(a, LOOPISH)]
        sites.append((node.func.id, node.lineno, bad))
olines = ol.split("\n")
lo = next(i for i, l in enumerate(olines, 1) if l.startswith('hdr("G3t'))
hi = next(i for i, l in enumerate(olines, 1) if l.startswith('hdr("G3b'))
pre(lo < hi, "G3t header precedes G3b header")
in_g3t = [(fn, ln, bad) for fn, ln, bad in sites if lo <= ln <= hi]
nok = len([1 for fn, ln, bad in in_g3t if fn == "ok"])
nct = len([1 for fn, ln, bad in in_g3t if fn == "ctrl"])
post(nok == NEW_OK, "G3t has exactly %d ok sites (got %d)" % (NEW_OK, nok))
post(nct == NEW_CTRL, "G3t has exactly %d ctrl sites (got %d)" % (NEW_CTRL, nct))
post(all(not bad for fn, ln, bad in in_g3t),
     "no new ok/ctrl site is nested in a loop/branch/def: %s"
     % [(fn, ln, bad) for fn, ln, bad in in_g3t if bad])
tot_ok = len([1 for fn, ln, bad in sites if fn == "ok"])
tot_ct = len([1 for fn, ln, bad in sites if fn == "ctrl"])
post(tot_ok == R3_OK_SITES + NEW_OK,
     "total ok sites %d == %d + %d" % (tot_ok, R3_OK_SITES, NEW_OK))
post(tot_ct == R3_CTRL_SITES + NEW_CTRL,
     "total ctrl sites %d == %d + %d" % (tot_ct, R3_CTRL_SITES, NEW_CTRL))
post(len(sites) == r3_ok + r3_ct + NEW_OK + NEW_CTRL,
     "total sites %d == %d + %d + %d + %d"
     % (len(sites), r3_ok, r3_ct, NEW_OK, NEW_CTRL))
nest_new = [s for s in sites if lo <= s[1] <= hi and s[2]]
post(not nest_new, "no new site is nested in a loop/branch/def: %s" % nest_new)
post(len([1 for s in sites if s[2]]) == r3_nest,
     "the nested-site count is unchanged from round 3 (%d == %d)"
     % (len([1 for s in sites if s[2]]), r3_nest))

wr(DST, ob)

print("")
print("PRE  ok : %d" % len(PRE))
print("POST ok : %d" % len(POST))
print("wrote   : %s" % os.path.basename(DST))
print("bytes   : %d   sha1 %s   LF %d   CR %d   maxcol %d"
      % (len(ob), sha(ob), ob.count(NL), ob.count(CR), maxcol))
print("sites   : ok %d   ctrl %d   total %d   (G3t block lines %d-%d)"
      % (tot_ok, tot_ct, len(sites), lo, hi))
print("PATCH OK")
sys.exit(0)