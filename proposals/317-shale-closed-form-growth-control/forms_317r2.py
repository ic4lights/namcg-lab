"""Package 317, round 2: verify the CORRECTED conjugation- and spectral-form chains
(review-r1 findings F2 and F3) and exhibit the round-1 chains as counterexamples.

Round 1 recorded two wrong intermediate identities in the narrative (the integrated
snippet carried only the FINAL formulas, which the review re-verified as correct):

  F2  conjugation.  With M = D^{1/4} Xi D^{-1/4} and Xi antisymmetric,
        M^T = -D^{-1/4} Xi D^{1/4},
        ||M||_F^2 = Tr(M M^T) = -Tr(D^{1/4} Xi D^{-1/2} Xi D^{1/4})
                  = -Tr(D^{-1/2} Xi D^{1/2} Xi) = -Tr(Xi P) = -Tr(P Xi),  P = D^{1/2} Xi D^{-1/2}.
      Round 1 instead wrote ||M||_F^2 = Tr(D^{1/4} Xi D^{-1/2} Xi D^{-1/4}) = Tr(Xi D^{-1/2} Xi),
      which drops the transpose and the sign and mis-places an exponent.

  F3  spectral.  Correct intermediates:
        C2 = (1/2) sum_{i,k} (sqrt(lam_i/lam_k) - 1) Xi_ik^2
           = (1/4) sum_{i,k} (sqrt(lam_i/lam_k) + sqrt(lam_k/lam_i) - 2) Xi_ik^2
      whose diagonal terms vanish identically, giving the accepted final form
        C2 = (1/2) sum_{i<k} (sqrt(lam_i)-sqrt(lam_k))^2 / sqrt(lam_i lam_k) Xi_ik^2.
      Round 1 wrote a garbled intermediate containing a diagonal term that is not there.

Checks (each with a control that must FIRE):
  (A) exact rational 3x3 example: D = diag(1,16,81) so that D^{1/2}, D^{-1/2},
      D^{1/4}, D^{-1/4} are all rational; every identity above is checked in exact
      rational arithmetic with sympy, and the round-1 chains are shown to be wrong.
  (B) the 2x2 counterexample of the review (D = diag(1,4), Xi = [[0,1],[-1,0]]):
      the truth ||M||_F^2 = 5/2, C2 = 1/4; every round-1 intermediate is evaluated
      exactly and reported.
  (C) 200 random trials (N = 2..9, random real antisymmetric Xi, random SPD D):
      corrected identities hold to machine precision; the round-1 chains fail.
  (D) the diagonal of the spectral summand vanishes identically (both because
      Xi_ii = 0 and because the coefficient sqrt(1)+sqrt(1)-2 = 0).

Run from the repository root:
    python -I proposals/317-shale-closed-form-growth-control/forms_317r2.py
"""
import random

import numpy as np
import sympy as sp

TOL = 1e-11


# ------------------------------------------------------------------ helpers

def fro2(M):
    return float(np.real(np.trace(M @ M.conj().T)))


def spd(rng, N):
    A = rng.standard_normal((N, N))
    return A @ A.T + N * np.eye(N)


def antisym(rng, N):
    A = rng.standard_normal((N, N))
    return 0.5 * (A - A.T)


# ------------------------------------------------------------------ (A) exact example

def exact_example():
    print('(A) exact rational 3x3 example, D = diag(1,16,81)')
    D = sp.diag(sp.Integer(1), sp.Integer(16), sp.Integer(81))
    Xi = sp.Matrix([[0, 3, -1],
                    [-3, 0, 2],
                    [1, -2, 0]])
    lam = [D[i, i] for i in range(3)]
    Ds = sp.diag(*[sp.sqrt(d) for d in lam])         # D^{1/2} = diag(1,4,9)
    Dm = sp.diag(*[1 / sp.sqrt(d) for d in lam])     # D^{-1/2}
    Dq = sp.diag(*[sp.sqrt(sp.sqrt(d)) for d in lam])  # D^{1/4} = diag(1,2,3)
    Dmq = sp.diag(*[1 / sp.sqrt(sp.sqrt(d)) for d in lam])
    assert [Ds[i, i] for i in range(3)] == [1, 4, 9]
    assert [Dq[i, i] for i in range(3)] == [1, 2, 3]

    P = Ds * Xi * Dm
    M = Dq * Xi * Dmq
    TrXi2 = (Xi * Xi).trace()
    C2_trace = sp.Rational(1, 2) * (TrXi2 - (Ds * Xi * Dm * Xi).trace())
    C2_sq = sp.Rational(1, 4) * ((Xi - P) ** 2).trace()

    # F2 corrected chain
    nrmM = (M * M.T).trace()
    chain_ok = [
        ('||M||_F^2 == -Tr(D^{1/4} Xi D^{-1/2} Xi D^{1/4})',
         sp.simplify(nrmM + (Dq * Xi * Dm * Xi * Dq).trace())),
        ('||M||_F^2 == -Tr(D^{-1/2} Xi D^{1/2} Xi)',
         sp.simplify(nrmM + (Dm * Xi * Ds * Xi).trace())),
        ('||M||_F^2 == -Tr(Xi P)', sp.simplify(nrmM + (Xi * P).trace())),
        ('||M||_F^2 == -Tr(P Xi)', sp.simplify(nrmM + (P * Xi).trace())),
        ('||Xi||_F^2 == -Tr(Xi^2)', sp.simplify((Xi * Xi.T).trace() + TrXi2)),
    ]
    for name, val in chain_ok:
        print('    %-46s residual %s' % (name, val))
        assert val == 0, name

    C2_conj = sp.Rational(1, 2) * (nrmM - (Xi * Xi.T).trace())
    print('    C2 trace/square/conjugation = %s / %s / %s' % (C2_trace, C2_sq, C2_conj))
    assert C2_trace == C2_sq == C2_conj, 'final forms disagree exactly'

    # F3 corrected spectral chain, in the eigenbasis (here D is already diagonal)
    X = Xi  # D is already diagonal, so this is the eigenbasis
    s1 = sum(sp.sqrt(lam[i] / lam[k]) * X[i, k] ** 2
             for i in range(3) for k in range(3))
    n2 = sum(X[i, k] ** 2 for i in range(3) for k in range(3))
    mid1 = sp.Rational(1, 2) * (s1 - n2)
    s2 = sum((sp.sqrt(lam[i] / lam[k]) + sp.sqrt(lam[k] / lam[i]) - 2) * X[i, k] ** 2
             for i in range(3) for k in range(3))
    mid2 = sp.Rational(1, 4) * s2
    s3 = sum(sp.Rational(1, 2) * (sp.sqrt(lam[i]) - sp.sqrt(lam[k])) ** 2
             / sp.sqrt(lam[i] * lam[k]) * X[i, k] ** 2
             for i in range(3) for k in range(3) if i < k)
    print('    C2 mid1/mid2/i<k = %s / %s / %s' % (sp.nsimplify(mid1), sp.nsimplify(mid2),
                                                   sp.nsimplify(s3)))
    assert sp.simplify(mid1 - C2_trace) == 0, 'mid1'
    assert sp.simplify(mid2 - C2_trace) == 0, 'mid2'
    assert sp.simplify(s3 - C2_trace) == 0, 'i<k form'

    # diagonal of the summand vanishes identically
    diag_coef = [sp.simplify(sp.sqrt(lam[i] / lam[i]) + sp.sqrt(lam[i] / lam[i]) - 2)
                 for i in range(3)]
    print('    diagonal coefficients %s (all zero), diagonal Xi entries %s'
          % (diag_coef, [X[i, i] for i in range(3)]))
    assert all(c == 0 for c in diag_coef) and all(X[i, i] == 0 for i in range(3))

    # round-1 chains are wrong (teeth)
    r1_mid = (Dq * Xi * Dm * Xi * Dmq).trace()          # Tr(D^{1/4} Xi D^{-1/2} Xi D^{-1/4})
    r1_end = (Xi * Dm * Xi).trace()                     # Tr(Xi D^{-1/2} Xi)
    print('    round-1 chain: Tr(D^{1/4}XiD^{-1/2}XiD^{-1/4}) = %s, Tr(XiD^{-1/2}Xi) = %s,'
          ' truth ||M||_F^2 = %s' % (r1_mid, r1_end, nrmM))
    assert r1_mid != nrmM and r1_end != nrmM, 'round-1 chain accidentally correct'
    print('    => the round-1 conjugation chain is refuted exactly: FIRED')


# ------------------------------------------------------------------ (B) 2x2 counterexample

def two_by_two():
    print('\n(B) 2x2 counterexample D = diag(1,4), Xi = [[0,1],[-1,0]]')
    D = sp.diag(sp.Integer(1), sp.Integer(4))
    Xi = sp.Matrix([[0, 1], [-1, 0]])
    Ds = sp.diag(sp.Integer(1), sp.Integer(2))
    Dm = sp.diag(sp.Integer(1), sp.Rational(1, 2))
    Dq = sp.diag(sp.Integer(1), sp.sqrt(sp.Integer(2)))
    Dmq = sp.diag(sp.Integer(1), 1 / sp.sqrt(sp.Integer(2)))
    P = Ds * Xi * Dm
    M = Dq * Xi * Dmq
    nrmM = sp.simplify((M * M.T).trace())
    nrmXi = (Xi * Xi.T).trace()
    C2 = sp.Rational(1, 2) * ((Xi * Xi).trace() - (Ds * Xi * Dm * Xi).trace())
    print('    P = %s' % P.tolist())
    print('    truth: ||M||_F^2 = %s, ||Xi||_F^2 = %s, C2 = %s' % (nrmM, nrmXi, C2))
    assert nrmM == sp.Rational(5, 2), nrmM
    assert nrmXi == 2 and C2 == sp.Rational(1, 4)
    cands = {
        'Tr(D^{1/4}XiD^{-1/2}XiD^{-1/4})  (round-1 middle)':
            sp.simplify((Dq * Xi * Dm * Xi * Dmq).trace()),
        'Tr(Xi D^{-1/2} Xi)               (round-1 end)':
            sp.simplify((Xi * Dm * Xi).trace()),
        'Tr(D^{1/4}XiD^{-1/4})^2 as a plain square':
            sp.simplify((M * M).trace()),
        '-Tr(D^{-1/2}XiD^{1/2}Xi)         (corrected)':
            sp.simplify(-(Dm * Xi * Ds * Xi).trace()),
        '-Tr(Xi P)                        (corrected)':
            sp.simplify(-(Xi * P).trace()),
    }
    for k, v in cands.items():
        print('    %-46s = %s' % (k, v))
    assert sp.simplify(cands['-Tr(D^{-1/2}XiD^{1/2}Xi)         (corrected)'] - nrmM) == 0
    assert sp.simplify(cands['-Tr(Xi P)                        (corrected)'] - nrmM) == 0
    wrong = [k for k, v in cands.items() if sp.simplify(v - nrmM) != 0]
    assert len(wrong) >= 2, 'expected the round-1 candidates to fail'
    print('    => %d of %d candidates refute the round-1 chain: FIRED'
          % (len(wrong), len(cands)))


# ------------------------------------------------------------------ (C) random trials

def random_trials(ntri=200, seed=31702):
    print('\n(C) %d random trials (N=2..9)' % ntri)
    rng = random.Random(seed)
    np.random.seed(seed)
    worst = {'f2': 0.0, 'f3a': 0.0, 'f3b': 0.0, 'f3c': 0.0, 'f3d': 0.0, 'diag': 0.0}
    r1_wrong = 0
    for t in range(ntri):
        N = rng.randint(2, 9)
        D = spd(np.random, N)
        Xi = antisym(np.random, N)
        ev, V = np.linalg.eigh(D)
        s = np.sqrt(ev)
        D12 = (V * s) @ V.T
        Dm12 = (V / s) @ V.T
        D14 = (V * ev ** 0.25) @ V.T
        Dm14 = (V * ev ** -0.25) @ V.T
        P = D12 @ Xi @ Dm12
        M = D14 @ Xi @ Dm14
        scale = max(fro2(M), fro2(Xi), 1e-12)
        C2_trace = 0.5 * (np.trace(Xi @ Xi) - np.trace(D12 @ Xi @ Dm12 @ Xi))
        nrmXi = fro2(Xi)
        worst['f2'] = max(worst['f2'],
                          abs(fro2(M) + np.trace(Dm12 @ Xi @ D12 @ Xi)) / scale,
                          abs(fro2(M) + np.trace(Xi @ P)) / scale,
                          abs(fro2(M) + np.trace(P @ Xi)) / scale)
        # corrected conjugation formula for C2 itself
        C2_conj = 0.5 * (fro2(M) - nrmXi)
        assert abs(C2_conj - C2_trace) < 1e-9 * max(abs(C2_trace), 1e-12)
        # spectral intermediates in the eigenbasis
        Xe = V.T @ Xi @ V
        R = np.sqrt(ev[:, None] / ev[None, :])
        f3a = 0.5 * np.sum((R - 1.0) * Xe ** 2)
        f3b = 0.25 * np.sum((R + R.T - 2.0) * Xe ** 2)
        iu = np.triu_indices(N, 1)
        rr = ev[iu[0]] / ev[iu[1]]
        # (sqrt(lam_i)-sqrt(lam_k))^2 / sqrt(lam_i lam_k) = (sqrt(r) + 1/sqrt(r) - 2)
        # with r = lam_i/lam_k = lam_min/lam_max here (eigh returns ascending eigenvalues),
        # i.e. the weight W(r) = (1-sqrt r)^2 / sqrt r of scaling_317.py.
        f3c = 0.5 * np.sum((np.sqrt(rr) + 1 / np.sqrt(rr) - 2.0) * Xe[iu] ** 2)
        f3d = 0.5 * np.sum((1 - np.sqrt(rr)) ** 2 / np.sqrt(rr) * Xe[iu] ** 2)
        assert abs(f3c - f3d) < 1e-9 * max(abs(C2_trace), 1e-12)
        worst['f3d'] = max(worst['f3d'], abs(f3d - C2_trace) / max(abs(C2_trace), 1e-12))
        worst['f3a'] = max(worst['f3a'], abs(f3a - C2_trace) / max(abs(C2_trace), 1e-12))
        worst['f3b'] = max(worst['f3b'], abs(f3b - C2_trace) / max(abs(C2_trace), 1e-12))
        worst['f3c'] = max(worst['f3c'], abs(f3c - C2_trace) / max(abs(C2_trace), 1e-12))
        worst['diag'] = max(worst['diag'], float(np.max(np.abs(np.diag(R) + np.diag(R) - 2.0))))
        # teeth: the round-1 chain must fail on essentially every trial
        r1 = np.trace(D14 @ Xi @ Dm12 @ Xi @ Dm14)
        if abs(r1 - fro2(M)) > 1e-9 * scale:
            r1_wrong += 1
    print('    worst residuals: F2 %.2e  F3a %.2e  F3b %.2e  F3c %.2e  F3d %.2e  diag %.2e'
          % (worst['f2'], worst['f3a'], worst['f3b'], worst['f3c'], worst['f3d'],
             worst['diag']))
    assert max(worst[k] for k in worst) < TOL, worst
    assert r1_wrong == ntri, 'round-1 chain matched on %d/%d trials' % (ntri - r1_wrong, ntri)
    print('    round-1 conjugation chain fails on %d/%d trials: FIRED' % (r1_wrong, ntri))


def main():
    exact_example()
    two_by_two()
    random_trials()
    print('\nALL CHECKS PASS.  Corrected F2/F3 chains verified exactly and numerically;')
    print('the round-1 chains are refuted, so the corrections in the record are real.')


if __name__ == '__main__':
    main()