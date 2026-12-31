#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verification pack for proposal 333-a-prepared-state-first-order-derivative, round 2.

Round 2 (review-r1 F2): A3's detail string corrected from "326 closer" to
"325 closer" (the A3 needle is the capital-T 325 closer at appH L3627); a
case-correct A10 needle pins the 326 closer (lowercase "they", appH L3695),
which the bounded negative consumes alongside the 325 closer; a sixth
positive control covers A10. All r1 checks, pins and teeth are unchanged.

Target: the named missing step  dC^prep/deps|_0  (327 proposal-r4.md row 17),
the first-order epsilon derivative of the prepared state's covariance on the
lifted algebra, on the edge A.route-b.lifted-versus-prepared-state-identification.

The package's result is a BOUNDED NEGATIVE: the named missing step is not
computable from the matrix theory and the corpus records at the pinned HEAD,
because (a) the corpus constructs no prepared state in the Darboux-lift class
and (b) every construction route is gated on the matrix-to-continuum supply
(ass:dictionary), which is route (a)'s obstructed target.

This pack is a corpus-audit plus the two algebraic facts the 327 reduction and
the matching condition rest on. It does NOT re-derive the 327 sub-lemma; it
re-verifies the pieces the bounded negative consumes and audits the corpus
records that bound the four relaxation routes.

Parts
  A  corpus pins and the records that bound routes (i)-(iv)   (A1-A10)
  B  the lifted-state (left-hand-side) algebra                (B1-B3)
       B1 resolvent law  d/deps (M0+eps V)^{-1}|_0 = -Q0 V Q0
       B2 state/cut split  d/deps O^T C O |0 = dC/ds|0 + [C0,Xi]
       B3 cut-factor cancellation between two states
  PC positive controls (only in --selftest): each injected error must fire.

Run:  python -I verify_333_r2.py            (main, expect exit 0)
      python -I verify_333_r2.py --selftest (controls, expect exit 0)
Deterministic, no RNG. sympy 1.14.0.
"""
import sys
import os
import io
import hashlib

import sympy as sp

SELFTEST = "--selftest" in sys.argv

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
APPH = os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex")

# Pins recorded in the dispatch and re-derived from live bytes below.
APPH_SHA16 = "360180a3619eddab"
APPH_BYTES = 1820239

_results = []


def ck(name, cond, detail=""):
    _results.append((name, bool(cond), detail))


def collapsed(x):
    return " ".join(x.split())


def read_apph():
    with io.open(APPH, "rb") as f:
        b = f.read()
    return b, b.decode("utf-8")


# ---------------------------------------------------------------------------
# Part A: corpus pins and the records that bound the four routes.
# ---------------------------------------------------------------------------
def part_a(apph_bytes, apph, mutate=None):
    ct = collapsed(apph)

    # A1 pin
    h = hashlib.sha256(apph_bytes).hexdigest()[:16]
    exp = "0000000000000000" if mutate == "hash" else APPH_SHA16
    ck("A1", h == exp and len(apph_bytes) == APPH_BYTES,
       "appH sha256(16)=%s bytes=%d (expect %s / %d)" % (h, len(apph_bytes), exp, APPH_BYTES))

    # Needles bounding the routes. Each is a corpus record the bounded negative
    # consumes. A missing needle means the record the argument rests on is gone.
    needles = [
        ("A2", "The identification of this state with the state prepared by the "
               "background dynamics is not constructed here",
         "325 payload: lifted/prepared identification not constructed (route gating)"),
        ("A3", "They do not construct the state prepared by the background dynamics",
         "325 closer: prepared state not constructed (route gating)"),
        ("A4", "the state prepared by the half-space is the vacuum of the free fields of",
         "constant block: prepared state = vacuum (the only constructed prepared state)"),
        ("A5", "the state prepared by the cut of the full measure is an input",
         "Problem B: prepared-state identification is an input there too"),
        ("A6", "the state prepared by the Gaussian integral over",
         "Poisson limit: prepared state = half-space Gaussian integral"),
        ("A7", "The wedge is a region of the chart of the Poisson limit, which uses Assumption",
         "the Poisson-limit prepared-state chart uses ass:dictionary (route (i) gate)"),
        ("A8", "symbolic placeholder that has never been specified",
         "route (a) carrier: matter term S_matter unspecified (route (ii)/(a) gate)"),
        ("A9", "delta Q=-Q_x",
         "kernel-change record delta Q = -Q_x delta P Q_x (the LHS shape)"),
        ("A10", "they do not construct the state prepared by the background dynamics",
         "326 closer (lowercase 'they'): prepared state not constructed (route gating; "
         "case-correct companion of A3, which pins the capital-T 325 closer)"),
    ]
    for name, needle, why in needles:
        nneedle = needle if mutate != name else needle + " __ABSENT__"
        cnt = ct.count(collapsed(nneedle))
        ck(name, cnt >= 1, "%s count=%d :: %s" % (name, cnt, why))


# ---------------------------------------------------------------------------
# Part B: the lifted-state (left-hand-side) algebra.
# ---------------------------------------------------------------------------
def part_b(mutate=None):
    eps = sp.Symbol("eps")

    # B1: resolvent law. (M0+eps V)(Q0 - eps Q0 V Q0) - I = -eps^2 V Q0 V Q0.
    # The O(eps) residual must vanish; the O(eps^2) residual is -V Q0 V Q0.
    # Teeth (signB1): the flipped correction leaves an O(eps) residual != 0.
    M0 = sp.Matrix([[sp.Integer(2), sp.Rational(1, 3)],
                    [sp.Rational(1, 3), sp.Integer(3)]])
    Q0 = M0.inv()
    V = sp.Matrix([[sp.Symbol("v11"), sp.Symbol("v12")],
                   [sp.Symbol("v21"), sp.Symbol("v22")]])
    sgn = sp.Integer(1) if mutate != "signB1" else sp.Integer(-1)
    Qcorr = Q0 - sgn * eps * Q0 * V * Q0
    resid = sp.expand((M0 + eps * V) * Qcorr - sp.eye(2))
    c1 = sp.expand(resid.diff(eps).subs(eps, 0))
    c2 = sp.expand(resid.diff(eps, 2).subs(eps, 0)) / 2
    target2 = -V * Q0 * V * Q0
    ok = c1.is_zero_matrix and sp.simplify(c2 - target2).is_zero_matrix
    ck("B1", ok, "resolvent: O(eps) residual=0 and O(eps^2)=-V Q0 V Q0 "
                 "(teeth signB1: flipped correction leaves O(eps)!=0)")

    # B2: state/cut split. O_eps = I + eps Xi + O(eps^2), Xi antisymmetric, so
    # O^T = I - eps Xi. d/deps [O^T C_eps O]|_0 = dC/ds|_0 + [C0, Xi].
    # Teeth (symB2): using O^T = I + eps Xi (as if Xi symmetric) gives the
    # anticommutator {C0,Xi} instead of the commutator, so the split fails.
    C0 = sp.Matrix([[sp.Symbol("c11"), sp.Symbol("c12")],
                    [sp.Symbol("c12"), sp.Symbol("c22")]])
    Cp = sp.Matrix([[sp.Symbol("p11"), sp.Symbol("p12")],
                    [sp.Symbol("p12"), sp.Symbol("p22")]])
    xi = sp.Symbol("xi")
    Xi = sp.Matrix([[sp.Integer(0), xi], [-xi, sp.Integer(0)]])  # antisymmetric
    Ceps = C0 + eps * Cp
    O = sp.eye(2) + eps * Xi
    OT = sp.eye(2) - eps * Xi if mutate != "symB2" else sp.eye(2) + eps * Xi
    restricted = sp.expand(OT * Ceps * O)
    dfirst = sp.expand(restricted.diff(eps).subs(eps, 0))
    target = Cp + (C0 * Xi - Xi * C0)
    ck("B2", sp.simplify(dfirst - target).is_zero_matrix,
       "state/cut split: d/deps[O^T C O]|0 = dC/ds|0 + [C0,Xi] "
       "(teeth symB2: wrong transpose gives {C0,Xi} and fails)")

    # B3: cut-factor cancellation. Two states share C0 and Xi, so both first-order
    # restricted covariances carry the SAME cut factor [C0,Xi]; it cancels in the
    # difference, leaving the difference of the state-change factors.
    Cp1 = sp.Matrix([[sp.Symbol("q11"), sp.Symbol("q12")],
                     [sp.Symbol("q12"), sp.Symbol("q22")]])
    Cp2 = sp.Matrix([[sp.Symbol("r11"), sp.Symbol("r12")],
                     [sp.Symbol("r12"), sp.Symbol("r22")]])
    cut = C0 * Xi - Xi * C0
    d1 = Cp1 + cut
    d2 = Cp2 + cut
    diff = sp.expand(d1 - d2)
    ck("B3", sp.simplify(diff - (Cp1 - Cp2)).is_zero_matrix,
       "matching: shared cut factor cancels; d1-d2 = dC1_state - dC2_state")


# ---------------------------------------------------------------------------
def run(mutate=None):
    global _results
    _results = []
    apph_bytes, apph = read_apph()
    part_a(apph_bytes, apph, mutate=mutate)
    part_b(mutate=mutate)
    return list(_results)


def report(results):
    nfail = 0
    for name, cond, detail in results:
        print("%s  %-4s | %s" % ("PASS" if cond else "FAIL", name, detail))
        if not cond:
            nfail += 1
    print("--- summary: %d checks, %d failures ---" % (len(results), nfail))
    return nfail


if not SELFTEST:
    res = run()
    nfail = report(res)
    sys.exit(1 if nfail else 0)

# ----------------------------- selftest -----------------------------------
# Each control injects one error and asserts the named check flips to FAIL
# while every other check stays green.
CONTROLS = [
    ("hash", "A1"),
    ("A2", "A2"),
    ("A7", "A7"),
    ("signB1", "B1"),
    ("symB2", "B2"),
    ("A10", "A10"),
]
dead = 0
for mutate, target in CONTROLS:
    res = run(mutate=mutate)
    got = {name: cond for name, cond, _ in res}
    fired = (target in got) and (not got[target])
    others_green = all(cond for name, cond, _ in res if name != target)
    print("%s  CTRL %-7s -> target %s %s; others %s" % (
        "FIRED" if (fired and others_green) else "DEAD ",
        mutate, target,
        "FAIL as expected" if fired else "still PASS",
        "green" if others_green else "COLLATERAL"))
    if not (fired and others_green):
        dead += 1

base = run()
bnfail = report(base)
print("baseline re-run: %d checks, %d failures" % (len(base), bnfail))
print("--- selftest summary: %d perturbations, %d dead controls; baseline %d failures ---"
      % (len(CONTROLS), dead, bnfail))
sys.exit(1 if (dead or bnfail) else 0)