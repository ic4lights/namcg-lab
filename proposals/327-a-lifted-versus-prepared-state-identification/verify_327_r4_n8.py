# -*- coding: utf-8 -*-
r"""
verify_327_r4_n8.py

Independent verification of the N8 correction (review-r3.md snippet S-A).
This is a SEPARATE script: it adds NO check to verify_327_r4.py, whose count
stays at 48.  Nothing here is new mathematics for the manuscript - it checks
the scope statements the correction makes.

WHAT IS CHECKED
---------------
The r3 pack's ck_G2 asserts, on the 2x2 model it builds,

    (ii)  {W,C_0} - {W,C_0}^T = -tr(C_0) (W^T - W).

N8: that identity is 2x2-SPECIFIC and is false in n >= 3.  The
dimension-general statement is

    (ii') {W,C_0} - {W,C_0}^T = -{W^T - W, C_0},

and the hypothesis that makes "{W,C_0} symmetric iff W = W^T" true is
POSITIVE-DEFINITENESS of C_0, not "nonzero trace".  Checks:

  E1   (ii') holds in n = 3, generic symbolic W and symmetric C_0
  E2   teeth: the trace form (ii) FAILS in n = 3 (symbolic)
  E3   (ii) holds in n = 2, generic symbolic (so r3's ck_G2 is right there)
  E4   2x2 collapse: {J, C_0} = +tr(C_0) J   (the sign is +)
  E5   teeth: the sign-flipped collapse fails
  E6   eigenbasis identity, diagonal C_0: {S,C_0}_ij = (lam_i+lam_j) S_ij
  E7   eigenbasis identity through an orthogonal diagonaliser, concrete PD C_0
  E8   PD C_0 => {S,C_0} = 0 forces S = 0  (coefficient determinant != 0)
  E9   teeth: C_0 = diag(1,1,-1), tr = 1 != 0, admits S != 0 with {S,C_0} = 0
       => "nonzero trace" is NOT sufficient in n >= 3
  E10  teeth that goes the other way: in n = 2 with tr(C_0) != 0 the only
       solution IS S = 0, so the trace hypothesis suffices there and only there
  E11  numeric PD 3x3 counterexample to the trace form (exact rationals)
  E12  instance of the iff: non-symmetric W gives a non-symmetric {W,C_0};
       symmetric W gives a symmetric one
  E13  the C_0 of E7/E12 is asserted positive-definite, not assumed

  python -I -B proposals/327-.../verify_327_r4_n8.py             # 13 checks
  python -I -B proposals/327-.../verify_327_r4_n8.py --selftest  # 4 controls

Deterministic, no RNG, exact arithmetic throughout.
"""
import sys

import sympy as sp

# ------------------------------------------------------------------- config
def build_cfg():
    p = {}
    # generic n=3 symmetric C_0 and generic W
    c = sp.symbols("c11 c12 c13 c22 c23 c33")
    p["C0_3"] = sp.Matrix([[c[0], c[1], c[2]],
                           [c[1], c[3], c[4]],
                           [c[2], c[4], c[5]]])
    w = sp.symbols("w11 w12 w13 w21 w22 w23 w31 w32 w33")
    p["W_3"] = sp.Matrix([[w[0], w[1], w[2]],
                          [w[3], w[4], w[5]],
                          [w[6], w[7], w[8]]])
    # generic n=2
    c2 = sp.symbols("a11 a12 a22")
    p["C0_2"] = sp.Matrix([[c2[0], c2[1]], [c2[1], c2[2]]])
    w2 = sp.symbols("v11 v12 v21 v22")
    p["W_2"] = sp.Matrix([[w2[0], w2[1]], [w2[2], w2[3]]])
    # concrete positive-definite symmetric C_0 (exact), eigenvalues 3, 1, 5
    p["C0_pd"] = sp.Matrix([[2, 1, 0], [1, 2, 0], [0, 0, 5]])
    p["U_pd"] = sp.Matrix([[sp.sqrt(2) / 2, sp.sqrt(2) / 2, 0],
                           [sp.sqrt(2) / 2, -sp.sqrt(2) / 2, 0],
                           [0, 0, 1]])
    p["S_rat"] = sp.Matrix([[0, 1, 2], [-1, 0, 3], [-2, -3, 0]])
    # the numeric counterexample of review-r3.md, in exact rationals
    p["C0_num"] = sp.Matrix([[2, sp.Rational(3, 10), sp.Rational(1, 10)],
                             [sp.Rational(3, 10), 3, sp.Rational(1, 5)],
                             [sp.Rational(1, 10), sp.Rational(1, 5), 4]])
    p["S_num"] = sp.Matrix([[0, 1, 0], [-1, 0, sp.Rational(1, 2)],
                            [0, -sp.Rational(1, 2), 0]])
    # trace-insufficiency witness: tr = 1 != 0, but lam_1 + lam_3 = 0
    p["C0_ind"] = sp.diag(1, 1, -1)
    # instance weights for E12
    p["W_asym"] = sp.Matrix([[1, 2, 0], [0, 1, 3], [0, 0, 1]])
    p["W_sym"] = sp.Matrix([[1, 2, 0], [2, 1, 3], [0, 3, 1]])
    # perturbation switches used only by --selftest
    p["E_dim"] = 3          # 3 | 2 : which dimension E2/E3 use
    p["E_sign"] = 1         # +1 | -1 : sign of the 2x2 collapse (E4/E5)
    p["E_c0"] = "pd"        # "pd" | "indef" : C_0 used by E8
    p["E_wsym"] = False     # True => force the E12 weight symmetric
    return p


def anti_part(X):
    return sp.expand(X - X.T)


def comm_asym(W, C):
    """{W,C} - {W,C}^T for symmetric C, expanded."""
    A = W * C + C * W
    return sp.expand(A - A.T)


def trace_form_residual(W, C):
    """{W,C} - {W,C}^T + tr(C)(W^T - W); zero iff the trace form (ii) holds."""
    return sp.expand(comm_asym(W, C) + sp.trace(C) * (W.T - W))


def general_form_residual(W, C):
    """{W,C} - {W,C}^T + {W^T-W, C}; zero iff the dimension-general (ii') holds."""
    return sp.expand(comm_asym(W, C) + ((W.T - W) * C + C * (W.T - W)))


# ------------------------------------------------------------------ checks
def ck_E1(p):
    """(ii') {W,C_0}-{W,C_0}^T = -{W^T-W,C_0} holds in n=3, generically."""
    r = general_form_residual(p["W_3"], p["C0_3"])
    return r == sp.zeros(3, 3), "n=3 generic: residual identically 0"


def ck_E2(p):
    """teeth: the trace form (ii) FAILS in n=3."""
    dim = p["E_dim"]
    W, C = (p["W_3"], p["C0_3"]) if dim == 3 else (p["W_2"], p["C0_2"])
    n = 3 if dim == 3 else 2
    r = trace_form_residual(W, C)
    return r != sp.zeros(n, n), "n=%d generic: trace-form residual != 0 (teeth)" % n


def ck_E3(p):
    """(ii) holds in n=2, generically (this is what r3's ck_G2 asserts)."""
    r = trace_form_residual(p["W_2"], p["C0_2"])
    return r == sp.zeros(2, 2), "n=2 generic: trace form holds, residual 0"


def ck_E4(p):
    """2x2 collapse with the CORRECT sign: {J, C_0} = +tr(C_0) J."""
    a, b, c = sp.symbols("a b c")
    C = sp.Matrix([[a, b], [b, c]])
    J = sp.Matrix([[0, 1], [-1, 0]])
    lhs = J * C + C * J
    rhs = p["E_sign"] * sp.trace(C) * J
    return sp.expand(lhs - rhs) == sp.zeros(2, 2), \
        "{J,C_0} = +tr(C_0) J (sign is +)"


def ck_E5(p):
    """teeth: the sign-flipped collapse does NOT hold."""
    a, b, c = sp.symbols("a b c")
    C = sp.Matrix([[a, b], [b, c]])
    J = sp.Matrix([[0, 1], [-1, 0]])
    return sp.expand((J * C + C * J) + sp.trace(C) * J) != sp.zeros(2, 2), \
        "-tr(C_0) J fails (teeth)"


def ck_E6(p):
    """Eigenbasis identity on a diagonal C_0: {S,C_0}_ij = (lam_i+lam_j) S_ij."""
    l1, l2, l3 = sp.symbols("l1 l2 l3")
    s12, s13, s23 = sp.symbols("s12 s13 s23")
    C = sp.diag(l1, l2, l3)
    S = sp.Matrix([[0, s12, s13], [-s12, 0, s23], [-s13, -s23, 0]])
    lam = [l1, l2, l3]
    ok = True
    for i in range(3):
        for j in range(3):
            if sp.expand((S * C + C * S)[i, j] - (lam[i] + lam[j]) * S[i, j]) != 0:
                ok = False
    return ok, "{S,C_0}_ij = (lam_i+lam_j) S_ij on a diagonal C_0"


def ck_E7(p):
    """Eigenbasis identity through an orthogonal diagonaliser, concrete PD C_0."""
    C, U, S = p["C0_pd"], p["U_pd"], p["S_rat"]
    Lam = sp.simplify(U.T * C * U)
    diag_ok = sp.simplify(Lam - sp.diag(3, 1, 5)) == sp.zeros(3, 3)
    orth_ok = sp.simplify(U.T * U - sp.eye(3)) == sp.zeros(3, 3)
    Sh = sp.simplify(U.T * S * U)
    lhs = sp.simplify(U.T * (S * C + C * S) * U)
    lam = [3, 1, 5]
    ident_ok = all(sp.simplify(lhs[i, j] - (lam[i] + lam[j]) * Sh[i, j]) == 0
                   for i in range(3) for j in range(3))
    return diag_ok and orth_ok and ident_ok, \
        "U^T C_0 U = diag(3,1,5); U orthogonal; eigenbasis identity holds"


def ck_E8(p):
    """PD C_0 => {S,C_0} = 0 forces S = 0 (the 'only if' of the iff).

    On the antisymmetric basis {E_12-E_21, E_13-E_31, E_23-E_32} the map
    S |-> {S,C_0} is DIAGONAL for diagonal C_0 with entries (lam_i+lam_j), so
    its determinant is prod_{i<j}(lam_i+lam_j).  Positive-definiteness makes
    every factor strictly positive; "nonzero trace" does not (E9).
    """
    if p["E_c0"] == "indef":
        C = p["C0_ind"]
        lam = [1, 1, -1]
    else:
        C = p["C0_pd"]
        lam = [3, 1, 5]
    s12, s13, s23 = sp.symbols("s12 s13 s23")
    S = sp.Matrix([[0, s12, s13], [-s12, 0, s23], [-s13, -s23, 0]])
    eqs = [sp.expand((S * C + C * S)[i, j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    A, _rhs = sp.linear_eq_to_matrix(eqs, [s12, s13, s23])
    det = sp.simplify(A.det())
    prod = sp.Integer(1)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        prod *= (lam[i] + lam[j])
    det_ok = (det != 0) and (sp.simplify(det - prod) == 0)
    pos_ok = all(v > 0 for v in lam)
    sol = sp.solve(eqs, [s12, s13, s23], dict=True)
    uniq = (sol == [{s12: 0, s13: 0, s23: 0}])
    return det_ok and pos_ok and uniq, \
        "det = %s = prod_(i<j)(lam_i+lam_j) != 0 and all lam_i > 0 => S = 0" % det


def ck_E9(p):
    """teeth: tr(C_0) != 0 does NOT suffice in n>=3."""
    C = p["C0_ind"]
    tr = sp.trace(C)
    s12, s13, s23 = sp.symbols("s12 s13 s23")
    S = sp.Matrix([[0, s12, s13], [-s12, 0, s23], [-s13, -s23, 0]])
    eqs = [sp.expand((S * C + C * S)[i, j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    A, _ = sp.linear_eq_to_matrix(eqs, [s12, s13, s23])
    ns = A.nullspace()
    # a nontrivial kernel vector gives an explicit S != 0 with {S,C_0} = 0
    v = ns[0] if ns else sp.zeros(3, 1)
    Sx = S.subs({s12: v[0], s13: v[1], s23: v[2]})
    nonzero = Sx != sp.zeros(3, 3)
    kills = sp.expand(Sx * C + C * Sx) == sp.zeros(3, 3)
    return (tr != 0 and len(ns) > 0 and nonzero and kills), \
        "tr(C_0) = %d != 0 but kernel dim %d: S != 0 with {S,C_0} = 0 (teeth)" \
        % (tr, len(ns))


def ck_E10(p):
    """In n=2 with tr(C_0) != 0 the ONLY solution is S = 0 (trace suffices)."""
    a, b = sp.symbols("a b", positive=True)
    C = sp.diag(a, b)
    s = sp.Symbol("s")
    S = sp.Matrix([[0, s], [-s, 0]])
    eq = sp.expand((S * C + C * S)[0, 1])
    A, _ = sp.linear_eq_to_matrix([eq], [s])
    det = A.det()
    sol = sp.solve([eq], [s], dict=True)
    return (sp.simplify(det) == a + b and sol == [{s: 0}]), \
        "n=2: determinant = tr(C_0) = a+b != 0 => S = 0 only"


def ck_E11(p):
    """Numeric PD 3x3 counterexample to the trace form (exact rationals)."""
    C, S = p["C0_num"], p["S_num"]
    anti = S * C + C * S
    trS = sp.trace(C) * S
    return (anti != trS
            and sp.expand(anti - trS) != sp.zeros(3, 3)), \
        "{S,C_0} != tr(C_0) S exactly (teeth); e.g. (1,2) entry %s vs %s" \
        % (anti[0, 1], trS[0, 1])


def ck_E12(p):
    """Instance of the iff on the concrete PD C_0: a non-symmetric W gives a
    non-symmetric {W,C_0} (teeth) and a symmetric W gives a symmetric one.
    The perturbation E_wsym feeds a SYMMETRIC weight to the teeth clause,
    which must then fail."""
    C, Wsym = p["C0_pd"], p["W_sym"]
    Wasym = Wsym if p["E_wsym"] else p["W_asym"]
    A = Wasym * C + C * Wasym
    teeth = sp.expand(A - A.T) != sp.zeros(3, 3)
    B = Wsym * C + C * Wsym
    sym_ok = sp.expand(B - B.T) == sp.zeros(3, 3)
    return teeth and sym_ok, \
        "non-symmetric W => {W,C_0} not symmetric (teeth); symmetric W => symmetric"


def ck_E13(p):
    """The C_0 used by E7/E12 is positive-definite, and is asserted not assumed."""
    C = p["C0_pd"]
    sym_ok = sp.simplify(C - C.T) == sp.zeros(3, 3)
    ev = sorted(C.eigenvals().keys())
    pos_ok = all(v.is_positive for v in ev)
    return sym_ok and pos_ok and ev == [1, 3, 5], \
        "C_0 symmetric, eigenvalues %s all positive" % (ev,)


CHECKS = [
    ("E1", ck_E1), ("E2", ck_E2), ("E3", ck_E3), ("E4", ck_E4), ("E5", ck_E5),
    ("E6", ck_E6), ("E7", ck_E7), ("E8", ck_E8), ("E9", ck_E9), ("E10", ck_E10),
    ("E11", ck_E11), ("E12", ck_E12), ("E13", ck_E13),
]
_BY = dict(CHECKS)

PERTURBATIONS = [
    ("E2 run in n=2, where the trace form DOES hold (must fire)", "E2",
     lambda p: p.__setitem__("E_dim", 2)),
    ("2x2 collapse sign flipped (E4 must fire)", "E4",
     lambda p: p.__setitem__("E_sign", -1)),
    ("E8 run on the indefinite C_0 (must fire)", "E8",
     lambda p: p.__setitem__("E_c0", "indef")),
    ("E12 fed a symmetric weight (teeth must fire)", "E12",
     lambda p: p.__setitem__("E_wsym", True)),
]


def _run(names, p):
    out = []
    for nm in names:
        try:
            ok, detail = _BY[nm](p)
        except Exception as exc:
            ok, detail = False, "raised %s: %s" % (type(exc).__name__, exc)
        out.append((nm, bool(ok), detail))
    return out


def main():
    if "--selftest" in sys.argv:
        print("self-test: each injected perturbation must make its control FAIL")
        bad = 0
        for label, name, mut in PERTURBATIONS:
            q = build_cfg()
            mut(q)
            fired = not _run([name], q)[0][1]
            print(("FIRED  " if fired else "DEAD   ") + "%-46s -> %s" % (label, name))
            if not fired:
                bad += 1
        base = _run([nm for nm, _ in CHECKS], build_cfg())
        nfail = sum(1 for _n, ok, _d in base if not ok)
        print("baseline re-run: %d checks, %d failures" % (len(base), nfail))
        print("--- selftest summary: %d perturbations, %d dead controls; "
              "baseline %d failures ---" % (len(PERTURBATIONS), bad, nfail))
        return 1 if (bad or nfail) else 0

    res = _run([nm for nm, _ in CHECKS], build_cfg())
    nfail = sum(1 for _n, ok, _d in res if not ok)
    for nm, ok, detail in res:
        print(("PASS  " if ok else "FAIL  ") + nm + "   | " + detail)
    print("--- summary: %d checks, %d failures ---" % (len(res), nfail))
    return 1 if nfail else 0


if __name__ == "__main__":
    raise SystemExit(main())