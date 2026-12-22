"""Item 261 - first-order DERIVATIVE of the relative heat trace on the cover of R^4 branched along a round sphere,
by central differences in the amplitude eps of item 260's data families (copied verbatim from
proposals/260-b-hloc-perturbed-data/fem_sphere_260.py: data(), mesh(), assemble(), heat()).
dT/deps(s) = [T(+h) - T(-h)]/(2h);  dREF/deps likewise (REF = same-mesh flat-cone reference with the perturbed area).
CLAIM (item 261): dT/deps = c_{-1}/s + c_{-1/2}/sqrt(s) + O(1), c_{-1} = m_0 dA_G/(4 pi) (carried by dREF/deps),
c_{-1/2} = 0 (smooth) or the item-259 functional (kinked), so
    rem(s) = dT/deps - dREF/deps - (dX/deps)/(pi m_0) * REF0 * sqrt(s)   is O(1)   (s * rem -> 0 linearly).
TEETH: (i) omit the kink term for kinkb -> s*rem ~ sqrt(s) (does not vanish linearly);
       (ii) omit the area change (use REF0 derivative 0) for smooth -> s*rem -> nonzero constant.
Same-mesh check: rem2 = dT/deps - dREFd/deps, REFd = 2D cone mesh WITH the case's normal-plane data (contains the
frozen kink term with its lattice error) times the mode sum; claim rem2 = O(1).
Run: python fem_deriv_261.py --case smooth|kinkb [--h 0.1 --nr 32 --nth 40 --L 30]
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
ap.add_argument('--L', type=int, default=30); ap.add_argument('--amp', type=float, default=1.0)
ap.add_argument('--h', type=float, default=0.1)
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
def assemble_flatdata(nn, d):
    """2D cone (no sphere factors) carrying the normal-plane data (A, B, C, w) of the case: the frozen model with
    the data's normal-plane part, used as a same-mesh reference that contains the frozen kink term."""
    P, T_, bnd = mesh(nn); N = len(P); K = np.zeros((N, N)); m = np.zeros(N)
    for tr in T_:
        p = P[list(tr)]; uc, tc = p.mean(axis=0)
        Bm = np.array([p[1]-p[0], p[2]-p[0]]).T; area = 0.5*abs(np.linalg.det(Bm)); Bi = np.linalg.inv(Bm)
        gr = np.array([-Bi.sum(axis=0), Bi[0], Bi[1]])
        gN = np.array([[d['B'](uc, tc), d['C'](uc, tc)], [d['C'](uc, tc), d['A'](uc, tc)]])
        mu = d['w'](uc, tc)*np.sqrt(np.linalg.det(gN))*d['F'](uc, tc)/d['F'](0.0, 0.0)
        K[np.ix_(tr, tr)] += mu*area*(gr @ np.linalg.inv(gN) @ gr.T)
        for i in range(3): m[tr[i]] += mu*area/3
    keep = np.setdiff1d(np.arange(N), bnd)
    return K[np.ix_(keep, keep)], m[keep], np.zeros(len(keep))
def run(amp):
    global a
    a = amp
    d = data(o.case); FS = d['F'](0.0, 0.0)
    An, A1 = assemble(n, d), assemble(1, d)
    Cd = heat(*assemble_flatdata(n, d), 0) - n*heat(*assemble_flatdata(1, d), 0)
    T = np.zeros(len(svals)); REF = np.zeros(len(svals)); REFd = np.zeros(len(svals))
    for l in range(0, o.L+1):
        ll = l*(l+1)
        T += (2*l+1)*(heat(*An, ll) - n*heat(*A1, ll))
        REF += (2*l+1)*np.exp(-svals*ll/(FS*R*R))*Cflat
        REFd += (2*l+1)*np.exp(-svals*ll/(FS*R*R))*Cd
    return T, REF, REFd
h = o.h
Tp, Rp, Qp = run(+h); Tm, Rm, Qm = run(-h); T0, R0, Q0 = run(0.0)
dT = (Tp - Tm)/(2*h); dR = (Rp - Rm)/(2*h); dQ = (Qp - Qm)/(2*h)
Xper = {'smooth': 0.0, 'kinkb': -2*m1*(0.5/2), 'kinkw': -mm1*0.3, 'kinkf': (2*m1 - mm1)*0.5}[o.case]
kink = Xper/(np.pi*cn)*R0*np.sqrt(svals)
rem = dT - dR - kink
print(f"case={o.case} h={h} NR={NR} NTH={NTH} n={n} L<={o.L}; {time.time()-t0:.0f}s")
print("s                         :", svals)
print("s*dT/deps                 :", np.round(svals*dT, 5))
print("s*dREF/deps (area term)   :", np.round(svals*dR, 5), "  continuum m0*dA/(4pi) =", round(cn*0.2*(o.case == 'smooth'), 5))
print("s*rem                     :", np.round(svals*rem, 6))
print("rem                       :", np.round(rem, 4))
rem2 = dT - dQ
print("same-mesh frozen reference with the data (area + kink on the mesh): rem2 = dT - dREFd/deps")
print("s*rem2                    :", np.round(svals*rem2, 6))
print("rem2                      :", np.round(rem2, 5))
print("s*dREFd/deps vs s*dT      :", np.round(svals*dQ, 5), np.round(svals*dT, 5))
print("TOOTH(i) s*(dT-dR) [kink term omitted]:", np.round(svals*(dT - dR), 6))
print("TOOTH(ii) s*(dT-kink) [area term omitted]:", np.round(svals*(dT - kink), 6))
json.dump(dict(case=o.case, h=h, nr=NR, nth=NTH, L=o.L, n=n, s=svals.tolist(), dT=dT.tolist(), dR=dR.tolist(),
               kink=kink.tolist(), rem=rem.tolist(), dQ=dQ.tolist(), rem2=rem2.tolist()), open(f'fem_deriv_261_{o.case}_nr{NR}.json', 'w'), indent=1)
print('EXIT 0')
