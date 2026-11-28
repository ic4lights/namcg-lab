# -*- coding: utf-8 -*-
# Script 133D: the background-gauge fluctuation operator of the class on the
# frame bundle (appH printed form (M A)_b = [X^a,[X_a,A_b]] - 2[[X_a,X_b],A^a],
# with X = i D the overall sign is common):
#     M_D A_b = sum_a eta^aa ( [D_a,[D_a,A_b]] - 2 [[D_a,D_b],A_a] ),
# on equivariant first-order fluctuations A_b = h_b^c D_c + 1/2 w_b^cd S_cd + al_b
# (16 + 24 + 4 = 44 real components; [S_cd, A_b] = eta_bd A_c - eta_bc A_d).
# Checks:
#  D1  K_b(A) = sum_a eta^aa [[D_a,D_b],A_a] is order zero (algebraic in A at a
#      point): computed on the bundle at u = 1 with constant-at-the-point frame
#      components and, as a control, with y-dependent components (same value).
#  D2  tr K = 11 R on the 44-dim fibre (label part Ric (x) 1_11; the derivative
#      part of R_ab along A^a has zero diagonal).
#  D3  Gilkey extraction on the closed al-sector (4 components): principal
#      symbol g^{mu nu}, tr E_G = -2R (E_appA = 2 Ric), i.e. the label
#      Laplacian [D^a,[D_a,.]] has zero endomorphism and the whole order-zero
#      part is -2K.
#  D4  teeth: K with the label rotation removed (invariant rather than
#      equivariant A) gives tr K = 0 != 11 R.
import sys
import sympy as sp

sys.setrecursionlimit(10000)
PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  " + extra) if extra else ""), flush=True)


import importlib.util
spec = importlib.util.spec_from_file_location("c133", __file__.replace("verify_133D_fluct_trace.py",
                                                                         "verify_133C_gilkey_extract.py"))
# reuse geometry/fields/bracket helpers from 133C without running its main block
src = open(spec.origin, encoding='utf-8').read().split("\nt, z, th, ph = ys")[0]
ns = {}
exec(compile(src, spec.origin, 'exec'), ns)
ys, U, NV, ONE = ns['ys'], ns['U'], ns['NV'], ns['ONE']
br, add, scal, zero = ns['br'], ns['add'], ns['scal'], ns['zero']
geometry, fields, decompose_u1, extract, gilkey_trE = (ns['geometry'], ns['fields'], ns['decompose_u1'],
                                                       ns['extract'], ns['gilkey_trE'])
pairs = ns['pairs']


def family(G, D, S, Uinv, Hc, Wc, Ac, equivariant=True):
    A = []
    for b in range(4):
        P = zero()
        for c in range(4):
            if equivariant:
                hbc = sp.expand(sum(Hc[f][gg] * Uinv[f, b] * Uinv[gg, c] for f in range(4) for gg in range(4)))
            else:  # label index NOT dressed (invariant in b): tooth
                hbc = sp.expand(sum(Hc[b][gg] * Uinv[gg, c] for gg in range(4)))
            P = add(P, scal(hbc, D[c]))

        def Wv(bb, f, gg):
            if (f, gg) in Wc[bb]:
                return Wc[bb][(f, gg)]
            if (gg, f) in Wc[bb]:
                return -Wc[bb][(gg, f)]
            return 0
        for (c, d) in pairs:
            if equivariant:
                wcd = sp.expand(sum(Wv(f, gg, hh) * Uinv[f, b] * Uinv[gg, c] * Uinv[hh, d]
                                    for f in range(4) for gg in range(4) for hh in range(4) if gg != hh))
            else:
                wcd = sp.expand(sum(Wv(b, gg, hh) * Uinv[gg, c] * Uinv[hh, d]
                                    for gg in range(4) for hh in range(4) if gg != hh))
            P = add(P, scal(wcd, S[(c, d)]))
        al = sp.expand(sum(Ac[f] * Uinv[f, b] for f in range(4))) if equivariant else Ac[b]
        A.append((P[0], al))
    return A


def run(name, tet, eta, pt):
    print("=== " + name, flush=True)
    G = geometry(tet, eta)
    D, S = fields(G)
    etaM = sp.diag(*eta)
    Uinv = etaM * U.T * etaM
    sub = {ys[i]: pt[i] for i in range(4)}
    Rpt = sp.simplify(G['Rs'].subs(sub))
    DD = {(a, b): br(D[a], D[b]) for a in range(4) for b in range(4)}
    # symbols for the 44 components (constants)
    Hs = [[sp.Symbol('h%d%d' % (b, c)) for c in range(4)] for b in range(4)]
    Ws = [{p: sp.Symbol('w%d_%d%d' % (b, p[0], p[1])) for p in pairs} for b in range(4)]
    As = [sp.Symbol('al%d' % b) for b in range(4)]
    flat = []
    for b in range(4):
        flat += Hs[b] + [Ws[b][p] for p in pairs] + [As[b]]
    for equiv in ((True, False) if not ONLY_D3 else ()):
        A = family(G, D, S, Uinv, Hs, Ws, As, equivariant=equiv)
        rows = []
        for b in range(4):
            k = zero()
            for a in range(4):
                k = add(k, scal(eta[a], br(DD[(a, b)], A[a])))
            rows += [sp.expand(x.subs(sub)) for x in decompose_u1(k, D, S, G)]
        Km = sp.Matrix(44, 44, lambda i, j: sp.diff(rows[i], flat[j]))
        lin = all(sp.simplify(rows[i] - sum(Km[i, j] * flat[j] for j in range(44))) == 0 for i in range(44))
        trK = sp.simplify(Km.trace())
        if equiv:
            chk(name + ":D1 K linear algebraic in A at the point", lin)
            chk(name + ":D2 tr K = 11 R", sp.simplify(trK - 11 * Rpt) == 0, "trK=%s R=%s" % (trK, Rpt))
        else:
            chk(name + ":D4 tooth: undressed label gives tr K != 11 R", sp.simplify(trK - 11 * Rpt) != 0,
                "trK=%s" % trK)
    if ONLY_D3:
        return run_d3(name, G, D, S, Uinv, DD, pt, Rpt)
    # D1 control: y-dependent components give the same K at the point (order zero)
    Hf = [[sp.Symbol('h%d%d' % (b, c)) * (1 + (ys[0] - pt[0]) * (b + 1) + (ys[2] - pt[2]) ** 2) for c in range(4)]
          for b in range(4)]
    Wf = [{p: Ws[b][p] * (1 + (ys[1] - pt[1]) * (p[0] + 2)) for p in pairs} for b in range(4)]
    Af = [As[b] * (1 + (ys[3] - pt[3])) for b in range(4)]
    A = family(G, D, S, Uinv, Hf, Wf, Af)
    rows2 = []
    for b in range(4):
        k = zero()
        for a in range(4):
            k = add(k, scal(eta[a], br(DD[(a, b)], A[a])))
        rows2 += [sp.expand(x.subs(sub)) for x in decompose_u1(k, D, S, G)]
    A0 = family(G, D, S, Uinv, Hs, Ws, As)
    rows0 = []
    for b in range(4):
        k = zero()
        for a in range(4):
            k = add(k, scal(eta[a], br(DD[(a, b)], A0[a])))
        rows0 += [sp.expand(x.subs(sub)) for x in decompose_u1(k, D, S, G)]
    chk(name + ":D1 control: K independent of derivatives of A (order zero)",
        all(sp.simplify(rows2[i] - rows0[i]) == 0 for i in range(44)))
    return run_d3(name, G, D, S, Uinv, DD, pt, Rpt)


def run_d3(name, G, D, S, Uinv, DD, pt, Rpt):
    eta = G['eta']
    # D3 Gilkey on al-sector
    Fs = [sp.Function('F%d' % b)(*ys) for b in range(4)]
    Aal = [(zero()[0], sp.expand(sum(Fs[f] * Uinv[f, b] for f in range(4)))) for b in range(4)]
    outs = []
    for b in range(4):
        o = zero()
        for a in range(4):
            o = add(o, scal(eta[a], br(D[a], br(D[a], Aal[b]))))
            o = add(o, scal(eta[a], br(DD[(a, b)], Aal[a])), -2)
        outs.append(sp.expand(o[1].subs(ONE)))
    sec_ok, aa, bb = extract(outs, Fs, G)
    chk(name + ":D3 al-sector principal symbol g^{mu nu} 1", sec_ok)
    trE = sp.simplify(gilkey_trE(aa, bb, G, pt))
    chk(name + ":D3 al-sector tr E_G = -2R", sp.simplify(trE + 2 * Rpt) == 0, "trE=%s" % trE)
    return Rpt


t, z, th, ph = ys
LOR = (-1, 1, 1, 1)
tet_S2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1 / sp.sin(th)]]
pt_S2 = (sp.Rational(1, 3), sp.Rational(1, 2), sp.pi / 3, sp.Rational(1, 5))
Asc = 1 + t ** 2
tet_FL = [[1, 0, 0, 0], [0, 1 / Asc, 0, 0], [0, 0, 1 / Asc, 0], [0, 0, 0, 1 / Asc]]
pt_FL = (sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5))
tet_GE = [[1, z / 3, t * th / 5, 0], [0, 1, ph / 4, t / 7], [0, 0, 1, z * th / 6], [0, 0, 0, 1]]
pt_GE = (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3), sp.Rational(1, 4))
mode = sys.argv[1] if len(sys.argv) > 1 else "all"
ONLY_D3 = len(sys.argv) > 2 and sys.argv[2] == "d3only"
if mode in ("all", "S2"):
    run("S2xR2", tet_S2, LOR, pt_S2)
if mode in ("all", "FLRW"):
    run("FLRW", tet_FL, LOR, pt_FL)
if mode in ("all", "generic"):
    run("generic", tet_GE, LOR, pt_GE)
print("SUMMARY 133D[%s]: %d/%d PASS" % (mode, len(PASS), len(PASS) + len(FAIL)))
sys.exit(0 if not FAIL else 1)
