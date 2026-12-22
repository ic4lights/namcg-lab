"""Item 264: matrix-level checks that the rotation R by pi in the (1,2) plane about p in Pi is a symmetry of the
matrix integral (measure, Yang-Mills term, background gauge function, ghost operator) at finite N, and the conditions
under which the cubic term of eq:Smatrix is invariant.

R acts on configurations by X^mu -> Lambda^mu_nu X^nu + b^mu 1, Lambda = diag(-1,-1,1,1), b = (2 p^1, 0, 0, 0).
Checks:
  M1 Lambda in SO(4); Lambda Theta Lambda^T = Theta for the block Theta (Theta^12 = th1, Theta^34 = th2); the slice
     reflection Pbar = diag(1,-1,1,1) has det -1 and Pbar Theta Pbar^T is neither Theta nor -Theta (symbolic);
  M2 YM(Lambda X + b) = YM(X) for random Hermitian N x N matrices (N = 5, 6), every term;
  M3 the Jacobian of the real-linear map on (X^1..X^4) is |det(Lambda (x) 1)| = 1, and conjugation by a random unitary V
     is orthogonal for the Hilbert-Schmidt form (|det| = 1 on the real coordinates);
  M4 background gauge function G = sum_mu [Xbar^mu, a^mu] and ghost operator c -> sum_mu [Xbar^mu,[Xbar^mu, c]] are
     invariant under (Xbar, a) -> (Lambda Xbar + b, Lambda a);
  M5 cubic term Tr(C_{mu nu la}[X^mu,X^nu]X^la): invariant for C with no component carrying an odd number of indices in
     {1,2}; TEETH: not invariant for generic C; the eps.v part is invariant iff v^1 = v^2 = 0.
Run: python proposals/264-b-vacuum-covariance/verify_264_matrix.py [--seed 264]
"""
import argparse
import itertools
import numpy as np
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, default=264)
args = ap.parse_args()
rng = np.random.default_rng(args.seed)
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


# M1
t1, t2 = sp.symbols("theta1 theta2", nonzero=True)
Th = sp.Matrix([[0, t1, 0, 0], [-t1, 0, 0, 0], [0, 0, 0, t2], [0, 0, -t2, 0]])
Lam = sp.diag(-1, -1, 1, 1)
Pb = sp.diag(1, -1, 1, 1)
ok1 = (Lam * Lam.T == sp.eye(4)) and Lam.det() == 1 and (Lam * Th * Lam.T - Th).is_zero_matrix \
    and Pb.det() == -1 and not (Pb * Th * Pb.T - Th).is_zero_matrix and not (Pb * Th * Pb.T + Th).is_zero_matrix
check("M1 Lambda in SO(4), Lambda Theta Lambda^T = Theta; slice reflection Pbar: det -1, Pbar Theta Pbar^T != +-Theta", ok1)
LamN = np.diag([-1.0, -1.0, 1.0, 1.0])


def herm(N):
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    return 0.5 * (a + a.conj().T)


def comm(a, b):
    return a @ b - b @ a


def ym(X):
    s = 0
    for m, n in itertools.product(range(4), repeat=2):
        c = comm(X[m], X[n])
        s += np.trace(c @ c)
    return (-0.25 * s).real


def act(X, b1):
    N = X[0].shape[0]
    Y = [sum(LamN[m, n] * X[n] for n in range(4)) for m in range(4)]
    Y[0] = Y[0] + b1 * np.eye(N)
    return Y


def cubic(X, Cc):
    s = 0
    for m, n, l in itertools.product(range(4), repeat=3):
        if Cc[m, n, l] != 0:
            s += Cc[m, n, l] * np.trace(comm(X[m], X[n]) @ X[l])
    return s / 6


errs = []
for N in (5, 6):
    X = [herm(N) for _ in range(4)]
    errs.append(abs(ym(act(X, 2 * 0.37)) - ym(X)) / abs(ym(X)))
check("M2 YM(Lambda X + b) = YM(X) (N = 5, 6)", max(errs) < 1e-12, f"(rel err {max(errs):.1e})")

# M3
N = 4
dimR = N * N  # real dimension of Hermitian N x N
J = np.kron(LamN, np.eye(dimR))
V, _ = np.linalg.qr(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))
basis = []
for i in range(N):
    E = np.zeros((N, N), complex); E[i, i] = 1; basis.append(E)
for i in range(N):
    for j in range(i + 1, N):
        E = np.zeros((N, N), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); basis.append(E)
        F = np.zeros((N, N), complex); F[i, j] = -1j / np.sqrt(2); F[j, i] = 1j / np.sqrt(2); basis.append(F)
Mv = np.array([[np.trace(Bk.conj().T @ (V @ Bl @ V.conj().T)).real for Bl in basis] for Bk in basis])
check("M3 Jacobians: |det(Lambda x 1)| = 1, Ad(V) orthogonal on Hermitian matrices",
      abs(abs(np.linalg.det(J)) - 1) < 1e-12 and np.max(np.abs(Mv @ Mv.T - np.eye(dimR))) < 1e-12)

# M4
N = 5
Xb = [herm(N) for _ in range(4)]
a = [herm(N) for _ in range(4)]
cgh = herm(N)
G = sum(comm(Xb[m], a[m]) for m in range(4))
Xb2, a2 = act(Xb, 1.3), act(a, 0.0)
G2 = sum(comm(Xb2[m], a2[m]) for m in range(4))
gh = sum(comm(Xb[m], comm(Xb[m], cgh)) for m in range(4))
gh2 = sum(comm(Xb2[m], comm(Xb2[m], cgh)) for m in range(4))
check("M4 background gauge function and ghost operator invariant",
      np.max(np.abs(G - G2)) < 1e-12 and np.max(np.abs(gh - gh2)) < 1e-11)

# M5
X = [herm(6) for _ in range(4)]
Cg = rng.normal(size=(4, 4, 4)); Cg = Cg - Cg.transpose(1, 0, 2)
sign = np.array([[[(-1) ** (((m < 2) + (n < 2) + (l < 2)) % 2) for l in range(4)] for n in range(4)] for m in range(4)])
Ceven = np.where(sign == 1, Cg, 0.0)
inv_even = abs(cubic(act(X, 0.9), Ceven) - cubic(X, Ceven))
inv_gen = abs(cubic(act(X, 0.9), Cg) - cubic(X, Cg))
eps = np.zeros((4, 4, 4, 4))
for p in itertools.permutations(range(4)):
    eps[p] = np.linalg.det(np.eye(4)[list(p)])
res = []
for v in (np.array([0, 0, 0.7, -1.1]), np.array([0.5, 0, 0.7, -1.1])):
    Cv = np.einsum("mnls,s->mnl", eps, v)
    res.append(abs(cubic(act(X, 0.9), Cv) - cubic(X, Cv)))
check("M5 cubic term: invariant for R-even C; TEETH generic C not; eps.v invariant iff v^1 = v^2 = 0",
      inv_even < 1e-10 and inv_gen > 1e-3 and res[0] < 1e-10 and res[1] > 1e-3,
      f"(even {inv_even:.1e}, generic {inv_gen:.3e}, v12=0 {res[0]:.1e}, v1!=0 {res[1]:.3e})")
print("ALL PASS" if not FAILS else f"FAILURES: {FAILS}")
