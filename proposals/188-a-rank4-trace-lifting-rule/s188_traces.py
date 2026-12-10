# -*- coding: utf-8 -*-
"""s188_traces.py -- verification for proposal 188 round 1.

Target: the two trace records that any restatement of the one-particle reading
of the trace must respect, appH L1501-1513.

Run:   python proposals/188-a-rank4-trace-lifting-rule/s188_traces.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

T7  The Fock trace on a d-dimensional one-particle model.  appH L1509 records
    Tr_{Sym^n} dGamma_F(h) = (n(n+1)/2) Tr h at d = 2.  The general formula is

        Tr_{Sym^n} dGamma_F(h) = [ n * C(n+d-1, d-1) / d ] * Tr h ,

    whose d = 2 specialization is n(n+1)/2.  Verified over d = 1..4 and
    n = 0..8 against random one-particle operators h (symmetric and complex),
    by the permutation-pair expansion of dgamma_trace, and independently by
    compressing the Kronecker-built d^n x d^n operator onto an orthonormal
    basis of Sym^n (dgamma_sym, small ranges only).
    NOTE ON SCOPE: this is a labelled finite-dimensional model computation, of
    the same kind as the d = 2 record itself.  It sharpens no claim of Problem A
    and is not a payload claim; it is recorded here because the package must
    respect the record it re-states.

T8  The recorded numbers.  At d = 2 the truncated Fock trace sum through N = 20
    is 1540 Tr h and its last term (n = 20) is 210 Tr h, the two figures of the
    item-186 review finding m1.  Reproduced exactly, and the closed formula
    cross-checked against two independent operators (dgamma_trace and
    dgamma_sym) on d = 1..3, n = 0..4 and d = 2, n = 5..10.

T9  Divergence.  The particle-number sum of the Fock trace diverges: the
    partial sums are strictly increasing from n = 2 and unbounded on the tested
    range, so no finite reading of the Fock trace exists.

T10 Not verified here.  The Hilbert--Schmidt factorization
    Tr_HS(Y(A x 1)Y*) = Tr(A) dim K (appH L1504) is NOT re-derived by this
    package: the explicit isometry Y of appH L1340 is not reproduced here, and
    the record is taken as established in the integrated item-186 paragraph.
    This package uses only its recorded consequence, that the trace diverges.

Every check has an injected counterexample that must fail.
"""
import itertools
import sys
from math import comb

import numpy as np

FIRED = []
DEAD = []


def check(name, ok, detail=''):
    if ok:
        print('  ok   %s %s' % (name, detail))
    else:
        print('  FAIL %s %s' % (name, detail))
        DEAD.append(name)


def control(name, fired):
    if fired:
        FIRED.append(name)
        print('  CTRL %-56s FIRED' % name)
    else:
        DEAD.append('control:' + name)
        print('  CTRL %-56s DEAD' % name)


def perms_of(S):
    """All distinct rearrangements of the weakly increasing tuple S, by recursion."""
    cnt = {}
    for v in S:
        cnt[v] = cnt.get(v, 0) + 1
    out = []
    prefix = []

    def rec(remaining):
        if not any(remaining.values()):
            out.append(tuple(prefix))
            return
        for v in sorted(remaining):
            if remaining[v]:
                remaining[v] -= 1
                prefix.append(v)
                rec(remaining)
                prefix.pop()
                remaining[v] += 1

    rec(cnt)
    return out


def dgamma_trace(h, d, n):
    """Trace of dGamma_F(h) on Sym^n, by the permutation-pair expansion.

    b_S = v_S/sqrt(N_S) with v_S the sum over the N_S distinct permutations of
    the multiset S.  dGamma_F(h) = sum_r h^{(r)}, so
        <b_S|dGamma_F(h)|b_S>
          = (1/N_S) sum_r sum_{p,q agree outside slot r} h_{p_r, q_r}
          = (1/N_S) sum_r sum_{groups} sum_{a,b} cnt_a cnt_b h_{ab},
    the groups being the permutations clustered by their entries outside slot r.
    This avoids building the d^n x d^n tensor operator at all.
    """
    h = np.asarray(h, dtype=complex)
    total = 0.0 + 0.0j
    for S in itertools.combinations_with_replacement(range(d), n):
        perms = perms_of(S)
        N = len(perms)
        acc = 0.0 + 0.0j
        for r in range(n):
            groups = {}
            for pm in perms:
                groups.setdefault(pm[:r] + pm[r + 1:], []).append(pm[r])
            for vals in groups.values():
                cnt = {}
                for a in vals:
                    cnt[a] = cnt.get(a, 0) + 1
                for a, ca in cnt.items():
                    for b, cb in cnt.items():
                        acc += ca * cb * h[a, b]
        total += acc / N
    return total


def sym_basis(d, n):
    """Orthonormal basis of Sym^n(C^d) inside (C^d)^x(n).

    For each weakly increasing multi-index S there are N_S distinct
    rearrangements; v_S is their sum normalised by 1/sqrt(N_S).  Distinct S
    give orthogonal vectors, so {b_S} is orthonormal and spans Sym^n."""
    out = []
    for S in itertools.combinations_with_replacement(range(d), n):
        perms = sorted(set(itertools.permutations(S)))
        v = np.zeros(d ** n, dtype=complex)
        for pm in perms:
            idx = 0
            for t in pm:
                idx = idx * d + t
            v[idx] += 1.0
        out.append(v / np.sqrt(len(perms)))
    return out


def dgamma_sym(h, d, n):
    """INDEPENDENT builder of Tr_{Sym^n} dGamma_F(h).

    Builds the FULL d^n x d^n operator dGamma_F(h) = sum_r h^(r) by Kronecker
    products, compresses it onto the orthonormal Sym^n basis of sym_basis, and
    sums the diagonal.  Shares no code with the permutation-pair expansion in
    dgamma_trace, so agreement is a real cross-check and not a common-mode
    error.  Note that the trace of the uncompressed operator is
    n*d^(n-1)*Tr h, which is NOT the Sym^n trace; the compression is what makes
    the two comparable.  Cost is O(d^(2n)), so it is run only on small ranges."""
    h = np.asarray(h, dtype=complex)
    if n == 0:
        return 0.0 + 0.0j
    op = np.zeros((d ** n, d ** n), dtype=complex)
    for r in range(n):
        op += np.kron(np.kron(np.eye(d ** r), h), np.eye(d ** (n - r - 1)))
    tot = 0.0 + 0.0j
    for v in sym_basis(d, n):
        tot += complex(np.vdot(v, op @ v))
    return tot


def formula(d, n):
    """The general-d coefficient n*C(n+d-1,d-1)/d."""
    if n == 0:
        return 0.0
    return n * comb(n + d - 1, d - 1) / d


def t7():
    print('T7  Tr_{Sym^n} dGamma_F(h) = [n*C(n+d-1,d-1)/d] Tr h, general d')
    rng = np.random.default_rng(18811)
    ok = True
    bad = []
    for d in range(1, 5):
        for n in range(0, 9):
            for _ in range(2):
                if _ % 2 == 0:
                    h = rng.normal(size=(d, d))
                    h = h + h.T                                  # symmetric
                else:
                    h = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
                got = dgamma_trace(h, d, n)
                want = formula(d, n) * np.trace(h)
                if not np.allclose(got, want, rtol=1e-9, atol=1e-9):
                    ok = False
                    bad.append((d, n, got, want))
    check('T7 general-d formula, d=1..4, n=0..8', ok,
          '' if ok else 'first mismatch %s' % (bad[:1],))
    # teeth: three wrong formulas must each fail somewhere in the range
    wrong = {
        'n*Tr h': lambda d, n: n * np.trace(np.eye(d)) / d,
        'C(n+d-1,d-1)*Tr h': lambda d, n: comb(n + d - 1, d - 1),
        '(n+1)*Tr h': lambda d, n: n + 1.0,
    }
    for name, f in wrong.items():
        fired = False
        for d in range(1, 5):
            for n in range(0, 9):
                if d == 1 and n == 0:
                    continue
                if abs(f(d, n) - formula(d, n)) > 1e-12:
                    fired = True
                    break
            if fired:
                break
        control('T7 tooth: wrong formula %r fails' % name, fired)


def t8():
    print('T8  the recorded d=2 numbers: sum through N=20 is 1540 Tr h, term n=20 is 210 Tr h')
    rng = np.random.default_rng(18812)
    d = 2
    N = 20
    total = 0.0
    last = 0.0
    for n in range(0, N + 1):
        c = formula(d, n)
        total += c
        if n == N:
            last = c
    check('T8 truncated sum through N=20 equals 1540', abs(total - 1540.0) < 1e-12,
          '(got %g)' % total)
    check('T8 the n=20 term equals 210', abs(last - 210.0) < 1e-12, '(got %g)' % last)
    # cross-check: the permutation-pair expansion against the compressed
    # Kronecker operator and against the closed formula.  `first` records the
    # FIRST mismatch, not the last, so the diagnostic points at the earliest
    # (d,n) that breaks.
    ok_num = True
    first = None
    pairs = [(dd, nn) for dd in (1, 2, 3) for nn in range(0, 5)]
    pairs += [(2, nn) for nn in range(5, 11)]
    for dd, nn in pairs:
        for k in range(2):
            if k == 0:
                hh = rng.normal(size=(dd, dd)) + rng.normal(size=(dd, dd)).T
            else:
                hh = rng.normal(size=(dd, dd)) + 1j * rng.normal(size=(dd, dd))
            a = dgamma_trace(hh, dd, nn)
            b = dgamma_sym(hh, dd, nn)
            c = formula(dd, nn) * np.trace(hh)
            if not (np.allclose(a, b, rtol=1e-9, atol=1e-9)
                    and np.allclose(a, c, rtol=1e-9, atol=1e-9)):
                ok_num = False
                if first is None:
                    first = (dd, nn, a, b, c)
    check('T8 expansion = Sym-compressed Kronecker = closed formula',
          ok_num, '' if ok_num else 'first mismatch %s' % (first,))
    # tooth: the UNcompressed tensor trace must NOT equal the Sym^n trace once
    # d >= 2 and n >= 2 -- this is the error the first version of this script made
    dd, nn = 2, 2
    hh = rng.normal(size=(dd, dd)) + 1j * rng.normal(size=(dd, dd))
    uncompressed = nn * dd ** (nn - 1) * np.trace(hh)
    control('T8 tooth: the full tensor trace differs from the Sym^n trace',
            abs(uncompressed - formula(dd, nn) * np.trace(hh)) > 1e-9)
    # teeth
    control('T8 tooth: the sum through N=19 is not 1540',
            abs(sum(formula(d, n) for n in range(0, N)) - 1540.0) > 1e-12)
    control('T8 tooth: the n=19 term is not 210',
            abs(formula(d, N - 1) - 210.0) > 1e-12)


def t9():
    print('T9  the particle-number sum diverges')
    d = 2
    parts = [formula(d, n) for n in range(0, 61)]
    inc = all(parts[n + 1] > parts[n] for n in range(1, 60))
    check('T9 partial-sum terms strictly increasing from n=2', inc)
    check('T9 terms unbounded on n<=60 (max %g)' % max(parts), max(parts) > 1e3)
    # the sum itself grows without bound
    s = 0.0
    grow = True
    prev = 0.0
    for n in range(0, 201):
        s += parts[n] if n < len(parts) else formula(d, n)
        if n >= 2 and s <= prev:
            grow = False
        prev = s
    check('T9 partial sums strictly increasing and unbounded', grow and s > 1e6,
          '(sum through n=200 is %.6g Tr h)' % s)
    control('T9 tooth: a bounded alternative would have to fail monotonicity',
            not all(formula(d, n) <= formula(d, n - 1) for n in range(2, 40)))


def place(mat, d, n):
    """Kronecker product over the n slots with `mat` placed in every slot:
    the identity is placed nowhere, so this builds dGamma_F on the full power."""
    out = np.array([[1.0 + 0.0j]])
    for _ in range(n):
        out = np.kron(out, mat)
    return out


def at_slot(a, d, n, slots):
    """Kronecker product over n slots with the operator `a` in each slot listed in
    `slots` and the identity elsewhere.  slot 0 is the leftmost factor."""
    out = np.array([[1.0 + 0.0j]])
    for r in range(n):
        out = np.kron(out, a if r in slots else np.eye(d))
    return out


def dgamma_full(a, d, n):
    """dGamma_F(a) = sum_r a in slot r, on the FULL tensor power (C^d)^x(n)."""
    if n == 0:
        return np.ones((1, 1), dtype=complex)
    op = np.zeros((d ** n, d ** n), dtype=complex)
    for r in range(n):
        op += at_slot(a, d, n, {r})
    return op


def slot_terms(a, b, d, n):
    """sum over ordered pairs of distinct slots (r, t) of (a in r)(b in t)."""
    op = np.zeros((d ** n, d ** n), dtype=complex)
    for r in range(n):
        for t in range(n):
            if r != t:
                op += at_slot(a, d, n, {r}) @ at_slot(b, d, n, {t})
    return op


def t11():
    print('T11 the product rule dGamma_F(a)dGamma_F(b) - dGamma_F(ab), exact slot form')
    print('    Expansion: (sum_r a_r)(sum_t b_t) = sum_{r!=t} a_r b_t + sum_r (ab)_r, so')
    print('    the defect is sum_{r!=t} a_r b_t: n(n-1) ordered slot terms, vanishing')
    print('    only at n = 1.  At n = 2 that is a x b + b x a, the right-hand side')
    print('    recorded at appH L1516-1517; at n >= 3 it is a sum of n(n-1) slot terms.')
    print('    SCOPE: this verifies a display the manuscript records and confirms the')
    print('    conclusion drawn from it (the defect vanishes only at n = 1).  It is not')
    print('    a payload claim, it proposes no replacement for the display, and the')
    print('    ordering datum it touches is a separate lead, not bundled here.')
    rng = np.random.default_rng(18813)
    ok = True
    ok_zero = True
    ok_nz = True
    bad = None
    for n in range(1, 5):
        for d in (2, 3):
            a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            b = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            lhs = dgamma_full(a, d, n) @ dgamma_full(b, d, n) - dgamma_full(a @ b, d, n)
            rhs = slot_terms(a, b, d, n)
            if not np.allclose(lhs, rhs, rtol=1e-9, atol=1e-9):
                ok = False
                if bad is None:
                    bad = (d, n, float(np.max(np.abs(lhs - rhs))))
            if n == 1 and np.max(np.abs(lhs)) > 1e-12:
                ok_zero = False
            if n >= 2 and np.max(np.abs(lhs)) < 1e-9:
                ok_nz = False
    check('T11 defect = sum_{r!=t} a_r b_t for d=2,3 and n=1..4', ok,
          '' if ok else 'first mismatch %s' % (bad,))
    check('T11 the defect vanishes at n=1 and is nonzero for n=2,3,4',
          ok_zero and ok_nz)
    # teeth: the recorded two-slot form must hold at n=2 and fail at n>=3
    d = 2
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    b = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    l2 = dgamma_full(a, d, 2) @ dgamma_full(b, d, 2) - dgamma_full(a @ b, d, 2)
    control('T11 tooth: the two-slot form holds at n=2 (the check is not vacuous)',
            np.allclose(l2, np.kron(a, b) + np.kron(b, a), rtol=1e-9, atol=1e-9))
    l3 = dgamma_full(a, d, 3) @ dgamma_full(b, d, 3) - dgamma_full(a @ b, d, 3)
    naive3 = (np.kron(a, np.kron(b, np.eye(d))) + np.kron(b, np.kron(a, np.eye(d)))
              + np.kron(np.eye(d), np.kron(a, b)) + np.kron(np.eye(d), np.kron(b, a)))
    control('T11 tooth: the two-slot form fails at n=3',
            not np.allclose(l3, naive3, rtol=1e-9, atol=1e-9))
    control('T11 tooth: the defect is not the single-slot sum a x b',
            not np.allclose(l3, np.kron(a, np.kron(b, np.eye(d))), rtol=1e-9, atol=1e-9))


def main():
    t7()
    t8()
    t9()
    t11()
    print('')
    print('ALL CHECKS PASS' if not DEAD else 'FAILURES: %s' % DEAD)
    print('CONTROLS FIRED %d  DEAD %d' % (len(FIRED), len(DEAD)))
    return 1 if DEAD else 0


if __name__ == '__main__':
    sys.exit(main())