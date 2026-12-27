"""302 r2 checks for the constant-Theta reading of R1 (O-unify_vac).
V1: Theta = s*J, J a delta-orthogonal complex structure (J^T J = 1, J^2 = -1):
    G_rho := (rho K)^{-1}, K = Theta^T eta Theta, rho = 1/|Pf Theta|, equals 1 - 2 n n^T,
    n = J^T e0 = -J e0, a spatial unit vector; and g = e^T eta e for an orthogonal vacuum
    frame e with time row e^0 = n equals G_rho exactly.
V2: converse probe: minimise || K/|Pf| - (1 - 2 m m^T) || over (Theta, m) from random starts;
    every zero found has Theta/sqrt|Pf| delta-orthogonal (a complex structure up to sign).
V3: control: generic Theta has G_rho NOT of the form c(1 - 2 m m^T) (Euclidean eigenvalues
    not of the pattern (-c,c,c,c)).
V4: G_rho is invariant under Theta -> lambda Theta (scale-free).
"""
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(302)
eta = np.diag([-1., 1, 1, 1]); e0 = np.array([1., 0, 0, 0])
def pf(T): return T[0,1]*T[2,3] - T[0,2]*T[1,3] + T[0,3]*T[1,2]
def asym(v):
    T = np.zeros((4,4)); idx = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    for k,(i,j) in enumerate(idx): T[i,j] = v[k]; T[j,i] = -v[k]
    return T
def Grho(T):
    K = T.T @ eta @ T; return np.linalg.inv(K/abs(pf(T)))
ok = True
# V1
for trial in range(200):
    a = rng.normal(size=3); a /= np.linalg.norm(a); sd = rng.choice([1,-1])
    # (anti-)self-dual unit bivectors are orthogonal complex structures
    J = asym([a[0], a[1], a[2], sd*a[2], -sd*a[1], sd*a[0]])
    assert np.allclose(J.T@J, np.eye(4)) and np.allclose(J@J, -np.eye(4))
    s = 10**rng.uniform(-2, 2); T = s*J
    n = J.T @ e0
    assert abs(n[0]) < 1e-12 and abs(np.linalg.norm(n)-1) < 1e-12
    G = Grho(T)
    ok &= np.allclose(G, np.eye(4) - 2*np.outer(n,n), atol=1e-9)
    # orthogonal vacuum frame with time row n
    Q, _ = np.linalg.qr(np.column_stack([n, rng.normal(size=(4,3))]))
    e = Q.T                       # rows e^A ; e^0 = +-n
    g = e.T @ eta @ e
    ok &= np.allclose(e.T@e, np.eye(4)) and np.allclose(g, G, atol=1e-9)
print("V1 complex-structure class: G_rho = 1-2nn^T = g(vacuum frame, time row n):", ok)
# V2 converse probe
def res(p):
    T = asym(p[:6]); m = p[6:]; P = pf(T)
    if abs(P) < 1e-8: return np.full(11, 1e3)
    R = (T.T@eta@T)/abs(P) - (np.eye(4) - 2*np.outer(m,m))
    return np.concatenate([R[np.triu_indices(4)], [m@m - 1]])
found = 0; orth = 0
for trial in range(300):
    p0 = rng.normal(size=10)
    r = least_squares(res, p0, xtol=1e-14, ftol=1e-14, gtol=1e-14)
    if np.linalg.norm(r.fun) < 1e-9:
        found += 1; T = asym(r.x[:6]); U = T/np.sqrt(abs(pf(T)))
        orth += np.allclose(U.T@U, np.eye(4), atol=1e-6)
print(f"V2 converse probe: zeros found {found}/300, of which delta-orthogonal {orth}")
ok2 = found > 0 and orth == found
# V3 control
bad = 0
for trial in range(500):
    T = asym(rng.normal(size=6)); G = Grho(T); w = np.sort(np.linalg.eigvalsh(G))
    if np.allclose(w[1:], w[1]*np.ones(3), rtol=1e-6) and np.isclose(w[0], -w[1], rtol=1e-6): bad += 1
print("V3 control: generic Theta matching the (-c,c,c,c) pattern:", bad, "/500")
# V4
T = asym(rng.normal(size=6)); ok4 = np.allclose(Grho(T), Grho(7.3*T))
print("V4 scale invariance of G_rho:", ok4)
allok = ok and ok2 and bad == 0 and ok4
print("ALL PASS" if allok else "FAIL")
