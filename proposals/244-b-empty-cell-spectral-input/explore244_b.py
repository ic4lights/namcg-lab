"""Item 244 round 1 - exploration B.

Constant-tau vanishing-jump family:  tau_j = e^eta, sigma_j = 0, rays chi_j = j*pi.

Derived (see proposal):
  A(mu) = P(mu) J,  tr A = 2 cosh(eta) cos(pi mu),  det A = 1
  M = A^{2n},  tr M = 2 T_{2n}(cosh(eta) cos(pi mu))
  certified set  S_eta = { mu : cos(pi mu) = cos(pi k/n) sech(eta), k=0..n }
                       =  union_k { u_k + 2j } U { -u_k + 2j },  u_k = arccos(...)/pi
  multiplicity  d_k = 2 at every certified root for eta != 0  (M = I there)
  Bessel integrand  D(x) = sum_{mu in S_eta} e^{-x} I_mu(x)      [weight 2 folded in]
  Prediction:  D(x) = (n+1) + exponentially small.

Run:  python -I explore244_b.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.special import iv

np.seterr(all='ignore')


def u_k(k, n, eta):
    """The n+1 base offsets u_k in (0,1)."""
    z = np.cos(np.pi * np.asarray(k, dtype=float) / n) / np.cosh(eta)
    return np.arccos(np.clip(z, -1.0, 1.0)) / np.pi


def certified_set(n, eta, Nper=60):
    """Signed certified set in [-2*Nper, 2*Nper]."""
    us = np.atleast_1d(np.asarray(u_k(np.arange(n + 1), n, eta), dtype=float))
    out = []
    for a in us:
        out.append(np.atleast_1d(a + 2 * np.arange(-Nper, Nper + 1)))
        out.append(np.atleast_1d(-a + 2 * np.arange(-Nper, Nper + 1)))
    return np.unique(np.round(np.concatenate(out), 12))


def D(x, n, eta, Nper=200, tol=1e-14):
    """sum_{mu in S_eta} e^{-x} I_mu(x); orders up to 2*Nper*2+1."""
    S = certified_set(n, eta, Nper=Nper)
    S = S[np.abs(S) <= 1e6]
    keep = np.abs(S) < 30.0 * np.sqrt(max(x, 1.0)) + 30.0
    S = S[keep]
    if len(S) == 0:
        return 0.0
    return float(np.sum(np.exp(-x + np.log(iv(np.abs(S), x)))))


def Dpred(x, n, eta, mmax=None):
    """Independent check: direct Bessel sum over the analytic positive-root set."""
    us = np.atleast_1d(np.asarray(u_k(np.arange(n + 1), n, eta), dtype=float))
    # positive roots: u_k + 2j (j>=0) and 2j - u_k (j>=1); each weight d=2
    pos = []
    for a in us:
        pos.append(np.atleast_1d(a + 2 * np.arange(0, 120)))
        pos.append(np.atleast_1d(2 * np.arange(1, 120) - a))
    pos = np.unique(np.round(np.concatenate(pos), 12))
    assert len(pos) > 0
    pos = pos[pos >= 0]
    keep = np.abs(pos) < 40.0 * np.sqrt(max(x, 1.0)) + 40.0
    pos = pos[keep]
    return float(2.0 * np.sum(np.exp(-x + np.log(iv(pos, x)))))


def zero_cell(n, eta):
    """Is the open zero cell (0, 1/(2n)) occupied?  (appH L2524 criterion.)"""
    mu1 = np.arccos(1.0 / np.cosh(eta)) / np.pi
    return mu1 < 1.0 / (2.0 * n), mu1


def eta_star(n, M=400):
    """Threshold eta*(n): cosh(eta) cos(pi/(2n)) = 1.  appH L2524."""
    from scipy.optimize import brentq
    return brentq(lambda e: np.cosh(e) * np.cos(np.pi / (2 * n)) - 1.0, 1e-12, 5.0)


if __name__ == '__main__':
    print('=' * 96)
    print('B0  analytic certified set vs brute-force trace scan (n=2, eta=0.3)')
    print('=' * 96)
    import explore244_a as A
    n, eta = 2, 0.3
    t, s = A.fam_uniform(n, eta)
    r = A.certified(t, s, 3.0, h=1e-4)
    an = certified_set(n, eta)
    an = an[(an >= -3.0) & (an <= 3.0)]
    print('  brute-force certified in [-3,3]:', np.round(r, 6))
    print('  analytic         in [-3,3]:', np.round(an, 6))
    print('  counts:', len(r), len(an))
    print('  agreement:', np.allclose(np.sort(r), np.sort(an), atol=1e-5))

    print()
    print('=' * 96)
    print('B1  multiplicity d_k at the analytic roots:  M - I  (expect d=2 for eta != 0)')
    print('=' * 96)
    n, eta = 2, 0.3
    t, s = A.fam_uniform(n, eta)
    for a in u_k(np.arange(n + 1), n, eta):
        for mu in [a, 2 - a]:
            M = A.M_of(float(mu), t, s)
            dev = np.abs(M - np.eye(2)).max()
            print(f'  mu={mu:.8f}  ||M - I||_max = {dev:.3e}   ->  d = '
                  f'{"2" if dev < 1e-9 else "1"}')

    print()
    print('=' * 96)
    print('B2  Bessel integrand D(x) on the constant-tau family  (prediction: n+1)')
    print('=' * 96)
    for n, etas in [(1, [0.2, 0.5, 1.0]), (2, [0.1, 0.3, 0.5, 1.0, 2.0]),
                    (3, [0.3, 1.0]), (4, [0.5])]:
        for eta in etas:
            row = []
            for x in [2.0, 5.0, 20.0, 50.0, 100.0, 200.0]:
                row.append(D(x, n, eta))
            print(f'  n={n} eta={eta:<4}  ' + '  '.join(f'x={x}:{v:.9f}' for x, v in zip([2, 5, 20, 50, 100, 200], row)))
            print(f'          n+1 = {n+1}    D(200)-(n+1) = {row[-1]-(n+1):+.3e}   '
                  f'D(200)-D(100) = {row[-1]-row[-2]:+.3e}')

    print()
    print('=' * 96)
    print('B3  independent cross-check: positive-root set with weight 2  (must equal B2)')
    print('=' * 96)
    for n, eta in [(2, 0.3), (2, 1.0), (3, 1.0)]:
        for x in [5.0, 50.0]:
            a = D(x, n, eta)
            b = Dpred(x, n, eta)
            print(f'  n={n} eta={eta} x={x:5.1f}   signed-set sum = {a:.10f}   '
                  f'positive-weighted sum = {b:.10f}   diff = {a-b:+.2e}')

    print()
    print('=' * 96)
    print('B4  zero cell and the item-243 threshold eta*(n)')
    print('=' * 96)
    for n in [2, 3, 4, 5, 10]:
        occ, mu1 = zero_cell(n, eta_star(n))
        print(f'  n={n:<3} eta*={eta_star(n):.6f}  (pi/(2n)+pi^3/(48n^3) = '
              f'{np.pi/(2*n)+np.pi**3/(48*n**3):.6f})  mu1(eta*)={mu1:.6f} '
              f'(= 1/(2n) = {1/(2*n):.6f})  cell occupied at eta*: {occ}')
    print()
    print('  eta slightly above eta*: cell empty, tr M(0) > 2  (item-243 counterexample interval)')
    for n in [2, 3, 5]:
        e = eta_star(n) * 1.2
        occ, mu1 = zero_cell(n, e)
        T = np.exp(2 * n * e)
        print(f'    n={n} eta=1.2*eta*={e:.6f}: mu1={mu1:.6f} > 1/(2n)={1/(2*n):.6f} -> '
              f'cell EMPTY, T=e^(2n eta)={T:.4f} > e^pi={np.exp(np.pi):.4f}, '
              f'trM(0)-2 = {np.exp(2*n*e)+np.exp(-2*n*e)-2:.4f}')