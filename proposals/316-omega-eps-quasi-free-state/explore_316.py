"""Exploratory computation for package 316 (working file, not the deliverable).

Fixes the conventions of the one-particle symplectic space of the constant
block restricted to the slice, and tests the covariance reduction and the
Bogoliubov misalignment block on a finite lattice model.

Conventions (constant block on the slice Pi, b_2 = 0):
  K = K_f (+) K_pi,  u = (f, g),
  sigma(u,v) = u^T S v,  S = [[0, I], [-I, 0]],
  reference covariance  C_0 = diag(D^-1/2, D^1/2),   D = Delta_Pi,
  complex structure     J_0 = [[0, D^1/2], [-D^-1/2, 0]],
  deformation           O = expm(eps * Xi), Xi real antisymmetric,
  deformed Gaussian operator  M = O^T D O.

Only numpy is required.
"""
import numpy as np

TOL = 1e-8


def expm_skew(A, eps):
    """expm(eps*A) for real antisymmetric A, by eigendecomposition."""
    H = -1j * A
    lam, U = np.linalg.eigh(H)
    return (U * np.exp(1j * eps * lam)) @ U.conj().T


def lap_chain(N, h=1.0):
    """Dirichlet 1D lattice Laplacian, positive definite."""
    D = np.zeros((N, N))
    for i in range(N):
        D[i, i] = 2.0
        if i > 0:
            D[i, i - 1] = -1.0
        if i < N - 1:
            D[i, i + 1] = -1.0
    return D / (h * h)


def shift_weighted(N, m, w):
    """appH L2763: (T_w psi)(y) = w(y) psi(y+m) + w(y-m) psi(y-m)."""
    T = np.zeros((N, N))
    for y in range(N):
        if y + m < N:
            T[y, y + m] += w[y]
        if y - m >= 0:
            T[y, y - m] += w[y - m]
    return T


def crossing_weight(N, m, chi):
    """kappa(y) = -1/2 (chi(y) - chi(y+m)) on crossing pairs."""
    kappa = np.zeros(N)
    for y in range(N - m):
        if chi[y] != chi[y + m]:
            kappa[y] = -0.5 * (chi[y] - chi[y + m])
    return kappa


def block2(N, A, B, C, D):
    return np.block([[A, B], [C, D]])


def half_powers(M):
    ev, V = np.linalg.eigh(M)
    p = np.sqrt(np.maximum(ev, 0.0))
    return V @ np.diag(p) @ V.T, V @ np.diag(1.0 / np.where(p > 0, p, 1.0)) @ V.T, ev


def run(N=6, m=2, eps=0.3, verbose=True):
    d = lap_chain(N)
    D12, Dm12, ev = half_powers(d)
    I = np.eye(N)
    Z = np.zeros((N, N))
    S = block2(N, Z, I, -I, Z)
    J0 = block2(N, Z, D12, -Dm12, Z)
    G0 = block2(N, Dm12, Z, Z, D12)

    out = {}
    out["J0_squared"] = float(np.max(np.abs(J0 @ J0 + block2(N, I, Z, Z, I))))
    out["sigma_compat"] = float(np.max(np.abs(J0.T @ S @ J0 - S)))
    out["g0_relation"] = float(np.max(np.abs(S @ J0 + G0)))
    out["C0_min_eig"] = float(np.min(np.linalg.eigvalsh(G0)))

    eigS = np.linalg.eigvals(1j * S @ G0)
    out["symp_eig_C0_abs"] = np.sort_complex(np.abs(eigS))

    chi = np.zeros(N)
    chi[: N // 2] = 1.0
    kappa = crossing_weight(N, m, chi)
    T = shift_weighted(N, m, kappa)
    Xi = T @ np.diag(chi) - np.diag(chi) @ T
    out["Xi_antisym_err"] = float(np.max(np.abs(Xi + Xi.T)))
    comm = Xi @ np.diag(chi) - np.diag(chi) @ Xi
    out["comm_Xi_chi_vs_T_relerr"] = float(
        np.max(np.abs(comm - T)) / max(1.0, float(np.max(np.abs(T))))
    )

    O = expm_skew(Xi, eps).real
    assert np.max(np.abs(expm_skew(Xi, eps).imag)) < 1e-12
    Om = block2(N, O, Z, Z, O)
    out["O_orthogonal_err"] = float(np.max(np.abs(O.T @ O - I)))
    out["O_symplectic_err"] = float(np.max(np.abs(Om.T @ S @ Om - S)))

    M = O.T @ d @ O
    M12, Mm12, em = half_powers(M)
    Ceps = block2(N, O.T @ Dm12 @ O, Z, Z, O.T @ D12 @ O)
    Ceps_direct = block2(N, Mm12, Z, Z, M12)
    out["reduction_cov_err"] = float(np.max(np.abs(Ceps - Ceps_direct)))
    out["reduction_J_err"] = float(
        np.max(np.abs(Om.T @ J0 @ Om - block2(N, Z, M12, -Mm12, Z)))
    )
    out["reduction_J_err_wrong_order"] = float(
        np.max(np.abs(Om @ J0 @ Om.T - block2(N, Z, M12, -Mm12, Z)))
    )

    beta = 0.5 * (O - D12 @ O @ Dm12)
    out["beta_at_O1"] = float(np.max(np.abs(0.5 * (I - D12 @ Dm12))))

    Vhat = block2(N, V_of(d), Z, Z, V_of(d))
    Chat = Vhat.T @ Ceps @ Vhat
    Gq = 0.5 * Chat[:N, :N]
    Gp = 0.5 * Chat[N:, N:]
    Nmean = float(
        np.real(np.sum(0.5 * (np.sqrt(ev) * np.diag(Gq) + np.diag(Gp) / np.sqrt(ev)) - 0.5))
    )
    out["Nmean_imag_residue"] = float(
        np.max(np.abs(np.imag(0.5 * (np.sqrt(ev) * np.diag(Gq) + np.diag(Gp) / np.sqrt(ev)) - 0.5)))
    )
    out["Nmean_direct"] = Nmean

    cands = {
        "fro_beta": float(np.real(np.sum(beta * beta))),
        "tr_D12_bT_Dm12_b": float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta))),
        "tr_Dm12_bT_D12_b": float(np.real(np.trace(Dm12 @ beta.T @ D12 @ beta))),
        "tr_bTb": float(np.real(np.trace(beta.T @ beta))),
        "fro_tilt": float(np.real(np.sum((D12 @ O @ Dm12 - Dm12 @ O @ D12) ** 2))),
    }
    out["cands"] = cands
    if verbose:
        for k, v in out.items():
            print(k, "=", v)
    return out


def V_of(M):
    ev, V = np.linalg.eigh(M)
    return V


if __name__ == "__main__":
    run()