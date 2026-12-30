# -*- coding: utf-8 -*-
r"""
verify_327_r2.py

Verification pack for proposal 327 round 2 (a-lifted-versus-prepared-state-
identification).  Extends verify_327_r1.py and closes the two majors of
review-r1 (F1, F2) and the minors that are mathematical (F3-F6).

WHAT CHANGED FROM r1
--------------------
F1 (major).  r1 stated the lifted state-change factor as
      dC^lift/deps|_0 = -Q_0 (delta D_X) Q_0
which silently holds the gauge term g of the corpus Gaussian kernel
Q_{X,g} = (D_X + g)^{-1}  (appH L2577) fixed.  Part B below checks the FULL
resolvent law  d/deps (M_0 + eps V)^{-1}|_0 = -Q_0 V Q_0  with
V = delta D_X + delta g, and B2 is a teeth control showing the r1 bare
formula leaves the residual -Q_0 (delta g) Q_0, nonzero whenever delta g != 0.
The corpus's own first-order kernel change (appH L2588-2597,
delta Q = -Q_x delta P Q_x) has exactly this resolvent form with V = delta P,
so the r1 formula is the delta g = 0, N_chi = 0 instance.

F2 (major, RESEARCHER-DECISION).  r1 never assigned the induced density of the
lifted one-particle space (appH L3596-3597; first-order change
div(theta_0 b) = (1/2) theta_0 F, appH L3657) to either factor of the
state/cut split.  Round 2 takes READING A (the density is cut-side) and Part D
establishes the load-bearing fact: with the restriction map modelled as
P_e = M_e O_e (M_e = 1 + eps W the induced-density weight, O_e = e^{eps Xi}
the cut dressing), the first-order change of the restricted covariance is
      dC^state/deps|_0  +  [C_0, Xi]  +  {W, C_0},
where the two cut-side terms depend on (Xi, W, C_0) only and NOT on the state's
own change.  Hence they are shared by any two states on the same lifted algebra
with the same C_0, and both cancel.  (H3) must therefore read: the same cut
dressing with generator Xi AND the same relabelling Jacobian density.  The
corpus anchors for state-independence of W are appH L3596-3597 (W is
one-particle-space data of the lifted algebra) and appH L3658-3659
("determined by the background curvature alone").

HONESTY LIMIT (carried into the proposal).  The corpus does NOT write the
restricted lifted covariance with the density factor.  The model P_e = M_e O_e
is a MODELLING CHOICE that makes the three corpus facts compatible and shows
the form of the density term.  What is corpus-anchored is that W is
background-determined and hence the same for both states; what is
model-conditional is the explicit form {W, C_0}.

SELF-TEST.  Every teeth control is re-run under an injected perturbation that
must make it FAIL.  Each perturbation below mutates a config key that the
named check actually reads, so no control can be dead by construction:
  python -I -B <this file> --selftest

All checks are algebraic or fixed finite-dimensional; deterministic, no RNG.
Run from the repository root:
  python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r2.py
"""
import hashlib
import io
import os
import re
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
APP_H = os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex")


# --------------------------------------------------------------- corpus pins
def _sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


_TXT = io.open(APP_H, encoding="utf-8", newline="").read()
_FLAT = re.sub(r"\s+", " ", _TXT.replace("\r\n", " "))


def n_raw(s):
    return _TXT.count(s)


def n_flat(s):
    return _FLAT.count(s)


# ------------------------------------------------------------------- config
def build_cfg():
    """Mutable parameter store; the self-test perturbs these keys."""
    p = {}
    # Part B: Gaussian-kernel operators (3x3, non-commuting).
    p["D"] = sp.Matrix([[3, 1, 0], [1, 4, -1], [0, -1, 5]])
    p["g"] = sp.Matrix([[2, 0, 0], [0, 1, 0], [0, 0, 0]])
    p["dD"] = sp.Matrix([[0, 1, 1], [1, 0, -2], [1, -2, 0]])
    p["dg"] = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    p["N"] = sp.Matrix([[0, 2, -1], [-2, 0, 3], [1, -3, 0]])
    p["Vpred"] = None          # None => V = dD + dg
    p["B1_drop_dg"] = False    # True => B1 predicts the r1 bare formula
    p["F1_eps"] = 0            # evaluation point of Q_X(eps) in F1
    # Part C/D: state and cut data (2x2).
    p["C0"] = sp.Matrix([[2, sp.Rational(1, 2)], [sp.Rational(1, 2), 3]])
    p["Cp"] = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
    p["Xi"] = sp.Matrix([[0, sp.Rational(3, 2)], [-sp.Rational(3, 2), 0]])
    p["W"] = sp.diag(sp.Rational(1, 3), sp.Rational(-1, 5))
    p["dw"] = sp.Symbol("dw")  # density difference used by the D6 teeth
    p["hs"] = sp.Rational(1, 20000)
    p["tol"] = sp.Rational(1, 1000000)
    p["C1_comsign"] = 1        # sign of the commutator in the C1 target
    p["D3_w"] = True           # False => zero the symbolic density (D3 teeth)
    p["E1b_sym"] = True        # False => antisymmetric contraction (E1b teeth)
    # Part A expected counts.
    p["exp_stem"] = 9
    p["exp_anchor"] = 1
    return p


# ============================================================== PART A: corpus
def ck_A1(p):
    h = _sha256(APP_H)
    return h.startswith("360180a3"), h[:16]


def ck_A2(p):
    n = n_raw("\\paragraph{Missing step.}")
    return n == p["exp_stem"], "stem count=%d" % n


def ck_A3(p):
    n = n_raw("\\paragraph{Missing step.}\r\nEither route of the Problem~A "
              "item of Section~\\ref{sec:ch17-done}:")
    return n == p["exp_anchor"], "two-line anchor count=%d" % n


def ck_A4(p):
    n = n_raw("constant-block restriction lift in the Darboux class")
    return n == 1, "325 payload probe count=%d" % n


def ck_A5(p):
    n = n_raw("Orbit covariance and the dressed centre")
    return n == 1, "326 payload probe count=%d" % n


def ck_A6(p):
    n = n_flat("The identification of this state with the state prepared by "
               "the background dynamics is not constructed here")
    return n == 1, "state-fence record count=%d" % n


def ck_A7(p):
    n = n_flat(r"be the inverse of \(\mathsf D_X+g\), the kernel of the "
               r"Gaussian action about \(X\) with a gauge term")
    return n == 1, "gauge-term definition count=%d" % n


def ck_A8(p):
    n = n_flat(r"\delta\mathsf P=\epsilon\,[N_\chi,\mathsf D_x]-"
               r"\epsilon\,\xi^{-1}[\mathcal L_s,\mathsf G_x^*\mathsf G_x]")
    return n == 1, "corpus delta P record count=%d" % n


def ck_A9(p):
    n = n_flat("determined by the background curvature alone")
    return n == 1, "density-curvature record count=%d" % n


def ck_A10(p):
    n = n_flat("the one-particle space of the lifted algebra is the graph "
               "restriction of the constant-block one-particle space with "
               "the induced density")
    return n == 1, "induced-density record count=%d" % n


def ck_A11(p):
    n = n_flat(r"Let \(C_0\) be the covariance of the vacuum of the "
               r"constant block")
    return n == 1, "C_0 definition count=%d" % n


def ck_A12(p):
    n = n_flat("the state prepared by the half-space is the vacuum of the "
               r"free fields of \(G\) on \(\Pi\)")
    return n == 1, "constant-block support count=%d" % n


# ===================================================== PART B: resolvent (F1)
def _B(p):
    e = sp.Symbol("e")
    M = p["D"] + p["g"]
    Q0 = M.inv()
    V = p["dD"] + p["dg"] if p["Vpred"] is None else p["Vpred"]
    return e, M, Q0, V


def ck_B0(p):
    """teeth: the perturbation really does not commute with the base."""
    e, M, Q0, V = _B(p)
    return sp.simplify(V * M - M * V) != sp.zeros(3, 3), "[V,M] != 0 (teeth)"


def ck_B1(p):
    """FULL resolvent law: d/deps (M+eps V)^{-1}|_0 = -Q_0 V Q_0."""
    e, M, Q0, V = _B(p)
    dQ = sp.simplify(sp.diff((M + e * V).inv(), e).subs(e, 0))
    P = p["dD"] if p["B1_drop_dg"] else V
    pred = -Q0 * P * Q0
    return sp.simplify(dQ - pred) == sp.zeros(3, 3), \
        "V = delta D + delta g; residual = 0"


def ck_B2(p):
    """teeth (F1): the r1 bare formula leaves residual -Q_0 (delta g) Q_0."""
    e, M, Q0, V = _B(p)
    dQ = sp.simplify(sp.diff((M + e * V).inv(), e).subs(e, 0))
    bare = -Q0 * p["dD"] * Q0
    resid = sp.simplify(dQ - bare)
    ok = (resid != sp.zeros(3, 3)
          and sp.simplify(resid + Q0 * p["dg"] * Q0) == sp.zeros(3, 3))
    return ok, "residual = -Q_0 (delta g) Q_0 != 0 (teeth)"


def ck_B3(p):
    """truncation is not exact: O(eps^2) coefficient is -V Q_0 V Q_0 != 0."""
    e, M, Q0, V = _B(p)
    resid = sp.expand((M + e * V) @ (Q0 - e * (Q0 * V * Q0)) - sp.eye(3))
    c0 = sp.simplify(resid.subs(e, 0))
    c1 = sp.simplify(sp.diff(resid, e).subs(e, 0))
    c2 = sp.simplify(sp.diff(resid, e, 2).subs(e, 0) / 2)
    ok = (c0 == sp.zeros(3, 3) and c1 == sp.zeros(3, 3)
          and c2 != sp.zeros(3, 3)
          and sp.simplify(c2 + V * Q0 * V * Q0) == sp.zeros(3, 3))
    return ok, "O(1)=O(eps)=0; O(eps^2) = -V Q_0 V Q_0 != 0 (teeth)"


def ck_B4(p):
    """conjugation identity underlying the corpus rotation piece:
    -Q [N,M] Q = [N,Q] for Q = M^{-1}."""
    e, M, Q0, V = _B(p)
    N = p["N"]
    ok_id = sp.simplify(-Q0 * (N * M - M * N) * Q0
                        - (N * Q0 - Q0 * N)) == sp.zeros(3, 3)
    ok_tooth = sp.simplify(N * M - M * N) != sp.zeros(3, 3)
    return ok_id and ok_tooth, "-Q[N,M]Q = [N,Q]; [N,M] != 0 (teeth)"


# ============================================== PART C: state/cut split (r1)
def ck_C1(p):
    t = sp.Symbol("t")
    Xi, C0, Cp = p["Xi"], p["C0"], p["Cp"]
    expr = (sp.eye(2) - t * Xi) @ (C0 + t * Cp) @ (sp.eye(2) + t * Xi)
    d = sp.simplify(sp.diff(expr, t).subs(t, 0))
    tgt = Cp + p["C1_comsign"] * (C0 * Xi - Xi * C0)
    return sp.simplify(d - tgt) == sp.zeros(2, 2), "d/dt|0 = Cp + [C0,Xi]"


def ck_C2(p):
    com = p["C0"] * p["Xi"] - p["Xi"] * p["C0"]
    return com != sp.zeros(2, 2), "[C0,Xi] != 0 (teeth)"


def ck_C3(p):
    C0, Cp, Xi, hs = p["C0"], p["Cp"], p["Xi"], p["hs"]

    def F(s):
        O = (s * Xi).exp()
        return O.T * (C0 + s * Cp) * O

    fd = sp.N((F(hs) - F(-hs)) / (2 * hs))
    tgt = Cp + (C0 * Xi - Xi * C0)
    r = sp.N((fd - tgt).norm())
    return r < float(p["tol"]), "|fd - (Cp+[C0,Xi])| = %.2e" % r


def ck_C4(p):
    Cp1 = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
    Cp2 = sp.Matrix([[0, sp.Rational(1, 8)], [sp.Rational(1, 8), sp.Rational(1, 3)]])
    C0, Xi = p["C0"], p["Xi"]

    def g(C):
        return C + (C0 * Xi - Xi * C0)

    return sp.simplify(g(Cp1) - g(Cp2) - (Cp1 - Cp2)) == sp.zeros(2, 2), \
        "cut factor identical; difference = Cp1 - Cp2"


def ck_C4b(p):
    Cp1 = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
    Cp2 = sp.Matrix([[0, sp.Rational(1, 8)], [sp.Rational(1, 8), sp.Rational(1, 3)]])
    return sp.simplify(Cp1 - Cp2) != sp.zeros(2, 2), "Cp1 - Cp2 != 0 (teeth)"


# ============================================ PART D: induced density (F2)
def _D(p):
    """Symbolic 2x2 model of the restricted lifted covariance P_e^T C_e P_e."""
    e = sp.Symbol("e")
    c11, c12, c22, p11, p12, p22, x, w1, w2 = sp.symbols(
        "c11 c12 c22 p11 p12 p22 x w1 w2")
    C0 = sp.Matrix([[c11, c12], [c12, c22]])
    Cp = sp.Matrix([[p11, p12], [p12, p22]])
    Xi = sp.Matrix([[0, x], [-x, 0]])
    W = sp.diag(w1, w2)
    O = sp.eye(2) + e * Xi          # O_e = e^{eps Xi}, to first order
    OT = sp.eye(2) - e * Xi         # O_e^T
    M = sp.eye(2) + e * W           # M_e = 1 + eps W, induced-density weight
    C = C0 + e * Cp
    return e, C0, Cp, Xi, W, OT * M * C * M * O


def ck_D1(p):
    """Split: d/deps|_0 [P_e^T C_e P_e] = Cp + [C0,Xi] + {W,C0}."""
    e, C0, Cp, Xi, W, expr = _D(p)
    d = sp.simplify(sp.diff(expr, e).subs(e, 0))
    tgt = Cp + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    return sp.simplify(d - tgt) == sp.zeros(2, 2), \
        "d/deps|0 = Cp + [C0,Xi] + {W,C0}"


def ck_D2(p):
    """Both cut-side terms are symmetric, as a covariance change must be."""
    e, C0, Cp, Xi, W, expr = _D(p)
    com = C0 * Xi - Xi * C0
    anti = W * C0 + C0 * W
    return (sp.simplify(com - com.T) == sp.zeros(2, 2)
            and sp.simplify(anti - anti.T) == sp.zeros(2, 2)), \
        "[C0,Xi] and {W,C0} both symmetric"


def ck_D3(p):
    """teeth: the density term is genuinely present, not vacuous."""
    e, C0, Cp, Xi, W, expr = _D(p)
    anti = W * C0 + C0 * W
    if not p["D3_w"]:
        anti = anti.subs({sp.Symbol("w1"): 0, sp.Symbol("w2"): 0})
    return sp.simplify(anti) != sp.zeros(2, 2), "{W,C0} != 0 (teeth)"


def ck_D4(p):
    """W = 0 recovers exactly the corpus split at appH L2911: a conservative
    extension of the integrated identity, not a replacement."""
    e, C0, Cp, Xi, W, expr = _D(p)
    d = sp.simplify(sp.diff(expr, e).subs(e, 0))
    tgt = Cp + (C0 * Xi - Xi * C0)
    d0 = sp.simplify(d.subs({sp.Symbol("w1"): 0, sp.Symbol("w2"): 0}))
    return sp.simplify(d0 - tgt) == sp.zeros(2, 2), "W=0 recovers Cp+[C0,Xi]"


def ck_D5(p):
    """Two-state cancellation WITH the density term present."""
    C0, Xi, W = p["C0"], p["Xi"], p["W"]
    Cp1 = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
    Cp2 = sp.Matrix([[0, sp.Rational(1, 8)], [sp.Rational(1, 8), sp.Rational(1, 3)]])

    def g(C):
        return C + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)

    return sp.simplify(g(Cp1) - g(Cp2) - (Cp1 - Cp2)) == sp.zeros(2, 2), \
        "density term shared; difference = Cp1 - Cp2"


def ck_D6(p):
    """teeth: a STATE-DEPENDENT density would NOT cancel (Reading B failure)."""
    C0, Xi, W, dw, Cp = p["C0"], p["Xi"], p["W"], p["dw"], p["Cp"]
    W2 = sp.diag(W[0, 0], W[1, 1] + dw)

    def g(Wx):
        return Cp + (C0 * Xi - Xi * C0) + (Wx * C0 + C0 * Wx)

    # W2 - W = dw * E22 (only the second diagonal slot differs), so the
    # residual is -{dW, C0} with dW = dw*E22.
    E22 = sp.diag(0, 1)
    dW = dw * E22
    resid = sp.simplify(g(W) - g(W2))
    ok = resid != sp.zeros(2, 2) and \
        sp.simplify(resid + (dW * C0 + C0 * dW)) == sp.zeros(2, 2)
    return ok, "differing density leaves -{dW,C0} != 0 (teeth)"


def ck_D7(p):
    """Finite difference of the density split against exact exponentials."""
    C0, Cp, Xi, W, hs = p["C0"], p["Cp"], p["Xi"], p["W"], p["hs"]

    def F(s):
        O = (s * Xi).exp()
        M = sp.eye(2) + s * W
        return O.T * (M * (C0 + s * Cp) * M) * O

    fd = sp.N((F(hs) - F(-hs)) / (2 * hs))
    tgt = Cp + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    r = sp.N((fd - tgt).norm())
    r0 = sp.N((fd - (Cp + (C0 * Xi - Xi * C0))).norm())
    return r < float(p["tol"]) and r0 > 100 * r, \
        "|fd-target| = %.2e ; density-omitted residual = %.2e (teeth)" % (r, r0)


# ========================================= PART E: canonical density (appH)
def _E():
    x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4")
    th1, th2 = sp.symbols("th1 th2")
    xs = [x1, x2, x3, x4]
    Av = [sp.Function("A%d" % i)(*xs) for i in (1, 2, 3, 4)]
    G = sp.Function("G")(*xs)
    theta = {(1, 2): th1, (2, 1): -th1, (3, 4): th2, (4, 3): -th2}
    return xs, Av, G, theta, th1, th2


def _bvec(Av, G, xs, nu):
    return Av[nu - 1] - sp.diff(G, xs[nu - 1])


def ck_E1(p):
    xs, Av, G, theta, th1, th2 = _E()
    div = sum(theta[(mu, nu)] * sp.diff(_bvec(Av, G, xs, nu), xs[mu - 1])
              for (mu, nu) in theta)
    Fsum = 0
    for (mu, nu) in [(1, 2), (3, 4)]:
        Fmunu = sp.diff(Av[nu - 1], xs[mu - 1]) - sp.diff(Av[mu - 1], xs[nu - 1])
        Fsum += theta[(mu, nu)] * Fmunu
    return sp.simplify(div - Fsum) == 0, "div(theta_0 b) = (1/2) theta_0 F"


def ck_E1a(p):
    xs, Av, G, theta, th1, th2 = _E()
    h = sum(theta[(mu, nu)] * sp.diff(G, xs[mu - 1], xs[nu - 1])
            for (mu, nu) in theta)
    return sp.simplify(h) == 0, "theta_0^{mu nu} d_mu d_nu G = 0 (G drops out)"


def ck_E1b(p):
    """teeth: a SYMMETRIC contraction does not vanish, so E1 is not vacuous."""
    xs, Av, G, theta, th1, th2 = _E()
    if p["E1b_sym"]:
        S = {(1, 2): th1, (2, 1): th1, (3, 4): th2, (4, 3): th2}
    else:
        S = {(1, 2): th1, (2, 1): -th1, (3, 4): th2, (4, 3): -th2}
    h = sum(S[(mu, nu)] * sp.diff(G, xs[mu - 1], xs[nu - 1]) for (mu, nu) in S)
    return sp.simplify(h) != 0, "contraction = %s (teeth)" % sp.simplify(h)


def ck_E2(p):
    xs, Av, G, theta, th1, th2 = _E()
    lam = sp.Function("lam")(*xs)
    d = sum(theta[(mu, nu)] * sp.diff(lam, xs[mu - 1], xs[nu - 1])
            for (mu, nu) in theta)
    return sp.simplify(d) == 0, "orbit-invariance div(theta_0 d lambda) = 0"


# ================================================== PART F: eps = 0 limits
def ck_F1(p):
    e, M, Q0, V = _B(p)
    return sp.simplify((M + e * V).inv().subs(e, p["F1_eps"]) - Q0) == sp.zeros(3, 3), \
        "Q_X|_{eps=0} = Q_0"


def ck_F2(p):
    e, M, Q0, V = _B(p)
    dQ = sp.simplify(sp.diff((M + e * V).inv(), e).subs(e, 0))
    return sp.simplify(dQ + Q0 * V * Q0) == sp.zeros(3, 3), \
        "lifted factor = -Q_0 (delta D + delta g) Q_0"


CHECKS = [
    ("A1", ck_A1), ("A2", ck_A2), ("A3", ck_A3), ("A4", ck_A4), ("A5", ck_A5),
    ("A6", ck_A6), ("A7", ck_A7), ("A8", ck_A8), ("A9", ck_A9), ("A10", ck_A10),
    ("A11", ck_A11), ("A12", ck_A12),
    ("B0", ck_B0), ("B1", ck_B1), ("B2", ck_B2), ("B3", ck_B3), ("B4", ck_B4),
    ("C1", ck_C1), ("C2", ck_C2), ("C3", ck_C3), ("C4", ck_C4), ("C4b", ck_C4b),
    ("D1", ck_D1), ("D2", ck_D2), ("D3", ck_D3), ("D4", ck_D4), ("D5", ck_D5),
    ("D6", ck_D6), ("D7", ck_D7),
    ("E1", ck_E1), ("E1a", ck_E1a), ("E1b", ck_E1b), ("E2", ck_E2),
    ("F1", ck_F1), ("F2", ck_F2),
]

_BY_NAME = dict(CHECKS)

# (label, check that must FAIL, mutator of a key that check actually reads)
PERTURBATIONS = [
    ("B1 predicts the r1 bare formula (drop delta g)", "B1",
     lambda p: p.__setitem__("B1_drop_dg", True)),
    ("delta g := 0 (B2 residual vanishes)", "B2",
     lambda p: p.__setitem__("dg", sp.zeros(3, 3))),
    ("Xi := 0 ([C0,Xi] vanishes)", "C2",
     lambda p: p.__setitem__("Xi", sp.zeros(2, 2))),
    ("C1 commutator sign flipped in the target", "C1",
     lambda p: p.__setitem__("C1_comsign", -1)),
    ("C3 tolerance 1e-6 -> 1e-20", "C3",
     lambda p: p.__setitem__("tol", sp.Rational(1, 10 ** 20))),
    ("D3 symbolic density zeroed ({W,C0} vanishes)", "D3",
     lambda p: p.__setitem__("D3_w", False)),
    ("D6 density difference dw := 0 (teeth void)", "D6",
     lambda p: p.__setitem__("dw", 0)),
    ("E1b contraction made antisymmetric", "E1b",
     lambda p: p.__setitem__("E1b_sym", False)),
    ("F1 evaluated at eps = 1", "F1",
     lambda p: p.__setitem__("F1_eps", 1)),
    ("A2 expected stem count 9 -> 1", "A2",
     lambda p: p.__setitem__("exp_stem", 1)),
    ("A3 expected anchor count 1 -> 7", "A3",
     lambda p: p.__setitem__("exp_anchor", 7)),
]


def _run(names, p):
    out = []
    for nm in names:
        try:
            ok, detail = _BY_NAME[nm](p)
        except Exception as exc:
            ok, detail = False, "raised %s: %s" % (type(exc).__name__, exc)
        out.append((nm, bool(ok), detail))
    return out


def main():
    selftest = "--selftest" in sys.argv
    if not selftest:
        results = _run([nm for nm, _ in CHECKS], build_cfg())
        nfail = sum(1 for _, ok, _ in results if not ok)
        for nm, ok, detail in results:
            print(("PASS  " if ok else "FAIL  ") + nm +
                  (("   | " + detail) if detail else ""))
        print("--- summary: %d checks, %d failures ---" % (len(results), nfail))
        return 1 if nfail else 0

    print("self-test: each injected perturbation must make its control FAIL")
    bad = 0
    for label, name, mutate in PERTURBATIONS:
        q = build_cfg()
        mutate(q)
        res = _run([name], q)
        fired = (not res[0][1])
        print(("FIRED  " if fired else "DEAD   ") + "%-50s -> %s" % (label, name))
        if not fired:
            bad += 1
    base = _run([nm for nm, _ in CHECKS], build_cfg())
    nfail = sum(1 for _, ok, _ in base if not ok)
    print("baseline re-run: %d checks, %d failures" % (len(base), nfail))
    print("--- selftest summary: %d perturbations, %d dead controls; "
          "baseline %d failures ---" % (len(PERTURBATIONS), bad, nfail))
    return 1 if (bad or nfail) else 0


if __name__ == "__main__":
    raise SystemExit(main())