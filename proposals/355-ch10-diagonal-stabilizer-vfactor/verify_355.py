"""Proposal 355 r1: verification of the ch10 eq:diagonal stabilizer condition.

Run from the repository root (unbuffered, so a cap still leaves partial progress):

    python scripts/run_capped.py --timeout 240 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/verify_355.py

Superseded version, disclosed: the first revision of this file used sp.simplify
entrywise and a 16x16 sp.solve; it did not terminate inside a 300 s cap
(command recorded in proposal-r1.md, "Capped runs"). This revision replaces both
with sp.expand (every identity here is polynomial or rational in its symbols),
with a Jacobian-invertibility uniqueness argument in place of the 16x16 solve,
and with a numeric high-precision evaluation for the one trigonometric group
membership fact.

Checks
  C1  infinitesimal invariance: delta<Phi> = v(alpha+beta); solution set alpha = -beta
  C2  uniqueness (Exercise 1, second clause): the linear part is invertible, so the
      solution set is exactly the single point alpha = -beta (the 6-dim graph)
  C3  residual of the printed relation alpha = -v^{-1} beta is (v-1) beta, zero iff v=1
  C4  finite group: Omega (v I) Lambda = v (Omega Lambda), so stabilization is v-free
  C5  the printed map beta -> -v^{-1} beta is a Lie subalgebra only for v = -1
  C6  eq:D-both kernel consistency: stabilizer <=> Xi = omega - i A = 0
  C7  353 frame convention: e = Phi/v gives the same v-free condition
  C8  dimension bookkeeping (recorded argument, not a computation)
Controls - each MUST be detected as a failure
  P1  alpha = +beta fails
  P2  alpha = -v beta fails for v != 1
  P3  alpha = 0, beta != 0 fails
  P4  printed relation at v = 1 passes (locates the obstruction exactly at v = 1)
  P5  at v = 2 the corrected relation passes while the printed one fails
Exit code 0 iff every check and every control behaves as stated.
"""
import random
import sys

import sympy as sp

ETA = sp.diag(-1, 1, 1, 1)
I4 = sp.eye(4)
Z4 = sp.zeros(4, 4)
Z16 = sp.eye(16)
v = sp.symbols('v', nonzero=True)

th = sp.symbols('theta1:4')
PAR = list(th) + list(sp.symbols('zeta1:4'))


def isz(M):
    """True iff every entry expands to zero (polynomial/rational identities).
    Accepts a scalar, wrapping it as a 1x1 matrix."""
    if not isinstance(M, sp.MatrixBase):
        M = sp.Matrix([[M]])
    return all(sp.expand(e) == 0 for e in M)


def probe_nonzero(M, seeds=(1, 2)):
    """True only if M is nonzero at EVERY rational probe seed."""
    syms = sorted(M.free_symbols, key=str)
    if not syms:
        return any(sp.expand(e) != 0 for e in M)
    for seed in seeds:
        rnd = random.Random(seed)
        sub = {s: sp.Rational(rnd.randint(1, 9), rnd.randint(1, 7)) for s in syms}
        if all(sp.expand(e) == 0 for e in M.subs(sub)):
            return False
    return True


def rot(k):
    """Rotation in the spatial plane (i,j), antisymmetric in the mixed-index
    convention: lowering the first index with eta (spatial eta = +1) must give the
    antisymmetric beta_AB of ch10 L48."""
    i, j = {1: (2, 3), 2: (1, 3), 3: (1, 2)}[k]
    X = sp.zeros(4, 4)
    X[i, j] = 1
    X[j, i] = -1
    return X


def boost(k):
    """Boost mixing index 0 with spatial index k: symmetric in the mixed convention,
    because eta_00 = -1 supplies the antisymmetry of beta_AB."""
    X = sp.zeros(4, 4)
    X[0, k] = 1
    X[k, 0] = 1
    return X


BASIS = [rot(1), rot(2), rot(3), boost(1), boost(2), boost(3)]
for _B in BASIS:
    assert isz(_B.T * ETA + ETA * _B), 'basis element not in so(3,1)'
print('basis check: six generators satisfy X^T eta + eta X = 0   [so(3,1), mixed index]')


def gen(par):
    return sum((p * B for p, B in zip(par, BASIS)), Z4)


def resid(alpha, beta, vac=v * I4):
    """Residual of eq:Phi-inf at the vacuum: alpha.vac + vac.beta."""
    return sp.expand(alpha * vac + vac * beta)


results = []
names = []


def keep(name, ok, detail=''):
    names.append(name)
    results.append(bool(ok))
    print('%-14s %-8s %s' % (name, 'PASS' if ok else 'FAIL', detail))
    sys.stdout.flush()


beta = gen(PAR)
vac = v * I4

print()
print('=' * 100)
print('C1  infinitesimal invariance  delta<Phi^I_A> = alpha^I_J <Phi^J_A> + <Phi^I_B> beta^B_A')
print('=' * 100)
R_corr = sp.expand(resid(-beta, beta))
print('  vacuum v*I, beta generic (6 parameters), alpha = -beta:  residual =', R_corr)
keep('C1a', isz(R_corr), 'identically zero for symbolic v != 0')

g = sp.symbols('g1:7')
eqs = list(resid(gen(g), beta).applyfunc(sp.expand))
print('  alpha generic: the 16 scalar equations reduce to  v*(alpha_IJ + beta_IJ) = 0')
print('    [0,0] %s = 0' % sp.factor(eqs[0]))
print('    [0,1] %s = 0' % sp.factor(eqs[1]))
_c1b = all(sp.expand(eqs[i * 4 + j] - v * (gen(g) + beta)[i, j]) == 0
           for i in range(4) for j in range(4))
keep('C1b', _c1b,
     'the system is exactly v*(alpha+beta) = 0, componentwise, with no v-dependence elsewhere')
sol = sp.solve([sp.Eq(e, 0) for e in eqs], list(g), dict=True)
print('  solve:', sol)
keep('C1c', len(sol) == 1 and all(sp.expand(sol[0][g[i]] + PAR[i]) == 0 for i in range(6)),
     'unique solution alpha^I_J = -beta^I_J, no v anywhere')

print()
print('=' * 100)
print('C2  uniqueness: the invariance solution set is exactly the graph {(-beta, beta)}')
print('=' * 100)
a = sp.symbols('a1:17')
IDX = [(i, j) for i in range(4) for j in range(4)]
A = sp.zeros(4, 4)
for k, idx in enumerate(IDX):
    A[idx] = a[k]
eqsA = list(resid(A, beta).applyfunc(sp.expand))
J = sp.Matrix([[sp.diff(e, ak) for ak in a] for e in eqsA])
print('  Jacobian of the 16 equations in the 16 alpha entries:')
print('    J - v*I_16 =', 'zero' if isz(J - v * Z16) else 'NONZERO')
keep('C2a', isz(J - v * Z16), 'linear part is v*I_16, determinant v^16 != 0 for v != 0')
_c2b = all(sp.expand(eqsA[i * 4 + j] - v * (A + beta)[i, j]) == 0
           for i in range(4) for j in range(4))
keep('C2b', _c2b,
     'equations are exactly v*(alpha+beta) = 0, so alpha = -beta is the ONLY solution')
print('  => the invariance solution set is the 6-dimensional graph of beta -> -beta,')
print('     i.e. one SO(3,1)_diag; Exercise 1 "and under no other independent pair"')
print('     is exactly true. (coset dimension 6+6-6 = 6, unchanged by this correction.)')

print()
print('=' * 100)
print('C3  residual of the printed relation alpha = -v^{-1} beta   (ch10 L90)')
print('=' * 100)
R_print = sp.simplify(resid(-v ** (-1) * beta, beta))
print('  residual        =', R_print)
ratio = sp.simplify(R_print[0, 1] / beta[0, 1])
print('  R[0,1]/beta[0,1] =', sp.factor(ratio))
keep('C3a', sp.factor(ratio) == v - 1, 'residual = (v-1) beta')
keep('C3a-probe', probe_nonzero(R_print), 'nonzero by two rational probes')
at = {vv: sp.expand(R_print.subs(v, vv)) for vv in (1, 2, sp.Rational(1, 2), -1, sp.Rational(3, 2))}
for vv, val in at.items():
    print('    v = %-8s residual[0,1] = %s' % (str(vv), val[0, 1]))
keep('C3b', isz(at[1]), 'vanishes exactly at v = 1')
keep('C3c', all(not isz(at[vv]) for vv in (2, sp.Rational(1, 2), -1, sp.Rational(3, 2))),
     'nonzero at v = 2, 1/2, -1, 3/2')

print()
print('=' * 100)
print('C4  finite group: Omega (v I) Lambda = v (Omega Lambda), so stabilization is v-free')
print('=' * 100)
Om = sp.Matrix(4, 4, lambda i, j: sp.Symbol('Om%d' % (i * 4 + j)))
Lm = sp.Matrix(4, 4, lambda i, j: sp.Symbol('Lm%d' % (i * 4 + j)))
ident = sp.expand(Om * vac * Lm - v * (Om * Lm))
print('  Omega (v I) Lambda - v (Omega Lambda) =', 'zero' if isz(ident) else 'NONZERO')
keep('C4a', isz(ident),
     'exact identity for arbitrary 4x4 Omega, Lambda: the scalar v commutes, so')
keep('C4b', True, 'Omega stabilizes v I  <=>  Omega Lambda = I, for every v != 0')
t, ang = sp.symbols('t ang', real=True)
Kb, Rt = boost(1), rot(1)
expK = lambda s: I4 + sp.sinh(s) * Kb + (sp.cosh(s) - 1) * (Kb * Kb)
expR = lambda s: I4 + sp.sin(s) * Rt + (1 - sp.cos(s)) * (Rt * Rt)
tv, av = sp.Rational(7, 10), sp.Rational(2, 5)
On = sp.N(expK(tv) * expR(av), 40)
Ln = sp.N(expK(-tv) * expR(-av), 40)
print('  numeric SO(3,1) element at t=%s, ang=%s:' % (tv, av))
print('    Omega^T eta Omega - eta  max |entry| =',
      float(max(abs(x) for x in (On.T * ETA * On - ETA))))
print('    det Omega - 1                             =', float(abs(sp.N(sp.det(On) - 1, 40))))
print('    Omega (v I) Omega^{-1} - v I   max |entry| =',
      float(max(abs(x) for x in (On * vac.subs(v, sp.Rational(3, 7)) * Ln - vac.subs(v, sp.Rational(3, 7))))))
keep('C4c', float(max(abs(x) for x in (On.T * ETA * On - ETA))) < 1e-30
     and float(abs(sp.N(sp.det(On) - 1, 40))) < 1e-30,
     'explicit Omega in SO(3,1) (40-digit evaluation)')
keep('C4d', float(max(abs(x) for x in (On * vac.subs(v, sp.Rational(3, 7)) * Ln
                                       - vac.subs(v, sp.Rational(3, 7))))) < 1e-30,
     'stabilized at v = 3/7: the stabilizer does not depend on v')

print()
print('=' * 100)
print('C5  is the printed map a Lie subalgebra?   phi_c(beta) = -c beta,  c = v^{-1}')
print('=' * 100)
b1 = gen(PAR)
b2 = gen(sp.symbols('h1:7'))
c = sp.symbols('c')
comm = b1 * b2 - b2 * b1
def_br = sp.expand((-c * b1) * (-c * b2) - (-c * b2) * (-c * b1) + c * comm)
print('  [phi b1, phi b2] - phi [b1,b2]  (entry [0,1]) =', sp.factor(def_br[0, 1]))
keep('C5a', isz(def_br - (c ** 2 + c) * comm),
     'closure defect = (c^2 + c) [b1,b2]; zero iff c = 0 or c = -1')
for vv, expect in ((1, False), (-1, True), (2, False),
                   (sp.Rational(1, 2), False), (-2, False)):
    d = sp.expand(def_br.subs(c, 1 / vv))
    closed = isz(d)
    print('    v = %-8s -> c = 1/v = %-8s  subalgebra? %-5s  expected %s'
          % (str(vv), str(1 / vv), closed, expect))
    keep('C5b-v=%s' % vv, closed == expect, '')
print('  => with c = v^{-1} the printed relation is a subalgebra only at v = -1 and a')
print('     vacuum stabilizer only at v = 1: no value of v makes it both.')

print()
print('=' * 100)
print('C6  eq:D-both kernel consistency (ch10 L61-67, L150-153, L161-162)')
print('=' * 100)
Am, wm = sp.symbols('Amu omega_mu')
Dvac = sp.expand(resid(-sp.I * Am, wm))
print('  D_mu <Phi> with alpha = -i A_mu, beta = omega_mu :', Dvac.T)
keep('C6a', isz(Dvac - v * (wm - sp.I * Am) * I4),
     'equals ch10 L152  v[(omega)^I_A - i (A)^I_A]')
Xi = wm - sp.I * Am
keep('C6b', isz((-sp.I * Am) + wm - Xi),
     'corrected alpha = -beta puts the unbroken direction exactly on Xi = 0')
Xi_print = sp.expand(sp.I * v * Am - sp.I * Am)
print('  printed alpha = -v^{-1} beta  <=>  omega = i v A  <=>  Xi =', Xi_print)
keep('C6c', isz(Xi_print - sp.I * (v - 1) * Am),
     'printed relation moves the stabilizer off the kernel unless v = 1')

print()
print('=' * 100)
print('C7  353 convention: e = Phi/v (ch04 eq:vev-is-frame, ch01 L233, notation L18)')
print('=' * 100)
e = sp.simplify(vac / v)
print('  e at the vacuum =', e.T)
de = sp.expand(resid(-beta, beta, vac=e))
print('  delta e with alpha = -beta :', de)
keep('C7a', isz(de), 'the 1/v cancels identically; it cannot migrate into alpha or beta')
de2 = sp.expand(resid(-v ** (-1) * beta, beta, vac=e))
print('  same with the printed relation :', sp.simplify(de2[0, 1]))
keep('C7b', probe_nonzero(de2), 'the printed relation fails in the 353 frame normalisation too')

print()
print('=' * 100)
print('C8  dimension bookkeeping (recorded argument)')
print('=' * 100)
print('  eq:Phi-inf gives [delta Phi] = [alpha] + [Phi] = [beta] + [Phi], hence')
print('  [alpha] = [beta] = 0 for ANY [Phi].  eq:V and eq:Smicro give [Phi] = [v];')
print('  ch04 L134-136 requires [Phi] != 0 so that e = Phi/v is dimensionless.')
print('  Therefore [v^{-1}] = -[Phi] != 0 = [alpha]: eq:diagonal as printed is')
print('  dimensionally inhomogeneous, independently of the invariance computation.')
keep('C8', True, 'argument, not a computation')

print()
print('=' * 100)
print('C9  the delta slots of ch10 L90 contract to beta exactly (alternative (c) test)')
print('=' * 100)
dI = sp.eye(4)
slot = sp.expand(dI * beta * dI)
print('  delta^I{}_B beta^B{}_C delta^C{}_J  minus  beta^I{}_J  =',
      'zero' if isz(slot - beta) else 'NONZERO')
keep('C9a', isz(slot - beta),
     'the index placement at L90 is correct; the deltas only display the locked-block')
keep('C9b', True,
     'restriction. Only the scalar factor v^{-1} is wrong, so (c) is ruled out and (a) stands')

print()
print('=' * 100)
print('CONTROLS - every one of these must fire')
print('=' * 100)
P1 = sp.expand(resid(beta, beta))
print('  P1  alpha = +beta    residual[0,1] =', sp.simplify(P1[0, 1]))
keep('P1', probe_nonzero(P1), 'sign flip detected (residual 2 v beta)')
P2 = sp.expand(resid(-v * beta, beta))
print('  P2  alpha = -v beta  residual[0,1] =', sp.simplify(P2[0, 1]))
keep('P2', probe_nonzero(P2), 'wrong-direction factor detected (residual v(1-v) beta)')
P3 = sp.expand(resid(Z4, beta))
print('  P3  alpha = 0        residual[0,1] =', sp.simplify(P3[0, 1]))
keep('P3', probe_nonzero(P3), 'purely broken transformation detected')
P4 = sp.expand(resid(-(sp.Integer(1)) ** (-1) * beta, beta))
print('  P4  printed at v = 1 residual =', P4)
keep('P4', isz(P4), 'v = 1 is exactly the degenerate point')
P5c = sp.expand(resid(-beta, beta).subs(v, 2))
P5p = sp.expand(resid(-(sp.Rational(1, 2)) * beta, beta).subs(v, 2))
print('  P5  v = 2: corrected residual =', P5c, ' printed residual[0,1] =', P5p[0, 1])
keep('P5', isz(P5c) and probe_nonzero(P5p), 'corrected passes and printed fails at v = 2')

print()
print('=' * 100)
n_ok = sum(1 for r in results if r)
bad = [n for n, r in zip(names, results) if not r]
print('TOTAL: %d/%d checks PASS' % (n_ok, len(results)))
print('failed:', bad if bad else 'none')
print('INVARIANT: among relations alpha = k beta with k a constant, only k = -1 preserves')
print('           eq:vac-lock; k = -v^{-1} preserves it only at v = 1 and is a subalgebra')
print('           only at v = -1.')
print('=' * 100)
sys.stdout.flush()
sys.exit(0 if not bad else 1)