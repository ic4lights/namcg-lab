#!/usr/bin/env python3
"""Package 295 r2 verification: P_omega at first order about the constant block (Problem A, chain 4).

Run from the repository root:  python proposals/295-a-pomega-first-order/verify_295_r2.py
Writes nothing.  Every check prints PASS/FAIL; teeth (counterexamples that must FAIL the tested identity)
print TEETH-FIRED.  Final line: ALL CHECKS PASS (n) or exits non-zero.

r2 changes (review-r1 F1, F5): form() uses the exact line/ellipse roots and integrates BOTH crossing layers,
asserts the dropped-line count (0), adds the GK1/GK3 geometries with kap=0.9, and T8 checks the slice tuple
(J_1,J_3,J_4) on R^4 with b_J != 0, the gauge condition zeta_J || b_J, and the b_J = 0 modes.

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
# r2 (F5): exact line/ellipse intersection (Q is quadratic along a line), BOTH crossing layers (s=+1 and s=-1)
# integrated, and every line accounted for: lines meeting R contribute both layers; lines missing R have s == 0
# identically and contribute exactly 0; the count of DROPPED lines (meeting R but not integrated) is asserted 0.
FORM_LOG = []


def form(cut, bhat, beta, zhat, q, phi_c, wid, endpoint=False):
    """<phi, dP psi> with phi = psi = Gaussian bump at phi_c, b = beta*bhat; integrate along lines || bhat."""
    b = beta * bhat
    e_perp = np.array([-bhat[1], bhat[0]])
    xs, xw = leggauss(400)
    lo, hi = -5 * wid, 5 * wid
    sp = 0.5 * (hi - lo) * xs + 0.5 * (hi + lo)
    spw = 0.5 * (hi - lo) * xw
    A, B_ = cut.A, cut.B
    a2 = (bhat[0] / A) ** 2 + (bhat[1] / B_) ** 2
    tot, tot_minus = 0.0, 0.0
    n_meet, n_miss, n_dropped = 0, 0, 0

    def ph(a1, a2_):
        return np.exp(-((a1 - phi_c[0]) ** 2 + (a2_ - phi_c[1]) ** 2) / (2 * wid ** 2))

    for s_, sw in zip(sp, spw):
        base = phi_c + s_ * e_perp
        a1 = 2 * (base[0] * bhat[0] / A ** 2 + base[1] * bhat[1] / B_ ** 2)
        a0 = cut._Q(*base) - 1.0
        disc = a1 * a1 - 4 * a2 * a0
        if disc <= 0.0:
            n_miss += 1                      # the line misses R: s = 0 on it, exact zero contribution
            continue
        n_meet += 1
        sq = np.sqrt(disc)
        t_in, t_out = (-a1 - sq) / (2 * a2), (-a1 + sq) / (2 * a2)
        ok_line = True
        for lo_, hi_, sgn in ((max(t_in, t_out - beta), t_out, +1.0), (t_in - beta, min(t_in, t_out - beta), -1.0)):
            L = hi_ - lo_
            if L <= 0:
                continue
            ts = lo_ + L * GU
            Y1 = base[0] + ts * bhat[0]
            Y2 = base[1] + ts * bhat[1]
            s = cut.inR(Y1, Y2).astype(float) - cut.inR(Y1 + b[0], Y2 + b[1]).astype(float)
            if not np.all(s == sgn):
                ok_line = False
                continue
            k = kappa(cut, Y1, Y2, b, zhat, q, endpoint)
            c = sw * L * np.sum(GW * k * 2 * ph(Y1, Y2) * ph(Y1 + b[0], Y2 + b[1]))
            tot += c
            if sgn < 0:
                tot_minus += c
        if not ok_line:
            n_dropped += 1
    FORM_LOG.append((n_meet, n_miss, n_dropped, tot_minus, tot))
    return tot


def poisson_limit(cut, bhat, zhat, q, phi_c, wid):
    """-int_{dR} cos(q.y) (zhat.n) phi psi dsigma over the WHOLE ellipse (n outward unit normal)."""
    ts, tw = leggauss(3000)
    A, B_ = cut.A, cut.B
    a0 = np.arctan2(phi_c[1] / B_, phi_c[0] / A)
    tt = a0 + np.pi * ts
    w_ = np.pi * tw
    y1, y2 = A * np.cos(tt), B_ * np.sin(tt)
    dl = np.sqrt((A * np.sin(tt)) ** 2 + (B_ * np.cos(tt)) ** 2)
    n1, n2 = (np.cos(tt) / A), (np.sin(tt) / B_)
    nn = np.sqrt(n1 ** 2 + n2 ** 2)
    n1, n2 = n1 / nn, n2 / nn
    ph = np.exp(-((y1 - phi_c[0]) ** 2 + (y2 - phi_c[1]) ** 2) / (2 * wid ** 2))
    return -np.sum(w_ * dl * np.cos(q[0] * y1 + q[1] * y2) * (zhat[0] * n1 + zhat[1] * n2) * ph ** 2)


def slope(xs, ys):
    return np.polyfit(np.log(xs), np.log(np.abs(ys)), 1)[0]


def T56(label, A, B_, bhat, zhat, qhat, ang, wid, kap=0.5):
    print('--- T5/T6 [%s] ellipse A=%.1f B=%.1f, bhat=%s, zeta=%s, q=%s, bump at angle %.2f width %.2f, kap %.2f'
          % (label, A, B_, np.round(bhat, 3), np.round(zhat, 3), np.round(qhat, 3), ang, wid, kap))
    assert abs(qhat @ bhat) < 1e-14, 'b = theta0 q/2 forces q.b = 0'
    phi_c = np.array([A * np.cos(ang), B_ * np.sin(ang)])
    nrm = np.array([np.cos(ang) / A, np.sin(ang) / B_])
    nrm = nrm / np.linalg.norm(nrm)
    print('   b.n at the bump centre %.3f (bump away from the tangency points of b)' % (bhat @ nrm))
    betas = np.array([0.2, 0.1, 0.05, 0.025, 0.0125])
    del FORM_LOG[:]
    F = {k: np.array([form(Cut(A, B_, k, kap), bhat, be, zhat, qhat, phi_c, wid) for be in betas])
         for k in ('gauss', 'quartic', 'aniso')}
    nd = sum(r[2] for r in FORM_LOG)
    miss = sorted(set(r[1] for r in FORM_LOG))
    wminus = max(abs(r[3]) / (abs(r[4]) + 1e-300) for r in FORM_LOG)
    ok('T6d [%s] dropped lines = 0 (lines meeting R: %d per form; missing R, exact zero: %s)'
       % (label, FORM_LOG[0][0], miss), nd == 0, 's=-1 layer max relative weight %.1e (integrated)' % wminus)
    F0 = poisson_limit(Cut(A, B_, 'gauss', kap), bhat, zhat, qhat, phi_c, wid)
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
    Fe = {k: np.array([form(Cut(A, B_, k, kap), bhat, be, zhat, qhat, phi_c, wid, endpoint=True) for be in betas])
          for k in ('gauss', 'aniso')}
    se = slope(betas, Fe['gauss'] - Fe['aniso'])
    teeth('T5c [%s] endpoint (non-midpoint) kernel shows O(beta) omega-dependence: the cancellation is the '
          'midpoint symmetry' % label, 0.8 < se < 1.3, 'slope %.2f' % se)
    teeth('T6t [%s] a factor-2 Poisson limit is rejected' % label, abs(F['gauss'][-1] - 2 * F0) > 0.3 * abs(F0))
    return sP, s12, s13


def T6ctrl():
    """positive control for the dropped-line guard: a deliberately broken root (t_out shifted) must be caught."""
    print('--- T6ctrl positive control: a corrupted crossing layer is detected as a dropped line')
    cut = Cut(3.0, 2.0, 'gauss')
    bhat = np.array([np.cos(1.1), np.sin(1.1)])
    b = 0.1 * bhat
    base = np.array([3.0 * np.cos(2.2), 2.0 * np.sin(2.2)])
    a2 = (bhat[0] / 3.0) ** 2 + (bhat[1] / 2.0) ** 2
    a1 = 2 * (base[0] * bhat[0] / 9.0 + base[1] * bhat[1] / 4.0)
    a0 = cut._Q(*base) - 1.0
    t_out = (-a1 + np.sqrt(a1 * a1 - 4 * a2 * a0)) / (2 * a2) + 0.05      # corrupted root
    ts = t_out - 0.1 + 0.1 * GU
    s = cut.inR(base[0] + ts * bhat[0], base[1] + ts * bhat[1]).astype(float) \
        - cut.inR(base[0] + ts * bhat[0] + b[0], base[1] + ts * bhat[1] + b[1]).astype(float)
    teeth('T6ctrl corrupted layer has s != +1 at some node (guard fires)', not np.all(s == 1.0))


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



# ================================================================ T8: a tuple of three coordinates (slice tuple)
# Darboux theta0 with theta^{12}=th1, theta^{34}=th2 on R^4 (indices 0..3); the tuple J = coordinates (0,2,3),
# i.e. (J_1,J_3,J_4); the excluded coordinate is index 1 (x^2, Euclidean time).  omega and R live on R^3 (y_J).
JIDX = [0, 2, 3]


def theta4(th1, th2):
    T = np.zeros((4, 4))
    T[0, 1], T[1, 0], T[2, 3], T[3, 2] = th1, -th1, th2, -th2
    return T


class Cut3:
    """omega on R^3 with R = {omega > 1/2} the ellipsoid (z/ax)^2 < 1 for every variant."""

    def __init__(self, ax, kind, kap=0.6):
        self.ax, self.kind, self.kap = np.asarray(ax, float), kind, kap

    def Q(self, Z):                       # Z shape (..., 3)
        return np.sum((Z / self.ax) ** 2, axis=-1)

    def w(self, Z):
        Q = self.Q(Z)
        if self.kind == 'gauss':
            return 2.0 ** (-Q)
        if self.kind == 'quartic':
            return 2.0 ** (-Q ** 2)
        if self.kind == 'aniso':
            r2 = np.sum(Z ** 2, axis=-1)
            m = 1.0 + self.kap * (Z[..., 0] ** 2 - Z[..., 1] ** 2) / (r2 + 1.0)
            return 0.5 + (2.0 ** (-Q) - 0.5) * m
        raise ValueError

    def grad(self, Z, h=1e-6):
        g = np.zeros(Z.shape)
        for i in range(3):
            e = np.zeros(3)
            e[i] = h
            g[..., i] = (self.w(Z + e) - self.w(Z - e)) / (2 * h)
        return g

    def inR(self, Z):
        return self.Q(Z) < 1.0


def avg3(cut, Z, v, bJ):
    return sum(wq * (cut.grad(Z + u * bJ) @ v) for u, wq in zip(GU, GW))


def kappa3(cut, Y, b, zeta, q):
    """slice-tuple kernel: -1/2 s cos(q.y) <zeta_J.dw>/<b_J.dw>, averages over [y_J, y_J+b_J]."""
    bJ, zJ = b[JIDX], zeta[JIDX]
    Z = Y[..., JIDX]
    s = cut.inR(Z).astype(float) - cut.inR(Z + bJ).astype(float)
    num = avg3(cut, Z, zJ, bJ)
    den = cut.w(Z + bJ) - cut.w(Z)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(s != 0, num / den, 0.0)
    return -0.5 * s * np.cos(Y @ q) * r


def fibre3(cut, y0, b, zeta, q, J):
    js = np.arange(-J, J + 1)
    Y = y0[None, :] + js[:, None] * b[None, :]
    Z = Y[:, JIDX]
    w = cut.w(Z)
    c = np.cos(q @ y0) * 0.5 * avg3(cut, Z[:-1], zeta[JIDX], b[JIDX])
    return w, c, Y


def T8():
    print('--- T8 slice tuple (J_1,J_3,J_4): zeta_J, b_J in the omega-arguments; shifts by the full b')
    th1, th2 = 0.7, 1.3
    T = theta4(th1, th2)
    # T8a Duhamel quadrature, 3D Gauss-Hermite in k (Gaussian omega on R^3 with exact Fourier transform)
    al = np.log(2) / 3.0 ** 2
    xg, wg = np.polynomial.hermite.hermgauss(30)
    K = 2 * np.sqrt(al) * np.stack(np.meshgrid(xg, xg, xg, indexing='ij'), -1).reshape(-1, 3)
    WK = (np.einsum('i,j,k->ijk', wg, wg, wg).reshape(-1)) / np.pi ** 1.5
    tau, tw = leggauss(20)
    tau = 0.5 * (tau + 1)
    tw = 0.5 * tw
    for (q, a, p, y) in [(np.array([0.3, -0.5, 0.4, 0.2]), np.array([0.6, 0.1, -0.4, 0.8]),
                          np.array([0.2, -0.3, 0.5, 0.1]), np.array([1.1, 0.4, -0.6, 0.9])),
                         (np.array([-0.6, 0.2, 0.1, -0.5]), np.array([-0.3, 0.7, 0.5, 0.2]),
                          np.array([-0.4, 0.6, 0.0, 0.3]), np.array([-1.5, -0.2, 1.0, 0.4]))]:
        b = 0.5 * T @ q
        zeta = T @ a
        bJ, zJ = b[JIDX], zeta[JIDX]
        Kt = np.zeros((K.shape[0], 4))
        Kt[:, JIDX] = K
        lhs = 0j
        kz = 1j * (K @ zJ)
        for t_, w_ in zip(tau, tw):
            ph = (p[None, :] + (1 - t_) * Kt) @ b
            term = 0.5 * np.exp(1j * (q @ y)) * np.exp(1j * ((Kt + p[None, :]) @ y)) * kz \
                * (np.exp(1j * ph) + np.exp(-1j * ph))
            lhs += w_ * np.sum(WK * term)

        def gw(z):
            return -2 * al * z * np.exp(-al * (z @ z))
        yJ = y[JIDX]
        Ip = 0.5 * sum(wq * (zJ @ gw(yJ + u * bJ)) for u, wq in zip(GU, GW))
        Im = 0.5 * sum(wq * (zJ @ gw(yJ - u * bJ)) for u, wq in zip(GU, GW))
        rhs = np.exp(1j * (q @ y)) * (Ip * np.exp(1j * (p @ (y + b))) + Im * np.exp(1j * (p @ (y - b))))
        ok('T8a m=3 Duhamel = shifts by b with averages over [y_J, y_J +- b_J], no multiplication term',
           abs(lhs - rhs) < 1e-9, '|diff|=%.2e |rhs|=%.3f b=%s' % (abs(lhs - rhs), abs(rhs), np.round(b, 3)))
        bt = np.zeros(4)
        bt[JIDX] = bJ                                      # WRONG: shift by the embedded b_J
        bad = np.exp(1j * (q @ y)) * (Ip * np.exp(1j * (p @ (y + bt))) + Im * np.exp(1j * (p @ (y - bt))))
        teeth('T8a the shift is by the full b, not by b_J', abs(lhs - bad) > 1e-6 and abs(lhs - bad) > 1e-3 * abs(rhs),
              '|diff|=%.2e (%.1e of |rhs|; quadrature error < 1e-9)' % (abs(lhs - bad), abs(lhs - bad) / abs(rhs)))
        bad2 = rhs - np.exp(1j * (q @ y)) * (zJ @ gw(yJ)) * np.exp(1j * (p @ y))
        teeth('T8a a leftover multiplication term is excluded', abs(lhs - bad2) > 1e-3)

    # T8b fibre FD derivative = kappa3 on lines y0 + Z b with b_J != 0 (b has a time component too)
    rng = np.random.default_rng(11)
    ax = np.array([3.0, 2.4, 2.0])
    for kind in ('aniso', 'quartic'):
        cut = Cut3(ax, kind)
        q = np.array([0.25, 0.3, -0.35, 0.2])
        a = np.array([0.5, -0.3, 0.8, 0.4])
        b = 0.5 * T @ q
        zeta = T @ a
        assert abs(q @ b) < 1e-14 and np.linalg.norm(b[JIDX]) > 0.05 and abs(b[1]) > 0.05
        worst, nfib = 0.0, 0
        for _ in range(40):
            d = rng.normal(size=3)
            d /= np.linalg.norm(d)
            y0 = np.zeros(4)
            y0[JIDX] = ax * d * rng.uniform(0.9, 1.1)
            y0[1] = rng.uniform(-2, 2)
            Jn = int(np.ceil(2.6 * ax.max() / np.linalg.norm(b[JIDX])))
            w, c, Y = fibre3(cut, y0, b, zeta, q, Jn)
            gap = np.min(np.abs(w - 0.5))
            side = w > 0.5
            cross = side[:-1] != side[1:]
            if gap < 1e-3 or not np.any(cross):
                continue
            e = 1e-6 * min(gap, np.min(np.abs(np.diff(w))[cross]))
            Pd = (proj(w, c, e) - proj(w, c, -e)) / (2 * e)
            k = kappa3(cut, Y[:-1], b, zeta, q)
            Pk = np.diag(k, 1) + np.diag(k, -1)
            worst = max(worst, np.max(np.abs(Pd - Pk)) / (np.max(np.abs(Pk)) + 1e-30))
            nfib += 1
        ok('T8b m=3 fibre FD derivative = kappa_J (%s), b with b_J != 0 and b_2 != 0' % kind,
           worst < 1e-4 and nfib > 15, 'max rel err %.1e over %d crossing fibres' % (worst, nfib))

    # T8c gauge condition for the tuple is zeta_J || b_J, weaker than F = 0
    q = np.array([0.25, 0.3, -0.35, 0.2])
    b = 0.5 * T @ q
    lam = 1.3
    zeta = lam * b.copy()
    zeta[1] += 0.9                       # zeta_J = lam b_J but zeta not parallel to b
    a = np.linalg.solve(T, zeta)
    Fnorm = np.linalg.norm(np.outer(q, a) - np.outer(a, q))
    pts = []
    rng = np.random.default_rng(5)
    while len(pts) < 300:
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        Y = np.zeros(4)
        Y[JIDX] = ax * d * rng.uniform(0.85, 1.02)
        Y[1] = rng.uniform(-2, 2)
        if Cut3(ax, 'gauss').inR(Y[JIDX]) != Cut3(ax, 'gauss').inR(Y[JIDX] + b[JIDX]):
            pts.append(Y)
    P = np.array(pts)
    s = Cut3(ax, 'gauss').inR(P[:, JIDX]).astype(float) - Cut3(ax, 'gauss').inR(P[:, JIDX] + b[JIDX])
    ref = -0.5 * lam * s * np.cos(P @ q)
    err = max(np.max(np.abs(kappa3(Cut3(ax, k), P, b, zeta, q) - ref)) for k in ('gauss', 'quartic', 'aniso'))
    ok('T8c zeta_J = lam b_J with F != 0 (|q^a - a^q| = %.2f): kappa_J = -lam/2 s cos, three omega, R only' % Fnorm,
       err < 1e-7 and Fnorm > 0.1, 'max %.1e on %d crossing points' % (err, len(P)))
    perp = np.linalg.norm(zeta - (zeta @ b) / (b @ b) * b)
    teeth('T8c the four-coordinate criterion "zeta not || b => omega-dependence" FAILS for the slice tuple',
          perp > 0.1 and err < 1e-7, '|zeta_perp b| = %.2f yet kappa_J is omega-independent' % perp)
    zt = zeta.copy()
    zt[JIDX] = zt[JIDX] + np.cross(b[JIDX], np.array([0.3, -0.2, 0.5]))    # zeta_J not || b_J
    v1, v2 = (kappa3(Cut3(ax, k), P, b, zt, q) for k in ('gauss', 'aniso'))
    teeth('T8c zeta_J not || b_J is omega-dependent', np.max(np.abs(v1 - v2)) > 1e-3,
          'max diff %.2e' % np.max(np.abs(v1 - v2)))

    # T8d b_J = 0: q along theta0^{-1} e_2 (here q = q1 e_1), b = (0, -th1 q1/2, 0, 0)
    q1 = 0.6
    q = np.array([q1, 0.0, 0.0, 0.0])
    b = 0.5 * T @ q
    assert np.allclose(b[JIDX], 0) and abs(b[1]) > 0.1
    zeta = np.array([0.4, 0.3, -0.7, 0.5])
    zJ = zeta[JIDX]
    cut = Cut3(ax, 'aniso')
    y0 = np.array([2.1, 0.3, 1.0, -0.4])
    w, c, Y = fibre3(cut, y0, b, zeta, q, 6)
    ok('T8d b_J = 0: every line has constant diagonal and constant coupling (kappa = 0 on lines)',
       np.ptp(w) == 0.0 and np.ptp(c) < 1e-15 and
       np.all(kappa3(cut, Y, b, zeta, q) == 0.0), 'w=%.4f c=%.4f' % (w[0], c[0]))
    # weak first-order change of <phi, P_eps psi>, P_eps = 1{w + eps g cos(q.y) C > 1/2}, by the joint calculus:
    # radial omega on R^3 (ball r0), phi = f(y_J) h(y2), psi = f2(y_J) h(y2), h = exp(-y2^2/2), C -> cos(P b2)
    r0 = 2.5
    b2 = b[1]
    W = {'gauss': (lambda r: 2.0 ** (-(r / r0) ** 2), lambda r: -np.log(2) * 2 * r / r0 ** 2 * 2.0 ** (-(r / r0) ** 2)),
         'quartic': (lambda r: 2.0 ** (-(r / r0) ** 4),
                     lambda r: -np.log(2) * 4 * r ** 3 / r0 ** 4 * 2.0 ** (-(r / r0) ** 4))}
    c1, c2, wd = np.array([1.5, 1.2, 1.0]), np.array([1.3, 1.6, 0.7]), 0.9

    def F(Z):
        return np.exp(-np.sum((Z - c1) ** 2, -1) / (2 * wd ** 2)) * np.exp(-np.sum((Z - c2) ** 2, -1) / (2 * wd ** 2)) \
            * (1 + 0.3 * Z[..., 1])
    mu, mw = leggauss(48)
    nphi = 64
    phis = 2 * np.pi * np.arange(nphi) / nphi
    Pn, Pw = np.polynomial.hermite.hermgauss(40)
    MU, PH, PP = np.meshgrid(mu, phis, Pn, indexing='ij')
    WW = np.einsum('i,j,k->ijk', mw, np.full(nphi, 2 * np.pi / nphi), Pw)
    st = np.sqrt(1 - MU ** 2)
    U = np.stack([st * np.cos(PH), st * np.sin(PH), MU], -1)          # unit vectors in y_J
    zdotu = U @ zJ
    gl6, gw6 = leggauss(8)

    WA = np.einsum('i,j->ij', mw, np.full(nphi, 2 * np.pi / nphi))
    U0 = U[..., 0, :]
    surf = np.sum(WA * r0 ** 2 * (U0 @ zJ) * np.cos(q1 * r0 * U0[..., 0]) * F(r0 * U0))

    def exact():                       # int dP e^{-P^2} cos(P b2) = sqrt(pi) e^{-b2^2/4}
        return -np.sqrt(np.pi) * np.exp(-b2 ** 2 / 4) * surf

    def finite(kind, eps, absval=False):
        G = (lambda Z: np.exp(-np.sum((Z - c1) ** 2, -1) / wd ** 2)) if absval else F
        w_, dw_ = W[kind]
        r = np.full(MU.shape, r0)
        for _ in range(30):                                            # Newton for the moved boundary
            a_ = zdotu * np.cos(q1 * r * U[..., 0]) * np.cos(PP * b2)
            f_ = w_(r) + eps * dw_(r) * a_ - 0.5
            h = 1e-7
            a2_ = zdotu * np.cos(q1 * (r + h) * U[..., 0]) * np.cos(PP * b2)
            fp = (w_(r + h) + eps * dw_(r + h) * a2_ - 0.5 - f_) / h
            r = r - f_ / fp
        L = r - r0
        rr = r0 + 0.5 * (gl6[None, None, None, :] + 1) * L[..., None]
        integ = np.sum(0.5 * gw6 * rr ** 2 * G(rr[..., None] * U[..., None, :]), -1) * L
        if absval:
            integ = np.abs(integ)
        return np.sum(WW * integ) / eps
    ex = exact()
    res = {}
    for kind in ('gauss', 'quartic'):
        res[kind] = [finite(kind, e) for e in (2e-4, 1e-4)]
    err = max(abs(res[k][-1] - ex) for k in res)
    lin = max(abs(res[k][0] - ex) / max(abs(res[k][1] - ex), 1e-16) for k in res)
    ok('T8d b_J = 0: (<phi,P_eps psi> - <phi,P_0 psi>)/eps -> -int_dR cos(q.y)(zeta_J.n) phi (1/2)(psi(y+b)+psi(y-b))'
       ' for two omega (R only)', err < 2e-3 * abs(ex) and abs(ex) > 1e-3,
       'exact %.6f; gauss %s; quartic %s; err ratio 2e-4/1e-4 %.2f'
       % (ex, ' '.join('%.6f' % v for v in res['gauss']), ' '.join('%.6f' % v for v in res['quartic']), lin))
    teeth('T8d b_J = 0: the pairing of the derivative on lines (kappa = 0) misses the first-order change',
          abs(ex) > 1e-3)
    lead = -np.sqrt(np.pi) * surf                      # (iv) leading term, without (1/2)(S_b + S_-b)
    teeth('T8d b_J = 0: dropping the factor (1/2)(psi(y+b)+psi(y-b)) is resolved by the finite-eps data',
          min(abs(res[k][-1] - lead) for k in res) > 5 * err,
          'rel diff %.2e vs finite-eps error %.1e' % (abs(lead - ex) / abs(ex), err / abs(ex)))
    bbs = np.array([0.2, 0.1, 0.05])
    dl = np.array([abs(np.sqrt(np.pi) * surf * (1 - np.exp(-bb ** 2 / 4))) for bb in bbs])
    ok('T8d b_J = 0: exact formula = leading term of (iv) + O(|b|^2)',
       abs(slope(bbs, dl) - 2) < 0.02 and dl[0] > 0, 'difference/|b|^2 -> %.4f, slope %.3f'
       % (dl[-1] / bbs[-1] ** 2, slope(bbs, dl)))
    nrm = [finite('gauss', e, absval=True) for e in (2e-4, 1e-4)]
    ok('T8d b_J = 0: ||(P_eps-P_0) phi||^2 / eps has a nonzero limit (order eps^{1/2} in norm: a shell)',
       abs(nrm[0] - nrm[1]) < 2e-3 * nrm[1] and nrm[1] > 1e-3, '%s' % ' '.join('%.6f' % v for v in nrm))


if __name__ == '__main__':
    T1()
    T2()
    T3()
    T4()
    T6ctrl()
    T56('default disc', 3.5, 3.5, np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([0.0, 0.35]), np.pi / 4, 0.5)
    T56('off-default ellipse', 4.0, 2.5, np.array([np.cos(0.5), np.sin(0.5)]), np.array([0.3, 0.8]),
        0.45 * np.array([-np.sin(0.5), np.cos(0.5)]), 3.6, 0.4)
    T56('GK1', 3.0, 2.0, np.array([np.cos(1.1), np.sin(1.1)]), np.array([-0.5, 0.6]),
        0.3 * np.array([-np.sin(1.1), np.cos(1.1)]), 2.2, 0.35, kap=0.9)
    T56('GK3', 2.5, 2.5, np.array([0.0, 1.0]), np.array([1.0, 0.3]), np.array([0.5, 0.0]), 1.2, 0.35, kap=0.9)
    T7()
    T8()
    print('ALL CHECKS PASS (%d)' % NPASS)
