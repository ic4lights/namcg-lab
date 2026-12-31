#!/usr/bin/env python3
"""Verification pack for proposal 335-a-cut-level-identification-sub-lemma.

Target: avenue 1 of the chain-4 head edge
A.route-b.lifted-versus-prepared-state-identification, Problem A
(ass:dictionary), route-(b) sub-problem. The attacked object is the XI clause of
the third 327 hypothesis (shared cut): whether the prepared state in the Darboux
class shares the lifted cut dressing, i.e. whether its cut-change part
[C_0, Xi] equals the lifted cut-change part.

Deterministic; no RNG. Run under `python -I`. Two modes:

    python -I verify_335_r1.py             # main checks; exit 0 iff all green
    python -I verify_335_r1.py --selftest  # inject one error per guarded check,
                                           # assert each check FIRES (not vacuous)

Part A (corpus audit). Pins and exact records the analysis consumes, read from
the live bytes of the pinned HEAD. Collapsed-whitespace search so line-wrapped
needles are found. A1 re-derives the appH pin from bytes.

Part B (algebraic content of the Xi clause).
  B1  the state/cut split d/deps[O^T C O]|_0 = dC + [C_0, Xi] (the backbone the
      whole reduction rests on; re-verified here so the gatekeeper sees the
      object the obstruction is *about* is sound as a conditional statement).
  B2  orbit invariance of the relabelling Jacobian density:
      div(theta_0 d lambda) = theta_0^{mu nu} partial_mu partial_nu lambda = 0,
      the contraction of an antisymmetric theta_0 with the symmetric Hessian.
      This is the corpus record appH L3653-3655 and it is WHY the density W
      clause is orbit-independent while the Xi clause is not.
  B3  the cut-change part [C_0, Xi] is SYMMETRIC (C_0 symmetric, Xi
      antisymmetric), so it is a valid covariance change and the split is
      consistent; teeth: a symmetric Xi makes it antisymmetric.
  B4  shared-Xi cancellation: with both states sharing C_0 and Xi the cut part
      [C_0, Xi] is the SAME matrix for both and cancels; teeth: a DIFFERENT Xi
      on the prepared side leaves a nonzero residual, showing the shared-Xi
      hypothesis is load-bearing for the Xi clause.

Every guarded check carries an injected positive control in --selftest mode
proving it fires. Symbolic output is a check, not a proof.
"""
import hashlib
import os
import re
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", ".."))
APP_H = os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex")

# The pin recorded at ledger L10581 and re-confirmed by packages 333 and 334.
# Re-derived from live bytes in check A1.
PIN_BYTES = 1820239
PIN_SHA16 = "360180a3619eddab"

RESULTS = []  # list of (name, passed, detail)


def norm(s):
    return re.sub(r"\s+", " ", s)


def read_collapsed(path):
    with open(path, encoding="utf-8") as f:
        return norm(f.read())


def record(name, passed, detail):
    RESULTS.append((name, bool(passed), detail))


# ----------------------------------------------------------------------------
# Part A: corpus audit
# ----------------------------------------------------------------------------

def check_A1():
    """appH pin re-derived from live bytes."""
    with open(APP_H, "rb") as f:
        b = f.read()
    sha16 = hashlib.sha256(b).hexdigest()[:16]
    nb = len(b)
    crlf = b.count(b"\r\n")
    bare_lf = b.count(b"\n") - crlf
    ok = (sha16 == PIN_SHA16 and nb == PIN_BYTES and crlf == 10981 and bare_lf == 0)
    record("A1", ok,
           f"bytes={nb} sha256_16={sha16} CRLF={crlf} bareLF={bare_lf} "
           f"(expected {PIN_BYTES}/{PIN_SHA16}/10981/0)")


# Needle table. Each entry: (check_id, file, needle, why).
# The analysis consumes exactly these records; nothing else is pinned.
CORPUS_NEEDLES = [
    ("A2", APP_H,
     "The identification of this state with the state prepared by the "
     "background dynamics is not constructed here",
     "325 payload ingredient (iv): the lifted/prepared identification is "
     "explicitly NOT constructed (appH L3602-3604). This is the corpus absence "
     "that gates the Xi clause: the prepared state whose cut dressing is to be "
     "identified does not exist in the corpus."),
    ("A3", APP_H,
     "do not construct the state prepared by the background dynamics",
     "both payload closers (appH L3627, L3695) record the prepared state is "
     "not constructed; count expected 2 (325 closer + 326 closer)."),
    ("A4", APP_H,
     "the state prepared by the half-space is the vacuum of the free fields of",
     "constant-block prepared state IS the vacuum (appH L4487-4489); the only "
     "corpus prepared-state construction at the constant block, and the corpus "
     "own bridge the 325 lift reduces to."),
    ("A5", APP_H,
     "be the covariance of the vacuum of the constant block",
     "corpus convention: C_0 is DEFINED as the constant-block vacuum "
     "covariance (appH L3096). The cut-change part [C_0,Xi] is built from it."),
    ("A6", APP_H,
     "is therefore exactly the sum of the change of the state with the cut",
     "state/cut split identity (appH L2909-2913): the algebraic backbone the "
     "327 reduction and the Xi-clause analysis rest on."),
    ("A7", APP_H,
     "quasi-free with the restricted covariance",
     "the LIFTED state is quasi-free by construction (appH L3598-3600); this "
     "is the lifted side, not the prepared side."),
    ("A8", APP_H,
     "the resulting cut depends on the representative",
     "orbit representative freedom of the cut (appH L3643): the cut dressing "
     "Xi is representative-dependent. This is the structural complication the "
     "Xi clause carries that the density clause does not."),
    ("A9", APP_H,
     "the Jacobian density of the relabelling at first order is",
     "orbit-invariance of the relabelling Jacobian density (appH L3653-3655): "
     "div(theta_0 d lambda)=0 by antisymmetry of theta_0 against the Hessian. "
     "The density W clause is orbit-independent; verified algebraically in B2."),
    ("A10", APP_H,
     "the two do not meet the item by themselves",
     "the ceiling (appH L3719-3721): neither route-(b) sub-problem is part of "
     "the statement of ass:dictionary, so even a full derivation of the Xi "
     "clause would not close Problem A."),
]


def check_corpus_needles():
    cache = {}
    for cid, path, needle, _why in CORPUS_NEEDLES:
        if path not in cache:
            cache[path] = read_collapsed(path)
        hay = cache[path]
        n = hay.count(norm(needle))
        expected = 2 if cid == "A3" else 1
        record(cid, n == expected,
               f"count={n} expected={expected} :: {norm(needle)[:58]}...")


# ----------------------------------------------------------------------------
# Part B: algebraic content of the Xi clause (sympy)
# ----------------------------------------------------------------------------

def _coeff(mat, eps, k):
    """k-th polynomial coefficient of each entry of a Matrix. The entry is
    expanded FIRST and the coefficient extracted element-wise, then simplified,
    so structural comparison is meaningful. NOTE (334 gatekeeper F3): the output
    of sp.expand is an ImmutableDenseMatrix whose matrix-level .coeff SILENTLY
    returns 0 (a vacuous-green trap); this helper never touches that form - it
    applies a scalar .coeff to each expanded ENTRY."""
    import sympy as sp
    return mat.applyfunc(
        lambda e: sp.simplify(sp.expand(sp.expand(e).coeff(eps, k))))


def check_B1(corrupt=False):
    """State/cut split: d/deps[O^T C O]|_0 = dC/ds|_0 + [C_0, Xi] for
    O = exp(eps Xi) truncated to first order O = I + eps Xi (harmless at first
    order, 334 F4), Xi antisymmetric, C = C_0 + eps dC, C_0, dC symmetric.
    Generic symbolic matrices; no specialization. `corrupt` uses the WRONG
    transpose O^T = I + eps Xi (as if Xi were symmetric), which yields the
    anticommutator {C_0, Xi} instead of the commutator [C_0, Xi] - the teeth
    showing antisymmetry of Xi is load-bearing."""
    import sympy as sp
    n = 3
    eps = sp.Symbol("eps")
    C0 = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"C{i}{j}"))
    C0 = (C0 + C0.T) / 2  # symmetric
    dC = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"D{i}{j}"))
    dC = (dC + dC.T) / 2  # symmetric
    Xi = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"X{i}{j}"))
    Xi = (Xi - Xi.T) / 2  # antisymmetric
    C = C0 + eps * dC
    O = sp.eye(n) + eps * Xi               # first-order exp(eps Xi)
    OT = sp.eye(n) + eps * Xi if corrupt else sp.eye(n) - eps * Xi
    expr = sp.expand(OT * C * O)
    first_order = _coeff(expr, eps, 1)
    target = dC + (C0 * Xi - Xi * C0)      # dC + [C_0, Xi]
    zero = sp.zeros(n, n)
    ok = all(sp.simplify((first_order - target)[i, j]) == 0
             for i in range(n) for j in range(n))
    record("B1", bool(ok),
           f"d/deps[O^T C O]|_0 == dC + [C0,Xi]; residual zero={bool(ok)}; "
           f"corrupt={corrupt}")


def check_B2(corrupt=False):
    """Orbit invariance of the relabelling Jacobian density:
    div(theta_0 d lambda) = sum_{mu,nu} theta_0^{mu nu} partial_mu partial_nu
    lambda = 0, because theta_0 is antisymmetric and the Hessian of lambda is
    symmetric (Schwarz). Verified for a generic antisymmetric theta_0 and a
    generic smooth lambda (polynomial), in the physical dimension n=4.
    `corrupt` replaces theta_0 by a SYMMETRIC tensor, whose contraction with the
    symmetric Hessian is generically nonzero - the teeth showing the
    antisymmetry of theta_0 is what makes the density orbit-invariant."""
    import sympy as sp
    n = 4
    x = sp.symbols("x0:%d" % n)
    # generic smooth lambda (polynomial), Hessian has nonzero entries
    lam = x[0]**3 + x[0] * x[1]**2 + x[1] * x[2] + x[2]**2 * x[3]
    H = sp.Matrix(n, n, lambda i, j: sp.diff(lam, x[i], x[j]))
    # Hessian is symmetric (Schwarz); confirm before contracting
    hsym = all(sp.simplify((H[i, j] - H[j, i])) == 0
               for i in range(n) for j in range(n))
    if corrupt:
        # symmetric tensor (corrupt): breaks the antisymmetry of theta_0
        T = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"S{min(i, j)}{max(i, j)}"))
    else:
        # generic antisymmetric theta_0 with independent symbolic entries
        T = sp.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                s = sp.Symbol(f"th{i}{j}")
                T[i, j] = s
                T[j, i] = -s
    contraction = sp.simplify(
        sum(T[i, j] * H[i, j] for i in range(n) for j in range(n)))
    # The check verifies the physical claim: the contraction vanishes (orbit
    # invariance of the Jacobian density). It holds for a generic antisymmetric
    # theta_0; the corrupt symmetric tensor violates it, so the check FAILS and
    # the control fires. The corrupt flag changes the input tensor only, not
    # this logic (consistent with B1/B3/B4).
    ok = (contraction == 0) and hsym
    record("B2", bool(ok),
           f"Hessian symmetric={hsym}; contraction div(theta_0 d lambda)="
           f"{contraction}; corrupt={corrupt}")


def check_B3(corrupt=False):
    """The cut-change part [C_0, Xi] is SYMMETRIC when C_0 is symmetric and Xi
    is antisymmetric, so it is a valid (symmetric) covariance change and the
    state/cut split is consistent: ([C_0,Xi])^T = [C_0,Xi]. `corrupt` uses a
    SYMMETRIC Xi, for which [C_0, Xi] is antisymmetric - the teeth showing the
    antisymmetry of Xi (appH L2902) is what makes the cut part a covariance."""
    import sympy as sp
    n = 3
    C0 = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"C{i}{j}"))
    C0 = (C0 + C0.T) / 2  # symmetric
    Xi = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"X{i}{j}"))
    Xi = (Xi + Xi.T) / 2 if corrupt else (Xi - Xi.T) / 2
    cut = C0 * Xi - Xi * C0  # [C_0, Xi]
    cut_T = cut.T
    ok = all(sp.simplify((cut_T - cut)[i, j]) == 0
             for i in range(n) for j in range(n))
    record("B3", bool(ok),
           f"[C_0,Xi] symmetric={bool(ok)}; corrupt(symmetric Xi)={corrupt}")


def check_B4(corrupt=False):
    """Shared-Xi cancellation: the first-order restricted covariance of each
    state is dC + [C_0, Xi] (cut part built from the lifted one-particle data).
    With both states sharing C_0 and Xi the cut part is the SAME matrix for both
    and cancels in the difference, leaving dCl - dCp (the state-change factors).
    `corrupt` gives the PREPARED state a DIFFERENT Xi, so the cut no longer
    cancels and a residual [C_0, Xi - Xi_p] != 0 remains - the teeth showing the
    shared-Xi hypothesis (the Xi clause of (H3)) is load-bearing."""
    import sympy as sp
    n = 2
    C0 = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"C{i}{j}"))
    C0 = (C0 + C0.T) / 2  # symmetric
    Xi = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"X{i}{j}"))
    Xi = (Xi - Xi.T) / 2  # antisymmetric
    dCl = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"L{i}{j}"))
    dCl = (dCl + dCl.T) / 2
    dCp = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"P{i}{j}"))
    dCp = (dCp + dCp.T) / 2
    cut = C0 * Xi - Xi * C0
    lift_first = dCl + cut
    if corrupt:
        Xi_p = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"Y{i}{j}"))
        Xi_p = (Xi_p - Xi_p.T) / 2  # different antisymmetric Xi
        prep_cut = C0 * Xi_p - Xi_p * C0
    else:
        prep_cut = cut
    prep_first = dCp + prep_cut
    diff = sp.expand(lift_first - prep_first)
    target = dCl - dCp
    ok = all(sp.simplify((diff - target)[i, j]) == 0
             for i in range(n) for j in range(n))
    record("B4", bool(ok),
           f"shared-Xi cancellation lift_first-prep_first == dCl-dCp "
           f"holds={bool(ok)}; corrupt(different Xi)={corrupt}")


# ----------------------------------------------------------------------------
# Runner
# ----------------------------------------------------------------------------

def run_main():
    check_A1()
    check_corpus_needles()
    check_B1()
    check_B2()
    check_B3()
    check_B4()


def report(label):
    n_pass = sum(1 for _, p, _ in RESULTS if p)
    n_fail = len(RESULTS) - n_pass
    for name, passed, detail in RESULTS:
        print(f"[{'PASS' if passed else 'FAIL'}] {name}: {detail}")
    print(f"--- {label}: {len(RESULTS)} checks, {n_fail} failures ---")
    return n_fail


# ----------------------------------------------------------------------------
# Selftest: inject one error per guarded check, assert it FIRES.
# ----------------------------------------------------------------------------

def run_selftest():
    fired = 0
    total = 0

    def expect_fire(name, run, setup=None, teardown=None):
        nonlocal fired, total
        total += 1
        RESULTS.clear()
        if setup:
            setup()
        try:
            run()
        finally:
            if teardown:
                teardown()
        failed = [r[0] for r in RESULTS if not r[1]]
        if failed:
            fired += 1
            print(f"[CTRL] {name} FIRED -> {[f for f in failed]} FAIL as "
                  f"expected")
        else:
            print(f"[CTRL] {name} DEAD CONTROL -> check did not fire")

    # A1: corrupt the expected pin.
    orig_pin = PIN_SHA16
    expect_fire("A1", check_A1,
                setup=lambda: globals().__setitem__("PIN_SHA16",
                                                    "0000000000000000"),
                teardown=lambda: globals().__setitem__("PIN_SHA16", orig_pin))

    # Corpus needles: one control each; replace the needle with an absent token.
    for cid in ["A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10"]:
        orig = [t for t in CORPUS_NEEDLES if t[0] == cid][0]

        def setup(cid=cid, orig=orig):
            i = [k for k, t in enumerate(CORPUS_NEEDLES) if t[0] == cid][0]
            CORPUS_NEEDLES[i] = (cid, orig[1], "ZZZ_ABSENT_TOKEN_ZZZ", orig[3])

        def teardown(cid=cid, orig=orig):
            i = [k for k, t in enumerate(CORPUS_NEEDLES) if t[0] == cid][0]
            CORPUS_NEEDLES[i] = orig

        expect_fire(cid, check_corpus_needles, setup=setup, teardown=teardown)

    # B1/B2/B3/B4: corrupt flags flip the algebra (wrong transpose / symmetric
    # theta_0 / symmetric Xi / different Xi).
    expect_fire("B1", lambda: check_B1(corrupt=True))
    expect_fire("B2", lambda: check_B2(corrupt=True))
    expect_fire("B3", lambda: check_B3(corrupt=True))
    expect_fire("B4", lambda: check_B4(corrupt=True))

    dead = total - fired
    print(f"--- selftest summary: {total} perturbations, {fired} fired; "
          f"{dead} dead ---")
    return dead


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        dead = run_selftest()
        # baseline must be green after selftest restores state
        RESULTS.clear()
        run_main()
        base_fail = report("baseline after selftest")
        sys.exit(1 if (dead or base_fail) else 0)
    else:
        run_main()
        fails = report("verify_335_r1")
        sys.exit(1 if fails else 0)