#!/usr/bin/env python3
"""Verification pack for proposal 335-a-cut-level-identification-sub-lemma, ROUND 2.

Target: avenue 1 of the chain-4 head edge
A.route-b.lifted-versus-prepared-state-identification, Problem A
(ass:dictionary), route-(b) sub-problem. The attacked object is the Xi clause of
the third 327 hypothesis (shared cut): whether the prepared state in the Darboux
class shares the lifted cut dressing, i.e. whether its cut-change part
[C_0, Xi] equals the lifted cut-change part.

Round 2 applies the gatekeeper review-r1 findings F1-F8. It ships NO new physics
and NO new assumption: every change is a re-labelling, a re-scoping, or a pin of
a record the corpus / the accepted prior packages already contain.

    python -I verify_335_r2.py             # main checks; exit 0 iff all green
    python -I verify_335_r2.py --selftest  # inject one error per guarded check,
                                           # assert each check FIRES (not vacuous)

Deterministic; no RNG. Run under `python -I`.

WHAT CHANGED FROM verify_335_r1.py (r1 files are kept byte-intact alongside)

  Part A (corpus audit) - r1's A1-A10 are preserved; A6's needle is EXTENDED per
  F6 to carry "1_R(J)" so the pack can detect the drift the r1 needle missed.
  New needles pin every record the r2 corrections cite:
    A11-A22  F2 - the S_h selection record (appH L2266, L2278, L2279, L2280,
              L2289, L2292, L2295-2296, L2445, L2446, L3659-3661).
    A23      F1 - the lift section's analogy appeal ("as at the constant block",
              appH L3600-3602), the ONLY corpus link between the lifted cut and
              the constant-block Xi.
    A24-A25  F4 - theta_0 is fixed (constant) in the Darboux class (L2241), and
              the corpus justifies div(theta_0 partial lambda)=0 by the Hessian
              half ALONE (L3654-3655).
    A26-A27  F8 - div(theta_0 b) = (1/2) theta_0 F and the induced density
              (appH L3657-3659, L3596-3597).
    A28      F1 - ABSENCE check: the symbols Xi, O_epsilon and alpha_epsilon
              occur nowhere in appH L3540-3740, while all three occur in the
              constant-block slice range L2895-2935. Control flips the range.
    A29-A31  F5 - the scoped `prepared` sweep (19 occurrences over 30 chapter
              files; 18 appH + 1 ch03), the two r1 anchors L6853/L7113 are scope
              closers carrying no `prepared`, the nine real records do, and the
              string "lifted cut algebra" occurs nowhere in chapters/ (the 327
              DRAFT was never integrated).
  Part B (algebra) - r1's B1, B2, B3 are preserved VERBATIM (B2's corrupt tooth
              is the same non-vanishing polynomial the gatekeeper reproduced term
              for term at review-r1 T12). r1's B4 is REPLACED by B4+B5 per F7,
              and four checks are added:
    B4  F7 - the full 327 model cut-side factor DERIVED from P_e = M_e O_e
              (M_e = I + eps W symmetric W; O_e = I + eps Xi antisymmetric Xi):
              the eps-coefficient of P_e^T C_e P_e is dC + [C_0,Xi] + {W,C_0}.
              Control drops the density factor.
    B5  F7 - the model-level cancellation, with teeth for a differing density
              (residual -{W-W',C_0}) and a differing generator
              (residual [C_0,Xi-Xi']). Two controls.
    B6  F4 - the FULL divergence div(theta_0 partial lambda): zero for constant
              theta_0; for x-dependent theta_0 the Hessian half is still zero but
              the first term is generically nonzero. Control makes the
              x-dependent case constant.
    B7  review-r1 T1/T2 - the split with NO symmetry imposed,
              dC + Xi^T C_0 + C_0 Xi, and its collapse to dC + [C_0,Xi] exactly
              when Xi^T + Xi = 0 (residual (Xi^T+Xi) C_0). Control leaves Xi
              general in the collapse step.
  Part C (record audit, NEW) - pins the prior records the r2 corrections cite,
              so the corrections themselves are auditable: 327 proposal-r1.md
              L203-204 (F3), 327 proposal-r4.md rows 6-7-10-11-13-15-17 and the
              DRAFT (F1, F3, F7, F8, and the spelling-gap headline), 333
              proposal-r2.md (F3, and the (S)/(D-1) branch spelling), and the
              ledger's (S)/(D-2) branch text. C18/C19 are the spelling-gap
              negative pins: "representative" occurs ZERO times in both 327
              records while "lifted cut algebra" occurs 7 and 4 times.

Coefficient extraction is element-wise after expand (_coeff), never the
matrix-level .coeff form (334 gatekeeper F3: ImmutableDenseMatrix.coeff silently
returns 0, a vacuous-green trap). The first-order truncation O = I + eps Xi is
harmless for a first-order statement (334 F4). Every guarded check carries an
injected positive control that fires. Symbolic output is a check, not a proof.
"""
import glob
import hashlib
import os
import re
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", ".."))
APP_H = os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex")
CH_DIR = os.path.join(REPO, "chapters")
P327 = os.path.join(REPO, "proposals",
                    "327-a-lifted-versus-prepared-state-identification")
R327_1 = os.path.join(P327, "proposal-r1.md")
R327_4 = os.path.join(P327, "proposal-r4.md")
R333_2 = os.path.join(REPO, "proposals",
                      "333-a-prepared-state-first-order-derivative",
                      "proposal-r2.md")
LEDGER = os.path.join(REPO, "reports", "ledger.md")

# The pin recorded at ledger L10581, re-confirmed by packages 333 and 334 and
# re-derived from live bytes by the gatekeeper at review-r1. Checked by A1.
PIN_BYTES = 1820239
PIN_SHA16 = "360180a3619eddab"
PIN_CRLF = 10981

# F1: the Darboux-lift section and the constant-block slice range that does carry
# the generator symbol. Absence in the first, presence in the second.
LIFT_RANGE = (3540, 3740)
XI_RANGE = (2895, 2935)
LIFT_SYMBOLS = (("Xi", r"\Xi"), ("O_eps", r"O_\epsilon"),
                ("alpha_eps", r"alpha_\epsilon"))

# F5: the scoped sweep constants, re-derived from live bytes by A29/A30.
SWEEP_WORD = "prepared"
SWEEP_TOTAL = 19
SWEEP_APPH = "appH-microscopic-proofs.tex"
SWEEP_APPH_N = 18
SWEEP_CH03 = "ch03-matrix-action.tex"
SWEEP_CH03_N = 1
SWEEP_FILES = 30
CLOSER_LINES = (6853, 7113)          # r1 cited these as state anchors (F5)
RECORD_LINES = (6800, 6802, 6831, 6843, 6847,
                7094, 7100, 7118, 7143)   # the records that do carry the word
UNINTEGRATED = "lifted cut algebra"  # 327 DRAFT vocabulary; absent from chapters/

RESULTS = []  # list of (name, passed, detail)


def norm(s):
    return re.sub(r"\s+", " ", s)


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def read_collapsed(path):
    return norm(read_text(path))


def read_lines(path):
    return read_text(path).replace("\r\n", "\n").split("\n")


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
    ok = (sha16 == PIN_SHA16 and nb == PIN_BYTES
          and crlf == PIN_CRLF and bare_lf == 0)
    record("A1", ok,
           f"bytes={nb} sha256_16={sha16} CRLF={crlf} bareLF={bare_lf} "
           f"(expected {PIN_BYTES}/{PIN_SHA16}/{PIN_CRLF}/0)")


# Needle table. Each entry: (check_id, path, needle, expected_count, why).
# The analysis consumes exactly these records; nothing else is pinned.
CORPUS_NEEDLES = [
    ("A2", APP_H,
     "The identification of this state with the state prepared by the "
     "background dynamics is not constructed here", 1,
     "325 payload ingredient (iv): the lifted/prepared identification is "
     "explicitly NOT constructed (appH L3602-3604). The PRIMARY corpus absence "
     "that gates the Xi clause (unchanged from r1)."),
    ("A3", APP_H,
     "do not construct the state prepared by the background dynamics", 2,
     "both payload closers (appH L3627, L3695) record the prepared state is "
     "not constructed; count expected 2 (325 closer + 326 closer)."),
    ("A4", APP_H,
     "the state prepared by the half-space is the vacuum of the free fields of", 1,
     "constant-block prepared state IS the vacuum (appH L4487-4489); the only "
     "corpus prepared-state construction at the constant block."),
    ("A5", APP_H,
     "be the covariance of the vacuum of the constant block", 1,
     "corpus convention: C_0 is DEFINED as the constant-block vacuum covariance "
     "(appH L3096). The cut-change part [C_0,Xi] is built from it."),
    ("A6", APP_H,
     r"is therefore exactly the sum of the change of the state with the cut "
     r"\(1_R(J)\) held fixed and the change of the cut with the state held fixed",
     1,
     "state/cut split identity (appH L2913). EXTENDED from r1 per F6: the r1 "
     "needle stopped before the parenthetical and so could not detect the "
     "dropped 1_R(J); this needle pins the full sentence, including 1_R(J)."),
    ("A7", APP_H,
     "quasi-free with the restricted covariance", 1,
     "the LIFTED state is quasi-free by construction (appH L3598-3600); this is "
     "the lifted side, not the prepared side."),
    ("A8", APP_H,
     "the resulting cut depends on the representative", 1,
     "orbit representative freedom of the cut (appH L3642-3643). The record the "
     "327 spelling-gap headline is about."),
    ("A9", APP_H,
     "the Jacobian density of the relabelling at first order is", 1,
     "orbit-invariance of the relabelling Jacobian density (appH L3653-3655)."),
    ("A10", APP_H,
     "the two do not meet the item by themselves", 1,
     "the ceiling (appH L3719-3721): neither route-(b) sub-problem is part of "
     "the statement of ass:dictionary."),
    # ---- F2: the S_h selection record (appH L2240-2300, L2440-2446) ----
    ("A11", APP_H,
     r"For square-integrable \(A\) and \(\partial G\) its minimiser is unique", 1,
     "F2: the S_h-minimiser is UNIQUE at first order for square-integrable A "
     "and partial G (appH L2266) - a canonical orbit representative IS on the "
     "record, so r1's 'a gauge-fixing the corpus does not supply' was wrong."),
    ("A12", APP_H,
     r"so to first order \(Y-X\) depends on \(A\) only through \(F\)", 1,
     "F2: the selected tuple depends on A only through the curvature F (appH "
     "L2278), i.e. gauge-invariantly at first order."),
    ("A13", APP_H,
     r"it is unchanged under \(A\mapsto A+\partial\lambda\) and vanishes when "
     r"\(C\) is constant.", 1,
     "F2: the selection is unchanged under the orbit shift A -> A + partial "
     "lambda (appH L2278) - the gauge-invariance the r1 package missed."),
    ("A14", APP_H,
     "The minimiser depends on \\(h\\): two positive-definite forms give "
     "different tuples in general.", 1,
     "F2 recorded defect 2: the minimiser depends on the auxiliary form h "
     "(appH L2279)."),
    ("A15", APP_H,
     "and the selection by a minimum fails.", 1,
     "F2 recorded defect 3: the selection by a minimum FAILS for the Lorentzian "
     "form, K indefinite (appH L2280)."),
    ("A16", APP_H,
     r"Its joint projections are \(1_{\sigma^{-1}(R)}(J^Y)\), so it gives the "
     r"cuts of \(Y\) with relabelled regions.", 1,
     "F2 mechanism: the lifted cut IS the joint projection of the dressing of "
     "the SELECTED tuple (appH L2289) - the corpus's own statement of why the "
     "cut depends on the representative, and the companion to L3577."),
    ("A17", APP_H,
     r"and the cut to its image under \(\mathrm{Ad}_U\).", 1,
     "F2: the cut is EQUIVARIANT, not invariant - it goes to its Ad_U image "
     "(appH L2292)."),
    ("A18", APP_H,
     r"The positive-definite form \(h\) and the selection by \(S_h\) are inputs.",
     1,
     "F2 recorded defect 1: h and the S_h selection are INPUTS (appH L2295), "
     "not derived from the matrix theory."),
    ("A19", APP_H,
     "They do not derive the selection from the matrix theory", 1,
     "F2 recorded defect 1, continued (appH L2296): the selection is not "
     "derived from the matrix theory and existence/uniqueness beyond first "
     "order is not proved."),
    ("A20", APP_H,
     r"the selection by \(S_h\) is the gauge in which the Faddeev--Popov "
     r"operator is symmetric", 1,
     "F2: the corpus explicitly CALLS the selection a gauge (appH L2445) - the "
     "gauge-fixing r1 said was absent."),
    ("A21", APP_H,
     "gauge copies away from the first-order minimiser", 1,
     "F2 recorded defect 4: gauge copies away from the first-order minimiser "
     "are not treated (appH L2446)."),
    ("A22", APP_H,
     r"canonicity --- to first order the selected tuple depends on \(A\) only "
     r"through the curvature \(F\) --- and not constructibility.", 1,
     "F2: the corpus's own answer to the representative question, inside the "
     "very paragraph quoted for L3642-3643 (appH L3659-3661): the selection "
     "inputs buy canonicity and NOT constructibility."),
    # ---- F1: the analogy appeal is the ONLY corpus link ----
    ("A23", APP_H,
     "as at the constant block, for covariances differentiable in", 1,
     "F1: the lift section says the lifted state's first-order change splits "
     "'as at the constant block' (appH L3600-3602) - an APPEAL TO ANALOGY, not "
     "a construction of a cut-dressing generator for the lift."),
    # ---- F4: the constancy hypothesis behind the divergence record ----
    ("A24", APP_H,
     r"this fixes \(\theta_0\), since a nonzero multiple of the identity is not",
     1,
     "F4: in the Darboux class theta_0 is FIXED, i.e. constant (appH L2241). "
     "This is the hypothesis that makes the first term of "
     "div(theta_0 partial lambda) vanish; r1 did not record it."),
    ("A25", APP_H,
     r"orbit-invariant, \(\operatorname{div}(\theta_0\partial\lambda)=0\) by", 1,
     "F4: the corpus justifies the orbit invariance 'by antisymmetry of "
     "theta_0 against the Hessian of lambda' (appH L3654-3655) - it names the "
     "Hessian half ONLY, which is exactly what r1's B2 tested."),
    # ---- F8: the W half of C4 is already established ----
    ("A26", APP_H,
     r"\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F", 1,
     "F8: the first-order Jacobian of the relabelling equals (1/2) theta_0 F "
     "(appH L3657), determined by the background curvature alone."),
    ("A27", APP_H,
     "one-particle space of the lifted algebra is the graph restriction of the "
     "constant-block one-particle space with the induced density", 1,
     "F8: W is one-particle-space data of the lifted algebra (appH L3596-3597), "
     "the corpus anchor for 327 row 10."),
]


def check_corpus_needles():
    cache = {}
    for cid, path, needle, expected, _why in CORPUS_NEEDLES:
        if path not in cache:
            cache[path] = read_collapsed(path)
        n = cache[path].count(norm(needle))
        record(cid, n == expected,
               f"count={n} expected={expected} :: {norm(needle)[:58]}...")


def check_A28(corrupt=False):
    """F1 ABSENCE: the generator symbols do not occur in the lift section.

    appH L3540-3740 contains none of Xi, O_epsilon, alpha_epsilon, while the
    constant-block slice range L2895-2935 contains all three (13, 9 and 3
    occurrences). This is the mechanical form of the F1 finding: the L2902 Xi
    belongs to the constant-block slice analysis for modes with b_2 = 0, where
    the cut is 1_R(J) and O_epsilon = exp(epsilon Xi); the corpus never names a
    generator for the LIFTED cut 1_{sigma^{-1}(R)}(J^Y).
    `corrupt` searches the slice range instead, proving the search is not
    vacuous (the same code finds the symbols where they exist)."""
    lo, hi = XI_RANGE if corrupt else LIFT_RANGE
    lines = read_lines(APP_H)
    rng = "\n".join(lines[lo - 1:hi])
    counts = {name: rng.count(tok) for name, tok in LIFT_SYMBOLS}
    ok = all(v == 0 for v in counts.values())
    record("A28", ok,
           f"range=L{lo}-L{hi} counts={counts} (all must be 0); "
           f"corrupt(search the slice range)={corrupt}")


def check_A29(corrupt=False):
    """F5: the scoped sweep, restated as a sweep result.

    r1 claimed the prepared-state constructions were an exhaustive list with
    four anchors, two of which (L6853, L7113) are scope closers. A29 counts the
    word across every chapters/**/*.tex file at this HEAD; A30 checks which
    lines carry it. `corrupt` sweeps a different word, showing the count is
    read from live bytes and not hardcoded."""
    word = "prepare" if corrupt else SWEEP_WORD
    total = 0
    per = {}
    nfiles = 0
    for p in sorted(glob.glob(os.path.join(CH_DIR, "**", "*.tex"), recursive=True)):
        nfiles += 1
        c = read_text(p).count(word)
        if c:
            per[os.path.basename(p)] = c
        total += c
    ok = (total == SWEEP_TOTAL and nfiles == SWEEP_FILES
          and per.get(SWEEP_APPH) == SWEEP_APPH_N
          and per.get(SWEEP_CH03) == SWEEP_CH03_N and len(per) == 2)
    record("A29", ok,
           f"sweep word='{word}' total={total} files={nfiles} per_file={per} "
           f"(expected {SWEEP_TOTAL}/{SWEEP_FILES}/{SWEEP_APPH_N}+{SWEEP_CH03_N}); "
           f"corrupt={corrupt}")


def check_A30(corrupt=False):
    """F5: the two r1 anchors are scope closers; the nine real records are not.

    L6853 and L7113 begin 'These statements are for the Poisson limit, ...' and
    contain no occurrence of the word, so they are closers, not state
    constructions. The nine lines listed in RECORD_LINES each carry at least
    one. `corrupt` puts a closer line into the record list, which then fails -
    the teeth for the F5 anchor correction."""
    lines = read_lines(APP_H)
    closer_bad = [i for i in CLOSER_LINES if SWEEP_WORD in lines[i - 1]]
    probe = list(RECORD_LINES) + [CLOSER_LINES[0]] if corrupt else list(RECORD_LINES)
    rec_bad = [i for i in probe if SWEEP_WORD not in lines[i - 1]]
    ok = (not closer_bad) and (not rec_bad)
    record("A30", ok,
           f"closer lines carrying '{SWEEP_WORD}'={closer_bad} (must be empty); "
           f"record lines NOT carrying it={rec_bad} (must be empty); "
           f"corrupt={corrupt}")


def check_A31(corrupt=False):
    """The spelling-gap headline: the 327 DRAFT vocabulary never reached the
    manuscript, so no integrated sentence is contradicted by it.

    'lifted cut algebra' occurs nowhere in chapters/**/*.tex at this HEAD, while
    the 327 records use it 7 (proposal-r1.md) and 4 (proposal-r4.md) times.
    `corrupt` sweeps a phrase that does occur, showing the absence is a real
    measurement and not a broken search."""
    word = "constant block" if corrupt else UNINTEGRATED
    hits = {}
    for p in sorted(glob.glob(os.path.join(CH_DIR, "**", "*.tex"), recursive=True)):
        c = read_text(p).count(word)
        if c:
            hits[os.path.basename(p)] = c
    ok = (len(hits) == 0)
    record("A31", ok,
           f"phrase='{word}' per_file={hits} "
           f"(expected empty); corrupt(sweep a phrase that does occur)={corrupt}")


# ----------------------------------------------------------------------------
# Part B: algebra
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


def _gen(n, name):
    """Generic n x n matrix of independent symbols (no symmetry imposed)."""
    import sympy as sp
    return sp.Matrix(n, n, lambda i, j: sp.Symbol(f"{name}{i}{j}"))


def _sym(n, name):
    M = _gen(n, name)
    return (M + M.T) / 2


def _asym(n, name):
    M = _gen(n, name)
    return (M - M.T) / 2


def _zero(mat, n):
    import sympy as sp
    return all(sp.simplify(mat[i, j]) == 0 for i in range(n) for j in range(n))


def check_B1(corrupt=False):
    """State/cut split: d/deps[O^T C O]|_0 = dC/ds|_0 + [C_0, Xi] for
    O = exp(eps Xi) truncated to first order O = I + eps Xi (harmless at first
    order, 334 F4), Xi antisymmetric, C = C_0 + eps dC, C_0, dC symmetric.
    Generic symbolic matrices; no specialization. `corrupt` uses the WRONG
    transpose O^T = I + eps Xi (as if Xi were symmetric), which yields the
    anticommutator instead of the commutator - the teeth showing antisymmetry of
    Xi is load-bearing. (The gatekeeper's T3 sharpens the corrupt residual to
    exactly 2*Xi*C_0.) PRESERVED UNCHANGED FROM r1."""
    import sympy as sp
    n = 3
    eps = sp.Symbol("eps")
    C0 = _sym(n, "C")
    dC = _sym(n, "D")
    Xi = _asym(n, "X")
    C = C0 + eps * dC
    O = sp.eye(n) + eps * Xi
    OT = sp.eye(n) + eps * Xi if corrupt else sp.eye(n) - eps * Xi
    expr = sp.expand(OT * C * O)
    first_order = _coeff(expr, eps, 1)
    target = dC + (C0 * Xi - Xi * C0)
    ok = _zero(first_order - target, n)
    record("B1", ok,
           f"d/deps[O^T C O]|_0 == dC + [C0,Xi]; residual zero={bool(ok)}; "
           f"corrupt={corrupt}")


def check_B2(corrupt=False):
    """Hessian half of the orbit-invariance record (appH L3653-3655):
    sum_{mu,nu} theta_0^{mu nu} partial_mu partial_nu lambda = 0, because
    theta_0 is antisymmetric and the Hessian of lambda is symmetric (Schwarz).
    Verified for a generic antisymmetric theta_0 and a generic smooth lambda
    (polynomial), in the physical dimension n=4.

    F4 SCOPE NOTE (recorded here so the check is not read as more than it is):
    this is the SECOND term of div(theta_0 partial lambda) only. The first term,
    (partial_mu theta^{mu nu}) partial_nu lambda, is zero only when theta_0 is
    divergence-free - true in the Darboux class because theta_0 is constant
    (appH L2241), recorded and verified separately in B6.

    `corrupt` replaces theta_0 by a SYMMETRIC tensor, whose contraction with the
    symmetric Hessian is generically nonzero. PRESERVED VERBATIM FROM r1: the
    corrupt tooth is the same non-vanishing polynomial the gatekeeper reproduced
    term for term at review-r1 T12."""
    import sympy as sp
    n = 4
    x = sp.symbols("x0:%d" % n)
    lam = x[0]**3 + x[0] * x[1]**2 + x[1] * x[2] + x[2]**2 * x[3]
    H = sp.Matrix(n, n, lambda i, j: sp.diff(lam, x[i], x[j]))
    hsym = all(sp.simplify((H[i, j] - H[j, i])) == 0
               for i in range(n) for j in range(n))
    if corrupt:
        T = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"S{min(i, j)}{max(i, j)}"))
    else:
        T = sp.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                s = sp.Symbol(f"th{i}{j}")
                T[i, j] = s
                T[j, i] = -s
    contraction = sp.simplify(
        sum(T[i, j] * H[i, j] for i in range(n) for j in range(n)))
    ok = (contraction == 0) and hsym
    record("B2", bool(ok),
           f"Hessian symmetric={hsym}; Hessian-half contraction="
           f"{contraction}; corrupt={corrupt}")


def check_B3(corrupt=False):
    """The cut-change part [C_0, Xi] is SYMMETRIC when C_0 is symmetric and Xi
    is antisymmetric, so it is a valid (symmetric) covariance change and the
    state/cut split is consistent. `corrupt` uses a SYMMETRIC Xi, for which
    [C_0, Xi] is antisymmetric. PRESERVED UNCHANGED FROM r1."""
    import sympy as sp
    n = 3
    C0 = _sym(n, "C")
    Xi = _asym(n, "X") if not corrupt else _sym(n, "X")
    cut = C0 * Xi - Xi * C0
    ok = _zero(cut.T - cut, n)
    record("B3", ok,
           f"[C_0,Xi] symmetric={bool(ok)}; corrupt(symmetric Xi)={corrupt}")


def check_B4(corrupt=False):
    """F7: the FULL 327 model cut-side factor, DERIVED from the model rather
    than assumed. r1's B4 built both sides from the same `cut` variable and so
    verified (A+C)-(B+C)=A-B; this check derives the factor the reduction
    actually uses.

    P_e = M_e O_e with M_e = I + eps W (W the symmetric induced density),
    O_e = I + eps Xi (Xi the antisymmetric cut relabelling), and
    C_e = C_0 + eps dC with C_0, dC symmetric. The eps-coefficient of
    P_e^T C_e P_e is
        dC + [C_0, Xi] + {W, C_0},
    which is 327 row 7 (proposal-r4.md L375) and the DRAFT L555 factor,
    independently re-derived by the gatekeeper at review-r1 T8.

    `corrupt` drops the density factor (M_e = I), leaving the residual
    -{W, C_0}: the teeth showing the W half is load-bearing in the model, and
    that this check is not the r1 near-tautology."""
    import sympy as sp
    n = 3
    eps = sp.Symbol("eps")
    C0 = _sym(n, "C")
    dC = _sym(n, "D")
    Xi = _asym(n, "X")
    W = _sym(n, "W")
    Ce = C0 + eps * dC
    Oe = sp.eye(n) + eps * Xi
    Me = sp.eye(n) if corrupt else sp.eye(n) + eps * W
    Pe = Me * Oe
    c1 = _coeff(sp.expand(Pe.T * Ce * Pe), eps, 1)
    target = dC + (C0 * Xi - Xi * C0) + (W * C0 + C0 * W)
    res = c1 - target
    ok = _zero(res, n)
    sample = "" if ok else f"; corrupt residual entry[0,1]={sp.simplify(res[0, 1])}"
    record("B4", ok,
           "eps-coeff(P_e^T C_e P_e) == dC + [C_0,Xi] + {W,C_0}; "
           f"residual zero={bool(ok)}; corrupt(M_e=I, density dropped)={corrupt}"
           + sample)


def check_B5(corrupt=0):
    """F7: the model-level cancellation, with teeth on BOTH factors.

    Each state's first-order restricted covariance in the 327 model is
    dC + [C_0, Xi] + {W, C_0} (B4). If both states share C_0, Xi and W the
    cut-side factor is the SAME matrix for both and cancels, leaving
    dCl - dCp, the state-change factors. This is the cancellation proposal r1
    L56-58 asserted; r2 states it as holding WITHIN THE 327 MODEL.

    Teeth: corrupt=1 gives the prepared state a different density W' (residual
    -{W - W', C_0}, nonzero); corrupt=2 gives it a different generator Xi'
    (residual [C_0, Xi - Xi'], nonzero). The r1 B4 tooth (a differing Xi) is
    preserved here as corrupt=2."""
    import sympy as sp
    n = 3
    C0 = _sym(n, "C")
    Xi = _asym(n, "X")
    W = _sym(n, "W")
    dCl = _sym(n, "L")
    dCp = _sym(n, "P")

    def factor(dC, X_, W_):
        return dC + (C0 * X_ - X_ * C0) + (W_ * C0 + C0 * W_)

    lift = factor(dCl, Xi, W)
    if corrupt == 1:
        prep = factor(dCp, Xi, _sym(n, "Wp"))
        tag = "differing density W'"
    elif corrupt == 2:
        prep = factor(dCp, _asym(n, "Y"), W)
        tag = "differing generator Xi'"
    else:
        prep = factor(dCp, Xi, W)
        tag = "shared C_0, Xi, W"
    res = sp.expand(lift - prep) - (dCl - dCp)
    ok = _zero(res, n)
    sample = "" if ok else f"; residual entry[0,1]={sp.simplify(res[0, 1])}"
    record("B5", ok,
           f"shared-data cancellation lift_first-prep_first == dCl-dCp; "
           f"case={tag}; holds={bool(ok)}; corrupt={corrupt}" + sample)


def check_B6(corrupt=False):
    """F4: the FULL first-order relabelling divergence, appH L3653-3655.

    div(theta_0 partial lambda) =
        sum_{mu,nu} (partial_nu theta^{mu nu}) partial_mu lambda
      + sum_{mu,nu} theta^{mu nu} partial_mu partial_nu lambda.
    The second term vanishes ALWAYS (antisymmetric theta_0 against the symmetric
    Hessian - that is B2). The first vanishes only if partial_nu theta^{mu nu} =
    0. In the Darboux class theta_0 is CONSTANT (appH L2241), so the corpus
    statement is correct there; r1's B2 could not see the first term at all
    (gatekeeper T9c).

    Verified here in n=4 for a generic smooth lambda: (a) for constant
    antisymmetric theta_0 BOTH terms vanish, so the full divergence vanishes;
    (b) for an x-dependent antisymmetric theta_0 the Hessian half still vanishes
    but the first term is a nonzero polynomial, so the full divergence does NOT
    vanish. `corrupt` keeps theta_0 constant in case (b), where the first term
    must be nonzero - the teeth showing the constancy hypothesis is what the
    corpus record silently relies on."""
    import sympy as sp
    n = 4
    x = sp.symbols("x0:%d" % n)
    lam = x[0]**3 + x[0] * x[1]**2 + x[1] * x[2] + x[2]**2 * x[3]
    H = sp.Matrix(n, n, lambda i, j: sp.diff(lam, x[i], x[j]))
    hsym = all(sp.simplify((H[i, j] - H[j, i])) == 0
               for i in range(n) for j in range(n))

    def theta(constant):
        T = sp.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                s = sp.Symbol(f"th{i}{j}")
                if not constant:
                    s = s + sp.Symbol(f"tx{i}{j}") * x[0]
                T[i, j] = s
                T[j, i] = -s
        return T

    def terms(T):
        t1 = sp.expand(sum(sp.diff(T[i, j], x[j]) * sp.diff(lam, x[i])
                           for i in range(n) for j in range(n)))
        t2 = sp.expand(sum(T[i, j] * H[i, j] for i in range(n) for j in range(n)))
        return t1, t2

    t1c, t2c = terms(theta(True))
    t1d, t2d = terms(theta(corrupt))   # corrupt: pretend the varying case is constant
    ok = (hsym and sp.simplify(t1c) == 0 and sp.simplify(t2c) == 0
          and sp.simplify(t2d) == 0 and sp.simplify(t1d) != 0)
    det = (f"Hessian symmetric={hsym}; constant theta_0: first term="
           f"{sp.simplify(t1c)}, Hessian term={sp.simplify(t2c)}; "
           f"x-dependent theta_0: first term="
           f"{str(sp.simplify(t1d))[:110]}, Hessian term={sp.simplify(t2d)}; "
           f"corrupt(const theta_0 in the varying case)={corrupt}")
    record("B6", bool(ok), det)


def check_B7(corrupt=False):
    """The state/cut split with NO symmetry imposed (gatekeeper review-r1
    T1/T2, which the r1 pack did not show).

    For O = I + eps Xi with Xi GENERAL and C = C_0 + eps dC with C_0, dC general,
    the eps-coefficient of O^T C O is
        dC + Xi^T C_0 + C_0 Xi,
    and it collapses to dC + [C_0, Xi] exactly when Xi^T + Xi = 0, the residual
    being (Xi^T + Xi) C_0. This isolates where the antisymmetry of Xi enters,
    which r1's B1 presupposed by antisymmetrising Xi at construction.

    `corrupt` leaves Xi general in the collapse step, so the residual
    (Xi^T + Xi) C_0 is nonzero and the check fires."""
    import sympy as sp
    n = 3
    eps = sp.Symbol("eps")
    C0 = _gen(n, "C")
    dC = _gen(n, "D")
    Xu = _gen(n, "X") if corrupt else _asym(n, "X")
    O = sp.eye(n) + eps * Xu
    OT = sp.eye(n) + eps * Xu.T
    C = C0 + eps * dC
    c1 = _coeff(sp.expand(OT * C * O), eps, 1)
    general_form = dC + Xu.T * C0 + C0 * Xu
    commutator = C0 * Xu - Xu * C0
    res_general = c1 - general_form
    res_collapse = (Xu.T * C0 + C0 * Xu) - commutator
    ok = _zero(res_general, n) and _zero(res_collapse, n)
    sample = ("" if _zero(res_collapse, n)
              else f"; collapse residual entry[0,1]={sp.simplify(res_collapse[0, 1])}")
    record("B7", ok,
           "general split == dC + Xi^T C_0 + C_0 Xi AND collapse to "
           f"dC + [C_0,Xi]; general residual zero={bool(_zero(res_general, n))}; "
           f"collapse residual zero={bool(_zero(res_collapse, n))}; "
           f"corrupt(Xi left general)={corrupt}" + sample)


# ----------------------------------------------------------------------------
# Part C: record audit (the prior records the r2 corrections cite)
# ----------------------------------------------------------------------------

RECORD_NEEDLES = [
    ("C1", R327_1,
     "Natural if both are states on the same lifted cut algebra; unproved as a "
     "theorem", 1,
     "F3: the well-definedness framing of (H3) is ALREADY in the accepted 327 "
     "fork analysis (proposal-r1.md L203-204). r1 never cited it; r2 does, and "
     "states the delta instead of claiming new data."),
    ("C2", R327_4,
     "quasi-free with `eps`-differentiable covariances on the lifted cut "
     "algebra", 1,
     "F3 + headline: 327 row 13 (L381) states (H1) 'on the lifted cut "
     "algebra', in the definite article, with no representative clause."),
    ("C3", R327_4,
     "the corpus absence; the gating hypothesis", 1,
     "F3/headline: row 13 classifies (H1) as UNRESOLVED - already open, so an "
     "unstated gauge presupposition inside it is an incompleteness, not a false "
     "implication (no M3 trigger)."),
    ("C4", R327_4,
     "same cut dressing `Xi` **and** same relabelling Jacobian density `W`", 1,
     "F3/headline: row 15 (L383), the accepted spelling of (H3), again in the "
     "singular."),
    ("C5", R327_4,
     "Both states are assumed quasi-free on the lifted cut algebra with", 1,
     "headline: the 327 DRAFT (L547) uses the definite article; the DRAFT was "
     "never integrated (see A31), so no integrated sentence is contradicted."),
    ("C6", R327_4,
     r"carrying the same cut dressing with generator \(\Xi\) and the same "
     r"relabelling Jacobian density", 1,
     "headline: DRAFT L551-552, the same singular spelling inside the "
     "conditional statement any future integration must amend."),
    ("C7", R327_4,
     "established within the model, for symmetric `W`", 2,
     "F1: 327 classifies the cut-side factor as MODEL-CONDITIONAL (row 7 at "
     "L375, and row 8 at L376 repeats the classification); count expected 2."),
    ("C8", R327_4,
     "the corpus does not write the density factor into the restricted "
     "covariance", 2,
     "F1: row 6 (L374) and the N8-correction passage (L470); the corpus never "
     "supplies the lifted covariance with the density factor; count expected 2."),
    ("C9", R327_4,
     "replacing `P_e = M_e O_e`", 1,
     "F1: 327 r4 L898-900 names the missing upgrade - a corpus or derived "
     "statement of the restricted lifted covariance WITH the density factor, "
     "replacing the model. This is the residual that would take C2/C3 from "
     "model-conditional to corpus-grade."),
    ("C10", R327_4,
     "`W` is one-particle-space data of the lifted algebra, determined by the "
     "background curvature alone", 1,
     "F8: 327 row 10 (L378) already establishes the W half of C4 (corpus anchors "
     "appH L3596-3597, L3657-3659, pinned here as A27/A26)."),
    ("C11", R327_4,
     "Hence the density term is state-independent, shared, and cancels between "
     "the two states", 1,
     "F8: 327 row 11 (L379) already establishes the density cancellation."),
    ("C12", R327_4,
     "a well-definedness precondition, not an extra hypothesis", 1,
     "F8: row 11's own qualification - the density clause's sharing is "
     "conditional on both states living on the same lifted cut algebra."),
    ("C13", R327_4,
     r"factor \([C_0,\Xi]+\{W,C_0\}\) built from the lifted one-particle data",
     1,
     "F7: the DRAFT L555 states the full cut-side factor, the object B4 derives "
     "from P_e = M_e O_e and r1's B4 omitted."),
    ("C14", R327_4,
     "does not construct that state, does not identify the two states", 1,
     "headline framing: the DRAFT's own scope disclaimer (L574-576) - the "
     "spelling gap is an incompleteness in a conditional input hypothesis, not "
     "a prior-claim error."),
    ("C15", R327_4,
     "the named missing step; not computed", 1,
     "F7/ceiling: 327 row 17 (L385), the missing step dC^prep/deps|_0 stays "
     "named-missing; this package computes nothing new on it."),
    ("C16", R327_4, "lifted cut algebra", 4,
     "headline, positive pin: the 327 r4 record uses the definite article 4 "
     "times. Paired with C18 (zero representative clauses)."),
    ("C17", R327_1, "lifted cut algebra", 7,
     "headline, positive pin: the 327 r1 record uses it 7 times."),
    ("C18", R327_4, "representative", 0,
     "headline, NEGATIVE pin: the word 'representative' occurs ZERO times in "
     "327 proposal-r4.md, so no clause fixes which orbit point 'the lifted cut "
     "algebra' denotes. This is the spelling gap, measured."),
    ("C19", R327_1, "representative", 0,
     "headline, NEGATIVE pin: likewise for 327 proposal-r1.md (its two 'orbit' "
     "occurrences are orbit-covariance and orbit-invariance, L65 and L301, not "
     "representative clauses)."),
    ("C20", R333_2,
     "The **left-hand side** `dC^state_lift/deps|_0` is computable from the "
     "matrix", 1,
     "F3: C3 (the lifted side is computable) is CARRIED FROM 333 "
     "(proposal-r2.md L192-197), not new here."),
    ("C21", R333_2,
     "conditional on the reading question (S)/(D-1)", 1,
     "the (S)/(D-1) branch spelling r1 used (L111, L443), verified against its "
     "source; the clarification sentence in r2 relates it to (D-2)."),
    ("C22", LEDGER,
     "under (S) W = 0 and the clause is vacuous at first order", 1,
     "the branch clarification: under reading (S) the density W vanishes and "
     "the (H3) density clause is vacuous at first order (333 ledger record). "
     "Content needle, line-shift robust."),
    ("C23", LEDGER,
     "under (D-2) W = +/- (1/4) theta_0 F with the branch gated on N3", 1,
     "the complementary branch (D-2) and its N3 gating, as the ledger spells "
     "it. Content needle, line-shift robust."),
]


def check_record_needles():
    cache = {}
    for cid, path, needle, expected, _why in RECORD_NEEDLES:
        if path not in cache:
            cache[path] = read_collapsed(path)
        n = cache[path].count(norm(needle))
        record(cid, n == expected,
               f"count={n} expected={expected} :: {norm(needle)[:52]}...")


# ----------------------------------------------------------------------------
# Runner
# ----------------------------------------------------------------------------

def run_main():
    check_A1()
    check_corpus_needles()
    check_A28()
    check_A29()
    check_A30()
    check_A31()
    check_B1()
    check_B2()
    check_B3()
    check_B4()
    check_B5()
    check_B6()
    check_B7()
    check_record_needles()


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

    # Needle tables: one control each. For an expected-POSITIVE needle the
    # control substitutes an absent token; for an expected-ZERO needle (C18,
    # C19) that would be vacuous, so the control substitutes a token that DOES
    # occur, which is the only way such a check can fire.
    for table, checker, ids in (
            (CORPUS_NEEDLES, check_corpus_needles,
             [t[0] for t in CORPUS_NEEDLES]),
            (RECORD_NEEDLES, check_record_needles,
             [t[0] for t in RECORD_NEEDLES])):
        for cid in ids:
            orig = [t for t in table if t[0] == cid][0]
            subst = "ZZZ_ABSENT_TOKEN_ZZZ" if orig[3] > 0 else "lifted cut algebra"

            def setup(table=table, cid=cid, orig=orig, subst=subst):
                i = [k for k, t in enumerate(table) if t[0] == cid][0]
                table[i] = (cid, orig[1], subst, orig[3], orig[4])

            def teardown(table=table, cid=cid, orig=orig):
                i = [k for k, t in enumerate(table) if t[0] == cid][0]
                table[i] = orig

            expect_fire(cid, checker, setup=setup, teardown=teardown)

    # A28: search the symbol-rich range instead of the lift range.
    expect_fire("A28", lambda: check_A28(corrupt=True))
    # A29: sweep a different word.
    expect_fire("A29", lambda: check_A29(corrupt=True))
    # A30: put a scope closer into the record-line list.
    expect_fire("A30", lambda: check_A30(corrupt=True))
    # A31: sweep a phrase that does occur in chapters/.
    expect_fire("A31", lambda: check_A31(corrupt=True))

    # B1/B2/B3: r1's corrupt flags (wrong transpose / symmetric theta_0 /
    # symmetric Xi).
    expect_fire("B1", lambda: check_B1(corrupt=True))
    expect_fire("B2", lambda: check_B2(corrupt=True))
    expect_fire("B3", lambda: check_B3(corrupt=True))
    # B4: the density factor dropped from P_e.
    expect_fire("B4", lambda: check_B4(corrupt=True))
    # B5: two teeth - a differing density and a differing generator.
    expect_fire("B5-diffW", lambda: check_B5(corrupt=1))
    expect_fire("B5-diffXi", lambda: check_B5(corrupt=2))
    # B6: the x-dependent case made constant.
    expect_fire("B6", lambda: check_B6(corrupt=True))
    # B7: Xi left general in the collapse step.
    expect_fire("B7", lambda: check_B7(corrupt=True))

    dead = total - fired
    print(f"--- selftest summary: {total} perturbations, {fired} fired; "
          f"{dead} dead ---")
    return dead


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        dead = run_selftest()
        RESULTS.clear()
        run_main()
        base_fail = report("baseline after selftest")
        sys.exit(1 if (dead or base_fail) else 0)
    else:
        run_main()
        fails = report("verify_335_r2")
        sys.exit(1 if fails else 0)