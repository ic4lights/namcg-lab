"""Item 280 r1 verification (sympy, exact).  Run from the repo root:
    python scripts/run_capped.py --timeout 300 -- python proposals/280-corr-O1-problemD-toy/verify_280.py
Correction O1 of the appH paragraph 'A finite-N matrix toy for the class relations' (Problem D ledger).
Coordinates (theta, phi, psi) on the frame bundle of the unit two-sphere (chart away from the poles),
xi = d_psi.  h_a = e_a - omega_a xi are the lifts of the FIXED frame (the merged 'D_a');
D_a = u_a^b h_b with u = rotation by psi are the equivariant operators of the coordinate form of the class.
Every claim has a tooth: a mutated input that must make the check FAIL."""
import sympy as sp

th, ph, psi = sp.symbols('theta phi psi', real=True)
X = (th, ph, psi)
f = sp.Function('f')(*X)
g = sp.Function('g')(*X)
lam = sp.Function('lam')(th, ph)          # real function on the base
ok = True


def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)


def S(e):
    return sp.simplify(sp.trigsimp(sp.expand(e)))


def br(A, B):                              # Lie bracket of vector fields (component lists in d_theta, d_phi, d_psi)
    return [S(sum(A[j] * sp.diff(B[i], X[j]) - B[j] * sp.diff(A[i], X[j]) for j in range(3))) for i in range(3)]


def lin(*terms):                           # sum of coeff*field
    return [S(sum(c * F[i] for c, F in terms)) for i in range(3)]


def eq(A, B):
    return all(S(A[i] - B[i]) == 0 for i in range(3))


def act(A, h):
    return sum(A[i] * sp.diff(h, X[i]) for i in range(3))


def div(A):                                # divergence in the measure sin(theta) dtheta dphi dpsi
    return S(sum(sp.diff(sp.sin(th) * A[i], X[i]) for i in range(3)) / sp.sin(th))


c, s = sp.cos(psi), sp.sin(psi)
om = {1: sp.Integer(0), 2: -sp.cot(th)}   # omega^{12}(e_a), omega^{12} = -cos(theta) dphi
XI = [0, 0, 1]
h1 = [1, 0, 0]                              # e_1 - omega_1 xi
h2 = [0, 1 / sp.sin(th), sp.cot(th)]        # e_2 - omega_2 xi
U = sp.Matrix([[c, -s], [s, c]])            # u_a^b, rotation by psi
D1 = lin((U[0, 0], h1), (U[0, 1], h2))      # cos h1 - sin h2
D2 = lin((U[1, 0], h1), (U[1, 1], h2))      # sin h1 + cos h2
D = {1: D1, 2: D2}
neg = lambda A: [S(-a) for a in A]

# ---------------- 0. the merged data (fixed-frame lifts h_a) ----------------
check('0.1 [e1,e2] = -cot e2 (anholonomy of the fixed frame)', eq(br([1, 0, 0], [0, 1 / sp.sin(th), 0]), [0, -sp.cot(th) / sp.sin(th), 0]))
check('0.2 [h1,h2] = -cot h2 - xi (merged equation, true for the h_a)', eq(br(h1, h2), lin((-sp.cot(th), h2), (-1, XI))))
check('0.3 xi-component of [h1,h2] is -csc^2', S(br(h1, h2)[2] + 1 / sp.sin(th)**2) == 0)
check('0.4 [xi,h_a] = 0 for a = 1,2', eq(br(XI, h1), [0, 0, 0]) and eq(br(XI, h2), [0, 0, 0]))
check('0.5 TOOTH-O1: h_a violate [S_12,h_1] = -h_2 (S_12 = +xi)', not eq(br(XI, h1), neg(h2)))
check('0.6 TOOTH-O1: h_a violate it for S_12 = -xi as well', not eq(br(neg(XI), h1), neg(h2)))
check('0.7 h_1 not divergence-free (div = cot theta): fixed-frame lifts need t_a != 0', S(div(h1) - sp.cot(th)) == 0)

# ---------------- 1. coordinate form of the class reproduces D_a = u_a^b h_b ----------------
# vertical part u_f^g omega_mu^c_g d/du_f^c on SO(2): omega^1_2 = omega^{12}, omega^2_1 = -omega^{12} (Euclidean)
w = sp.Symbol('w')
Om = sp.Matrix([[0, w], [-w, 0]])           # Om[c, g] = omega^c_g
ok_v = True
for F_ in range(2):
    for C_ in range(2):
        delta = sum(U[F_, G_] * Om[C_, G_] for G_ in range(2))     # rate of u_f^c
        ok_v &= S(delta - w * sp.diff(U[F_, C_], psi)) == 0
check('1.1 u_f^g omega^c_g d/du_f^c = omega d/dpsi on SO(2) (vertical part of the coordinate form)', ok_v)
print('NOTE 1.2 (inference from 1.1, not a check) D_a = u_a^b (e_b - omega_b xi): D1 = cos h1 - sin h2, D2 = sin h1 + cos h2')

# ---------------- 2. first class relation [S_cd, D_a] = eta_ad D_c - eta_ac D_d, eta = delta ----------------
Sg = {(1, 2): XI, (2, 1): neg(XI)}
d = lambda i, j: 1 if i == j else 0
ok1 = True
for (cc, dd), Scd in Sg.items():
    for a in (1, 2):
        ok1 &= eq(br(Scd, D[a]), lin((d(a, dd), D[cc]), (-d(a, cc), D[dd])))
check('2.1 first relation, all (c,d,a), S_12 = xi: [xi,D1] = -D2, [xi,D2] = D1', ok1)
check('2.2 TOOTH: S_12 = -xi fails', not eq(br(neg(XI), D1), neg(D2)))
for nm, V in (('opposite sense u(-psi)', sp.Matrix([[c, s], [-s, c]])), ('double angle u(2psi)',
              sp.Matrix([[sp.cos(2 * psi), -sp.sin(2 * psi)], [sp.sin(2 * psi), sp.cos(2 * psi)]])),
              ('constant rotation u(pi/5)', sp.Matrix([[sp.cos(sp.pi / 5), -sp.sin(sp.pi / 5)], [sp.sin(sp.pi / 5), sp.cos(sp.pi / 5)]]))):
    B1 = lin((V[0, 0], h1), (V[0, 1], h2)); B2 = lin((V[1, 0], h1), (V[1, 1], h2))
    check('2.T TOOTH non-equivariant variant fails first relation: ' + nm, not (eq(br(XI, B1), neg(B2)) and eq(br(XI, B2), B1)))

# ---------------- 3. second relation: T = 0, R_12^12 = -1, F = 0 ----------------
C12 = br(D1, D2)
check('3.1 [D1,D2] = -xi exactly', eq(C12, neg(XI)))
print('NOTE 3.2 (reading of 3.1 against the second relation, not a check) T = 0, R_12^12 S_12 = -xi: R_12^12 = -1, F = 0')
check('3.3 TOOTH: [D1,D2] != -cot D2 - xi (the merged equation does not hold for the class operators)',
      not eq(C12, lin((-sp.cot(th), D2), (-1, XI))))
check('3.4 TOOTH: [D1,D2] != +xi', not eq(C12, XI))
check('3.5 d omega^{12}(e1,e2) = +1 (Gauss curvature 1)', S(sp.diff(-sp.cos(th), th) / sp.sin(th)) == 1)
a_, b_ = sp.symbols('a b')
sol = sp.solve([sp.Eq(C12[i], a_ * D1[i] + b_ * D2[i]) for i in range(3)], [a_, b_], dict=True)
check('3.6 -xi is not in the span of D1, D2 (vertical vs horizontal)', sol == [])
check('3.7 det(D1,D2,xi) = csc theta != 0: pointwise frame of the bundle', S(sp.Matrix([D1, D2, XI]).det() - 1 / sp.sin(th)) == 0)
# Leibniz: commutator is a first-order derivation; slot -xi is a vertical derivation, not order zero
Cv = lambda h: act(C12, h)
check('3.8 [D1,D2] obeys Leibniz (first order)', S(Cv(f * g) - f * Cv(g) - g * Cv(f)) == 0)

# ---------------- 4. contracted identity [D^a,[D_a,D_b]] = R_ab^ae D_e = -Ric_b^e D_e, Ric = delta ----------------
okc = True
for b in (1, 2):
    tot = [0, 0, 0]
    for a in (1, 2):
        tot = lin((1, tot), (1, br(D[a], br(D[a], D[b]))))
    okc &= eq(tot, neg(D[b]))
check('4.1 sum_a [D_a,[D_a,D_b]] = -D_b (R_ab^ae = -Ric_b^e, Ric_b^e = delta_b^e on the unit sphere)', okc)
check('4.2 TOOTH: with the h_a the same sum is not -h_b', not eq(lin((1, br(h1, br(h1, h2))), (1, br(h2, br(h2, h2)))), neg(h2)))

# ---------------- 5. local rotations [lam xi, D_a] = lam[xi,D_a] - (D_a lam) xi ----------------
okr = True
for a in (1, 2):
    lhs = br([0, 0, lam], D[a])
    rhs = lin((lam, br(XI, D[a])), (-act(D[a], lam), XI))
    okr &= eq(lhs, rhs)
    # general formula lam^c_a D_c - (D_a lam) S_12 with lam^{12} = lam, lam^c_a = lam^{cd} delta_da
    lcd = {(1, 2): lam, (2, 1): -lam, (1, 1): 0, (2, 2): 0}
    gen = lin(*[(lcd[(cc, a)], D[cc]) for cc in (1, 2)], (-act(D[a], lam), XI))
    okr &= eq(lhs, gen)
check('5.1 [lam xi, D_a] = lam[xi,D_a] - (D_a lam) xi = lam^c_a D_c - (D_a lam) S_12', okr)
check('5.2 explicitly [lam xi, D1] = -lam D2 - (D1 lam) xi',
      eq(br([0, 0, lam], D1), lin((-lam, D2), (-act(D1, lam), XI))))
check('5.3 TOOTH: merged form [lam xi, D_a] = -(D_a lam) xi fails for the class operators',
      not eq(br([0, 0, lam], D1), lin((-act(D1, lam), XI),)))
check('5.4 lambda^{12} = det(u) lam_hat^{12} = lam_hat: a base function for SO(2)', S(U.det()) == 1)

# ---------------- 6. Hermiticity in the measure |det e|^{-1} d^2y dHaar = sin dtheta dphi dpsi ----------------
check('6.1 div D1 = div D2 = div xi = 0 (t_a = T_ac^c/2 = 0 consistent)', div(D1) == 0 and div(D2) == 0 and div(XI) == 0)
check('6.2 TOOTH: div h_2 = 0 but div h_1 = cot theta != 0', div(h2) == 0 and div(h1) != 0)

# ---------------- 7. unchanged fuzzy-sphere claims (spectrum of sum ad_J^2), N = 2..5 ----------------
def spin(j):
    n = int(2 * j + 1); ms = [j - k for k in range(n)]
    Jp = sp.zeros(n)
    for k in range(1, n):
        m = ms[k]; Jp[k - 1, k] = sp.sqrt(j * (j + 1) - m * (m + 1))
    Jm = Jp.T
    return [(Jp + Jm) / 2, (Jp - Jm) / (2 * sp.I), sp.diag(*ms)]


okf = True
for N in (2, 3, 4, 5):
    j = sp.Rational(N - 1, 2); J = spin(j); n = N
    E = [sp.zeros(n) for _ in range(n * n)]
    for k in range(n * n):
        E[k][k // n, k % n] = 1
    L = sp.zeros(n * n)
    for k in range(n * n):
        v = sum((J[i] * (J[i] * E[k] - E[k] * J[i]) - (J[i] * E[k] - E[k] * J[i]) * J[i] for i in range(3)), sp.zeros(n))
        for r in range(n * n):
            L[r, k] = v[r // n, r % n]
    ev = L.eigenvals()
    okf &= ev == {l * (l + 1): 2 * l + 1 for l in range(N)}
check('7.1 sum ad_J^2 on End(C^N) has spectrum l(l+1), mult 2l+1, 0<=l<=N-1 (N=2..5; paragraph claim kept)', okf)

print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
