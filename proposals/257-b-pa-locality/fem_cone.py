"""Item 257: numerical check of the frozen-tangent-cone (locality) statement
for rho-weighted operators on the n-sheeted cover, without rotation or
reflection symmetry.

Model: the transverse plane of the entangling surface (Sigma = a point), the
operator L = -rho^{-1} d_i(rho G^{ij} d_j) on the n-sheeted cover of the disc
|x|<R branched at 0, all coefficients pulled back from the base, Dirichlet at
|x|=R.  P1 finite elements on a polar mesh whose fan around the tip has total
angle 2 pi n; coefficients evaluated at the base point of each triangle
centroid; lumped rho-mass.  C(s) = Tr e^{-sL}|_n - n Tr e^{-sL}|_1.

Claims tested (n = 2, (1/12)(1/n-n) = -1/8):
  F0  flat data: C(s) -> -1/8 as h -> 0 (lattice error ~ h at the tip;
      absolute values extrapolated in fem_convergence.py).
  F1  frozen anisotropic constant (rho0, G0): equals F0 up to lattice error
      (linear-map invariance).
  V1  smooth data with no symmetry (gradients, mixed terms):
      dC(s) = C_V1(s) - C_frozen(s) -> 0, consistent with O(s) (dimension-2 data),
      no O(sqrt s) term (the dimension-1 data have angular charge +-1).
  V2  smooth odd data A = (1 + k y) I: dC = O(s)  (charge +-1 only).
  T1  TOOTH kinked doubled data A = (1 + k|y|) I: dC ~ c sqrt(s), c != 0
      (charge-0 dimension-1 datum: an order-Lambda term, not order Lambda^2).
  T2  TOOTH singular weight rho = r^gamma (gamma = 1): C(s) tends to the Bessel
      value C_gamma(2) != -1/8 (regularity of rho at Sigma is load-bearing).
Run: python fem_cone.py   (about 1-3 minutes)
"""
import numpy as np
from scipy.linalg import eigh
from scipy.special import k1

R, NR, NTH = 1.0, 44, 48

def mesh(n):
    nodes = [(0.0, 0.0, 0.0)]           # (r, chi) ; index 0 = tip
    idx = {}
    for j in range(1, NR+1):
        r = R*j/NR
        for k in range(n*NTH):
            idx[(j, k)] = len(nodes); nodes.append((r, 2*np.pi*k/NTH, 0.0))
    P = np.array([[r*np.cos(c), r*np.sin(c)] for r, c, _ in nodes])
    M = n*NTH
    tris = []
    for k in range(M):
        tris.append((0, idx[(1, k)], idx[(1, (k+1) % M)]))
    for j in range(1, NR):
        for k in range(M):
            a, b = idx[(j, k)], idx[(j, (k+1) % M)]
            c, d = idx[(j+1, k)], idx[(j+1, (k+1) % M)]
            tris.append((a, c, d)); tris.append((a, d, b))
    boundary = np.array([idx[(NR, k)] for k in range(M)])
    return P, np.array(tris), boundary

def assemble(n, A_of, rho_of):
    P, T, bnd = mesh(n)
    N = len(P)
    K = np.zeros((N, N)); m = np.zeros(N)
    for t in T:
        p = P[list(t)]
        xc, yc = p.mean(axis=0)          # base point (coordinates are 2 pi periodic)
        Bm = np.array([p[1]-p[0], p[2]-p[0]]).T
        area = 0.5*abs(np.linalg.det(Bm))
        Binv = np.linalg.inv(Bm)
        grads = np.array([-Binv.sum(axis=0), Binv[0], Binv[1]])   # rows: grad of barycentrics
        A = A_of(xc, yc)
        Kt = area*grads @ A @ grads.T
        for a_ in range(3):
            m[t[a_]] += rho_of(xc, yc)*area/3
            for b_ in range(3):
                K[t[a_], t[b_]] += Kt[a_, b_]
    keep = np.setdiff1d(np.arange(N), bnd)
    K = K[np.ix_(keep, keep)]; m = m[keep]
    s = 1/np.sqrt(m)
    return eigh(s[:, None]*K*s[None, :], eigvals_only=True)

def C_of(A_of, rho_of, svals, n=2):
    ln = assemble(n, A_of, rho_of); l1 = assemble(1, A_of, rho_of)
    return np.array([np.exp(-s*ln).sum() - n*np.exp(-s*l1).sum() for s in svals])

def weighted(Ginv_of, rho_of):
    return (lambda x, y: rho_of(x, y)*Ginv_of(x, y)), rho_of

svals = np.array([0.004, 0.008, 0.016, 0.032])
I2 = np.eye(2)
out = {}
# F0
A, r = weighted(lambda x, y: I2, lambda x, y: 1.0)
out['F0'] = C_of(A, r, svals)
# F1 frozen anisotropic
G0 = np.array([[1.7, 0.6], [0.6, 0.8]]); r0 = 2.3
A, r = weighted(lambda x, y: G0, lambda x, y: r0)
out['F1'] = C_of(A, r, svals)
# V1 smooth, no symmetry; frozen at tip equals F1 data
def Gv(x, y):
    return G0 + np.array([[0.9*x - 0.4*y + 0.5*x*y, 0.3*x + 0.7*y], [0.3*x + 0.7*y, -0.5*x + 0.8*y + 0.6*x*x]])
rv = lambda x, y: r0*np.exp(0.8*x - 0.5*y + 0.6*x*y + 0.3*x*x)
A, r = weighted(Gv, rv)
out['V1'] = C_of(A, r, svals)
# V2 smooth odd, T1 kinked even (reference F0)
kap = 1.0
A, r = weighted(lambda x, y: (1 + kap*y)*I2, lambda x, y: 1.0)
out['V2'] = C_of(A, r, svals)
A, r = weighted(lambda x, y: (1 + kap*abs(y))*I2, lambda x, y: 1.0)
out['T1'] = C_of(A, r, svals)
# T2 singular rho = r^gamma, G = identity
gam = 1.0
rs = lambda x, y: np.hypot(x, y)**gam
A, r = weighted(lambda x, y: I2, rs)
out['T2'] = C_of(A, r, svals)

def C_bessel(n, a, J=4000):
    fh = lambda xi: -(a/(np.pi*xi))*k1(2*np.pi*a*xi)
    j = np.arange(1, J+1)
    return -n*np.sum(fh(n*j) - fh(j))

pred = (1/12)*(1/2 - 2)
print("s values:", svals)
print("flat-cone prediction (1/12)(1/n-n), n=2:", pred)
for key in ['F0', 'F1', 'V1', 'V2', 'T1', 'T2']:
    print(f"{key}: C(s) =", np.round(out[key], 5))
dV1 = out['V1'] - out['F1']; dV2 = out['V2'] - out['F0']; dT1 = out['T1'] - out['F0']
print("V1 - F1 (smooth, no symmetry):", np.round(dV1, 5), " /s:", np.round(dV1/svals, 3))
print("V2 - F0 (smooth odd)        :", np.round(dV2, 5), " /s:", np.round(dV2/svals, 3))
print("T1 - F0 (kinked |y|)        :", np.round(dT1, 5), " /sqrt(s):", np.round(dT1/np.sqrt(svals), 3))
cb = C_bessel(2, gam/2)
print(f"T2 singular rho=r^{gam}: Bessel prediction C_gamma(2) = {cb:.5f}; FEM C(s) - prediction:",
      np.round(out['T2'] - cb, 5))
print("check C_bessel(2, a->0) =", round(C_bessel(2, 1e-6), 6), "(should be -0.125)")
# verdicts
v = {}
v['F1 - F0 (frozen anisotropic vs flat, same mesh) < 0.006'] = np.all(abs(out['F1'] - out['F0']) < 0.006)
v['V1-F1 -> 0, |d| at smallest s < 0.01'] = abs(dV1[0]) < 0.01
v['V1-F1 shrinks with s (ratio d(4s)/d(s) > 2.5, i.e. not sqrt-like)'] = abs(dV1[2]/dV1[0]) > 2.5
v['V2-F0 shrinks ~ s'] = abs(dV2[2]/dV2[0]) > 2.5
v['TOOTH T1 kink: d/sqrt(s) roughly constant and nonzero'] = (abs(dT1[0]) > 0.003) and (1.5 < abs(dT1[2]/dT1[0]) < 2.6)
v['TOOTH T2 singular rho: C - (-1/8) not small'] = abs(out['T2'][0] - pred) > 0.03
v['TOOTH T2 - F0 > 0.1 at every s (absolute values: fem_convergence.py)'] = np.all(out['T2'] - out['F0'] > 0.1)
for k_, val in v.items():
    print(("PASS " if val else "FAIL ") + k_)
print("ALL", "PASS" if all(v.values()) else "FAIL")
