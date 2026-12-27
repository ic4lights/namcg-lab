"""Package 297: lattice check of (a) gauge invariance of the cover-scheme response,
(b) the shift representation Xi_T = off-diagonal part of A_F, and (c) the reduction
dT_2/deps = 4 sqrt(s) tau_2'(beta) (2D frozen model, n=2), against continuum tau_2.

2D lattice: time sites t = i+1/2 (i=-M..M-1), normal sites y=-M..M, R={y<0}.
n=2 cover = flat sector (m=0) + antiperiodic sector (m=1, hopping sign -1 across the
time link between t=-1/2 and t=+1/2 at y in R).  Relative trace T_2 = Tr e^{-sL_1}-Tr e^{-sL_0}.
Perturbation: L -> -Delta_t + sum_t O^T Delta_Pi O, O = e^{eps Xi}; dL = [Delta_Pi, Xi] slice-wise.
dT/deps = -s [Tr(dL e^{-sL_1}) - Tr(dL e^{-sL_0})].
"""
import sys
import numpy as np

M = int(sys.argv[1]) if len(sys.argv) > 1 else 36
NT, NY = 2 * M, 2 * M + 1
ys = np.arange(-M, M + 1)
inR = ys < 0


def lap1d(N):
    return 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)


DPi = lap1d(NY)


def full_L(sign):
    Lt = lap1d(NT)
    L = np.kron(Lt, np.eye(NY)) + np.kron(np.eye(NT), DPi)
    i0, i1 = M - 1, M  # slices t=-1/2 and t=+1/2
    for j in np.where(inR)[0]:
        a, b = i0 * NY + j, i1 * NY + j
        L[a, b] = L[b, a] = -1.0 * sign  # flat sector sign=+1: -1; twisted sector sign=-1: +1
    return L


def shift(B):
    S = np.zeros((NY, NY))
    for j in range(NY):
        if 0 <= j + B < NY:
            S[j, j + B] = 1.0  # (S psi)(y) = psi(y+B)
    return S


def resp(Xi, E0, E1, s):
    dL1 = DPi @ Xi - Xi @ DPi
    dL = np.kron(np.eye(NT), dL1)
    return -s * (np.sum(dL * E1.T) - np.sum(dL * E0.T))


def heat(L, s_list):
    w, V = np.linalg.eigh(L)
    return {s: (V * np.exp(-s * w)) @ V.T for s in s_list}


if __name__ == "__main__":
    s_list = [float(v) for v in (sys.argv[2].split(",") if len(sys.argv) > 2 else ["16", "36"])]
    H0 = heat(full_L(+1), s_list)
    H1 = heat(full_L(-1), s_list)
    P = np.diag(inR.astype(float))
    rng = np.random.default_rng(297)
    out = []
    for s in s_list:
        E0, E1 = H0[s], H1[s]
        # (a) gauge invariance: block-diagonal antisymmetric Xi_d gives zero
        X = rng.normal(size=(NY, NY)); X = X - X.T
        Xd = P @ X @ P + (np.eye(NY) - P) @ X @ (np.eye(NY) - P)
        Xo = X - Xd
        r_d = resp(Xd, E0, E1, s)
        r_o = resp(Xo, E0, E1, s)
        r_full = resp(X, E0, E1, s)
        out.append("s=%g gauge: block-diag resp=%.3e  offdiag resp=%.6e  full resp=%.6e  |full-off|=%.3e"
                   % (s, r_d, r_o, r_full, abs(r_full - r_o)))
        out.append("s=%g relative trace (B=0) = %.10f  [continuum m0(2) = -0.125]" % (s, np.trace(E1) - np.trace(E0)))
        for B in (int(round(np.sqrt(s))), int(round(1.5 * np.sqrt(s))), int(round(2 * np.sqrt(s)))):
            SB = shift(B)
            # T_w with weight w(y_l) = -y_l on lower points y_l in {-B..-1}
            T = np.zeros((NY, NY))
            for j in range(NY):
                yl = ys[j]
                if yl < 0 <= yl + B and j + B < NY:
                    T[j, j + B] = T[j + B, j] = -yl
            XiT = T @ P - P @ T
            # A_F with F = y (global) and with F = y * window (block-diagonal difference)
            for name, Fv in (("F=y", ys.astype(float)),
                             ("F=y*win", ys * np.exp(-(np.maximum(np.abs(ys + B / 2) - (B / 2 + 2), 0) / B) ** 2))):
                F = np.diag(Fv)
                A = F @ SB - SB.T @ F
                Aoff = A - (P @ A @ P + (np.eye(NY) - P) @ A @ (np.eye(NY) - P))
                rA = resp(A, E0, E1, s)
                out.append("s=%g B=%d beta=%.4f %s: max|Aoff-XiT|=%.1e resp(XiT)=%.10f resp(A)=%.10f"
                           % (s, B, B / np.sqrt(s), name, np.abs(Aoff - XiT).max(),
                              resp(XiT, E0, E1, s), rA))
            # reduction formula lattice side: 4 sqrt(s) tau2'(beta) prediction printed by verify
            out.append("s=%g B=%d resp/(4 sqrt s)=%.10f  [compare tau_2'(beta=%.4f)]"
                       % (s, B, resp(XiT, E0, E1, s) / (4 * np.sqrt(s)), B / np.sqrt(s)))
    print("\n".join(out))
