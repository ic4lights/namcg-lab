#!/usr/bin/env python3
"""Package 298 verification (slice, momenta, state on the range of P_omega at first order).
Run from the repository root:   python proposals/298-a-pomega-slice-momenta-state/verify_298.py [--offdef]
Sections
  A  line model (Jacobi matrix of omega(J^X) on a line y0+Z b): derivative of P_omega = T_kappa (209 reproduced),
     [J_2, P'] = -b_2 Xi_kappa, and the time-matrix criterion
        [J^X_2, P_eps]'  S_b-coefficient = 1/2 c0 (chi(y+b)-chi(y)) (zeta^2 - b_2 r(y)),
     with teeth (gauge -> 0; zeta_J || b_J non-gauge -> nonzero; b_2=0, zeta^2!=0 -> nonzero; b_2=0=zeta^2 -> 0),
     and J^X_2 = e^{eps Xi'} J_2 e^{-eps Xi'} + O(eps^2), Xi' = zeta^2 c0/(2 b_2) (S - S^T).
  B  b_2 = 0 construction on a periodic 2D lattice slice: Xi = [T_w,1_R] antisymmetric, O orthogonal,
     (O+O) symplectic (teeth: O on fields only; symmetric non-orthogonal map), restricted state on range(O1_RO^T)
     = vacuum of O^T K O on R (exact), symplectic complement = O(R^c), purity, first-order chain rule
     dS = dS|state + dS|cut (teeth: chain rule with a wrong sign / with the cut term dropped fails).
  C  b_2 != 0 on a lattice of (s, t): T_kappa maps slice vectors (t=0) to t=+-b_2 only; slice compression of T_kappa
     is 0 for b_2!=0 and T_kappa for b_2=0 (discontinuity); [Xi_h,1_R] = T_w for the cylinder with b_2!=0.
  D  sympy: area of a closed surface of Pi displaced by eps(V^n n + V^2 e_2): first order has no V^2 term;
     Lie derivative of constant G along x^2-independent V^2 e_2 is P-odd; along V^2 odd in x^2 it vanishes on Pi.
Outputs PASS/FAIL lines and a SUMMARY.  Checks, not proofs.
"""
import sys
import numpy as np
from numpy.linalg import eigh, norm
from scipy.linalg import expm, sqrtm
import sympy as sp

OFFDEF = '--offdef' in sys.argv
RES = []


def check(name, ok, info=''):
    RES.append(bool(ok))
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, info))


# ------------------------------------------------------------------ A: line model
GL_X, GL_W = np.polynomial.legendre.leggauss(40)
GL_X = 0.5 * (GL_X + 1.0)
GL_W = 0.5 * GL_W


def make_omega(kind):
    if kind == 'ellipse':
        A = np.array([[1.0 / 9.0, 0.0], [0.0, 1.0 / 4.0]])
        f = lambda y: 0.9 * np.exp(-np.einsum('...i,ij,...j->...', y, A, y))
    elif kind == 'disc':
        f = lambda y: 0.8 * np.exp(-np.einsum('...i,...i->...', y, y) / 6.0)
    elif kind == 'aniso':   # non-radial profile, same type of level set structure
        f = lambda y: 0.85 * np.exp(-(y[..., 0] ** 2) / 7.0 - (y[..., 1] ** 2) / 3.0 - 0.05 * y[..., 0] ** 4 / 7.0)
    else:
        raise ValueError(kind)

    def grad(y, h=1e-6):
        g = np.zeros(y.shape)
        for k in range(2):
            e = np.zeros(2); e[k] = h
            g[..., k] = (f(y + e) - f(y - e)) / (2 * h)
        return g
    return f, grad


def line_model(kind, y0J, bJ, zetaJ, c0, N=60):
    f, grad = make_omega(kind)
    js = np.arange(-N, N + 1)
    Y = y0J[None, :] + js[:, None] * bJ[None, :]
    om = f(Y)
    # <zeta.d omega>_y = int_0^1 (zeta.grad omega)(y+u b) du ; I_+ = 1/2 of it
    avz = np.zeros(len(js))
    for x, w in zip(GL_X, GL_W):
        avz += w * (grad(Y + x * bJ[None, :]) @ zetaJ)
    avb = f(Y + bJ[None, :]) - om                  # <b.d omega>_y exactly
    c = c0 * 0.5 * avz                              # c(y) = cos(q.y) I_+(y), cos constant on the line
    return js, om, c, avz, avb


def proj_above_half(H):
    w, V = eigh(H)
    sel = w > 0.5
    return V[:, sel] @ V[:, sel].T


def section_A(kind, y0J, bJ, b2, zetaJ, zeta2, c0, tag, expect_zero_crit):
    js, om, c, avz, avb = line_model(kind, y0J, bJ, zetaJ, c0)
    n = len(js)
    S = np.eye(n, k=1)                              # (S phi)_j = phi_{j+1}
    D = np.diag(om)
    E = np.diag(c[:-1], 1); E = E + E.T            # B on the line
    eps = 1e-6
    Pp = proj_above_half(D + eps * E); Pm = proj_above_half(D - eps * E); P0 = proj_above_half(D)
    Pdot = (Pp - Pm) / (2 * eps)
    chi = (om > 0.5).astype(float)
    r = np.divide(avz, avb, out=np.zeros_like(avz), where=np.abs(avb) > 1e-300)
    kap = -0.5 * (chi[:-1] - chi[1:]) * c0 * r[:-1]
    Tk = np.diag(kap, 1); Tk = Tk + Tk.T
    gap = np.min(np.abs(om - 0.5))
    e1 = norm(Pdot - Tk) / max(norm(Tk), 1e-300)
    nonzero_expected = norm(zetaJ) > 0
    check('A1[%s] P_omega derivative on line = T_kappa (209)' % tag,
          (e1 < 1e-5 and norm(Tk) > 1e-3) if nonzero_expected else (norm(Pdot) < 1e-8 and norm(Tk) == 0),
          'rel.err %.2e |T|=%.3f gap=%.3f' % (e1, norm(Tk), gap))
    Y2 = np.diag(0.37 + js * b2)
    Xk = np.diag(kap, 1) - np.diag(kap, 1).T        # Xi_kappa = M_kap S - S^T M_kap
    e2 = norm((Y2 @ Tk - Tk @ Y2) + b2 * Xk)
    check('A2[%s] [J_2, T_kappa] = -b_2 Xi_kappa' % tag, e2 < 1e-12, 'err %.1e' % e2)
    J2X1 = zeta2 * c0 * 0.5 * (S + S.T)             # first-order part of J^X_2 on the line
    Cder = (Y2 @ Pdot - Pdot @ Y2) + (J2X1 @ P0 - P0 @ J2X1)
    pred_up = 0.5 * c0 * (chi[1:] - chi[:-1]) * (zeta2 - b2 * r[:-1])
    pred = np.diag(pred_up, 1) - np.diag(pred_up, 1).T
    e3 = norm(Cder - pred) / max(norm(pred), 1.0)
    check('A3[%s] [J^X_2,P]\' = 1/2 c0 dchi (zeta^2 - b_2 r) (antisym.)' % tag, e3 < 1e-5, 'err %.1e' % e3)
    mag = norm(pred)
    if expect_zero_crit:
        check('A4[%s] criterion vanishes' % tag, mag < 1e-8, '|crit|=%.2e' % mag)
    else:
        check('A4[%s] criterion nonzero (teeth)' % tag, mag > 1e-3, '|crit|=%.3e' % mag)
    if abs(b2) > 0:
        Xi1 = zeta2 * c0 / (2 * b2) * (S - S.T)
        e4 = norm((Xi1 @ Y2 - Y2 @ Xi1) - J2X1)
        check('A5[%s] [Xi\', J_2] = first-order part of J^X_2' % tag, e4 < 1e-11, 'err %.1e' % e4)
    return mag


print('=== A: line model, time-matrix criterion')
cases = [
    # kind, y0J, bJ, b2, zetaJ, zeta2, c0, tag, expect zero
    ('ellipse', np.array([-2.9, 0.31]), np.array([0.35, 0.12]), 0.21, 0.7 * np.array([0.35, 0.12]), 0.7 * 0.21, 0.8,
     'gauge', True),
    ('ellipse', np.array([-2.9, 0.31]), np.array([0.35, 0.12]), 0.21, 0.7 * np.array([0.35, 0.12]), 0.40, 0.8,
     'zJ||bJ non-gauge', False),
    ('ellipse', np.array([-2.9, 0.31]), np.array([0.35, 0.12]), 0.0, np.array([0.1, 0.5]), 0.3, 0.8,
     'b2=0 zeta2!=0', False),
    ('ellipse', np.array([-2.9, 0.31]), np.array([0.35, 0.12]), 0.0, np.array([0.1, 0.5]), 0.0, 0.8,
     'b2=0 zeta2=0', True),
    ('disc', np.array([-3.1, 0.9]), np.array([0.3, -0.2]), -0.25, np.array([-0.2, 0.45]), 0.15, -0.6,
     'generic', False),
]
if OFFDEF:
    cases += [
        ('aniso', np.array([-4.0, 0.3]), np.array([0.5, 0.05]), 0.6, np.array([0.3, -0.4]), -0.2, 0.5,
         'off1 generic', False),
        ('aniso', np.array([-4.0, 0.3]), np.array([0.5, 0.05]), 0.6, -1.3 * np.array([0.5, 0.05]), -1.3 * 0.6, 0.5,
         'off2 gauge', True),
        ('disc', np.array([0.4, -3.3]), np.array([0.05, 0.45]), -0.33, np.array([0.0, 0.0]), 0.5, 1.0,
         'off3 zetaJ=0 zeta2!=0', False),
        ('ellipse', np.array([-3.5, -1.2]), np.array([0.25, 0.25]), 1.4, np.array([0.2, 0.1]), 0.0, 0.3,
         'off4 large b2', False),
    ]
for cs in cases:
    section_A(*cs)

# Poisson-limit form of the criterion: r -> (zeta.n)/(b.n) at a flat edge with omega depending on the normal only
print('=== A6: flat edge, omega = g(n.y): r = (zeta.n)/(b.n) exactly; criterion <-> zeta^2 b_n = b_2 zeta_n')
n_ = np.array([0.8, 0.6]); g = lambda t: 1.0 / (1.0 + np.exp(4.0 * t))
for bJ, zJ in [(np.array([0.3, 0.1]), np.array([0.05, 0.4])), (np.array([-0.2, 0.35]), np.array([0.3, 0.3]))]:
    y = np.array([-0.15, 0.0])
    avz = sum(w * (zJ @ n_) * (g(n_ @ (y + x * bJ)) - g(n_ @ (y + x * bJ) - 1e-6)) / 1e-6 for x, w in zip(GL_X, GL_W))
    avb = g(n_ @ (y + bJ)) - g(n_ @ y)
    rr = avz / avb
    check('A6 r = zeta_n/b_n at flat edge', abs(rr - (zJ @ n_) / (bJ @ n_)) < 1e-4,
          'r=%.6f pred=%.6f' % (rr, (zJ @ n_) / (bJ @ n_)))

# ------------------------------------------------------------------ B: b_2 = 0 construction on a lattice slice
print('=== B: b_2 = 0, slice CCR automorphism and restricted state')


def lattice(L, m2):
    N = L * L
    K = np.zeros((N, N))
    idx = lambda i, j: (i % L) * L + (j % L)
    for i in range(L):
        for j in range(L):
            a = idx(i, j)
            K[a, a] += 4 + m2
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                K[a, idx(i + di, j + dj)] -= 1
    shift = lambda bi, bj: np.array([[1.0 if idx(i + bi, j + bj) == c else 0.0 for c in range(N)]
                                     for i in range(L) for j in range(L)])
    return K, idx, shift


def entropy(X, P):
    nu = np.sqrt(np.clip(np.linalg.eigvals(X @ P).real, 0.25, None))
    nu = nu[nu > 0.5 + 1e-12]
    return float(np.sum((nu + .5) * np.log(nu + .5) - (nu - .5) * np.log(nu - .5)))


def section_B(L, m2, rad, b, hfun, K1fun, tag):
    K, idx, shift = lattice(L, m2)
    N = L * L
    Sb = shift(*b)                                  # (S_b phi)(y) = phi(y+b)
    coords = np.array([(i, j) for i in range(L) for j in range(L)], float)
    c = (L - 1) / 2.0
    chi = (((coords[:, 0] - c) ** 2 + ((coords[:, 1] - c) / 1.3) ** 2) < rad ** 2).astype(float)
    h = hfun(coords, L)
    M = np.diag(h)
    Xi = M @ Sb - Sb.T @ M                          # Xi_h of 211 (ii), shifts within the slice
    One = np.diag(chi)
    Tw = Xi @ One - One @ Xi                        # = T_w, off-diagonal w.r.t. 1_R
    check('B1[%s] Xi antisymmetric, [Xi,1_R] off-diagonal' % tag,
          norm(Xi + Xi.T) < 1e-12 and norm(One @ Tw @ One) < 1e-12 and norm((np.eye(N) - One) @ Tw @ (np.eye(N) - One)) < 1e-12)
    eps = 0.05
    O = expm(eps * Xi)
    check('B2[%s] O orthogonal' % tag, norm(O.T @ O - np.eye(N)) < 1e-10)
    Z = np.zeros((N, N)); Jm = np.block([[Z, np.eye(N)], [-np.eye(N), Z]])
    W = np.block([[O, Z], [Z, O]])
    check('B3[%s] (O+O) symplectic' % tag, norm(W.T @ Jm @ W - Jm) < 1e-10)
    Wbad = np.block([[O, Z], [Z, np.eye(N)]])
    bad = norm(Wbad.T @ Jm @ Wbad - Jm)
    check('B3t[%s] teeth: O on fields only breaks CCR' % tag, bad > 1e-2, '%.3e' % bad)
    Nsym = np.eye(N) + eps * (Tw + Tw.T) / 2
    bad2 = norm(np.block([[Nsym, Z], [Z, Nsym]]).T @ Jm @ np.block([[Nsym, Z], [Z, Nsym]]) - Jm)
    check('B3t2[%s] teeth: symmetric non-orthogonal map breaks CCR' % tag, bad2 > 1e-3, '%.3e' % bad2)
    Ksq = np.real(sqrtm(K)); Kis = np.linalg.inv(Ksq)
    X0, P0 = 0.5 * Kis, 0.5 * Ksq
    R = np.where(chi > 0)[0]; Rc = np.where(chi == 0)[0]
    # state restricted to fields/momenta smeared with O e_i, i in R
    Xr = (O.T @ X0 @ O)[np.ix_(R, R)]; Pr = (O.T @ P0 @ O)[np.ix_(R, R)]
    Kp = O.T @ K @ O
    Kps = np.real(sqrtm(Kp))
    Xr2 = (0.5 * np.linalg.inv(Kps))[np.ix_(R, R)]; Pr2 = (0.5 * Kps)[np.ix_(R, R)]
    check('B4[%s] restricted state on range(O1_RO^T) = vacuum of O^T K O on R' % tag,
          norm(Xr - Xr2) < 1e-8 and norm(Pr - Pr2) < 1e-8)
    # symplectic complement of O(R)+O(R) is O(R^c)+O(R^c): sigma pairing vanishes
    VR = O[:, R]; VRc = O[:, Rc]
    check('B5[%s] symplectic complement = O(R^c)' % tag, norm(VR.T @ VRc) < 1e-10)
    SR = entropy(Xr, Pr)
    SRc = entropy((O.T @ X0 @ O)[np.ix_(Rc, Rc)], (O.T @ P0 @ O)[np.ix_(Rc, Rc)])
    check('B6[%s] purity S(R)=S(R^c) along the cut' % tag, abs(SR - SRc) < 1e-7, 'S=%.8f' % SR)
    # first-order chain rule: K_e = K + e K1, cut O_e
    K1 = K1fun(coords, L)

    def S_of(es, ec):
        Ke = K + es * K1
        Ks = np.real(sqrtm(Ke)); Oe = expm(ec * Xi)
        X = (Oe.T @ (0.5 * np.linalg.inv(Ks)) @ Oe)[np.ix_(R, R)]
        P = (Oe.T @ (0.5 * Ks) @ Oe)[np.ix_(R, R)]
        return entropy(X, P)
    d = 1e-4
    tot = (S_of(d, d) - S_of(-d, -d)) / (2 * d)
    ds = (S_of(d, 0) - S_of(-d, 0)) / (2 * d)
    dc = (S_of(0, d) - S_of(0, -d)) / (2 * d)
    check('B7[%s] dS = dS|state + dS|cut' % tag, abs(tot - ds - dc) < 1e-5 * max(1, abs(tot)),
          'tot=%.6e state=%.6e cut=%.6e' % (tot, ds, dc))
    check('B7t[%s] teeth: both parts nonzero, cut part alone != total' % tag,
          abs(ds) > 1e-4 and abs(dc) > 1e-4 and abs(tot - dc) > 1e-4)


hA = lambda xy, L: 0.4 * np.cos(2 * np.pi * xy[:, 0] / L) + 0.25 * np.sin(2 * np.pi * (xy[:, 0] + 2 * xy[:, 1]) / L)


def K1A(xy, L):
    return np.diag(0.3 * np.cos(2 * np.pi * xy[:, 1] / L) + 0.1)


section_B(14, 0.09, 4.2, (2, 1), hA, K1A, 'L14')
if OFFDEF:
    hB = lambda xy, L: 0.7 * np.sin(2 * np.pi * xy[:, 1] / L) ** 2 - 0.2
    def K1B(xy, L):
        N = len(xy); M = np.zeros((N, N)); idx = lambda i, j: (i % L) * L + (j % L)
        for a, (i, j) in enumerate(xy.astype(int)):
            bnd = idx(i + 1, j); v = 0.2 * np.cos(2 * np.pi * j / L)
            M[a, bnd] -= v; M[bnd, a] -= v; M[a, a] += v; M[bnd, bnd] += v
        return M
    section_B(16, 0.04, 5.1, (1, -3), hB, K1B, 'L16-off')

# ------------------------------------------------------------------ C: b_2 != 0, support of T_kappa
print('=== C: b_2 != 0 on a lattice (s,t); slice t=0')


def section_C(Ls, Lt, bs, bt, s0, tag):
    N = Ls * Lt
    idx = lambda s, t: (s % Ls) * Lt + (t % Lt)
    S = np.zeros((N, N))
    for s in range(Ls):
        for t in range(Lt):
            S[idx(s, t), idx(s + bs, t + bt)] = 1.0
    st = np.array([(s, t) for s in range(Ls) for t in range(Lt)])
    chi = ((st[:, 0] >= 3) & (st[:, 0] < s0)).astype(float)    # cylinder R x (t-line)
    h = 0.3 + 0.2 * np.cos(2 * np.pi * st[:, 0] / Ls)
    One = np.diag(chi); M = np.diag(h)
    Xi = M @ S - S.T @ M
    w = (S @ chi - chi) * h                                    # (1_R(y+b)-1_R(y)) h(y)
    Tw = np.diag(w) @ S + S.T @ np.diag(w)
    check('C1[%s] [Xi_h,1_R] = T_w for the cylinder' % tag, norm(Xi @ One - One @ Xi - Tw) < 1e-12)
    E = np.diag((st[:, 1] == 0).astype(float))                 # slice t = 0
    out = Tw @ E
    rows_t = set(st[np.where(np.abs(out).sum(axis=1) > 0)[0], 1])
    expect = {(bt) % Lt, (-bt) % Lt} if bt % Lt else {0}
    check('C2[%s] T_w maps slice vectors to t = +-b_2 only' % tag, rows_t <= expect and norm(Tw) > 0,
          'supports t in %s' % sorted(rows_t))
    comp = norm(E @ Tw @ E)
    if bt % Lt:
        check('C3[%s] slice compression of T_w vanishes for b_2!=0' % tag, comp < 1e-14, '%.1e' % comp)
    else:
        check('C3t[%s] teeth: slice compression = T_w on the slice for b_2=0' % tag, comp > 1e-2, '%.3f' % comp)


section_C(20, 9, 2, 1, 11, 'b2=1')
section_C(20, 9, 2, 0, 11, 'b2=0')
if OFFDEF:
    section_C(24, 11, -3, 2, 15, 'off b2=2')

# ------------------------------------------------------------------ D: sympy, area and P-parity
print('=== D: sympy')
th, ph, a, e = sp.symbols('theta phi a epsilon', positive=True)
Vn = sp.Function('Vn')(th, ph); V2 = sp.Function('V2')(th, ph)
nh = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
# embedding in R^4 with coordinates (y1, y3, y4, y2); Pi = {y2 = 0}, G Euclidean after a linear map
Xe = sp.Matrix.vstack((a + e * Vn) * nh, sp.Matrix([e * V2]))
Xt, Xp = Xe.diff(th), Xe.diff(ph)
g = sp.Matrix([[Xt.dot(Xt), Xt.dot(Xp)], [Xp.dot(Xt), Xp.dot(Xp)]])
detg = sp.simplify(sp.expand(g.det()))
d0 = sp.simplify(detg.subs(e, 0)); d1 = sp.simplify(sp.diff(detg, e).subs(e, 0))
check('D1 first-order area density has no V2 term', sp.simplify(sp.diff(d1, sp.Derivative(V2, th))) == 0
      and sp.simplify(sp.diff(d1, sp.Derivative(V2, ph))) == 0 and not d1.has(V2),
      'd(det g)/de|0 = %s' % sp.simplify(d1 / d0))
d2 = sp.simplify(sp.diff(detg, e, 2).subs(e, 0))
check('D1t teeth: V2 enters at second order', d2.has(sp.Derivative(V2, th)) or d2.has(sp.Derivative(V2, ph)))
y1, y2, y3, y4 = sp.symbols('y1 y2 y3 y4', real=True)
Y = [y1, y2, y3, y4]
G = sp.diag(*sp.symbols('G1 G2 G3 G4', positive=True))
f = sp.Function('f')
for label, V2f, expect in [('x2-independent', f(y1, y3, y4), 'odd'),
                           ('even in x2', f(y1, y3, y4) * sp.cos(y2), 'odd'),
                           ('odd in x2', f(y1, y3, y4) * sp.sin(y2), 'even')]:
    V = sp.Matrix([0, V2f, 0, 0])
    LG = sp.Matrix(4, 4, lambda m, n: sum(G[m, k] * sp.diff(V[k], Y[n]) + G[n, k] * sp.diff(V[k], Y[m])
                                          for k in range(4)))
    Pm = sp.diag(1, -1, 1, 1)
    LGP = (Pm * LG.subs(y2, -y2) * Pm).applyfunc(sp.simplify)
    par = 'odd' if (LGP + LG).applyfunc(sp.simplify) == sp.zeros(4) else (
        'even' if (LGP - LG).applyfunc(sp.simplify) == sp.zeros(4) else 'mixed')
    on_pi = sp.simplify(V2f.subs(y2, 0)) == 0
    check('D2 L_V G for V^2 e_2 %s is P-%s' % (label, expect), par == expect,
          'parity %s, V vanishes on Pi: %s' % (par, on_pi))

nf = RES.count(False)
print('SUMMARY: %d PASS, %d FAIL%s' % (RES.count(True), nf, ' (off-default included)' if OFFDEF else ''))
sys.exit(1 if nf else 0)
