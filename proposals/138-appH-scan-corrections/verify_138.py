# Item 138 r1: checks for items 1, 2 (table entry), 4, 5, each with mutation teeth.
import sympy as sp
import numpy as np
fails = 0


def check(name, ok):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1


def teeth(name, ok_mutant):
    # a mutant must be REJECTED by the same test
    check('TEETH ' + name + ' (mutant rejected)', not ok_mutant)


# ---------- item 1: 16 - dim G_int, orbit dK = alpha v in the anti-Hermitian block
def u_basis(n):
    B = []
    for i in range(n):
        M = sp.zeros(n); M[i, i] = sp.I; B.append(M)
    for i in range(n):
        for j in range(i + 1, n):
            M = sp.zeros(n); M[i, j] = 1; M[j, i] = -1; B.append(M)
            M = sp.zeros(n); M[i, j] = sp.I; M[j, i] = sp.I; B.append(M)
    return B


def realvec(M):
    return [sp.re(x) for x in M] + [sp.im(x) for x in M]


def orbit_complement(gens, v=sp.Rational(3, 2)):
    # 16 real anti-Hermitian directions minus the rank of the orbit map alpha -> alpha v
    for g in gens:
        assert (g + g.H) == sp.zeros(4)
    r = sp.Matrix([realvec(v * g) for g in gens]).rank()
    return 16 - r


uB = u_basis(4)
su4 = [g for g in uB if g.trace() == 0] + [sp.diag(sp.I, -sp.I, 0, 0), sp.diag(0, sp.I, -sp.I, 0),
                                          sp.diag(0, 0, sp.I, -sp.I)]
so4 = [g for g in uB if all(sp.im(x) == 0 for x in g)]
u1 = [sp.I * sp.eye(4)]
res = {'U(4)': orbit_complement(uB), 'SU(4)': orbit_complement(su4), 'SO(4)': orbit_complement(so4),
       'U(1)': orbit_complement(u1)}
print('item 1 counts', res, 'dims', len(uB), len(su4), len(so4), len(u1))
check('item 1: dim of anti-Hermitian 4x4 block is 16', sp.Matrix([realvec(g) for g in uB]).rank() == 16)
check('item 1: U(4), SU(4), SO(4), U(1) -> 0, 1, 10, 15',
      [res[k] for k in ('U(4)', 'SU(4)', 'SO(4)', 'U(1)')] == [0, 1, 10, 15])
teeth('item 1: old value 4 for SU(4)', res['SU(4)'] == 4)
teeth('item 1: SU(4) plus trace generator (i.e. U(4)) still leaves 1', orbit_complement(su4 + u1) == 1)

# ---------- item 2: 180 a_2 of M on vectors, -M = -(nabla^2 + E), E = Ric (item 133 record)
Riem2, Ric2, R2 = sp.symbols('Riem2 Ric2 R2')


def a2(sE, sE2, sOm):
    # tr1 = 4, trE = sE R, trE^2 = sE2 Ric^2, tr Omega^2 = sOm Riem^2
    e = 4 * (Riem2 - Ric2 + sp.Rational(5, 2) * R2) + 30 * sE * R2 + 90 * sE2 * Ric2 + 15 * sOm * Riem2
    P = sp.Poly(sp.expand(e), Riem2, Ric2, R2)
    return tuple(P.coeff_monomial(m) for m in (Riem2, Ric2, R2))


check('item 2: M on vectors 180 a_2 = (-11, 86, 40), i.e. the coefficients are evaluated', a2(1, 1, -1) == (-11, 86, 40))
teeth('item 2: opposite endomorphism sign E=-Ric reproduces (-11,86,40)', a2(-1, 1, -1) == (-11, 86, 40))

# ---------- item 4: nu_+ + nu_- versus 2 nu_l
n, l, g, e = sp.symbols('n l g epsilon', positive=True)
nup = sp.sqrt(l**2 + 2 * g * l * (n - 1) + ((n - 1) / 2)**2) / n
num = sp.sqrt(l**2 - 2 * g * l * (n - 1) + ((n - 1) / 2)**2) / n
nul = sp.sqrt(l**2 + ((n - 1) / 2)**2) / n
S = sp.series((nup + num).subs(n, 1 + e), e, 0, 3).removeO()
Dd = sp.series((nup + num - 2 * nul).subs(n, 1 + e), e, 0, 3).removeO()
first_S = sp.simplify(S.coeff(e, 1))
first_D = sp.simplify(Dd.coeff(e, 1))
second_D = sp.simplify(Dd.coeff(e, 2))
print('item 4: [eps^1](nu_+ + nu_-) =', first_S, '; [eps^1](nu_+ + nu_- - 2 nu_l) =', first_D,
      '; [eps^2](nu_+ + nu_- - 2 nu_l) =', second_D)
check('item 4: old wording false - nu_+ + nu_- has first-order term -2 l', sp.simplify(first_S + 2 * l) == 0)
check('item 4: corrected wording - difference from 2 nu_l has no first-order term, every g', first_D == 0)
check('item 4: difference starts at second order with coefficient -g^2/l', sp.simplify(second_D + g**2 / l) == 0)
dn = sp.simplify(sp.diff(-(nup + num) / 2, n).subs(n, 1))
print('item 4: d/dn[-(nu_+ + nu_-)/2] at n=1 =', dn)
check('item 4: d/dn of -(nu_+ + nu_-)/2 at n=1 is g-independent (L563 still follows)', sp.diff(dn, g) == 0)
gp = sp.symbols('gp', positive=True)
nupm = sp.sqrt(l**2 + 2 * g * l * (n - 1) + ((n - 1) / 2)**2) / n
numm = sp.sqrt(l**2 - 2 * gp * l * (n - 1) + ((n - 1) / 2)**2) / n
Dm = sp.series((nupm + numm - 2 * nul).subs(n, 1 + e), e, 0, 2).removeO().coeff(e, 1)
teeth('item 4: asymmetric doublet coupling (g != gp) has no first-order term', sp.simplify(Dm) == 0)
for nv, lv, gv in [(1.01, 1, 1), (1.02, 2, 0.5), (0.99, 1, 3)]:
    sub = {n: nv, l: lv, g: gv}
    dS = float((nup + num).subs(sub)) - 2 * lv
    dD = float((nup + num - 2 * nul).subs(sub))
    print(f'  n={nv} l={lv} g={gv}: nu_++nu_- - 2l = {dS:.3e}   nu_++nu_- - 2nu_l = {dD:.3e}')

# ---------- item 5: normalisation in the D>=2 non-identifiability paragraph
L1, L2, L3, a, b, th = sp.symbols('l1 l2 l3 a b theta', positive=True)


def Rot(i, j, t, N=3):
    M = sp.eye(N); c, s = sp.cos(t), sp.sin(t)
    M[i, i] = c; M[j, j] = c; M[i, j] = -s; M[j, i] = s
    return M


Lam = sp.diag(L1, L2, L3)
tau = L1 + L2 + L3
G = Rot(0, 1, th) * Lam * Rot(0, 1, th).T
d = [G[k, k] / tau for k in range(3)]
check('item 5: trace hyperplane of d is sum d_i = 1', sp.simplify(sum(d) - 1) == 0)
teeth('item 5: old constraint sum d_i = tau', sp.simplify(sum(d) - tau) == 0)
P2 = sum(x**2 for x in d)
core = L1**2 + L2**2 + L3**2 - 2 * (L1 - L2)**2 * sp.sin(th)**2 * sp.cos(th)**2
check('item 5: P_2 = tau^-2 (sum_k l_k^2 - 2(l_i-l_j)^2 sin^2 cos^2) on the plane rotation',
      sp.simplify(sp.expand(P2 - core / tau**2)) == 0)
teeth('item 5: displayed P_2 without tau^-2', sp.simplify(sp.expand(P2 - core)) == 0)
check('item 5: P_2 varies along the curve for l1 != l2', sp.simplify(sp.diff(P2, th).subs({th: sp.pi / 8, L1: 3, L2: 1, L3: 1})) != 0)
U = Rot(0, 2, b) * Rot(0, 1, a)
G2 = U * Lam * U.T
Jd = sp.Matrix([[sp.diff(G2[0, 0] / tau, a), sp.diff(G2[0, 0] / tau, b)],
                [sp.diff(G2[1, 1] / tau, a), sp.diff(G2[1, 1] / tau, b)]]).det()
Jd = sp.simplify(Jd.subs({a: sp.pi / 4, b: sp.pi / 4}))
target_new = (L2 - L1) * (L3 - (L1 + L2) / 2) / tau**2
print('item 5: Jacobian of (d1,d2) at (pi/4, pi/4) =', sp.factor(Jd))
check('item 5: Jacobian of (d1,d2) = tau^-2 (l2-l1)(l3-(l1+l2)/2)', sp.simplify(Jd - target_new) == 0)
teeth('item 5: Jacobian without tau^-2', sp.simplify(Jd - target_new * tau**2) == 0)
rng = np.random.default_rng(138)
Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
Q, _ = np.linalg.qr(Z)
lam = np.array([3.0, 1.5, 0.5])
Gn = Q @ np.diag(lam) @ Q.conj().T
t = lam.sum()
lhs = Gn[0, 0].real / t
check('item 5: G11/tau = sum_j (l_j/tau)|u_1j|^2', abs(lhs - np.sum(lam / t * np.abs(Q[0, :])**2)) < 1e-12)
teeth('item 5: G11/tau = sum_j l_j|u_1j|^2 (old)', abs(lhs - np.sum(lam * np.abs(Q[0, :])**2)) < 1e-12)


def rho2(M):
    return sum((M[k, k] / M.trace())**2 for k in range(2))


check('item 5: D=2 paragraph values 5/8, 1/2 use d = G_ii/tau (consistency of the convention)',
      rho2(sp.Matrix([[3, 0], [0, 1]])) == sp.Rational(5, 8) and rho2(sp.Matrix([[2, 1], [1, 2]])) == sp.Rational(1, 2))
print('FAILS', fails)
print('ALL PASS' if fails == 0 else 'SOME FAIL')
