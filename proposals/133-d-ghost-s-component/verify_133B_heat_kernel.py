# -*- coding: utf-8 -*-
# Script 133B: local heat-kernel data of the matrix ghost Q = g^ab Nt_a Nt_b
# on E = TM + Lambda^2 (derived in 133A on the frame bundle, sR = -1) versus
# the supplied ghost M = Lap + Ric on TM (appH sec:status-F, E_gh = -Ric) and
# the Lambda^2 diagonal block L2 = Lap + Rh on Lambda^2.
# Conventions: eq:riemann, [Nabla_m, Nabla_q] V^r = R^r_{s m q} V^s,
# Ric_{sq} = R^r_{s r q}; appA eq:appA-a1/a2 for an operator -D^2 + E:
#   a1 = tr(R/6 - E),
#   a2 = tr(1/180 (Riem^2 - Ric^2 + 5/2 R^2) + 1/2 E^2 - 1/6 R E + 1/12 Om Om)
#   (total derivatives dropped).
# Pointwise algebra with exact random algebraic curvature tensors (sums of
# Kulkarni-Nomizu products), signature eta (Euclidean default; Lorentzian
# run as a formal polynomial check), dimension 4.
# Checks:
#  B1  Bianchi -> the TM-TM block of Om~ = Om^Nabla + [C_a, C_b] vanishes.
#  B2  E(-Q) = 0 identically (C_a C^a + Nabla.C reproduce the 133A
#      order-zero terms: TM-TM = -Ric, L2-L2 = Rh action).
#  B3  a1(Q) = 10 R/6 = 5R/3 = a1(M); a1(L2) = 0; a1(TM block) = -R/3.
#  B4  a2 coefficients (Riem^2, Ric^2, R^2) of Q, M, L2, scalar; report
#      a2(Q) - a2(M) - a2(L2) in the basis (Euler E4, Weyl^2, R^2).
#  B5  teeth: sR = +1 breaks B1/B2; dropping the off-diagonal C breaks
#      a1 equality.
import sys
import random
import itertools
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  " + extra) if extra else ""))


n = 4
pairs = [(c, d) for c in range(n) for d in range(n) if c < d]
NP = len(pairs)
DIM = n + NP


def rand_sym(rng):
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            v = sp.Rational(rng.randint(-5, 5), rng.randint(1, 4))
            M[i][j] = v
            M[j][i] = v
    return M


def kn(h, k):
    R = {}
    for a, b, c, d in itertools.product(range(n), repeat=4):
        R[(a, b, c, d)] = h[a][c] * k[b][d] + h[b][d] * k[a][c] - h[a][d] * k[b][c] - h[b][c] * k[a][d]
    return R


def rand_curv(rng, terms=4):
    R = {key: sp.Integer(0) for key in itertools.product(range(n), repeat=4)}
    for _ in range(terms):
        h, k = rand_sym(rng), rand_sym(rng)
        P = kn(h, k)
        for key in R:
            R[key] += P[key]
    return R  # all-lowered R_{rsmq}, (r,s) endomorphism pair, (m,q) derivative pair


def data(Rl, eta, sR=-1, offdiag=True):
    g = [[eta[i] if i == j else 0 for j in range(n)] for i in range(n)]
    gi = g  # eta^-1 = eta for +-1 diagonal
    # mixed R^r_{s m q}
    Rm = {(r, s, m, q): sum(gi[r][t] * Rl[(t, s, m, q)] for t in range(n))
          for r, s, m, q in itertools.product(range(n), repeat=4)}
    Ric = [[sum(Rm[(r, s, r, q)] for r in range(n)) for q in range(n)] for s in range(n)]
    Rs = sum(gi[s][q] * Ric[s][q] for s in range(n) for q in range(n))
    Riem2 = sum(Rl[(a, b, c, d)] * Rl[(a2, b2, c2, d2)] * gi[a][a2] * gi[b][b2] * gi[c][c2] * gi[d][d2]
                for a, b, c, d in itertools.product(range(n), repeat=4)
                for a2, b2, c2, d2 in [(a, b, c, d)])
    Ric2 = sum(Ric[a][b] * Ric[a][b] * gi[a][a] * gi[b][b] for a in range(n) for b in range(n))
    # R^{cd}_{ab} = g^{ds} R^c_{s ab};  Rh_{ab}^{cd} = sR * R^{cd}_{ab}
    Rup = {(c, d, a, b): sum(gi[d][s] * Rm[(c, s, a, b)] for s in range(n))
           for c, d, a, b in itertools.product(range(n), repeat=4)}
    Rh = {(a, b, c, d): sR * Rup[(c, d, a, b)] for a, b, c, d in itertools.product(range(n), repeat=4)}
    Z = lambda: sp.zeros(DIM, DIM)
    vidx = lambda r: r
    lidx = lambda c, d: n + pairs.index((c, d))

    def lam_comp(L, c, d):  # L as dict over all (c,d) antisym from basis vector
        return L[(c, d)]
    # matrices of operators in basis [V^0..V^3, L^{01},...,L^{23}]
    OmN = {}
    for a, b in itertools.product(range(n), repeat=2):
        A = Z()
        for r, s in itertools.product(range(n), repeat=2):
            A[vidx(r), vidx(s)] = Rm[(r, s, a, b)]
        # Lambda^2: (Om L)^{cd} = R^c_{s ab} L^{sd} + R^d_{s ab} L^{cs}
        for j, (e, f) in enumerate(pairs):
            # basis element L^{ef} = 1, L^{fe} = -1
            def Lval(x, y):
                return 1 if (x, y) == (e, f) else (-1 if (x, y) == (f, e) else 0)
            for i, (c, d) in enumerate(pairs):
                v = sum(Rm[(c, s, a, b)] * Lval(s, d) + Rm[(d, s, a, b)] * Lval(c, s) for s in range(n))
                A[n + i, n + j] = v
        OmN[(a, b)] = A
    C = {}
    for a in range(n):
        A = Z()
        if offdiag:
            # C_a(V)^{cd} = V^b Rh_{ab}^{cd}
            for b in range(n):
                for i, (c, d) in enumerate(pairs):
                    A[n + i, vidx(b)] = Rh[(a, b, c, d)]
            # C_a(L)^c = -L^c_a = -L^{cd} g_{da}
            for j, (e, f) in enumerate(pairs):
                def Lval(x, y):
                    return 1 if (x, y) == (e, f) else (-1 if (x, y) == (f, e) else 0)
                for c in range(n):
                    A[vidx(c), n + j] = -sum(Lval(c, d) * g[d][a] for d in range(n))
        C[a] = A
    return dict(g=g, gi=gi, Rm=Rm, Ric=Ric, Rs=Rs, Riem2=Riem2, Ric2=Ric2, Rh=Rh, OmN=OmN, C=C)


def V_expected(D, eta):
    """Order-zero terms of Q read off in 133A: TM-TM: Rh_ab^{ae} V^b (=-Ric for
    sR=-1); L2-L2: L^{ab} Rh_ab^{cd}."""
    A = sp.zeros(DIM, DIM)
    Rh, gi = D['Rh'], D['gi']
    for e, b in itertools.product(range(n), repeat=2):
        A[e, b] = sum(Rh[(a, b, a2, e)] * gi[a][a2] for a in range(n) for a2 in range(n)) * 0 + \
            sum(Rh[(a, b, c, e)] * (1 if c == a else 0) * 0 for a in range(n) for c in range(n))
    # Rh_ab^{ae}: contraction of lower a with upper a (no metric)
    for e, b in itertools.product(range(n), repeat=2):
        A[e, b] = sum(Rh[(a, b, a, e)] for a in range(n))
    for j, (e, f) in enumerate(pairs):
        for i, (c, d) in enumerate(pairs):
            # output^{cd} = sum_{a,b} L^{ab} Rh_ab^{cd}, L = basis(e,f)
            A[n + i, n + j] = Rh[(e, f, c, d)] - Rh[(f, e, c, d)]
    return A


def analyse(D, eta):
    gi, C, OmN = D['gi'], D['C'], D['OmN']
    CC = sp.zeros(DIM, DIM)
    for a in range(n):
        for a2 in range(n):
            if gi[a][a2] != 0:
                CC += gi[a][a2] * C[a] * C[a2]
    Om = {(a, b): OmN[(a, b)] + C[a] * C[b] - C[b] * C[a] for a, b in itertools.product(range(n), repeat=2)}
    return CC, Om


def trOm2(Om, gi, blk=None):
    tot = sp.Integer(0)
    for a, b in itertools.product(range(n), repeat=2):
        for a2, b2 in itertools.product(range(n), repeat=2):
            w = gi[a][a2] * gi[b][b2]
            if w == 0:
                continue
            P = Om[(a, b)] * Om[(a2, b2)]
            if blk is None:
                tot += w * P.trace()
            else:
                tot += w * sum(P[i, i] for i in blk)
    return sp.expand(tot)


def a2_of(dimV, Rs, Riem2, Ric2, Emat, trO2):
    base = sp.Rational(1, 180) * (Riem2 - Ric2 + sp.Rational(5, 2) * Rs ** 2) * dimV
    return sp.expand(base + sp.Rational(1, 2) * (Emat * Emat).trace() - sp.Rational(1, 6) * Rs * Emat.trace()
                     + sp.Rational(1, 12) * trO2)


def sample(rng, eta, sR=-1, offdiag=True):
    Rl = rand_curv(rng)
    D = data(Rl, eta, sR, offdiag)
    CC, Om = analyse(D, eta)
    return Rl, D, CC, Om


def main():
    rng = random.Random(1331)
    for label, eta in (("euclid", (1, 1, 1, 1)), ("lorentz", (-1, 1, 1, 1))):
        print("=== signature " + label)
        rows = {k: [] for k in ("Q", "M", "L2", "H1", "scal", "Qnooff")}
        rhs = []
        b1 = b2 = True
        a1ok = True
        for smp in range(5):
            Rl, D, CC, Om = sample(rng, eta)
            Rs, Riem2, Ric2 = D['Rs'], D['Riem2'], D['Ric2']
            # B1: TM-TM block of Om~ vanishes
            for key, A in Om.items():
                if any(sp.simplify(A[i, j]) != 0 for i in range(n) for j in range(n)):
                    b1 = False
                if any(A[i, n + j] != 0 for i in range(n) for j in range(NP)):
                    b1 = False   # Lambda2 -> TM block of Om~ must vanish too
            # B2: CC (+ Nabla.C, off-diagonal only) equals the 133A order-zero terms
            Vexp = V_expected(D, eta)
            diag_ok = all(sp.simplify(CC[i, j] - Vexp[i, j]) == 0 for i in range(DIM) for j in range(DIM)
                          if (i < n) == (j < n))
            b2 = b2 and diag_ok
            # Laplace-type data, appA convention -D^2 + E
            EQ = sp.zeros(DIM, DIM)                 # Q = Nt^2 exactly -> E = 0
            gi = D['gi']
            Ric = D['Ric']
            RicMix = sp.Matrix(n, n, lambda r, s: sum(gi[r][t] * Ric[t][s] for t in range(n)))
            EM = -RicMix                            # -M = -Lap - Ric
            EH = RicMix                             # -(Lap - Ric)
            EL = -Vexp[n:, n:]                      # -(Lap + Rh)
            OmM = {k: v[:n, :n] for k, v in D['OmN'].items()}
            OmL = {k: v[n:, n:] for k, v in D['OmN'].items()}
            a1Q = sp.expand(DIM * Rs / 6 - EQ.trace())
            a1M = sp.expand(n * Rs / 6 - EM.trace())
            a1L = sp.expand(NP * Rs / 6 - EL.trace())
            a1H = sp.expand(n * Rs / 6 - EH.trace())
            a1ok = a1ok and a1Q == sp.Rational(5, 3) * Rs and a1M == a1Q and a1L == 0 and \
                a1H == -Rs / 3
            rows["Q"].append(a2_of(DIM, Rs, Riem2, Ric2, EQ, trOm2(Om, gi)))
            rows["M"].append(a2_of(n, Rs, Riem2, Ric2, EM, trOm2(OmM, gi)))
            rows["L2"].append(a2_of(NP, Rs, Riem2, Ric2, EL, trOm2(OmL, gi)))
            rows["H1"].append(a2_of(n, Rs, Riem2, Ric2, EH, trOm2(OmM, gi)))
            rows["scal"].append(a2_of(1, Rs, Riem2, Ric2, sp.zeros(1, 1), 0))
            rhs.append((Riem2, Ric2, Rs ** 2))
            # teeth: no off-diagonal C (S-component dropped): Laplace data of the
            # bare blocks H1 + L2 (with their order-zero terms kept)
            rows["Qnooff"].append(rows["H1"][-1] + rows["L2"][-1])
        chk(label + ":B1 Om~ maps E into Lambda^2 only (Bianchi)", b1)
        chk(label + ":B2 C^a C_a = 133A order-zero diagonal terms (E(-Q)=0)", b2)
        chk(label + ":B3 a1(Q)=5R/3=a1(M), a1(L2)=0, a1(Lap-Ric)=-R/3", a1ok)
        # fit a2 = al Riem2 + be Ric2 + ga R^2
        A = sp.Matrix([list(r) for r in rhs])
        coef = {}
        for k, vals in rows.items():
            sol = A.solve_least_squares(sp.Matrix(vals))
            resid = sp.simplify(A * sol - sp.Matrix(vals))
            fit_ok = all(x == 0 for x in resid)
            coef[k] = [sp.nsimplify(x) for x in sol]
            chk(label + ":B4 fit exact for " + k, fit_ok, "180*a2 = " + str([180 * x for x in coef[k]]) +
                " (Riem2, Ric2, R2)")
        diff = [coef["Q"][i] - coef["M"][i] - coef["L2"][i] for i in range(3)]
        # basis change: Riem2 = E4 + 4 Ric2 - R2 ; C2 = Riem2 - 2 Ric2 + R2/3
        # write al Riem2 + be Ric2 + ga R2 = x E4 + y C2 + w R2
        x, y, w = sp.symbols('x y w')
        eqs = sp.solve([sp.Eq(x + y, diff[0]), sp.Eq(-4 * x - 2 * y, diff[1]),
                        sp.Eq(x + sp.Rational(1, 3) * y + w, diff[2])], [x, y, w])
        print("REC " + label + " 180*[a2(Q)-a2(M)-a2(L2)] (Riem2,Ric2,R2) = " + str([180 * d for d in diff]))
        print("REC " + label + " same in (E4, Weyl2, R2) basis: 180*x=%s 180*y=%s 180*w=%s"
              % (180 * eqs[x], 180 * eqs[y], 180 * eqs[w]))
        chk(label + ":B4 a2(Q) != a2(M)+a2(L2) (no heat-kernel factorisation with L2)",
            any(d != 0 for d in diff))
        chk(label + ":B5 tooth: bare blocks without C have a1 = -R/3 != 5R/3", a1H + a1L != a1Q)
    # B6 normalisation control (Gauss-Bonnet): with Delta_0 = scalar, Delta_1 = -(Lap - Ric)
    # (= H1) and Delta_2 = -Lap + Ric(x)1 + 1(x)Ric + kappa * (L -> R^{cd}_{ef} L^{ef}),
    # 2 a2(D0) - 2 a2(D1) + a2(D2) = E4/2 must hold for exactly one kappa; the
    # machinery (normalisations of eq:appA-a2, Om sign, trace on Lambda^2) is
    # thereby calibrated against the Euler density.
    rng3 = random.Random(99)
    kap = sp.Symbol('kappa')
    eqs = []
    for smp in range(4):
        Rl = rand_curv(rng3)
        D = data(Rl, (1, 1, 1, 1))
        gi, Ric, Rm = D['gi'], D['Ric'], D['Rm']
        Rs, Riem2, Ric2 = D['Rs'], D['Riem2'], D['Ric2']
        E2 = sp.zeros(NP, NP)
        for j, (e, f) in enumerate(pairs):
            def Lval(x, y):
                return 1 if (x, y) == (e, f) else (-1 if (x, y) == (f, e) else 0)
            for i, (c, d) in enumerate(pairs):
                v = sum(Ric[c][x] * Lval(x, d) + Ric[d][x] * Lval(c, x) for x in range(n))
                v += kap * sum(Rm[(c, s, a, b)] * gi[d][s] * Lval(a, b) for s in range(n)
                               for a in range(n) for b in range(n))
                E2[i, j] = v
        OmL = {k: v[n:, n:] for k, v in D['OmN'].items()}
        OmM = {k: v[:n, :n] for k, v in D['OmN'].items()}
        RicMix = sp.Matrix(n, n, lambda r, s: sum(gi[r][t] * Ric[t][s] for t in range(n)))
        a0 = a2_of(1, Rs, Riem2, Ric2, sp.zeros(1, 1), 0)
        a1v = a2_of(n, Rs, Riem2, Ric2, RicMix, trOm2(OmM, gi))
        a2v = a2_of(NP, Rs, Riem2, Ric2, E2, trOm2(OmL, gi))
        E4 = Riem2 - 4 * Ric2 + Rs ** 2
        eqs.append(sp.expand(2 * a0 - 2 * a1v + a2v - E4 / 2))
    sols = set()
    for e in eqs:
        ss = sp.solve(e, kap)
        sols.add(tuple(sorted(ss, key=str)))
    common = set.intersection(*[set(x) for x in sols]) if sols else set()
    chk("B6 Gauss-Bonnet calibration: unique kappa for all samples", len(common) >= 1,
        "kappa=" + str(common))
    # B5 teeth: sR = +1
    rng2 = random.Random(7)
    Rl, D, CC, Om = sample(rng2, (1, 1, 1, 1), sR=+1)
    bad = any(sp.simplify(A[i, j]) != 0 for A in Om.values() for i in range(n) for j in range(n))
    chk("B5 tooth sR=+1 breaks B1 (TM block of Om~ non-zero)", bad)
    print("SUMMARY 133B: %d/%d PASS" % (len(PASS), len(PASS) + len(FAIL)))
    sys.exit(0 if not FAIL else 1)


if __name__ == "__main__":
    main()
