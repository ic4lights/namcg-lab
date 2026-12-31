# -*- coding: utf-8 -*-
r"""
verify_327_r3.py

Verification pack for proposal 327 round 3 (a-lifted-versus-prepared-state-
identification).  A strict SUPERSET of verify_327_r2.py: every r2 check is
reproduced unchanged (Parts A-F), and two new parts are added.

  Part G (7 checks) - the N1 symmetry clause.
  Part H (6 checks) - the N2/N5 record corrections, pinned to live bytes.

WHAT CHANGED FROM r3  (documentation only; no executable code changed)
-----------------------------------------------------------------------
r4 applies the review-r3 findings N8, N11 and N12.  Every asserted condition
is unchanged: an AST diff with docstrings and comments blanked reports no
difference.  verify_327_r3.py is kept BYTE-IDENTICAL because review-r3.md
pins it (sha256 c5f9be07...); this file is a copy with four text edits.

  N8   ck_G2 docstring: the identity {W,C_0} - {W,C_0}^T = -tr(C_0)(W^T-W)
       is 2x2-ONLY and is false in n >= 3.  The dimension-general form is
       -{W^T-W, C_0}, and for a POSITIVE-DEFINITE C_0 the eigenbasis identity
       {S,C_0}_ij = (lam_i+lam_j) S_ij with S = W^T-W gives {W,C_0} symmetric
       iff W = W^T in ANY dimension; "nonzero trace" suffices only in 2x2.
       The check itself builds 2x2 matrices, so its green result is unchanged.
  N11  ck_D7 docstring: the expression written here is O^T M C M O with M on
       both sides, equal to the model's O^T M^T C M O only when W = W^T, so
       D7 is a self-consistency check of the expression it builds and cannot
       expose a symmetry gap; ck_G6 does, with M^T explicit.  ck_G6's comment
       now refers to "this pack's D7 (unchanged from r2)".
  N12  ck_G7 docstring: restated to say what is actually checked - the group
       law of matrix addition - and to name the corpus record as the
       substantive support for Reading A.

The N8 dimension-general claims are verified independently, in n = 3, by
verify_327_r4_n8.py; that script adds NO check to this pack, so the count
stays at 48.

WHAT CHANGED FROM r2
--------------------
N1 (minor, required; the gatekeeper's finding, not a new result).  The r2
split  d/deps|_0 [P_e^T C_e P_e] = C_p + [C_0,Xi] + {W,C_0}  needs W
SYMMETRIC, and r2 never said so: the r2 model uses W = diag(w1,w2), so D2
("both cut-side terms symmetric") was never exercised on a non-symmetric
weight.  For a weight not assumed symmetric the correct first-order term of
M_e^T C_e M_e is  W^T C_0 + C_0 W, which IS symmetric and reduces to
{W,C_0} when W = W^T.  Part G establishes exactly that, on a GENERIC
non-symmetric symbolic W and on a concrete non-symmetric numeric W:

  G1  d/deps|_0 = C_p + [C_0,Xi] + W^T C_0 + C_0 W      (exact, residual 0)
  G2  teeth: the r2 anticommutator form differs by (W^T - W) C_0 != 0 and
      {W,C_0} is not symmetric for generic W
  G3  W^T C_0 + C_0 W is symmetric for EVERY W once C_0 is symmetric
  G4  the two forms coincide exactly in the symmetric instance (r2 is the
      symmetric case), and differ otherwise
  G5  the cancellation is UNAFFECTED: for two states sharing (Xi, W, C_0)
      the difference of the first-order changes is C_p1 - C_p2 even for a
      non-symmetric W.  This is the load-bearing point: the headline
      cancellation rests only on W being SHARED, which is corpus-anchored
      (appH L3596-3597, L3657-3659), not on W being symmetric.
  G6  finite difference against exact exponentials with a non-symmetric W
  G7  N3 bookkeeping invariance: with W shared, booking the density on the
      state side instead of the cut side leaves the matching condition
      unchanged (a shared term added to both sides); teeth when it differs.

N2 (minor, required).  r2 cited appH L2582-2583 for the sentence stating
that the kernel of the two preceding paragraphs is Q_{X,g} with G = G_X and
xi = 1.  That sentence is at L2578; L2582-2583 is the unrelated display
D_x = L Pi.  Part H pins both to live bytes.

N5 (minor, required).  The D8 label collision must be carried in the
by-slug ledger record.  Part H reproduces the collision's numbers from live
bytes so the caveat is sourced rather than inherited.

WHAT IS *NOT* NEW.  No new physics, no new assumption, no derivation of the
missing step dC^prep/deps|_0.  Round 3 applies record-only corrections.

SELF-TEST.  Every control is re-run under an injected perturbation that must
make it FAIL; each perturbation mutates a config key the named check reads.
  python -I -B <this file> --selftest

All checks are algebraic or fixed finite-dimensional; deterministic, no RNG.
Run from the repository root:
  python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r3.py
"""
import glob
import hashlib
import io
import os
import re
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
APP_H = os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex")
CHAPTERS = os.path.join(ROOT, "chapters")


# --------------------------------------------------------------- corpus pins
def _sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


_TXT = io.open(APP_H, encoding="utf-8", newline="").read()
_FLAT = re.sub(r"\s+", " ", _TXT.replace("\r\n", " "))
_LINES = _TXT.split("\r\n")


def n_raw(s):
    return _TXT.count(s)


def n_flat(s):
    return _FLAT.count(s)


# ------------------------------------------------------------------- config
def build_cfg():
    """Mutable parameter store; the self-test perturbs these keys."""
    p = {}
    # ---- Part B: Gaussian-kernel operators (3x3, non-commuting). [r2]
    p["D"] = sp.Matrix([[3, 1, 0], [1, 4, -1], [0, -1, 5]])
    p["g"] = sp.Matrix([[2, 0, 0], [0, 1, 0], [0, 0, 0]])
    p["dD"] = sp.Matrix([[0, 1, 1], [1, 0, -2], [1, -2, 0]])
    p["dg"] = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    p["N"] = sp.Matrix([[0, 2, -1], [-2, 0, 3], [1, -3, 0]])
    p["Vpred"] = None          # None => V = dD + dg
    p["B1_drop_dg"] = False    # True => B1 predicts the r1 bare formula
    p["F1_eps"] = 0            # evaluation point of Q_X(eps) in F1
    # ---- Part C/D: state and cut data (2x2). [r2]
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
    # ---- Part A expected counts. [r2]
    p["exp_stem"] = 9
    p["exp_anchor"] = 1
    # ---- Part G: the N1 symmetry clause.
    # A concrete NON-symmetric weight, used where numbers are needed.
    p["Wn"] = sp.Matrix([[sp.Rational(1, 3), 1],
                         [-sp.Rational(1, 2), -sp.Rational(1, 5)]])
    p["Cp1"] = sp.Matrix([[sp.Rational(1, 4), 0], [0, sp.Rational(1, 2)]])
    p["Cp2"] = sp.Matrix([[0, sp.Rational(1, 8)], [sp.Rational(1, 8), sp.Rational(1, 3)]])
    p["G1_target"] = "general"  # "general" | "anti" (perturbation)
    p["G_wsym"] = False         # True => force the symbolic W symmetric (G2)
    p["G_c0sym"] = True         # False => give C_0 an antisymmetric part (G3)
    p["G4_sym"] = True          # False => use the generic W in G4 part (a) (G4)
    p["G5_diff"] = False        # True => the two states carry different W (G5)
    p["G6_anti"] = False        # True => FD target uses {W,C0} (G6)
    p["G7_diff"] = sp.Rational(1, 7)  # state-side density difference (G7 teeth)
    # ---- Part H: record corrections pinned to live bytes.
    p["exp_kernel_line"] = 2578   # N2: the sentence is here, not L2582-2583
    p["exp_display_line"] = 2582  # N2: L2582 is the D_x = L Pi display
    p["exp_hcount"] = 11          # N5: occurrences of the form (H<n>) in appH
    p["exp_hline"] = 3735         # N5: all of them on this line
    p["exp_anchor_line"] = 3702   # N5: the proposed anchor line
    p["exp_nfiles"] = 30          # N5: .tex files under chapters/
    p["exp_stcount"] = 0          # N5: (ST1)(ST2)(ST3) tree-wide
    p["exp_s1"] = 13              # N5: (S1) occurrences in appH
    p["exp_s2"] = 9               # N5: (S2) occurrences in appH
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
    """Symbolic 2x2 model of the restricted lifted covariance P_e^T C_e P_e.

    NOTE (r3, N1): the weight here is W = diag(w1,w2), i.e. SYMMETRIC by
    construction.  Part G removes that restriction.
    """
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
    """Split: d/deps|_0 [P_e^T C_e P_e] = Cp + [C0,Xi] + {W,C0}.

    Valid for the SYMMETRIC weight W = diag(w1,w2) of this part; see G1/G4.
    """
    e, C0, Cp, Xi, W, expr = _D(p)
    d = sp.simplify(sp.diff(expr, e).subs(e, 0))
    tgt = Cp + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    return sp.simplify(d - tgt) == sp.zeros(2, 2), \
        "d/deps|0 = Cp + [C0,Xi] + {W,C0} (W symmetric)"


def ck_D2(p):
    """Both cut-side terms are symmetric, as a covariance change must be.

    Valid for the SYMMETRIC weight W = diag(w1,w2) of this part; see G2/G3.
    """
    e, C0, Cp, Xi, W, expr = _D(p)
    com = C0 * Xi - Xi * C0
    anti = W * C0 + C0 * W
    return (sp.simplify(com - com.T) == sp.zeros(2, 2)
            and sp.simplify(anti - anti.T) == sp.zeros(2, 2)), \
        "[C0,Xi] and {W,C0} both symmetric (W symmetric)"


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
    """teeth: a density that DIFFERS between the two states does not cancel.

    Scope (r3, N3): this excludes a density that differs between the two
    states.  It does not exclude BOOKING a shared density on the state side;
    see G7 for that bookkeeping invariance.
    """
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
    """Finite difference of the density split against exact exponentials.

    NOTE (r3): the expression written here is O^T M C M O with M on both
    sides, which equals the model's O^T M^T C M O only when W = W^T.  It
    is a self-consistency check of the expression it builds, so it cannot
    expose a symmetry gap; ck_G6 does, with M^T explicit.
    """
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


# =========================== PART G: the symmetry clause on W (r3, N1 / N3)
def _G(p):
    """Symbolic 2x2 model with a GENERIC, NOT ASSUMED SYMMETRIC weight W.

    C_0, C_p symmetric; Xi antisymmetric; W generic.  P_e = M_e O_e with
    M_e = 1 + eps W and O_e = 1 + eps Xi to first order.
    """
    e = sp.Symbol("e")
    c11, c12, c22, p11, p12, p22, x = sp.symbols("c11 c12 c22 p11 p12 p22 x")
    w11, w12, w21, w22 = sp.symbols("w11 w12 w21 w22")
    C0 = sp.Matrix([[c11, c12], [c12, c22]])
    if not p["G_c0sym"]:
        a = sp.Symbol("a12")
        C0 = C0 + sp.Matrix([[0, a], [-a, 0]])
    Cp = sp.Matrix([[p11, p12], [p12, p22]])
    Xi = sp.Matrix([[0, x], [-x, 0]])
    W = sp.Matrix([[w11, w12], [w21, w22]])
    if p["G_wsym"]:
        W = sp.Matrix([[w11, w12], [w12, w22]])
    O = sp.eye(2) + e * Xi
    OT = sp.eye(2) - e * Xi
    M = sp.eye(2) + e * W
    MT = sp.eye(2) + e * W.T
    expr = OT * MT * (C0 + e * Cp) * M * O
    return e, C0, Cp, Xi, W, expr


def ck_G1(p):
    """General first-order form for a weight NOT assumed symmetric:
    d/deps|_0 [P_e^T C_e P_e] = Cp + [C0,Xi] + W^T C_0 + C_0 W."""
    e, C0, Cp, Xi, W, expr = _G(p)
    d = sp.simplify(sp.diff(expr, e).subs(e, 0))
    if p["G1_target"] == "anti":
        tgt = Cp + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    else:
        tgt = Cp + (C0 * Xi - Xi * C0) + (W.T * C0 + C0 * W)
    return sp.simplify(d - tgt) == sp.zeros(2, 2), \
        "d/deps|0 = Cp + [C0,Xi] + W^T C_0 + C_0 W (generic W)"


def ck_G2(p):
    """teeth (N1): for a generic W the r2 anticommutator form is WRONG and
    is not symmetric.  Two exact identities are asserted, not eyeballed:

      (i)  the r2 form differs from the true derivative by (W^T - W) C_0;
      (ii) {W,C_0} - {W,C_0}^T = -{W^T-W, C_0},

    whose 2x2 specialization is -tr(C_0)(W^T - W): what this check asserts
    below, on the 2x2 model it builds, is that specialization.

    SCOPE (r4, N8).  The trace form of (ii) is 2x2-ONLY and is FALSE in
    n >= 3; the dimension-general statement is -{W^T-W, C_0}.  For a
    POSITIVE-DEFINITE covariance C_0 the eigenbasis identity
    {S,C_0}_ij = (lam_i+lam_j) S_ij with S = W^T-W gives

        {W,C_0} symmetric   iff   W = W^T,

    in ANY dimension, because lam_i + lam_j > 0 there; "nonzero trace"
    suffices only in the 2x2 case, where it is the sole condition
    lam_1+lam_2 = tr(C_0) != 0.  This check constructs 2x2 matrices, so it
    is scoped to the model either way and its green result is unaffected.
    The n = 3 statements are verified by verify_327_r4_n8.py.

    Both identities are checked as identities and then as non-vanishing, so
    the control cannot pass vacuously."""
    e, C0, Cp, Xi, W, expr = _G(p)
    d = sp.simplify(sp.diff(expr, e).subs(e, 0))
    r2form = Cp + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    resid = sp.simplify(d - r2form)
    anti = W * C0 + C0 * W
    K = W.T - W
    id_i = sp.simplify(resid - K * C0) == sp.zeros(2, 2)
    id_ii = sp.simplify((anti - anti.T) + sp.trace(C0) * K) == sp.zeros(2, 2)
    ok = (id_i and id_ii
          and resid != sp.zeros(2, 2)
          and sp.simplify(anti - anti.T) != sp.zeros(2, 2))
    return ok, ("r2 form off by (W^T-W)C_0 != 0; {W,C0}-{W,C0}^T = "
                "-tr(C_0)(W^T-W) != 0 (teeth)")


def ck_G3(p):
    """W^T C_0 + C_0 W is symmetric for EVERY W once C_0 is symmetric, so the
    covariance-change symmetry does not need W assumed symmetric."""
    e, C0, Cp, Xi, W, expr = _G(p)
    gen = W.T * C0 + C0 * W
    com = C0 * Xi - Xi * C0
    return (sp.simplify(gen - gen.T) == sp.zeros(2, 2)
            and sp.simplify(com - com.T) == sp.zeros(2, 2)), \
        "W^T C_0 + C_0 W symmetric for every W (C_0 symmetric)"


def ck_G4(p):
    """The r2 statement is the SYMMETRIC instance: the two forms coincide
    exactly when W = W^T, and differ otherwise."""
    e, C0, Cp, Xi, W, expr = _G(p)
    d = sp.simplify(sp.diff(expr, e).subs(e, 0))
    gen = Cp + (C0 * Xi - Xi * C0) + (W.T * C0 + C0 * W)
    anti = Cp + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    if p["G4_sym"]:
        Ws = sp.Matrix([[W[0, 0], W[0, 1]], [W[0, 1], W[1, 1]]])
        WsT = Ws.T
        g_sym = Cp + (C0 * Xi - Xi * C0) + (WsT * C0 + C0 * Ws)
        a_sym = Cp + (C0 * Xi - Xi * C0) + (Ws * C0 + C0 * Ws)
        part_a = sp.simplify(g_sym - a_sym) == sp.zeros(2, 2)
    else:
        part_a = sp.simplify(gen - anti) == sp.zeros(2, 2)
    part_b = sp.simplify(gen - anti) != sp.zeros(2, 2)
    return part_a and part_b, \
        "forms coincide iff W = W^T; r2 is the symmetric instance"


def ck_G5(p):
    """The cancellation is UNAFFECTED by the symmetry question: for two states
    sharing (Xi, W, C_0) the difference of the first-order changes is
    Cp1 - Cp2, even for a non-symmetric W."""
    C0, Xi, Wn, Cp1, Cp2 = p["C0"], p["Xi"], p["Wn"], p["Cp1"], p["Cp2"]

    def g(C, W):
        return C + (C0 * Xi - Xi * C0) + (W.T * C0 + C0 * W)

    if p["G5_diff"]:
        W2 = Wn + sp.Rational(1, 3) * sp.diag(0, 1)
        resid = sp.simplify(g(Cp1, Wn) - g(Cp2, W2) - (Cp1 - Cp2))
    else:
        resid = sp.simplify(g(Cp1, Wn) - g(Cp2, Wn) - (Cp1 - Cp2))
    return resid == sp.zeros(2, 2), \
        "cancellation holds for non-symmetric W; difference = Cp1 - Cp2"


def ck_G6(p):
    """Finite difference against exact exponentials with a NON-symmetric W."""
    C0, Cp, Xi, Wn, hs = p["C0"], p["Cp"], p["Xi"], p["Wn"], p["hs"]

    def F(s):
        # P_e = M_e O_e, so P_e^T C_e P_e = O_e^T M_e^T C_e M_e O_e.  The
        # M_e^T is load-bearing here: this pack's D7 (unchanged from r2)
        # wrote M_e on both
        # sides, which is correct only because its W = diag(w1,w2) is
        # symmetric.  G6 uses a non-symmetric W and needs M_e^T explicitly.
        O = (s * Xi).exp()
        M = sp.eye(2) + s * Wn
        MT = sp.eye(2) + s * Wn.T
        return O.T * (MT * (C0 + s * Cp) * M) * O

    fd = sp.N((F(hs) - F(-hs)) / (2 * hs))
    gen = Cp + (C0 * Xi - Xi * C0) + (Wn.T * C0 + C0 * Wn)
    anti = Cp + (C0 * Xi - Xi * C0) + (Wn * C0 + C0 * Wn)
    r_gen = sp.N((fd - gen).norm())
    r_anti = sp.N((fd - anti).norm())
    # which target is asserted vs. used as the teeth comparison
    r = r_anti if p["G6_anti"] else r_gen
    r_alt = r_gen if p["G6_anti"] else r_anti
    return r < float(p["tol"]) and r_alt > 100 * r, \
        "|fd - (Cp+[C0,Xi]+W^T C_0+C_0 W)| = %.2e ; r2-form residual = %.2e (teeth)" \
        % (r, r_alt)


def ck_G7(p):
    """N3 bookkeeping invariance, arithmetic form: for any shared density
    term T the residual (A+T)-(B+T)-(A-B) vanishes identically by the
    group law of matrix addition, so the matching condition is invariant
    under booking the density on either side; the teeth shows a
    mismatched density (T2 = T + d*diag(0,1)) leaves residual
    -d*diag(0,1).  No model quantity enters: this check restates the
    argument rather than deriving it, and the substantive support for
    Reading A is the corpus record at appH L3596-3597 and L3657-3659.
    """
    C0, Xi, Wn, Cp = p["C0"], p["Xi"], p["Wn"], p["Cp"]
    T = Wn.T * C0 + C0 * Wn
    A = sp.Matrix([[sp.Rational(7, 3), sp.Rational(-1, 5)],
                   [sp.Rational(-1, 5), sp.Rational(2, 9)]])   # lifted side
    B = sp.Matrix([[sp.Rational(-1, 2), sp.Rational(1, 4)],
                   [sp.Rational(1, 4), sp.Rational(5, 6)]])    # prepared side
    same = sp.simplify((A + T) - (B + T) - (A - B)) == sp.zeros(2, 2)
    d = p["G7_diff"]
    if d == 0:
        T2 = T
    else:
        T2 = T + d * sp.diag(0, 1)
    tooth = sp.simplify((A + T) - (B + T2) - (A - B)) != sp.zeros(2, 2)
    return same and tooth, \
        "shared density: matching condition unchanged; differing: off by T1-T2"


# ====================== PART H: record corrections pinned to live bytes (r3)
def ck_H1(p):
    """N2: the sentence on Q_{X,g} with G = G_X and xi = 1 is at L2578."""
    tgt = (r"The kernel of the two preceding paragraphs is \(Q_{X,g}\) with "
           r"\(\mathsf G=\mathsf G_X\) and \(\xi=1\).")
    hits = [i for i, l in enumerate(_LINES, 1) if tgt in l]
    return hits == [p["exp_kernel_line"]], \
        "sentence at line %s (expected [%d])" % (hits, p["exp_kernel_line"])


def ck_H2(p):
    """N2: the r2 citation L2582-2583 is the unrelated D_x = L Pi display."""
    i = p["exp_display_line"] - 1
    return r"\mathsf D_x=L\,\Pi" in _LINES[i], \
        "L%d is the D_x = L Pi display" % p["exp_display_line"]


def ck_H3(p):
    """N5: the corpus (H<n>) labels - all occurrences, and their line."""
    hits = []
    for i, l in enumerate(_LINES, 1):
        for m in re.finditer(r"\((H[0-9])\)", l):
            hits.append((i, m.group(1)))
    lines = sorted(set(i for i, _ in hits))
    return (len(hits) == p["exp_hcount"] and lines == [p["exp_hline"]]), \
        "(H<n>) count=%d at line(s) %s" % (len(hits), lines)


def ck_H4(p):
    """N5: the anchor is 33 lines before the colliding paragraph."""
    a = p["exp_anchor_line"]
    h = p["exp_hline"]
    ok_anchor = _LINES[a - 1] == "\\paragraph{Missing step.}"
    return ok_anchor and (h - a == 33), \
        "anchor L%d; collision offset = %d" % (a, h - a)


def _tex_files():
    return sorted(glob.glob(os.path.join(CHAPTERS, "**", "*.tex"), recursive=True))


def ck_H5(p):
    """N5: the alternative short labels (ST1)-(ST3) are free tree-wide."""
    files = _tex_files()
    tot = 0
    for f in files:
        s = io.open(f, encoding="utf-8", newline="").read()
        tot += sum(s.count(k) for k in ("(ST1)", "(ST2)", "(ST3)"))
    return (tot == p["exp_stcount"] and len(files) == p["exp_nfiles"]), \
        "(ST1)-(ST3) occurrences=%d across %d .tex files" % (tot, len(files))


def ck_H6(p):
    """N5: the labels (S1)/(S2) are NOT free in appH."""
    return (n_raw("(S1)") == p["exp_s1"] and n_raw("(S2)") == p["exp_s2"]), \
        "(S1)=%d (S2)=%d in appH" % (n_raw("(S1)"), n_raw("(S2)"))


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
    ("G1", ck_G1), ("G2", ck_G2), ("G3", ck_G3), ("G4", ck_G4), ("G5", ck_G5),
    ("G6", ck_G6), ("G7", ck_G7),
    ("H1", ck_H1), ("H2", ck_H2), ("H3", ck_H3), ("H4", ck_H4), ("H5", ck_H5),
    ("H6", ck_H6),
]

_BY_NAME = dict(CHECKS)

# (label, check that must FAIL, mutator of a key that check actually reads)
PERTURBATIONS = [
    # ---- r2 perturbations, unchanged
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
    # ---- r3 perturbations (N1, N2, N5)
    ("G1 target switched to the r2 anticommutator form", "G1",
     lambda p: p.__setitem__("G1_target", "anti")),
    ("G2 weight forced symmetric (deficit vanishes)", "G2",
     lambda p: p.__setitem__("G_wsym", True)),
    ("G3 C_0 given an antisymmetric part", "G3",
     lambda p: p.__setitem__("G_c0sym", False)),
    ("G4 part (a) evaluated on the generic W", "G4",
     lambda p: p.__setitem__("G4_sym", False)),
    ("G5 the two states given different densities", "G5",
     lambda p: p.__setitem__("G5_diff", True)),
    ("G6 finite-difference target switched to the r2 form", "G6",
     lambda p: p.__setitem__("G6_anti", True)),
    ("G7 state-side density difference set to 0 (teeth void)", "G7",
     lambda p: p.__setitem__("G7_diff", 0)),
    ("H1 expected kernel-sentence line 2578 -> 2582", "H1",
     lambda p: p.__setitem__("exp_kernel_line", 2582)),
    ("H2 expected display line 2582 -> 2578", "H2",
     lambda p: p.__setitem__("exp_display_line", 2578)),
    ("H3 expected (H<n>) count 11 -> 3", "H3",
     lambda p: p.__setitem__("exp_hcount", 3)),
    ("H4 expected collision offset 33 -> 12", "H4",
     lambda p: p.__setitem__("exp_hline", 3714)),
    ("H5 expected (ST) count 0 -> 5", "H5",
     lambda p: p.__setitem__("exp_stcount", 5)),
    ("H6 expected (S1) count 13 -> 2", "H6",
     lambda p: p.__setitem__("exp_s1", 2)),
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