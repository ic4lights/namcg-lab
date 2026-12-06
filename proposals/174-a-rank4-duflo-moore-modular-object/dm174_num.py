"""Item 174 numerical checks (numpy only).
N1 Duflo-Moore orthogonality relation with C = 2 pi |zeta|^{-1} (left Haar d^2b d^2a/|a|^4),
   non-radial vectors, two pairs; controls: right Haar, wrong power of |zeta|.
N2 Plancherel weight on symbols: phi(Q(f)) = (2 pi)^-4 int |zeta|^2 f(x(zeta,p)) = (2 pi ell)^-4 int f d^4x,
   two values of ell and two base points; control: trace density instead of Plancherel density.
N3 standard subspace on the spectral half zeta1>0 of X_2: J Delta^{1/2} psi = psi for psi = i F, F = hat f,
   f real supported in b>0; arc norms bounded and equal at theta=0, pi; controls: support in b<0
   (arc norm grows with cutoff), complex f (fixed-point relation fails).
Run: python dm174_num.py   (expected last line: ALL NUMERIC CHECKS PASS)
"""
import numpy as np
fails = []
def rep(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ')+name+(' '+info if info else ''))
    if not ok: fails.append(name)

# ---------------- N1
L, n = 7.0, 241
g = np.linspace(-L, L, n); dz = g[1]-g[0]
Z1, Z2 = np.meshgrid(g, g, indexing='ij')
def make(kind):
    if kind == 0:
        psi = lambda u1, u2: (u1-0.3j*u2)*np.exp(-((u1-0.4)**2+(u2+0.2)**2)/1.6)
        phiv = lambda u1, u2: np.exp(-((u1+0.5)**2+2*(u2-0.3)**2)/1.2+0.7j*u1)
    else:
        psi = lambda u1, u2: (u1**2+2j*u1*u2-0.5*u2)*np.exp(-((u1+0.3)**2+0.7*(u2-0.6)**2)/1.3)
        phiv = lambda u1, u2: (1+u2)*np.exp(-(1.5*(u1-0.2)**2+(u2+0.4)**2)/1.0)
    return psi, phiv
# b-integral: Parseval check by FFT for one a
psi, phiv = make(0)
F = 1.3*psi(1.3*(np.cos(0.4)*Z1-np.sin(0.4)*Z2), 1.3*(np.sin(0.4)*Z1+np.cos(0.4)*Z2))*np.conj(phiv(Z1, Z2))
Fh = np.fft.fft2(F)*dz*dz
db = 2*np.pi/(n*dz)
lhs_b = np.sum(np.abs(Fh)**2)*db*db
rhs_b = (2*np.pi)**2*np.sum(np.abs(F)**2)*dz*dz
rep('N1a Parseval in b: int |<T_b D_a psi,phi>|^2 d^2b = (2pi)^2 int |F_a|^2', abs(lhs_b/rhs_b-1) < 1e-10, '%.3e' % abs(lhs_b/rhs_b-1))
logR = np.linspace(-6, 4, 400); dlr = logR[1]-logR[0]
ang = np.linspace(0, 2*np.pi, 48, endpoint=False); dang = ang[1]-ang[0]
for kind in (0, 1):
    psi, phiv = make(kind)
    ph2 = np.abs(phiv(Z1, Z2))**2
    tot_left = tot_right = 0.0
    for lr in logR:
        Rr = np.exp(lr)
        for th in ang:
            if Rr <= 1:   # zeta-grid: psi(a zeta) is wider than psi
                w1 = Rr*(np.cos(th)*Z1-np.sin(th)*Z2); w2 = Rr*(np.sin(th)*Z1+np.cos(th)*Z2)
                inner = (2*np.pi)**2*np.sum(Rr**2*np.abs(psi(w1, w2))**2*ph2)*dz*dz
            else:         # substitute u = a zeta: int |psi(u)|^2 |phi(u/a)|^2 d^2u
                v1 = (np.cos(th)*Z1+np.sin(th)*Z2)/Rr; v2 = (-np.sin(th)*Z1+np.cos(th)*Z2)/Rr
                inner = (2*np.pi)**2*np.sum(np.abs(psi(Z1, Z2))**2*np.abs(phiv(v1, v2))**2)*dz*dz
            # d^2a = R^2 dlogR dang ; left Haar /|a|^4, right Haar /|a|^2
            tot_left += inner*Rr**2/Rr**4*dlr*dang
            tot_right += inner*Rr**2/Rr**2*dlr*dang
    nphi = np.sum(ph2)*dz*dz
    r2 = Z1**2+Z2**2; r2[r2 == 0] = np.inf
    Cpsi2 = (2*np.pi)**2*np.sum(np.abs(psi(Z1, Z2))**2/r2)*dz*dz
    rel = abs(tot_left/(nphi*Cpsi2)-1)
    rep('N1b[%d] int_G |<pi(g)psi,phi>|^2 dg = ||phi||^2 ||C psi||^2, C=2pi|zeta|^-1' % kind, rel < 2e-3, 'rel %.2e' % rel)
    rel_r = abs(tot_right/(nphi*Cpsi2)-1)
    rep('CTRL-N1c[%d] right Haar does not give the relation' % kind, rel_r > 0.05, 'rel %.2e' % rel_r)
    rw = np.sqrt(Z1**2+Z2**2); rw[rw == 0] = np.inf
    Cw = (2*np.pi)**2*np.sum(np.abs(psi(Z1, Z2))**2/rw)*dz*dz
    relw = abs(tot_left/(nphi*Cw)-1)
    rep('CTRL-N1d[%d] C = 2pi|zeta|^-1/2 fails' % kind, relw > 0.05, 'rel %.2e' % relw)

# ---------------- N2
def x_of(z1, z2, p1, p2, ell):
    return (-ell*(z1*p1+z2*p2), ell*(z1*p2-z2*p1), -ell*z1, -ell*z2)
rng = np.random.default_rng(174)
for ell, xs in ((0.7, (0.3, -0.5, 1.1, 0.6)), (1.3, (-0.8, 0.4, -0.7, 1.5))):
    w = 0.12*np.hypot(xs[2], xs[3])
    zs = (-xs[2]/ell, -xs[3]/ell); zz = zs[0]**2+zs[1]**2
    ps1 = (-zs[0]*xs[0]/ell-zs[1]*xs[1]/ell)/zz    # invert: zeta.p = -x0/ell, zeta x p = x1/ell
    ps2 = (-zs[1]*xs[0]/ell+zs[0]*xs[1]/ell)/zz
    m = 34
    hz = 5*w/ell; hp = 5*w/(ell*np.sqrt(zz))*3
    a1 = np.linspace(zs[0]-hz, zs[0]+hz, m); a2 = np.linspace(zs[1]-hz, zs[1]+hz, m)
    c1 = np.linspace(ps1-hp, ps1+hp, m); c2 = np.linspace(ps2-hp, ps2+hp, m)
    Z1g, Z2g, P1g, P2g = np.meshgrid(a1, a2, c1, c2, indexing='ij')
    X = x_of(Z1g, Z2g, P1g, P2g, ell)
    fx = np.exp(-sum((X[k]-xs[k])**2 for k in range(4))/w**2)
    vol = (a1[1]-a1[0])*(a2[1]-a2[0])*(c1[1]-c1[0])*(c2[1]-c2[0])
    lhs = (2*np.pi)**-4*np.sum((Z1g**2+Z2g**2)*fx)*vol
    rhs = (2*np.pi*ell)**-4*np.pi**2*w**4
    rel = abs(lhs/rhs-1)
    rep('N2 phi(Q(f)) = (2 pi ell)^-4 int f d^4x  (ell=%.1f)' % ell, rel < 2e-3, 'rel %.2e' % rel)
    trc = (2*np.pi)**-2*np.sum(fx)*vol         # Tr Q(f) = (2pi)^-2 int rho f d^4x
    rel_c = abs(trc/rhs-1)
    rep('CTRL-N2 trace Tr Q(f) differs from Plancherel weight (ell=%.1f)' % ell, rel_c > 0.05, 'rel %.2e' % rel_c)
    rho_star = 1/(ell**2*(xs[2]**2+xs[3]**2))
    rel_t = abs(trc/((2*np.pi)**-2*rho_star*np.pi**2*w**4)-1)
    rep('N2b trace density rho reproduced (ell=%.1f)' % ell, rel_t < 2e-2, 'rel %.2e' % rel_t)

# ---------------- N3
bq = np.linspace(-4, 4, 4001); dbq = bq[1]-bq[0]
def bump(lo, hi):
    out = np.zeros_like(bq); m_ = (bq > lo) & (bq < hi)
    u = (bq[m_]-lo)/(hi-lo); out[m_] = np.exp(-1/(u*(1-u)))*(1+0.8*np.sin(3*bq[m_]))
    return out
def Fhat(fvals, zc):
    nz = fvals != 0     # restrict to the support of f (avoids exp overflow off the support)
    return np.exp(1j*np.outer(zc, bq[nz])) @ fvals[nz]*dbq
def arcnorm(fvals, theta, cutoff, mult=1j, npts=None):
    npts = npts or int(250*cutoff)
    zz_ = np.linspace(1e-4, cutoff, npts); dzz = zz_[1]-zz_[0]
    tot = 0.0
    for ch in np.array_split(zz_, max(1, npts//2000)):
        v = np.exp(1j*theta)*mult*Fhat(fvals, np.exp(1j*theta)*ch)
        tot += np.sum(np.abs(v)**2*ch)*dzz
    return tot
zz = np.linspace(1e-4, 12, 3000)
for (lo, hi) in ((0.5, 2.5), (0.2, 3.7)):
    f = bump(lo, hi)
    psi_v = 1j*Fhat(f, zz)
    D12 = np.exp(1j*np.pi)*1j*Fhat(f, np.exp(1j*np.pi)*zz)        # Delta^{1/2} psi = e^{i pi} psi(e^{i pi} zeta1)
    err = np.max(np.abs(np.conj(D12)-psi_v))/np.max(np.abs(psi_v))
    rep('N3a J Delta^{1/2} psi = psi, f real on (%.1f,%.1f)' % (lo, hi), err < 1e-10, '%.1e' % err)
    norms = [arcnorm(f, th, 40) for th in np.linspace(0, np.pi, 7)]
    rep('N3b arc norms bounded, ||Delta^{1/2}psi|| = ||psi||', abs(norms[-1]/norms[0]-1) < 1e-8 and max(norms) < 50*norms[0],
        'max/min %.2f' % (max(norms)/norms[0]))
    nA, nB = arcnorm(f, np.pi/2, 120), arcnorm(f, np.pi/2, 240)
    rep('N3c arc norm at theta=pi/2 converges in the cutoff', abs(nB/nA-1) < 1e-6, '%.1e' % abs(nB/nA-1))
    for a_ in (0.4, 1.0):
        fs = np.interp(bq-a_, bq, f, left=0, right=0)
        e2 = np.max(np.abs(np.conj(np.exp(1j*np.pi)*1j*Fhat(fs, -zz))-1j*Fhat(fs, zz)))
        n1, n2 = arcnorm(fs, np.pi/2, 120), arcnorm(fs, np.pi/2, 240)
        rep('N3d T(a) psi stays in the subspace (a=%.1f)' % a_, e2 < 1e-8 and abs(n2/n1-1) < 1e-6)
fneg = bump(-2.5, -0.5)
nA, nB = arcnorm(fneg, np.pi/2, 12), arcnorm(fneg, np.pi/2, 24)
rep('CTRL-N3e support in b<0: arc norm diverges with cutoff (not in dom Delta^{1/2})', nB/nA > 1e6, 'ratio %.1e' % (nB/nA))
fc = bump(0.5, 2.5)*np.exp(1j*0.9*bq)
psi_c = 1j*Fhat(fc, zz)
Dc = np.exp(1j*np.pi)*1j*Fhat(fc, -zz)
errc = np.max(np.abs(np.conj(Dc)-psi_c))/np.max(np.abs(psi_c))
rep('CTRL-N3f complex f violates J Delta^{1/2} psi = psi', errc > 1e-2, '%.2e' % errc)
print('ALL NUMERIC CHECKS PASS' if not fails else 'FAILURES: %s' % fails)
