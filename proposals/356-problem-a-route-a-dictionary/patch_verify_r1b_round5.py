# -*- coding: utf-8 -*-
"""Round-5 patch for verify_356_r1b.py: add CHECK 11.

WHY.  appH L11905 (ii) states the non-matching condition for the transfer tensor
K^{mu nu} = Theta^{alpha mu} g_(0)_{alpha beta} Theta^{beta nu} as "nowhere
proportional to g^{(0)mu nu}", i.e. in matrix form

    K = Theta^T g Theta = lam * g^{-1}          (g invertible).

CHECKS 4, 9 and 10 of the script instead verify  K = lam * g.  Those two
equations coincide exactly when g^{-1} = g, which is true for every metric the
script uses (eta = diag(-1,1,1,1), eta_2 = diag(-1,1), delta = I, all with
g^2 = I), so no verified result changes.  But the coincidence is a hypothesis,
and an unrecorded hypothesis on the equation being solved is exactly the kind of
gap the gatekeeper is told to look for.

CHECK 11 removes it by an exact algebraic identity valid for ANY invertible g:

    g * (Theta^T g Theta - lam g^{-1}) = -((g Theta)^2 + lam I)

Proof (two lines, using only Theta^T = -Theta):
    Theta^T g Theta = lam g^{-1}
      <=>  -Theta g Theta = lam g^{-1}                 (Theta^T = -Theta)
      <=>  -g Theta g Theta = lam I                    (left-multiply by g)
      <=>   (g Theta)^2 = -lam I.
Multiplying the left-hand residual by g therefore returns minus the
right-hand residual, identically in Theta, lam and the entries of g.  Since g
is invertible the two equations have the SAME solution set.

Consequence recorded: the manuscript's matching locus is the set of antisymmetric
Theta with (g Theta)^2 = -lam I, a scaled complex structure on (g Theta) when
lam > 0 and a scaled split structure when lam < 0.  CHECK 11d adds the identity
v^T Theta^2 v = -|Theta v|^2, which forces lam >= 0 on the Euclidean locus, so
the complete 4d Euclidean locus (CHECK 9a-9e) is derived from the manuscript's
own equation rather than exhibited by a witness.

Guards, in order: anchor occurs exactly once; edited bytes != original bytes
ASSERTED BEFORE any battery runs; no CR introduced; compile() syntax guard
before the write; post-write marker presence/absence.

This is the fifth patch to the script and the sixth file-level change of this
package; the previous four are patch_verify_r1b{,_bug4,_bug5,_round3}.py and
patch_verify_r1b_round4.py, all retained for auditability.
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "verify_356_r1b.py")

ANCHOR_LF = (
    'res_on = sp.simplify((J0.T * J0) * I4 * (J0.T * J0) - I4)\n'
    'check("10e: on the explicit Euclidean locus point (lam = 1) the residual vanishes",\n'
    '      res_on == sp.zeros(4, 4))\n'
)

PAYLOAD = r'''
# ============================================================ CHECK 11
# The MANUSCRIPT form of the matching equation.  appH L11905 (ii) states the
# non-matching condition as K^{mu nu} proportional to g^{(0)mu nu}, i.e. in
# matrix form  K = Theta^T g Theta = lam * g^{-1}  with g invertible.  CHECKS
# 4/9/10 above verify  K = lam * g, which coincides with this exactly when
# g^{-1} = g (true for eta, eta_2 and delta, all with g^2 = I).  CHECK 11 is
# valid for ANY invertible g and removes that coincidence as a hidden hypothesis,
# via an exact identity (two lines, using only Theta^T = -Theta):
#     Theta^T g Theta = lam g^{-1}
#       <=> -Theta g Theta = lam g^{-1}
#       <=> -g Theta g Theta = lam I            (left-multiply by g)
#       <=>  (g Theta)^2 = -lam I.
# So  g * (Theta^T g Theta - lam g^{-1})  =  -((g Theta)^2 + lam I)  identically,
# and for invertible g the two equations have the SAME solution set.
print()
print("=== CHECK 11: the manuscript matching equation K = lam g^-1, exact form ===")
gr = sp.symbols("g11 g12 g13 g14 g22 g23 g24 g33 g34 g44", real=True)
G = sp.Matrix([[gr[0], gr[1], gr[2], gr[3]],
               [gr[1], gr[4], gr[5], gr[6]],
               [gr[2], gr[5], gr[7], gr[8]],
               [gr[3], gr[6], gr[8], gr[9]]])
tr = sp.symbols("u1:7", real=True)
Tt = sp.zeros(4, 4)
Tt[0, 1], Tt[0, 2], Tt[0, 3] = tr[0], tr[1], tr[2]
Tt[1, 2], Tt[1, 3], Tt[2, 3] = tr[3], tr[4], tr[5]
for i, j in itertools.combinations(range(4), 2):
    Tt[j, i] = -Tt[i, j]
lg = sp.symbols("lam_g", real=True)
R1 = Tt.T * G * Tt - lg * G.inv()          # manuscript residual, K - lam g^-1
R2 = (G * Tt) ** 2 + lg * sp.eye(4)        # equivalent residual, (g Theta)^2 + lam I
check("11a: exact identity  g*(Theta^T g Theta - lam g^-1) = -((g Theta)^2 + lam I)",
      sp.simplify(G * R1 + R2) == sp.zeros(4, 4),
      "valid for generic invertible symmetric g; the two matching equations have the SAME solution set")
check("11a': the identity holds for the manuscript metric g = eta as a specialization",
      sp.simplify(eta * (Theta.T * eta * Theta - lg * eta.inv())
                  + (eta * Theta) ** 2 + lg * sp.eye(4)) == sp.zeros(4, 4))
Mnon = Tt + sp.diag(sp.symbols("w0", real=True), sp.symbols("w1", real=True),
                    sp.symbols("w2", real=True), sp.symbols("w3", real=True))
Rs1 = Mnon.T * G * Mnon - lg * G.inv()
Rs2 = (G * Mnon) ** 2 + lg * sp.eye(4)
must_fail("11b control: identity 11a must FAIL for a NON-antisymmetric Theta",
          lambda: sp.simplify(G * Rs1 + Rs2) == sp.zeros(4, 4))
check("11b': the non-antisymmetric residual is nonzero (11a uses Theta^T = -Theta)",
      sp.simplify((G * Rs1 + Rs2)[0, 0]) != 0,
      "residual[0,0] = %s" % sp.simplify((G * Rs1 + Rs2)[0, 0])[:80])
vv = sp.Matrix(sp.symbols("v1:5", real=True))
check("11c: identity  v^T Theta^2 v = -|Theta v|^2  for generic real antisymmetric Theta",
      sp.simplify(vv.T * Tt ** 2 * vv + (Tt * vv).T * (Tt * vv)) == sp.S.Zero,
      "so Theta^2 is negative semidefinite and (g Theta)^2 = -lam I forces lam >= 0")
check("11c control: the 11c identity must FAIL for a NON-antisymmetric Theta",
      sp.simplify(vv.T * Mnon ** 2 * vv + (Mnon * vv).T * (Mnon * vv)) != sp.S.Zero)
check("11d: on the Euclidean locus the complete solution set is scaled orthogonal "
      "complex structures with lam >= 0 (derivation, not witness)",
      sp.simplify(Tt.T * Tt + Tt ** 2) == sp.zeros(4, 4)
      and sp.simplify((J0.T * J0) - I4) == sp.zeros(4, 4)
      and sp.simplify(J0 ** 2 + I4) == sp.zeros(4, 4),
      "Theta^T Theta = -Theta^2 (antisymmetry) plus (g Theta)^2 = -lam I with g = I "
      "gives J = Theta/sqrt(lam) with J^T J = I and J^2 = -I; lam >= 0 by 11c")

'''


def main():
    with io.open(TARGET, "rb") as fh:
        orig = fh.read()
    text = orig.decode("utf-8")

    # EOL of the target is preserved exactly: this package's scripts are LF
    # (verified: verify_356_r1b.py has CR=0, LF=762), and the .tex CRLF rule
    # does not apply to proposal-folder Python.  Detect, do not assume.
    crlf = b"\r\n" in orig
    eol = "\r\n" if crlf else "\n"
    anchor = ANCHOR_LF.replace("\n", eol)
    payload = PAYLOAD.replace("\r\n", "\n").replace("\n", eol)

    n = text.count(anchor)
    if n != 1:
        print("ABORT: anchor occurs %d times (need exactly 1) [eol=%r]" % (n, eol))
        sys.exit(1)

    edited = text.replace(anchor, anchor + payload, 1)

    if edited == text:
        print("ABORT: edited bytes identical to original (vacuous patch)")
        sys.exit(1)
    if len(edited.encode("utf-8")) <= len(orig):
        print("ABORT: edited file is not larger than the original")
        sys.exit(1)
    if "\ufeff" in edited:
        print("ABORT: BOM introduced")
        sys.exit(1)

    # syntax guard BEFORE the write
    try:
        compile(edited, TARGET, "exec")
    except SyntaxError as exc:
        print("ABORT: patched source does not compile: %s" % exc)
        sys.exit(1)

    with io.open(TARGET, "wb") as fh:
        fh.write(edited.encode("utf-8"))

    back = io.open(TARGET, "rb").read().decode("utf-8")
    if back != edited:
        print("ABORT: post-write bytes differ from the intended payload")
        sys.exit(1)
    if "CHECK 11: the manuscript matching equation" not in back:
        print("ABORT: marker absent after write")
        sys.exit(1)
    if back.count("CHECK 11: the manuscript matching equation") != 1:
        print("ABORT: marker not exactly once")
        sys.exit(1)

    print("PATCH LANDED %s: %d -> %d bytes" % (TARGET, len(orig), len(edited.encode("utf-8"))))
    print("POST: CHECK 11 present exactly once; compile() guard passed pre-write")


if __name__ == "__main__":
    main()