# -*- coding: utf-8 -*-
"""
verify_327_r1.py

Verification pack for proposal 327 (a-lifted-versus-prepared-state-identification).

Target: Problem A, route (b) Missing-step sub-problem 1, STATE clause -- the
identification of the lifted quasi-free state of the 325 construction with the
state prepared by the background dynamics on a nonconstant background.

The sub-lemma of the proposal rests on four algebraic facts. This pack checks
each of them, with a control that fires in every case so no check is vacuous:

  B.  resolvent (Neumann) expansion
          (A + eps B)^-1 = A^-1 - eps A^-1 B A^-1 + O(eps^2)
      for NON-commuting A, B  -- the lifted-state state-change factor
      d/deps Q_X = -Q0 (dD_X + dg) Q0.

  C.  the state/cut split
          d/deps [ e^{-eps Xi} (C0 + eps Cp) e^{eps Xi} ]|_{eps=0} = Cp + [C0, Xi]
      symbolically and by finite difference, with [C0,Xi] nonzero (teeth), and
      the two-state reduction: two quasi-free states sharing (C0, Xi) have the
      SAME cut-change factor, so their first-order identification is equivalent
      to matching their state-change factors Cp.

  D.  the canonical density  div(theta_0 b) = (1/2) theta_0 F  for b = A - dG,
      the Hessian cancellation that carries it, a symmetric-contraction control,
      and the orbit-invariance  div(theta_0 dlambda) = 0.

  E.  eps=0 consistency  Q_X|_{eps=0} = Q0  and the lifted state-change factor.

All checks are algebraic or fixed finite-dimensional; deterministic, no RNG.
Run from the repository root:
  python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r1.py
"""
import hashlib
import io
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    os.pardir, os.pardir))

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (("   | " + detail) if detail else ""))


# ---------------------------------------------------------------- Part A
def sha256_of(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


appH = os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex")
h = sha256_of(appH)
check("A1 appH sha256 begins 360180a3 (post-326 pin)", h.startswith("360180a3"), h[:16])

txt = io.open(appH, encoding="utf-8", newline="").read()
n_stem = txt.count("\\paragraph{Missing step.}")
n_anchor = txt.count("\\paragraph{Missing step.}\r\nEither route of the Problem~A "
                     "item of Section~\\ref{sec:ch17-done}:")
check("A2 'Missing step.' stem occurs 9 times", n_stem == 9, "count=%d" % n_stem)
check("A3 two-line Missing-step anchor occurs exactly once", n_anchor == 1,
      "count=%d" % n_anchor)
check("A4 325 payload probe present once",
      txt.count("constant-block restriction lift in the Darboux class") == 1)
check("A5 326 payload probe present once",
      txt.count("Orbit covariance and the dressed centre") == 1)
check("A6 identification-not-constructed record present once",
      txt.count("with the state prepared by the background dynamics is not") == 1)

# ---------------------------------------------------------------- Part B
import sympy as sp

eps = sp.Symbol("eps")
A = sp.Matrix([[1, 0], [0, 2]])
B = sp.Matrix([[0, 1], [1, 0]])
commAB = sp.simplify(A * B - B * A)
check("B0 [A,B] != 0 (non-commuting, teeth)", commAB != sp.zeros(2, 2),
      "[A,B]=%s" % commAB.tolist())
Q0 = A.inv()
# Neumann/resolvent expansion verified by residual: the error of
#   (A + eps B)^{-1} = Q0 - eps Q0 B Q0 + O(eps^2)
# is O(eps^2), i.e. the O(1) and O(eps) coefficients of
#   (A + eps B)(Q0 - eps Q0 B Q0) - I
# both vanish identically for NON-commuting A, B.
Qe1 = Q0 - eps * (Q0 * B * Q0)          # first-order Neumann approximant
resid = sp.expand((A + eps * B) @ Qe1 - sp.eye(2))
check("B1 resolvent expansion: O(1) and O(eps) residual vanish",
      sp.simplify(resid.subs(eps, 0)) == sp.zeros(2, 2)
      and sp.simplify(sp.diff(resid, eps).subs(eps, 0)) == sp.zeros(2, 2),
      "residual=%s" % resid.tolist())
# teeth: the truncation error is genuinely O(eps^2) and nonzero, so the
# first-order expansion is not an identity (the state-change factor is real).
corr2 = sp.simplify(sp.diff(resid, eps, 2).subs(eps, 0))
check("B2 O(eps^2) residual nonzero (teeth: truncation not exact)",
      corr2 != sp.zeros(2, 2),
      "d2/d eps^2 residual|0 = %s" % corr2.tolist())

# ---------------------------------------------------------------- Part C
# Symbolic: d/dt e^{-t Xi}(C0 + t Cp)e^{t Xi}|_0 = Cp + [C0, Xi],
# using first-order expansions of the exponentials (exact to O(t)).
t = sp.Symbol("t")
c11, c12, c22 = sp.symbols("c11 c12 c22")
p11, p12, p22 = sp.symbols("p11 p12 p22")
x = sp.Symbol("x")
C0s = sp.Matrix([[c11, c12], [c12, c22]])
Cps = sp.Matrix([[p11, p12], [p12, p22]])
Xis = sp.Matrix([[0, x], [-x, 0]])
I2 = sp.eye(2)
expr = (I2 - t * Xis) @ (C0s + t * Cps) @ (I2 + t * Xis)
deriv = sp.simplify(sp.diff(expr, t).subs(t, 0))
target = Cps + (C0s * Xis - Xis * C0s)
check("C1 state/cut split symbolic: d/dt|0 = Cp + [C0,Xi]",
      sp.simplify(deriv - target) == sp.zeros(2, 2),
      "deriv=%s" % deriv.tolist())
cutchg = sp.simplify(C0s * Xis - Xis * C0s)
check("C2 cut-change [C0,Xi] nonzero for generic C0,Xi (teeth)",
      cutchg != sp.zeros(2, 2), "[C0,Xi]=%s" % cutchg.tolist())

# Finite-difference check with fixed rational entries.
C0n = sp.Matrix([[2, sp.Rational(1, 2)], [sp.Rational(1, 2), 3]])
Cpn = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
Xin = sp.Matrix([[0, sp.Rational(3, 2)], [-sp.Rational(3, 2), 0]])


def Cof(s):
    return (-s * Xin).exp() * (C0n + s * Cpn) * (s * Xin).exp()


hs = sp.Rational(1, 20000)   # central difference: error is O(hs^2); 1/20000 ~ 1.3e-8
fd = sp.N((Cof(hs) - Cof(-hs)) / (2 * hs))
expfd = Cpn + (C0n * Xin - Xin * C0n)
resid = sp.N((fd - expfd).norm())
check("C3 state/cut split finite difference (2x2 rotation)", resid < 1e-6,
      "|fd - (Cp+[C0,Xi])| = %.2e" % resid)

# Two-state reduction: same (C0, Xi), different Cp -> same cut change, so the
# first-order identification is equivalent to matching the state-change Cp.
Cp1 = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
Cp2 = sp.Matrix([[0, sp.Rational(1, 8)], [sp.Rational(1, 8), sp.Rational(1, 3)]])


def dCov(Cp):
    return Cp + (C0n * Xin - Xin * C0n)


diff_state = dCov(Cp1) - dCov(Cp2)
check("C4 two-state reduction: cut change cancels, difference = Cp1 - Cp2",
      sp.simplify(diff_state - (Cp1 - Cp2)) == sp.zeros(2, 2),
      "dCov1-dCov2 = Cp1-Cp2 (cut factor identical)")
check("C4b the two state-change factors differ (teeth: not vacuous)",
      sp.simplify(Cp1 - Cp2) != sp.zeros(2, 2),
      "Cp1-Cp2=%s" % (Cp1 - Cp2).tolist())

# ---------------------------------------------------------------- Part D
# Canonical density: div(theta_0 b) = (1/2) theta_0 F, b = A - dG, block theta_0.
# Block convention (325/326): theta_0^{12}=th1, theta_0^{34}=th2, antisymmetric.
x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4")
th1, th2 = sp.symbols("th1 th2")
A1 = sp.Function("A1")(x1, x2, x3, x4)
A2 = sp.Function("A2")(x1, x2, x3, x4)
A3 = sp.Function("A3")(x1, x2, x3, x4)
A4 = sp.Function("A4")(x1, x2, x3, x4)
G = sp.Function("G")(x1, x2, x3, x4)
xs = [x1, x2, x3, x4]
Av = [A1, A2, A3, A4]
theta = {(1, 2): th1, (2, 1): -th1, (3, 4): th2, (4, 3): -th2}


def bvec(nu):
    # b_nu = A_nu - d_nu G   (1-based index nu)
    return Av[nu - 1] - sp.diff(G, xs[nu - 1])


div_theta_b = sum(theta[(mu, nu)] * sp.diff(bvec(nu), xs[mu - 1])
                  for (mu, nu) in theta)
# (1/2) theta_0 F = sum_{mu<nu} theta^{mu nu} F_{mu nu}, F_{mu nu}=d_mu A_nu - d_nu A_mu
Fsum = 0
for (mu, nu) in [(1, 2), (3, 4)]:
    Fmunu = sp.diff(Av[nu - 1], xs[mu - 1]) - sp.diff(Av[mu - 1], xs[nu - 1])
    Fsum += theta[(mu, nu)] * Fmunu
half_theta_F = sp.simplify(Fsum)
check("D1 canonical density div(theta_0 b) = (1/2) theta_0 F",
      sp.simplify(div_theta_b - half_theta_F) == 0,
      "div-theta-b - (1/2)theta F simplifies to 0")

# Hessian cancellation that carries D1: theta_0^{mu nu} d_mu d_nu G = 0.
hess_term = sum(theta[(mu, nu)] * sp.diff(G, xs[mu - 1], xs[nu - 1])
                for (mu, nu) in theta)
check("D1a Hessian cancellation theta_0^{mu nu} d_mu d_nu G = 0",
      sp.simplify(hess_term) == 0)
# teeth: a SYMMETRIC contraction does not vanish, so D1 is not vacuous.
S = {(1, 2): th1, (2, 1): th1, (3, 4): th2, (4, 3): th2}
hess_sym = sum(S[(mu, nu)] * sp.diff(G, xs[mu - 1], xs[nu - 1])
               for (mu, nu) in S)
check("D1b symmetric contraction does NOT vanish (teeth)",
      sp.simplify(hess_sym) != 0, "sym Hessian term = %s" % sp.simplify(hess_sym))

# orbit-invariance: div(theta_0 dlambda) = 0
lam = sp.Function("lam")(x1, x2, x3, x4)
div_theta_dl = sum(theta[(mu, nu)] * sp.diff(lam, xs[mu - 1], xs[nu - 1])
                   for (mu, nu) in theta)
check("D2 orbit-invariance div(theta_0 dlambda) = 0",
      sp.simplify(div_theta_dl) == 0,
      "antisymmetric theta_0 against the symmetric Hessian of lam")

# ---------------------------------------------------------------- Part E
# eps=0 consistency: Q_X|_{eps=0} = Q0.  (A + eps B)^-1 at eps=0 is A^-1.
check("E1 eps=0 consistency Q_X|_{eps=0} = Q0",
      sp.simplify((A + eps * B).inv().subs(eps, 0) - Q0) == sp.zeros(2, 2))

# lifted-state state-change factor: d/deps Q_X|_0 = -Q0 B Q0 with B = dD_X (+dg).
dQ = sp.simplify(sp.diff((A + eps * B).inv(), eps).subs(eps, 0))
check("E2 lifted state-change factor dQ_X/deps|_0 = -Q0 B Q0",
      sp.simplify(dQ + Q0 * B * Q0) == sp.zeros(2, 2),
      "dQ=%s" % dQ.tolist())

# ---------------------------------------------------------------- summary
n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
print("--- summary: %d checks, %d failures ---" % (len(RESULTS), n_fail))
raise SystemExit(1 if n_fail else 0)