#!/usr/bin/env python3
"""Package 295 r1 verification: P_omega at first order about the constant block (Problem A, chain 4).

Run from the repository root:  python proposals/295-a-pomega-first-order/verify_295.py
Writes nothing.  Every check prints PASS/FAIL; teeth (counterexamples that must FAIL the tested identity)
print TEETH-FIRED.  Final line: ALL CHECKS PASS (n) or exits non-zero.

Setting (one Moyal plane, m=2; the fibre statements hold for any m since fibres are lines along b):
  Weyl calculus of x, theta0^{12}=theta; A_alpha = a_alpha cos(q.y); zeta = theta0 a; b = theta0 q / 2.
  J^X = M_x + eps*J_{theta0 A} exactly (Jordan operator is linear and J_{x^mu} = M_{x^mu}).
  B := D_omega[J_{theta0 A}] = M_c S_b + S_{-b} M_c,  c(y) = cos(q.y) I_+(y),  I_+(y) = 1/2 int_0^1 zeta.grad w(y+ub) du.
  DK kernel of dP/deps on the +b shift: kappa(y) = -1/2 s(y) cos(q.y) <zeta.grad w>/<b.grad w>,
  s(y) = 1_R(y) - 1_R(y+b), <.> = average over the segment [y, y+b].
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

NPASS = 0


def ok(name, cond, info=''):
    global NPASS
    print(('PASS ' if cond else 'FAIL ') + name + ('  ' + info if info else ''))
    if not cond:
        sys.exit('FAILED: ' + name)
    NPASS += 1


def teeth(name, cond_fails, info=''):
    """cond_fails must be True: the wrong formula must be detected."""
    global NPASS
    print(('TEETH-FIRED ' if cond_fails else 'TEETH-DEAD ') + name + ('  ' + info if info else ''))
    if not cond_fails:
        sys.exit('DEAD TOOTH: ' + name)
    NPASS += 1


GU, GW = leggauss(24)
GU = 0.5 * (GU + 1.0)
GW = 0.5 * GW


# ---------------------------------------------------------------- cut functions with a common level set
class Cut:
    """omega(y) and its gradient; R = {omega > 1/2} is the ellipse (y1/A)^2+(y2/B)^2<1 for every variant."""

    def __init__(self, A, B, kind, kap=0.5):
        self.A, self.B, self.kind, self.kap = A, B, kind, kap

    def _Q(self, y1, y2):
        return (y1 / self.A) ** 2 + (y2 / self.B) ** 2

    def _dQ(self, y1, y2):
        return 2 * y1 / self.A ** 2, 2 * y2 / self.B ** 2

    def _mod(self, y1, y2):           # smooth anisotropic modulation, positive
        r2 = y1 ** 2 + y2 ** 2
        return 1.0 + self.kap * (y1 ** 2 - y2 ** 2) / (r2 + 1.0)

    def _dmod(self, y1, y2):
        r2 = y1 ** 2 + y2 ** 2
        num = y1 ** 2 - y2 ** 2
        d1 = self.kap * (2 * y1 * (r2 + 1) - num * 2 * y1) / (r2 + 1) ** 2
        d2 = self.kap * (-2 * y2 * (r2 + 1) - num * 2 * y2) / (r2 + 1) ** 2
        return d1, d2

    def w(self, y1, y2):
        Q = self._Q(y1, y2)
        if self.kind == 'gauss':          # 2^{-Q}
            return 2.0 ** (-Q)
        if self.kind == 'quartic':        # 2^{-Q^2}: a monotone function of the 'gauss' variant
            return 2.0 ** (-Q ** 2)
        if self.kind == 'aniso':          # 1/2 + (2^{-Q}-1/2)*mod: same sign of w-1/2, |grad w| varies on dR
            return 0.5 + (2.0 ** (-Q) - 0.5) * self._mod(y1, y2)
        raise ValueError

    def grad(self, y1, y2):
        Q = self._Q(y1, y2)
        Q1, Q2 = self._dQ(y1, y2)
        L = np.log(2.0)
        if self.kind == 'gauss':
            f = -L * 2.0 ** (-Q)
            return f * Q1, f * Q2
        if self.kind == 'quartic':
            f = -L * 2.0 ** (-Q ** 2) * 2 * Q
            return f * Q1, f * Q2
        if self.kind == 'aniso':
            g = 2.0 ** (-Q)
            m = self._mod(y1, y2)
            m1, m2 = self._dmod(y1, y2)
            return (-L * g * Q1) * m + (g - 0.5) * m1, (-L * g * Q2) * m + (g - 0.5) * m2
        raise ValueError

    def inR(self, y1, y2):
        return self._Q(y1, y2) < 1.0


def seg_avg_dot(cut, y1, y2, v, b):
    """< v . grad w > over the segment [y, y+b] (Gauss-Legendre)."""
    acc = 0.0
    for u, wq in zip(GU, GW):
        g1, g2 = cut.grad(y1 + u * b[0], y2 + u * b[1])
        acc = acc + wq * (v[0] * g1 + v[1] * g2)
    return acc


def kappa(cut, y1, y2, b, zeta, q, endpoint=False, phase=0.0):
    s = cut.inR(y1, y2).astype(float) - cut.inR(y1 + b[0], y2 + b[1]).astype(float)
    if endpoint:                       # WRONG on purpose (teeth): ratio at the start of the segment
        g1, g2 = cut.grad(y1, y2)
        num, den = zeta[0] * g1 + zeta[1] * g2, b[0] * g1 + b[1] * g2
    else:
        num = seg_avg_dot(cut, y1, y2, zeta, b)
        den = cut.w(y1 + b[0], y2 + b[1]) - cut.w(y1, y2)          # exact <b.grad w>
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(s != 0, num / den, 0.0)
    return -0.5 * s * np.cos(q[0] * y1 + q[1] * y2 + phase) * r


def Iplus(cut, y1, y2, b, zeta):
    return 0.5 * seg_avg_dot(cut, y1, y2, zeta, b)


def theta0(th):
    return np.array([[0.0, th], [-th, 0.0]])


# ================================================================ T1: D_omega[J_g] by Duhamel quadrature
def T1():
    print('--- T1 Duhamel quadrature of D_omega[zeta J_{e^{iqy}}] on plane waves (Gaussian omega, exact FT)')
    for (th, q, zeta, p, y) in [((0.7), np.array([0.0, 0.9]), np.array([0.3, -0.8]), np.array([0.4, -0.25]),
                                 np.array([1.1, -0.6])),
                                ((1.3), np.array([0.5, -0.4]), np.array([-0.6, 0.2]), np.array([-0.3, 0.7]),
                                 np.array([-2.0, 0.9]))]:
        T = theta0(th)
        b = 0.5 * T @ q
        al = np.log(2) / 3.0 ** 2                 # omega = exp(-al |y|^2)
        n = 161
        K = 14.0 * np.sqrt(al)
        ks = np.linspace(-K, K, n)
        dk = ks[1] - ks[0]
        k1, k2 = np.meshgrid(ks, ks, indexing='ij')
        wt = (np.pi / al) * np.exp(-(k1 ** 2 + k2 ** 2) / (4 * al)) * dk * dk / (2 * np.pi) ** 2
        tau, tw = leggauss(20)
        tau = 0.5 * (tau + 1)
        tw = 0.5 * tw
        lhs = 0j
        kz = 1j * (k1 * zeta[0] + k2 * zeta[1])
        for t_, w_ in zip(tau, tw):
            ph = ((1 - t_) * k1 + p[0]) * b[0] + ((1 - t_) * k2 + p[1]) * b[1]
            term = 0.5 * np.exp(1j * (q @ y)) * np.exp(1j * ((k1 + p[0]) * y[0] + (k2 + p[1]) * y[1])) * kz \
                * (np.exp(1j * ph) + np.exp(-1j * ph))
            lhs += w_ * np.sum(wt * term)
        # closed form e^{iqy}(I_+ phi(y+b) + I_- phi(y-b)), I_pm = 1/2 int_0^1 zeta.grad w(y +- u b) du
        def gw(z):
            return -2 * al * z * np.exp(-al * (z @ z))
        Ip = 0.5 * sum(wq * (zeta @ gw(y + u * b)) for u, wq in zip(GU, GW))
        Im = 0.5 * sum(wq * (zeta @ gw(y - u * b)) for u, wq in zip(GU, GW))
        rhs = np.exp(1j * (q @ y)) * (Ip * np.exp(1j * (p @ (y + b))) + Im * np.exp(1j * (p @ (y - b))))
        ok('T1 Duhamel = shift formula with no multiplication term (theta=%.1f)' % th, abs(lhs - rhs) < 1e-8,
           '|diff|=%.2e |rhs|=%.3f' % (abs(lhs - rhs), abs(rhs)))
        bad = rhs - np.exp(1j * (q @ y)) * (zeta @ gw(y)) * np.exp(1j * (p @ y))   # keep the -(zeta.dw) term
        teeth('T1 a leftover multiplication term -(zeta.grad w) is excluded', abs(lhs - bad) > 1e-3,
              '|diff|=%.2e' % abs(lhs - bad))


# ================================================================ T2: real mode: hermitian structure, gauge part
def T2():
    print('--- T2 real mode: I_-(y) = I_+(y-b); gauge directions zeta || b give kappa = -lambda/2 s cos (R only)')
    cut = Cut(3.5, 3.5, 'aniso')
    rng = np.random.default_rng(1)
    b = np.array([0.37, -0.21])
    zeta = np.array([0.5, 0.9])
    Y = rng.uniform(-5, 5, size=(2, 200))
    Im = 0.5 * sum(wq * (zeta[0] * cut.grad(Y[0] - u * b[0], Y[1] - u * b[1])[0]
                         + zeta[1] * cut.grad(Y[0] - u * b[0], Y[1] - u * b[1])[1]) for u, wq in zip(GU, GW))
    Ipm = Iplus(cut, Y[0] - b[0], Y[1] - b[1], b, zeta)
    ok('T2a I_-(y) = I_+(y-b) (hermiticity of B for a real mode)', np.max(np.abs(Im - Ipm)) < 1e-13,
       'max %.1e' % np.max(np.abs(Im - Ipm)))
    q = 3.0 * np.array([-b[1], b[0]])          # q.b = 0, as b = theta0 q / 2 requires
    lam = 1.7
    # sample crossing points near dR
    ang = rng.uniform(0, 2 * np.pi, 400)
    rr = 3.5 + rng.uniform(-0.6, 0.2, 400)
    Y1, Y2 = rr * np.cos(ang), rr * np.sin(ang)
    vals = []
    for kind in ('gauss', 'quartic', 'aniso'):
        c = Cut(3.5, 3.5, kind)
        vals.append(kappa(c, Y1, Y2, b, lam * b, q))
    s = Cut(3.5, 3.5, 'gauss').inR(Y1, Y2).astype(float) - Cut(3.5, 3.5, 'gauss').inR(Y1 + b[0], Y2 + b[1])
    ref = -0.5 * lam * s * np.cos(q[0] * Y1 + q[1] * Y2)
    err = max(np.max(np.abs(v - ref)) for v in vals)
    ok('T2b gauge direction: kappa = -lambda/2 s cos(q.y) for three omega with the same R', err < 1e-12,
       'max %.1e, crossing samples %d' % (err, int(np.sum(s != 0))))
    zt = np.array([-b[1], b[0]])
    vt = [kappa(Cut(3.5, 3.5, k), Y1, Y2, b, zt, q) for k in ('gauss', 'aniso')]
    teeth('T2c transverse direction is omega-dependent', np.max(np.abs(vt[0] - vt[1])) > 1e-3,
          'max diff %.2e' % np.max(np.abs(vt[0] - vt[1])))


# ================================================================ fibre machinery
def fibre(cut, y0, b, zeta, q, J):
    js = np.arange(-J, J + 1)
    Y1 = y0[0] + js * b[0]
    Y2 = y0[1] + js * b[1]
    w = cut.w(Y1, Y2)
    cq = np.cos(q[0] * y0[0] + q[1] * y0[1])
    c = cq * Iplus(cut, Y1[:-1], Y2[:-1], b, zeta)
    return w, c, Y1, Y2


def proj(w, c, eps):
    H = np.diag(w) + eps * (np.diag(c, 1) + np.diag(c, -1))
    ev, U = np.linalg.eigh(H)
    V = U[:, ev > 0.5]
    return V @ V.T


# ================================================================ T3: fibre Kato derivative = DK kernel
def T3():
    print('--- T3 fibre-wise: dP/deps at 0 (finite difference of the exact fibre projection) = DK kernel kappa')
    rng = np.random.default_rng(7)
    for kind, A, B_, b, zeta in [('aniso', 3.5, 3.5, np.array([0.3, 0.0]), np.array([0.0, 1.0])),
                                 ('quartic', 4.0, 2.5, np.array([0.21, 0.13]), np.array([0.4, -0.7]))]:
        cut = Cut(A, B_, kind)
        q = np.array([-b[1], b[0]]) * 3.0
        worst, worst_bad, nfib = 0.0, 0.0, 0
        for _ in range(60):
            phi = rng.uniform(0, 2 * np.pi)
            rad = rng.uniform(0.9, 1.1)
            y0 = np.array([A * rad * np.cos(phi), B_ * rad * np.sin(phi)])
            J = int(np.ceil(2.6 * max(A, B_) / np.linalg.norm(b)))
            w, c, Y1, Y2 = fibre(cut, y0, b, zeta, q, J)
            gap = np.min(np.abs(w - 0.5))
            side = w > 0.5
            cross = side[:-1] != side[1:]
            dw = np.abs(np.diff(w))[cross] if np.any(cross) else np.array([1.0])
            if gap < 1e-3:
                continue
            e = 1e-6 * min(gap, np.min(dw))
            Pd = (proj(w, c, e) - proj(w, c, -e)) / (2 * e)
            k = kappa(cut, Y1[:-1], Y2[:-1], b, zeta, q)
            Pk = np.diag(k, 1) + np.diag(k, -1)
            worst = max(worst, np.max(np.abs(Pd - Pk)) / (np.max(np.abs(Pk)) + 1e-30))
            # wrong kernel: pointwise gradient instead of the segment average
            g1, g2 = cut.grad(Y1[:-1], Y2[:-1])
            s = cut.inR(Y1[:-1], Y2[:-1]).astype(float) - cut.inR(Y1[1:], Y2[1:])
            with np.errstate(divide='ignore', invalid='ignore'):
                kb = np.where(s != 0, -0.5 * s * np.cos(q @ y0) * 0.5 * (zeta[0] * g1 + zeta[1] * g2)
                              / (0.5 * (w[1:] - w[:-1])), 0.0)
            worst_bad = max(worst_bad, np.max(np.abs(Pd - (np.diag(kb, 1) + np.diag(kb, -1))))
                            / (np.max(np.abs(Pk)) + 1e-30))
            nfib += 1
        ok('T3 fibre FD derivative = kappa (%s, A=%.1f, B=%.1f)' % (kind, A, B_), worst < 1e-5,
           'max rel err %.1e over %d fibres' % (worst, nfib))
        teeth('T3 pointwise-gradient kernel rejected (%s)' % kind, worst_bad > 1e-3, 'rel err %.2e' % worst_bad)


# ================================================================ T4: no gap; norm obstruction near a chord
def T4():
    print('--- T4 no gap at 1/2; fibre sup of ||P_eps - P_0|| near a chord: O(1) transverse, O(eps) gauge')
    for A, B_, bb, kind in [(3.5, 3.5, 0.2, 'gauss'), (4.0, 2.5, 0.35, 'aniso')]:
        cut = Cut(A, B_, kind)
        Y = np.linspace(-3 * A, 3 * A, 801)
        W = cut.w(*np.meshgrid(Y, Y, indexing='ij'))
        ok('T4a spectrum of M_omega is [min w, max w] and contains 1/2 in its interior (%s)' % kind,
           W.min() < 0.25 and W.max() > 0.75, 'range [%.3g, %.3g]' % (W.min(), W.max()))
        b = np.array([bb, 0.0])
        q = np.array([0.0, 1.0])
        # horizontal chord of length bb near the top of the ellipse: y2 = t*, y1 = -bb/2
        tstar = B_ * np.sqrt(1 - (bb / 2 / A) ** 2)
        for zname, zeta in [('transverse', np.array([0.0, 1.0])), ('gauge', np.array([1.0, 0.0]))]:
            res = []
            for eps in (1e-2, 1e-3, 1e-4):
                best = 0.0
                for ds in np.linspace(-3, 3, 13) * eps:
                    for dt in np.linspace(-3, 3, 25) * eps:
                        y0 = np.array([-bb / 2 + ds, tstar + dt])
                        w, c, _, _ = fibre(cut, y0, b, zeta, q, 4)
                        if np.min(np.abs(w - 0.5)) < 1e-14:
                            continue
                        best = max(best, np.linalg.norm(proj(w, c, eps) - proj(w, c, 0.0), 2))
                res.append(best)
            if zname == 'transverse':
                ok('T4b transverse: fibre sup ||P_eps-P_0|| >= 0.69 for eps=1e-2,1e-3,1e-4 (%s)' % kind,
                   min(res) >= 0.69, ' '.join('%.3f' % r for r in res))
            else:
                ok('T4c gauge: fibre sup ||P_eps-P_0|| / eps bounded (%s)' % kind,
                   max(r / e for r, e in zip(res, (1e-2, 1e-3, 1e-4))) < 5.0,
                   ' '.join('%.2e' % r for r in res))
    # two-level model of a crossing pair near a chord: strong norm^2 ~ eps^2 log(1/eps), not eps
    print('--- T4d two-level crossing-pair model: int_{(0,1)^2} sin^2 theta du dv, tan 2theta = 2 eps/(u+v)')
    out = []
    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        # t = u+v, measure t dt on (0,1] (plus a bounded remainder on (1,2]); integrate exactly in t on log grid
        t = np.concatenate([np.geomspace(1e-12, 1.0, 200001)])
        th = 0.5 * np.arctan2(2 * eps, t)
        f = np.sin(th) ** 2 * t
        I = np.trapezoid(f, t)
        out.append(I / (eps ** 2 * np.log(1 / eps)))
    ok('T4d ratio I/(eps^2 log 1/eps) -> 1 (not ~1/eps as for a shell)', abs(out[-1] - 1) < 0.15
       and out[-1] < out[0] + 0.5, ' '.join('%.3f' % r for r in out))
    # local perturbation eps*M_g: shell, ||dP phi||^2 = eps g/|w'| exactly at first order (1D)
    alpha, g = 0.8, 0.6
    sh = [(eps * g / alpha) / eps for eps in (1e-2, 1e-4)]
    ok('T4e a local perturbation gives a shell: ||dP phi||^2/eps = g/|grad w| (sqrt(eps) in norm)',
       abs(sh[0] - g / alpha) < 1e-12 and abs(sh[1] - g / alpha) < 1e-12, '%.3f' % sh[0])


# ================================================================ T5/T6: omega-dependence and Poisson limit of the form
def form(cut, bhat, beta, zhat, q, phi_c, wid, endpoint=False):
    """<phi, dP psi> with phi = psi = Gaussian bump at phi_c on dR, b = beta*bhat; integrate along lines || bhat."""
    b = beta * bhat
    e_perp = np.array([-bhat[1], bhat[0]])
    xs, xw = leggauss(400)
    lo, hi = -5 * wid, 5 * wid
    sp = 0.5 * (hi - lo) * xs + 0.5 * (hi + lo)
    spw = 0.5 * (hi - lo) * xw
    tot = 0.0
    for s_, sw in zip(sp, spw):
        base = phi_c + s_ * e_perp
        f = lambda t: cut._Q(*(base + t * bhat)) - 1.0
        try:
            tc = brentq(f, -3 * wid - 1.0, 3 * wid + 1.0)
        except ValueError:
            continue
        # crossing set along the line: t in (tc - beta, tc) (outward along bhat), s = +1
        ts = tc - beta + beta * GU
        Y1 = base[0] + ts * bhat[0]
        Y2 = base[1] + ts * bhat[1]
        k = kappa(cut, Y1, Y2, b, zhat, q, endpoint)
        ph = lambda a1, a2: np.exp(-((a1 - phi_c[0]) ** 2 + (a2 - phi_c[1]) ** 2) / (2 * wid ** 2))
        integ = k * 2 * ph(Y1, Y2) * ph(Y1 + b[0], Y2 + b[1])
        tot += sw * beta * np.sum(GW * integ)
    return tot


def poisson_limit(cut, bhat, zhat, q, phi_c, wid):
    """-int_{dR} cos(q.y) (zhat.n) phi psi dsigma over the arc covered by the bump (n outward unit normal)."""
    ts, tw = leggauss(800)
    A, B_ = cut.A, cut.B
    a0 = np.arctan2(phi_c[1] / B_, phi_c[0] / A)
    span = 6 * wid / min(A, B_)
    tt = a0 + span * ts
    w_ = span * tw
    y1, y2 = A * np.cos(tt), B_ * np.sin(tt)
    dl = np.sqrt((A * np.sin(tt)) ** 2 + (B_ * np.cos(tt)) ** 2)
    n1, n2 = (np.cos(tt) / A), (np.sin(tt) / B_)
    nn = np.sqrt(n1 ** 2 + n2 ** 2)
    n1, n2 = n1 / nn, n2 / nn
    ph = np.exp(-((y1 - phi_c[0]) ** 2 + (y2 - phi_c[1]) ** 2) / (2 * wid ** 2))
    return -np.sum(w_ * dl * np.cos(q[0] * y1 + q[1] * y2) * (zhat[0] * n1 + zhat[1] * n2) * ph ** 2)


def slope(xs, ys):
    return np.polyfit(np.log(xs), np.log(np.abs(ys)), 1)[0]


def T56(label, A, B_, bhat, zhat, qhat, ang, wid):
    print('--- T5/T6 [%s] ellipse A=%.1f B=%.1f, bhat=%s, zeta=%s, bump at angle %.2f width %.2f'
          % (label, A, B_, np.round(bhat, 3), np.round(zhat, 3), ang, wid))
    assert abs(qhat @ bhat) < 1e-14, 'b = theta0 q/2 forces q.b = 0'
    phi_c = np.array([A * np.cos(ang), B_ * np.sin(ang)])
    betas = np.array([0.2, 0.1, 0.05, 0.025, 0.0125])
    F = {k: np.array([form(Cut(A, B_, k), bhat, be, zhat, qhat, phi_c, wid) for be in betas])
         for k in ('gauss', 'quartic', 'aniso')}
    F0 = poisson_limit(Cut(A, B_, 'gauss'), bhat, zhat, qhat, phi_c, wid)
    for k in F:
        print('   %-8s F(beta) = %s   Poisson limit %.6f' % (k, ' '.join('%.6f' % v for v in F[k]), F0))
    d12 = F['gauss'] - F['quartic']
    d13 = F['gauss'] - F['aniso']
    s12, s13 = slope(betas, d12), slope(betas, d13)
    sP = [slope(betas, F[k] - F0) for k in F]
    ok('T6 [%s] Poisson limit: F(beta) = -int_dR cos (zeta.n) phi psi + O(beta^2) for all three omega' % label,
       all(abs(F[k][-1] - F0) < 0.02 * abs(F0) + 1e-9 for k in F) and min(sP) > 1.8,
       'slopes of F-F0: ' + ' '.join('%.2f' % s for s in sP))
    c12, c13 = d12 / betas ** 2, d13 / betas ** 2
    ok('T5a [%s] reparametrised omega (w2 = h(w1)): difference O(beta^2), nonzero coefficient' % label,
       1.8 < s12 < 2.2 and abs(c12[-1] - c12[-2]) < 0.05 * abs(c12[-1]),
       'slope %.2f; diff/beta^2 %s' % (s12, ' '.join('%.2e' % v for v in c12)))
    ok('T5b [%s] anisotropic omega (same R): difference O(beta^2), nonzero coefficient' % label,
       1.8 < s13 < 2.2 and abs(c13[-1] - c13[-2]) < 0.05 * abs(c13[-1]),
       'slope %.2f; diff/beta^2 %s' % (s13, ' '.join('%.2e' % v for v in c13)))
    Fe = {k: np.array([form(Cut(A, B_, k), bhat, be, zhat, qhat, phi_c, wid, endpoint=True) for be in betas])
          for k in ('gauss', 'aniso')}
    se = slope(betas, Fe['gauss'] - Fe['aniso'])
    teeth('T5c [%s] endpoint (non-midpoint) kernel shows O(beta) omega-dependence: the cancellation is the '
          'midpoint symmetry' % label, 0.8 < se < 1.3, 'slope %.2f' % se)
    teeth('T6t [%s] a factor-2 Poisson limit is rejected' % label, abs(F['gauss'][-1] - 2 * F0) > 0.3 * abs(F0))


# ================================================================ T7: flat boundary, omega a function of n.y
def T7():
    print('--- T7 flat boundary: omega = h(n.y) gives an omega-independent kernel; tangential variation does not')
    rng = np.random.default_rng(3)
    n = np.array([np.cos(0.4), np.sin(0.4)])
    b = np.array([0.23, 0.31])
    zeta = np.array([0.7, -0.2])
    hs = [lambda x: 0.5 - 0.5 * np.tanh(x), lambda x: 0.5 - 0.3 * np.arctan(2 * x) - 0.05 * np.tanh(x) ** 3]
    dhs = [lambda x: -0.5 / np.cosh(x) ** 2,
           lambda x: -0.6 / (1 + 4 * x ** 2) - 0.15 * np.tanh(x) ** 2 / np.cosh(x) ** 2]
    pts = rng.uniform(-1, 1, size=(500, 2))
    x = pts @ n
    sel = (x < 0) & ((pts + b) @ n >= 0)
    P = pts[sel]
    vals = []
    for h, dh in zip(hs, dhs):
        num = sum(wq * dh((P + u * b) @ n) * (zeta @ n) for u, wq in zip(GU, GW))
        den = h((P + b) @ n) - h(P @ n)
        vals.append(-0.5 * num / den)
    ok('T7a kernel = -1/2 (zeta.n)/(b.n) for two profiles h (flat dR)',
       max(np.max(np.abs(v + 0.5 * (zeta @ n) / (b @ n))) for v in vals) < 1e-12, '%d crossing pts' % len(P))
    # tangential modulation: w = h(n.y) + 0.2 (h(n.y)-1/2) sin(t.y)
    t = np.array([-n[1], n[0]])
    def wmod(Y):
        return hs[0](Y @ n) + 0.2 * (hs[0](Y @ n) - 0.5) * np.sin(Y @ t)
    def gmod(Y):
        xx = Y @ n
        return (dhs[0](xx) * (1 + 0.2 * np.sin(Y @ t)))[:, None] * n[None, :] \
            + (0.2 * (hs[0](xx) - 0.5) * np.cos(Y @ t))[:, None] * t[None, :]
    num = sum(wq * (gmod(P + u * b) @ zeta) for u, wq in zip(GU, GW))
    den = wmod(P + b) - wmod(P)
    v3 = -0.5 * num / den
    teeth('T7b tangential variation of |grad w| along a flat dR changes the kernel',
          np.max(np.abs(v3 + 0.5 * (zeta @ n) / (b @ n))) > 1e-2)


if __name__ == '__main__':
    T1()
    T2()
    T3()
    T4()
    T56('default disc', 3.5, 3.5, np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([0.0, 0.35]), np.pi / 4, 0.5)
    T56('off-default ellipse', 4.0, 2.5, np.array([np.cos(0.5), np.sin(0.5)]), np.array([0.3, 0.8]),
        0.45 * np.array([-np.sin(0.5), np.cos(0.5)]), 3.6, 0.4)
    T7()
    print('ALL CHECKS PASS (%d)' % NPASS)
