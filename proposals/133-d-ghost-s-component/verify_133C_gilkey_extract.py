# -*- coding: utf-8 -*-
# Script 133C: convention-free check of the a1 data by Gilkey extraction
# directly from the bundle operators (no use of the Nt-rewriting of 133A/B).
# On the Lorentz frame bundle (realisation of 133A), take fluctuations with
# arbitrary symbolic frame components F_i(y) at u = 1 (equivariant
# extension by u^-1 factors), apply the operator, read the coefficients
#     P = -(g^{mu nu} d_mu d_nu + a^mu d_mu + b)    (P = minus the operator),
# and form (Gilkey) w_mu = 1/2 g_{mu nu}(a^nu + g^{rs} Gam^nu_rs),
#     E_G = b - g^{mu nu}(d_mu w_nu + w_mu w_nu - w_s Gam^s_mu nu),
#     a1 = tr(R/6 + E_G)  (= appA tr(R/6 - E) with E = -E_G).
# Operators:
#   ghost  Q   Lam = sum_a eta^aa [D_a,[D_a,Lam]],  Lam = xi^a D_a + 1/2 lam^cd S_cd
#              (10 components);  expected a1 = 5R/3, tr E_G = 0.
#   fluct  M_D A_b = sum_a eta^aa ([D_a,[D_a,A_b]] - 2 [[D_a,D_b],A_a]),
#              A_b = h_b^c D_c + 1/2 w_b^cd S_cd + al_b  (44 components);
#              expected tr E_G = -22 R (E_appA = 2K, tr K = 11 R),
#              a1 = 44R/6 - 22R = -44R/3.
#   scalar ghost phi (function): Q phi = D^a D_a phi, a1 = R/6.
# Operators are first-order differential operators X + f (vector field X on
# Z, function f); [X+f, Y+g] = [X,Y] + X(g) - Y(f).
import sys
import sympy as sp

sys.setrecursionlimit(10000)
PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  " + extra) if extra else ""), flush=True)


ys = sp.symbols('y0:4')
U = sp.Matrix(4, 4, lambda i, j: sp.Symbol('u%d%d' % (i, j)))
uvars = [U[i, j] for i in range(4) for j in range(4)]
allv = list(ys) + uvars
NV = len(allv)
ONE = {U[i, j]: (1 if i == j else 0) for i in range(4) for j in range(4)}


def vapp(X, f):
    return sum(X[i] * sp.diff(f, allv[i]) for i in range(NV) if X[i] != 0)


def br(P, Q):
    X, f = P
    Y, g = Q
    Z = [sp.expand(vapp(X, Y[i]) - vapp(Y, X[i])) for i in range(NV)]
    return (Z, sp.expand(vapp(X, g) - vapp(Y, f)))


def add(P, Q, c=1):
    return ([P[0][i] + c * Q[0][i] for i in range(NV)], P[1] + c * Q[1])


def scal(c, P):
    return ([c * x for x in P[0]], c * P[1])


def zero():
    return ([sp.Integer(0)] * NV, sp.Integer(0))


def geometry(tet, eta):
    E = sp.Matrix(4, 4, lambda a, m: sp.sympify(tet[a][m]))
    cot = sp.simplify(E.inv())
    g = sp.simplify(cot * sp.diag(*eta) * cot.T)
    gu = sp.simplify(g.inv())
    Gam = [[[sp.simplify(sum(gu[r, s] * (sp.diff(g[s, m], ys[q]) + sp.diff(g[s, q], ys[m])
                                          - sp.diff(g[m, q], ys[s])) for s in range(4)) / 2)
             for q in range(4)] for m in range(4)] for r in range(4)]
    w = [[[sp.simplify(sum(cot[nu, c] * (sp.diff(E[gg, nu], ys[mu])
                                          + sum(Gam[nu][mu][l] * E[gg, l] for l in range(4)))
                           for nu in range(4)))
           for gg in range(4)] for c in range(4)] for mu in range(4)]

    def Riem(r, s, m, q):
        t = sp.diff(Gam[r][q][s], ys[m]) - sp.diff(Gam[r][m][s], ys[q])
        for l in range(4):
            t += Gam[r][m][l] * Gam[l][q][s] - Gam[r][q][l] * Gam[l][m][s]
        return t
    Rs = sp.simplify(sum(gu[s, q] * Riem(r, s, r, q) for r in range(4) for s in range(4) for q in range(4)))
    return dict(E=E, cot=cot, g=g, gu=gu, Gam=Gam, w=w, eta=eta, Rs=Rs)


def fields(G):
    E, w, eta = G['E'], G['w'], G['eta']
    D = []
    for a in range(4):
        X = [sp.Integer(0)] * NV
        for b in range(4):
            for mu in range(4):
                pre = U[a, b] * E[b, mu]
                if pre == 0:
                    continue
                X[mu] += pre
                for f in range(4):
                    for c in range(4):
                        co = sum(U[f, gg] * w[mu][c][gg] for gg in range(4))
                        if co != 0:
                            X[4 + 4 * f + c] += -pre * co
        D.append(([sp.expand(x) for x in X], sp.Integer(0)))
    S = {}
    for c in range(4):
        for d in range(4):
            X = [sp.Integer(0)] * NV
            for a in range(4):
                for e in range(4):
                    Gae = (eta[a] if (a == d and e == c) else 0) - (eta[a] if (a == c and e == d) else 0)
                    if Gae:
                        for b in range(4):
                            X[4 + 4 * a + b] += Gae * U[e, b]
            S[(c, d)] = ([sp.expand(x) for x in X], sp.Integer(0))
    return D, S


pairs = [(c, d) for c in range(4) for d in range(4) if c < d]


def decompose_u1(P, D, S, G):
    """At u = 1 (symbolic y): P = b^a D_a + sum l^cd S_cd + f. Returns 11 comps."""
    X, f = P
    X1 = [sp.expand(x.subs(ONE)) for x in X]
    cot = G['cot']
    bvec = [sp.expand(sum(cot[m, a] * X1[m] for m in range(4))) for a in range(4)]
    vert = [X1[4 + k] - sum(bvec[a] * D[a][0][4 + k].subs(ONE) for a in range(4)) for k in range(16)]
    # S_cd at u=1: component (4*a+b) = G_cd_a^b
    l = {}
    for (c, d) in pairs:
        # (G_cd)_c^d entry index a=c? (G_cd)_a^e = eta_ad d^e_c - eta_ac d^e_d ; at a=d,e=c value eta_dd
        k = 4 * d + c
        l[(c, d)] = sp.expand(vert[k] / G['eta'][d])
    return bvec + [l[p] for p in pairs] + [sp.expand(f.subs(ONE))]


def extract(outs, Fs, G):
    """outs[i] expression linear in Fs[j](y) and derivatives. Returns
    second-order coefficient check, a^mu (matrices), b (matrix)."""
    n = len(Fs)
    a = [sp.zeros(n, n) for _ in range(4)]
    b = sp.zeros(n, n)
    sec_ok = True
    gu = G['gu']
    for i in range(n):
        e = sp.expand(outs[i])
        for j in range(n):
            Fj = Fs[j]
            for m in range(4):
                for q in range(m, 4):
                    c = e.coeff(sp.Derivative(Fj, ys[m], ys[q]) if m != q else sp.Derivative(Fj, (ys[m], 2)))
                    target = (gu[m, q] * (1 if m == q else 2)) if i == j else 0
                    if sp.simplify(c - target) != 0:
                        sec_ok = False
            for m in range(4):
                a[m][i, j] = e.coeff(sp.Derivative(Fj, ys[m]))
    # b: set all derivatives to zero, then coefficient of F_j
    for i in range(n):
        e = sp.expand(outs[i])
        dz = {}
        for Fj in Fs:
            for m in range(4):
                for q in range(m, 4):
                    dz[sp.Derivative(Fj, ys[m], ys[q]) if m != q else sp.Derivative(Fj, (ys[m], 2))] = 0
                dz[sp.Derivative(Fj, ys[m])] = 0
        e0 = sp.expand(e.subs(dz))
        for j, Fj in enumerate(Fs):
            b[i, j] = e0.coeff(Fj)
    return sec_ok, a, b


def gilkey_trE(a, b, G, pt):
    """Operator  O = g dd + a d + b  (O = -P).  E_G of P."""
    n = b.shape[0]
    g, gu, Gam = G['g'], G['gu'], G['Gam']
    Gcon = [sum(gu[r, s] * Gam[nu][r][s] for r in range(4) for s in range(4)) for nu in range(4)]
    w = [sum((g[m, nu] * (a[nu] + Gcon[nu] * sp.eye(n)) for nu in range(4)), sp.zeros(n, n)) / 2 for m in range(4)]
    sub = {ys[i]: pt[i] for i in range(4)}
    E = b.copy()
    for m in range(4):
        for nu in range(4):
            if gu[m, nu] == 0:
                continue
            dw = w[nu].diff(ys[m])
            term = dw + w[m] * w[nu] - sum((w[s] * Gam[s][m][nu] for s in range(4)), sp.zeros(n, n))
            E -= gu[m, nu] * term
    trE = E.trace().subs(sub)
    return sp.simplify(trE)


def run(name, tet, eta, pt, do_fluct):
    print("=== " + name, flush=True)
    G = geometry(tet, eta)
    D, S = fields(G)
    etaM = sp.diag(*eta)
    Uinv = etaM * U.T * etaM
    Rpt = sp.simplify(G['Rs'].subs({ys[i]: pt[i] for i in range(4)}))
    # ---- ghost (10 comps) + scalar ghost
    Fs = [sp.Function('F%d' % i)(*ys) for i in range(11)]
    V = Fs[0:4]
    L = {p: Fs[4 + k] for k, p in enumerate(pairs)}
    xi = [sp.expand(sum(V[b] * Uinv[b, a] for b in range(4))) for a in range(4)]
    Lam = zero()
    for a in range(4):
        Lam = add(Lam, scal(xi[a], D[a]))
    for (c, d) in pairs:
        lcd = sp.expand(sum((L[(f, gg)] if (f, gg) in L else (-L[(gg, f)] if (gg, f) in L else 0))
                            * Uinv[f, c] * Uinv[gg, d] for f in range(4) for gg in range(4) if f != gg))
        Lam = add(Lam, scal(lcd, S[(c, d)]))   # 1/2 * 2 (c<d and d>c terms)
    Lam = (Lam[0], sp.expand(Fs[10]))          # scalar ghost phi (invariant function)
    out = zero()
    for a in range(4):
        out = add(out, scal(eta[a], br(D[a], br(D[a], Lam))))
    comps = decompose_u1(out, D, S, G)
    sec_ok, aa, bb = extract(comps, Fs, G)
    chk(name + ": ghost principal symbol g^{mu nu} 1", sec_ok)
    trE = gilkey_trE(aa, bb, G, pt)
    # restrict to the 10-block and the scalar separately: E is block-diagonal at F=0
    a1 = sp.simplify(11 * Rpt / 6 + trE)
    chk(name + ": ghost+phi tr E_G = 0", sp.simplify(trE) == 0, "trE=" + str(trE) + " R=" + str(Rpt))
    chk(name + ": a1(Q) + a1(phi) = 5R/3 + R/6", sp.simplify(a1 - sp.Rational(11, 6) * Rpt) == 0)
    # tooth: M-reading has tr E_G = +R (E_G = Ric on TM) -> differs where R != 0
    chk(name + ": tooth tr E_G(M) = R differs (R != 0)", sp.simplify(Rpt) != 0)
    if not do_fluct:
        return
    # ---- fluctuation (44 comps): A_b = h_b^c D_c + 1/2 w_b^cd S_cd + al_b
    Hs = [[sp.Function('H%d_%d' % (b, c))(*ys) for c in range(4)] for b in range(4)]
    Ws = [{p: sp.Function('W%d_%d%d' % (b, p[0], p[1]))(*ys) for p in pairs} for b in range(4)]
    As = [sp.Function('Al%d' % b)(*ys) for b in range(4)]
    Fl = []
    for b in range(4):
        Fl += Hs[b] + [Ws[b][p] for p in pairs] + [As[b]]

    def Wv(b, f, gg):
        if (f, gg) in Ws[b]:
            return Ws[b][(f, gg)]
        if (gg, f) in Ws[b]:
            return -Ws[b][(gg, f)]
        return 0
    A = []
    for b in range(4):
        P = zero()
        for c in range(4):
            hbc = sp.expand(sum(Hs[f][gg] * Uinv[f, b] * Uinv[gg, c] for f in range(4) for gg in range(4)))
            P = add(P, scal(hbc, D[c]))
        for (c, d) in pairs:
            wcd = sp.expand(sum(Wv(f, gg, hh) * Uinv[f, b] * Uinv[gg, c] * Uinv[hh, d]
                                for f in range(4) for gg in range(4) for hh in range(4) if gg != hh))
            P = add(P, scal(wcd, S[(c, d)]))
        al = sp.expand(sum(As[f] * Uinv[f, b] for f in range(4)))
        P = (P[0], al)
        A.append(P)
    outs = []
    Kout = []
    for b in range(4):
        o = zero()
        k = zero()
        for a in range(4):
            o = add(o, scal(eta[a], br(D[a], br(D[a], A[b]))))
            k = add(k, scal(eta[a], br(br(D[a], D[b]), A[a])))
        o = add(o, k, -2)
        outs += decompose_u1(o, D, S, G)
        Kout += decompose_u1(k, D, S, G)
    sec_ok, aa, bb = extract(outs, Fl, G)
    chk(name + ": fluct principal symbol g^{mu nu} 1", sec_ok)
    trE = gilkey_trE(aa, bb, G, pt)
    chk(name + ": fluct tr E_G = -22 R", sp.simplify(trE + 22 * Rpt) == 0, "trE=" + str(trE))
    # K is order zero: its trace on the 44-dim fibre is 11 R
    _, ka, kb = extract(Kout, Fl, G)
    kzero = all(sp.simplify(ka[m].subs({ys[i]: pt[i] for i in range(4)})) == sp.zeros(44, 44) for m in range(4))
    trK = sp.simplify(kb.trace().subs({ys[i]: pt[i] for i in range(4)}))
    chk(name + ": K = [[D_a,D_b],A^a] order zero, tr K = 11 R", kzero and sp.simplify(trK - 11 * Rpt) == 0,
        "trK=" + str(trK))
    a1f = sp.simplify(44 * Rpt / 6 + trE)
    chk(name + ": a1(fluct) = -44R/3", sp.simplify(a1f + sp.Rational(44, 3) * Rpt) == 0)


t, z, th, ph = ys
LOR = (-1, 1, 1, 1)
tet_S2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1 / sp.sin(th)]]
pt_S2 = (sp.Rational(1, 3), sp.Rational(1, 2), sp.pi / 3, sp.Rational(1, 5))
Asc = 1 + t ** 2
tet_FL = [[1, 0, 0, 0], [0, 1 / Asc, 0, 0], [0, 0, 1 / Asc, 0], [0, 0, 0, 1 / Asc]]
pt_FL = (sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5))
mode = sys.argv[1] if len(sys.argv) > 1 else "ghost"
if mode == "ghost":
    run("S2xR2", tet_S2, LOR, pt_S2, False)
    run("FLRW", tet_FL, LOR, pt_FL, False)
    run("S2xR2-euclid", tet_S2, (1, 1, 1, 1), pt_S2, False)
elif mode == "fluct":
    run("S2xR2", tet_S2, LOR, pt_S2, True)
elif mode == "fluctFLRW":
    run("FLRW", tet_FL, LOR, pt_FL, True)
print("SUMMARY 133C[%s]: %d/%d PASS" % (mode, len(PASS), len(PASS) + len(FAIL)))
sys.exit(0 if not FAIL else 1)
