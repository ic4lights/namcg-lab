#!/usr/bin/env python3
"""
verify_339_r1.py  --  Proposal 339, round 1.

Target: the SECOND-ORDER (O(eps^2)) slice height of the Darboux-class
Presentation-A algebra lift (Problem A, route (b), sub-problem 1; frontier edge
A.beyond-first-order-algebra-all-orders, the "orders beyond the first" clause of
the Missing step, appH L10137).

Corpus anchor (appH L3568-3571, integrated 325 payload; 325 proposal-r1 L229-247):
    the slice is the zero set of the dressed slice coordinate
        sigma^2 = y^2 + eps*g(y),      g := (theta_0 b)_2,
    a graph over Pi = {y^2 = 0} of FIRST-ORDER height  -eps*g|_Pi,  well defined
    by the implicit function theorem since  d sigma^2 / d y^2 = 1 + O(eps) != 0
    at eps = 0.  The corpus leaves the O(eps^2) coefficient unspecified.

Result derived here (implicit function theorem, second order):
    H(y_par; eps) = -eps*g|_Pi + eps^2*( g * partial_2 g )|_Pi + O(eps^3),
    i.e.  H_1 = -g|_Pi ,   H_2 = + g * partial_2 g |_Pi   (H = eps H_1 + eps^2 H_2).

Checks (each with a positive control that MUST fire):
  S.  symbolic (sympy): series y^2 = eps H_1 + eps^2 H_2 substituted into
      sigma^2 = 0 fixes H_1 = -g|_0 and H_2 = g g_{y2}|_0, for three independent g
      (one even in y2 with H2 == 0, two with H2 != 0); for the latter the
      sign-flipped H2 is shown NOT to satisfy the O(eps^2) coefficient equation.
  A.  analytic: linear profile g = a + b y2 solved in closed form; first-order
      residual ratio ~4 (O(eps^2)) and second-order residual ratio ~8 (O(eps^3))
      as eps is halved; the second-order residual leading coefficient is a b^2.
  N.  numerical: general odd-in-y2 profile, exact root by Newton;
      first-order residual ratio ~4, second-order residual ratio ~8.
  C.  controls: (i) first-order-only predictor leaves an O(eps^2) residual (fires);
      (ii) sign-flipped H2 fails at O(eps^2); (iii) even-in-y2 profile gives H2 = 0,
      reproducing the 325 D1 observed eps^3 scaling (residual ratio ~8).

Run:  python -I verify_339_r1.py
Expected invariant tail:  "ALL CHECKS PASS"  and  "EXIT 0".
"""

import sys
import numpy as np
import sympy as sp

FAILS = []


def check(name, cond, detail=""):
    tag = "PASS" if cond else "FAIL"
    print(f"[{tag}] {name}" + (f"  ({detail})" if detail else ""))
    if not cond:
        FAILS.append(name)


# ---------------------------------------------------------------------------
# Part S -- symbolic verification (sympy), three independent profiles
# ---------------------------------------------------------------------------
def symbolic_slice_second_order():
    y1, y2, eps = sp.symbols("y1 y2 eps", real=True)
    H1, H2 = sp.symbols("H1 H2")
    profiles = {
        # even in y2 -> H2 identically 0 (the 325 D1 situation)
        "g_gauss": sp.exp(-(y1**2 + y2**2) / 2),
        # H2 != 0
        "g_poly": y1 + sp.Rational(3, 10) * y2 + sp.Rational(1, 5) * y2**2,
        # H2 != 0
        "g_shift": sp.exp(-((y1 - sp.Rational(3, 10)) ** 2 + (y2 - sp.Rational(1, 5)) ** 2) / 2),
    }
    for gname, g in profiles.items():
        # slice equation  sigma^2 = y^2 + eps*g(y1,y2) = 0,  y^2 = H = eps H1 + eps^2 H2.
        H = eps * H1 + eps**2 * H2
        gH = sp.series(g.subs(y2, H), eps, 0, 3).removeO()  # g expanded to O(eps^2)
        eq = sp.expand(H + eps * gH)                        # = 0
        poly = sp.Poly(eq, eps)
        c1 = poly.coeff_monomial(eps**1)   # O(eps):   H1 + g|_0 = 0
        c2 = poly.coeff_monomial(eps**2)   # O(eps^2): H2 + H1 g_{y2}|_0 = 0
        H1_sol = sp.solve(sp.Eq(c1, 0), H1)[0]
        H2_sol = sp.solve(sp.Eq(c2.subs(H1, H1_sol), 0), H2)[0]
        exp_H1 = -g.subs(y2, 0)
        exp_H2 = sp.simplify((g * sp.diff(g, y2)).subs(y2, 0))
        check(f"S/{gname}: H1 = -g|_Pi",
              sp.simplify(H1_sol - exp_H1) == 0, f"H1={sp.simplify(H1_sol)}")
        check(f"S/{gname}: H2 = g*g_y2|_Pi",
              sp.simplify(H2_sol - exp_H2) == 0, f"H2={sp.simplify(H2_sol)}")
        # positive control: sign-flipped H2 must NOT solve the O(eps^2) equation,
        # whenever H2 is not identically zero (otherwise the control is vacuous).
        if sp.simplify(exp_H2) != 0:
            c2_wrong = sp.simplify(c2.subs({H1: H1_sol, H2: -exp_H2}))
            check(f"S/{gname}: control sign-flipped H2 violates O(eps^2) eq",
                  c2_wrong != 0, f"c2_wrong={c2_wrong}")
        else:
            check(f"S/{gname}: H2 identically 0 (even profile; control vacuous)",
                  sp.simplify(exp_H2) == 0)


# ---------------------------------------------------------------------------
# Part A -- analytic linear profile, closed-form root, ratio tests
# ---------------------------------------------------------------------------
def analytic_linear():
    # g(y2) = a + b y2 (y1 fixed); slice y2 = -eps g  =>  y2(1 + eps b) = -eps a
    # exact:  y2* = -eps a / (1 + eps b) = -eps a + eps^2 a b - eps^3 a b^2 + ...
    # formula:  H1 = -g|_0 = -a ;  H2 = g g_y2 |_0 = a b.
    a, b = 0.7, -0.4
    eps_a, eps_b = 0.08, 0.04
    e = lambda s: -s * a / (1 + s * b)
    r1 = lambda s: abs(e(s) - (-s * a))            # first-order residual
    r2 = lambda s: abs(e(s) - (-s * a + s**2 * a * b))  # second-order residual
    check("A: 1st-order residual ratio ~4 (O(eps^2))",
          3.5 < r1(eps_a) / r1(eps_b) < 4.5, f"ratio={r1(eps_a)/r1(eps_b):.4f}")
    check("A: 2nd-order residual ratio ~8 (O(eps^3))",
          7.0 < r2(eps_a) / r2(eps_b) < 9.0, f"ratio={r2(eps_a)/r2(eps_b):.4f}")
    # EXACT closed form of the second-order residual:
    #   exact - pred2 = -eps^3 a b^2 / (1 + eps b)   (so residual/eps^3 -> |a b^2|
    #   only as eps -> 0; at finite eps the factor 1/(1+eps b) is present).
    resid_exact = lambda s_: (e(s_) - (-s_ * a + s_**2 * a * b)) + s_**3 * a * b**2 / (1 + s_ * b)
    check("A: 2nd-order residual = -eps^3 a b^2/(1+eps b) EXACTLY",
          all(abs(resid_exact(s_)) < 1e-15 for s_ in [0.08, 0.04, 0.02, 0.01, 0.005]),
          f"max|resid-closedform|={max(abs(resid_exact(s_)) for s_ in [0.08,0.04,0.02,0.01,0.005]):.2e}")
    check("A: 2nd-order residual/eps^3 -> |a b^2| as eps -> 0",
          abs(r2(0.001) / 0.001**3 - abs(a * b**2)) < 1e-4,
          f"r2/eps^3(0.001)={r2(0.001)/0.001**3:.6f}, |a b^2|={abs(a*b**2):.6f}")
    # positive control: the wrong (sign-flipped) H2 = -a b leaves an O(eps^2) residual
    r2w = lambda s: abs(e(s) - (-s * a - s**2 * a * b))
    check("A: control sign-flipped H2 leaves O(eps^2) residual (ratio ~4)",
          3.5 < r2w(eps_a) / r2w(eps_b) < 4.5, f"ratio={r2w(eps_a)/r2w(eps_b):.4f}")


# ---------------------------------------------------------------------------
# Part N -- numerical general profile, Newton root, residual ratios
# ---------------------------------------------------------------------------
def _g(y1, y2):
    # general, bounded, NOT even in y2: partial_2 g != 0 at y2 = 0
    return np.exp(-(((y1 - 0.3) ** 2) + ((y2 - 0.2) ** 2)) / 2.0)


def _dg_dy2(y1, y2):
    return -(y2 - 0.2) * _g(y1, y2)


def newton_root(y1, eps, y2_guess, iters=80):
    y2 = y2_guess
    for _ in range(iters):
        f = y2 + eps * _g(y1, y2)
        fp = 1.0 + eps * _dg_dy2(y1, y2)
        step = f / fp
        y2 -= step
        if abs(step) < 1e-15:
            break
    return y2


def numerical_general():
    eps_list = [0.16, 0.08, 0.04, 0.02, 0.01]
    y1_samples = np.array([-0.4, 0.0, 0.3, 0.9, 1.7])
    r1_ratios, r2_ratios = [], []
    prev_r1 = prev_r2 = None
    for eps in eps_list:
        r1_max = r2_max = 0.0
        for y1 in y1_samples:
            g0 = _g(y1, 0.0)
            dg0 = _dg_dy2(y1, 0.0)
            H1 = -g0                 # first-order height coefficient
            H2 = g0 * dg0            # second-order height coefficient (the result)
            exact = newton_root(y1, eps, -eps * g0)
            pred1 = eps * H1
            pred2 = eps * H1 + eps**2 * H2
            r1_max = max(r1_max, abs(exact - pred1))
            r2_max = max(r2_max, abs(exact - pred2))
        if prev_r1 is not None:
            r1_ratios.append(prev_r1 / r1_max)
            r2_ratios.append(prev_r2 / r2_max)
        prev_r1, prev_r2 = r1_max, r2_max
        check(f"N/eps={eps}: 2nd-order residual bounded by C eps^3",
              r2_max <= 1e-13 or (r2_max / eps**3) < 5.0,
              f"r2/eps^3={r2_max/eps**3:.4f}")
    check("N: 1st-order residual ratios ~4 (O(eps^2))",
          all(3.3 < r < 4.7 for r in r1_ratios),
          f"ratios={[f'{r:.2f}' for r in r1_ratios]}")
    check("N: 2nd-order residual ratios ~8 (O(eps^3))",
          all(6.5 < r < 9.5 for r in r2_ratios),
          f"ratios={[f'{r:.2f}' for r in r2_ratios]}")


# ---------------------------------------------------------------------------
# Part C -- controls
# ---------------------------------------------------------------------------
def controls():
    y1 = 0.3
    g0 = _g(y1, 0.0)
    dg0 = _dg_dy2(y1, 0.0)
    eps = 0.05
    exact = newton_root(y1, eps, -eps * g0)

    # (i) first-order-only predictor MUST leave an O(eps^2) residual (fires)
    pred1 = eps * (-g0)
    check("C(i): first-order-only predictor fires (nonzero O(eps^2) residual)",
          abs(exact - pred1) > 1e-4,
          f"|res|={abs(exact-pred1):.3e} ~ eps^2 |g g_y2|={eps**2*abs(g0*dg0):.3e}")

    # (ii) sign-flipped H2 must fail at O(eps^2) (the control has teeth)
    pred2_wrong = eps * (-g0) + eps**2 * (-g0 * dg0)
    check("C(ii): sign-flipped H2 fails (residual ~ 2 eps^2 |g g_y2|)",
          abs(exact - pred2_wrong) > 5e-4,
          f"|res_wrong|={abs(exact-pred2_wrong):.3e}")

    # (iii) even-in-y2 profile => H2 = 0, reproducing the 325 D1 eps^3 scaling
    def g_even(y1v, y2v):
        return np.exp(-(((y1v - 0.3) ** 2) + (y2v**2)) / 2.0) * (1 + 0.3 * y1v)

    def dg_even_dy2(y1v, y2v):
        return -y2v * g_even(y1v, y2v)

    y1e = 0.5
    g0e = g_even(y1e, 0.0)
    dg0e = dg_even_dy2(y1e, 0.0)
    check("C(iii): even-in-y2 profile gives H2 = 0 (325 D1 eps^3 scaling)",
          abs(g0e * dg0e) < 1e-14 and abs(dg0e) < 1e-14,
          f"H2_even={g0e*dg0e:.3e}, dg/dy2|_0={dg0e:.3e}")

    def newton_even(y1v, eps_, y2g, iters=80):
        y2 = y2g
        for _ in range(iters):
            f = y2 + eps_ * g_even(y1v, y2)
            fp = 1.0 + eps_ * dg_even_dy2(y1v, y2)
            s = f / fp
            y2 -= s
            if abs(s) < 1e-15:
                break
        return y2

    eps_pairs = [(0.08, 0.04), (0.04, 0.02)]
    ratios = []
    for ea, eb in eps_pairs:
        ra = abs(newton_even(y1e, ea, -ea * g_even(y1e, 0)) - ea * (-g_even(y1e, 0)))
        rb = abs(newton_even(y1e, eb, -eb * g_even(y1e, 0)) - eb * (-g_even(y1e, 0)))
        ratios.append(ra / rb)
    check("C(iii-b): even-profile residual ratio ~8 (O(eps^3), H2=0)",
          all(6.5 < r < 9.5 for r in ratios),
          f"ratios={[f'{r:.2f}' for r in ratios]}")


def main():
    print("=" * 72)
    print("Proposal 339 r1 -- second-order slice height of the Darboux-class lift")
    print("H = -eps*g|_Pi + eps^2*(g partial_2 g)|_Pi + O(eps^3),  g = (theta_0 b)_2")
    print("=" * 72)
    symbolic_slice_second_order()
    analytic_linear()
    numerical_general()
    controls()
    print("-" * 72)
    if FAILS:
        print(f"CHECKS FAILED: {len(FAILS)}: {FAILS}")
        print("EXIT 1")
        sys.exit(1)
    print("ALL CHECKS PASS")
    print("EXIT 0")


if __name__ == "__main__":
    main()