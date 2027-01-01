# make_verify_349_r2.py -- build verify_349_r2.py from the PINNED round-1
# harness plus the round-2 group N, so that every round-1 check is carried
# byte-for-byte and only the three documented edits are made.  Building by
# splice rather than by retyping removes the transcription risk that produced
# the dead NEG control in round 1 (a control that validated a local copy of a
# regex instead of the one installed).
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/make_verify_349_r2.py
#
# Edits, all asserted to occur exactly once:
#   E1  header title and run command, r1 -> r2
#   E2  the CLASS note: the scalar reduction is restated as a HYPOTHESIS of the
#       paragraph beyond appH L4196-4206 (round-2 MAJOR 1), not as a corpus
#       record, and the round-2 group list is added
#   E3  group N spliced in immediately before the final summary block
# Controls: C1 the output compiles; C2 every round-1 ok()/ctrl() call site
# survives (count preserved); C3 the group-N block is present exactly once and
# its own controls are present; C4 no round-1 name is shadowed by a group-N
# definition; C5 the output is not equal to the input (the edits landed).

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "verify_349_r1.py")
GRP = os.path.join(HERE, "groupN_349_r2.py")
DST = os.path.join(HERE, "verify_349_r2.py")

PIN_SHA = "9a420e5717f6"          # first 12 hex of the pinned round-1 harness
PIN_LEN = 40959

src = open(SRC, "rb").read()
sha = hashlib.sha1(src).hexdigest()
print("SRC %s  %d B  sha1 %s" % (os.path.basename(SRC), len(src), sha))
assert len(src) == PIN_LEN, "round-1 harness length %d != pinned %d" % (len(src), PIN_LEN)
assert sha.startswith(PIN_SHA), "round-1 harness sha1 %s does not start %s" % (sha, PIN_SHA)

grp = open(GRP, "rb").read()
print("GRP %s  %d B  sha1 %s" % (os.path.basename(GRP), len(grp), hashlib.sha1(grp).hexdigest()))
# the block file may or may not end in a newline; normalise to exactly one so
# the spliced result cannot run the summary block into the last group-N line
if not grp.endswith(b"\n"):
    grp = grp + b"\n"
    print("GRP normalised: appended one trailing newline")
assert grp.endswith(b"\n") and not grp.endswith(b"\n\n")

out = src

# ---------------------------------------------------------------- E1 header
E1 = [
    (b"# verify_349_r1.py  -- proposal 349 round 1\n",
     b"# verify_349_r2.py  -- proposal 349 round 2\n"),
    (b"# Run:   python -I proposals/349-operator-side-link-state-clause/verify_349_r1.py\n",
     b"# Run:   python -I proposals/349-operator-side-link-state-clause/verify_349_r2.py\n"),
]

# ---------------------------------------------------------------- E2 CLASS
E2_OLD = (
    b"# P_1, P_2 exactly as recorded at appH L4196-4206.  Scalar reduction: the\n"
    b"# label index k of the recorded P_1/P_2 is frozen at k = 3 and the same field\n"
    b"# is used in both slots, as in proposal 348 groups C2/C4, which the round-2\n"
    b"# gatekeeper accepted and independently extended to two further families.\n")
E2_NEW = (
    b"# P_1, P_2 exactly as recorded at appH L4196-4206.  SCALAR REDUCTION, stated\n"
    b"# as round-2 MAJOR 1 requires: appH L4199-4201 records the LABEL-INDEXED\n"
    b"# operators, in which the c-term -2i sum_l w_l [(theta_0^T F theta_0)^{lk},\n"
    b"# phi_l]_star couples phi_l to the label k, so the index does NOT drop out\n"
    b"# of the recorded operator.  The reduction used here -- freeze the label\n"
    b"# index at k = 3 and use one scalar field in both slots -- is therefore a\n"
    b"# HYPOTHESIS OF THIS PARAGRAPH, recorded in no integrated text.  It is\n"
    b"# precedented in proposal 348 groups C2/C4 and in verify_348_r1.py L854, and\n"
    b"# group N0 below pins that the corpus record really is label-indexed.\n"
    b"#\n"
    b"# Round-2 additions (group N): N0 the label-indexed corpus record; N1 the\n"
    b"# vanishing-integral step that makes the L^2 clause exact rather than formal\n"
    b"# (N1a P_1, N1b D_v, N1b2 D_v^{(2)}, N1c a three-resolution grid witness\n"
    b"# that discriminates the zero-mode hypothesis); N2 the integrability\n"
    b"# exponent; N3 why P_0^{-1} alone still needs the zero-mode hypothesis while\n"
    b"# P_0^{-1}P_1 does not; N4 the affine-subclass control for Q_vv and\n"
    b"# D_v^{(2)} that MINOR 6 asked for.\n")

# ---------------------------------------------------------------- E3 splice
TAIL = (b"# ==========================================================================\n"
        b'print("")\n'
        b'print("checks / controls run : %d" % N[0])\n')

edits = [("E1a title", E1[0][0], E1[0][1]),
         ("E1b run command", E1[1][0], E1[1][1]),
         ("E2 CLASS note", E2_OLD, E2_NEW)]
for tag, old, new in edits:
    n = out.count(old)
    assert n == 1, "%s: anchor occurs %d times (expected 1)" % (tag, n)
    out = out.replace(old, new, 1)
    print("EDITED  %s  (-%d +%d B)" % (tag, len(old), len(new)))

nt = out.count(TAIL)
assert nt == 1, "tail anchor occurs %d times (expected 1)" % nt
out = out.replace(TAIL, grp + TAIL, 1)
print("SPLICED group N (%d B) before the summary block" % len(grp))

# ---------------------------------------------------------------- controls
def n_ok(b):
    return len(re.findall(rb"^\s*ok\(", b, re.M))


def n_ctrl(b):
    return len(re.findall(rb"^\s*ctrl\(", b, re.M))


k_src, k_dst = n_ok(src), n_ok(out)
c_src, c_dst = n_ctrl(src), n_ctrl(out)
print("C2 ok() call sites   : r1 %d -> r2 %d (+%d)" % (k_src, k_dst, k_dst - k_src))
print("C2 ctrl() call sites : r1 %d -> r2 %d (+%d)" % (c_src, c_dst, c_dst - c_src))
assert k_dst > k_src and c_dst > c_src, "C2: group N added no checks"
# every round-1 call site survives: the r1 body is a subsequence of the r2 body
# outside the three edited regions, checked by requiring each r1 ok()/ctrl()
# first line to occur in r2.
r1_lines = [l for l in src.split(b"\n") if re.match(rb"^\s*(ok|ctrl)\(", l)]
r2_blob = out
missing = [l for l in r1_lines if l not in r2_blob]
assert not missing, "C2: %d round-1 call-site lines did not survive" % len(missing)
print("C2 CTRL OK   : all %d round-1 ok()/ctrl() opening lines survive verbatim"
      % len(r1_lines))

compile(out, DST, "exec")
print("C1 CTRL OK   : verify_349_r2.py compiles")

assert out.count(b"GROUP N -- round-2 additions") == 1, "C3: group N not spliced once"
assert out.count(b'def grid_pair(') == 1, "C3: grid_pair missing or duplicated"
assert out.count(b'def div_bracket(') == 1, "C3: div_bracket missing or duplicated"
assert out.count(b'def d2_coeffs(') == 1, "C3: d2_coeffs missing or duplicated"
assert out.count(b'def p2_action_aff(') == 1, "C3: p2_action_aff missing or duplicated"
for nm in (b"N0a", b"N1a", b"N1a2", b"N1b", b"N1b2", b"N1c", b"N2", b"N3",
           b"N4a", b"N4b", b"N4c", b"N4d"):
    assert out.count(b'"%s ' % nm) >= 1, "C3: check %s absent" % nm.decode()
print("C3 CTRL OK   : group N spliced once; grid_pair, div_bracket, d2_coeffs, "
      "p2_action_aff each defined once; N0a..N4d all present")

# C4: no group-N definition shadows a round-1 name
# C4a: the four group-N helpers are FUNCTIONS, so they are checked by their
# def site; an earlier draft of this control looked for `name =` for all of
# them and failed on the four functions.  Splitting the two classes makes the
# control test what it claims to test.
N_FUNCS = [b"grid_pair", b"div_bracket", b"d2_coeffs", b"p2_action_aff"]
N_VARS = [b"AAaff_N", b"phS_N", b"gB_N", b"Vi_N", b"gqN", b"grN",
          b"P1phi_N", b"Dvphi_N", b"P1phiB_N", b"DvphiB_N", b"rr", b"cut",
          b"EXP", b"APP", b"WORST", b"ROUTE", b"PHIB", b"GRIDZ"]
for nm in N_FUNCS:
    assert out.count(b"def " + nm + b"(") == 1, \
        "C4a: %s is not defined exactly once" % nm.decode()
for nm in N_VARS:
    # whole-word occurrence: some of these are bound by a tuple assignment
    # (`gqN, grN = dv_coeffs(...)`), so an `name =` pattern would miss them
    sites = len(re.findall(rb"(?<![A-Za-z0-9_])" + re.escape(nm) + rb"(?![A-Za-z0-9_])",
                           out))
    assert sites >= 2, "C4a: %s occurs %d times, expected a binding and a use" \
        % (nm.decode(), sites)
print("C4a CTRL OK  : %d group-N functions defined exactly once; %d group-N "
      "names assigned" % (len(N_FUNCS), len(N_VARS)))
R1_NAMES = [b"to_grid", b"p0inv", b"l2", b"roll", b"star_comm", b"diff_apply",
            b"dv_coeffs", b"dv_apply", b"diff_coeffs", b"std_symbol", b"pdeg",
            b"moyal", b"shift", b"affsym", b"p1_action", b"p2_action",
            b"p1_action_aff", b"lemmaA_residual"]
for nm in R1_NAMES:
    assert out.count(b"def " + nm + b"(") == src.count(b"def " + nm + b"("), \
        "C4: definition count of %s changed" % nm.decode()
print("C4 CTRL OK   : all %d round-1 helper definitions unchanged in count"
      % len(R1_NAMES))

assert out != src, "C5: output identical to input"
assert out.startswith(b"# verify_349_r2.py"), "C5: header not updated"
assert b"verify_349_r1.py\n" not in out.split(b"\n")[4], "C5: run command not updated"
print("C5 CTRL OK   : output differs from input, header and run command updated")

open(DST, "wb").write(out)
print("POST %s  %d B  sha1 %s  %d lines"
      % (os.path.basename(DST), len(out), hashlib.sha1(out).hexdigest(),
         out.count(b"\n") + 1))
print("BUILD PASS")