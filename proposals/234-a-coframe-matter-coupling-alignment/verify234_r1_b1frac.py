"""item 234 fast standalone verification of the scaling-lemma weight algebra
(proposal-r1.md Sec. 4.2), in pure exact rational arithmetic (fractions),
no sympy expression trees.

The residual R is transcribed definition-for-definition from build_jets in
verify234_r1.py (the authoritative symbolic check B1):
  PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)];
  Pf = T01 T23 - T02 T13 + T03 T12;  rho = 1/Pf;  K = TH^T eta TH;
  E = l^2 TH^{-1} eta^{-1};
  dE[mu] = -l^2 TH^{-1} (dTH[mu]) TH^{-1} eta^{-1};
  d2E(mu,nu) = l^2 TH^{-1} (dTH[mu] TH^{-1} dTH[nu]
                           + dTH[nu] TH^{-1} dTH[mu] - d2TH(mu,nu)) TH^{-1} eta^{-1};
  drho[mu] = -(dPf/dT . dTH[mu])/Pf^2;
  dK[mu] = dTH[mu]^T eta TH + TH^T eta dTH[mu];
  T = sum_mu,nu (drho[mu] K[mu,nu] + rho dK[mu][mu,nu]) dE[nu]
      + sum_mu,nu rho K[mu,nu] d2E(mu,nu);
  R = T + (lam v^2/2) rho E (E E^T - I).

Transcription guards G1-G5 re-verify the algebraic identities that checks
A/F/C verify symbolically in the main script (EE^T + Omega^2 = 0; K
symmetric; Pf^2 = det Theta; subclass control R(1) = 0 with A = 0,
B = -C; l-control A2 = -C6). Weight fits (exact Fraction Gaussian /
Cramer, fit points s = 1,2,3 with consistency verification at s = 1/2,5
for the Theta-scaling model s^-1 A + s^-3 B + s^-5 C; l-scaling model
s^2 A2 + s^6 C6 fitted at s = 1,2, verified at s = 3,1/2,5) and the teeth
(C != 0, C6 != 0 on generic samples) then establish, at sampled jet data:
the weight supports, the nonvanishing top coefficients, and (via the
structural invertibility argument of 4.2) the non-identity of R.

Run: python verify234_r1_b1frac.py   (python 3.11; no sympy needed).
Expected: all guard and fit lines "[ok]", final line "B1FRAC PASS",
exit code 0."""
import random
import sys
from fractions import Fraction as F

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
TRI = [(a, b) for a in range(4) for b in range(a, 4)]
ETA = [[-F(1), F(0), F(0), F(0)], [F(0), F(1), F(0), F(0)],
       [F(0), F(0), F(1), F(0)], [F(0), F(0), F(0), F(1)]]
FAIL = []


def ok(name, cond, detail=""):
    print(f"[{'ok' if cond else 'FAIL'}] {name}"
          + (f"  -- {detail}" if detail else ""))
    if not cond:
        FAIL.append(name)


def zero():
    return [[F(0)] * 4 for _ in range(4)]


def eye():
    Z = zero()
    for i in range(4):
        Z[i][i] = F(1)
    return Z


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(4)] for i in range(4)]


def msub(A, B):
    return [[A[i][j] - B[i][j] for j in range(4)] for i in range(4)]


def msc(A, c):
    return [[c * A[i][j] for j in range(4)] for i in range(4)]


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]


def mT(A):
    return [[A[j][i] for j in range(4)] for i in range(4)]


def antisym(vals):
    M = zero()
    for i, (a, b) in enumerate(PAIRS):
        M[a][b] = vals[i]
        M[b][a] = -vals[i]
    return M


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def det4(A):
    d = F(0)
    for j in range(4):
        minor = [[A[i][k] for k in range(4) if k != j] for i in range(1, 4)]
        d += ((-1) ** j) * A[0][j] * det3(minor)
    return d


def inv4(A):
    d = det4(A)
    if d == 0:
        raise ZeroDivisionError("singular Theta sample")
    C = zero()
    for i in range(4):
        for j in range(4):
            minor = [[A[r][c] for c in range(4) if c != j]
                     for r in range(4) if r != i]
            C[i][j] = ((-1) ** (i + j)) * det3(minor)
    return [[C[j][i] / d for j in range(4)] for i in range(4)]


def pf4(TH):
    return TH[0][1] * TH[2][3] - TH[0][2] * TH[1][3] + TH[0][3] * TH[1][2]


def build(t6, d1v, d2v, l, lam, v):
    """R and auxiliary objects; mirrors build_jets of verify234_r1.py."""
    TH = antisym(t6)
    dTH = [antisym(d1v[mu]) for mu in range(4)]
    d2TH = {}
    for k, (a, b) in enumerate(TRI):
        M = antisym(d2v[k])
        d2TH[(a, b)] = M
        if a != b:
            d2TH[(b, a)] = M
    Pf = pf4(TH)
    rho = 1 / Pf
    THt, etai = mT(TH), mT(ETA)          # eta^{-1} = eta
    K = mmul(mmul(THt, ETA), TH)
    dK = [madd(mmul(mmul(mT(dTH[mu]), ETA), TH),
               mmul(mmul(THt, ETA), dTH[mu])) for mu in range(4)]
    THi = inv4(TH)
    l2 = l * l
    E = msc(mmul(THi, etai), l2)
    dE = [msc(mmul(mmul(mmul(THi, dTH[mu]), THi), etai), -l2)
          for mu in range(4)]

    def d2E(mu, nu):
        # X = dTH[mu] THi dTH[nu] + dTH[nu] THi dTH[mu] - d2TH(mu,nu)
        X = madd(mmul(mmul(dTH[mu], THi), dTH[nu]),
                 madd(mmul(mmul(dTH[nu], THi), dTH[mu]),
                      msc(d2TH[(mu, nu)], F(-1))))
        return msc(mmul(mmul(mmul(THi, X), THi), etai), l2)

    g6 = [TH[2][3], -TH[1][3], TH[1][2], TH[0][3], -TH[0][2], TH[0][1]]
    # drho[mu] = -(grad Pf . dTH[mu])/Pf^2
    drho = [-(sum(g6[i] * dTH[mu][a][b] for i, (a, b) in
                  enumerate(PAIRS))) / Pf ** 2 for mu in range(4)]
    T = zero()
    for mu in range(4):
        for nu in range(4):
            T = madd(T, msc(dE[nu], drho[mu] * K[mu][nu]
                            + rho * dK[mu][mu][nu]))
    for mu in range(4):
        for nu in range(4):
            T = madd(T, msc(d2E(mu, nu), rho * K[mu][nu]))
    EEt = msub(mmul(E, mT(E)), eye())
    pot = msc(mmul(E, EEt), rho * lam * v * v / 2)
    return madd(T, pot), dict(TH=TH, E=E, rho=rho, Pf=Pf, K=K, THi=THi,
                              l=l, d1v=d1v, d2v=d2v)


def sample(seed):
    rng = random.Random(seed)
    while True:
        t6 = [F(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(6)]
        TH = antisym(t6)
        if pf4(TH) != 0:
            break
    d1v = [[F(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(6)]
           for _ in range(4)]
    d2v = [[F(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(6)]
           for _ in range(10)]
    return t6, d1v, d2v


def solve3(rows, rhs):
    M = [list(rows[i]) + [rhs[i]] for i in range(3)]
    for c in range(3):
        piv = next((r for r in range(c, 3) if M[r][c] != 0), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(3):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [M[r][3] for r in range(3)]


def scale_t(t6, d1v, d2v, s):
    return ([s * x for x in t6],
            [[s * x for x in row] for row in d1v],
            [[s * x for x in row] for row in d2v])


def main():
    LAM, V = F(1), F(1)
    # ---- transcription guards on two generic samples
    for seed in (11, 12):
        t6, d1v, d2v = sample(seed)
        for l in (F(2), F(3, 2)):
            R, aux = build(t6, d1v, d2v, l, LAM, V)
            TH, E, THi = aux["TH"], aux["E"], aux["THi"]
            Om = msc(THi, l * l)
            G1 = madd(mmul(E, mT(E)), mmul(Om, Om))
            ok(f"seed {seed} l={l}: G1 EE^T + Omega^2 = 0",
               all(G1[i][j] == 0 for i in range(4) for j in range(4)))
            ok(f"seed {seed} l={l}: G2 K symmetric",
               all(aux["K"][i][j] == aux["K"][j][i]
                   for i in range(4) for j in range(4)))
            ok(f"seed {seed} l={l}: G3 Pf^2 = det Theta",
               aux["Pf"] ** 2 == det4(TH))
    # ---- structural control: subclass member (main-script CONTROL values)
    t6 = [F(25), F(0), F(0), F(0), F(0), F(25)]
    z1 = [[F(0)] * 6 for _ in range(4)]
    z2 = [[F(0)] * 6 for _ in range(10)]
    R1, aux = build(t6, z1, z2, F(5), LAM, V)
    ok("CONTROL subclass Theta=25*Jhat, l=5: R(1) = 0 exactly",
       all(R1[i][j] == 0 for i in range(4) for j in range(4)))
    # ---- Theta-scaling weights on generic samples
    sfit = [F(1), F(2), F(3)]
    sver = [F(1, 2), F(5)]
    for seed in (101, 102, 103, 104):
        t6, d1v, d2v = sample(seed)
        l = F(2)
        Rs = {}
        for s in sfit + sver:
            ts, d1s, d2s = scale_t(t6, d1v, d2v, s)
            Rs[s] = build(ts, d1s, d2s, l, LAM, V)[0]
        A, B, C = zero(), zero(), zero()
        for i in range(4):
            for j in range(4):
                rows = [[s ** 4, s ** 2, F(1)] for s in sfit]
                rhs = [Rs[s][i][j] * s ** 5 for s in sfit]
                sol = solve3(rows, rhs)
                if sol is None:
                    ok(f"seed {seed}: Theta-fit singular", False)
                    break
                A[i][j], B[i][j], C[i][j] = sol
        cons = all(A[i][j] * s ** 4 + B[i][j] * s ** 2 + C[i][j]
                   == Rs[s][i][j] * s ** 5
                   for s in sver for i in range(4) for j in range(4))
        ok(f"seed {seed}: Theta-weights supported on {{-1,-3,-5}} "
           "(exact consistency at s=1/2,5)", cons)
        ok(f"seed {seed}: teeth C5 != 0",
           any(C[i][j] != 0 for i in range(4) for j in range(4)))
    # ---- control weight structure: A = 0, B = -C (subclass, d=0)
    # (dedicated variable: t6 was rebound by the generic-seed loop above)
    t6c = [F(25), F(0), F(0), F(0), F(0), F(25)]
    Rs = {}
    for s in sfit:
        ts, d1s, d2s = scale_t(t6c, z1, z2, s)
        Rs[s] = build(ts, d1s, d2s, F(5), LAM, V)[0]
    A, B, C = zero(), zero(), zero()
    for i in range(4):
        for j in range(4):
            rows = [[s ** 4, s ** 2, F(1)] for s in sfit]
            rhs = [Rs[s][i][j] * s ** 5 for s in sfit]
            sol = solve3(rows, rhs)
            if sol is None:
                ok("CONTROL: fit singular", False)
                break
            A[i][j], B[i][j], C[i][j] = sol
    ok("CONTROL subclass: A = 0 and B = -C (all entries)",
       all(A[i][j] == 0 and B[i][j] + C[i][j] == 0
           for i in range(4) for j in range(4)))
    # ---- l-scaling weights on generic samples
    sverL = [F(3), F(1, 2), F(5)]
    for seed in (201, 202, 203):
        t6, d1v, d2v = sample(seed)
        l = F(2)
        RL = {s: build(t6, d1v, d2v, s * l, LAM, V)[0]
              for s in [F(1), F(2)] + sverL}
        A2, C6 = zero(), zero()
        det = F(64) - F(4)
        for i in range(4):
            for j in range(4):
                r1, r2 = RL[F(1)][i][j], RL[F(2)][i][j]
                A2[i][j] = (F(64) * r1 - r2) / det
                C6[i][j] = (r2 - F(4) * r1) / det
        cons = all(s ** 2 * A2[i][j] + s ** 6 * C6[i][j] == RL[s][i][j]
                   for s in sverL for i in range(4) for j in range(4))
        ok(f"seed {seed}: l-weights supported on {{+2,+6}} "
           "(exact consistency at s=3,1/2,5)", cons)
        ok(f"seed {seed}: teeth C6 != 0",
           any(C6[i][j] != 0 for i in range(4) for j in range(4)))
    # ---- l-control on subclass: A2 = -C6 (dedicated t6c)
    RLc = {s: build(t6c, z1, z2, s * F(5), LAM, V)[0]
           for s in [F(1), F(2)]}
    det = F(60)
    goodL = True
    for i in range(4):
        for j in range(4):
            a2 = (F(64) * RLc[F(1)][i][j] - RLc[F(2)][i][j]) / det
            c6 = (RLc[F(2)][i][j] - F(4) * RLc[F(1)][i][j]) / det
            if a2 + c6 != 0:
                goodL = False
    ok("CONTROL subclass l-scaling: A2 + C6 = 0 (all entries)", goodL)
    print()
    if FAIL:
        print(f"B1FRAC FAILURES ({len(FAIL)}):")
        for f in FAIL:
            print("  -", f)
        return 1
    print("B1FRAC PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
