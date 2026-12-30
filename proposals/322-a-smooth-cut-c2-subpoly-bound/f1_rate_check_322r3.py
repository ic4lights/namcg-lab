# -*- coding: utf-8 -*-
"""
f1_rate_check_322r2.py -- package 322, ROUND 2.  Independent verification of the
gatekeeper finding F1 (review-r1.md L48 and "Corrected snippet" L66-74).

WHAT IS CHECKED
---------------
review-r1 F1: proposal-r1.md section 4 (L180) and claim-table row 13 (L279) stated

    E_g ~ e^{-(1-2b)/c}                                     (WRONG as an asymptotic)

The correct tanh-asymptotic rate is

    E_g ~ e^{-2(1-2b)/c},     E_g / e^{-2(1-2b)/c} -> 2(1 - e^{-2b/c})^2,

because E_g = g[0] + g[N-1] = h[0]^2 + h[N-1]^2 is a sum of SQUARES of
h ~ e^{-(1-2b)/c}.  This script re-derives that rate from the profile definition
(nothing is copied from the review) and measures it independently.

This is a VERIFICATION script for a proposal-document correction.  It asserts no
new theorem, changes no payload byte, and touches no manuscript file.

ANALYTIC DERIVATION (carried out for round 2, not copied from review-r1)
-----------------------------------------------------------------------
Profile (proposal-r1.md "Research and reasoning", notation block):

    chi[y] = chi_bar(y/n),   chi_bar(x) = (1 - tanh((x - 1/2)/c))/2,
    m = max(1, round(b n)),  N = n - m,
    h[y] = chi[y] - chi[y+m],  g = h^2,  E_g = g[0] + g[N-1].

Exact logistic form (V0, verified symbolically to 0 by sympy): with
u = (x - 1/2)/c,  1 - tanh(u) = 2/(e^{2u} + 1), hence

    chi_bar(x) = 1/(exp(2(x-1/2)/c) + 1).

This form is used for all numerics because the (1 - tanh)/2 form cancels to
~1e-8 relative at the arguments here (V0 measures exactly that).

Write A = e^{-1/c} and B = e^{-(1-2b)/c}.  Then for 0 < b < 1/2,

    chi_bar(0) = 1/(1 + A),               chi_bar(b)   = 1/(1 + B),
    chi_bar(1-b) = B/(1+B),               chi_bar(1)   = A/(1+A),

the last two by the exact reflection chi_bar(1-x) = 1 - chi_bar(x) (V0b,
verified symbolically to 0).  Hence, EXACTLY (V1, verified symbolically to 0):

    h[0]   = chi_bar(0) - chi_bar(b)   = (B - A)/((1+A)(1+B)),
    h[N-1] = chi_bar(1-b) - chi_bar(1) = (B - A)/((1+A)(1+B))   [same, by reflection],

so BOTH lattice ends carry the SAME leading factor, and

    h[0]/B   = (1 - A/B)/((1+A)(1+B)) = (1 - e^{-2b/c})/((1+A)(1+B)),
    E_g/B^2  = 2(1 - e^{-2b/c})^2 / ((1+A)^2 (1+B)^2)  ->  2(1 - e^{-2b/c})^2.

Two consequences, both asserted below:
  (i)   E_g ~ e^{-2(1-2b)/c} with the O(1) prefactor 2(1-e^{-2b/c})^2;
  (ii)  E_g/e^{-(1-2b)/c} = B * (E_g/B^2) -> 0, so the round-1 statement is not
        merely loose but false as an asymptotic equivalence.

The denominator (1+A)^2(1+B)^2 = 1 + O(e^{-1/c} + e^{-(1-2b)/c}) is a
genuine part of the finite-c value, NOT of the rate: V2 shows the measured
ratio matches the residual-corrected
prediction 2(1-e^{-2b/c})^2/((1+A)^2(1+B)^2) to 4e-5, i.e. the whole deviation
from the bare prefactor is accounted for by the derived factor.

LOAD-BEARING STATUS (unchanged by F1)
-------------------------------------
The sub-polynomial conclusion needs only "E_g bounded uniformly in n for fixed
(c,b)" (proposal-r1 claim 11), proved from chi in [0,1] without using the rate.
The rate is a strengthening only.  F1 is therefore non-load-bearing,
conservative (it under-claimed the exponential smallness) and
proposal-document-only: the shipped payload says just "exponentially small in
1/c for b < 1/2", which carries no exponent and needs no change.

Run from the repository root:
    python -I proposals/322-a-smooth-cut-c2-subpoly-bound/f1_rate_check_322r2.py
"""
import os
import re
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))

FAILS = []


def check(ok, label):
    print('%-6s %s' % ('OK' if ok else 'FAIL', label))
    if not ok:
        FAILS.append(label)


# --------------------------------------------------------------------------
# profile and end data (same conventions as c2_tanh_bound_322.py)
# --------------------------------------------------------------------------
def chi_bar(x, c):
    """Logistic form 1/(exp(2(x-1/2)/c)+1): the exact rewrite of (1-tanh)/2."""
    return 1.0 / (np.exp(2.0 * (x - 0.5) / c) + 1.0)


def chi_tanh(x, c):
    """The profile exactly as written in the manuscript (reference form)."""
    return 0.5 * (1.0 - np.tanh((x - 0.5) / c))


def m_of(n, b):
    return max(1, int(round(b * n)))


def end_data(n, c, b):
    """E_g, h[0], h[N-1] on the box lattice, m = max(1, round(bn)), N = n - m."""
    m = m_of(n, b)
    N = n - m
    h0 = chi_bar(0.0, c) - chi_bar(m / n, c)
    hN = chi_bar((N - 1) / n, c) - chi_bar((n - 1) / n, c)
    return h0 * h0 + hN * hN, h0, hN


# --------------------------------------------------------------------------
# V0/V0b/V1 : the three algebraic identities, symbolically and numerically
# --------------------------------------------------------------------------
def v0():
    print('V0/V1 algebraic identities')
    u = sp.symbols('u', real=True)
    d = sp.simplify(sp.expand(((1 - sp.tanh(u).rewrite(sp.exp)) / 2)
                              - 1 / (sp.exp(2 * u) + 1)))
    check(d == 0, 'V0 (1-tanh u)/2 == 1/(exp(2u)+1)  [sympy simplify -> %s]' % d)

    A, B = sp.symbols('A B', positive=True)
    d1 = sp.simplify((1 / (1 + A) - 1 / (1 + B)) - (B - A) / ((1 + A) * (1 + B)))
    check(d1 == 0, 'V1 h[0] = (B-A)/((1+A)(1+B))  [sympy simplify -> %s]' % d1)

    x, c = sp.symbols('x c', positive=True)
    cb = lambda t: 1 / (sp.exp(2 * (t - sp.Rational(1, 2)) / c) + 1)
    d2 = sp.simplify(cb(1 - x) - (1 - cb(x)))
    check(d2 == 0, 'V0b reflection chi_bar(1-x) = 1 - chi_bar(x)  [sympy -> %s]'
          % d2)

    # numerics: the logistic form reproduces the tanh definition to the
    # cancellation limit of the tanh form itself (1 - tanh(u) cancels at |u|>4)
    worst = 0.0
    for cc in (0.05, 0.1, 0.25, 0.5):
        for xx in (0.0, 0.05, 0.1, 0.2, 0.5, 0.8, 0.9, 0.95, 1.0):
            a, d = chi_bar(xx, cc), chi_tanh(xx, cc)
            if d != 0.0:
                worst = max(worst, abs(a - d) / abs(d))
    check(worst < 1e-7,
          'V0n logistic form == tanh definition (worst rel %.2e; the residual is '
          'the cancellation of 1-tanh(u) in the reference form, not an error in '
          'the rewrite)' % worst)

    wr = 0.0
    for cc in (0.05, 0.1, 0.25):
        for xx in np.linspace(0.0, 1.0, 201):
            wr = max(wr, abs(chi_bar(1 - xx, cc) - (1 - chi_bar(xx, cc))))
    check(wr < 1e-15, 'V0bn reflection numerically (max abs %.2e)' % wr)

    # V1 numerically, at the cancellation limit: both chi values are ~1, so the
    # difference carries absolute error ~eps, not relative error.
    wabs = 0.0
    for cc in (0.05, 0.1, 0.2, 0.25):
        for bb in (0.02, 0.05, 0.1, 0.2, 0.3, 0.45):
            Aa = np.exp(-1.0 / cc)
            Bb = np.exp(-(1.0 - 2.0 * bb) / cc)
            lhs = chi_bar(0.0, cc) - chi_bar(bb, cc)
            rhs = (Bb - Aa) / ((1 + Aa) * (1 + Bb))
            wabs = max(wabs, abs(lhs - rhs))
    check(wabs < 1e-14,
          'V1n h[0] identity numerically (max ABS diff %.2e; cancellation-limited '
          'since chi_bar(0), chi_bar(b) ~ 1)' % wabs)


# --------------------------------------------------------------------------
# V2 : the corrected rate, with the derived residual factor
# --------------------------------------------------------------------------
def v2():
    print()
    print('V2 corrected rate E_g ~ e^{-2(1-2b)/c}, m/n = b exactly, n = 1e6')
    print('    %-6s %-6s %-12s %-12s %-12s %-10s' %
          ('c', 'b', 'measured', 'prefactor', 'resid-corr', 'dev/resid'))
    worst_resid = 0.0
    worst_bare = 0.0
    for cc in (0.1, 0.05):
        for bb in (0.05, 0.1):
            n = 10 ** 6
            m = int(round(bb * n))
            assert abs(m / n - bb) < 1e-15
            h0 = chi_bar(0.0, cc) - chi_bar(bb, cc)
            hN = chi_bar(1 - bb - 1.0 / n, cc) - chi_bar(1 - 1.0 / n, cc)
            E = h0 * h0 + hN * hN
            Aa = np.exp(-1.0 / cc)
            Bb = np.exp(-(1.0 - 2.0 * bb) / cc)
            meas = E / np.exp(-2.0 * (1.0 - 2.0 * bb) / cc)
            pref = 2.0 * (1.0 - np.exp(-2.0 * bb / cc)) ** 2
            resid = pref / ((1 + Aa) ** 2 * (1 + Bb) ** 2)
            worst_resid = max(worst_resid, abs(meas - resid) / resid)
            worst_bare = max(worst_bare, abs(meas - pref) / pref)
            print('    %-6g %-6g %-12.8f %-12.8f %-12.8f %+10.2e'
                  % (cc, bb, meas, pref, resid, (meas - resid) / resid))
    check(worst_resid < 1e-3,
          'V2 measured ratio == 2(1-e^{-2b/c})^2/((1+A)^2(1+B)^2) to %.1e '
          '(the derived O(e^{-1/c} + e^{-(1-2b)/c}) residual, dominated by '
          'e^{-(1-2b)/c}, accounts for the whole deviation '
          'from the bare prefactor)' % worst_resid)
    check(worst_bare < 1e-3,
          'V2b the bare prefactor 2(1-e^{-2b/c})^2 is matched to %.1e relative '
          '(well inside the O(e^{-1/c} + e^{-(1-2b)/c}) residual)' % worst_bare)


# --------------------------------------------------------------------------
# V3 : refinement at fixed (c,b) on the actual lattice
# --------------------------------------------------------------------------
def v3():
    print()
    print('V3 refinement at fixed (c,b), lattice m = max(1, round(bn))')
    for cc, bb in ((0.1, 0.05), (0.05, 0.1)):
        pref = 2.0 * (1.0 - np.exp(-2.0 * bb / cc)) ** 2
        print('    c=%g b=%g  prefactor %.6f' % (cc, bb, pref))
        devs = []
        for n in (2 ** 8, 2 ** 12, 2 ** 16, 2 ** 19):
            E, _, _ = end_data(n, cc, bb)
            r = E / np.exp(-2.0 * (1.0 - 2.0 * bb) / cc)
            devs.append(r - pref)
            print('      n=%7d  ratio %.6f  dev %+.2e' % (n, r, r - pref))
        # The deviation is NOT monotone.  With dev = ratio - prefactor it is the sum
        # of an n-independent residual pref*(R-1), R = 1/((1+A)^2(1+B)^2),
        # R-1 ~ -2(A+B), hence NEGATIVE (the O(e^{-1/c} + e^{-(1-2b)/c})
        # residual, dominated by e^{-(1-2b)/c}), and an n-dependent lattice
        # offset from (N-1)/n = 1-b-1/n and round(bn) that is POSITIVE at
        # moderate n and crosses slightly negative only at n=2^19 for
        # (0.1,0.05) and stays positive for (0.05,0.1): what crosses zero is
        # the offset against the fixed negative residual.  What must hold is
        # that the deviation COLLAPSES.
        check(abs(devs[3]) < abs(devs[0]) / 100.0,
              'V3  |dev| collapses by >100x from n=2^8 to 2^19 (%.2e -> %.2e)'
              % (abs(devs[0]), abs(devs[3])))
        check(abs(devs[3]) < 1e-3,
              'V3  |dev| < 1e-3 at n=2^19 (%.2e), so the ratio converges to the '
              'derived prefactor' % abs(devs[3]))
        # the r1 rate is excluded by orders of magnitude at every n
        for n, dv in zip((2 ** 8, 2 ** 19), devs):
            E, _, _ = end_data(n, cc, bb)
            r1 = E / np.exp(-(1.0 - 2.0 * bb) / cc)
            check(r1 < 1e-3,
                  'V3  E_g/e^{-(1-2b)/c} = %.2e << 1 at n=%d (r1 rate excluded)'
                  % (r1, n))


# --------------------------------------------------------------------------
# V4 : explicit refutation of the round-1 rate
# --------------------------------------------------------------------------
def v4():
    print()
    print('V4 refutation of E_g ~ e^{-(1-2b)/c}')
    for cc in (0.1, 0.05):
        for bb in (0.05, 0.1):
            seq = []
            for n in (2 ** 8, 2 ** 12, 2 ** 16, 2 ** 19):
                E, _, _ = end_data(n, cc, bb)
                seq.append(E / np.exp(-(1.0 - 2.0 * bb) / cc))
            print('      c=%g b=%g  ratios %s'
                  % (cc, bb, ' '.join('%.3e' % s for s in seq)))
            check(seq[-1] < seq[0],
                  'V4  E_g/e^{-(1-2b)/c} decreases with n at c=%g b=%g' % (cc, bb))
    check(max(end_data(2 ** 19, cc, bb)[0]
              / np.exp(-(1.0 - 2.0 * bb) / cc)
              for cc in (0.1, 0.05) for bb in (0.05, 0.1)) < 1e-3,
          'V4b all four (c,b): E_g/e^{-(1-2b)/c} < 1e-3 and -> 0, so the round-1 '
          'exponent is not the rate')

    for cc, bb in ((0.1, 0.05), (0.05, 0.1)):
        E, _, _ = end_data(2 ** 19, cc, bb)
        q = ((E / np.exp(-(1.0 - 2.0 * bb) / cc))
             / (E / np.exp(-2.0 * (1.0 - 2.0 * bb) / cc)))
        check(abs(q - np.exp(-(1.0 - 2.0 * bb) / cc)) < 1e-12,
              'V4c the two candidate rates differ by exactly e^{-(1-2b)/c} '
              '(c=%g b=%g, got %.6e)' % (cc, bb, q))


# --------------------------------------------------------------------------
# V5 : the load-bearing claim is rate-free
# --------------------------------------------------------------------------
def v5():
    print()
    print('V5 the load-bearing claim (E_g bounded uniformly in n) uses no rate')
    worst = 0.0
    for cc in (0.05, 0.1, 0.25, 0.5):
        for bb in (0.05, 0.1, 0.2):
            mx = max(end_data(n, cc, bb)[0]
                     for n in (16, 32, 64, 128, 256, 512, 1024, 4096))
            worst = max(worst, mx)
            check(mx <= 2.0, 'V5  E_g <= 2 at c=%g b=%g over n=16..4096 '
                             '(max %.4e)' % (cc, bb, mx))
    check(worst <= 2.0,
          'V5b sup E_g over the grid %.4e <= 2 (chi in [0,1]); the sub-polynomial '
          'conclusion is independent of the rate' % worst)


# --------------------------------------------------------------------------
# V6 : F1 cannot touch the payload
# --------------------------------------------------------------------------
def v6():
    print()
    print('V6 payload and package-internal consistency')
    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read().decode('ascii')
    frag = ('is exponentially small in \\(1/c\\) for \\(b<1/2\\), because '
            r'\(\chi\) approaches its endpoint values only exponentially away '
            'from the ramp')
    check(frag in src,
          'V6  payload sentence present verbatim and RATE-FREE (no exponent to '
          'correct; F1 is proposal-document-only)')
    exps = re.findall(r'e\^\{[^}]*\}', src)
    check(not [e for e in exps if '2b' in e or '1-2' in e],
          'V6b no exponential RATE in the payload (found %r, all phase factors)'
          % (exps,))
    doc = open(os.path.join(HERE, 'c2_tanh_bound_322.py'), 'rb').read().decode('utf-8')
    check('E_g = O(exp(-2(1-2b)/c))' in doc,
          'V6c c2_tanh_bound_322.py L33 already states E_g = O(exp(-2(1-2b)/c)); '
          'round 2 restores proposal/script consistency')
    r1 = open(os.path.join(HERE, 'proposal-r1.md'), 'rb').read().decode('utf-8')
    n_wrong = r1.count('e^{-(1\u22122b)/c}')
    check(n_wrong == 2,
          'V6d proposal-r1.md carries the wrong rate exactly twice (L180 and '
          'L279), the two locations review-r1 names')


def main():
    print('=== f1_rate_check_322r2.py : independent check of review-r1 F1 ===')
    v0()
    v2()
    v3()
    v4()
    v5()
    v6()
    print()
    if FAILS:
        print('FAILED checks: %r' % FAILS)
        return 1
    print('All F1 rate checks passed.')
    print('Done (V0-V6).')
    return 0


if __name__ == '__main__':
    sys.exit(main())