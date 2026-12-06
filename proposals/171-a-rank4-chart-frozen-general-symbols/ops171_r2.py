# -*- coding: utf-8 -*-
"""Item 171: genuine two-degree-of-freedom operator check of the chart-versus-frozen bounds.
ASCII output only.  Run: python -I ops171.py {ctrl|scan|AB1|AB2|CD1|CD2|BC1|BC2}

Operators are built as matrices on a position grid in zeta (two dof), from their Weyl
symbols in y=(zeta,p) (hbar=1, appH conventions), by the Weyl kernel
   K(a,b) = (2pi)^-2 int H((a+b)/2, p) e^{i p.(a-b)} d^2p ,   matrix = h^2 K .
Chart symbols are computed literally as f(x(y)) with f defined by f o M = Phi(R(y-y*))
(the frozen window class), i.e. f(x) = Phi(R(M^{-1}x - y*)); the factorization x = M o phi
is NOT used to build them.  Frozen symbols are f(M(y)) = Phi(R(y-y*)).
Claims tested (sigma=s/r*, eps=ell r*/(s t), gamma(a)=(3-3a+a^2)/(3(1-a)^3)):
 C1 ||Q(f)-Q*(f)||_HS <= sigma gamma^1/2 (2pi)^-1 eps^-1 || |u_p| grad_{u_p} Phi ||_2   (lemma a)
 C2 ||Q(f)-Q*(f)||_HS <= c'_sigma (2pi)^-1 eps^-1 || |u_p| grad_{u_p} (Phi o phi_sigma) ||_2,
    c'_sigma = sigma (1+sigma) gamma^1/2                                     (lemma b)
 C3 ||Q(f)Q(g)-Q*(f)Q*(g)||_HS <= ||E f||_HS ||Q(g)||_op + ||Q*(f)||_op ||E g||_HS   (operator form)
    and <= sigma gamma^1/2 (2pi)^-1 eps^-1 [ ||Psi o phi||_A n_Phi + ||Phi||_A n_Psi ]   (stated form)
 C4 ||Q(g)||_op <= ||Psi o phi||_A ,  ||Q*(f)||_op <= ||Phi||_A
 C5 G2_2 = Q(f)Q(g) - Q(fg) - Q(B*_1(f,g)):
    ||G2_2||_HS <= K_2(Phi_s,Psi_s) eps^2 ||Q(g)||_HS + (2pi)^-1 ||calD_1||_2 ,
    ||calD_1||_2 <= sigma/(2(1-sigma)) || |d_z Phi||d_p Psi| + |d_p Phi||d_z Psi| ||_2
 C5b closed form of calD_1 (Poisson defect of phi has only mixed blocks) equals its definition
 C6 base-point/units universality: same (sigma,eps,direction) at different (ell, r*, p*) give equal norms
 C7 first order in sigma: ||G1||/(sigma ||Q*(g)||_HS) tends to a nonzero constant (slope 1)
Controls: HS identity of the grid operators; [X_2, W(H)] = -i ell W(d_{p1} H) on the grid;
          grid refinement stability.
Teeth: T1 constant sigma gamma^1/2 replaced by sigma^2 fails (first order is real);
       T2 the false claim that the chart and frozen order-1 terms agree (calD_1 = 0) fails on the grid;
       T3 a wrong frozen map (Dx at zeta* rotated by 0.5 rad and scaled by 1.3, sigma=0.05) breaks C1.
"""
import sys, math, time
import numpy as np

TP = 2*np.pi
PASS = 0; FAIL = 0; TEETH = 0
def check(name, cond, info=''):
    global PASS, FAIL
    if cond:
        PASS += 1; print('PASS', name, info)
    else:
        FAIL += 1; print('FAIL', name, info)

def bump(q):
    out = np.zeros_like(q, dtype=float)
    m = q < 1.0
    out[m] = np.exp(1.0 - 1.0/(1.0 - q[m]))
    return out

# profiles: functions of u=(u1,u2,u3,u4) = (u_zeta, u_p); support in product of closed unit disks
def prof_A(u1, u2, u3, u4):
    return bump(((u1-0.2)**2+(u2+0.1)**2)/0.7**2)*bump(((u3-0.1)**2+(u4-0.2)**2)/0.75**2) \
        * (1.0 + 0.5*u3 - 0.3j*u2)
def prof_B(u1, u2, u3, u4):
    return bump((u1**2+u2**2)/0.95**2)*bump((u3**2+u4**2)/0.9**2)*np.exp(1j*(1.5*u3-0.7*u4))*(1.0+0.4*u1)
def prof_C(u1, u2, u3, u4):
    return bump(((u1+0.3)**2+(u2-0.2)**2)/0.6**2)*bump(((u3-0.3)**2+(u4+0.2)**2)/0.6**2)*(u4+0.2+0.5*u1)
def prof_D(u1, u2, u3, u4):
    return bump((u1**2+u2**2)/0.8**2)*bump(((u3+0.2)**2+u4**2)/0.7**2)*np.exp(-2.0j*u1+1.0j*u3*u4)
PROFS = {'A': prof_A, 'B': prof_B, 'C': prof_C, 'D': prof_D}

class Chart:
    def __init__(self, ell, rs, th, ps, sig, eps):
        self.ell, self.rs, self.sig, self.eps = ell, rs, sig, eps
        self.s = sig*rs; self.t = ell*rs/(self.s*eps)
        self.zs = np.array([rs/ell*math.cos(th), rs/ell*math.sin(th)])
        self.ps = np.array(ps, dtype=float)
        ys = np.concatenate([self.zs, self.ps]); self.ys = ys
        self.xs = self.x(*ys)
        z1, z2, p1, p2 = ys; l = ell
        self.Dx = np.array([[-l*p1, -l*p2, -l*z1, -l*z2],
                            [l*p2, -l*p1, -l*z2, l*z1],
                            [-l, 0, 0, 0], [0, -l, 0, 0]], dtype=float)
        self.Dxi = np.linalg.inv(self.Dx)
        self.Rd = np.array([ell/self.s, ell/self.s, rs/self.t, rs/self.t])
    def x(self, z1, z2, p1, p2):
        l = self.ell
        return np.array([-l*(z1*p1+z2*p2), l*(z1*p2-z2*p1), -l*z1, -l*z2])
    def u_of_frozen(self, z1, z2, p1, p2):
        return [(c-self.ys[i])*self.Rd[i] for i, c in enumerate((z1, z2, p1, p2))]
    def u_of_chart(self, z1, z2, p1, p2, Dxi=None, xs=None):
        Dxi = self.Dxi if Dxi is None else Dxi
        xs = self.xs if xs is None else xs
        X = self.x(z1, z2, p1, p2)
        dX = [X[k]-xs[k] for k in range(4)]
        yy = [self.ys[i] + sum(Dxi[i, k]*dX[k] for k in range(4)) for i in range(4)]
        return [(yy[i]-self.ys[i])*self.Rd[i] for i in range(4)]

def grid_params(ch, spread=12.0):
    """grid in units of s/ell, computed from (eps, sigma) only, so that it is the same window grid for
    every (ell, r*, p*) at fixed (sigma, eps): h resolves the momentum band |p-p*| <= (t/r*)/(1-sigma)
    (oversampling 2) and the zeta-profile (s/(4 ell)); half-width s/ell + spread*r*/t."""
    unit = ch.s/ch.ell                       # r*/t = eps * unit
    hu = min(math.pi*ch.eps*(1.0-ch.sig)/2.0, 0.25)
    Wu = 1.0 + spread*ch.eps
    n = int(math.ceil(2*Wu/hu - 1e-9)); n += n % 2
    return hu*unit, n

def build_op(H, ch, h, n):
    """H(z1,z2,p1,p2) vectorized; returns (n^2 x n^2) matrix of W(H).
    H is evaluated only where it can be nonzero: midpoints with |zeta - zeta*| <= s/ell and
    momenta with |p - p*| <= (t/r*)/(1-sigma) (the chart and frozen supports); zero elsewhere."""
    N = 2*n
    dp = math.pi/(n*h)
    k = np.arange(-n, n)
    Pmax = 1.02*(ch.t/ch.rs)/(1.0-ch.sig)
    kk = k[np.abs(dp*k) <= Pmax]
    P1, P2 = np.meshgrid(ch.ps[0]+dp*kk, ch.ps[1]+dp*kk, indexing='ij')
    idx = np.arange(-n//2, n//2)
    A = np.zeros((n, n, n, n), dtype=complex)  # [ia1, ia2, ib1, ib2]
    Iall = np.arange(-n, n-1)  # i_a + i_b ranges over [-n, n-2]
    Zmax = 1.02*ch.s/ch.ell
    ia2, ib2 = np.meshgrid(idx, idx, indexing='ij')
    I2 = ia2+ib2; D2 = ia2-ib2
    for I1 in Iall:
        m1 = ch.zs[0] + h*I1/2.0
        if abs(h*I1/2.0) > Zmax:
            continue
        m2 = ch.zs[1] + h*Iall/2.0
        sel = np.abs(h*Iall/2.0) <= Zmax
        Hfull = np.zeros((len(Iall), N, N), dtype=complex)
        Hv = H(m1+0*P1[None]+0*m2[sel][:, None, None], m2[sel][:, None, None]+0*P1[None], P1[None], P2[None])
        k0 = kk[0]+n
        Hfull[np.ix_(np.nonzero(sel)[0], np.arange(k0, k0+len(kk)), np.arange(k0, k0+len(kk)))] = Hv
        S = (N*N)*np.fft.ifft2(np.fft.ifftshift(Hfull, axes=(1, 2)), axes=(1, 2))
        for ia1 in idx:
            ib1 = I1 - ia1
            if ib1 < -n//2 or ib1 >= n//2:
                continue
            D1 = ia1 - ib1
            vals = S[I2 + n, D1 % N, D2 % N]
            phase = np.exp(1j*(ch.ps[0]*h*D1 + ch.ps[1]*h*D2))
            A[ia1+n//2, :, ib1+n//2, :] = (h*h)*(TP**-2)*dp*dp*vals*phase
    return A.reshape(n*n, n*n)

def hs(A):
    return float(np.sqrt(np.sum(np.abs(A)**2)))

def opn(A):
    return float(np.linalg.norm(A, 2))

# ---- u-space quadrature tools (window units) ----
def ugrid(L, Nq):
    ax = np.linspace(-L, L, Nq, endpoint=False) + L/Nq
    du = ax[1]-ax[0]
    U = np.meshgrid(ax, ax, ax, ax, indexing='ij', sparse=False)
    return U, du

def phi_sigma(u, sig, th):
    # window form of phi: u_p -> (I + sig*Gamma(u_z)) u_p, Gamma = A(zhat*) A(u_z) (conformal, modulus |u_z|)
    c, s_ = math.cos(th), math.sin(th)
    u1, u2, u3, u4 = u
    # A(zh)A(u) = [[c u1 + s u2, c u2 - s u1], [-(c u2 - s u1), c u1 + s u2]]
    a = c*u1 + s_*u2; b = c*u2 - s_*u1
    return [u1, u2, u3 + sig*(a*u3 + b*u4), u4 + sig*(-b*u3 + a*u4)]

def grad(F, u, d=1e-5):
    g = []
    for i in range(4):
        up = list(u); um = list(u)
        up[i] = up[i]+d; um[i] = um[i]-d
        g.append((F(*up)-F(*um))/(2*d))
    return g

def l2(Hv, du):
    return float(np.sqrt(np.sum(np.abs(Hv)**2)*du**4))

def a_norm(Hv, du, beta=(0, 0, 0, 0)):
    Nq = Hv.shape[0]
    Hh = np.fft.fftn(Hv)*du**4
    a = 2*np.pi*np.fft.fftfreq(Nq, d=du)
    A = np.meshgrid(a, a, a, a, indexing='ij', sparse=True)
    w = np.ones(1)
    for i in range(4):
        w = w*np.abs(A[i])**beta[i]
    da = (2*np.pi/(Nq*du))
    return float(TP**-4*np.sum(w*np.abs(Hh))*da**4)

def l2_deriv(Hv, du, beta):
    Nq = Hv.shape[0]
    Hh = np.fft.fftn(Hv)*du**4
    a = 2*np.pi*np.fft.fftfreq(Nq, d=du)
    A = np.meshgrid(a, a, a, a, indexing='ij', sparse=True)
    w = np.ones(1)
    for i in range(4):
        w = w*np.abs(A[i])**beta[i]
    da = (2*np.pi/(Nq*du))
    return float(np.sqrt(np.sum(np.abs(w*Hh)**2)*da**4)/TP**2)

def betas(N):
    out = []
    for b in np.ndindex(*(N+1,)*4):
        if sum(b) == N:
            out.append(b)
    return out

def gamma(a):
    return (3-3*a+a*a)/(3*(1-a)**3)

def window_consts(Phi, Psi, sig, th, Nq):
    L = 1.0/(1.0-sig) + 0.08
    U, du = ugrid(L, Nq)
    out = {}
    Ph = Phi(*U); Ps = Psi(*U)
    Phs = Phi(*phi_sigma(U, sig, th)); Pss = Psi(*phi_sigma(U, sig, th))
    gPh = grad(Phi, U); gPs = grad(Psi, U)
    up = np.sqrt(U[2]**2+U[3]**2)
    out['nPhi'] = l2(up*np.sqrt(np.abs(gPh[2])**2+np.abs(gPh[3])**2), du)
    out['nPsi'] = l2(up*np.sqrt(np.abs(gPs[2])**2+np.abs(gPs[3])**2), du)
    Fs = lambda *v: Phi(*phi_sigma(list(v), sig, th))
    gFs = grad(Fs, U)
    out['nPhi_chart'] = l2(up*np.sqrt(np.abs(gFs[2])**2+np.abs(gFs[3])**2), du)
    out['L2Phi'] = l2(Ph, du); out['L2Psi'] = l2(Ps, du)
    out['L2Psis'] = l2(Pss, du)
    out['dE_f'] = l2(Phs-Ph, du)
    out['APhi'] = a_norm(Ph, du); out['APsis'] = a_norm(Pss, du); out['APhis'] = a_norm(Phs, du)
    # calD_1 exact (window units, hbar=1): {Phi_s,Psi_s} - {Phi,Psi} o phi
    def pb(g1, g2):
        return g1[0]*g2[2]+g1[1]*g2[3]-g1[2]*g2[0]-g1[3]*g2[1]
    Pss_f = lambda *v: Psi(*phi_sigma(list(v), sig, th))
    gPss = grad(Pss_f, U)
    ph = phi_sigma(U, sig, th)
    gPh_at = grad(Phi, ph); gPs_at = grad(Psi, ph)
    D1 = 0.5j*(pb(gFs, gPss) - pb(gPh_at, gPs_at))
    out['D1'] = l2(D1, du)
    # closed form: calD_1 = (i/2)(Gamma grad_z Phi . grad_p Psi - grad_p Phi . Gamma grad_z Psi) o phi_sigma,
    # Gamma = matrix of multiplication by sig*e^{i th}*conj(u_z) on R^2 = C (evaluated at u_z, unchanged by phi)
    c_, s_ = math.cos(th), math.sin(th)
    ga = sig*(c_*U[0] + s_*U[1]); gb = sig*(c_*U[1] - s_*U[0])   # lambda = ga - i gb
    def Gm(v):   # multiplication by (ga - i gb) on (v1 + i v2)
        return [ga*v[0] + gb*v[1], -gb*v[0] + ga*v[1]]
    gzPh = Gm([gPh_at[0], gPh_at[1]]); gzPs = Gm([gPs_at[0], gPs_at[1]])
    D1f = 0.5j*(gzPh[0]*gPs_at[2] + gzPh[1]*gPs_at[3] - gPh_at[2]*gzPs[0] - gPh_at[3]*gzPs[1])
    out['D1form_dev'] = l2(D1 - D1f, du)/max(out['D1'], 1e-300)
    gz = lambda g: np.sqrt(np.abs(g[0])**2+np.abs(g[1])**2)
    gp = lambda g: np.sqrt(np.abs(g[2])**2+np.abs(g[3])**2)
    out['D1bound'] = sig/(2*(1-sig))*l2(gz(gPh)*gp(gPs)+gp(gPh)*gz(gPs), du)
    # K_2 of item 170 for the chart profiles (Phi_s, Psi_s)
    K2 = 0.0
    for b in betas(2):
        bp = (b[2], b[3], b[0], b[1])
        K2 += a_norm(Phs, du, b)*l2_deriv(Pss, du, bp)/(math.factorial(b[0])*math.factorial(b[1])
                                                         * math.factorial(b[2])*math.factorial(b[3]))
    out['K2'] = K2/4.0/out['L2Psis']
    return out

def run_case(ch, Phi, Psi, spread=12.0, want_G2=True):
    t0 = time.time()
    h, n = grid_params(ch, spread)
    Ff = lambda z1, z2, p1, p2: Phi(*ch.u_of_frozen(z1, z2, p1, p2))
    Fc = lambda z1, z2, p1, p2: Phi(*ch.u_of_chart(z1, z2, p1, p2))
    Gf = lambda z1, z2, p1, p2: Psi(*ch.u_of_frozen(z1, z2, p1, p2))
    Gc = lambda z1, z2, p1, p2: Psi(*ch.u_of_chart(z1, z2, p1, p2))
    Af = build_op(Fc, ch, h, n); Afs = build_op(Ff, ch, h, n)
    Ag = build_op(Gc, ch, h, n); Ags = build_op(Gf, ch, h, n)
    r = {'n': n, 'h': h}
    r['E_f'] = hs(Af-Afs); r['E_g'] = hs(Ag-Ags)
    AA = Af@Ag
    r['G1'] = hs(AA - Afs@Ags)
    r['Afs_hs'] = hs(Afs); r['Ags_hs'] = hs(Ags); r['Ag_hs'] = hs(Ag)
    r['Ag_op'] = opn(Ag); r['Afs_op'] = opn(Afs)
    if want_G2:
        def pb(g1, g2):
            return g1[0]*g2[2]+g1[1]*g2[3]-g1[2]*g2[0]-g1[3]*g2[1]
        def B0c(z1, z2, p1, p2):
            u = ch.u_of_chart(z1, z2, p1, p2)
            return Phi(*u)*Psi(*u)
        def B1c(z1, z2, p1, p2):      # chart quantization of the frozen B*_1(f,g)
            u = ch.u_of_chart(z1, z2, p1, p2)
            return 0.5j*ch.eps*pb(grad(Phi, u), grad(Psi, u))
        def B1chart(z1, z2, p1, p2):  # order-1 Moyal term of the chart symbols themselves (flat in y)
            Fy = lambda *y: Phi(*ch.u_of_chart(*y)); Gy = lambda *y: Psi(*ch.u_of_chart(*y))
            y = [z1, z2, p1, p2]
            d = [1e-6*ch.s/ch.ell, 1e-6*ch.s/ch.ell, 1e-6*ch.t/ch.rs, 1e-6*ch.t/ch.rs]
            g1 = []; g2 = []
            for i in range(4):
                yp = list(y); ym = list(y); yp[i] = yp[i]+d[i]; ym[i] = ym[i]-d[i]
                g1.append((Fy(*yp)-Fy(*ym))/(2*d[i])); g2.append((Gy(*yp)-Gy(*ym))/(2*d[i]))
            return 0.5j*pb(g1, g2)
        W0 = build_op(B0c, ch, h, n); W1s = build_op(B1c, ch, h, n); W1c = build_op(B1chart, ch, h, n)
        r['G2'] = hs(AA - W0 - W1s)
        r['R2chart'] = hs(AA - W0 - W1c)
        r['G2mR2'] = hs(W1c - W1s)     # = (2pi)^-1 ||calD_1|| exactly (eps^1 * eps^-1)
    r['sec'] = time.time()-t0
    return r

def controls(Nq):
    ch = Chart(0.05, 1.0, 0.7, (0.3, -0.5), 0.3, 0.25)
    h, n = grid_params(ch, 12.0)
    Hf = lambda z1, z2, p1, p2: prof_A(*ch.u_of_frozen(z1, z2, p1, p2))
    Ah = build_op(Hf, ch, h, n)
    U, du = ugrid(1.0, Nq)
    sym_hs = l2(prof_A(*U), du)/(TP*ch.eps)
    check('CTRL-HS identity of grid operator', abs(hs(Ah)/sym_hs-1) < 5e-3, 'grid %.6f symbol %.6f n=%d' % (hs(Ah), sym_hs, n))
    # commutator/sign control with a Gaussian-in-p symbol (fast kernel decay):
    # [X_2, W(H)] = -i ell W(d_p1 H), X_2 = W(-ell zeta_1) diagonal on the grid
    Hg = lambda z1, z2, p1, p2: bump(((z1-ch.zs[0])**2+(z2-ch.zs[1])**2)/(ch.s/ch.ell)**2*1.2) * \
        np.exp(-((p1-ch.ps[0])**2+(p2-ch.ps[1])**2)/(2*(0.25*ch.t/ch.rs)**2))
    Ag = build_op(Hg, ch, h, n)
    idx = np.arange(-n//2, n//2)
    Z1 = (ch.zs[0] + h*idx)[:, None]*np.ones((1, n))
    X2 = np.diag((-ch.ell*Z1).reshape(-1))
    def dHp1(z1, z2, p1, p2, d=1e-6):
        return (Hg(z1, z2, p1+d, p2)-Hg(z1, z2, p1-d, p2))/(2*d)
    lhs = X2@Ag - Ag@X2; rhs = -1j*ch.ell*build_op(dHp1, ch, h, n)
    rel = hs(lhs-rhs)/hs(rhs); relw = hs(lhs+rhs)/hs(rhs)
    check('CTRL-commutator [X_2,W(H)] = -i ell W(d_p1 H) on grid', rel < 1e-3, 'rel %.2e (wrong-sign control %.3f)' % (rel, relw))
    # grid-truncation stability of the main quantities
    a = run_case(ch, prof_A, prof_B, spread=12.0); b = run_case(ch, prof_A, prof_B, spread=20.0)
    dev = max(abs(a[k]/b[k]-1) for k in ['E_f', 'G1', 'G2', 'R2chart'])
    check('CTRL-grid stability spread 12 vs 20 (E_f, G1, G2, R2chart)', dev < 1e-2, 'max rel dev %.2e (n %d vs %d)' % (dev, a['n'], b['n']))
    # C6 universality: same (sigma, eps, direction) at different (ell, r*, p*)
    c2 = Chart(0.02, 3.0, 0.7, (-1.2, 0.8), 0.3, 0.25)
    c = run_case(c2, prof_A, prof_B, spread=12.0)
    dev6 = max(abs(a[k]/c[k]-1) for k in ['E_f', 'G1', 'G2', 'R2chart', 'Ag_op'])
    check('C6 base point / units universality (ell,r*,p*) changed', dev6 < 1e-6, 'max rel dev %.2e' % dev6)
    # T3 tooth: a wrong frozen map (linearization at a shifted base point) violates the C1 bound
    # linearization taken at zeta* rotated by 0.5 rad and scaled by 1.3 (same p*), at sigma = 0.05
    ch = Chart(0.05, 1.0, 0.7, (0.3, -0.5), 0.05, 0.25)
    h, n = grid_params(ch, 12.0)
    cr, sr = 1.3*math.cos(0.5), 1.3*math.sin(0.5)
    ysh = np.array([cr*ch.zs[0]-sr*ch.zs[1], sr*ch.zs[0]+cr*ch.zs[1], ch.ys[2], ch.ys[3]])
    z1, z2, p1, p2 = ysh; l = ch.ell
    Dsh = np.array([[-l*p1, -l*p2, -l*z1, -l*z2], [l*p2, -l*p1, -l*z2, l*z1], [-l, 0, 0, 0], [0, -l, 0, 0]])
    def Fwrong(y1, y2, y3, y4):
        v = [y1-ch.ys[0], y2-ch.ys[1], y3-ch.ys[2], y4-ch.ys[3]]
        Mw = [ch.xs[k] + sum(Dsh[k, i]*v[i] for i in range(4)) for k in range(4)]
        dX = [Mw[k]-ch.xs[k] for k in range(4)]
        yy = [ch.ys[i] + sum(ch.Dxi[i, k]*dX[k] for k in range(4)) for i in range(4)]
        return prof_A(*[(yy[i]-ch.ys[i])*ch.Rd[i] for i in range(4)])
    Fc = lambda *y: prof_A(*ch.u_of_chart(*y))
    Ew = hs(build_op(Fc, ch, h, n) - build_op(Fwrong, ch, h, n))
    Uq, duq = ugrid(1.0, Nq); gq = grad(prof_A, Uq); upq = np.sqrt(Uq[2]**2+Uq[3]**2)
    bnd = ch.sig*math.sqrt(gamma(ch.sig))*l2(upq*np.sqrt(np.abs(gq[2])**2+np.abs(gq[3])**2), duq)/(TP*ch.eps)
    global TEETH
    if Ew > bnd:
        TEETH += 1; print('TOOTH-FIRED T3 wrong frozen map violates the C1 bound (%.3e > %.3e)' % (Ew, bnd))
    else:
        print('TOOTH-DEAD T3 (%.3e <= %.3e)' % (Ew, bnd))
    # C7 first order in sigma for G1 and E_f at fixed eps
    vals = []
    for sg in [0.02, 0.04, 0.08]:
        cc = Chart(0.05, 1.0, 0.7, (0.3, -0.5), sg, 0.3)
        rr = run_case(cc, prof_A, prof_B, spread=12.0, want_G2=False)
        vals.append((sg, rr['G1']/rr['Ags_hs'], rr['E_f']/rr['Afs_hs']))
        print('C7 sigma=%.2f  G1/||Q*g||=%.4e  E_f/||Q*f||=%.4e  G1/(sigma||Q*g||)=%.4f' % (sg, vals[-1][1], vals[-1][2], vals[-1][1]/sg))
    sl = math.log(vals[-1][1]/vals[0][1])/math.log(vals[-1][0]/vals[0][0])
    sle = math.log(vals[-1][2]/vals[0][2])/math.log(vals[-1][0]/vals[0][0])
    check('C7 G1 first order in sigma (fitted exponent)', abs(sl-1) < 0.1, 'exponent %.3f' % sl)
    check('C7 E_f first order in sigma (fitted exponent)', abs(sle-1) < 0.1, 'exponent %.3f' % sle)
    return vals

def symbol_scan(Nq):
    """lemma (a),(b) at symbol level (HS identity) for sigma up to 0.9, all profiles, two directions"""
    worst_a = 0.0; worst_b = 0.0; first = {}
    for th in [0.0, 1.3]:
        for name, P in PROFS.items():
            for sig in [0.01, 0.05, 0.2, 0.4, 0.6, 0.8, 0.9]:
                L = 1.0/(1.0-sig) + 0.05
                U, du = ugrid(L, Nq)
                Ps = P(*phi_sigma(U, sig, th)); P0 = P(*U)
                g = grad(P, U); up = np.sqrt(U[2]**2+U[3]**2)
                n0 = l2(up*np.sqrt(np.abs(g[2])**2+np.abs(g[3])**2), du)
                Fs = lambda *v: P(*phi_sigma(list(v), sig, th))
                gs = grad(Fs, U)
                nc = l2(up*np.sqrt(np.abs(gs[2])**2+np.abs(gs[3])**2), du)
                dE = l2(Ps-P0, du)
                ka = math.sqrt(gamma(sig))
                ra = dE/(sig*ka*n0); rb = dE/(sig*(1+sig)*ka*nc)
                worst_a = max(worst_a, ra); worst_b = max(worst_b, rb)
                if sig == 0.01:
                    first[(th, name)] = dE/(sig*n0)
    print('symbol scan: worst lemma(a) ratio %.4f, worst lemma(b) ratio %.4f' % (worst_a, worst_b))
    print('symbol scan: first-order coefficients ||Phi o phi - Phi||/(sigma n_Phi) at sigma=0.01: '
          + ' '.join('%s/%.1f:%.3f' % (k[1], k[0], v) for k, v in first.items()))
    check('lemma (a) symbol-level ratio <= 1, sigma in [0.01,0.9]', worst_a <= 1.0, '(%.4f)' % worst_a)
    check('lemma (b) symbol-level ratio <= 1, sigma in [0.01,0.9]', worst_b <= 1.0, '(%.4f)' % worst_b)
    check('first-order coefficient nonzero for every profile', min(first.values()) > 0.05, '(min %.3f)' % min(first.values()))

def pair_run(pf, pg, th, Nq, sigs, epss):
    global TEETH
    worst = {}; rows = []
    for sig in sigs:
        cst = window_consts(PROFS[pf], PROFS[pg], sig, th, Nq)
        cstg = window_consts(PROFS[pg], PROFS[pf], sig, th, Nq)
        for eps in epss:
            ch = Chart(0.05, 1.0, th, (0.3, -0.5), sig, eps)
            r = run_case(ch, PROFS[pf], PROFS[pg])
            kap = math.sqrt(gamma(sig))
            bE = sig*kap*cst['nPhi']/(TP*eps)
            bEb = sig*(1+sig)*kap*cst['nPhi_chart']/(TP*eps)
            symE = cst['dE_f']/(TP*eps)
            bG1op = r['E_f']*r['Ag_op'] + r['Afs_op']*r['E_g']
            bG1 = sig*kap/(TP*eps)*(cst['APsis']*cst['nPhi'] + cst['APhi']*cstg['nPhi'])
            bG2 = cst['K2']*eps**2*r['Ag_hs'] + cst['D1']/TP
            bG2expl = cst['K2']*eps**2*r['Ag_hs'] + cst['D1bound']/TP
            rat = {'C5c': r['G2mR2']/(cst['D1']/TP), 'C1': r['E_f']/bE, 'C2': r['E_f']/bEb, 'C3op': r['G1']/bG1op, 'C3': r['G1']/bG1,
                   'C4g': r['Ag_op']/cst['APsis'], 'C4f': r['Afs_op']/cst['APhi'],
                   'C5': r['G2']/bG2, 'C5expl': r['G2']/bG2expl, 'D1expl': cst['D1']/cst['D1bound']}
            print('%s%s sig=%.2f eps=%.2f n=%d | E_f %.3e (sym %.3e) G1/|Q*g| %.3e G2/|Q*g| %.3e R2chart/|Q*g| %.3e | '
                  % (pf, pg, sig, eps, r['n'], r['E_f'], symE, r['G1']/r['Ags_hs'], r['G2']/r['Ags_hs'], r['R2chart']/r['Ags_hs'])
                  + ' '.join('%s=%.3f' % kv for kv in rat.items()) + ' (%.0fs)' % r['sec'])
            rows.append((sig, eps, r, cst))
            for k_, v_ in rat.items():
                worst[k_] = max(worst.get(k_, 0.0), v_)
            worst['symE'] = max(worst.get('symE', 0.0), abs(r['E_f']/symE-1))
            worst['D1form'] = max(worst.get('D1form', 0.0), cst['D1form_dev'])
    for key in ['C1', 'C2', 'C3op', 'C3', 'C4g', 'C4f', 'C5', 'C5expl', 'D1expl']:
        check('%s%s %s worst ratio <= 1' % (pf, pg, key), worst[key] <= 1.0, '(worst %.4f)' % worst[key])
    c5c = [r['G2mR2']/(cst['D1']/TP) for sig, eps, r, cst in rows]
    check('%s%s C5c operator-level ||W(B_1 - B*_1 o x)||_HS = (2pi)^-1 ||calD_1||' % (pf, pg),
          max(abs(v-1) for v in c5c) < 2e-2, '(range %.4f..%.4f)' % (min(c5c), max(c5c)))
    check('%s%s grid HS of E_f equals symbol L2' % (pf, pg), worst['symE'] < 2e-2, '(max rel dev %.2e)' % worst['symE'])
    check('%s%s closed form of calD_1 equals its definition' % (pf, pg), worst['D1form'] < 1e-4, '(max rel L2 dev %.2e)' % worst['D1form'])
    # teeth
    if any(r['E_f'] > sig**2*math.sqrt(gamma(sig))*cst['nPhi']/(TP*eps) for sig, eps, r, cst in rows):
        TEETH += 1; print('TOOTH-FIRED T1 sigma^2 in place of sigma fails (E is first order)')
    if any(r['G2mR2'] > 1e-3*cst['D1']/TP and r['G2mR2'] > 0.0 for sig, eps, r, cst in rows):
        TEETH += 1; print('TOOTH-FIRED T2 the false claim B_1(f,g) = B*_1(f,g) o x (no eps*sigma term) fails on the grid')
    else:
        print('TOOTH-DEAD T2')

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'ctrl'
    print('ops171 mode=%s' % mode)
    Nq = 36
    if mode == 'ctrl':
        controls(Nq)
    elif mode == 'scan':
        symbol_scan(40)
    else:
        pr, grp = mode[:2], mode[2:]
        th = {'AB': 0.7, 'CD': 2.1, 'BC': -1.0}[pr]
        sigs = {'1': [0.05, 0.15], '2': [0.3, 0.5]}[grp]
        pair_run(pr[0], pr[1], th, Nq, sigs, [0.5, 0.2])

if __name__ == '__main__':
    main()
    print('OPS171[%s] PASS=%d FAIL=%d TEETH_FIRED=%d' % (sys.argv[1] if len(sys.argv) > 1 else 'ctrl', PASS, FAIL, TEETH))
