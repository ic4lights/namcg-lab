#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_328_r3.py - package 328-a-induced-density-symmetry-from-corpus, round 3.

Target: Problem A, route (b), frontier edge
        A.route-b.induced-density-symmetry-from-corpus
        (derive from the corpus that the induced density on the lifted
        one-particle space is a symmetric multiplication operator in the
        graph basis, instead of positing it as package 327 does).

This script supplies the machine evidence for the r1 package:

  Part A  corpus anchors, read live from chapters/ and the planning records
          (the two density anchors, the reality conventions, the absence of
          the term "graph basis", the Problem A status label, the caveat).
  Part B  re-derivation of the corpus identity div(theta_0 b) = (1/2) theta_0 F
          from b = A - dG, F = dA, theta_0 constant antisymmetric, plus the
          orbit invariance div(theta_0 dlambda) = 0 and the first-order
          coefficient of the relabelling Jacobian.
  Part C  the reality algebra: a commutator of self-adjoint operators is
          skew-adjoint, so [Y,Y] = i theta_0 forces theta_0 real; the reality
          chain for the first-order relabelling Jacobian.
  Part D  the reduction lemma: the multiplication-operator symmetry
          trichotomy (real basis / complex multiplier; real basis / complex
          multiplier; complex basis / real multiplier) and its connection to
          the package-327 first-order term W^T C_0 + C_0 W.
  Part E  the first-order behaviour of the two corpus density objects:
          the one-particle-space graph density (provenance-conditional) and
          the cut-relabeling Jacobian density, and their contrast.

Round 3 applies the gatekeeper's review-r2 findings F8, F9 and F10.  It is a
strict superset of round 2: all 40 r2 checks are copied byte-for-byte (A17 pins
the round-1 file), and the additions are

  A17    the round-1 pack is preserved byte-identical                [harness]
  A18    stronger (L-2) absence probe: orthonormal / eigenbasis / span /
         frame / "complete set" / "resolution of the identity" are all
         absent from the Darboux-lift region L3556-3700               [F5]
  A19    the three counting methods for "basis" (52 lines / 61
         substring / 49 word across appH; 0 / 0 / 0 in the lift
         region), so the absence is method-independent and A16's 52
         is recorded as a LINE count                                  [F5]
  D3b    a complex basis with a BILINEAR pairing still gives a symmetric
         W, so D3's failure of transpose symmetry is caused by the
         sesquilinear pairing, not by complexness alone               [F2]
  D6     W is symmetric but NOT diagonal for the pack's own basis with
         generic rho, and IS diagonal for constant rho: symmetry is not
         inherited from diagonality, so the round-1 gloss "diagonal in
         that basis, hence symmetric" is false                        [F2]
  D7     the discriminating instance for the weighting claim, in exact
         rational arithmetic: a symmetric non-diagonal T is symmetric
         unweighted but not rho-weighted, T = diag(1/rho)S is the
         converse, and only a multiplication operator is symmetric for
         both products                                                [F4]
  S6/S7  self-test perturbations for D7 and D6                        [F4, F2]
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

Deterministic; no RNG; exits nonzero on any failure.  Tool output is a check,
not a proof: the reasoning for every identity is in proposal-r3.md.
"""

import sys
import os
import re
import math
import hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CHAPTERS = os.path.join(ROOT, "chapters")
APPH = os.path.join(CHAPTERS, "appH-microscopic-proofs.tex")
CH17 = os.path.join(CHAPTERS, "ch17-agenda.tex")
FRONTIER = os.path.join(ROOT, "reports", "graph", "frontier.yaml")
LEDGER = os.path.join(ROOT, "reports", "ledger.md")
P327 = os.path.join(ROOT, "proposals",
                    "327-a-lifted-versus-prepared-state-identification")
P327_R4 = os.path.join(P327, "proposal-r4.md")
P327_REV4 = os.path.join(P327, "review-r4.md")
PROP_R3 = os.path.join(HERE, "proposal-r3.md")

RESULTS = []   # (name, ok, detail)


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    return ok


def fail(name, detail=""):
    return check(name, False, detail)


# ----------------------------------------------------------------------
# Part A - corpus anchors (live bytes)
# ----------------------------------------------------------------------

def sha256_16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def size_of(path):
    return os.path.getsize(path)


def read_text(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def read_lines(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read().splitlines()


def find_lines(lines, needle):
    """1-based line numbers containing needle."""
    return [i + 1 for i, ln in enumerate(lines) if needle in ln]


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


def part_A():
    # A1/A2: file pins (from review-r4 of package 327; tree is clean at HEAD).
    h_apph, h_ch17 = sha256_16(APPH), sha256_16(CH17)
    s_apph, s_ch17 = size_of(APPH), size_of(CH17)
    check("A1", h_apph == "360180a3619eddab" and s_apph == 1820239,
          "appH %s / %d B (pin 360180a3619eddab / 1820239)" % (h_apph, s_apph))
    check("A2", h_ch17 == "d21372c7cf796f05" and s_ch17 == 40850,
          "ch17 %s / %d B (pin d21372c7cf796f05 / 40850)" % (h_ch17, s_ch17))

    apph = read_text(APPH)
    lines = read_lines(APPH)

    # A3/A4: the one-particle-space / induced-density anchor (L3596-3597).
    frag_a = "graph restriction of the"
    frag_b = "constant-block one-particle space with the induced density."
    la, lb = find_lines(lines, frag_a), find_lines(lines, frag_b)
    check("A3", len(la) == 1 and la[0] == 3596, "anchor 'graph restriction of the' at %s (expect [3596])" % la)
    check("A4", len(lb) == 1 and lb[0] == 3597, "anchor '...with the induced density.' at %s (expect [3597])" % lb)

    # A5: the div identity anchor (L3657).
    frag_c = r"\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,"
    lc = find_lines(lines, frag_c)
    check("A5", len(lc) == 1 and lc[0] == 3657, "div identity at %s (expect [3657])" % lc)

    # A6: "graph basis" is absent from the whole manuscript.
    n_graph_basis = 0
    for fn in sorted(os.listdir(CHAPTERS)):
        if fn.endswith(".tex"):
            n_graph_basis += read_text(os.path.join(CHAPTERS, fn)).count("graph basis")
    check("A6", n_graph_basis == 0, "'graph basis' occurrences in chapters/*.tex = %d (expect 0)" % n_graph_basis)

    # A7: "induced density" occurs exactly 3 times inside the Darboux-lift
    #     payload range L3556-3700 (L3595, L3597, L3664).
    window = lines[3555:3700]
    hits = [3556 + i for i, ln in enumerate(window) if "induced density" in ln]
    check("A7", hits == [3595, 3597, 3664], "'induced density' in L3556-3700 at %s (expect [3595,3597,3664])" % hits)

    # A8: b = A - dG anchor (L3565).
    frag_d = r"b=A-\partial G\) for the first-order profile of the background"
    ld = find_lines(lines, frag_d)
    check("A8", len(ld) == 1 and ld[0] == 3565, "b=A-dG anchor at %s (expect [3565])" % ld)

    # A9: Darboux tuple definition, theta_0 constant (L2225).
    frag_e = "a Darboux tuple if \\([Y^\\mu,Y^\\nu]=\\mathrm i\\theta_0^{\\mu\\nu}\\) with \\(\\theta_0\\) constant and nondegenerate"
    le = find_lines(lines, frag_e)
    check("A9", len(le) == 1 and le[0] == 2225, "Darboux-tuple definition at %s (expect [2225])" % le)

    # A10: tuple data, G self-adjoint, A square-integrable, F=dA (L2649).
    frag_f = "with square-integrable \\(A\\) and \\(F=\\mathrm dA\\), and let \\(G\\) be self-adjoint with square-integrable \\(\\partial G\\)"
    lf = find_lines(lines, frag_f)
    check("A10", len(lf) == 1 and lf[0] == 2649, "tuple-data anchor at %s (expect [2649])" % lf)

    # A11: the standing caveat (L3719-3721).
    frag_g = "sub-problem is part of the statement of Assumption~\\ref{ass:dictionary},"
    lg = find_lines(lines, frag_g)
    check("A11", len(lg) == 1 and lg[0] == 3720, "caveat fragment at %s (expect [3720])" % lg)

    # A12: Problem A status label (L16-17).
    frag_h = "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."
    lh = find_lines(lines, frag_h)
    check("A12", 16 in lh,
          "Problem A status label line in %s (expect 16; sentence shared by Problems A/E/N)" % lh)

    # A13: the constant-block CCR data is real (L2902, L2905).
    frag_i = "let \\(\\Xi\\) be real, antisymmetric, bounded"
    frag_j = "since \\(O_\\epsilon\\) is real orthogonal"
    li, lj = find_lines(lines, frag_i), find_lines(lines, frag_j)
    check("A13", len(li) == 1 and len(lj) == 1,
          "real Xi at %s (expect one of [2902]); real orthogonal O at %s (expect one of [2905])" % (li, lj))

    # A14: the frontier edge exists and is untried at rank 1.
    fr = read_text(FRONTIER)
    edge = "  - id: A.route-b.induced-density-symmetry-from-corpus\n"
    has_edge = edge in fr
    rank1 = untried = False
    if has_edge:
        idx = fr.index(edge)
        nxt = fr.find("\n  - id: ", idx + len(edge))
        block = fr[idx: nxt if nxt != -1 else idx + 8000]
        rank1 = "rank_post337: 1" in block
        untried = "state: untried" in block
    check("A14", has_edge and rank1 and untried,
          "frontier edge present=%s rank1=%s untried=%s" % (has_edge, rank1, untried))

    # A15: the package-327 record exists in the ledger (target context).
    led = read_text(LEDGER)
    n327 = led.count("## 327-a-lifted-versus-prepared-state-identification")
    check("A15", n327 == 1, "ledger '## 327-...' heading count = %d (expect 1)" % n327)

    # A16: the word "basis" is absent from the ENTIRE Darboux-lift region
    #     (L3556-3700), although the corpus uses it elsewhere (eigenbases etc.).
    #     This pins the (L-2) absence: the lift construction records no basis
    #     under any name in this region.
    lift = lines[3555:3700]          # 1-indexed L3556..L3700, same window as A7
    nb_lift = sum(1 for ln in lift if "basis" in ln.lower())
    nb_all = sum(1 for ln in lines if "basis" in ln.lower())
    check("A16", nb_lift == 0 and nb_all > 0,
          "'basis' in Darboux-lift region L3556-3700 = %d (expect 0); in appH overall = %d "
          "(>0: the region is specifically basis-free)" % (nb_lift, nb_all))

    # A17: the round-1 pack is preserved byte-identical.  A round never overwrites
    #      an earlier round, so the r1 baseline the gatekeeper re-ran still exists.
    r1p = os.path.join(HERE, "verify_328_r1.py")
    h1, s1 = sha256_16(r1p), size_of(r1p)
    check("A17", h1 == "d80a93f075270ab5" and s1 == 26021,
          "verify_328_r1.py %s / %d B (pin d80a93f075270ab5 / 26021; the r1 pack is untouched)"
          % (h1, s1))

    # A18: the stronger (L-2) absence probe recorded in review-r1: six further
    #      basis-synonym terms are absent from the ENTIRE Darboux-lift region,
    #      not just the word "basis".  This improves the (L-2) evidence.
    SYN = ["orthonormal", "eigenbasis", "span", "frame",
           "complete set", "resolution of the identity"]
    lift_low = [ln.lower() for ln in lift]
    hits = dict((t, sum(1 for ln in lift_low if t in ln)) for t in SYN)
    across = dict((t, sum(ln.lower().count(t) for ln in lines)) for t in SYN)
    check("A18", all(v == 0 for v in hits.values()),
          "basis synonyms, substring hits in Darboux-lift region L3556-3700: %s (expect all 0); "
          "occurrences across appH: %s" % (hits, across))

    # A19: A16's "52" is a LINE count, not an occurrence count.  Record all three
    #      counting methods so the absence claim does not depend on the method
    #      chosen: the lift region is 0 under every one of them, and the appH
    #      counts are pinned exactly (52 lines / 61 substring / 49 word).
    pats = r"(?<![A-Za-z])basis(?![A-Za-z])"
    nb_lines_all = sum(1 for ln in lines if "basis" in ln.lower())
    nb_sub_all = sum(ln.lower().count("basis") for ln in lines)
    nb_word_all = sum(len(re.findall(pats, ln.lower())) for ln in lines)
    nb_lines_lift = sum(1 for ln in lift if "basis" in ln.lower())
    nb_sub_lift = sum(ln.lower().count("basis") for ln in lift)
    nb_word_lift = sum(len(re.findall(pats, ln.lower())) for ln in lift)
    check("A19", (nb_lines_all, nb_sub_all, nb_word_all) == (52, 61, 49)
          and (nb_lines_lift, nb_sub_lift, nb_word_lift) == (0, 0, 0),
          "'basis' across appH: lines=%d substring=%d word=%d; in L3556-3700: lines=%d substring=%d "
          "word=%d - the absence is method-independent and A16's 52 is the LINE count"
          % (nb_lines_all, nb_sub_all, nb_word_all, nb_lines_lift, nb_sub_lift, nb_word_lift))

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


# ----------------------------------------------------------------------
# Part B - the divergence identity (symbolic + 4D point check)
# ----------------------------------------------------------------------

def part_B():
    import sympy as sp

    y1, y2 = sp.symbols("y1 y2")
    A1 = sp.Function("A1")(y1, y2)
    A2 = sp.Function("A2")(y1, y2)
    G = sp.Function("G")(y1, y2)
    theta = sp.symbols("theta")

    # 2D constant antisymmetric theta_0 = theta * [[0,1],[-1,0]].
    b1 = A1 - sp.diff(G, y1)
    b2 = A2 - sp.diff(G, y2)
    # (theta_0 b)^1 = theta*b2 ; (theta_0 b)^2 = -theta*b1
    div = sp.diff(theta * b2, y1) + sp.diff(-theta * b1, y2)
    F12 = sp.diff(A2, y1) - sp.diff(A1, y2)
    # theta_0 F = theta_0^{ab} F_{ab} = 2*theta*F12 ; (1/2) theta_0 F = theta*F12
    half_theta0F = theta * F12

    resid = sp.simplify(div - half_theta0F)
    check("B1", resid == 0, "2D symbolic: div(theta_0 b) - (1/2) theta_0 F = %s (expect 0)" % resid)

    # B2 (teeth): a SYMMETRIC theta_0 breaks the identity.
    # symmetric S = [[0,1],[1,0]]: div(S b) = d1 b2 + d2 b1 ; (1/2) S F = 0 (S sym x F antisym)
    sb1, sb2 = b1, b2
    div_s = sp.diff(sb2, y1) + sp.diff(sb1, y2)
    # evaluate on a concrete instance to show nonzero
    inst = {A1: y1 * y2, A2: sp.Integer(0), G: sp.Integer(0)}
    val = div_s.subs(inst)
    check("B2", sp.simplify(val) != 0,
          "teeth: symmetric theta_0 gives div - (1/2)theta_0 F = %s != 0 (antisymmetry load-bearing)" % sp.simplify(val))

    # B3: orbit invariance div(theta_0 dlambda) = 0 for constant theta_0.
    lam = sp.Function("lam")(y1, y2)
    z1 = theta * sp.diff(lam, y2)
    z2 = -theta * sp.diff(lam, y1)
    div_z = sp.simplify(sp.diff(z1, y1) + sp.diff(z2, y2))
    check("B3", div_z == 0, "orbit invariance div(theta_0 dlam) = %s (expect 0)" % div_z)

    # B4: first-order coefficient of the relabelling Jacobian det(I + eps D zeta)
    #     equals tr(D zeta) = div(theta_0 b) = (1/2) theta_0 F.
    eps = sp.symbols("eps")
    zeta1 = theta * b2
    zeta2 = -theta * b1
    J = sp.Matrix([[sp.diff(zeta1, y1), sp.diff(zeta1, y2)],
                   [sp.diff(zeta2, y1), sp.diff(zeta2, y2)]])
    I2 = sp.eye(2)
    det_series = sp.series((I2 + eps * J).det(), eps, 0, 2).removeO()
    coeff_eps = det_series.coeff(eps, 1)
    check("B4", sp.simplify(coeff_eps - half_theta0F) == 0,
          "d/deps det(I+eps D zeta)|_0 = %s = (1/2) theta_0 F (residual %s)" %
          (sp.simplify(coeff_eps), sp.simplify(coeff_eps - half_theta0F)))

    # B5: 4D point check with a concrete constant antisymmetric theta_0 and
    #     concrete smooth A, G - guards the index contraction.
    ys = sp.symbols("y0:4")
    Aexpr = [ys[0]**2 * ys[3] + sp.sin(ys[1]),
             ys[1] * ys[2] * ys[3],
             sp.exp(ys[0]) * sp.cos(ys[3]),
             ys[2]**2 + sp.Rational(1, 2) * ys[1]]
    Gexpr = ys[0] * ys[1] + ys[2]**3 - sp.sin(ys[3])
    bexpr = [Aexpr[mu] - sp.diff(Gexpr, ys[mu]) for mu in range(4)]
    Fexpr = [[sp.diff(Aexpr[b], ys[a]) - sp.diff(Aexpr[a], ys[b]) for b in range(4)] for a in range(4)]
    th0 = sp.Matrix([[0, sp.Rational(7, 10), sp.Rational(-3, 10), sp.Rational(2, 10)],
                     [sp.Rational(-7, 10), 0, sp.Rational(4, 10), sp.Rational(-5, 10)],
                     [sp.Rational(3, 10), sp.Rational(-4, 10), 0, sp.Rational(6, 10)],
                     [sp.Rational(-2, 10), sp.Rational(5, 10), sp.Rational(-6, 10), 0]])
    check("B5a", th0 == -th0.T, "4D theta_0 antisymmetric")
    pt = {ys[0]: sp.Rational(3, 10), ys[1]: sp.Rational(-2, 10),
          ys[2]: sp.Rational(5, 10), ys[3]: sp.Rational(1, 10)}
    lhs = sum(th0[a, b] * sp.diff(bexpr[b], ys[a]) for a in range(4) for b in range(4)).subs(pt)
    rhs = sp.Rational(1, 2) * sum(th0[a, b] * Fexpr[a][b] for a in range(4) for b in range(4)).subs(pt)
    check("B5", abs(float(lhs - rhs)) < 1e-12,
          "4D point check: div(theta_0 b) = %s vs (1/2) theta_0 F = %s (residual %s)" %
          (sp.N(lhs, 12), sp.N(rhs, 12), sp.N(lhs - rhs, 3)))


# ----------------------------------------------------------------------
# Part C - reality algebra
# ----------------------------------------------------------------------

def part_C():
    import numpy as np

    # C1: a commutator of Hermitian matrices is skew-adjoint.
    P = np.array([[2.0, 1.0 + 0.5j, 0.3],
                  [1.0 - 0.5j, -1.0, 0.2 + 0.1j],
                  [0.3, 0.2 - 0.1j, 0.5]], dtype=complex)
    Q = np.array([[0.7, 0.1j, 1.0 + 0.2j],
                  [-0.1j, 1.3, 0.4],
                  [1.0 - 0.2j, 0.4, -0.9]], dtype=complex)
    P = P + P.conj().T
    P = P / 2  # ensure Hermitian (it already is; this is a no-op safeguard)
    Q = Q + Q.conj().T
    Q = Q / 2
    assert np.allclose(P, P.conj().T) and np.allclose(Q, Q.conj().T)
    comm = P @ Q - Q @ P
    skew_res = np.max(np.abs(comm.conj().T + comm))
    check("C1", skew_res < 1e-12,
          "([P,Q])^* + [P,Q] residual = %.2e (commutator of self-adjoint is skew-adjoint)" % skew_res)

    # C2: if [Y,Y] = i*theta_0*1 (central) with theta_0 a scalar, skew-adjointness
    #     forces theta_0 real.  Teeth: a complex theta_0 makes i*theta_0*1 non-skew.
    def skew_res_scalar(m):
        M = 1j * m * np.eye(2)
        return np.max(np.abs(M.conj().T + M))
    res_real = skew_res_scalar(2.0)
    res_cplx = skew_res_scalar(2.0 + 3.0j)
    check("C2", res_real < 1e-12 and res_cplx > 1e-12,
          "i*theta_0*1 skew-adjoint: theta_0=2 -> %.1e (ok); theta_0=2+3i -> %.3e (teeth fires)" %
          (res_real, res_cplx))

    # C3: reality chain for the first-order relabelling Jacobian.
    #     theta_0 real, F real  =>  (1/2) theta_0 F real;  A real, dG real => b real.
    th0r = np.array([[0.0, 0.7], [-0.7, 0.0]])
    Fr = np.array([[0.0, 1.3], [-1.3, 0.0]])
    half = 0.5 * float(np.sum(th0r * Fr))          # theta_0^{ab} F_{ab} / 2
    imag = abs(np.imag(half))
    check("C3", imag == 0.0,
          "(1/2) theta_0 F = %s real (imag %s); reality of b: A,dG real => b real (chain recorded)" %
          (half, imag))


# ----------------------------------------------------------------------
# Part D - the multiplication-operator symmetry trichotomy (reduction lemma)
# ----------------------------------------------------------------------

def _real_basis(n, k):
    """Deterministic real orthonormal basis: discrete sine modes."""
    cols = []
    for j in range(1, k + 1):
        v = np.array([math.sqrt(2.0 / (n + 1)) *
                      math.sin(math.pi * j * (p + 1) / (n + 1)) for p in range(n)])
        cols.append(v)
    E = np.column_stack(cols)
    return E


def _densities(n):
    rho_r = np.array([1.0 + 0.5 * math.sin(2 * math.pi * (p + 1) / n) for p in range(n)])
    rho_c = rho_r + 0.3j * np.array([math.cos(2 * math.pi * (p + 1) / n) for p in range(n)])
    return rho_r, rho_c


def part_D():
    import numpy as np
    n, k = 6, 3
    E = _real_basis(n, k)
    orth = np.max(np.abs(E.T @ E - np.eye(k)))
    check("D0", orth < 1e-12, "real basis orthonormality residual = %.2e" % orth)

    rho_r, rho_c = _densities(n)

    # D1: real basis + real multiplier, bilinear pairing W = E^T diag(rho) E.
    W1 = E.T @ (rho_r[:, None] * E)
    sym1 = np.max(np.abs(W1 - W1.T))
    img1 = np.max(np.abs(W1.imag))
    check("D1", sym1 < 1e-12 and img1 < 1e-12,
          "real basis + real rho: W real symmetric (sym resid %.1e, imag %.1e)" % (sym1, img1))

    # D2: real basis + complex multiplier: W is complex SYMMETRIC but not real.
    W2 = E.T @ (rho_c[:, None] * E)
    sym2 = np.max(np.abs(W2 - W2.T))
    img2 = np.max(np.abs(W2.imag))
    check("D2", sym2 < 1e-12 and img2 > 1e-2,
          "real basis + complex rho: W symmetric (resid %.1e) but NOT real (imag %.3e) - "
          "transpose symmetry needs no real rho; a real covariance factor does" % (sym2, img2))

    # D3: complex basis (phase-rotated) + real multiplier, sesquilinear pairing
    #     W = F^H diag(rho) F: Hermitian but NOT transpose-symmetric.
    phases = np.exp(1j * np.array([0.0, math.pi / 3, -math.pi / 4]))
    F = E * phases[None, :]
    herm_chk = np.max(np.abs(F.conj().T @ F - np.eye(k)))
    W3 = F.conj().T @ (rho_r[:, None] * F)
    herm3 = np.max(np.abs(W3 - W3.conj().T))
    asym3 = np.max(np.abs(W3 - W3.T))
    check("D3", herm_chk < 1e-12 and herm3 < 1e-12 and asym3 > 1e-2,
          "complex basis + real rho: W Hermitian (resid %.1e) but NOT symmetric (asym %.3e) - "
          "the transpose symmetry the 327 model needs fails in a complex basis" % (herm3, asym3))

    # D3b (review F2): separate BASIS-REALITY from PAIRING TYPE.  The failure of
    #     transpose symmetry in D3 is a consequence of the SESQUILINEAR pairing
    #     bundled with the complex basis, not of complexness alone: a complex
    #     basis with a BILINEAR pairing still gives a symmetric W, by commutativity
    #     of pointwise multiplication, though not Hermitian and not real.
    W3b = F.T @ (rho_r[:, None] * F)
    sym3b = np.max(np.abs(W3b - W3b.T))
    herm3b = np.max(np.abs(W3b - W3b.conj().T))
    img3b = np.max(np.abs(W3b.imag))
    check("D3b", sym3b < 1e-12 and herm3b > 1e-2 and img3b > 1e-2,
          "complex basis + BILINEAR pairing + real rho: W symmetric (resid %.1e) but NOT "
          "Hermitian (resid %.3e) and NOT real (imag %.3e) - D3's transpose-asymmetry is caused "
          "by the sesquilinear pairing, not by complexness alone" % (sym3b, herm3b, img3b))

    # D4: connection to the 327 first-order term W^T C_0 + C_0 W.
    C0 = np.array([[2.0, 1.0, 0.0], [1.0, 2.0, 1.0], [0.0, 1.0, 2.0]])  # SPD symmetric
    # symmetric W: W^T C0 + C0 W == {W, C0}
    anti = np.max(np.abs((W1.T @ C0 + C0 @ W1) - (W1 @ C0 + C0 @ W1)))
    # Hermitian-not-symmetric W: the transpose form differs from {W,C0} and is not real
    diff = np.max(np.abs((W3.T @ C0 + C0 @ W3) - (W3 @ C0 + C0 @ W3)))
    img4 = np.max(np.abs((W3.T @ C0 + C0 @ W3).imag))
    check("D4", anti < 1e-12 and diff > 1e-2 and img4 > 1e-2,
          "W symmetric => W^T C_0+C_0 W = {W,C_0} (resid %.1e); Hermitian-not-symmetric W => "
          "differs (resid %.3e) and is not real (imag %.3e)" % (anti, diff, img4))

    # D5: the symmetry mechanism is commutativity/reality, not the weighting.
    #     M_rho is symmetric for the UNWEIGHTED real inner product when rho real,
    #     and also for the rho-weighted inner product (M_rho commutes with itself).
    u = np.array([0.3, -0.5, 0.8, 0.1, -0.2, 0.4])
    v = np.array([0.6, 0.2, -0.4, 0.7, 0.1, -0.3])
    Mr_u = rho_r * u
    Mr_v = rho_r * v
    unweighted = abs(float(Mr_u @ v) - float(u @ Mr_v))
    weighted = abs(float((rho_r * Mr_u) @ v) - float((rho_r * u) @ Mr_v))
    check("D5", unweighted < 1e-12 and weighted < 1e-12,
          "M_rho symmetric for unweighted (resid %.1e) and rho-weighted (resid %.1e) real inner "
          "products - symmetry from commutativity, the weighting is how rho enters, not why it is symmetric"
          % (unweighted, weighted))

    # D6 (review F2): the symmetry of W does NOT come from diagonality.  For the
    #     pack's own sine basis and a generic (non-constant) rho the Gram matrix W
    #     is symmetric but carries large off-diagonal entries; with a CONSTANT
    #     multiplier it is rho*I, which is diagonal.  The round-1 gloss "M_rho is
    #     diagonal in that basis, hence symmetric" is therefore false as stated:
    #     (L-1) is that the density enters as POINTWISE MULTIPLICATION, whose matrix
    #     W_ij = <e_i, rho e_j> is symmetric by commutativity whether or not it is
    #     diagonal.
    off1 = np.max(np.abs(W1 - np.diag(np.diag(W1))))
    Wconst = E.T @ (2.0 * E)
    offconst = np.max(np.abs(Wconst - np.diag(np.diag(Wconst))))
    check("D6", sym1 < 1e-12 and off1 > 1e-2 and offconst < 1e-12,
          "W (real basis, generic rho) symmetric (resid %.1e) but NOT diagonal (max off-diagonal "
          "%.3e); with constant rho the Gram matrix IS diagonal (off-diagonal %.1e) - symmetry is "
          "not inherited from diagonality" % (sym1, off1, offconst))

    # D7 (review F4): the DISCRIMINATING instance, in exact rational arithmetic.
    #     D5 above is a consistency check: both of its residuals vanish by
    #     commutativity, so it cannot separate "the weighting matters" from "the
    #     weighting does not matter".  D7 does separate them.  The two real inner
    #     products do NOT have the same symmetry class:
    #       T1, symmetric and non-diagonal : symmetric for the unweighted product
    #           (residual exactly 0) but NOT for the rho-weighted one (residual
    #           exactly -124), and the weighted residual is exactly u^T [T1,diag(rho)] v;
    #       T2 = diag(1/rho) S with S symmetric non-diagonal : symmetric for the
    #           rho-weighted product (residual 0, because diag(rho) T2 = S is
    #           symmetric) but NOT for the unweighted one (residual exactly -47/2);
    #       M_sigma = diag(sigma), a multiplication operator : symmetric for BOTH,
    #           because diag(sigma) commutes with diag(rho).
    #     So "M_rho is symmetric" is a fact about M_rho being a MULTIPLICATION
    #     operator - commutativity of pointwise multiplication - not a triviality
    #     that holds for every operator, and not a consequence of the weighting.
    import sympy as sp
    R = sp.Rational
    n7 = 6
    rho7 = sp.diag(R(1), R(2), R(1), R(3), R(1), R(2))
    u7 = sp.Matrix([[R(3), R(-5), R(8), R(1), R(-2), R(4)]])
    v7 = sp.Matrix([R(6), R(2), R(-4), R(7), R(1), R(-3)])

    def _unw(T):
        return sp.simplify((u7 * T.T * v7)[0] - (u7 * T * v7)[0])

    def _wgt(T):
        return sp.simplify((u7 * T.T * rho7 * v7)[0] - (u7 * rho7 * T * v7)[0])

    T1 = sp.zeros(n7)
    for i in range(n7):
        T1[i, i] = R(2)
        if i > 0:
            T1[i, i - 1] = R(-1)
        if i < n7 - 1:
            T1[i, i + 1] = R(-1)
    Smat = sp.zeros(n7)
    for i in range(n7):
        Smat[i, i] = R(1)
        if i < n7 - 1:
            Smat[i, i + 1] = Smat[i + 1, i] = R(1, 2)
    T2 = rho7.inv() * Smat
    M7 = sp.diag(R(7, 10), R(-13, 10), R(1, 5), R(5, 2), R(1, 20), R(-9, 10))

    unw1, wgt1 = _unw(T1), _wgt(T1)
    comm1 = sp.simplify((u7 * (T1 * rho7 - rho7 * T1) * v7)[0])
    unw2, wgt2 = _unw(T2), _wgt(T2)
    unwM, wgtM = _unw(M7), _wgt(M7)
    ok7 = (T1 == T1.T
           and not (T1 == sp.diag(*T1.diagonal()))
           and unw1 == 0 and wgt1 != 0 and wgt1 == comm1
           and not (T2 == T2.T) and wgt2 == 0 and unw2 != 0
           and sp.simplify(rho7 * T2 - Smat) == sp.zeros(n7)
           and unwM == 0 and wgtM == 0
           and sp.simplify(M7 * rho7 - rho7 * M7) == sp.zeros(n7))
    check("D7", ok7,
          "exact rationals: T1 (symmetric, non-diagonal) unweighted %s / weighted %s, and the "
          "weighted residual equals u^T[T1,diag(rho)]v; T2 = diag(1/rho)S unweighted %s / weighted "
          "%s with diag(rho)T2 = S symmetric; multiplication operator M_sigma unweighted %s / "
          "weighted %s with [M_sigma,diag(rho)] = 0 - the two products have DIFFERENT symmetry "
          "classes and only a multiplication operator is symmetric for both"
          % (unw1, wgt1, unw2, wgt2, unwM, wgtM))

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


# ----------------------------------------------------------------------
# Part E - the two density objects at first order
# ----------------------------------------------------------------------

def part_E():
    import sympy as sp

    # E1: the one-particle-space graph density w = sqrt(1+|grad h|^2), h = eps*eta,
    #     is 1 + O(eps^2): trivial at first order.  PROVENANCE-CONDITIONAL: the
    #     formula is from package 325 (not integrated); the corpus records no formula.
    y1, y2, eps = sp.symbols("y1 y2 eps")
    eta = sp.sin(y1) * sp.cos(y2)
    g2 = sp.diff(eta, y1)**2 + sp.diff(eta, y2)**2
    w = sp.sqrt(1 + eps**2 * g2)
    dw = sp.series(w, eps, 0, 3).removeO()       # 1 + (eps^2/2) g2 + O(eps^4)
    first_deriv = sp.diff(w, eps).subs(eps, 0)
    check("E1", sp.simplify(first_deriv) == 0 and sp.simplify(dw - (1 + eps**2 * g2 / 2)) == 0,
          "graph density w=sqrt(1+eps^2|grad eta|^2): dw/deps|_0 = %s, w = 1 + (eps^2/2)|grad eta|^2 + O(eps^4) "
          "(provenance-conditional: formula is 325's, not the corpus's)" % sp.simplify(first_deriv))

    # E2: the cut-relabeling Jacobian density is NON-trivial at first order:
    #     d/deps det(D T_eps)|_0 = div(theta_0 b) = (1/2) theta_0 F.
    #     Concrete 2D: theta_0^{12}=theta, A=(0, B y1), so F12 = B; add G to test cancellation.
    thv, Bv = sp.Rational(7, 10), sp.Rational(13, 10)
    # zeta = theta_0 b, b = A - dG, G = 0.2 y1 y2
    # b1 = 0 - 0.2 y2 ; b2 = B y1 - 0.2 y1
    # zeta1 = theta*b2 ; zeta2 = -theta*b1
    yy1, yy2 = sp.symbols("yy1 yy2")
    b1c = -sp.Rational(2, 10) * yy2
    b2c = Bv * yy1 - sp.Rational(2, 10) * yy1
    z1c = thv * b2c
    z2c = -thv * b1c
    Jc = sp.Matrix([[sp.diff(z1c, yy1), sp.diff(z1c, yy2)],
                    [sp.diff(z2c, yy1), sp.diff(z2c, yy2)]])
    ec = sp.symbols("ec")
    detc = sp.series((sp.eye(2) + ec * Jc).det(), ec, 0, 2).removeO()
    coeff = sp.simplify(detc.coeff(ec, 1))
    half_theta0F = thv * Bv      # (1/2) theta_0 F = theta * F12 = theta * B
    check("E2", sp.simplify(coeff - half_theta0F) == 0,
          "relabeling Jacobian: d/deps det(I+eps D zeta)|_0 = %s = (1/2) theta_0 F = %s "
          "(G terms cancel; NON-trivial at first order)" % (coeff, half_theta0F))

    # E3: the contrast.  E1 first-order coefficient 0 vs E2 first-order coefficient
    #     theta*B != 0.  The two corpus density objects differ at first order unless
    #     F = 0, so identifying the sub-lemma W with the one-particle-space density
    #     is a non-trivial interpretive step (327 Reading A), not a corpus identity.
    contrast = (half_theta0F != 0)
    check("E3", contrast,
          "contrast: graph-density first-order coefficient 0 vs relabeling-Jacobian coefficient %s != 0; "
          "the two densities differ at first order unless F=0" % half_theta0F)


# ----------------------------------------------------------------------
# runner + self-test
# ----------------------------------------------------------------------

def run_all():
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()


def report():
    n_fail = 0
    for name, ok, detail in RESULTS:
        tag = "PASS" if ok else "FAIL"
        if not ok:
            n_fail += 1
        print("%-5s %-4s | %s" % (tag, name, detail))
    print("--- summary: %d checks, %d failures ---" % (len(RESULTS), n_fail))
    return n_fail


# --- self-test: injected perturbations that MUST fire (checks have teeth) ---

def selftest():
    import copy
    fired = 0
    total = 0

    def expect_fire(label, fn):
        nonlocal fired, total
        total += 1
        before = len(RESULTS)
        RESULTS.clear()
        try:
            fn()
            ok = any(not okk for (_n, okk, _d) in RESULTS)
        except Exception:
            ok = True
        RESULTS.clear()
        if ok:
            fired += 1
            print("FIRED  %s" % label)
        else:
            print("DEAD   %s (perturbation did not break the check)" % label)

    # S1: B1 with the factor 1/2 dropped -> identity must break.
    def s1():
        import sympy as sp
        y1, y2 = sp.symbols("y1 y2")
        A1 = sp.Function("A1")(y1, y2); A2 = sp.Function("A2")(y1, y2)
        G = sp.Function("G")(y1, y2); theta = sp.symbols("theta")
        b1 = A1 - sp.diff(G, y1); b2 = A2 - sp.diff(G, y2)
        div = sp.diff(theta * b2, y1) + sp.diff(-theta * b1, y2)
        F12 = sp.diff(A2, y1) - sp.diff(A1, y2)
        wrong = sp.simplify(div - 2 * theta * F12)   # dropped the 1/2: claims div = theta_0 F = 2*theta*F12
        check("S1", wrong == 0, "dropped-1/2 identity residual %s (should be nonzero)" % wrong)
    expect_fire("S1 B1 factor-1/2 dropped", s1)

    # S2: B3 with a VARIABLE theta_0 -> orbit invariance must break.
    def s2():
        import sympy as sp
        y1, y2 = sp.symbols("y1 y2")
        th = sp.Function("th")(y1, y2)
        lam = sp.Function("lam")(y1, y2)
        z1 = th * sp.diff(lam, y2); z2 = -th * sp.diff(lam, y1)
        div_z = sp.simplify(sp.diff(z1, y1) + sp.diff(z2, y2))
        check("S2", div_z == 0, "variable-theta_0 orbit invariance residual %s (should be nonzero)" % div_z)
    expect_fire("S2 B3 variable theta_0", s2)

    # S3: D3 with a REAL basis -> the "not symmetric" clause must break.
    def s3():
        import numpy as np
        E = _real_basis(6, 3)
        rho_r, _ = _densities(6)
        W = E.T @ (rho_r[:, None] * E)      # real basis, bilinear: symmetric
        asym = np.max(np.abs(W - W.T))
        check("S3", asym > 1e-2, "real-basis 'asymmetric' residual %.1e (should be ~0, i.e. clause breaks)" % asym)
    expect_fire("S3 D3 real basis (clause breaks)", s3)

    # S4: E2 with F = 0 (A a gradient) -> first-order coefficient must vanish.
    def s4():
        import sympy as sp
        yy1, yy2 = sp.symbols("yy1 yy2")
        thv = sp.Rational(7, 10)
        # A = grad(y1^2 y2) -> F = 0; b = A - dG with G=0
        A1c = 2 * yy1 * yy2; A2c = yy1**2
        b1c, b2c = A1c, A2c
        z1c = thv * b2c; z2c = -thv * b1c
        Jc = sp.Matrix([[sp.diff(z1c, yy1), sp.diff(z1c, yy2)],
                        [sp.diff(z2c, yy1), sp.diff(z2c, yy2)]])
        ec = sp.symbols("ec")
        detc = sp.series((sp.eye(2) + ec * Jc).det(), ec, 0, 2).removeO()
        coeff = sp.simplify(detc.coeff(ec, 1))
        check("S4", coeff != 0, "F=0 relabeling coefficient %s (should be 0; nonzero means teeth inverted)" % coeff)
    expect_fire("S4 E2 F=0 (coefficient should vanish)", s4)

    # S5: A6 counting mechanism on a string that DOES contain the term.
    def s5():
        cnt = "the graph basis is here".count("graph basis")
        check("S5", cnt == 0, "counterfeit 'graph basis' count %d (should be >0, control fires)" % cnt)
    expect_fire("S5 A6 counterfeit presence", s5)

    # S6 (review F4): D7 must have teeth.  Replace the symmetric non-diagonal T1
    #     by a DIAGONAL symmetric operator, which commutes with diag(rho); the
    #     "weighted residual is nonzero" clause must then fail.
    def s6():
        import sympy as sp
        R = sp.Rational
        rho7 = sp.diag(R(1), R(2), R(1), R(3), R(1), R(2))
        u7 = sp.Matrix([[R(3), R(-5), R(8), R(1), R(-2), R(4)]])
        v7 = sp.Matrix([R(6), R(2), R(-4), R(7), R(1), R(-3)])
        Td = sp.diag(R(5), R(-2), R(1), R(4), R(0), R(3))
        wgt = sp.simplify((u7 * Td.T * rho7 * v7)[0] - (u7 * rho7 * Td * v7)[0])
        check("S6", wgt != 0,
              "diagonal (commuting) weight operator: weighted residual %s (expect 0; a nonzero "
              "value would mean the teeth are inverted)" % wgt)
    expect_fire("S6 D7 operator made diagonal (commutes with diag(rho))", s6)

    # S7 (review F2): D6 must have teeth.  With a CONSTANT multiplier the Gram
    #     matrix becomes rho*I, which IS diagonal, so the "W is not diagonal"
    #     clause must fail.
    def s7():
        import numpy as np
        E = _real_basis(6, 3)
        W = E.T @ (2.0 * E)
        off = np.max(np.abs(W - np.diag(np.diag(W))))
        check("S7", off > 1e-2,
              "constant-rho Gram off-diagonal %.1e (expect ~0, i.e. the not-diagonal clause "
              "breaks)" % off)
    expect_fire("S7 D6 constant rho (Gram becomes diagonal)", s7)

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

    print("--- selftest summary: %d perturbations, %d dead controls ---" % (total, total - fired))
    return total - fired


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        run_all()
        base_fail = report()
        dead = selftest()
        sys.exit(1 if (base_fail or dead) else 0)
    else:
        run_all()
        sys.exit(1 if report() else 0)