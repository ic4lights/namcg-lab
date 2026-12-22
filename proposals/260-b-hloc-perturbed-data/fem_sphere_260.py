"""Item 260 - relative heat trace on the n-sheeted cover of R^4 branched along a round 2-sphere, with NONCONSTANT
smooth (or kinked) data: metric, weight.  4D test of H_loc for perturbed data on a curved entangling surface.

Base R^4 with coordinates (t, rho, theta, phi); Pi = {t = 0}; D = the ball rho < R of Pi; Sigma = dD = S^2(R).
SO(3)-symmetric data on the meridian half plane (u, t), u = rho - R:
    metric  g = B(u,t) drho^2 + 2 C(u,t) drho dt + A(u,t) dt^2 + F(u,t) rho^2 dOmega^2,   weight w(u,t)
    operator O = -(1/(w sqrt g)) d_i (w sqrt g g^{ij} d_j)  on L^2(w sqrt g d^4x)   (weight e^sigma = w)
Spherical harmonic Y_lm (multiplicity 2l+1): L_l on the n-sheeted cover of the (u,t) half plane branched at (0,0),
    stiffness int mu gN^{ab} d_a psi d_b psi,  mass int mu psi^2,  potential int mu l(l+1)/(F rho^2) psi^2,
    mu = w sqrt(det gN) F rho^2.
T(s) = sum_l (2l+1) [Tr e^{-s L_l}|_n - n Tr e^{-s L_l}|_1]   (4D relative trace).
CLAIM (smooth data): T(s) = c(n) A_G(Sigma)/(4 pi s) + 0 * s^{-1/2} + O(|ln s|),  A_G = 4 pi R^2 F(0,0),
    c(n) = (1/12)(1/n - n): the leading coefficient is the PERTURBED area, nonconstant metric/weight/curvature
    give no s^{-1/2} term.
Reference on the same mesh (cancels the lattice error of the leading term):
    REF(s) = C_flat(s) * sum_l (2l+1) exp(-s l(l+1)/(F(0,0) R^2)),  C_flat = flat 2D cone on the mesh.
Observable D(s) = (T - REF)/(REF sqrt s): -> 0 like sqrt(s) iff no s^{-1/2} term; -> X/(pi c(n)) for kinked data,
    X = -m_{-1} kappa_sigma + (2 m_1 - m_{-1}) tr k_par - 2 m_1 k_nunu  (item-259 functional, here on a curved Sigma).
Cases: base | smooth | smoothodd | kinkw | kinkf | kinkb | kinka   (--case), amplitude --amp.
Run: python fem_sphere_260.py --case smooth [--nr 32 --nth 40 --n 2 --R 1 --L 44 --amp 1]
"""
import argparse, time, json, os
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.special import gamma

ap = argparse.ArgumentParser()
ap.add_argument('--case', default='base')
ap.add_argument('--nr', type=int, default=32); ap.add_argument('--nth', type=int, default=40)
ap.add_argument('--n', type=int, default=2); ap.add_argument('--R', type=float, default=1.0)
ap.add_argument('--L', type=int, default=44); ap.add_argument('--amp', type=float, default=1.0)
o = ap.parse_args()
RD, NR, NTH, R, n, a = 0.8, o.nr, o.nth, o.R, o.n, o.amp
svals = np.array([0.01, 0.015, 0.02, 0.03, 0.04])

# data: returns (A, B, C, F, w) at (u, t)
def data(case):
    one = lambda u, t: 1.0
    if case == 'base':
        return dict(A=one, B=one, C=lambda u, t: 0.0, F=one, w=one)
    if case == 'smooth':      # generic smooth, no symmetry; F(0,0) = 1 + 0.2 a (area changes)
        return dict(A=lambda u, t: 1 + a*(0.3*t + 0.2*u + 0.1*t*u),
                    B=lambda u, t: 1 + a*(-0.2*t + 0.25*u + 0.1*t*t),
                    C=lambda u, t: a*(0.15*t + 0.1*u),
                    F=lambda u, t: (1 + 0.2*a)*(1 + a*(0.3*t - 0.2*u)),
                    w=lambda u, t: 1 + a*(0.3*t + 0.2*u + 0.1*t*u))
    if case == 'smoothodd':   # smooth, odd under t -> -t (the class of the transition-matrix reading)
        return dict(A=one, B=one, C=lambda u, t: 0.0, F=lambda u, t: 1 + a*0.3*t, w=lambda u, t: 1 + a*0.3*t)
    if case == 'kinkw':
        return dict(A=one, B=one, C=lambda u, t: 0.0, F=one, w=lambda u, t: 1 + a*0.3*abs(t))
    if case == 'kinkf':
        return dict(A=one, B=one, C=lambda u, t: 0.0, F=lambda u, t: 1 + a*0.5*abs(t), w=one)
    if case == 'kinkb':
        return dict(A=one, B=lambda u, t: 1 + a*0.5*abs(t), C=lambda u, t: 0.0, F=one, w=one)
    if case == 'kinka':
        return dict(A=lambda u, t: 1 + a*0.5*abs(t), B=one, C=lambda u, t: 0.0, F=one, w=one)
    raise SystemExit('unknown case')

def mom(p, nn):
    h = lambda t: np.sin(np.pi/nn)/(np.cosh(t/nn) - np.cos(np.pi/nn))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]
cn = (1/12)*(1/n - n); m1 = mom(1, n); mm1 = mom(-1, n)
X = {'base': 0.0, 'smooth': 0.0, 'smoothodd': 0.0, 'kinka': 0.0,
     'kinkw': -mm1*0.3*a, 'kinkf': (2*m1 - mm1)*0.5*a, 'kinkb': -2*m1*(0.5*a/2)}
pred = X[o.case]/(np.pi*cn)

def mesh(nn):
    nodes = [(0.0, 0.0)]; idx = {}
    for j in range(1, NR+1):
        r = RD*j/NR
        for k in range(nn*NTH):
            idx[(j, k)] = len(nodes); nodes.append((r, 2*np.pi*k/NTH))
    P = np.array([[r*np.cos(c), r*np.sin(c)] for r, c in nodes]); M = nn*NTH; tris = []
    for k in range(M): tris.append((0, idx[(1, k)], idx[(1, (k+1) % M)]))
    for j in range(1, NR):
        for k in range(M):
            a_, b_ = idx[(j, k)], idx[(j, (k+1) % M)]; c_, d_ = idx[(j+1, k)], idx[(j+1, (k+1) % M)]
            tris.append((a_, c_, d_)); tris.append((a_, d_, b_))
    return P, np.array(tris), np.array([idx[(NR, k)] for k in range(M)])

def assemble(nn, d, sphere=True):
    """P1 stiffness with tensor coefficient mu gN^{-1}, lumped mass mu, lumped potential mu/(F rho^2)."""
    P, T, bnd = mesh(nn); N = len(P); K = np.zeros((N, N)); m = np.zeros(N); v = np.zeros(N)
    for tr in T:
        p = P[list(tr)]; uc, tc = p.mean(axis=0); rho = R + uc
        Bm = np.array([p[1]-p[0], p[2]-p[0]]).T; area = 0.5*abs(np.linalg.det(Bm)); Bi = np.linalg.inv(Bm)
        gr = np.array([-Bi.sum(axis=0), Bi[0], Bi[1]])          # gradients in (u, t)
        if sphere:
            A, Bc, C, F, w = d['A'](uc, tc), d['B'](uc, tc), d['C'](uc, tc), d['F'](uc, tc), d['w'](uc, tc)
            gN = np.array([[Bc, C], [C, A]]); mu = w*np.sqrt(np.linalg.det(gN))*F*rho**2
            Ginv = np.linalg.inv(gN); pot = 1.0/(F*rho**2)
        else:
            mu, Ginv, pot = 1.0, np.eye(2), 0.0
        K[np.ix_(tr, tr)] += mu*area*(gr @ Ginv @ gr.T)
        for i in range(3):
            m[tr[i]] += mu*area/3; v[tr[i]] += mu*area/3*pot
    keep = np.setdiff1d(np.arange(N), bnd)
    return K[np.ix_(keep, keep)], m[keep], v[keep]

def heat(K, m, v, ll):
    sc = 1/np.sqrt(m)
    ev = eigh(sc[:, None]*(K + ll*np.diag(v))*sc[None, :], eigvals_only=True, driver='evd')
    return np.array([np.exp(-x*ev).sum() for x in svals])

t0 = time.time()
Cflat = heat(*assemble(n, None, False), 0) - n*heat(*assemble(1, None, False), 0)
d = data(o.case); FS = d['F'](0.0, 0.0)
An, A1 = assemble(n, d), assemble(1, d)
T = np.zeros(len(svals)); REF = np.zeros(len(svals)); REF1 = np.zeros(len(svals))
for l in range(0, o.L+1):
    ll = l*(l+1)
    T += (2*l+1)*(heat(*An, ll) - n*heat(*A1, ll))
    REF += (2*l+1)*np.exp(-svals*ll/(FS*R*R))*Cflat
    REF1 += (2*l+1)*np.exp(-svals*ll/(R*R))*Cflat          # wrong-area reference (unperturbed area)
D = (T - REF)/(REF*np.sqrt(svals)); Dwrong = (T - REF1)/(REF1*np.sqrt(svals))
# least-squares intercept of D(s) = b + c1 sqrt(s) + c2 s
Mfit = np.vstack([np.ones_like(svals), np.sqrt(svals), svals]).T
b = np.linalg.lstsq(Mfit, D, rcond=None)[0][0]
print(f"case={o.case} amp={a} mesh NR={NR} NTH={NTH} disc {RD}, n={n}, R={R}, l<={o.L}; F(Sigma)={FS}; {time.time()-t0:.0f}s")
print("s                          :", svals)
print("C_flat (mesh) / c(n)       :", np.round(Cflat/cn, 4))
print("T/(c A_G/(4 pi s))         :", np.round(T/(cn*FS*R*R/svals), 4))
print("D(s)=(T-REF)/(REF sqrt s)  :", np.round(D, 4))
print("D(s)/sqrt(s)               :", np.round(D/np.sqrt(svals), 4))
print(f"fit intercept b            : {b:+.4f}   prediction {pred:+.4f}")
print("D_wrong-area (REF with F=1):", np.round(Dwrong, 3))
os.makedirs('fem_out', exist_ok=True)
json.dump(dict(case=o.case, amp=a, n=n, R=R, nr=NR, nth=NTH, L=o.L, s=svals.tolist(), D=D.tolist(),
               Dwrong=Dwrong.tolist(), b=b, pred=pred, FS=FS),
          open(f'fem_out/{o.case}_n{n}_nr{NR}_amp{a}.json', 'w'), indent=1)
print('EXIT 0')
