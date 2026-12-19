"""Gatekeeper probe 3: independent constrained P1 FEM for tau != 1.

Form (re-derived): Q[u] = int |u'|^2 + sigma * sum_j |u(chi_j^-)|^2 on the space
{piecewise P1, u(chi_j^+) = tau u(chi_j^-)}.  (Shown: <L_J u, u> = Q[u] for real
tau, because u'^+ u^- conj = (u'^- + sigma u^-) u^- conj cancels the tau factors.)
Constraint imposed by elimination: b_j = tau a_j.
Eigenvalues mu^2 via generalized symmetric eigenproblem on reduced DOFs.
"""
import math
import numpy as np
from scipy.linalg import eigh

def fem_tau_ne_1(n, tau, sigma, K, nu_max_check=None):
    L = 2.0*math.pi*n
    Nel = 2*n*K            # elements; node i at chi = i*h, ray j at node j*K
    h = L/Nel
    N = Nel                # distinct node positions on circle
    # DOFs: value at node i. At ray nodes (i = j*K) we keep TWO dofs: a_j (chi_j^-)
    # and b_j (chi_j^+). Element on arc j connects (b_j at node jK^+) ... (a_{j+1} at node (j+1)K^-).
    # Build full (2N-node) system with duplicated ray nodes, then eliminate.
    # Node list: for circle with duplicated rays: positions 0..N-1; ray nodes duplicated.
    # Simpler: global dofs indexed by (node, side). Non-ray nodes: single dof.
    # Arc e connects node e and node (e+1)%N with side convention:
    #   at node i: left-side value u(chi_i^-) used by arc (i-1); right-side u(chi_i^+) by arc i.
    # For non-ray nodes u^- = u^+ (continuous). For ray nodes: u^+ = tau u^-.
    nd = N + 2*n   # dofs: N base + 2n extra (b_j for ray j); a_j = base dof
    # map: arc e from node e (side +) to node (e+1)%N (side -)
    def dof(node, side):
        # side '+' means u(chi_node^+); side '-' means u(chi_node^-) = base dof
        if side == '-':
            return node
        # '+' side: base dof unless ray node (then extra dof)
        if node % K == 0:
            return N + (node // K)
        return node
    Kmat = np.zeros((nd, nd)); Mmat = np.zeros((nd, nd))
    ke = (1.0/h)*np.array([[1.0, -1.0], [-1.0, 1.0]])
    me = (h/6.0)*np.array([[2.0, 1.0], [1.0, 2.0]])
    for e in range(Nel):
        i = e % N
        j = (e+1) % N
        idx = [dof(i, '+'), dof(j, '-')]
        for a in range(2):
            for b in range(2):
                Kmat[idx[a], idx[b]] += ke[a, b]
                Mmat[idx[a], idx[b]] += me[a, b]
    # sigma term at rays: sigma * |u(chi_j^-)|^2 = sigma * |base dof j*K|^2
    for j in range(2*n):
        Kmat[j*K, j*K] += sigma
    # constraint elimination: b_j = tau a_j  =>  dof(N+j) = tau * dof(j*K)
    # reduced vector: base dofs x (length N); full v = E x with E: b_j = tau x_{jK}
    # build E (nd x N):
    E = np.zeros((nd, N))
    for i in range(N):
        E[i, i] = 1.0
    for j in range(2*n):
        E[N + j, j*K] = tau
    Kr = E.T @ Kmat @ E
    Mr = E.T @ Mmat @ E
    w = eigh(Kr, Mr, eigvals_only=True)
    return np.sign(w)*np.sqrt(np.abs(w))

if __name__ == "__main__":
    print("=== independent tau!=1 FEM: negative-mode census + lowest modes ===")
    cases = [(2, 1.0, -2.0), (2, 1.7, -2.0), (2, 1.7, -0.01), (2, 1.7, -0.5),
             (2, 0.6, -3.0), (3, 1.7, -3.0), (2, 1.0, 0.0)]
    for (n, tau, sigma) in cases:
        for K in (300, 600):
            w = fem_tau_ne_1(n, tau, sigma, K)
            nneg = int(np.sum(w < -1e-9))
            print(f"FEM(tau-neq-1) n={n} tau={tau} sigma={sigma} K={K}: {nneg} negative; "
                  f"lowest {np.round(w[:5], 4).tolist()}")
