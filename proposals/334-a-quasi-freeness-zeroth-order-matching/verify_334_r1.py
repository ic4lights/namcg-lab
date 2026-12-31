#!/usr/bin/env python3
"""Verification pack for proposal 334-a-quasi-freeness-zeroth-order-matching.

Target: avenue 2 of the chain-4 head edge A.route-b.lifted-versus-prepared-
state-identification, Problem A (ass:dictionary), route-(b) sub-problem. The two
hypotheses attacked are the quasi-free/differentiable hypothesis of the prepared
state and the shared-zeroth-order (matching) hypothesis of the 327 reduction.

Deterministic; no RNG. Run under `python -I`. Two modes:

    python -I verify_334_r1.py             # main checks; exit 0 iff all green
    python -I verify_334_r1.py --selftest  # inject one error per guarded check,
                                           # assert each check FIRES (not vacuous)

Part A (corpus audit). Pins and exact records the obstruction consumes, read
from the live bytes of the pinned HEAD. Collapsed-whitespace search so
line-wrapped needles are found. A1 re-derives the appH pin from bytes.

Part B (algebraic backbone of the 327 reduction). B1 the resolvent law, B2 the
state/cut split, B3 the matching reduction (the cut factors cancel when both
states share C_0 and Xi). These are re-derived here so the gatekeeper can see
the reduction the obstruction is *about* is sound as a conditional statement;
the obstruction is about its hypotheses, not its algebra.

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
P327_R4 = os.path.join(
    REPO, "proposals", "327-a-lifted-versus-prepared-state-identification",
    "proposal-r4.md")

# The pin recorded at ledger L10494 and re-confirmed by package 333 and the
# post-333 frontier pass. Re-derived from live bytes in check A1.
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
# The obstruction consumes exactly these records; nothing else is pinned.
CORPUS_NEEDLES = [
    ("A2", APP_H,
     "The identification of this state with the state prepared by the "
     "background dynamics is not constructed here",
     "325 payload ingredient (iv): the lifted/prepared identification is "
     "explicitly NOT constructed (appH L3602-3604)."),
    ("A4", APP_H,
     "the state prepared by the half-space is the vacuum of the free fields of",
     "constant-block prepared state IS the vacuum (appH L4487-4489); the only "
     "corpus prepared-state construction at the constant block."),
    ("A5", APP_H,
     "be the covariance of the vacuum of the constant block",
     "corpus convention: C_0 is DEFINED as the constant-block vacuum "
     "covariance (appH L3096; also L2914). No derivation from the Gaussian "
     "kernel."),
    ("A6", APP_H,
     "is therefore exactly the sum of the change of the state with the cut",
     "state/cut split identity (appH L2909-2913): the algebraic backbone the "
     "327 reduction and this obstruction rest on."),
    ("A7", APP_H,
     "quasi-free with the restricted covariance",
     "the LIFTED state is quasi-free by construction (appH L3598-3600); this "
     "is the lifted side, not the prepared side."),
    ("A8", P327_R4,
     "the *identification* is part of (H2), not notation",
     "327 proposal-r4 row 14: the shared-zeroth-order identification is "
     "classified by the 327 package itself as INPUT (hypothesis), not derived."),
    ("A8b", P327_R4,
     "Constant-block *support* corpus-anchored",
     "327 row 14: only the constant-block SUPPORT is corpus-anchored; the "
     "identification is the hypothesis."),
    ("A9", APP_H,
     "do not construct the state prepared by the background dynamics",
     "both payload closers (appH L3627, L3695) record the prepared state is "
     "not constructed; count expected 2 (325 closer + 326 closer)."),
]


def check_corpus_needles():
    cache = {}
    for cid, path, needle, _why in CORPUS_NEEDLES:
        if path not in cache:
            cache[path] = read_collapsed(path)
        hay = cache[path]
        n = hay.count(norm(needle))
        expected = 2 if cid == "A9" else 1
        record(cid, n == expected,
               f"count={n} expected={expected} :: {norm(needle)[:60]}...")


def check_A10_no_vacuum_identification(hay=None):
    """Negative control: NO corpus record identifies the Gaussian kernel about
    X with the constant-block vacuum covariance. This is the precise absence
    the shared-zeroth-order hypothesis would need. Searched across the whole
    appH file; a positive count would falsify the obstruction. `hay` may be
    overridden in --selftest to inject a fake identification statement."""
    if hay is None:
        hay = read_collapsed(APP_H)
    else:
        hay = norm(hay)
    # Candidate identification statements. Each would, if present, DERIVE the
    # matching; the obstruction asserts none occurs.
    ident_phrases = [
        "the Gaussian kernel is the vacuum",
        "the Gaussian kernel equals the vacuum",
        "the restricted covariance is the vacuum",
        "the lifted state is the vacuum",
        "the lifted covariance equals the vacuum",
        "Q_{X,g} is the vacuum",
        "the Gaussian kernel about X is the vacuum",
        "the Gaussian kernel about X equals the vacuum",
    ]
    hits = []
    for p in ident_phrases:
        c = hay.count(norm(p))
        if c:
            hits.append((p, c))
    bad = hits  # every listed phrase is an identification statement
    record("A10", len(bad) == 0,
           f"identification-statement hits={hits}; bad={bad}")


# ----------------------------------------------------------------------------
# Part B: algebraic backbone (sympy)
# ----------------------------------------------------------------------------

def _coeff(mat, eps, k):
    """k-th polynomial coefficient of each entry of a Matrix, entry expanded
    first (Matrix has no .coeff; entries must be expanded before extraction)
    and simplified so structural comparison is meaningful."""
    import sympy as sp
    return mat.applyfunc(
        lambda e: sp.simplify(sp.expand(sp.expand(e).coeff(eps, k))))


def check_B1(corrupt=False):
    """Resolvent law: d/deps (M_0 + eps V)^{-1}|_0 = -Q_0 V Q_0. Verified as
    the exact statement that (M_0+eps V)(Q_0 - eps Q_0 V Q_0) - I is O(eps^2):
    its O(eps^0) and O(eps^1) coefficients vanish and its O(eps^2) coefficient
    is -V Q_0 V Q_0. Generic symbolic matrices; no specialization."""
    import sympy as sp
    n = 2
    eps = sp.Symbol("eps")
    M = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"M{i}{j}"))
    V = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"V{i}{j}"))
    Q = M.inv()
    sign = -1 if corrupt else 1
    cand = Q - sign * eps * Q * V * Q
    resid = sp.expand((M + eps * V) * cand - sp.eye(n))
    c0 = _coeff(resid, eps, 0)
    c1 = _coeff(resid, eps, 1)
    c2 = _coeff(resid, eps, 2)
    zero = sp.zeros(n, n)
    ok0 = c0 == zero
    ok1 = c1 == zero
    ok2 = all(sp.simplify((c2 + V * Q * V * Q)[i, j]) == 0
              for i in range(n) for j in range(n))
    record("B1", bool(ok0 and ok1 and ok2),
           f"O(eps^0) coeff=0:{bool(ok0)}; O(eps^1) coeff=0 (resolvent "
           f"law):{bool(ok1)}; O(eps^2) coeff==-VQ0VQ0:{bool(ok2)}; "
           f"corrupt={corrupt}")


def check_B2(corrupt=False):
    """State/cut split: d/deps[O^T C O]|_0 = dC/ds|_0 + [C_0, Xi] for
    O = exp(eps Xi), Xi antisymmetric, C = C_0 + eps dC, C_0,dC symmetric.
    Verified to first order on generic symbolic matrices."""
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
    target = dC + (C0 * Xi - Xi * C0)
    zero = sp.zeros(n, n)
    ok = all(sp.simplify((first_order - target)[i, j]) == 0
             for i in range(n) for j in range(n))
    record("B2", bool(ok),
           f"d/deps[O^T C O]|_0 == dC + [C0,Xi]; residual zero={bool(ok)}; "
           f"corrupt={corrupt}")


def check_B3(corrupt=False):
    """Matching reduction: with both states sharing C_0 and Xi, the cut factor
    [C_0,Xi] is the SAME matrix for both, so it cancels in the difference of
    the two first-order restricted covariances; the identification reduces to
    matching the state-change factors dC^lift = dC^prep. `corrupt` gives the
    prep state a DIFFERENT C_0, so the cut no longer cancels (teeth: the shared
    C_0 hypothesis is load-bearing)."""
    import sympy as sp
    n = 2
    C0 = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"C{i}{j}"))
    C0 = (C0 + C0.T) / 2
    Xi = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"X{i}{j}"))
    Xi = (Xi - Xi.T) / 2
    dCl = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"L{i}{j}"))
    dCp = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"P{i}{j}"))
    cut = C0 * Xi - Xi * C0
    lift_first = dCl + cut
    if corrupt:
        C0p = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"K{i}{j}"))
        C0p = (C0p + C0p.T) / 2
        prep_cut = C0p * Xi - Xi * C0p  # different C_0 -> different cut
    else:
        prep_cut = cut
    prep_first = dCp + prep_cut
    diff = sp.expand(lift_first - prep_first)
    target = dCl - dCp
    zero = sp.zeros(n, n)
    ok_cancel = all(sp.simplify((diff - target)[i, j]) == 0
                    for i in range(n) for j in range(n))
    record("B3", bool(ok_cancel),
           f"shared-cut cancellation lift_first-prep_first == dCl-dCp "
           f"holds={bool(ok_cancel)}; corrupt={corrupt}")


# ----------------------------------------------------------------------------
# Runner
# ----------------------------------------------------------------------------

def run_main():
    check_A1()
    check_corpus_needles()
    check_A10_no_vacuum_identification()
    check_B1()
    check_B2()
    check_B3()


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
    for cid in ["A2", "A4", "A5", "A6", "A7", "A8", "A8b", "A9"]:
        orig = [t for t in CORPUS_NEEDLES if t[0] == cid][0]

        def setup(cid=cid, orig=orig):
            i = [k for k, t in enumerate(CORPUS_NEEDLES) if t[0] == cid][0]
            CORPUS_NEEDLES[i] = (cid, orig[1], "ZZZ_ABSENT_TOKEN_ZZZ", orig[3])

        def teardown(cid=cid, orig=orig):
            i = [k for k, t in enumerate(CORPUS_NEEDLES) if t[0] == cid][0]
            CORPUS_NEEDLES[i] = orig

        expect_fire(cid, check_corpus_needles, setup=setup, teardown=teardown)

    # A10 negative control: inject a fake identification statement via hay.
    expect_fire("A10",
                lambda: check_A10_no_vacuum_identification(
                    hay="... the Gaussian kernel is the vacuum covariance ..."))

    # B1/B2/B3: corrupt flags flip the algebraic sign / transpose / shared C_0.
    expect_fire("B1", lambda: check_B1(corrupt=True))
    expect_fire("B2", lambda: check_B2(corrupt=True))
    expect_fire("B3", lambda: check_B3(corrupt=True))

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
        fails = report("verify_334_r1")
        sys.exit(1 if fails else 0)