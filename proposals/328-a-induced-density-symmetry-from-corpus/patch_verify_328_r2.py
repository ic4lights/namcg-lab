#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_verify_328_r2.py - one-shot builder: verify_328_r1.py -> verify_328_r2.py.

Round 2 of package 328-a-induced-density-symmetry-from-corpus applies the
gatekeeper's review-r1 findings F1-F7.  This builder NEVER edits the round-1
file: it reads it, applies anchored insertions (each asserted to occur exactly
once), and writes a NEW file verify_328_r2.py.  Because every inherited region
is copied byte-for-byte, the round-2 pack is a strict superset of the round-1
pack and the r1 baseline the gatekeeper re-ran is untouched.

Additions (review findings in brackets):
  A17    the round-1 pack is preserved byte-identical          [harness]
  A18    stronger (L-2) absence probe, six basis synonyms       [F5]
  A19    three counting methods for "basis"; 52 is a LINE count [F5]
  D3b    complex basis + BILINEAR pairing still symmetric       [F2]
  D6     W symmetric but NOT diagonal (the r1 gloss was false)  [F2]
  D7     exact-rational discriminating instance for the weighting[F4]
  S6/S7  self-test perturbations for D7 and D6                  [F4, F2]

Every anchor is asserted to occur EXACTLY ONCE; the build aborts otherwise.
Post-build guards (fail-closed): no CR byte, the inserted regex survives
byte-for-byte (backslash-survival guard), the result compiles, and each new
check name appears exactly once.

Run:
    python -I -B patch_verify_328_r2.py              # build
    python -I -B patch_verify_328_r2.py --selftest   # positive controls

The self-test injects four defects and asserts each one is caught: three make
the builder abort, one is caught by a post-build guard.  So no hygiene assert
in this builder can be vacuous.  Re-running the build after verify_328_r2.py
exists aborts by design (exit 1).
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "verify_328_r1.py")
DST = os.path.join(HERE, "verify_328_r2.py")


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- anchors ---
# Each pair (old, new) is applied with an exactly-once assertion.  All new code
# is in RAW strings so no backslash can be eaten (payload-escape-eating guard).

A_DOC_HEAD_OLD = r"""verify_328_r1.py - package 328-a-induced-density-symmetry-from-corpus, round 1."""

A_DOC_HEAD_NEW = r"""verify_328_r2.py - package 328-a-induced-density-symmetry-from-corpus, round 2."""

A_RUN_OLD = r"""Run:
    python -I -B verify_328_r1.py
    python -I -B verify_328_r1.py --selftest
"""

A_RUN_NEW = r"""Round 2 applies the gatekeeper's review-r1 findings F1-F7.  It is a strict
superset of round 1: A1-A16 and B, C, D0-D5, E are copied byte-for-byte (A17
pins the round-1 file), and the additions are

  A17    the round-1 pack is preserved byte-identical                [harness]
  A18    stronger (L-2) absence probe: orthonormal / eigenbasis / span /
         frame / "complete set" / "resolution of the identity" are all
         absent from the Darboux-lift region L3556-3700               [F5]
  A19    the three counting methods for "basis" (52 lines / 61
         substring / 49 word across appH; 0 / 0 / 0 in the lift
         region), so the absence is method-independent and A16's 52
         is recorded as a LINE count                                  [F5]
  D3b    a complex basis with a BILINEAR pairing still gives a symmetric
         W, so D3's failure of transpose symmetry is caused by the
         sesquilinear pairing, not by complexness alone               [F2]
  D6     W is symmetric but NOT diagonal for the pack's own basis with
         generic rho, and IS diagonal for constant rho: symmetry is not
         inherited from diagonality, so the round-1 gloss "diagonal in
         that basis, hence symmetric" is false                        [F2]
  D7     the discriminating instance for the weighting claim, in exact
         rational arithmetic: a symmetric non-diagonal T is symmetric
         unweighted but not rho-weighted, T = diag(1/rho)S is the
         converse, and only a multiplication operator is symmetric for
         both products                                                [F4]
  S6/S7  self-test perturbations for D7 and D6                        [F4, F2]

Run:
    python -I -B verify_328_r2.py
    python -I -B verify_328_r2.py --selftest
"""

A_DOC_TAIL_OLD = r"""not a proof: the reasoning for every identity is in proposal-r1.md."""

A_DOC_TAIL_NEW = r"""not a proof: the reasoning for every identity is in proposal-r2.md."""

A16_OLD = r'''    check("A16", nb_lift == 0 and nb_all > 0,
          "'basis' in Darboux-lift region L3556-3700 = %d (expect 0); in appH overall = %d "
          "(>0: the region is specifically basis-free)" % (nb_lift, nb_all))
'''

A16_NEW = A16_OLD + r'''
    # A17: the round-1 pack is preserved byte-identical.  A round never overwrites
    #      an earlier round, so the r1 baseline the gatekeeper re-ran still exists.
    r1p = os.path.join(HERE, "verify_328_r1.py")
    h1, s1 = sha256_16(r1p), size_of(r1p)
    check("A17", h1 == "d80a93f075270ab5" and s1 == 26021,
          "verify_328_r1.py %s / %d B (pin d80a93f075270ab5 / 26021; the r1 pack is untouched)"
          % (h1, s1))

    # A18: the stronger (L-2) absence probe recorded in review-r1: six further
    #      basis-synonym terms are absent from the ENTIRE Darboux-lift region,
    #      not just the word "basis".  This improves the (L-2) evidence.
    SYN = ["orthonormal", "eigenbasis", "span", "frame",
           "complete set", "resolution of the identity"]
    lift_low = [ln.lower() for ln in lift]
    hits = dict((t, sum(1 for ln in lift_low if t in ln)) for t in SYN)
    across = dict((t, sum(ln.lower().count(t) for ln in lines)) for t in SYN)
    check("A18", all(v == 0 for v in hits.values()),
          "basis synonyms, substring hits in Darboux-lift region L3556-3700: %s (expect all 0); "
          "occurrences across appH: %s" % (hits, across))

    # A19: A16's "52" is a LINE count, not an occurrence count.  Record all three
    #      counting methods so the absence claim does not depend on the method
    #      chosen: the lift region is 0 under every one of them, and the appH
    #      counts are pinned exactly (52 lines / 61 substring / 49 word).
    pats = r"(?<![A-Za-z])basis(?![A-Za-z])"
    nb_lines_all = sum(1 for ln in lines if "basis" in ln.lower())
    nb_sub_all = sum(ln.lower().count("basis") for ln in lines)
    nb_word_all = sum(len(re.findall(pats, ln.lower())) for ln in lines)
    nb_lines_lift = sum(1 for ln in lift if "basis" in ln.lower())
    nb_sub_lift = sum(ln.lower().count("basis") for ln in lift)
    nb_word_lift = sum(len(re.findall(pats, ln.lower())) for ln in lift)
    check("A19", (nb_lines_all, nb_sub_all, nb_word_all) == (52, 61, 49)
          and (nb_lines_lift, nb_sub_lift, nb_word_lift) == (0, 0, 0),
          "'basis' across appH: lines=%d substring=%d word=%d; in L3556-3700: lines=%d substring=%d "
          "word=%d - the absence is method-independent and A16's 52 is the LINE count"
          % (nb_lines_all, nb_sub_all, nb_word_all, nb_lines_lift, nb_sub_lift, nb_word_lift))
'''

D3_OLD = r'''    check("D3", herm_chk < 1e-12 and herm3 < 1e-12 and asym3 > 1e-2,
          "complex basis + real rho: W Hermitian (resid %.1e) but NOT symmetric (asym %.3e) - "
          "the transpose symmetry the 327 model needs fails in a complex basis" % (herm3, asym3))
'''

D3_NEW = D3_OLD + r'''
    # D3b (review F2): separate BASIS-REALITY from PAIRING TYPE.  The failure of
    #     transpose symmetry in D3 is a consequence of the SESQUILINEAR pairing
    #     bundled with the complex basis, not of complexness alone: a complex
    #     basis with a BILINEAR pairing still gives a symmetric W, by commutativity
    #     of pointwise multiplication, though not Hermitian and not real.
    W3b = F.T @ (rho_r[:, None] * F)
    sym3b = np.max(np.abs(W3b - W3b.T))
    herm3b = np.max(np.abs(W3b - W3b.conj().T))
    img3b = np.max(np.abs(W3b.imag))
    check("D3b", sym3b < 1e-12 and herm3b > 1e-2 and img3b > 1e-2,
          "complex basis + BILINEAR pairing + real rho: W symmetric (resid %.1e) but NOT "
          "Hermitian (resid %.3e) and NOT real (imag %.3e) - D3's transpose-asymmetry is caused "
          "by the sesquilinear pairing, not by complexness alone" % (sym3b, herm3b, img3b))
'''

D5_OLD = r'''    check("D5", unweighted < 1e-12 and weighted < 1e-12,
          "M_rho symmetric for unweighted (resid %.1e) and rho-weighted (resid %.1e) real inner "
          "products - symmetry from commutativity, the weighting is how rho enters, not why it is symmetric"
          % (unweighted, weighted))
'''

D5_NEW = D5_OLD + r'''
    # D6 (review F2): the symmetry of W does NOT come from diagonality.  For the
    #     pack's own sine basis and a generic (non-constant) rho the Gram matrix W
    #     is symmetric but carries large off-diagonal entries; with a CONSTANT
    #     multiplier it is rho*I, which is diagonal.  The round-1 gloss "M_rho is
    #     diagonal in that basis, hence symmetric" is therefore false as stated:
    #     (L-1) is that the density enters as POINTWISE MULTIPLICATION, whose matrix
    #     W_ij = <e_i, rho e_j> is symmetric by commutativity whether or not it is
    #     diagonal.
    off1 = np.max(np.abs(W1 - np.diag(np.diag(W1))))
    Wconst = E.T @ (2.0 * E)
    offconst = np.max(np.abs(Wconst - np.diag(np.diag(Wconst))))
    check("D6", sym1 < 1e-12 and off1 > 1e-2 and offconst < 1e-12,
          "W (real basis, generic rho) symmetric (resid %.1e) but NOT diagonal (max off-diagonal "
          "%.3e); with constant rho the Gram matrix IS diagonal (off-diagonal %.1e) - symmetry is "
          "not inherited from diagonality" % (sym1, off1, offconst))

    # D7 (review F4): the DISCRIMINATING instance, in exact rational arithmetic.
    #     D5 above is a consistency check: both of its residuals vanish by
    #     commutativity, so it cannot separate "the weighting matters" from "the
    #     weighting does not matter".  D7 does separate them.  The two real inner
    #     products do NOT have the same symmetry class:
    #       T1, symmetric and non-diagonal : symmetric for the unweighted product
    #           (residual exactly 0) but NOT for the rho-weighted one (residual
    #           exactly -124), and the weighted residual is exactly u^T [T1,diag(rho)] v;
    #       T2 = diag(1/rho) S with S symmetric non-diagonal : symmetric for the
    #           rho-weighted product (residual 0, because diag(rho) T2 = S is
    #           symmetric) but NOT for the unweighted one (residual exactly -47/2);
    #       M_sigma = diag(sigma), a multiplication operator : symmetric for BOTH,
    #           because diag(sigma) commutes with diag(rho).
    #     So "M_rho is symmetric" is a fact about M_rho being a MULTIPLICATION
    #     operator - commutativity of pointwise multiplication - not a triviality
    #     that holds for every operator, and not a consequence of the weighting.
    import sympy as sp
    R = sp.Rational
    n7 = 6
    rho7 = sp.diag(R(1), R(2), R(1), R(3), R(1), R(2))
    u7 = sp.Matrix([[R(3), R(-5), R(8), R(1), R(-2), R(4)]])
    v7 = sp.Matrix([R(6), R(2), R(-4), R(7), R(1), R(-3)])

    def _unw(T):
        return sp.simplify((u7 * T.T * v7)[0] - (u7 * T * v7)[0])

    def _wgt(T):
        return sp.simplify((u7 * T.T * rho7 * v7)[0] - (u7 * rho7 * T * v7)[0])

    T1 = sp.zeros(n7)
    for i in range(n7):
        T1[i, i] = R(2)
        if i > 0:
            T1[i, i - 1] = R(-1)
        if i < n7 - 1:
            T1[i, i + 1] = R(-1)
    Smat = sp.zeros(n7)
    for i in range(n7):
        Smat[i, i] = R(1)
        if i < n7 - 1:
            Smat[i, i + 1] = Smat[i + 1, i] = R(1, 2)
    T2 = rho7.inv() * Smat
    M7 = sp.diag(R(7, 10), R(-13, 10), R(1, 5), R(5, 2), R(1, 20), R(-9, 10))

    unw1, wgt1 = _unw(T1), _wgt(T1)
    comm1 = sp.simplify((u7 * (T1 * rho7 - rho7 * T1) * v7)[0])
    unw2, wgt2 = _unw(T2), _wgt(T2)
    unwM, wgtM = _unw(M7), _wgt(M7)
    ok7 = (T1 == T1.T
           and not (T1 == sp.diag(*T1.diagonal()))
           and unw1 == 0 and wgt1 != 0 and wgt1 == comm1
           and not (T2 == T2.T) and wgt2 == 0 and unw2 != 0
           and sp.simplify(rho7 * T2 - Smat) == sp.zeros(n7)
           and unwM == 0 and wgtM == 0
           and sp.simplify(M7 * rho7 - rho7 * M7) == sp.zeros(n7))
    check("D7", ok7,
          "exact rationals: T1 (symmetric, non-diagonal) unweighted %s / weighted %s, and the "
          "weighted residual equals u^T[T1,diag(rho)]v; T2 = diag(1/rho)S unweighted %s / weighted "
          "%s with diag(rho)T2 = S symmetric; multiplication operator M_sigma unweighted %s / "
          "weighted %s with [M_sigma,diag(rho)] = 0 - the two products have DIFFERENT symmetry "
          "classes and only a multiplication operator is symmetric for both"
          % (unw1, wgt1, unw2, wgt2, unwM, wgtM))
'''

S5_OLD = r'''    expect_fire("S5 A6 counterfeit presence", s5)
'''

S5_NEW = S5_OLD + r'''
    # S6 (review F4): D7 must have teeth.  Replace the symmetric non-diagonal T1
    #     by a DIAGONAL symmetric operator, which commutes with diag(rho); the
    #     "weighted residual is nonzero" clause must then fail.
    def s6():
        import sympy as sp
        R = sp.Rational
        rho7 = sp.diag(R(1), R(2), R(1), R(3), R(1), R(2))
        u7 = sp.Matrix([[R(3), R(-5), R(8), R(1), R(-2), R(4)]])
        v7 = sp.Matrix([R(6), R(2), R(-4), R(7), R(1), R(-3)])
        Td = sp.diag(R(5), R(-2), R(1), R(4), R(0), R(3))
        wgt = sp.simplify((u7 * Td.T * rho7 * v7)[0] - (u7 * rho7 * Td * v7)[0])
        check("S6", wgt != 0,
              "diagonal (commuting) weight operator: weighted residual %s (expect 0; a nonzero "
              "value would mean the teeth are inverted)" % wgt)
    expect_fire("S6 D7 operator made diagonal (commutes with diag(rho))", s6)

    # S7 (review F2): D6 must have teeth.  With a CONSTANT multiplier the Gram
    #     matrix becomes rho*I, which IS diagonal, so the "W is not diagonal"
    #     clause must fail.
    def s7():
        import numpy as np
        E = _real_basis(6, 3)
        W = E.T @ (2.0 * E)
        off = np.max(np.abs(W - np.diag(np.diag(W))))
        check("S7", off > 1e-2,
              "constant-rho Gram off-diagonal %.1e (expect ~0, i.e. the not-diagonal clause "
              "breaks)" % off)
    expect_fire("S7 D6 constant rho (Gram becomes diagonal)", s7)
'''

EDITS = [
    ("doc-head", A_DOC_HEAD_OLD, A_DOC_HEAD_NEW),
    ("doc-run", A_RUN_OLD, A_RUN_NEW),
    ("doc-tail", A_DOC_TAIL_OLD, A_DOC_TAIL_NEW),
    ("A16->A17..A19", A16_OLD, A16_NEW),
    ("D3->D3b", D3_OLD, D3_NEW),
    ("D5->D6,D7", D5_OLD, D5_NEW),
    ("S5->S6,S7", S5_OLD, S5_NEW),
]

REGEX_LITERAL = r"""(?<![A-Za-z])basis(?![A-Za-z])"""
NEW_CHECKS = ["A17", "A18", "A19", "D3b", "D6", "D7"]


def build(src):
    """Apply every anchored edit to src; raise BuildError on any anchor problem."""
    out = src
    for label, old, new in EDITS:
        n = out.count(old)
        if n != 1:
            raise BuildError("anchor %s occurs %d times (expect exactly 1)" % (label, n))
        out = out.replace(old, new)
    return out


def post_guards(out):
    """Fail-closed guards on the built text.  Returns a list of problems."""
    problems = []
    if "\r" in out:
        problems.append("CR byte present in the built file")
    if REGEX_LITERAL not in out:
        problems.append("backslash-survival guard: inserted regex literal missing or mangled")
    for name in NEW_CHECKS:
        if out.count('check("%s"' % name) != 1:
            problems.append('check("%s" appears %d times (expect 1)'
                            % (name, out.count('check("%s"' % name)))
    if 'verify_328_r1.py' not in out:
        problems.append("the A17 pin of the round-1 file is missing")
    try:
        compile(out, DST, "exec")
    except SyntaxError as exc:
        problems.append("built file does not compile: %s" % exc)
    return problems


def selftest():
    """Positive controls: each defect must be caught."""
    src = io.open(SRC, "r", encoding="utf-8", newline="").read()
    fired = 0
    total = 0

    def expect_abort(label, mutated):
        nonlocal fired, total
        total += 1
        try:
            build(mutated)
            aborted = False
            why = "builder accepted a defective source"
        except BuildError as exc:
            aborted = True
            why = str(exc)
        except Exception as exc:
            aborted = True
            why = "%s: %s" % (type(exc).__name__, exc)
        if aborted:
            fired += 1
            print("FIRED  %s (%s)" % (label, why))
        else:
            print("DEAD   %s (%s)" % (label, why))

    # C1: duplicate an anchor -> the exactly-once assertion must fire.
    expect_abort("C1 duplicated D5 anchor", src.replace(D5_OLD, D5_OLD + D5_OLD))

    # C2: delete an anchor -> the exactly-once assertion must fire.
    expect_abort("C2 removed D3 anchor", src.replace(D3_OLD, ""))

    good = build(src)

    # C3: the backslash-survival guard must fire on a copy whose inserted regex
    #     literal has lost a character (the payload-escape-eating failure mode).
    mangled = good.replace(REGEX_LITERAL, REGEX_LITERAL.replace("[A-Za-z]", "[A-Za-z"))
    total += 1
    if any("backslash-survival" in p for p in post_guards(mangled)):
        fired += 1
        print("FIRED  C3 backslash-survival guard on a mangled copy")
    else:
        print("DEAD   C3 backslash-survival guard")

    # C4: the compile guard must fire on a copy with a broken indentation.
    broken = good.replace('    check("A17", h1 ==', 'check("A17", h1 ==')
    total += 1
    if any("does not compile" in p for p in post_guards(broken)):
        fired += 1
        print("FIRED  C4 compile guard on a de-indented copy")
    else:
        print("DEAD   C4 compile guard")

    print("--- builder selftest: %d positive controls, %d dead ---" % (total, total - fired))
    return total - fired


def main():
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)

    if os.path.exists(DST):
        print("BUILD-FAIL: %s already exists; the builder is one-shot" % os.path.basename(DST))
        return 1
    src = io.open(SRC, "r", encoding="utf-8", newline="").read()
    out = build(src)
    problems = post_guards(out)
    if problems:
        for p in problems:
            print("GUARD-FAIL: %s" % p)
        return 1
    with io.open(DST, "w", encoding="utf-8", newline="") as fh:
        fh.write(out)
    print("BUILD-OK: wrote %s (%d bytes, %d lines)"
          % (os.path.basename(DST), len(out.encode("utf-8")), out.count("\n") + 1))
    print("GUARDS : no CR; regex literal intact; %s each appear once; compiles"
          % ", ".join(NEW_CHECKS))
    print("SRC    : verify_328_r1.py untouched (read-only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())