"""Scaling study for package 316: does the Shale sum of the NAMCG deformation
diverge under lattice refinement?

Xi = [T_kappa, chi] with T_kappa the appH-L2763 symmetric shift by m along one
axis and weight kappa supported on pairs crossing the boundary of the region
chi, and beta = 1/2 (O - D^{1/2} O D^{-1/2}), O = expm(eps*Xi).

The mean-number sum is
    Shale(eps) = Tr( D^{1/2} beta^T D^{-1/2} beta ),
the mean of the number operator of omega_0 in the state omega_0 o alpha_eps
(appH E2b); explore_316.py verifies this.  CORRECTED 2026-12-28 (review-r2 M1):
this earlier docstring asserted Shale(eps) = ||beta||^2_HS, which is FALSE.
By cyclicity Shale(eps) = ||D^{-1/4} beta D^{1/4}||_F^2 = ||D^{1/4} beta^T
D^{-1/4}||_F^2 exactly, but Shale(eps) != ||beta||_F^2 (ratio 0.2717 at
d=1,n=24,m=5,eps=0.7; see norms_316.py).  The phrase "one-particle metric"
has 0 occurrences in the manuscript and the round-3 payload carries no such
gloss.  Docstring-only correction; every printed number is unchanged.

Refinement: box of fixed physical size, n sites per axis, spacing a = 1/n,
separation m sites with m = max(1, round(b*n)), b = 0.1.  In one dimension this
holds the physical separation |b| = m/n within half a lattice spacing of 0.1
(0.125, 0.0938, 0.0938, 0.1016, 0.1016 for n = 16, 32, 64, 128, 256).  In two and
three dimensions m is clamped to 1 over the ranges used (n <= 12 and n <= 8), so
the separation is one lattice site and the PHYSICAL separation m/n DECREASES with
the box; those runs are a refinement at fixed lattice separation, not at fixed
physical separation.  See review-r1 finding M2.
"""
import numpy as np
import itertools

EPS = 0.3


def lap1(n):
    T = np.zeros((n, n))
    for i in range(n):
        T[i, i] = 2.0
        if i > 0:
            T[i, i - 1] = -1.0
        if i < n - 1:
            T[i, i + 1] = -1.0
    return T


def kron_list(mats):
    out = mats[0]
    for M in mats[1:]:
        out = np.kron(out, M)
    return out


def shift_axis(N, n, d, axis, m, w):
    """Weighted shift by m along `axis` on the d-dimensional box lattice."""
    mats = []
    for a in range(d):
        if a == axis:
            T = np.zeros((n, n))
            for y in range(n):
                if y + m < n:
                    T[y, y + m] += w[y]
                if y - m >= 0:
                    T[y, y - m] += w[y - m]
            mats.append(T)
        else:
            mats.append(np.eye(n))
    return kron_list(mats)


def chi_axis(n, d, axis, frac=0.5):
    v = np.zeros(n)
    v[: int(frac * n)] = 1.0
    mats = []
    for a in range(d):
        mats.append(v if a == axis else np.ones(n))
    return kron_list(mats)


def kappa_axis(n, axis, m, chi_vec):
    """kappa on pairs crossing the boundary along `axis`."""
    w = np.zeros(n)
    for y in range(n - m):
        if chi_vec[y] != chi_vec[y + m]:
            w[y] = -0.5 * (chi_vec[y] - chi_vec[y + m])
    return w


def run(d, n, m, eps=EPS, verbose=True):
    N = n ** d
    mats = [lap1(n)] * d
    D = kron_list(mats)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T

    chi_vec = np.zeros(n)
    chi_vec[: n // 2] = 1.0
    w = kappa_axis(n, 0, m, chi_vec)
    T = shift_axis(N, n, d, 0, m, w)
    chi = chi_axis(n, d, 0)
    CH = np.diag(chi)
    Xi = T @ CH - CH @ T

    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real

    beta = 0.5 * (O - D12 @ O @ Dm12)
    shale = float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))
    # first-order Shale sum for comparison: beta_1 = -1/2 [D^{1/2}, Xi] D^{-1/2}
    b1 = -0.5 * (D12 @ Xi - Xi @ D12) @ Dm12
    shale1 = float(np.real(np.trace(D12 @ b1.T @ Dm12 @ b1)))
    res = {
        "d": d, "n": n, "N": N, "m": m, "eps": eps,
        "shale": shale, "shale_first_order": shale1,
        "ortho_err": float(np.max(np.abs(O.T @ O - np.eye(N)))),
        "xi_antisym_err": float(np.max(np.abs(Xi + Xi.T))),
        "nnz_xi": int(np.count_nonzero(Xi)),
    }
    if verbose:
        print(res)
    return res


if __name__ == "__main__":
    import sys
    b = 0.1
    for d, ns in ((1, (8, 16, 32, 64, 128)), (2, (6, 8, 12, 16)), (3, (5, 6, 8, 10))):
        print("=== d =", d)
        for n in ns:
            m = max(1, int(round(b * n)))
            run(d, n, m)