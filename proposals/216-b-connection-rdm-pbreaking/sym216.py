"""Item 216: symmetry data of the Poisson-limit operators on radial block backgrounds (exact sympy).

Coefficient fields of the Gaussian action (Presentation A, Euclidean eta = delta):
  measure rho = 1/|Pf Theta| = Pf omega;  T1^{rs} = rho K^{rs}, K^{rs} = sum_a Theta^{ar} Theta^{as}
  (scalar, ghost and connection principal part);  T2[m][n][s] = rho sum_r Theta^{rs} d_r Theta^{mn}
  (connection-sector coupling a^m {Theta_mn, a^n}).  Every index transforms as a vector under linear maps of the
  chart and the matrix index together.
Background: omega_bar = -F dx1^dx2 - b dx3^dx4 (Theta^12 = 1/F, Theta^34 = 1/b), F = F(r^2), b = b(x3, x4).
Actions on coefficient fields: P (x2 -> -x2, index 2 flips), R_pi (x1,x2 -> -x1,-x2, indices 1,2 flip),
infinitesimal rotation of the (x1,x2) plane (chart and index together), I = -1 on everything.
Checks:
 (B) background rho, T1, T2 invariant under P, R_pi, rotations (general functions F, b);
 (W) a rotation-invariant closed direction with delta rho = 0 (exact), whose first-order coefficient fields are
     rotation invariant (hence R_pi-even, no (-,-) part) but have a nonzero P-odd part (P-breaking), with
     Delta_perp domega_34 = 2 d_3 v on Sigma (Y-density) and D[sqrt(G_Sigma) X] = 2 dlnb.d(da/b^2) != 0;
 (M) an R_pi-odd closed direction with delta rho = 0 whose (-,-) part has nonzero dimension-one data at Sigma;
 (C) controls: a P-breaking background term, a non-radial F, a wrong A, each must make its check fail.
Run: python proposals/216-b-connection-rdm-pbreaking/sym216.py
"""
import itertools
import sympy as sp

x1, x2, x3, x4, t = sp.symbols('x1 x2 x3 x4 t', real=True)
X = [x1, x2, x3, x4]
s = x1**2 + x2**2
R4 = range(4)
PASS, FAIL = [], []


def check(name, cond):
    (PASS if cond else FAIL).append(name)
    print(('PASS ' if cond else 'FAIL ') + name)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def build(F, b, varpi):
    """first-order data: returns dict with rho0, drho, T1_0, dT1, T2_0, dT2, Theta0, dTheta, domega."""
    w0 = sp.Matrix([[0, -F, 0, 0], [F, 0, 0, 0], [0, 0, 0, -b], [0, 0, b, 0]])
    Th0 = sp.Matrix([[0, 1 / F, 0, 0], [-1 / F, 0, 0, 0], [0, 0, 0, 1 / b], [0, 0, -1 / b, 0]])
    assert sp.simplify(w0 * Th0 - sp.eye(4)) == sp.zeros(4)
    dw = sp.Matrix(4, 4, lambda m, n: sp.diff(varpi[n], X[m]) - sp.diff(varpi[m], X[n]))
    Th = Th0 - t * Th0 * dw * Th0
    w = w0 + t * dw
    rho = w[0, 1] * w[2, 3] - w[0, 2] * w[1, 3] + w[0, 3] * w[1, 2]
    K = Th.T * Th
    T1 = [[rho * K[r, q] for q in R4] for r in R4]
    T2 = [[[rho * sum(Th[r, q] * sp.diff(Th[m, n], X[r]) for r in R4) for q in R4] for n in R4] for m in R4]

    def o0(e):
        return sp.simplify(e.subs(t, 0))

    def o1(e):
        return sp.simplify(sp.diff(e, t).subs(t, 0))
    return dict(rho0=o0(rho), drho=o1(rho), dw=dw, Th=Th,
                T1_0=[[o0(T1[r][q]) for q in R4] for r in R4], dT1=[[o1(T1[r][q]) for q in R4] for r in R4],
                T2_0=[[[o0(T2[m][n][q]) for q in R4] for n in R4] for m in R4],
                dT2=[[[o1(T2[m][n][q]) for q in R4] for n in R4] for m in R4])


SIGNS = {'P': (1, -1, 1, 1), 'R': (-1, -1, 1, 1), 'I': (-1, -1, -1, -1)}


def act(g, T, rank):
    sg = SIGNS[g]
    sub = {X[i]: sg[i] * X[i] for i in R4}
    out = {}
    for idx in itertools.product(R4, repeat=rank):
        v = T
        for i in idx:
            v = v[i]
        sign = 1
        for i in idx:
            sign *= sg[i]
        out[idx] = sign * v.subs(sub, simultaneous=True)
    return out


def comps(T, rank):
    out = {}
    for idx in itertools.product(R4, repeat=rank):
        v = T
        for i in idx:
            v = v[i]
        out[idx] = v
    return out


def rot_gen(T, rank):
    """d/dtheta of (g_theta . T) at theta = 0, g_theta rotation in the (x1,x2) plane (chart and index)."""
    Jm = sp.zeros(4)
    Jm[0, 1], Jm[1, 0] = -1, 1
    C = comps(T, rank)
    out = {}
    for idx in C:
        v = -sum(sum(Jm[a, c] * X[c] for c in R4) * sp.diff(C[idx], X[a]) for a in R4)
        for slot in range(rank):
            for c in R4:
                if Jm[idx[slot], c] != 0:
                    j = list(idx)
                    j[slot] = c
                    v += Jm[idx[slot], c] * C[tuple(j)]
        out[idx] = v
    return out


def all_zero(d):
    return all(zero(v) for v in d.values())


def parity_part(T, rank, gP, gR):
    """projection onto P-parity gP, R_pi-parity gR (each +1/-1)."""
    C = comps(T, rank)
    P = act('P', T, rank)
    Rr = act('R', T, rank)
    # P R_pi action
    PR = {}
    sgP, sgR = SIGNS['P'], SIGNS['R']
    sub = {X[i]: sgP[i] * sgR[i] * X[i] for i in R4}
    for idx in C:
        sign = 1
        for i in idx:
            sign *= sgP[i] * sgR[i]
        PR[idx] = sign * C[idx].subs(sub, simultaneous=True)
    return {k: sp.Rational(1, 4) * (C[k] + gP * P[k] + gR * Rr[k] + gP * gR * PR[k]) for k in C}


# ---------------- (B) background invariances, general F(r^2), b(x3,x4)
Ff, bf = sp.Function('F'), sp.Function('b')
F, b = Ff(s), bf(x3, x4)
B = build(F, b, [0, 0, 0, 0])
for g in ('P', 'R'):
    check('B: rho invariant under %s' % g, zero(B['rho0'] - B['rho0'].subs({X[i]: SIGNS[g][i] * X[i] for i in R4}, simultaneous=True)))
    for name, T, rank in (('T1', B['T1_0'], 2), ('T2', B['T2_0'], 3)):
        A = act(g, T, rank)
        C = comps(T, rank)
        check('B: %s invariant under %s' % (name, g), all(zero(A[k] - C[k]) for k in C))
check('B: rho rotation invariant', zero(x1 * sp.diff(B['rho0'], x2) - x2 * sp.diff(B['rho0'], x1)))
check('B: T1 rotation invariant', all_zero(rot_gen(B['T1_0'], 2)))
check('B: T2 rotation invariant', all_zero(rot_gen(B['T2_0'], 3)))
check('B: T2 nonzero (connection coupling present)', any(not zero(v) for v in comps(B['T2_0'], 3).values()))

# control (C1): P-breaking background term (Theta^12 = 1/(F + c x2)) must fail the P check
cc = sp.Symbol('c', positive=True)
Bc = build(F + cc * x2, b, [0, 0, 0, 0])
A = act('P', Bc['T1_0'], 2)
C = comps(Bc['T1_0'], 2)
check('C1: P check fires on a background with Theta^12 not even in x2', not all(zero(A[k] - C[k]) for k in C))
# control (C2): non-radial F fails rotation invariance
Bn = build(Ff(s) + cc * x1, b, [0, 0, 0, 0])
check('C2: rotation check fires on a non-radial Theta^12', not all_zero(rot_gen(Bn['T1_0'], 2)))

# ---------------- (W) rotation-invariant P-breaking witness, polynomial F (general 2-jet), general b, Phi, v
F0 = sp.Symbol('F0', positive=True)
F1, F2 = sp.symbols('F1 F2', real=True)
sig = sp.Symbol('sigma', real=True)
Fp = F0 + F1 * s + F2 * s**2
Fsig = F0 + F1 * sig + F2 * sig**2
Phi, vf = sp.Function('Phi')(x3, x4), sp.Function('v')(x3, x4)
d3Phi, d3v = sp.diff(Phi, x3), sp.diff(vf, x3)
I0 = sp.integrate(Fsig, (sig, 0, s))
I1 = sp.integrate(sig * Fsig, (sig, 0, s))
sA = -sp.Rational(1, 2) * d3Phi / b * I0 - sp.Rational(1, 4) * d3v / b * I1
Afun = sp.expand(sp.cancel(sA / s))
varpiW = [-x2 * Afun, x1 * Afun, 0, Phi + sp.Rational(1, 2) * s * vf]
W = build(Fp, b, varpiW)
check('W: delta rho = 0 exactly', zero(W['drho']))
check('W: dT1 rotation invariant', all_zero(rot_gen(W['dT1'], 2)))
check('W: dT2 rotation invariant', all_zero(rot_gen(W['dT2'], 3)))
mmT1 = parity_part(W['dT1'], 2, -1, -1)
mmT2 = parity_part(W['dT2'], 3, -1, -1)
check('W: (-,-) part of dT1 vanishes', all_zero(mmT1))
check('W: (-,-) part of dT2 vanishes', all_zero(mmT2))
oddP2 = {k: sp.Rational(1, 2) * (v - act('P', W['dT2'], 3)[k]) for k, v in comps(W['dT2'], 3).items()}
# evaluate the P-odd part at a sample point with sample functions


def evalW(e):
    e = e.subs({sp.Function('Phi')(x3, x4): x3 * x4 / 3, sp.Function('v')(x3, x4): x3 + x4 / 2}).doit()
    e = e.subs({bf(x3, x4): 2 + x3 / 3 + x4**2 / 5}).doit()
    return sp.simplify(e.subs({F0: 1, F1: sp.Rational(1, 2), F2: sp.Rational(1, 7)}))


pt = {x1: sp.Rational(1, 3), x2: sp.Rational(1, 5), x3: sp.Rational(1, 2), x4: sp.Rational(1, 7)}
vals = [evalW(v).subs(pt) for v in oddP2.values()]
check('W: P-odd part of dT2 nonzero (the direction breaks the reflection of the slice)', any(v != 0 for v in vals))
dw34 = W['dw'][2, 3]
lap = sp.diff(dw34, x1, 2) + sp.diff(dw34, x2, 2)
check('W: Delta_perp domega_34 = 2 d_3 v on Sigma (Y-density)', zero((lap - 2 * d3v).subs({x1: 0, x2: 0})))
# D[sqrt(G_Sigma) X] at Sigma and the recorded relation 2 dlnb . d(da/b^2)
Th = W['Th']
w = sp.Matrix([[0, -Fp, 0, 0], [Fp, 0, 0, 0], [0, 0, 0, -b], [0, 0, b, 0]]) + t * W['dw']
G = w * w.T
sqrtGS = sp.sqrt(G[2, 2] * G[3, 3] - G[2, 3]**2)
Xq = sum(sp.diff(Th[m, n], X[r])**2 for r in R4 for m in R4 for n in R4)
on = {x1: 0, x2: 0}
DX = sp.diff((sqrtGS * Xq).subs(on), t).subs(t, 0)
da = sp.diff(sqrtGS.subs(on), t).subs(t, 0)
rec = 2 * sum(sp.diff(sp.log(b), X[g]) * sp.diff(da / b**2, X[g]) for g in (2, 3))
DXs, recs = evalW(DX), evalW(rec)
check('W: D[sqrt(G_Sigma) X] equals the recorded 2 dlnb.d(da/b^2) (sample functions)', zero(DXs - recs))
check('W: D[sqrt(G_Sigma) X] nonzero at a point of Sigma', DXs.subs(pt) != 0)
check('W: Y-density 2 b d_3 v nonzero at the sample point', evalW(2 * b * d3v).subs(pt) != 0)
# control (C3): a wrong A breaks delta rho = 0
Wc = build(Fp, b, [-x2 * 2 * Afun, x1 * 2 * Afun, 0, Phi + sp.Rational(1, 2) * s * vf])
check('C3: delta rho check fires on a doubled A', not zero(Wc['drho']))

# ---------------- (M) R_pi-odd direction with delta rho = 0: (-,-) part with nonzero dimension-one data
gf = sp.Function('g')(x3, x4)
yv = sp.Symbol('y', real=True)
Jint = sp.integrate((F0 + F1 * (x1**2 + yv**2) + F2 * (x1**2 + yv**2)**2) * yv, (yv, 0, x2))
varpiM = [sp.diff(gf, x3) / b * Jint, 0, 0, x2 * gf]
M = build(Fp, b, varpiM)
check('M: delta rho = 0 exactly', zero(M['drho']))
mm1 = parity_part(M['dT1'], 2, -1, -1)
mm2 = parity_part(M['dT2'], 3, -1, -1)


def evalM(e):
    e = e.subs({gf: x3 + x4**2 / 3 + 1}).doit()
    e = e.subs({bf(x3, x4): 2 + x3 / 3 + x4**2 / 5}).doit()
    return sp.simplify(e.subs({F0: 1, F1: sp.Rational(1, 2), F2: sp.Rational(1, 7)}))


o3 = {x1: 0, x2: 0, x3: sp.Rational(1, 2), x4: sp.Rational(1, 7)}
dim1_T1 = [evalM(sp.diff(mm1[(i, j)], x2)).subs(o3) for i in (0, 1) for j in (0, 1)] + \
          [evalM(sp.diff(mm1[(a, a)], x2)).subs(o3) for a in (2, 3)]
dim1_T2 = [evalM(v).subs(o3) for v in mm2.values()]
check('M: (-,-) part of dT1 has a nonzero first normal jet at Sigma (dimension one, metric channel)',
      any(v != 0 for v in dim1_T1))
check('M: (-,-) part of dT2 has a nonzero value at Sigma (dimension one, connection channel)',
      any(v != 0 for v in dim1_T2))
nest = [[mm1[(r, q)] for q in R4] for r in R4]
check('M: (-,-) projector idempotent on dT1', all_zero({k: v - parity_part(nest, 2, -1, -1)[k] for k, v in mm1.items()}))

print('SYM216 %s %d/%d' % ('PASS' if not FAIL else 'FAIL', len(PASS), len(PASS) + len(FAIL)))
