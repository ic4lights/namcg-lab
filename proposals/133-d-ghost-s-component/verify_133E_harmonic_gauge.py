# -*- coding: utf-8 -*-
# Script 133E: the Faddeev-Popov operator of the matrix gauge transformations
# of the class (frame-bundle realisation of 133A) in the harmonic plus
# symmetric-frame gauge.
#   Gauge parameter (S-valued component adjoined): Lam = xi^a D_a + 1/2 lam^cd S_cd.
#   Gauge variation of the background: delta D_a = [Lam, D_a] = -[D_a, Lam];
#   its D-component defines the frame perturbation, D_a -> D_a - h_a^c D_c:
#       h_a^c = (D-component of [D_a, Lam])^c   (sign common to all rows).
#   Gauge functions on the fluctuation (frame indices lowered with eta):
#       G1_ac = h_[ac]                                   (6, algebraic),
#       G2_c  = Nabla^a h_(ac) - 1/2 Nabla_c h^a_a        (4, harmonic),
#   with Nabla_a acting on equivariant functions as D_a (bundle).
# Claims (exact arithmetic at sample points; base tensors as in 133A):
#  E1  h_ac = Nabla_a xi_c + lam_ac  (D-component of [D_a,Lam]); its
#      S-component is Nabla_a lam + xi^b Rh_ab (checked).
#  E2  G2 = 1/2 (Lap xi + Ric xi)_c = 1/2 (M xi)_c, independent of lam;
#      G1 = Nabla_[a xi_c] + lam_ac (lam enters through the identity).
#      Hence the FP matrix in (xi, lam) is block lower-triangular with
#      diagonal blocks 1/2 M and 1_6: det = det(M/2) det(1_6).
#  E3  teeth: replacing G2 by the matrix background gauge D-row gives
#      Lap xi - Ric xi + 2 div lam (lam-dependent, wrong Ric sign); dropping
#      the S-component (lam = 0) leaves G1 = Nabla_[a xi_c], so the Lorentz
#      condition cannot be imposed (no parameter to absorb it).
import sys
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  " + extra) if extra else ""), flush=True)


path = __file__.replace("verify_133E_harmonic_gauge.py", "verify_133A_bundle_ghost.py")
src = open(path, encoding='utf-8').read().split("\nt, z, th, ph = ys")[0]
ns = {}
exec(compile(src, path, 'exec'), ns)
ys, U, NV = ns['ys'], ns['U'], ns['NV']
vf_apply, vf_bracket = ns['vf_apply'], ns['vf_bracket']
geometry, bundle_fields, lorentz_inv, decompose, frame_tensors = (ns['geometry'], ns['bundle_fields'],
                                                                  ns['lorentz_inv'], ns['decompose'],
                                                                  ns['frame_tensors'])


def run(name, tet, eta, Vframe, Lframe, pt):
    print("=== " + name, flush=True)
    G = geometry(tet, eta)
    D, S = bundle_fields(G)
    Uinv = lorentz_inv(eta)
    one = sp.eye(4)
    sub = {ys[i]: pt[i] for i in range(4)}
    subu = {U[i, j]: (1 if i == j else 0) for i in range(4) for j in range(4)}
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
    cot, E = G['cot'], G['E']
    # h_a^c(y,u) = D-component of [D_a, Lam] at general u:  b^c = X^mu e^d_mu (u^-1)_d^c
    h = [[None] * 4 for _ in range(4)]
    for a in range(4):
        X = vf_bracket(D[a], Lam)
        for c in range(4):
            h[a][c] = sp.expand(sum(X[m] * cot[m, d] * Uinv[d, c] for m in range(4) for d in range(4)))
    hl = [[sp.expand(h[a][c] * eta[c]) for c in range(4)] for a in range(4)]   # h_{ac}
    # E1: at u = 1, h_ac = Nabla_a xi_c + lam_ac (frame), via base tensors
    gu, Gam = G['gu'], G['Gam']
    Vc = [sp.simplify(sum(E[b, m] * Vframe[b] for b in range(4))) for m in range(4)]
    NVv = [[sp.diff(Vc[r], ys[m]) + sum(Gam[r][m][l] * Vc[l] for l in range(4)) for r in range(4)]
           for m in range(4)]
    Ep, cotp = E.subs(sub), cot.subs(sub)
    ok1 = True
    for a in range(4):
        for c in range(4):
            nab = sum(Ep[a, m] * cotp[r, c] * NVv[m][r].subs(sub) for m in range(4) for r in range(4)) * eta[c]
            pred = sp.simplify(nab + sp.sympify(Lframe[a][c]).subs(sub) * eta[a] * eta[c])
            got = sp.simplify(hl[a][c].subs(subu).subs(sub))
            if sp.simplify(got - pred) != 0:
                ok1 = False
    chk(name + ":E1 h_ac = Nabla_a xi_c + lam_ac", ok1)
    # G2_c = sum_a eta^aa D_a(h_(ac)) - 1/2 D_c(sum_a eta^aa h_aa)   (Nabla on equivariant fns = D)
    trh = sp.expand(sum(eta[a] * hl[a][a] for a in range(4)))
    G2 = []
    for c in range(4):
        tot = sp.Integer(0)
        for a in range(4):
            sym = (hl[a][c] + hl[c][a]) / 2
            tot += eta[a] * vf_apply(D[a], sym)
        tot -= sp.Rational(1, 2) * vf_apply(D[c], trh)
        G2.append(sp.simplify(tot.subs(subu).subs(sub)))
    G1 = [[sp.simplify(((hl[a][c] - hl[c][a]) / 2).subs(subu).subs(sub)) for c in range(4)] for a in range(4)]
    Lc0 = [[0] * 4 for _ in range(4)]
    xi_f, lam_f, M_f, sR, RicN = frame_tensors(G, Vc, Lc0, pt)
    # M_f are frame components with upper index; lower with eta
    ok2 = all(sp.simplify(G2[c] - sp.Rational(1, 2) * M_f[c] * eta[c]) == 0 for c in range(4))
    chk(name + ":E2 G2 = 1/2 M xi (harmonic row is the supplied ghost)", ok2,
        "G2=%s  M/2=%s" % (G2, [sp.simplify(M_f[c] * eta[c] / 2) for c in range(4)]))
    # tooth: background-gauge D-row (Lap - Ric) differs where Ric != 0
    ricnz = any(RicN[a][b] != 0 for a in range(4) for b in range(4))
    H1 = [sp.simplify(xi_f[c].subs(sR, -1) * eta[c] / 2) for c in range(4)]   # with L = 0
    if any(sp.sympify(v) != 0 for v in Vframe):
        chk(name + ":E3 tooth: background-gauge row (Lap-Ric)/2 != M/2" + (" (Ric != 0)" if ricnz else " [Ric=0: equal]"),
            (not ricnz) or any(sp.simplify(H1[c] - sp.Rational(1, 2) * M_f[c] * eta[c]) != 0 for c in range(4)))
    return G2, G1


t, z, th, ph = ys
LOR = (-1, 1, 1, 1)
V1 = [1 + z, t * th, sp.Integer(2) - ph, t + th * th]
L1 = [[0] * 4 for _ in range(4)]
for (c, d, val) in [(0, 1, 1 + th), (0, 2, z), (1, 3, t * ph), (2, 3, sp.Integer(3) + t)]:
    L1[c][d] = val
    L1[d][c] = -val
Z4 = [[0] * 4 for _ in range(4)]
V0 = [0, 0, 0, 0]
tet_S2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1 / sp.sin(th)]]
pt_S2 = (sp.Rational(1, 3), sp.Rational(1, 2), sp.pi / 3, sp.Rational(1, 5))
Asc = 1 + t ** 2
tet_FL = [[1, 0, 0, 0], [0, 1 / Asc, 0, 0], [0, 0, 1 / Asc, 0], [0, 0, 0, 1 / Asc]]
pt_FL = (sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5))
tet_KA = [[1, 0, 0, 0], [0, t ** sp.Rational(-2, 3), 0, 0], [0, 0, t ** sp.Rational(-2, 3), 0],
          [0, 0, 0, t ** sp.Rational(1, 3)]]
pt_KA = (sp.Rational(8, 1), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5))
f_s = 1 - 2 / ys[1]
# Schwarzschild (t, r, theta, phi), m = 1, static frame
tet_SC = [[1 / sp.sqrt(f_s), 0, 0, 0], [0, sp.sqrt(f_s), 0, 0], [0, 0, 1 / ys[1], 0],
          [0, 0, 0, 1 / (ys[1] * sp.sin(ys[2]))]]
pt_SC = (sp.Rational(1, 3), sp.Rational(9, 2), sp.pi / 3, sp.Rational(1, 5))
tet_GE = [[1, z / 3, t * th / 5, 0], [0, 1, ph / 4, t / 7], [0, 0, 1, z * th / 6], [0, 0, 0, 1]]
pt_GE = (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3), sp.Rational(1, 4))
mode = sys.argv[1] if len(sys.argv) > 1 else "all"
cases = {"S2": (tet_S2, pt_S2), "FLRW": (tet_FL, pt_FL), "Kasner": (tet_KA, pt_KA),
         "Schw": (tet_SC, pt_SC), "generic": (tet_GE, pt_GE)}
for key, (tet, pt) in cases.items():
    if mode not in ("all", key):
        continue
    G2a, G1a = run(key, tet, LOR, V1, L1, pt)
    G2b, G1b = run(key + "[xi=0]", tet, LOR, V0, L1, pt)
    chk(key + ":E2 G2 independent of lam (xi = 0 gives G2 = 0)", all(sp.simplify(x) == 0 for x in G2b))
    lam_id = all(sp.simplify(G1b[a][c] - sp.sympify(L1[a][c]).subs({ys[i]: pt[i] for i in range(4)})
                             * LOR[a] * LOR[c]) == 0 for a in range(4) for c in range(4))
    chk(key + ":E2 G1 at xi = 0 equals lam_ac (identity block)", lam_id)
    G2c, G1c = run(key + "[lam=0]", tet, LOR, V1, Z4, pt)
    chk(key + ":E3 tooth: lam = 0 leaves G1 = Nabla_[a xi_c] != 0", any(sp.simplify(x) != 0 for r in G1c for x in r))
print("SUMMARY 133E[%s]: %d/%d PASS" % (mode, len(PASS), len(PASS) + len(FAIL)))
sys.exit(0 if not FAIL else 1)
