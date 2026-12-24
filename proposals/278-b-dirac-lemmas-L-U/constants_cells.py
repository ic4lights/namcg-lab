r"""Proposal 278 r1, constants of Lemmas L and U and the cell sums (run from repo root):
    python proposals/278-b-dirac-lemmas-L-U/constants_cells.py
C1 propagation speed: |gamma.eta| = |eta| (Euclidean Clifford); principal symbol of K_prod + tau chi W is
   gamma.(xi_N, (1 + tau M) xi_T), M = u2 k (1 - u2 k)^{-1}; norm <= |xi|/(1 - kappa delta), attained.
C2 Kato-Rellich and graph comparison: alpha = sqrt2 kd/(1-kd) < 1 iff kd < sqrt2 - 1; b = (1 + C0)/(1 - alpha) bounds
   ||(1-K_prod)w|| <= b ||(1-K_tau)w|| on random finite-dimensional skew models with ||Vw|| <= alpha||K0 w|| + C0||w||.
C3 sphere heat kernel: x sum (2l+1) e^{-l(l+1)x} <= 1 + x  (4 pi t k_t(y,y) <= 1 + t/rho^2 on S^2 of radius rho).
C4 local Schatten constant m_* (formula of the proposal) evaluated; and N_3 <= (1 + vL)^2 m_*^3.
C5 cell sums: sum_{d<=D} (1+d)^p e^{-c d^2} converges as D = delta/sqrt(s) -> inf (no ln s);
   tooth: a power-law relative density (weight 1/(1+d) per ring) grows like ln D = (1/2) ln(1/s) + const.
C6 scaling bookkeeping of Theorem A (sympy): every remainder term is O(s^0) or smaller; tooth: the first-order odd
   insertion would be kappa A s^{-1/2} (the term T-parity removes).
"""
import numpy as np, sympy as sy
from scipy import integrate

ok = True
def check(name, cond, msg=''):
    global ok
    ok = ok and bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' ' + msg if msg else ''))

rng = np.random.default_rng(278)
s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
I2 = np.eye(2)
G = [np.kron(s1, I2), np.kron(s2, I2), np.kron(s3, s1), np.kron(s3, s2)]      # hermitian, {G_a,G_b} = 2 delta
assert all(np.allclose(G[i] @ G[j] + G[j] @ G[i], 2 * (i == j) * np.eye(4)) for i in range(4) for j in range(4))
err = max(abs(np.linalg.norm(sum(e * g for e, g in zip(eta, G)), 2) - np.linalg.norm(eta))
          for eta in rng.normal(size=(2000, 4)))
check('C1 ||gamma.eta|| = |eta| (2000 random eta)', err < 1e-12, 'max err %.1e' % err)
worst = 0
for kd in (0.05, 0.2, np.sqrt(2) - 1 - 1e-6):
    best = 0
    for _ in range(4000):
        A = rng.normal(size=(2, 2)); kk = (A + A.T) / 2; kk *= kd / np.max(np.abs(np.linalg.eigvalsh(kk)))  # |k| delta = kd
        u2 = rng.uniform(-1, 1); tau = rng.uniform(0, 1)
        Mt = np.eye(2) + tau * (u2 * kk) @ np.linalg.inv(np.eye(2) - u2 * kk)
        xi = rng.normal(size=4); eta = np.concatenate([xi[:2], Mt @ xi[2:]])
        best = max(best, np.linalg.norm(eta) / np.linalg.norm(xi) * (1 - kd))
    worst = max(worst, best)
    # attainment: umbilic k = kd*1, u2 = delta, tau = 1, xi tangential
    eta = np.concatenate([[0, 0], np.linalg.inv(np.eye(2) - kd * np.eye(2)) @ np.array([1.0, 0])])
    check('C1 kd=%.4f symbol norm <= |xi|/(1-kd): max ratio*(1-kd) = %.6f; attained = %.6f' % (kd, best, np.linalg.norm(eta) * (1 - kd)),
          best <= 1 + 1e-12 and abs(np.linalg.norm(eta) * (1 - kd) - 1) < 1e-12)

x = sy.Symbol('x', nonnegative=True)
sol = sy.solve(sy.Eq(sy.sqrt(2) * x / (1 - x), 1), x)
check('C2 sqrt2 kd/(1-kd) = 1 at kd = %s' % sol, len(sol) == 1 and sy.simplify(sol[0] - (sy.sqrt(2) - 1)) == 0)
viol = 0
for _ in range(400):
    n = 12
    B0 = rng.normal(size=(n, n)); K0 = (B0 - B0.T) * rng.uniform(0.2, 5)
    B1 = rng.normal(size=(n, n)); V = B1 - B1.T
    U, sv, Vt = np.linalg.svd(K0)
    # relative bound constants of V w.r.t. K0: alpha_eff, C0 with ||Vw|| <= alpha||K0w|| + C0||w||
    alpha = rng.uniform(0.05, 0.9)
    C0 = max(0.0, max(np.linalg.norm(V @ w) - alpha * np.linalg.norm(K0 @ w) for w in rng.normal(size=(300, n))))
    # make C0 a true constant: ||V|| suffices
    C0 = np.linalg.norm(V, 2)
    b = (1 + C0) / (1 - alpha)
    Kt = K0 + V
    for w in rng.normal(size=(50, n)):
        lhs = np.linalg.norm(w - K0 @ w); rhs = b * np.linalg.norm(w - Kt @ w)
        viol += lhs > rhs * (1 + 1e-12)
check('C2 ||(1-K_prod)w|| <= b ||(1-K_tau)w|| with b = (1+C0)/(1-alpha) (400 random skew models)', viol == 0)

xs = np.concatenate([np.logspace(-6, 0, 400), np.linspace(1, 50, 400)])
def lhs(xv):
    l = np.arange(0, int(60 / np.sqrt(xv)) + 60)
    return xv * np.sum((2 * l + 1) * np.exp(-l * (l + 1) * xv))
r = max(lhs(v) - (1 + v) for v in xs)
check('C3 sphere: x sum(2l+1)e^{-l(l+1)x} <= 1 + x on grid', r <= 1e-12, 'max excess %.2e' % r)
r3b = max(lhs(v) - 3 * (1 + v) for v in xs)
check('C3b proved bound (l(l+1) >= l^2, 2l+1 <= 3l, sum l e^{-l^2 x} <= 1/(2x) + (2ex)^{-1/2}): x sum <= 3(1+x)',
      r3b <= 0, 'max excess %.2e' % r3b)
r3 = max(lhs(v) - (1 + v / 3) for v in xs)
check('C3-tooth the sharper 1 + x/3 fails', r3 > 0.1, 'excess %.2f' % r3)

# C4: m_* for one choice of parameters (rescaled units): cell radius 2 (normal disk x geodesic disk), rho_- <= 1/2,
# tangential bound 4 pi t k <= 1 + t (sphere radius >= 1), |D_T| <= 4 pi, c_E <= 1.004, worst a = 1/2.
cE, rN, rT, rho = 1.004, 2.0, 2.0, 0.5
DN, DT = np.pi * rN ** 2, np.pi * rT ** 2
def integrand(t, a):
    tang = 2 * (1 + t) / (4 * np.pi * t)                              # trace over 2 tangential spinor components
    norm = (2 * DN + cE * (2 * t) ** a * 2 * np.pi * rN ** (2 - 2 * a) / (2 - 2 * a)) / (4 * np.pi * t)
    return 0.5 * t * t * np.exp(-(1 - rho) * t) * tang * norm * DT    # e^{-t} e^{rho_- t}
I1 = max(integrate.quad(integrand, 0, 400, args=(a,), limit=400)[0] for a in (0.0, 0.25, 0.5))
I2 = 0.5 * 4 / (16 * np.pi ** 2) * DN * DT                              # flat model, four components
kd, C0, L = 0.2, 0.1, 8.0
v = 1 / (1 - kd); alpha = np.sqrt(2) * kd / (1 - kd); b = (1 + C0) / (1 - alpha)
mstar = ((1 + (v * L) ** 2) ** 3 * b ** 6 * max(I1, I2)) ** (1 / 6)
n3 = (1 + v * L) ** 2 * mstar ** 3
print('    C4 example kd=0.2, C0=0.1, L=8: I1=%.4f I2=%.4f v=%.4f alpha=%.4f b=%.4f m_*=%.4f N_3<=%.2f'
      % (I1, I2, v, alpha, b, mstar, n3))
check('C4 m_* and N_3 finite, uniform over a in [0,1/2]', np.isfinite(mstar) and np.isfinite(n3))
bad = integrate.quad(lambda t: 0.5 * t * t * np.exp(-(1 - 1.5) * t) * (1 + t) / t ** 2, 1, 200)[0]
check('C4-tooth rho_- >= 1 (curvature not small in rescaled units) makes the t-integral diverge', bad > 1e40, '%.2e' % bad)

c = 1 / 64
for p in range(0, 6):
    S2 = sum((1 + d) ** p * np.exp(-c * d * d) for d in range(0, 10 ** 2 + 1))
    S4 = sum((1 + d) ** p * np.exp(-c * d * d) for d in range(0, 10 ** 4 + 1))
    check('C5 p=%d sum (1+d)^p e^{-d^2/64}: D=1e2 %.10g  D=1e4 %.10g (converged)' % (p, S2, S4), abs(S4 - S2) < 1e-9 * S4)
H = [sum(1 / (1 + d) for d in range(0, D + 1)) for D in (10 ** 2, 10 ** 4, 10 ** 6)]
check('C5-tooth power-law weight: sum 1/(1+d) grows by ln(100) per factor 100 in D', abs((H[2] - H[1]) - np.log(100)) < 1e-3
      and abs((H[1] - H[0]) - np.log(100)) < 2e-2, '%s' % ['%.4f' % h for h in H])

s, kap, A, dk = sy.symbols('s kappa A nabla_k', positive=True)
eps = kap * sy.sqrt(s); cells = A / s
terms = {'W_even principal, first order': eps ** 2 * cells,
         'W_even order zero, first order': eps * s * dk * cells,
         'second order, principal x principal': eps ** 2 * cells,
         'second order, principal x order zero': eps * s * dk * cells,
         'second order, order zero x order zero': (s * dk) ** 2 * cells}
for k_, e_ in terms.items():
    e_ = sy.simplify(e_)
    check('C6 %s = %s : O(s^0) or smaller' % (k_, e_), sy.limit(e_ * 1, s, 0) != sy.oo)
odd = sy.simplify(eps * cells)
check('C6-tooth first-order W_odd (removed by T) = %s ~ s^{-1/2}' % odd, sy.limit(odd, s, 0) == sy.oo)
print('ALL PASS' if ok else 'SOME FAIL')
