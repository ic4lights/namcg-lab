"""Item 259 - curved branch locus: the n-sheeted cover of R^3 branched over a circle of radius Rc in the plane t=0.

Flat R^3 with coordinates (t, rho, phi); Sigma = {t=0, rho=Rc}; D = the disc rho<Rc of the plane t=0; the cover is
invariant under the rotation phi.  Fourier mode m: L_m = -rho^{-1} grad.(rho grad) + m^2/rho^2 on L^2(rho drho dt)
on the n-sheeted cover of the (t,rho) half plane branched at (0,Rc).  The 3D relative trace is
   T(s) = sum_m C_m(s),   C_m(s) = Tr e^{-s L_m}|_n - n Tr e^{-s L_m}|_1.
Claim (item 259, 3D analogue of 'no s^{-1/2} in 4D'): T(s) = c(n) 2 pi Rc/sqrt(4 pi s) + 0*s^0 + O(s^{1/2}),
c(n) = (1/12)(1/n - n): the extrinsic curvature 1/Rc of Sigma (the drift d ln rho of the weight) gives no s^0 term.
Reference on the same mesh (cancels the lattice error): REF(s) = sum_m e^{-s m^2/Rc^2} C_flat(s), the straight-
line value with the same mode sum, C_flat = flat 2D cone on the mesh.  Prediction: (T - REF)/REF = O(s), i.e.
D(s) := (T-REF)/(REF sqrt(s)) -> 0 like sqrt(s) (a curvature s^0 term would make D tend to a nonzero constant).
TOOTH: kinked weight rho(1 + k|t|) in mass and stiffness (doubled data with a reflection-odd part): predicted s^0
term -(k/pi) m_{-1}(n) Rc sqrt(pi), i.e. D -> -(k/pi) m_{-1}/c(n) (nonzero).
Disc of radius 0.8 about the branch point, Dirichlet on its boundary (boundary terms cancel between n*base and
cover; residual exp(-0.64/s)).  Run: python fem_circle_259.py [--nr 32 --nth 40 --n 2 --rc 1 --M 34 --k 0.3]
"""
import argparse, time
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.special import gamma
ap = argparse.ArgumentParser()
ap.add_argument('--nr', type=int, default=32); ap.add_argument('--nth', type=int, default=40)
ap.add_argument('--n', type=int, default=2); ap.add_argument('--rc', type=float, default=1.0)
ap.add_argument('--M', type=int, default=34); ap.add_argument('--k', type=float, default=0.3)
o = ap.parse_args()
RD, NR, NTH, Rc = 0.8, o.nr, o.nth, o.rc
svals = np.array([0.01, 0.015, 0.02, 0.03, 0.04])

def mesh(n):
    nodes = [(0.0, 0.0)]; idx = {}
    for j in range(1, NR+1):
        r = RD*j/NR
        for k in range(n*NTH):
            idx[(j, k)] = len(nodes); nodes.append((r, 2*np.pi*k/NTH))
    P = np.array([[r*np.cos(c), r*np.sin(c)] for r, c in nodes]); M = n*NTH; tris = []
    for k in range(M): tris.append((0, idx[(1, k)], idx[(1, (k+1) % M)]))
    for j in range(1, NR):
        for k in range(M):
            a_, b_ = idx[(j, k)], idx[(j, (k+1) % M)]; c_, d_ = idx[(j+1, k)], idx[(j+1, (k+1) % M)]
            tris.append((a_, c_, d_)); tris.append((a_, d_, b_))
    return P, np.array(tris), np.array([idx[(NR, k)] for k in range(M)])

PRE = {}
def pre(n, wfun):
    """stiffness and lumped mass for weight w (A = w I, a = w), plus lumped w/rho^2 for the potential."""
    key = (n, wfun.__name__)
    if key in PRE: return PRE[key]
    P, T, bnd = mesh(n); N = len(P); K = np.zeros((N, N)); m = np.zeros(N); v = np.zeros(N)
    for t in T:
        p = P[list(t)]; uc, tc = p.mean(axis=0); rho = Rc + uc
        Bm = np.array([p[1]-p[0], p[2]-p[0]]).T; area = 0.5*abs(np.linalg.det(Bm)); Bi = np.linalg.inv(Bm)
        g = np.array([-Bi.sum(axis=0), Bi[0], Bi[1]]); w = wfun(uc, tc)
        K[np.ix_(t, t)] += w*area*(g @ g.T)
        for i in range(3):
            m[t[i]] += w*area/3; v[t[i]] += w*area/3/rho**2
    keep = np.setdiff1d(np.arange(N), bnd)
    PRE[key] = (K[np.ix_(keep, keep)], m[keep], v[keep]); return PRE[key]

def trace_m(n, wfun, mm):
    K, m, v = pre(n, wfun); s = 1/np.sqrt(m)
    H = s[:, None]*(K + np.diag(mm*mm*v))*s[None, :]
    ev = eigh(H, eigvals_only=True)
    return np.array([np.exp(-x*ev).sum() for x in svals])

def w_flat(u, t): return 1.0
def w_circ(u, t): return Rc + u
def w_tooth(u, t): return (Rc + u)*(1 + o.k*abs(t))

def mom(p, n):
    h = lambda t: np.sin(np.pi/n)/(np.cosh(t/n) - np.cos(np.pi/n))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]
n = o.n; cn = (1/12)*(1/n - n); mm1 = mom(-1, n)
t0 = time.time()
def Cflat_of():
    out = []
    for nn in (n, 1):
        K, m, v = pre(nn, w_flat); s = 1/np.sqrt(m); ev = eigh(s[:, None]*K*s[None, :], eigvals_only=True)
        out.append(np.array([np.exp(-x*ev).sum() for x in svals]))
    return out[0] - n*out[1]
Cflat = Cflat_of()
T = np.zeros(len(svals)); TT = np.zeros(len(svals)); REF = np.zeros(len(svals))
for mm in range(0, o.M+1):
    mult = 1 if mm == 0 else 2
    T += mult*(trace_m(n, w_circ, mm) - n*trace_m(1, w_circ, mm))
    TT += mult*(trace_m(n, w_tooth, mm) - n*trace_m(1, w_tooth, mm))
    REF += mult*np.exp(-svals*mm*mm/Rc**2)*Cflat
print(f"mesh NR={NR} NTH={NTH} disc {RD}, n={n}, Rc={Rc}, modes |m|<={o.M}, k={o.k}; {time.time()-t0:.0f}s")
print("s                 :", svals)
print("C_flat (mesh)     :", np.round(Cflat, 5), " exact c(n) =", round(cn, 5))
print("REF/(c 2piRc/sqrt(4pi s)):", np.round(REF/(cn*2*np.pi*Rc/np.sqrt(4*np.pi*svals)), 4))
D = (T - REF)/(REF*np.sqrt(svals)); DT = (TT - REF)/(REF*np.sqrt(svals))
pred_tooth = -(o.k/np.pi)*mm1/cn
print("circle  D(s) = (T-REF)/(REF sqrt s):", np.round(D, 4), "  prediction -> 0 like sqrt(s)")
print("        D(s)/sqrt(s)               :", np.round(D/np.sqrt(svals), 4), "  (bounded if O(s) relative)")
print("TOOTH   D(s) kinked weight         :", np.round(DT, 4), f"  prediction -> {pred_tooth:.4f}")
v = {}
v['circle: |D| < 0.25 |tooth prediction| at every s'] = np.all(abs(D) < 0.25*abs(pred_tooth))
v['circle: D/sqrt(s) varies by < 40% (D ~ sqrt s, no s^0 curvature term)'] = (np.ptp(D/np.sqrt(svals)) < 0.4*np.max(abs(D/np.sqrt(svals))) or np.max(abs(D)) < 0.02)
v['TOOTH: D within 20% of the kink prediction at s >= 0.015'] = np.all(abs(DT[1:] - pred_tooth) < 0.2*abs(pred_tooth))
for kk, val in v.items(): print(("PASS " if val else "FAIL ") + kk)
print("ALL", "PASS" if all(v.values()) else "FAIL")
