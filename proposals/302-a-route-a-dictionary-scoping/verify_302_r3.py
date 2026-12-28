"""verify_302_r3.py - package 302, round 3 checks (numpy/scipy; seed via argv[1], default 303).

Conventions (as in proposal-r3 Result 7):
  Theta: real antisymmetric 4x4 (upper indices), E_i = Theta[0,i], B_i = 1/2 eps_ijk Theta[j,k].
  K = Theta^T eta Theta  (K^{mu nu} = Theta^{a mu} eta_ab Theta^{b nu}),  rho = 1/|Pf Theta|,
  G_rho = (rho K)^{-1}.  Vacuum frame ebar: delta-orthogonal 4x4; gbar = ebar^T eta ebar.
  Label change by Lam in O(3,1):  Theta -> Lam Theta Lam^T.
Checks:
  C0  identities: Pf = E.B, Theta_{mn}Theta^{mn} = eta_{mn}K^{mn} = 2(|B|^2-|E|^2),
      gbar = 1 - 2 m m^T for every orthogonal ebar (m = time row).
  C1  positive control: complex structure U + aligned ebar -> gbar = G_rho (residual 0).
  T1  tooth: misaligned time row -> residual > tol for every c > 0.
  T2  tooth: ebar = 1 (representative vacuum eq:VEV in matrix labels) fails for complex
      structures and for generic Theta (min over c of |c G_rho - eta| > tol).
  T3  tooth: boosted complex structure Lam U Lam^T: not delta-orthogonal, same invariants,
      G_rho covariant, fixed-frame test fails; label change back restores it; the boosted
      aligned frame ebar Lam^{-1} is not delta-orthogonal.
  T4  generic |B| = |E|, E.B != 0: an explicit boost along E x B makes E' || B', hence
      E' = +-B' and Theta'/sqrt|Pf| a delta-orthogonal complex structure; fixed-frame test
      passes in the new frame, fails for most such Theta in the original frame.
  T5  control B^2 != E^2: invariant preserved under random O(3,1); fixed-frame test never
      passes; numerical minimisation over SO(3,1) never reaches the class.
  T6  GL(4) vacuity: for every nondegenerate Theta (incl. B^2 != E^2) Sylvester M with
      M^T eta M = G_rho gives gbar = G_rho with ebar_0 = 1, e = M.
  T7  adapted labels (N3): for U, aligned ebar, the rotation M (M^T e0 = u) gives
      ebar M^T = 1 (+) R3 and M^T eta M = G_rho; M is not in O(3,1).
  GUARD positive controls: each predicate is shown to return both True and False.
"""
import sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 303
rng = np.random.default_rng(seed)
eta = np.diag([-1.0, 1, 1, 1])
e0 = np.array([1.0, 0, 0, 0])
TOL = 1e-8
EPS = np.zeros((3, 3, 3))
for (i, j, k), s in {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}.items():
    EPS[i, j, k] = s
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def theta_EB(E, B):
    T = np.zeros((4, 4))
    T[0, 1:] = E
    T[1:, 0] = -np.asarray(E)
    T[1:, 1:] = np.einsum('ijk,i->jk', EPS, B)
    return T


def EB(T):
    return T[0, 1:].copy(), 0.5 * np.einsum('ijk,jk->i', EPS, T[1:, 1:])


def pf(T):
    return T[0, 1] * T[2, 3] - T[0, 2] * T[1, 3] + T[0, 3] * T[1, 2]


def Kmat(T):
    return T.T @ eta @ T


def Grho(T):
    return np.linalg.inv(Kmat(T) / abs(pf(T)))


def inv_null(T):  # Theta_{mn} Theta^{mn}
    return np.sum((eta @ T @ eta) * T)


def rand_orth():
    Q, R = np.linalg.qr(rng.normal(size=(4, 4)))
    return Q @ np.diag(np.sign(np.diag(R)))


def rand_lorentz(scale=1.0):
    S = rng.normal(size=(4, 4)) * scale
    S = S - S.T
    return expm(eta @ S)


def boost(n, chi):
    S = np.zeros((4, 4))
    S[0, 1:] = n
    S[1:, 0] = -n
    return expm(chi * eta @ S)


def rand_cs(scale):
    """random delta-orthogonal complex structure (unit SD or ASD bivector) times scale"""
    a = rng.normal(size=3)
    a /= np.linalg.norm(a)
    sgn = rng.choice([-1.0, 1.0])
    U = theta_EB(a, sgn * a)          # E = +-B, |E| = 1
    R = rand_orth()
    if np.linalg.det(R) < 0:
        R[:, 0] *= -1
    U = R @ U @ R.T                   # SO(4) conjugation keeps the class
    return scale * U


def unitU(T):
    return T / np.sqrt(abs(pf(T)))


def is_cs(T):  # predicate: delta-orthogonal complex structure up to scale
    U = unitU(T)
    return np.linalg.norm(U.T @ U - np.eye(4)) < 1e-7


def frame_with_time_row(m):
    """orthogonal ebar whose time row (row 0, e^0_mu) is m"""
    M = np.column_stack([m, rng.normal(size=(4, 3))])
    Q, _ = np.linalg.qr(M)
    Q = Q * np.sign(Q[:, 0] @ m)
    return Q.T  # rows orthonormal, row 0 = m


def best_c_resid(gbar, G):
    c = np.sum(gbar * G) / np.sum(G * G)  # least squares c for gbar ~ c G
    if c <= 0:
        return np.inf
    return np.linalg.norm(gbar - c * G) / np.linalg.norm(gbar)


def fixed_frame_exists(T):
    """exists orthogonal ebar, c>0 with ebar^T eta ebar = c G_rho  <=>  spec G_rho = (-c,c,c,c)"""
    w = np.sort(np.linalg.eigvalsh(Grho(T)))
    c = w[3]
    return c > 0 and np.allclose(w, [-c, c, c, c], atol=1e-7 * max(1, c))


# ---------------- C0 identities ----------------
ok = True
for _ in range(300):
    T = theta_EB(rng.normal(size=3), rng.normal(size=3)) * 10 ** rng.uniform(-2, 2)
    E, B = EB(T)
    ok &= abs(pf(T) - E @ B) < 1e-9 * (1 + abs(pf(T)))
    I1, I2 = inv_null(T), np.sum(eta * Kmat(T))
    ok &= abs(I1 - 2 * (B @ B - E @ E)) < 1e-9 * (1 + abs(I1)) and abs(I1 - I2) < 1e-9 * (1 + abs(I1))
for _ in range(200):
    eb = rand_orth()
    ok &= np.allclose(eb.T @ eta @ eb, np.eye(4) - 2 * np.outer(eb[0], eb[0]))
check("C0 Pf=E.B, Theta.Theta = eta.K = 2(B^2-E^2), gbar = 1-2mm^T", ok)

# ---------------- C1 positive control + T1 misaligned ----------------
ok1 = ok2 = True
r_mis = []
for _ in range(200):
    U = rand_cs(10 ** rng.uniform(-2, 2))
    u = unitU(U).T @ e0
    G = Grho(U)
    for sgn in (1, -1):
        eb = frame_with_time_row(sgn * u)
        ok1 &= np.allclose(eb @ eb.T, np.eye(4)) and np.linalg.norm(eb.T @ eta @ eb - G) < 1e-8
    w = rng.normal(size=4)
    m = u + 0.1 * (w - (w @ u) * u)
    m /= np.linalg.norm(m)
    eb = frame_with_time_row(m)
    r = best_c_resid(eb.T @ eta @ eb, G)
    r_mis.append(r)
    ok2 &= r > 1e-3
check("C1 complex structure + aligned time row (+-u): gbar = G_rho, c = 1", ok1)
check("T1 misaligned time row fails (min residual %.3g)" % min(r_mis), ok2)

# ---------------- T2 ebar = 1 ----------------
ok = True
rr = []
for k in range(400):
    T = rand_cs(10 ** rng.uniform(-2, 2)) if k < 200 else theta_EB(rng.normal(size=3), rng.normal(size=3))
    r = best_c_resid(eta, Grho(T))  # ebar = 1 => gbar = eta
    rr.append(r)
    ok &= r > 1e-3
check("T2 ebar = 1 fails for 200 complex structures + 200 generic Theta (min residual %.3g)" % min(rr), ok)

# ---------------- T3 boosted complex structure ----------------
ok = True
n_ok = 0
for _ in range(200):
    U = unitU(rand_cs(1.0))
    Lam = rand_lorentz(0.5)
    ok &= np.allclose(Lam.T @ eta @ Lam, eta)
    Tb = Lam @ U @ Lam.T
    same_inv = abs(inv_null(Tb)) < 1e-8 and abs(abs(pf(Tb)) - 1) < 1e-8
    covariant = np.allclose(Grho(Tb), np.linalg.inv(Lam).T @ Grho(U) @ np.linalg.inv(Lam), atol=1e-8)
    not_cs = not is_cs(Tb)
    fails_fixed = not fixed_frame_exists(Tb)
    back = Np = np.linalg.inv(Lam)
    restored = is_cs(back @ Tb @ back.T) and fixed_frame_exists(back @ Tb @ back.T)
    eb = frame_with_time_row(U.T @ e0)
    ebL = eb @ np.linalg.inv(Lam)
    gcov = np.allclose(ebL.T @ eta @ ebL, Grho(Tb), atol=1e-8)
    ebL_not_orth = np.linalg.norm(ebL @ ebL.T - np.eye(4)) > 1e-3
    good = same_inv and covariant and not_cs and fails_fixed and restored and gcov and ebL_not_orth
    n_ok += good
check("T3 boosted CS: same invariants, covariant G_rho, not delta-orthogonal, fixed-frame fails, "
      "restored by inverse label change, covariant frame not orthogonal (%d/200)" % n_ok, ok and n_ok == 200)

# ---------------- T4 generic |B| = |E| boosted into the class ----------------
def align_boost(T):
    E, B = EB(T)
    n = np.cross(E, B)
    if np.linalg.norm(n) < 1e-12:
        return np.eye(4)
    n /= np.linalg.norm(n)

    def f(chi):
        Eb, Bb = EB(boost(n, chi) @ T @ boost(n, chi).T)
        return np.cross(Eb, Bb) @ n
    grid = np.linspace(-8, 8, 801)
    vals = [f(c) for c in grid]
    for a, b, fa, fb in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if fa == 0:
            return boost(n, a)
        if fa * fb < 0:
            for _ in range(200):
                mid = 0.5 * (a + b)
                if f(a) * f(mid) <= 0:
                    b = mid
                else:
                    a = mid
            return boost(n, 0.5 * (a + b))
    raise RuntimeError("no aligning boost")


n_ok = 0
n_orig_fail = 0
N4 = 100
for _ in range(N4):
    E = rng.normal(size=3)
    B = rng.normal(size=3)
    B *= np.linalg.norm(E) / np.linalg.norm(B)
    if abs(E @ B) < 1e-2 * (E @ E):
        B = B + 0.2 * E
        B *= np.linalg.norm(E) / np.linalg.norm(B)
    T = theta_EB(E, B) * 10 ** rng.uniform(-1, 1)
    Lam = align_boost(T)
    Tp = Lam @ T @ Lam.T
    Ep, Bp = EB(Tp)
    par = np.linalg.norm(np.cross(Ep, Bp)) < 1e-8 * (Ep @ Ep)
    pm = min(np.linalg.norm(Ep - Bp), np.linalg.norm(Ep + Bp)) < 1e-6 * np.linalg.norm(Ep)
    Up = unitU(Tp)
    up = Up.T @ e0
    eb = frame_with_time_row(up)
    agree = np.linalg.norm(eb.T @ eta @ eb - Grho(Tp)) < 1e-7
    good = np.allclose(Lam.T @ eta @ Lam, eta) and par and pm and is_cs(Tp) and fixed_frame_exists(Tp) and agree
    n_ok += good
    n_orig_fail += (not fixed_frame_exists(T))
check("T4 generic |B|=|E|, E.B!=0: explicit boost gives E'=+-B', CS class, aligned vacuum agrees (%d/%d); "
      "original frame fails fixed-frame test in %d/%d" % (n_ok, N4, n_orig_fail, N4), n_ok == N4 and n_orig_fail > 0.9 * N4)

# ---------------- T5 control B^2 != E^2 ----------------
def lorentz_from(p):
    S = np.zeros((4, 4))
    S[np.triu_indices(4, 1)] = p
    S = S - S.T
    return expm(eta @ S)


ok = True
mins = []
for _ in range(20):
    E = rng.normal(size=3)
    B = rng.normal(size=3)
    B *= np.linalg.norm(E) * rng.choice([rng.uniform(0.3, 0.8), rng.uniform(1.25, 3)]) / np.linalg.norm(B)
    T = theta_EB(E, B)
    I0 = inv_null(T)
    for _ in range(30):
        L = rand_lorentz(0.7)
        Tl = L @ T @ L.T
        ok &= abs(inv_null(Tl) - I0) < 1e-7 * (1 + abs(I0)) and not fixed_frame_exists(Tl) and not is_cs(Tl)

    def obj(p):
        L = lorentz_from(4.0 * np.tanh(p))   # bounded rapidities/angles: no overflow
        U = unitU(L @ T @ L.T)
        v = np.linalg.norm(U.T @ U - np.eye(4)) ** 2
        return v if np.isfinite(v) else 1e6
    best = min(minimize(obj, rng.normal(size=6) * 0.5, method='BFGS').fun for _ in range(5))
    mins.append(best)
    ok &= best > 1e-4
check("T5 control B^2!=E^2: invariant preserved, never reaches CS class (min obj %.3g)" % min(mins), ok)

# ---------------- T6 GL(4) vacuity ----------------
ok = True
for k in range(200):
    T = theta_EB(rng.normal(size=3), rng.normal(size=3))
    G = Grho(T)
    w, V = np.linalg.eigh(G)
    assert (w < 0).sum() == 1
    order = np.argsort(w)                      # negative eigenvalue first -> time
    w, V = w[order], V[:, order]
    M = np.diag(np.sqrt(np.abs(w))) @ V.T      # M^T eta M = G
    ebar0 = np.eye(4)                          # vacuum point "delta" in the GL(4)-identified basis
    e = ebar0 @ M
    ok &= np.allclose(e.T @ eta @ e, G, atol=1e-9 * np.linalg.norm(G))
check("T6 GL(4) identification: gbar = G_rho always satisfiable (200/200 generic Theta)", ok)

# ---------------- T7 adapted labels for the representative vacuum ----------------
ok = True
for _ in range(200):
    U = unitU(rand_cs(1.0))
    u = U.T @ e0
    eb = frame_with_time_row(u)
    Mt = frame_with_time_row(u)                # rows orthonormal, row0 = u  => M := Mt satisfies M^T e0 = u
    M = Mt
    ok &= np.allclose(M.T @ e0, u)
    ok &= np.allclose(M.T @ eta @ M, Grho(U), atol=1e-9)          # G_rho = eta in coordinates y = M x
    ep = eb @ M.T                                                  # frame in adapted coordinates
    ok &= np.allclose(ep[0], e0) and np.allclose(ep[:, 0], e0) and np.allclose(ep @ ep.T, np.eye(4))
    ok &= not np.allclose(M.T @ eta @ M, eta, atol=1e-3)           # M not in O(3,1)
check("T7 adapted labels: aligned vacuum = 1 (+) SO(3)-block, adapted map is SO(4) not O(3,1)", ok)

# ---------------- GUARD: predicates fire both ways ----------------
U = unitU(rand_cs(1.0))
Lam = rand_lorentz(0.5)
g1 = fixed_frame_exists(U) and not fixed_frame_exists(Lam @ U @ Lam.T)
g2 = is_cs(U) and not is_cs(theta_EB([1, 0, 0], [0.5, 0.5, 0]))
g3 = best_c_resid(Grho(U), Grho(U)) < 1e-12 and best_c_resid(eta, Grho(U)) > 1e-3
check("GUARD predicates fixed_frame_exists / is_cs / best_c_resid fire both ways", g1 and g2 and g3)

print("seed", seed)
print("ALL PASS" if not fails else "FAILURES: %s" % fails)
