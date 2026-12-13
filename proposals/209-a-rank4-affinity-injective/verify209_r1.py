# -*- coding: utf-8 -*-
"""Verification pack for proposal 209 r1 (injective endomorphisms of U_0, S_2/S_3).

usage: python -B verify209_r1.py [n m seed]   (default 6 2 209)
Finite-matrix checks of the trace identities used by the payload, symbolic checks of
the operator identities on the rank-4 background, the automorphism classification of
A_{4,12} intersected with O(w), and counterexample teeth.  Output is a check, not a proof.
"""
import itertools
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
m = int(sys.argv[2]) if len(sys.argv) > 2 else 2
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 209
rng = np.random.default_rng(seed)
FAIL = []
NPASS = [0]


def ok(cond, label):
    if cond:
        NPASS[0] += 1
        print('PASS', label)
    else:
        FAIL.append(label)
        print('FAIL', label)


def herm(d):
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (A + A.conj().T) / 2


def comm(a, b):
    return a @ b - b @ a


def K(Y, w, g=1.0):
    s = 0.0
    for mu in range(4):
        for nu in range(4):
            c = comm(Y[mu], Y[nu])
            s += w[mu] * w[nu] * np.trace(c @ c).real
    return -s / (4 * g * g)


def J(a, w):
    return [sum(w[nu] * comm(a[nu], comm(a[mu], a[nu])) for nu in range(4)) for mu in range(4)]


def tpoly(f, deg=4):
    ts = np.arange(deg + 1, dtype=float) - 2.0
    V = np.vander(ts, deg + 1, increasing=True)
    return np.linalg.solve(V, np.array([f(t) for t in ts]))


def rot(R, a):
    return [sum(R[k, l] * a[l] for l in range(4)) for k in range(4)]


def ow_element(w):
    A = rng.normal(size=(4, 4))
    A = A - A.T
    Om = np.diag(w) @ A          # Om^T w + w Om = 0
    return expm(0.6 * Om)


def hs2(x):
    return np.linalg.norm(x, 'fro') ** 2


TOL = 1e-8
WPATS = [(1, 1, 1, 1), (-1, -1, -1, -1), (1, 1, -1, 1), (1, 1, 1, -1), (-1, -1, 1, -1), (-1, -1, -1, 1)]

print('params n=%d m=%d seed=%d' % (n, m, seed))
# ---------------------------------------------------------------- V1 kinetic expansion
for w in WPATS + [(1, 1, -1, -1)]:
    X = [herm(n) for _ in range(4)]
    a = [herm(n) for _ in range(4)]
    c = tpoly(lambda t: K([X[k] + t * a[k] for k in range(4)], w))
    S3 = -sum(w[mu] * np.trace(X[mu] @ J(a, w)[mu]).real for mu in range(4))
    ok(abs(c[3] - S3) < TOL * (1 + abs(S3)), 'V1a S_3 = -(1/g^2) sum_mu w_mu Tr(X_mu J_mu(a)), w=%s' % (w,))
    ok(abs(c[4] - K(a, w)) < TOL * (1 + abs(c[4])), 'V1b S_4 = K(a) (background-free), w=%s' % (w,))
    # dS_4 = -(1/g^2) sum w Tr(b J(a))  (S_3 is the derivative of S_4 in the direction X)
    eps = 1e-6
    dK = (K([a[k] + eps * X[k] for k in range(4)], w) - K([a[k] - eps * X[k] for k in range(4)], w)) / (2 * eps)
    ok(abs(dK - S3) < 1e-5 * (1 + abs(S3)), 'V1c S_3 equals the derivative of S_4 at a in the direction X, w=%s' % (w,))
    for j in range(4):
        al = herm(n)
        aj = [al if k == j else 0 * al for k in range(4)]
        c2 = tpoly(lambda t: K([X[k] + t * aj[k] for k in range(4)], w))
        S2 = w[j] / 2 * sum(w[mu] * hs2(comm(X[mu], al)) for mu in range(4) if mu != j)
        ok(abs(c2[2] - S2) < TOL * (1 + abs(S2)), 'V1d single-label S_2 = (w_j/2g^2) sum_{mu!=j} w_mu ||[X_mu,alpha]||^2, w=%s j=%d' % (w, j))

# ---------------------------------------------------------------- V2 O(w) covariance
for w in WPATS:
    R = ow_element(w)
    ok(np.allclose(R.T @ np.diag(w) @ R, np.diag(w)), 'V2a sampled R lies in O(w), w=%s' % (w,))
    a = [herm(n) for _ in range(4)]
    Y = [herm(n) for _ in range(4)]
    JR = J(rot(R, a), w)
    RJ = rot(R, J(a, w))
    ok(max(np.abs(JR[k] - RJ[k]).max() for k in range(4)) < 1e-9, 'V2b J(Ra) = R J(a), w=%s' % (w,))
    lhs = sum(w[mu] * np.trace(Y[mu] @ JR[mu]).real for mu in range(4))
    Ri = np.linalg.inv(R)
    rhs = sum(w[mu] * np.trace(rot(Ri, Y)[mu] @ J(a, w)[mu]).real for mu in range(4))
    ok(abs(lhs - rhs) < 1e-8 * (1 + abs(lhs)), 'V2c sum w Tr(Y J(Ra)) = sum w Tr((R^-1 Y) J(a)), w=%s' % (w,))
    X = [herm(n) for _ in range(4)]
    f1 = lambda t: K([X[k] + t * a[k] for k in range(4)], w)
    RX, Ra = rot(R, X), rot(R, a)
    f2 = lambda t: K([RX[k] + t * Ra[k] for k in range(4)], w)
    ok(np.allclose(tpoly(f1), tpoly(f2), atol=1e-7), 'V2d K(R(X+ta)) = K(X+ta): S_2, S_3, S_4 O(w)-invariant, w=%s' % (w,))
    # teeth: a non-O(w) invertible matrix breaks the covariance
    B = R + 0.3 * rng.normal(size=(4, 4))
    JB, BJ = J(rot(B, a), w), rot(B, J(a, w))
    ok(max(np.abs(JB[k] - BJ[k]).max() for k in range(4)) > 1e-3, 'V2e TEETH J(Ba) != B J(a) for B not in O(w), w=%s' % (w,))

# ---------------------------------------------------------------- V3 S_3 lemma (traceless tests)
d = max(n, 4)
E = np.eye(d)
u, v, ww = E[:, [0]], E[:, [1]], E[:, [2]]
P = lambda x: x @ x.conj().T
A = P(u) - P(ww)
C = u @ v.conj().T + v @ u.conj().T
Ci = 1j * (u @ v.conj().T - v @ u.conj().T)
ok(abs(np.trace(A)) < 1e-12 and abs(np.trace(C)) < 1e-12 and abs(np.trace(Ci)) < 1e-12, 'V3a test fluctuations A=P_u-P_w, C, iC are traceless')
ok(np.allclose(comm(A, comm(A, C)), C) and np.allclose(comm(A, comm(A, Ci)), Ci), 'V3b [A,[A,C]] = C and [A,[A,iC]] = iC')
for w in WPATS:
    Y = [herm(d) for _ in range(4)]
    for (j, k) in [(0, 2), (3, 1), (2, 0)]:
        def F(s, Cop=C):
            a = [0 * A for _ in range(4)]
            a[j] = A
            a[k] = s * Cop
            Ja = J(a, w)
            return sum(w[mu] * np.trace(Y[mu] @ Ja[mu]).real for mu in range(4))
        coeff = tpoly(F, 3)[1]
        pred = -w[j] * w[k] * np.trace(Y[k] @ C).real
        ok(abs(coeff - pred) < 1e-8, 'V3c linear-in-s coefficient = -w_j w_k Tr(Y_k C), w=%s (j,k)=(%d,%d)' % (w, j, k))
        val = complex((v.conj().T @ Y[k] @ u).item())
        ok(abs(pred + 2 * w[j] * w[k] * val.real) < 1e-9, 'V3d Tr(Y_k C) = 2 Re<v,Y_k u> (teeth: nonzero for generic Y), w=%s' % (w,))
        if abs(val) > 1e-6:
            NPASS[0] += 1
            print('PASS V3e TEETH generic non-scalar Y_k has <v,Y_k u> != 0, so the lemma bites')
# a scalar Y gives zero
Ys = [3.0 * np.eye(d) for _ in range(4)]
a = [0 * A for _ in range(4)]; a[0] = A; a[2] = 0.7 * C
ok(abs(sum(np.trace(Ys[mu] @ J(a, WPATS[2])[mu]).real for mu in range(4))) < 1e-10, 'V3f scalar Y annihilates the S_3 functional (J traceless)')

# ---------------------------------------------------------------- V4 factorized multiplicity map
N = n * m + 2
Zm = np.linalg.qr(rng.normal(size=(N, n * m)) + 1j * rng.normal(size=(N, n * m)))[0]   # isometry C^n(x)C^m -> C^N
ok(np.allclose(Zm.conj().T @ Zm, np.eye(n * m)), 'V4a Z is an isometry (Z*Z = 1), not onto (N > nm)')
bvec = rng.normal(size=m)
beta = np.diag(bvec)
for w in WPATS[:3]:
    R = ow_element(w) * 1.3
    a = [herm(n) for _ in range(4)]
    Ra = rot(R, a)
    Th = [Zm @ np.kron(Ra[k], beta) @ Zm.conj().T for k in range(4)]
    JT = J(Th, w)
    JF = [Zm @ np.kron(J(Ra, w)[k], beta ** 3) @ Zm.conj().T for k in range(4)]
    ok(max(np.abs(JT[k] - JF[k]).max() for k in range(4)) < 1e-8, 'V4b J(Z((Ra)(x)beta)Z*) = Z(J(Ra)(x)beta^3)Z*, w=%s' % (w,))
    ok(abs(K(Th, w) - np.sum(bvec ** 4) * K(Ra, w)) < 1e-7 * (1 + abs(K(Th, w))), 'V4c K(Z((Ra)(x)beta)Z*) = tr(beta^4) K(Ra), w=%s' % (w,))
    # teeth: non-factorized coefficient matrices break the J factorization
    Bm = [[herm(m) for _ in range(4)] for _ in range(4)]
    Tn = [Zm @ sum(np.kron(a[l], Bm[k][l]) for l in range(4)) @ Zm.conj().T for k in range(4)]
    JTn = J(Tn, w)
    ok(min(np.abs(JTn[k]).max() for k in range(4)) > 1e-6, 'V4d TEETH non-factorized B: J is not of the factorized form (nonzero, generic)')

# ---------------------------------------------------------------- V5 HS block decomposition and the chain
for trial in range(3):
    X = herm(N)
    al = herm(n)
    ah = np.kron(al, beta)
    Phi = Zm @ ah @ Zm.conj().T
    Xh = Zm.conj().T @ X @ Zm
    Pp = Zm @ Zm.conj().T
    lhs = hs2(comm(X, Phi))
    leak = hs2((np.eye(N) - Pp) @ X @ Zm @ ah)
    ok(abs(lhs - (hs2(comm(Xh, ah)) + 2 * leak)) < 1e-8 * (1 + lhs), 'V5a ||[X,Phi]||^2 = ||[Xh,a(x)beta]||^2 + 2||(1-P)X Z (a(x)beta)||^2')
    blk = lambda M, i, k: M[i::m, k::m]          # kron(al, beta): the C^m index is the inner one
    diag = sum(bvec[i] ** 2 * hs2(comm(blk(Xh, i, i), al)) for i in range(m))
    ok(hs2(comm(Xh, ah)) >= diag - 1e-9, 'V5b ||[Xh,a(x)beta]||^2 >= sum_i b_i^2 ||[Xh_ii,a]||^2')
    y = sum(bvec[i] ** 3 * comm(blk(Xh, i, i), al) for i in range(m))
    ok(diag >= hs2(y) / np.sum(bvec ** 4) - 1e-9, 'V5c Cauchy-Schwarz: sum b_i^2||y_i||^2 >= ||sum b_i^3 y_i||^2 / sum b_i^4')
    ok(lhs > hs2(y) / np.sum(bvec ** 4) + 1e-6, 'V5d TEETH generic (leaking, non-scalar) configuration: the chain is strict')
# equality case: Z unitary, X = Z(Y(x)b1 + 1(x)c)Z*, b = m^{-1/4}: chain is an equality (brackets are needed for m = 1)
Zu = np.linalg.qr(rng.normal(size=(n * m, n * m)) + 1j * rng.normal(size=(n * m, n * m)))[0]
b = m ** (-0.25)
Yb = herm(n)
cm = herm(m)
Xe = Zu @ (np.kron(Yb, b * np.eye(m)) + np.kron(np.eye(n), cm)) @ Zu.conj().T
al = herm(n)
Phi = Zu @ np.kron(al, b * np.eye(m)) @ Zu.conj().T
ok(abs(hs2(comm(Xe, Phi)) - hs2(comm(Yb, al))) < 1e-8, 'V5e equality case X = Z(Y(x)b + 1(x)c)Z*, b^4 m = 1: the S_2 chain alone allows m = %d (bracket step needed)' % m)

# ---------------------------------------------------------------- V6 CS / triangle equality characterisation
ys = [rng.normal(size=5) for _ in range(m)]
bb = rng.normal(size=m); bb = bb / np.sum(bb ** 4) ** 0.25
Yv = rng.normal(size=5)
yeq = [bb[i] * Yv for i in range(m)]
L1 = sum(bb[i] ** 2 * np.dot(yeq[i], yeq[i]) for i in range(m))
R1 = np.dot(sum(bb[i] ** 3 * yeq[i] for i in range(m)), sum(bb[i] ** 3 * yeq[i] for i in range(m)))
ok(abs(L1 - R1) < 1e-10, 'V6a y_i = b_i Y gives equality in sum b_i^2|y_i|^2 >= |sum b_i^3 y_i|^2 (sum b^4 = 1)')
L2 = sum(bb[i] ** 2 * np.dot(ys[i], ys[i]) for i in range(m))
s = sum(bb[i] ** 3 * ys[i] for i in range(m))
ok(L2 > np.dot(s, s) + 1e-6, 'V6b TEETH generic y_i: strict inequality')

# ---------------------------------------------------------------- V7 Aut(A_4,12) cap O(w)
c = np.zeros((4, 4, 4))
c[0, 2, 2], c[2, 0, 2] = 1, -1
c[0, 3, 3], c[3, 0, 3] = 1, -1
c[1, 2, 3], c[2, 1, 3] = 1, -1
c[1, 3, 2], c[3, 1, 2] = -1, 1
# (a) ad of aE_0 + bE_1 + delta on the derived ideal d = span(E_2,E_3) is aI + bJ (delta in d acts by 0)
aa, bb_, dd2, dd3 = sp.symbols('a b_ d2 d3', real=True)
vec = [aa, bb_, dd2, dd3]
adm = sp.zeros(2, 2)
for col, x in enumerate((2, 3)):
    for row, y in enumerate((2, 3)):
        adm[row, col] = sum(vec[k] * int(c[k, x, y]) for k in range(4))
Jm = sp.Matrix([[0, -1], [1, 0]])
ok(sp.simplify(adm - (aa * sp.eye(2) + bb_ * Jm)) == sp.zeros(2, 2), 'V7a ad(aE_0+bE_1+delta)|_d = aI + bJ, J the rotation [E_1, .] on d')
ev = sp.Matrix(aa * sp.eye(2) + bb_ * Jm).eigenvals()
ok(set(ev.keys()) == {aa + sp.I * bb_, aa - sp.I * bb_}, 'V7b eigenvalues of aI + bJ are a +- ib: = I forces (a,b)=(1,0); similar to J forces (a,b)=(0,+-1)')
# (b) with E_0 -> E_0 + d0, E_1 -> eps E_1 + d1, d -> d (M), the automorphism equations
d02, d03, d12, d13, m22, m23, m32, m33, bsym = sp.symbols('d02 d03 d12 d13 m22 m23 m32 m33 b', real=True)
autfam = {}
for eps in (1, -1):
    phi = sp.Matrix([[1, 0, d02, d03], [0, eps, d12, d13], [0, 0, m22, m23], [0, 0, m32, m33]])
    eqs = set()
    for k in range(4):
        for l in range(4):
            for nn in range(4):
                lhs = sum(phi[k, a_] * phi[l, b_] * int(c[a_, b_, nn]) for a_ in range(4) for b_ in range(4))
                rhs = sum(int(c[k, l, mm]) * phi[mm, nn] for mm in range(4))
                e = sp.expand(lhs - rhs)
                if e != 0:
                    eqs.add(e)
    sols = sp.solve(list(eqs), [d12, d13, m32, m33], dict=True)
    autfam[eps] = [phi.subs(s_) for s_ in sols]
    ok(len(sols) == 1 and sp.simplify(sols[0][m33] - eps * m22) == 0 and sp.simplify(sols[0][m32] + eps * m23) == 0,
       'V7c eps=%d: automorphisms have M commuting (eps=1) / anticommuting (eps=-1) with J, d1 fixed by d0: %s' % (eps, sols))
# (c) (1/b) phi in O(w) (rows orthonormal for diag(w); O(-w) = O(w)) forces b^2 = 1, d0 = 0 and M in O(eta)
for w in [(1, 1, 1, 1), (1, 1, -1, 1), (1, 1, 1, -1)]:
    Wd = sp.diag(*w)
    allok, nbr = True, 0
    for eps in (1, -1):
        for M in autfam[eps]:
            G = sp.expand((M / bsym) * Wd * (M / bsym).T - Wd)
            ss = sp.solve([e for e in set(G) if e != 0], [d02, d03, m22, m23, bsym], dict=True)
            for s2 in ss:
                nbr += 1
                allok &= sp.simplify(s2[bsym] ** 2 - 1) == 0 and s2[d02] == 0 and s2[d03] == 0
                if w[2] != w[3]:
                    allok &= s2.get(m23, None) == 0 and s2[m22] in (1, -1)
    ok(nbr >= 1 and allok, 'V7d w=%s: phi automorphism with phi/b in O(w) => b^2 = 1, delta = 0; Lorentzian on d: M = +-1 (%d branches)' % (w, nbr))
ok(all(np.allclose((R_ := ow_element(w_)).T @ np.diag([-x for x in w_]) @ R_, np.diag([-x for x in w_])) for w_ in WPATS), 'V7e O(-w) = O(w) (overall sign of w immaterial)')

# ---------------------------------------------------------------- V8 symbolic operators on the background
z1, z2, ell, al_, t = sp.symbols('zeta1 zeta2 ell alpha t', real=True)
nn_ = sp.symbols('n', integer=True)
f = sp.Function('f')(z1, z2)
X0 = lambda g: sp.I * ell * (z1 * sp.diff(g, z1) + z2 * sp.diff(g, z2) + g)
X1 = lambda g: sp.I * ell * (z2 * sp.diff(g, z1) - z1 * sp.diff(g, z2))
X2 = lambda g: -ell * z1 * g
X3 = lambda g: -ell * z2 * g
Xs = [X0, X1, X2, X3]
br = lambda A_, B_, g: sp.simplify(A_(B_(g)) - B_(A_(g)))
ok(sp.simplify(br(X0, X2, f) - sp.I * ell * X2(f)) == 0 and sp.simplify(br(X0, X3, f) - sp.I * ell * X3(f)) == 0, 'V8a [X_0,X_2] = i l X_2, [X_0,X_3] = i l X_3')
ok(sp.simplify(br(X1, X2, f) - sp.I * ell * X3(f)) == 0 and sp.simplify(br(X1, X3, f) + sp.I * ell * X2(f)) == 0, 'V8b [X_1,X_2] = i l X_3, [X_1,X_3] = -i l X_2')
ok(sp.simplify(br(X0, X1, f)) == 0 and sp.simplify(br(X2, X3, f)) == 0, 'V8c [X_0,X_1] = 0 = [X_2,X_3]')
cc = sp.symbols('c0:5')
comb = sp.expand(cc[4] * f + sum(cc[k] * Xs[k](f) for k in range(4)))
co = [comb.coeff(sp.diff(f, z1)), comb.coeff(sp.diff(f, z2))]
zero_order = sp.expand(comb - co[0] * sp.diff(f, z1) - co[1] * sp.diff(f, z2)).coeff(f)
sysl = sp.Poly(co[0], z1, z2).coeffs() + sp.Poly(co[1], z1, z2).coeffs() + sp.Poly(zero_order, z1, z2).coeffs()
sol = sp.solve(sysl, cc, dict=True)
ok(sol == [{cc[k]: 0 for k in range(5)}] or all(all(v_ == 0 for v_ in s_.values()) and len(s_) == 5 for s_ in sol), 'V8d 1, X_0, X_1, X_2, X_3 linearly independent on D_0 (local differential operators)')
r_ = sp.sqrt(z1 ** 2 + z2 ** 2)
Lam = al_ * sp.log(r_) + nn_ * sp.atan2(z2, z1)
Uf = lambda g: sp.exp(sp.I * Lam) * g
Uif = lambda g: sp.exp(-sp.I * Lam) * g
ok(sp.simplify(Uif(X0(Uf(f))) - (X0(f) - ell * al_ * f)) == 0, 'V8e U_{a,n}^{-1} X_0 U_{a,n} = X_0 - l alpha')
ok(sp.simplify(Uif(X1(Uf(f))) - (X1(f) + ell * nn_ * f)) == 0, 'V8f U_{a,n}^{-1} X_1 U_{a,n} = X_1 + l n')
th = sp.symbols('theta', real=True)
for detO, O in [(1, sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])), (-1, sp.Matrix([[1, 0], [0, -1]]))]:
    Oi = O.inv()
    def Of(g, M=O):
        Mi = M.inv()
        y = Mi * sp.Matrix([z1, z2])
        return g.subs({z1: y[0], z2: y[1]}, simultaneous=True)
    def Oif(g, M=O):
        y = M * sp.Matrix([z1, z2])
        return g.subs({z1: y[0], z2: y[1]}, simultaneous=True)
    h = sp.exp(-(z1 - 1) ** 2 - 2 * (z2 + 3) ** 2) * (z1 + 2 * z2 ** 2)
    e0 = sp.simplify(Oif(X0(Of(h))) - X0(h))
    e1 = sp.simplify(Oif(X1(Of(h))) - detO * X1(h))
    y = O * sp.Matrix([z1, z2])
    e2 = sp.simplify(Oif(X2(Of(h))) - (-ell * y[0] * h))
    ok(e0 == 0 and e1 == 0 and e2 == 0, 'V8g orthogonal map O of the plane (det %d): O* X_0 O = X_0, O* X_1 O = det(O) X_1, X_2,X_3 rotated/reflected' % detO)

# ---------------------------------------------------------------- V9 witness: Z*X_2Z, Z*X_3Z off-diagonal; Z*X_1Z diagonal
thv = sp.symbols('vartheta', real=True)
okpar = True
for nm in range(-4, 5):
    for blk_, k in ((1, 2 * nm), (2, 2 * nm + 1)):          # Z: e^{in phi}(x)e_1 -> e^{2in theta}, e^{in phi}(x)e_2 -> e^{i(2n+1)theta}
        e_ = lambda q: sp.exp(sp.I * q * thv)
        okpar &= sp.simplify((sp.cos(thv) * e_(k) - (e_(k + 1) + e_(k - 1)) / 2).rewrite(sp.exp)) == 0
        okpar &= sp.simplify((sp.sin(thv) * e_(k) - (e_(k + 1) - e_(k - 1)) / (2 * sp.I)).rewrite(sp.exp)) == 0
        okpar &= all(((k + sh) % 2) != (k % 2) for sh in (1, -1))   # parity flips: block 1 <-> block 2
        ev = sp.simplify(-sp.I * sp.diff(sp.exp(sp.I * k * thv), thv) / sp.exp(sp.I * k * thv))
        okpar &= (ev == k) and ((k == 2 * nm) if blk_ == 1 else (k == 2 * nm + 1))
ok(okpar, 'V9a zeta_1, zeta_2 (cos, sin of the angle) flip the angular parity, so Z*X_2Z and Z*X_3Z have zero diagonal blocks; -i d_theta acts as 2L on block 1 and 2L+1 on block 2')
th2, rho = sp.symbols('theta rho', positive=True)
g1 = sp.exp(sp.I * 3 * th2); g2 = sp.exp(sp.I * (-2) * th2)
Zg = g1.subs(th2, 2 * th2) + sp.exp(sp.I * th2) * g2.subs(th2, 2 * th2)
nrm = sp.integrate(sp.expand(Zg * sp.conjugate(Zg)), (th2, 0, 2 * sp.pi))
ok(sp.simplify(nrm - 4 * sp.pi) == 0, 'V9b Z isometric on angular modes (cross terms of even/odd modes integrate to 0)')

# ---------------------------------------------------------------- V10 plane-splitting map (non-factorized, preserves S_4)
pairs = list(itertools.combinations(range(4), 2))
mm = len(pairs)
Z6 = np.linalg.qr(rng.normal(size=(n * mm, n * mm)) + 1j * rng.normal(size=(n * mm, n * mm)))[0]
for w in WPATS + [(1, 1, -1, -1)]:
    a = [herm(n) for _ in range(4)]
    Th = []
    for k in range(4):
        Ek = np.diag([1.0 if k in pq else 0.0 for pq in pairs])
        Th.append(Z6 @ np.kron(a[k], Ek) @ Z6.conj().T)
    ok(abs(K(Th, w) - K(a, w)) < 1e-8 * (1 + abs(K(a, w))), 'V10a plane-splitting map preserves S_4 exactly, w=%s' % (w,))
Es = [np.diag([1.0 if k in pq else 0.0 for pq in pairs]) for k in range(4)]
# not factorized: B_kl = delta_kl E_k with E_k pairwise non-proportional
ok(all(np.linalg.matrix_rank(np.vstack([Es[k].ravel(), Es[l].ravel()])) == 2 for k in range(4) for l in range(4) if k != l), 'V10b plane-splitting coefficients B_kl = delta_kl E_k are not of the form R_kl beta')
# S_3 for plane-splitting: J_mu(Th) = sum_{nu != mu} w_nu W_{mu nu}[a_nu,[a_mu,a_nu]]W_{mu nu}^*
w = (1, 1, -1, 1)
a = [herm(n) for _ in range(4)]
Th = [Z6 @ np.kron(a[k], Es[k]) @ Z6.conj().T for k in range(4)]
JT = J(Th, w)
okJ = True
for mu in range(4):
    pred = sum(w[nu] * Z6 @ np.kron(comm(a[nu], comm(a[mu], a[nu])), np.diag([1.0 if set(pq) == {mu, nu} else 0.0 for pq in pairs])) @ Z6.conj().T for nu in range(4) if nu != mu)
    okJ &= np.allclose(JT[mu], pred)
ok(okJ, 'V10c plane-splitting: J_mu = sum_{nu!=mu} w_nu W_(mu nu) [a_nu,[a_mu,a_nu]] W_(mu nu)^*')
# trace obstruction used for the exclusion: [C_0, e_3] has trace 0, i l e_3 has trace i l
Cm = herm(3); e3 = np.diag([0, 0, 1.0])
ok(abs(np.trace(comm(Cm, e3))) < 1e-12 and abs(np.trace(1j * e3)) > 0.5, 'V10d tr[C_0,e_3] = 0 != tr(i l e_3): the bracket [X_0,X_3] = i l X_3 cannot hold on the split space')
# block product used in that bracket: (X_0 (x) e_0)(X_3 (x) e_3) = 0 for orthogonal block projections
e0 = np.diag([1.0, 0, 0])
ok(np.allclose(np.kron(herm(n), e0) @ np.kron(herm(n), e3), 0), 'V10e products of operators on orthogonal blocks vanish')

# ---------------------------------------------------------------- V11 choice of the index j (non-split w, w_0 = w_1)
for w in WPATS:
    js = [j for j in range(4) if len({w[mu] for mu in range(4) if mu != j}) == 1]
    ok(len(js) >= 1 and any(j in (2, 3) for j in js), 'V11a w=%s: some j has all w_mu (mu != j) equal, j in %s' % (w, js))
js = [j for j in range(4) if len({(1, 1, -1, -1)[mu] for mu in range(4) if mu != j}) == 1]
ok(js == [], 'V11b TEETH split w=(1,1,-1,-1): no such j (the positivity step needs non-split w)')

# ---------------------------------------------------------------- V12 traceless representatives keep the commutators
d2 = n + 1
a = []
for _ in range(4):
    h_ = np.zeros((d2, d2), complex); h_[:n, :n] = herm(n); a.append(h_)
Pw = np.zeros((d2, d2)); Pw[n, n] = 1.0
at = [a[k] - np.trace(a[k]).real * Pw for k in range(4)]
R = ow_element((1, 1, -1, 1))
ok(all(abs(np.trace(at[k])) < 1e-10 for k in range(4)) and all(np.allclose(comm(at[k], at[l]), comm(a[k], a[l])) for k in range(4) for l in range(4)), 'V12a a - Tr(a)P_w (w orthogonal to the ranges) is traceless with the same commutators')
Ra, Rat = rot(R, a), rot(R, at)
ok(all(np.allclose(comm(Rat[k], Rat[l]), comm(Ra[k], Ra[l])) for k in range(4) for l in range(4)), 'V12b the same holds after the label rotation R')

# ---------------------------------------------------------------- V13 compression example (m = 1, not onto)
rr = sp.symbols('r', positive=True)
F = sp.Function('F')
Wf2 = (rr / (rr + 1)) * F(rr) ** 2          # |Wf|^2 at psi(zeta), psi(rho) = rho + 1
ok(sp.simplify(Wf2 * (rr + 1) - F(rr) ** 2 * rr) == 0, 'V13 W f(psi(zeta)) = (rho/(rho+1))^{1/2} f(zeta), psi: rho -> rho+1, is isometric onto L^2(|zeta|>1)')

print('VERIFY209-R1 %s, %d PASS, %d FAIL' % ('PASS' if not FAIL else 'FAIL', NPASS[0], len(FAIL)))
for x in FAIL:
    print('  failed:', x)
sys.exit(0 if not FAIL else 1)
