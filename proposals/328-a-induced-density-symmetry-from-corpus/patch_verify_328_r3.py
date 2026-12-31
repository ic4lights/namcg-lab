#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_verify_328_r3.py - one-shot builder: verify_328_r2.py -> verify_328_r3.py.

Round 3 of package 328-a-induced-density-symmetry-from-corpus applies the
gatekeeper's review-r2 findings F8 (ledger citations are +4 off the LF
convention; two self-found-drift bullets are false against the live bytes),
F9 (the "i.e. ... the multiplication operators themselves" equivalence in
section 4(iii) is false for repeated rho, including D7's own rho) and F10
(attribution of the quoted phrase "the symmetric induced density of the graph
restriction").  This builder NEVER edits the round-2 file: it reads it, applies
anchored insertions (each asserted to occur exactly once), and writes a NEW file
verify_328_r3.py.  Because every inherited region is copied byte-for-byte, the
round-3 pack is a strict superset of the round-2 pack.

Additions (review finding in brackets):

  A20    the restored LF-convention ledger citations, each verified on live
         bytes: L9987 ordinal sentence, L9988 the 327 heading, L10025-10031
         N1, L10043-10045 Part G, L10047-10048 the uncomputed dC^prep
         statement, L10051-10052 (H1)/(H2)/(H3), L10064 the block's last line
                                                                    [F8]
  A21    the bare-CR / +4 artifact mechanism itself: 4 bare CRs at the recorded
         offsets, 0 CRLF pairs, universal-newline count = LF count + 4, every
         CR before LF line 2523, and the ordinal sentence at LF 9987 =
         universal-newline 9991                                     [F8]
  A22    the two convention sources, verbatim: 327 review-r4.md L26 and
         frontier.yaml L142 (post337_bookkeeping)                   [F8]
  A23    the F10 attribution: the phrase "the symmetric induced density of the
         graph restriction" is in 327 proposal-r4.md L556-557 (the sub-lemma
         statement), NOT in the ledger N1 text and NOT in 327 review-r4.md
                                                                   [F10]
  A24    proposal-r3.md citation hygiene: every restored LF citation is
         present, and every stale +4 ledger number occurs only inside a
         retraction / artifact-recording paragraph                  [F8]
  D8     the EXACT characterization of the class symmetric for both real
         products (F9): the entrywise identity [T,diag(rho)]_ij =
         T_ij(rho_j - rho_i), a symmetric non-diagonal block on D7's own
         equal-rho index set {0,2,4} that commutes exactly and is therefore in
         the class but is NOT a multiplication operator, an off-default
         repeated-rho control, and the distinct-rho control          [F9]
  S8-S11 self-test perturbations for D8, A20, A21 and A24          [F9, F8]

Every anchor is asserted to occur EXACTLY ONCE; the build aborts otherwise.
Post-build guards (fail-closed): no CR byte, the inserted regex literal and the
inserted LF-citation needle survive byte-for-byte (backslash- and
escape-survival guards), every r3 helper is present, the result compiles, and
each new check / self-test name appears exactly once.

Run:
    python -I -B patch_verify_328_r3.py              # build
    python -I -B patch_verify_328_r3.py --selftest   # positive controls

The self-test injects four defects and asserts each one is caught: two make the
builder abort, two are caught by post-build guards.  So no hygiene assert in
this builder can be vacuous.  Re-running the build after verify_328_r3.py exists
aborts by design (exit 1).
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "verify_328_r2.py")
DST = os.path.join(HERE, "verify_328_r3.py")


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- anchors ---
# Each pair (old, new) is applied with an exactly-once assertion.  All new code
# is in RAW strings so no backslash or escape can be eaten.

A_DOC_HEAD_OLD = r"""verify_328_r2.py - package 328-a-induced-density-symmetry-from-corpus, round 2."""

A_DOC_HEAD_NEW = r"""verify_328_r3.py - package 328-a-induced-density-symmetry-from-corpus, round 3."""

A_RUN_HEAD_OLD = r"""Round 2 applies the gatekeeper's review-r1 findings F1-F7.  It is a strict
superset of round 1: A1-A16 and B, C, D0-D5, E are copied byte-for-byte (A17
pins the round-1 file), and the additions are"""

A_RUN_HEAD_NEW = r"""Round 3 applies the gatekeeper's review-r2 findings F8, F9 and F10.  It is a
strict superset of round 2: all 40 r2 checks are copied byte-for-byte (A17 pins
the round-1 file), and the additions are"""

A_RUN_TAIL_OLD = r"""  S6/S7  self-test perturbations for D7 and D6                        [F4, F2]

Run:
    python -I -B verify_328_r2.py
    python -I -B verify_328_r2.py --selftest
"""

A_RUN_TAIL_NEW = r"""  S6/S7  self-test perturbations for D7 and D6                        [F4, F2]
  A20    the restored LF-convention ledger citations, each verified on live
         bytes: L9987 ordinal sentence, L9988 the 327 heading, L10025-10031
         N1, L10043-10045 Part G, L10047-10048 the uncomputed dC^prep
         statement, L10051-10052 (H1)/(H2)/(H3), L10064 the last line       [F8]
  A21    the bare-CR / +4 artifact mechanism: 4 bare CRs at the recorded
         offsets, 0 CRLF pairs, universal-newline count = LF count + 4, every
         CR before LF line 2523, ordinal sentence at LF 9987 = universal
         9991                                                                 [F8]
  A22    the two convention sources verbatim: 327 review-r4.md L26 and
         frontier.yaml L142 (post337_bookkeeping)                           [F8]
  A23    the F10 attribution: the phrase is in 327 proposal-r4.md L556-557
         (the sub-lemma statement), not in the ledger N1 text and not in
         327 review-r4.md                                                    [F10]
  A24    proposal-r3.md citation hygiene: every restored LF citation present;
         every stale +4 ledger number inside a retraction paragraph only     [F8]
  D8     the exact characterization of the class symmetric for both real
         products: [T,diag(rho)]_ij = T_ij(rho_j - rho_i); a symmetric
         non-diagonal block on D7's own equal-rho set {0,2,4} commutes and
         is NOT a multiplication operator; off-default and distinct-rho
         controls                                                            [F9]
  S8-S11 self-test perturbations for D8, A20, A21 and A24                 [F9, F8]

Run:
    python -I -B verify_328_r3.py
    python -I -B verify_328_r3.py --selftest
"""

A_DOC_TAIL_OLD = r"""not a proof: the reasoning for every identity is in proposal-r2.md."""

A_DOC_TAIL_NEW = r"""not a proof: the reasoning for every identity is in proposal-r3.md."""

A_CONST_OLD = r"""LEDGER = os.path.join(ROOT, "reports", "ledger.md")
"""

A_CONST_NEW = r"""LEDGER = os.path.join(ROOT, "reports", "ledger.md")
P327 = os.path.join(ROOT, "proposals",
                    "327-a-lifted-versus-prepared-state-identification")
P327_R4 = os.path.join(P327, "proposal-r4.md")
P327_REV4 = os.path.join(P327, "review-r4.md")
PROP_R3 = os.path.join(HERE, "proposal-r3.md")
"""

A_HELPER_OLD = r'''def find_lines(lines, needle):
    """1-based line numbers containing needle."""
    return [i + 1 for i, ln in enumerate(lines) if needle in ln]
'''

A_HELPER_NEW = A_HELPER_OLD + r'''

def read_lf_lines(path):
    """Lines under the LF convention (grep -n / editor numbering).

    reports/ledger.md carries 4 legacy bare CR bytes, so a splitlines()-style
    (universal-newline) reader reports line numbers +4 after LF line 2522.
    Every ledger citation in this package uses the LF convention, per 327
    review-r4.md L26 and frontier.yaml L142 (post337_bookkeeping).
    """
    with open(path, "rb") as fh:
        raw = fh.read()
    parts = raw.split(b"\n")
    if parts and parts[-1] == b"":
        parts.pop()
    return [p.decode("utf-8", "replace") for p in parts]


def universal_lines(path):
    """Lines exactly as a splitlines()/universal-newline reader reports them."""
    with open(path, "rb") as fh:
        return fh.read().splitlines()


def as_text(lines):
    """Decode a list of possibly-bytes lines to str."""
    return [ln.decode("utf-8", "replace") if isinstance(ln, bytes) else ln for ln in lines]


# The restored LF-convention citations, with the needle that must sit on the
# cited line.  Measured from the live bytes this round; every entry is a
# sentence the package cites.  (LF = universal-newline index - 4 on these lines.)
LF_CITATIONS = [
    (9976, "## 233 - 326-a-darboux-lift-relaxation"),
    (9984, "Milestone code: none"),
    (9987, "Next free ledger ordinal 234; next proposal ID 327"),
    (9988, "## 327-a-lifted-versus-prepared-state-identification"),
    (10025, "N1 the symmetry clause"),
    (10031, "shared;"),
    (10043, "New Part G"),
    (10047, "ordinal 234 stays free. Open,"),
    (10048, "dC^prep/delta eps|_0 is not computed"),
    (10051, "(H1) is unproved and is the corpus absence"),
    (10052, "(H3)'s exhaustiveness"),
    (10064, "Milestone: none."),
]

CR_OFFSETS = [239278, 487516, 684912, 732712]
SHIFT = 4
SHIFT_BOUNDARY_LF_LINE = 2523
ORDINAL_NEEDLE = "Next free ledger ordinal 234"


def lf_citation_problems(lines):
    """Non-empty iff a restored LF citation does not sit on its cited line."""
    bad = []
    for n, needle in LF_CITATIONS:
        if n > len(lines) or needle not in lines[n - 1]:
            bad.append((n, needle))
    return bad


def cr_artifact_problems(raw):
    """Non-empty iff the bare-CR / +4 artifact is not what the package records.

    Pinned by structure (offsets, relations), not by absolute line counts, so a
    later append to reports/ledger.md does not turn this into a false failure.
    """
    bad = []
    crs = [i for i, ch in enumerate(raw) if ch == 0x0D]
    if crs != CR_OFFSETS:
        bad.append(("CR offsets", crs))
    if raw.count(b"\r\n") != 0:
        bad.append(("CRLF pairs", raw.count(b"\r\n")))
    lf_n = raw.count(b"\n")
    sl_n = len(raw.splitlines())
    if sl_n - lf_n != SHIFT or sl_n - lf_n != len(crs):
        bad.append(("shift vs bare-CR count", (sl_n - lf_n, len(crs))))
    boundary = sum(len(x) + 1 for x in raw.split(b"\n")[:SHIFT_BOUNDARY_LF_LINE - 1])
    if any(c >= boundary for c in crs):
        bad.append(("a CR sits at or after LF line %d" % SHIFT_BOUNDARY_LF_LINE, boundary))
    return bad


STALE_LEDGER_NUMBERS = ["L9986", "L9991", "L9992", "L10029", "L10035",
                        "L10055", "L10068"]
RESTORED_LF_NUMBERS = ["L9976", "L9984", "L9987", "L9988", "L10025", "L10031",
                       "L10043", "L10047", "L10048", "L10051", "L10064"]
RETRACTION_MARKERS = ["retract", "artifact", "splitlines", "bare CR"]


def r3_citation_problems(text):
    """Non-empty iff proposal-r3.md's ledger citations break the LF rule.

    A stale (+4) ledger number is allowed only inside a paragraph that records
    the retraction or the convention (a retraction marker in the same paragraph).
    Returns (missing restored citations, stale citations outside a marker).
    """
    norm = text.replace("\u2013", "-").replace("\u2014", "-").replace("\u2011", "-")
    paras = [p for p in norm.split("\n\n") if p.strip()]
    missing = [n for n in RESTORED_LF_NUMBERS if n not in norm]
    stale_outside = []
    for p in paras:
        low = p.lower()
        for s in STALE_LEDGER_NUMBERS:
            if s in p and not any(m in low for m in RETRACTION_MARKERS):
                stale_outside.append((s, p.strip().splitlines()[0][:90]))
    return missing, stale_outside
'''

A19_OLD = r'''    check("A19", (nb_lines_all, nb_sub_all, nb_word_all) == (52, 61, 49)
          and (nb_lines_lift, nb_sub_lift, nb_word_lift) == (0, 0, 0),
          "'basis' across appH: lines=%d substring=%d word=%d; in L3556-3700: lines=%d substring=%d "
          "word=%d - the absence is method-independent and A16's 52 is the LINE count"
          % (nb_lines_all, nb_sub_all, nb_word_all, nb_lines_lift, nb_sub_lift, nb_word_lift))
'''

A19_NEW = A19_OLD + r'''
    # A20 (review F8): the RESTORED LF-CONVENTION ledger citations.  Every
    #     reports/ledger.md citation in proposal-r3.md uses the LF convention
    #     (grep -n / editor numbering).  Each cited sentence is verified to sit
    #     on the cited line of the LIVE bytes.
    lf = read_lf_lines(LEDGER)
    bad_cits = lf_citation_problems(lf)
    block_tail_ok = not any(ln.startswith("## ") for ln in lf[9988:10064])
    check("A20", not bad_cits and block_tail_ok,
          "LF-convention ledger citations verified on live bytes: %d cited lines, every needle "
          "sits on its cited line (mismatches %s); no further '## ' heading inside L9989-L10064, "
          "so the 327 record runs L9988-L10064 with the heading at L9988 (block tail ok = %s)"
          % (len(LF_CITATIONS), bad_cits if bad_cits else "none", block_tail_ok))

    # A21 (review F8): the MECHANISM of the artifact, pinned.  reports/ledger.md
    #     carries 4 legacy bare CR bytes and no CRLF pair, so a splitlines()/
    #     universal-newline reader reports 4 more lines than the LF convention:
    #     every line after LF line 2522 is numbered +4.  That is the cause of
    #     review-r1's F6 "corrections" and of round 2 inheriting them.
    with open(LEDGER, "rb") as fh:
        led_raw = fh.read()
    bad_art = cr_artifact_problems(led_raw)
    uni = as_text(universal_lines(LEDGER))
    ord_lf = [i + 1 for i, ln in enumerate(lf) if ORDINAL_NEEDLE in ln]
    ord_uni = [i + 1 for i, ln in enumerate(uni) if ORDINAL_NEEDLE in ln]
    shift_ok = (len(ord_lf) == 1 and len(ord_uni) == 1
                and ord_uni[0] - ord_lf[0] == SHIFT)
    n_cr = len([1 for ch in led_raw if ch == 0x0D])
    check("A21", not bad_art and shift_ok,
          "bare-CR artifact: %d bare CRs at %s, %d CRLF pairs, universal-newline lines %d = LF "
          "lines %d + %d (= the bare-CR count), every CR before the byte offset of LF line %d; "
          "the ordinal sentence sits at LF L%d and universal-newline L%d (shift %d).  "
          "Mismatches: %s"
          % (n_cr, CR_OFFSETS, led_raw.count(b"\r\n"),
             led_raw.count(b"\n") + len([1 for ch in led_raw if ch == 0x0D]),
             led_raw.count(b"\n"), SHIFT, SHIFT_BOUNDARY_LF_LINE,
             ord_lf[0] if ord_lf else -1, ord_uni[0] if ord_uni else -1,
             (ord_uni[0] - ord_lf[0]) if (ord_lf and ord_uni) else -1,
             bad_art if bad_art else "none"))

    # A22 (review F8): the two convention sources, verbatim.  The repository has
    #     already recorded this rule twice; the LF rule sentence in
    #     proposal-r3.md cites both.
    rev4_txt = as_text(universal_lines(P327_REV4))
    fr_txt = as_text(universal_lines(FRONTIER))
    rev4_hits = [i + 1 for i, ln in enumerate(rev4_txt)
                 if "carries 4 lone CRs" in ln and "LF convention" in ln]
    fr_hits = [i + 1 for i, ln in enumerate(fr_txt)
               if "Ledger line numbers in this entry are the LF convention" in ln]
    fr_l9987 = any("L9987" in fr_txt[i - 1] for i in fr_hits)
    ok22 = (rev4_hits == [26] and fr_hits == [142] and fr_l9987
            and "ledger L9987" in rev4_txt[25]
            and "my own artifact" in rev4_txt[25])
    check("A22", ok22,
          "convention sources: 327 review-r4.md L26 carries the artifact retraction "
          "('carries 4 lone CRs' + 'ledger L9987' + 'LF convention' + 'my own artifact') = %s; "
          "frontier.yaml L142 (post337_bookkeeping) carries 'Ledger line numbers in this entry "
          "are the LF convention' = %s and cites L9987 = %s"
          % (rev4_hits, fr_hits, fr_l9987))

    # A23 (review F10): the attribution of the quoted phrase.  "the symmetric
    #     induced density of the graph restriction" is in package 327's SUB-LEMMA
    #     STATEMENT (proposal-r4.md L556-557, as corrected by N1), not in the
    #     ledger N1 correction text and not in 327 review-r4.md.
    p327_txt = as_text(universal_lines(P327_R4))
    phrase_first = [i + 1 for i, ln in enumerate(p327_txt)
                    if "the symmetric induced density of the graph" in ln]
    l556 = p327_txt[555] if len(p327_txt) >= 556 else ""
    l557 = p327_txt[556] if len(p327_txt) >= 557 else ""
    wraps = ("the symmetric induced density of the graph" in l556
             and l556.rstrip().endswith("the graph")
             and l557.lstrip().startswith("restriction"))
    in_review4 = sum(1 for ln in rev4_txt if "symmetric induced density" in ln)
    in_n1 = sum(1 for ln in lf[10024:10031] if "symmetric induced density" in ln)
    ok23 = (phrase_first == [556] and wraps and in_review4 == 0 and in_n1 == 0)
    check("A23", ok23,
          "F10 attribution: the phrase begins at 327 proposal-r4.md L%d (the sub-lemma "
          "statement, '... where W is the symmetric induced density of the graph' wrapping to "
          "'restriction' at L%d; wraps = %s); occurrences of 'symmetric induced density' in "
          "327 review-r4.md = %d and in the ledger N1 text L10025-10031 = %d"
          % (phrase_first[0] if phrase_first else -1,
             phrase_first[0] + 1 if phrase_first else -1,
             wraps, in_review4, in_n1))

    # A24 (review F8): citation hygiene of proposal-r3.md itself.  The
    #     disposition records this package BY SLUG into reports/ledger.md, so the
    #     citations that enter the record must point at the right lines.  Every
    #     stale (+4) ledger number may appear only inside a paragraph that records
    #     the retraction or the convention.
    prop = read_text(PROP_R3) if os.path.exists(PROP_R3) else ""
    missing, stale_outside = r3_citation_problems(prop)
    check("A24", prop != "" and not missing and not stale_outside,
          "proposal-r3.md: restored LF citations present = %d/%d (missing %s); stale +4 ledger "
          "numbers outside a retraction/artifact paragraph = %d %s"
          % (len(RESTORED_LF_NUMBERS) - len(missing), len(RESTORED_LF_NUMBERS),
             missing if missing else "none", len(stale_outside),
             stale_outside if stale_outside else ""))
'''

D7_OLD = r'''    check("D7", ok7,
          "exact rationals: T1 (symmetric, non-diagonal) unweighted %s / weighted %s, and the "
          "weighted residual equals u^T[T1,diag(rho)]v; T2 = diag(1/rho)S unweighted %s / weighted "
          "%s with diag(rho)T2 = S symmetric; multiplication operator M_sigma unweighted %s / "
          "weighted %s with [M_sigma,diag(rho)] = 0 - the two products have DIFFERENT symmetry "
          "classes and only a multiplication operator is symmetric for both"
          % (unw1, wgt1, unw2, wgt2, unwM, wgtM))
'''

D7_NEW = D7_OLD + r'''
    # D8 (review F9): the EXACT characterization of the class of symmetric
    #     operators that are symmetric for BOTH real products.  For symmetric T
    #     the weighted residual is u^T [T,diag(rho)] v, so at the operator level
    #     the class is {T symmetric : T diag(rho) = diag(rho) T}.  Round 2's
    #     "i.e. (within diagonal multipliers) the multiplication operators
    #     themselves" equivalence is FALSE when rho has repeated values: since
    #     [T,diag(rho)]_{ij} = T_{ij}(rho_j - rho_i), any symmetric block
    #     supported on an EQUAL-rho index set commutes exactly.  D7's own
    #     rho = diag(1,2,1,3,1,2) has the equal-rho set {0,2,4}, so the
    #     counterexample lives inside this package's own instance.
    import sympy as sp
    R8 = sp.Rational
    n8 = 4
    tsyms = [sp.symbols("T%d%d" % (i, j)) for i in range(n8) for j in range(n8)]
    Tsym = sp.Matrix(n8, n8, lambda i, j: tsyms[i * n8 + j])
    rsym = sp.diag(*[sp.symbols("r%d" % i) for i in range(n8)])
    ident_ok = all(sp.simplify((Tsym * rsym - rsym * Tsym)[i, j]
                               - Tsym[i, j] * (rsym[j, j] - rsym[i, i])) == 0
                   for i in range(n8) for j in range(n8))

    # (a) D7's own rho: the equal-rho index sets, and a symmetric non-diagonal
    #     block on the largest one that commutes exactly.
    eqsets = {}
    for i in range(n7):
        eqsets.setdefault(rho7[i, i], []).append(i)
    big = max(eqsets.values(), key=len)
    Tc = sp.zeros(n7)
    for a, b in zip(big, big[1:]):
        Tc[a, b] = R8(1, 2)
        Tc[b, a] = R8(1, 2)
    sym_c = (Tc == Tc.T)
    nondiag_c = not (Tc == sp.diag(*Tc.diagonal()))
    comm_c = sp.simplify(Tc * rho7 - rho7 * Tc) == sp.zeros(n7)
    unw_c = _unw(Tc)
    wgt_c = _wgt(Tc)

    # (b) off-default repeated rho = diag(2,5,2,1,7,2): equal-rho set {0,2,5},
    #     a symmetric non-diagonal block with rational entries -3/5, again
    #     commuting exactly, with its own u,v pair.
    rho_b = sp.diag(R8(2), R8(5), R8(2), R8(1), R8(7), R8(2))
    eq_b = {}
    for i in range(n7):
        eq_b.setdefault(rho_b[i, i], []).append(i)
    big_b = max(eq_b.values(), key=len)
    Tb = sp.zeros(n7)
    for a in range(len(big_b)):
        for b in range(a + 1, len(big_b)):
            Tb[big_b[a], big_b[b]] = R8(-3, 5)
            Tb[big_b[b], big_b[a]] = R8(-3, 5)
    u_b = sp.Matrix([[R8(1), R8(-2), R8(3), R8(4), R8(-1), R8(2)]])
    v_b = sp.Matrix([R8(-3), R8(5), R8(1), R8(-4), R8(2), R8(7)])
    comm_b = sp.simplify(Tb * rho_b - rho_b * Tb) == sp.zeros(n7)
    wgt_b = sp.simplify((u_b * Tb.T * rho_b * v_b)[0] - (u_b * rho_b * Tb * v_b)[0])

    # (c) distinct-rho control: the equivalence DOES hold, because
    #     [T,diag(rho)]_{ij} = T_{ij}(rho_j - rho_i) forces T_{ij} = 0 off the
    #     diagonal.  Teeth: an off-diagonal symmetric candidate has a nonzero
    #     commutator equal to T_{ij}(rho_j - rho_i); a multiplication operator
    #     (diagonal) commutes.
    rho_d = sp.diag(R8(1), R8(2), R8(3), R8(4), R8(5), R8(6))
    Td = sp.zeros(n7)
    Td[0, 1] = R8(7, 3)
    Td[1, 0] = R8(7, 3)
    comm_d = Td * rho_d - rho_d * Td
    entry_ok = sp.simplify(comm_d[0, 1] - Td[0, 1] * (rho_d[1, 1] - rho_d[0, 0])) == 0
    commutes_d = sp.simplify(comm_d) != sp.zeros(n7)
    Tg = sp.diag(R8(1), R8(-2), R8(3), R8(0), R8(5), R8(-1))
    mult_ok = sp.simplify(Tg * rho_d - rho_d * Tg) == sp.zeros(n7)

    ok8 = (ident_ok and sym_c and nondiag_c and comm_c and unw_c == 0 and wgt_c == 0
           and comm_b and wgt_b == 0
           and entry_ok and commutes_d and mult_ok
           and big == [0, 2, 4] and big_b == [0, 2, 5])
    check("D8", ok8,
          "exact characterization (F9): the entrywise identity [T,diag(rho)]_ij = "
          "T_ij(rho_j-rho_i) holds symbolically for general T and general diag(rho) = %s; "
          "D7's own rho has equal-rho sets %s, and the symmetric NON-DIAGONAL block on %s "
          "commutes exactly with diag(rho) (unweighted residual %s, weighted residual %s), so it "
          "is symmetric for BOTH products while NOT being a multiplication operator - the round-2 "
          "'i.e. ... the multiplication operators themselves' equivalence is false for repeated "
          "rho; off-default rho = diag(2,5,2,1,7,2) with equal-rho set %s behaves the same "
          "(weighted residual %s); with DISTINCT rho the equivalence holds: an off-diagonal "
          "symmetric candidate has commutator entry %s = T_01(rho_1-rho_0), %s, and a "
          "multiplication operator commutes = %s"
          % (ident_ok,
             dict((str(k), v) for k, v in eqsets.items()), big, unw_c, wgt_c,
             big_b, wgt_b, comm_d[0, 1], entry_ok, mult_ok))
'''

S7_OLD = r'''    expect_fire("S7 D6 constant rho (Gram becomes diagonal)", s7)
'''

S7_NEW = S7_OLD + r'''
    # S8 (review F9): D8 must have teeth.  Build the same kind of block on an
    #     UNEQUAL-rho index set: the commutator is then nonzero, so the "commutes
    #     exactly" clause of D8 fails.
    def s8():
        import sympy as sp
        R = sp.Rational
        rho7 = sp.diag(R(1), R(2), R(1), R(3), R(1), R(2))
        Tu = sp.zeros(6)
        Tu[0, 1] = R(1, 2)          # rho_0 = 1, rho_1 = 2 : UNEQUAL
        Tu[1, 0] = R(1, 2)
        comm = sp.simplify(Tu * rho7 - rho7 * Tu) == sp.zeros(6)
        check("S8", comm, "unequal-rho block commutes = %s (expect False; D8's teeth inverted)"
              % comm)
    expect_fire("S8 D8 block on an unequal-rho index set (commutator nonzero)", s8)

    # S9 (review F8): A20 must have teeth.  Feed the LF-citation pin the
    #     universal-newline view of the ledger - i.e. the +4 artifact itself -
    #     and the pin must fail.
    def s9():
        uni_txt = as_text(universal_lines(LEDGER))
        bad = lf_citation_problems(uni_txt)
        check("S9", not bad, "LF-citation pin on the universal-newline view: mismatches %d "
                             "(expect >0, i.e. the +4 artifact is caught)" % len(bad))
    expect_fire("S9 A20 citations under splitlines() numbering (the +4 artifact)", s9)

    # S10 (review F8): A21 must have teeth.  Strip the bare CRs from a copy of
    #     the ledger: the +4 demonstration then fails.
    def s10():
        with open(LEDGER, "rb") as fh:
            raw = fh.read()
        bad = cr_artifact_problems(raw.replace(b"\r", b""))
        check("S10", not bad, "artifact pin on a CR-stripped copy: mismatches %d (expect >0)"
              % len(bad))
    expect_fire("S10 A21 bare-CR artifact removed (shift vanishes)", s10)

    # S11 (review F8): A24 must have teeth.  A counterfeit proposal paragraph
    #     carrying a stale +4 ledger citation OUTSIDE a retraction context must
    #     be caught.
    def s11():
        fake = ("The 327 record runs ledger L9992-10068 and N1 is at L10029-10035.\n\n"
                "Restored: L9987, L9988, L10025, L10031, L10043, L10047, L10048, L10051, "
                "L10064, L9976, L9984.\n")
        missing, stale = r3_citation_problems(fake)
        check("S11", not stale, "counterfeit citation paragraph: stale-outside %d (expect >0); "
                                "missing %s" % (len(stale), missing))
    expect_fire("S11 A24 stale +4 citation outside a retraction paragraph", s11)
'''

EDITS = [
    ("doc-head", A_DOC_HEAD_OLD, A_DOC_HEAD_NEW),
    ("doc-run-head", A_RUN_HEAD_OLD, A_RUN_HEAD_NEW),
    ("doc-run-tail", A_RUN_TAIL_OLD, A_RUN_TAIL_NEW),
    ("doc-tail", A_DOC_TAIL_OLD, A_DOC_TAIL_NEW),
    ("constants", A_CONST_OLD, A_CONST_NEW),
    ("helpers+detectors", A_HELPER_OLD, A_HELPER_NEW),
    ("A19->A20..A24", A19_OLD, A19_NEW),
    ("D7->D8", D7_OLD, D7_NEW),
    ("S7->S8..S11", S7_OLD, S7_NEW),
]

REGEX_LITERAL = r"""(?<![A-Za-z])basis(?![A-Za-z])"""
LF_NEEDLE = r"""Next free ledger ordinal 234; next proposal ID 327"""
NEW_CHECKS = ["A20", "A21", "A22", "A23", "A24", "D8"]
NEW_SELFTESTS = ["S8", "S9", "S10", "S11"]
NEW_HELPERS = ["P327_R4", "P327_REV4", "PROP_R3", "read_lf_lines",
               "universal_lines", "as_text", "lf_citation_problems",
               "cr_artifact_problems", "r3_citation_problems"]


def build(src):
    """Apply every anchored edit to src; raise BuildError on any anchor problem."""
    out = src
    for label, old, new in EDITS:
        n = out.count(old)
        if n != 1:
            raise BuildError("anchor %s occurs %d times (expect exactly 1)" % (label, n))
        out = out.replace(old, new)
    return out


def post_guards(out):
    """Fail-closed guards on the built text.  Returns a list of problems."""
    problems = []
    if "\r" in out:
        problems.append("CR byte present in the built file")
    if REGEX_LITERAL not in out:
        problems.append("backslash-survival guard: inserted regex literal missing or mangled")
    if LF_NEEDLE not in out:
        problems.append("escape-survival guard: inserted LF-citation needle missing or mangled")
    for name in NEW_CHECKS:
        if out.count('check("%s"' % name) != 1:
            problems.append('check("%s" appears %d times (expect 1)'
                            % (name, out.count('check("%s"' % name)))
    for name in NEW_SELFTESTS:
        if out.count('expect_fire("%s ' % name) != 1:
            problems.append('expect_fire for %s appears %d times (expect 1)'
                            % (name, out.count('expect_fire("%s ' % name)))
    for name in NEW_HELPERS:
        if out.count(name) < 2:
            problems.append("r3 helper %s is defined but never used, or missing" % name)
    for frag in ['check("A19"', 'check("D7"', 'expect_fire("S7 ',
                 'verify_328_r1.py', 'verify_328_r3.py']:
        if frag not in out:
            problems.append("inherited or r3 marker missing from the built file: %r" % frag)
    try:
        compile(out, DST, "exec")
    except SyntaxError as exc:
        problems.append("built file does not compile: %s" % exc)
    return problems


def selftest():
    """Positive controls: each defect must be caught."""
    src = io.open(SRC, "r", encoding="utf-8", newline="").read()
    fired = 0
    total = 0

    def expect_abort(label, mutated):
        nonlocal fired, total
        total += 1
        try:
            build(mutated)
            aborted = False
            why = "builder accepted a defective source"
        except BuildError as exc:
            aborted = True
            why = str(exc)
        except Exception as exc:
            aborted = True
            why = "%s: %s" % (type(exc).__name__, exc)
        if aborted:
            fired += 1
            print("FIRED  %s (%s)" % (label, why))
        else:
            print("DEAD   %s (%s)" % (label, why))

    # C1: duplicate an anchor -> the exactly-once assertion must fire.
    expect_abort("C1 duplicated D7 anchor", src.replace(D7_OLD, D7_OLD + D7_OLD))

    # C2: delete an anchor -> the exactly-once assertion must fire.
    expect_abort("C2 removed A19 anchor", src.replace(A19_OLD, ""))

    good = build(src)

    # C3: the backslash/escape-survival guards must fire on a copy whose inserted
    #     literal has lost a character (the payload-escape-eating failure mode).
    mangled = good.replace(LF_NEEDLE, LF_NEEDLE.replace("ordinal 234", "ordinal 23"))
    total += 1
    if any("escape-survival" in p for p in post_guards(mangled)):
        fired += 1
        print("FIRED  C3 escape-survival guard on a mangled copy")
    else:
        print("DEAD   C3 escape-survival guard")

    # C4: the compile guard must fire on a copy with a broken indentation.
    broken = good.replace('    check("A20", not bad_cits', 'check("A20", not bad_cits')
    total += 1
    if any("does not compile" in p for p in post_guards(broken)):
        fired += 1
        print("FIRED  C4 compile guard on a de-indented copy")
    else:
        print("DEAD   C4 compile guard")

    print("--- builder selftest: %d positive controls, %d dead ---" % (total, total - fired))
    return total - fired


def main():
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)

    if os.path.exists(DST):
        print("BUILD-FAIL: %s already exists; the builder is one-shot" % os.path.basename(DST))
        return 1
    src = io.open(SRC, "r", encoding="utf-8", newline="").read()
    out = build(src)
    problems = post_guards(out)
    if problems:
        for p in problems:
            print("GUARD-FAIL: %s" % p)
        return 1
    with io.open(DST, "w", encoding="utf-8", newline="") as fh:
        fh.write(out)
    print("BUILD-OK: wrote %s (%d bytes, %d lines)"
          % (os.path.basename(DST), len(out.encode("utf-8")), out.count("\n") + 1))
    print("GUARDS : no CR; regex literal and LF needle intact; %s and %s each appear once; compiles"
          % (", ".join(NEW_CHECKS), ", ".join(NEW_SELFTESTS)))
    print("SRC    : verify_328_r2.py untouched (read-only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())