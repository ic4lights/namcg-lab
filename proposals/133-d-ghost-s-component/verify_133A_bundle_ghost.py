# -*- coding: utf-8 -*-
# Script 133A: the matrix background-gauge ghost operator on the
# first-order invariant ghost class of the D1 first-order equivariant class
# (appH L1616-1636), realised on the Lorentz frame bundle Z of a supplied
# geometric background (N = infinity, unitary fibre; the finite-N
# anti-Hermitian bracket-retaining class is trivial by appH L1742).
#
# Realisation (verbatim L1622 coordinates, ambient GL(4) chart for u):
#   D_a = u_a^b e_b^mu (d_mu - u_f^g w_mu^c_g d/du_f^c),   F = A = t = 0,
#   S_cd = left action on the label index, (G_cd)_a^e = eta_ad d^e_c - eta_ac d^e_d.
# Ghost fluctuation (first-order, S-invariant):
#   Lam = xi^a D_a + 1/2 lam^{cd} S_cd,
#   xi^a = V^b (u^-1)_b^a,  lam^{cd} = L^{fg} (u^-1)_f^c (u^-1)_g^d,
#   V a base vector field, L a base 2-form (frame components at u = 1).
# Ghost operator Q Lam = sum_a eta^aa [D_a,[D_a,Lam]]  (the printed
# [X^a,[X_a,.]] up to the overall sign of X = i D).
# Claims checked (exact arithmetic at sample points):
#  A0  [S_cd, D_a] = eta_ad D_c - eta_ac D_d;  [D_a,D_b] vertical (T = 0);
#      vertical part = 1/2 Rh_ab^cd S_cd with Rh_ab^cd = sR * Riem^cd_ab,
#      sR = -1 derived (the L1630 identification sign).
#  A1  [S_cd, Lam] = 0 at u = 1 and at a random Lorentz u (invariance).
#  A2  Q Lam = xi'^a D_a + 1/2 lam'^cd S_cd with (Nabla = Levi-Civita,
#      frame components, Rh as in A0):
#        xi'^e  = Lap V^e + Rh_ab^ae V^b + 2 Nabla_a L^ae
#               = Lap V^e - Ric^e_b V^b + 2 Nabla_a L^ae,
#        lam'^cd = Lap L^cd + L^ab Rh_ab^cd + 2 (Nabla^a V^b) Rh_ab^cd
#                  + V^b Nabla^a Rh_ab^cd,
#      i.e. Q = g^ab Nt_a Nt_b with Nt = Nabla + C (E = 0), C_a(V) = i_V Rh_a,
#      C_a(L) = -L^c_a.
#  A3  teeth: the M-reading (xi' = Lap V + Ric V, lam' = 0) FAILS where
#      Ric != 0 or L != 0; flipping sR FAILS; dropping the S-component of
#      the fluctuation (L = 0) leaves a non-zero S-valued output (the
#      fluctuation subspace A.D is not invariant).
import sys
import random
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  " + extra) if extra else ""))


n = 4
ys = sp.symbols('y0:4')
U = sp.Matrix(4, 4, lambda i, j: sp.Symbol('u%d%d' % (i, j)))
uvars = [U[i, j] for i in range(4) for j in range(4)]
allv = list(ys) + uvars
NV = len(allv)


def vf_apply(X, f):
    return sp.expand(sum(X[i] * sp.diff(f, allv[i]) for i in range(NV) if X[i] != 0))


def vf_bracket(X, Y):
    return [sp.expand(vf_apply(X, Y[i]) - vf_apply(Y, X[i])) for i in range(NV)]


def geometry(tet, eta):
    """tet[a][mu] = e_a^mu (frame vectors). Returns base data."""
    E = sp.Matrix(4, 4, lambda a, m: sp.sympify(tet[a][m]))
    cot = sp.simplify(E.inv())           # cot[mu, a] = e^a_mu
    etaM = sp.diag(*eta)
    g = sp.simplify(cot * etaM * cot.T)  # g_mu nu
    gu = sp.simplify(g.inv())
    Gam = [[[sp.simplify(sum(gu[r, s] * (sp.diff(g[s, m], ys[q]) + sp.diff(g[s, q], ys[m])
                                          - sp.diff(g[m, q], ys[s])) for s in range(4)) / 2)
             for q in range(4)] for m in range(4)] for r in range(4)]  # Gam[r][m][q]

    def Riem(r, s, m, q):  # eq:riemann R^r_{s m q}
        t = sp.diff(Gam[r][q][s], ys[m]) - sp.diff(Gam[r][m][s], ys[q])
        for l in range(4):
            t += Gam[r][m][l] * Gam[l][q][s] - Gam[r][q][l] * Gam[l][m][s]
        return t
    # spin connection w_mu^c_g = e^c_nu (d_mu e_g^nu + Gam^nu_mu lam e_g^lam)
    w = [[[sp.simplify(sum(cot[nu, c] * (sp.diff(E[gg, nu], ys[mu])
                                          + sum(Gam[nu][mu][l] * E[gg, l] for l in range(4)))
                           for nu in range(4)))
           for gg in range(4)] for c in range(4)] for mu in range(4)]   # w[mu][c][g]
    return dict(E=E, cot=cot, g=g, gu=gu, Gam=Gam, Riem=Riem, w=w, eta=eta)


def bundle_fields(G):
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
        D.append([sp.expand(x) for x in X])
    S = {}
    for c in range(4):
        for d in range(4):
            X = [sp.Integer(0)] * NV
            for a in range(4):
                for e in range(4):
                    Gae = (eta[a] if (a == d and e == c) else 0) - (eta[a] if (a == c and e == d) else 0)
                    if Gae == 0:
                        continue
                    for b in range(4):
                        X[4 + 4 * a + b] += Gae * U[e, b]
            S[(c, d)] = [sp.expand(x) for x in X]
    return D, S


def lorentz_inv(eta):
    etaM = sp.diag(*eta)
    return etaM * U.T * etaM   # u^-1 on O(eta) (u^T eta u = eta)


def at_point(expr, pt, uval):
    sub = {ys[i]: pt[i] for i in range(4)}
    sub.update({U[i, j]: uval[i, j] for i in range(4) for j in range(4)})
    return sp.nsimplify(sp.simplify(sp.sympify(expr).subs(sub)), rational=False)


def decompose(X, D, S, pt, uval, eta):
    """Write X = b^a D_a + sum_{c<d} l^cd S_cd at (pt, uval)."""
    pairs = [(c, d) for c in range(4) for d in range(4) if c < d]
    cols = [D[a] for a in range(4)] + [S[p] for p in pairs]
    A = sp.Matrix(NV, len(cols), lambda i, j: at_point(cols[j][i], pt, uval))
    bvec = sp.Matrix(NV, 1, lambda i, j: at_point(X[i], pt, uval))
    sol, params = A.gauss_jordan_solve(bvec)
    sol = sol.subs({p: 0 for p in params})
    res = sp.simplify(A * sol - bvec)
    return [sp.simplify(s) for s in sol[:4]], {pairs[k]: sp.simplify(sol[4 + k]) for k in range(6)}, \
        all(sp.simplify(r) == 0 for r in res)


def frame_tensors(G, Vc, Lc, pt):
    """Base predictions (frame components at pt) for given coordinate
    vector V^mu and 2-form L^{mu nu}."""
    gu, Gam, cot, E, eta = G['gu'], G['Gam'], G['cot'], G['E'], G['eta']
    Riem = G['Riem']
    Rco = [[[[sp.simplify(Riem(r, s, m, q)) for q in range(4)] for m in range(4)]
            for s in range(4)] for r in range(4)]
    g = G['g']
    # nabla V: NV[m][r] = nabla_m V^r ; Lap V^r
    NVv = [[sp.diff(Vc[r], ys[m]) + sum(Gam[r][m][l] * Vc[l] for l in range(4)) for r in range(4)]
           for m in range(4)]
    NNV = [[[sp.diff(NVv[q][r], ys[m]) + sum(Gam[r][m][l] * NVv[q][l] for l in range(4))
             - sum(Gam[l][m][q] * NVv[l][r] for l in range(4)) for r in range(4)]
            for q in range(4)] for m in range(4)]
    LapV = [sum(gu[m, q] * NNV[m][q][r] for m in range(4) for q in range(4)) for r in range(4)]
    Ric = [[sum(Rco[r][m][r][q] for r in range(4)) for q in range(4)] for m in range(4)]
    RicV = [sum(gu[r, s] * Ric[s][q] * Vc[q] for s in range(4) for q in range(4)) for r in range(4)]
    # nabla L^{rs}
    NL = [[[sp.diff(Lc[r][s], ys[m]) + sum(Gam[r][m][l] * Lc[l][s] + Gam[s][m][l] * Lc[r][l]
                                            for l in range(4)) for s in range(4)] for r in range(4)]
          for m in range(4)]
    NNL = [[[[sp.diff(NL[q][r][s], ys[m])
              + sum(Gam[r][m][l] * NL[q][l][s] + Gam[s][m][l] * NL[q][r][l] - Gam[l][m][q] * NL[l][r][s]
                    for l in range(4))
              for s in range(4)] for r in range(4)] for q in range(4)] for m in range(4)]
    LapL = [[sum(gu[m, q] * NNL[m][q][r][s] for m in range(4) for q in range(4)) for s in range(4)]
            for r in range(4)]
    divL = [sum(NL[m][m][s] for m in range(4)) for s in range(4)]     # nabla_a L^{a s}
    # Riem with pair raised: Rup[c][d][m][q] = R^{cd}_{mq} = g^{d s} R^c_{s m q}
    Rup = [[[[sum(gu[d, s] * Rco[c][s][m][q] for s in range(4)) for q in range(4)] for m in range(4)]
            for d in range(4)] for c in range(4)]
    # nabla_p R^{cd}_{mq}
    def NR(p, c, d, m, q):
        t = sp.diff(Rup[c][d][m][q], ys[p])
        for l in range(4):
            t += Gam[c][p][l] * Rup[l][d][m][q] + Gam[d][p][l] * Rup[c][l][m][q]
            t -= Gam[l][p][m] * Rup[c][d][l][q] + Gam[l][p][q] * Rup[c][d][m][l]
        return t
    out = {}
    sub = {ys[i]: pt[i] for i in range(4)}
    ev = lambda e: sp.simplify(sp.sympify(e).subs(sub))
    # coordinate-component predictions, parametrised by sR (Rh = sR*Riem^{cd}_{ab})
    sR = sp.Symbol('sR')
    xi_c = []
    for e in range(4):
        # Rh_ab^{ae} V^b = sR * R^{ae}_{ab} V^b = sR * g^{e s} R^a_{s a b} V^b = sR*Ric^e_b V^b
        xi_c.append(ev(LapV[e] + sR * RicV[e] + 2 * divL[e]))
    lam_c = [[None] * 4 for _ in range(4)]
    for c in range(4):
        for d in range(4):
            t = LapL[c][d] + sR * sum(Lc[a][b] * Rup[c][d][a][b] for a in range(4) for b in range(4))
            t += 2 * sR * sum(gu[a, p] * NVv[p][b] * Rup[c][d][a][b]
                              for a in range(4) for p in range(4) for b in range(4))
            t += sR * sum(gu[a, p] * NR(p, c, d, a, b) * Vc[b] for a in range(4) for p in range(4)
                          for b in range(4))
            lam_c[c][d] = ev(t)
    # Mreading: Lap V + Ric V
    M_c = [ev(LapV[e] + RicV[e]) for e in range(4)]
    cotp = cot.subs(sub)
    # convert coordinate -> frame components: X^a = e^a_mu X^mu
    fr = lambda vec: [sp.simplify(sum(cotp[m, a] * vec[m] for m in range(4))) for a in range(4)]
    xi_f = fr(xi_c)
    M_f = fr(M_c)
    lam_f = {}
    for c in range(4):
        for d in range(4):
            if c < d:
                lam_f[(c, d)] = sp.simplify(sum(cotp[m, c] * cotp[q, d] * lam_c[m][q]
                                                for m in range(4) for q in range(4)))
    RicN = [[ev(Ric[a][b]) for b in range(4)] for a in range(4)]
    return xi_f, lam_f, M_f, sR, RicN


def run_case(name, tet, eta, Vframe, Lframe, pt, rnd_u=None, full=True):
    print("=== case " + name)
    G = geometry(tet, eta)
    D, S = bundle_fields(G)
    one = sp.eye(4)
    # A0 relations
    ok_rel = True
    for (c, d), Scd in S.items():
        if c >= d:
            continue
        for a in range(4):
            lhs = vf_bracket(Scd, D[a])
            rhs = [eta[a] * (1 if a == d else 0) * D[c][i] - eta[a] * (1 if a == c else 0) * D[d][i]
                   for i in range(NV)]
            if any(sp.expand(lhs[i] - rhs[i]) != 0 for i in range(NV)):
                ok_rel = False
    chk(name + ":A0 [S,D]=eta D (exact, all u)", ok_rel)
    # [D_a,D_b] decomposition at u=1
    sRfound = set()
    vert_ok = True
    for a in range(4):
        for b in range(a + 1, 4):
            br = vf_bracket(D[a], D[b])
            bb, ll, ok = decompose(br, D, S, pt, one, eta)
            if not ok or any(sp.simplify(x) != 0 for x in bb):
                vert_ok = False
            # compare ll[(c,d)] (coefficient of S_cd, c<d) with Rh_ab^{cd} = sR Riem^{cd}_{ab} (frame)
            cotp = G['cot'].subs({ys[i]: pt[i] for i in range(4)})
            Ep = G['E'].subs({ys[i]: pt[i] for i in range(4)})
            gu = G['gu']
            for (c, d), val in ll.items():
                # frame Riem^{cd}_{ab} = e^c_r e^d_s R^{rs}_{mq} e_a^m e_b^q
                tot = 0
                for r in range(4):
                    for s_ in range(4):
                        for m in range(4):
                            for q in range(4):
                                if cotp[r, c] == 0 or cotp[s_, d] == 0 or Ep[a, m] == 0 or Ep[b, q] == 0:
                                    continue
                                Rv = sum(gu[s_, t] * G['Riem'](r, t, m, q) for t in range(4))
                                tot += cotp[r, c] * cotp[s_, d] * Ep[a, m] * Ep[b, q] * \
                                    Rv.subs({ys[i]: pt[i] for i in range(4)})
                tot = sp.simplify(tot)
                if tot != 0:
                    sRfound.add(sp.simplify(val / tot))
                elif sp.simplify(val) != 0:
                    sRfound.add('mismatch')
    chk(name + ":A0 [D_a,D_b] vertical (T=0, F=0)", vert_ok)
    chk(name + ":A0 vertical = 1/2 Rh S with Rh = -Riem (sR=-1 derived)", sRfound <= {-1},
        "ratios=" + str(sRfound))
    if not full:
        return
    # ghost fluctuation
    Uinv = lorentz_inv(eta)
    Vc = [sp.simplify(sum(G['E'][b, m] * Vframe[b] for b in range(4))) for m in range(4)]  # coord V^mu
    # frame 2-form L^{fg} -> coordinate L^{mu nu} = e_f^mu e_g^nu L^{fg}
    Lc = [[sp.simplify(sum(G['E'][f, m] * G['E'][gg, q] * Lframe[f][gg] for f in range(4) for gg in range(4)))
           for q in range(4)] for m in range(4)]
    xi = [sp.expand(sum(sp.sympify(Vframe[b]) * Uinv[b, a] for b in range(4))) for a in range(4)]
    lam = [[sp.expand(sum(sp.sympify(Lframe[f][gg]) * Uinv[f, c] * Uinv[gg, d] for f in range(4) for gg in range(4)))
            for d in range(4)] for c in range(4)]
    Lam = [sp.Integer(0)] * NV
    for a in range(4):
        for i in range(NV):
            Lam[i] += xi[a] * D[a][i]
    for c in range(4):
        for d in range(4):
            if lam[c][d] != 0:
                for i in range(NV):
                    Lam[i] += sp.Rational(1, 2) * lam[c][d] * S[(c, d)][i]
    Lam = [sp.expand(x) for x in Lam]
    # A1 invariance
    inv_ok = True
    uvals = [one]
    if rnd_u is not None:
        uvals.append(rnd_u)
    for (c, d), Scd in S.items():
        if c >= d:
            continue
        br = vf_bracket(Scd, Lam)
        for uv in uvals:
            if any(at_point(br[i], pt, uv) != 0 for i in range(NV)):
                inv_ok = False
    chk(name + ":A1 [S_cd, Lam] = 0 (u=1" + (", random Lorentz u)" if rnd_u is not None else ")"), inv_ok)
    # A2 ghost operator
    QL = [sp.Integer(0)] * NV
    for a in range(4):
        inner = vf_bracket(D[a], Lam)
        outer = vf_bracket(D[a], inner)
        for i in range(NV):
            QL[i] += eta[a] * outer[i]
    bb, ll, ok = decompose(QL, D, S, pt, one, eta)
    chk(name + ":A2 Q Lam in span{D,S} at u=1", ok)
    xi_f, lam_f, M_f, sR, RicN = frame_tensors(G, Vc, Lc, pt)
    good = all(sp.simplify(bb[e] - xi_f[e].subs(sR, -1)) == 0 for e in range(4)) and \
        all(sp.simplify(ll[p] - lam_f[p].subs(sR, -1)) == 0 for p in ll)
    chk(name + ":A2 Q = Nt^a Nt_a formula (D and S components, sR=-1)", good)
    if not good:
        print("DBG pred D", [sp.nsimplify(xi_f[e].subs(sR, -1)) for e in range(4)])
        print("DBG pred S", {p: sp.simplify(lam_f[p].subs(sR, -1)) for p in lam_f})
    # A3 teeth
    flip = all(sp.simplify(bb[e] - xi_f[e].subs(sR, 1)) == 0 for e in range(4)) and \
        all(sp.simplify(ll[p] - lam_f[p].subs(sR, 1)) == 0 for p in ll)
    ricnz = any(RicN[a][b] != 0 for a in range(4) for b in range(4))
    chk(name + ":A3 tooth sR=+1 rejected", not flip)
    Mread = all(sp.simplify(bb[e] - M_f[e]) == 0 for e in range(4)) and all(sp.simplify(ll[p]) == 0 for p in ll)
    chk(name + ":A3 M-reading (D: Lap+Ric, S: 0) rejected", not Mread,
        "Ric!=0" if ricnz else "Ric=0 (rejection via S-output / L)")
    print("REC " + name + " D-out=" + str(bb) + " S-out=" + str({k: v for k, v in ll.items() if v != 0}))
    return bb, ll


t, z, th, ph = ys
LOR = (-1, 1, 1, 1)
random.seed(133)


def rand_lorentz():
    # boost along x with rapidity tanh = 3/5 times rotation in yz (exact rationals)
    B = sp.Matrix([[sp.Rational(5, 4), sp.Rational(3, 4), 0, 0], [sp.Rational(3, 4), sp.Rational(5, 4), 0, 0],
                   [0, 0, 1, 0], [0, 0, 0, 1]])
    R = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, sp.Rational(3, 5), -sp.Rational(4, 5)],
                   [0, 0, sp.Rational(4, 5), sp.Rational(3, 5)]])
    u = B * R
    etaM = sp.diag(*LOR)
    assert sp.simplify(u.T * etaM * u - etaM) == sp.zeros(4)
    return u


ru = rand_lorentz()

mode = sys.argv[1] if len(sys.argv) > 1 else "all"

# test fluctuations (frame components, polynomial in coordinates)
V1 = [1 + z, t * th, sp.Integer(2) - ph, t + th * th]
L1 = [[0] * 4 for _ in range(4)]
for (c, d, val) in [(0, 1, 1 + th), (0, 2, z), (1, 3, t * ph), (2, 3, sp.Integer(3) + t)]:
    L1[c][d] = val
    L1[d][c] = -val
L0 = [[0] * 4 for _ in range(4)]

cases = []
# Lorentzian R^2 x S^2 (radius 1): Ric != 0
tet_S2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1 / sp.sin(th)]]
pt_S2 = (sp.Rational(1, 3), sp.Rational(1, 2), sp.pi / 3, sp.Rational(1, 5))
# flat FLRW, A(t) = 1 + t^2
Asc = 1 + t ** 2
tet_FL = [[1, 0, 0, 0], [0, 1 / Asc, 0, 0], [0, 0, 1 / Asc, 0], [0, 0, 0, 1 / Asc]]
pt_FL = (sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5))
# Kasner (2/3, 2/3, -1/3): Ric = 0
tet_KA = [[1, 0, 0, 0], [0, t ** sp.Rational(-2, 3), 0, 0], [0, 0, t ** sp.Rational(-2, 3), 0],
          [0, 0, 0, t ** sp.Rational(1, 3)]]
pt_KA = (sp.Rational(8, 1), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5))
# generic unipotent frame (non-Einstein, no symmetry)
tet_GE = [[1, z / 3, t * th / 5, 0], [0, 1, ph / 4, t / 7], [0, 0, 1, z * th / 6], [0, 0, 0, 1]]
pt_GE = (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3), sp.Rational(1, 4))

if mode in ("all", "S2"):
    run_case("S2xR2", tet_S2, LOR, V1, L1, pt_S2, rnd_u=ru)
    run_case("S2xR2[L=0]", tet_S2, LOR, V1, L0, pt_S2)
if mode in ("all", "FLRW"):
    run_case("FLRW", tet_FL, LOR, V1, L1, pt_FL)
if mode in ("all", "Kasner"):
    run_case("Kasner", tet_KA, LOR, V1, L1, pt_KA)
    run_case("Kasner[L=0]", tet_KA, LOR, V1, L0, pt_KA)
if mode in ("all", "generic"):
    run_case("generic", tet_GE, LOR, V1, L1, pt_GE, rnd_u=ru)
if mode in ("all", "euclid"):
    run_case("S2xR2-euclid", tet_S2, (1, 1, 1, 1), V1, L1, pt_S2)

print("SUMMARY 133A: %d/%d PASS" % (len(PASS), len(PASS) + len(FAIL)))
sys.exit(0 if not FAIL else 1)
