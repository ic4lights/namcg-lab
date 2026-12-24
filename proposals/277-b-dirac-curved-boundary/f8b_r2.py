r"""Proposal 277 r2: backing for the corrected relative bound (review-r1 finding 1).

Run from the repository root:  python proposals/277-b-dirac-curved-boundary/f8b_r2.py

Gamma matrices exactly as in fermi_dirac.py (gamma^1..4, hermitian, unitary).  Checks (exact unless stated):
  G1 the map (a, b) -> gamma^3 a + gamma^4 b has  Gam Gam^dag = 2 I, so |gamma^alpha X_alpha| <= sqrt2 |X| pointwise;
  G2 sqrt2 is attained (b = gamma^4 gamma^3 a), so the constant cannot be lowered by the pointwise step;
  G3 M = u2 k (1 - u2 k)^{-1}, k symmetric with |k| <= kappa: |M| <= kappa delta/(1 - kappa delta) on |u2| < delta
     (eigenvalue function x/(1-x) on [-kappa delta, kappa delta]); sup attained at u2 -> delta, k = kappa;
  G4 sqrt2 x/(1 - x) < 1 on 0 <= x < 1  iff  x < sqrt2 - 1;
  G5 umbilic Sigma (incl. round spheres, the balls): W = (f - 1) x tangential part (F8 of fermi_dirac.py), so the
     relative bound is sup|f - 1| = kappa delta/(1 - kappa delta) on ||K_Sigma w|| <= ||K_prod w||, without sqrt2;
     sharper constant valid there for kappa delta < 1/2 (recorded in the proposal, not in the payload);
  G6 numerical spot check of G1 + G3 combined on random symmetric k and random spinors (mpmath, 40 digits).
Teeth (must fire): T1 the r1 chain through |grad w| without sqrt2 is violated by the G2 vector (so the general
  constant needs sqrt2; the umbilic G5 constant avoids that chain);
  T2 the r1 threshold kappa delta < 1/2 does not make the sqrt2 bound < 1 (x = 0.45 gives > 1);
  T3 a non-unitary 'gamma^4' (2 gamma^4) breaks G1.
"""
import random, sys
import sympy as sp
import mpmath as mp

def say(*a):
    print(*a); sys.stdout.flush()

I = sp.I
s0 = sp.eye(2); s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -I], [I, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]])
kron = sp.kronecker_product
g = [kron(s1, s0), kron(s2, s0), kron(s3, s1), kron(s3, s2)]
for a in range(4):
    for b in range(4):
        assert g[a] * g[b] + g[b] * g[a] == 2 * (1 if a == b else 0) * sp.eye(4)
        assert g[a].H == g[a]
say('PASS G0 Clifford relations, gamma^a hermitian (same matrices as fermi_dirac.py)')

Gam = sp.Matrix.hstack(g[2], g[3])          # 4 x 8: (a, b) -> gamma^3 a + gamma^4 b
assert sp.simplify(Gam * Gam.H - 2 * sp.eye(4)) == sp.zeros(4)
say('PASS G1 Gam Gam^dag = 2 I: |gamma^alpha X_alpha| <= sqrt2 |X| pointwise, operator norm exactly sqrt2')

av = sp.Matrix([1, 2 + I, -3, I])
bv = g[3] * g[2] * av
lhs = (g[2] * av + g[3] * bv).norm()**2
rhs = av.norm()**2 + bv.norm()**2
assert sp.simplify(lhs - 2 * rhs) == 0
say('PASS G2 attained: b = gamma^4 gamma^3 a gives |gamma^3 a + gamma^4 b|^2 = 2 (|a|^2 + |b|^2)')

x, kap, dl, u = sp.symbols('x kappa delta u', positive=True)
h = x / (1 - x)
assert sp.simplify(sp.diff(h, x) - 1 / (1 - x)**2) == 0     # increasing on x < 1
# |x/(1-x)| on [-c, c], 0 < c < 1: max is c/(1-c) (at x = c), since c/(1+c) < c/(1-c)
c = sp.symbols('c', positive=True)
assert sp.simplify(c / (1 - c) - c / (1 + c) - 2 * c**2 / (1 - c**2)) == 0
supf = kap * dl / (1 - kap * dl)
f = 1 / (1 - u * kap)
assert sp.simplify((f - 1).subs(u, dl) - supf) == 0
say('PASS G3 |u2 k (1 - u2 k)^{-1}| <= kappa delta/(1 - kappa delta) on |u2| < delta; sup|f - 1| =', supf)

sol = sp.solve_univariate_inequality(sp.sqrt(2) * x / (1 - x) < 1, x, relational=False, domain=sp.Interval.Ropen(0, 1))
assert sol == sp.Interval.Ropen(0, sp.sqrt(2) - 1), sol
say('PASS G4 sqrt2 kappa delta/(1 - kappa delta) < 1 on [0,1) iff kappa delta in', sol, '(sqrt2 - 1 =', sp.N(sp.sqrt(2) - 1, 12), ')')

sol_u = sp.solve_univariate_inequality(x / (1 - x) < 1, x, relational=False, domain=sp.Interval.Ropen(0, 1))
assert sol_u == sp.Interval.Ropen(0, sp.Rational(1, 2))
say('PASS G5 umbilic (F8: W = (f - 1) x tangential part): kappa delta/(1 - kappa delta) < 1 iff kappa delta in', sol_u,
    '; sharper constant for umbilic Sigma incl. the balls (proposal only)')

mp.mp.dps = 40
random.seed(277)
gn = [mp.matrix([[complex(e) for e in g[i].row(r)] for r in range(4)]) for i in range(4)]
worst = mp.mpf(0)
for trial in range(400):
    k1, k2, th = random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(0, 3.2)
    kappa = max(abs(k1), abs(k2))
    cth, sth = mp.cos(th), mp.sin(th)
    Rm = mp.matrix([[cth, -sth], [sth, cth]])
    kmat = Rm * mp.diag([k1, k2]) * Rm.T
    delta = random.uniform(0, 0.99) / kappa
    uu = random.uniform(-delta, delta)
    M = uu * kmat * mp.inverse(mp.eye(2) - uu * kmat)
    Y = [mp.matrix([complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(4)]) for _ in range(2)]
    X = [M[a, 0] * Y[0] + M[a, 1] * Y[1] for a in range(2)]
    v = gn[2] * X[0] + gn[3] * X[1]
    ratio = mp.norm(v) / (mp.sqrt(mp.norm(Y[0])**2 + mp.norm(Y[1])**2) * kappa * delta / (1 - kappa * delta))
    worst = max(worst, ratio)
assert worst <= mp.sqrt(2) * (1 + mp.mpf(10)**-30)
say('PASS G6 400 random non-umbilic k, spinors: max |gamma^a M_a^b Y_b| / (|Y| kd/(1-kd)) =', mp.nstr(worst, 12), '<= sqrt2')

# teeth
kd = sp.Rational(1, 3)
Mt = sp.diag(kd / (1 - kd), kd / (1 - kd))           # sup attained, umbilic-size coefficient on both directions
Y0, Y1 = av, g[3] * g[2] * av                         # G2 vector
Xv = [Mt[0, 0] * Y0, Mt[1, 1] * Y1]
lhs_t = (g[2] * Xv[0] + g[3] * Xv[1]).norm()**2
rhs_t = (kd / (1 - kd))**2 * (Y0.norm()**2 + Y1.norm()**2)
assert sp.simplify(lhs_t - 2 * rhs_t) == 0 and sp.simplify(lhs_t - rhs_t) != 0
say('CTRL-FIRED T1 the pointwise chain through |grad w| with constant kappa delta/(1 - kappa delta) (no sqrt2) is '
    'exceeded by factor sqrt2 on the G2 vector; the umbilic constant of G5 does not use this chain (it bounds '
    '(f - 1) K_Sigma w by sup|f - 1| ||K_Sigma w||, f depending on u only)')
val = sp.sqrt(2) * sp.Rational(45, 100) / (1 - sp.Rational(45, 100))
assert val > 1
say('CTRL-FIRED T2 r1 threshold: kappa delta = 0.45 < 1/2 but sqrt2 kd/(1 - kd) =', sp.N(val, 8), '> 1')
Gbad = sp.Matrix.hstack(g[2], 2 * g[3])
assert sp.simplify(Gbad * Gbad.H - 2 * sp.eye(4)) != sp.zeros(4)
say('CTRL-FIRED T3 non-unitary gamma^4 breaks Gam Gam^dag = 2 I')
say('ALL PASS')
