"""Proposal 266 r2 (F6): displacement invariance of S_D beyond Gaussian states.
Argument: a Weyl displacement W(s) = exp(i s (dr^T J r)) has a generator linear in the canonical fields; fields in D and in
its complement commute, so W = W_D (x) W_Dbar, a product of local unitaries, and S_D(W rho W^+) = S_D(rho) for ANY state.
Check: two modes (D = mode a, Dbar = mode b), Fock truncation n_max; the truncated generator i(s a^+ - s* a) is exactly
anti-Hermitian, so its exponential is exactly unitary and acts as a product of local unitaries.  State: random
NON-Gaussian pure and mixed two-mode states (random density matrices in the truncated space).
Tooth: a beam splitter exp(theta (a^+ b - a b^+)) (entangling, not a product) changes S_D."""
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(2662)
def ops(n):
    a = np.diag(np.sqrt(np.arange(1, n)), 1); I = np.eye(n); return a, I
def S_A(rho, n):
    r = rho.reshape(n, n, n, n); rA = np.einsum('ijkj->ik', r); w = np.linalg.eigvalsh(rA); w = w[w > 1e-14]
    return float(-np.sum(w*np.log(w)))
for n in (8, 14):
    a, I = ops(n); A = np.kron(a, I); B = np.kron(I, a)
    for kind in ('pure', 'mixed'):
        if kind == 'pure':
            psi = rng.normal(size=n*n) + 1j*rng.normal(size=n*n); psi /= np.linalg.norm(psi); rho = np.outer(psi, psi.conj())
        else:
            M = rng.normal(size=(n*n, 3)) + 1j*rng.normal(size=(n*n, 3)); rho = M @ M.conj().T; rho /= np.trace(rho)
        S0 = S_A(rho, n)
        sa, sb = 0.7 - 0.3j, -0.4 + 1.1j
        W = expm(sa*A.conj().T - np.conj(sa)*A) @ expm(sb*B.conj().T - np.conj(sb)*B)
        S1 = S_A(W @ rho @ W.conj().T, n)
        U = expm(0.6*(A.conj().T @ B - A @ B.conj().T))
        S2 = S_A(U @ rho @ U.conj().T, n)
        print(f'n={n} {kind}: S_D = {S0:.12f}; after displacement {S1:.12f} (|diff| = {abs(S1-S0):.1e}); '
              f'TOOTH beam splitter {S2:.12f} (|diff| = {abs(S2-S0):.2e})')
