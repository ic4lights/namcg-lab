#!/usr/bin/env python3
"""Build proposal-r2.md from proposal-r1.md, applying the gatekeeper's round-1 revisions.

Round 1's verdict was ACCEPT WITH REQUIRED REVISIONS with no blocking finding and the explicit
statement that the payload does not change. All three findings are errors in this proposal's own
supporting prose. This script therefore

  * reads proposal-r1.md as bytes and asserts its pin, so the reviewed artefact is never edited;
  * writes a NEW file proposal-r2.md;
  * generates every new citation from the live manuscript bytes rather than retyping it, which is
    the discipline this folder learned after shell quoting corrupted a citation in round 1;
  * counts its own citations and shorthand tokens by the same regexes the audit uses, so the
    reproduction pack quotes measured numbers rather than predicted ones;
  * asserts, before writing, that the span from "## Proposed changes" to "## Verification scripts"
    is BYTE-IDENTICAL to round 1's, so the accepted payload cannot be contaminated by a prose
    correction;
  * asserts that every anchor it uses occurs exactly once, and fails loudly otherwise.

New prose is ASCII-only on purpose: the Unicode in this file (em-dashes, section signs, Greek)
lives in round-1 lines and in quoted manuscript lines that are moved or extracted, never retyped.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch_353_r2.py
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
R1 = os.path.join(HERE, "proposal-r1.md")
R2 = os.path.join(HERE, "proposal-r2.md")
REVIEW_REL = "proposals/353-composite-metric-definition-coherence/review-r1.md"

R1_BYTES = 82714
R1_SHA1 = "8af502ba596c8b0fa9bf9908da77b8e85c49d8b1"

CH01 = "chapters/ch01-geometrogenesis.tex"
CH02 = "chapters/ch02-preliminaries.tex"
CH03 = "chapters/ch03-matrix-action.tex"
CH04 = "chapters/ch04-vierbein-emergence.tex"
CH05 = "chapters/ch05-lorentz-decomposition.tex"
CH06 = "chapters/ch06-entanglement-equilibrium.tex"
CH07 = "chapters/ch07-massless-tensor.tex"
CH09 = "chapters/ch09-ultraviolet.tex"
CH10 = "chapters/ch10-lorentz-locking.tex"
CH16 = "chapters/ch16-falsifiers.tex"
CH17 = "chapters/ch17-agenda.tex"

CITE_RX = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:tex|md|py))`\s+L(\d+)\s+-\s+'([^']*)'")
SHORT_RX = re.compile(r"\bch(\d{2})\s+L(\d+)")

LINE_CACHE = {}
REPORT = []


def note(msg):
    REPORT.append(msg)
    print(msg)


def lines_of(rel):
    if rel not in LINE_CACHE:
        with open(os.path.join(ROOT, rel), "rb") as fh:
            raw = fh.read()
        eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
        LINE_CACHE[rel] = [x.decode("utf-8") for x in raw.split(eol)]
    return LINE_CACHE[rel]


def cite(rel, ln, frag=None):
    """Emit one mandated-form citation, quoted from the live bytes. Never retyped.

    frag is a spec, not a quote:
      None      the whole stripped line;
      ">>MARK"  the suffix of the line starting at MARK;
      "MARK"    the prefix of the line before MARK.
    Two manuscript lines carry an ASCII apostrophe (ch04 L285 and ch09 L399) and cannot be
    quoted wholesale, because the audit's citation form delimits the quote with single quotes.
    The specs below route around them without retyping any manuscript text.
    """
    s = lines_of(rel)[ln - 1]
    if frag is None:
        q = s.strip()
    elif frag.startswith(">>"):
        m = frag[2:]
        assert m in s, ("suffix marker not in line", rel, ln, m)
        q = s[s.index(m):].strip()
    else:
        assert frag in s, ("marker not in line", rel, ln, frag)
        q = s.split(frag, 1)[0].strip()
    assert q, (rel, ln)
    assert q in s, ("quote is not a substring of the line", rel, ln)
    assert "'" not in q, ("quoted text contains an ASCII apostrophe", rel, ln, q)
    return "- `%s` L%d - '%s'" % (rel, ln, q)


def cite_block(pairs):
    return [cite(rel, ln, frag) for rel, ln, frag in pairs]


def sha(p):
    with open(p, "rb") as fh:
        b = fh.read()
    return len(b), hashlib.sha1(b).hexdigest()


# ----------------------------------------------------------------------------- anchors

def find1(lines, pred, lo=0, hi=None, what=""):
    hi = len(lines) if hi is None else hi
    hits = [i for i in range(lo, hi) if pred(lines[i])]
    assert len(hits) == 1, ("anchor not unique", what, len(hits),
                            [lines[i][:70] for i in hits[:4]])
    return hits[0]


def starts(p):
    return lambda s: s.startswith(p)


def contains(p):
    return lambda s: p in s


def section_bounds(lines, heading):
    idx = [i for i, l in enumerate(lines) if l.startswith("## ")]
    for j, i in enumerate(idx):
        if lines[i].strip() == heading:
            return i, (idx[j + 1] if j + 1 < len(idx) else len(lines))
    raise KeyError(heading)


def table_end(lines, i):
    k = i
    while lines[k].startswith("|"):
        k += 1
    return k


# ----------------------------------------------------------------------------- citations

# Every non-appH use site of the five labels, in the order census_353_r2.py section (2) prints
# them per label. appH's sites are not quoted here (53 occurrences over 36 lines); they are
# listed site by site in out-r2-census.txt and the proposal says so.
CENSUS_SITES = [
    ("eq:vev-is-frame", [
        (CH04, 110, None), (CH04, 158, None), (CH04, 396, None),
        (CH09, 294, None), (CH09, 396, None),
        (CH10, 187, None), (CH10, 385, None),
        (CH16, 34, None),
    ]),
    ("eq:g-from-e", [
        (CH03, 219, None),
        (CH04, 219, None), (CH04, 285, ">>means~"),
        (CH04, 322, None),
        (CH06, 92, None),
    ]),
    ("def:vierbein", [
        (CH04, 104, None), (CH04, 107, None), (CH04, 375, None), (CH04, 398, None),
        (CH09, 399, ">>Definition~"),
        (CH17, 31, None), (CH17, 227, None),
    ]),
    ("ass:nondeg", [
        (CH04, 102, None), (CH04, 112, None), (CH04, 159, None), (CH04, 177, None),
        (CH04, 182, None), (CH04, 317, None), (CH04, 394, None),
        (CH07, 357, None),
        (CH10, 144, None), (CH10, 180, None),
        (CH16, 36, None), (CH16, 88, None),
        (CH17, 30, None), (CH17, 207, None), (CH17, 331, None), (CH17, 352, None),
        (CH17, 717, None), (CH17, 737, None),
    ]),
    ("eq:naive-vierbein", [
        (CH04, 88, None), (CH04, 100, None),
    ]),
]

# R8's corrected reason names these lines. ch04 L37, ch04 L42 and ch02 L117 are already cited
# elsewhere in the proposal; they are repeated here so the R8 evidence stands alone.
R8_SITES = [
    (CH04, 37, None), (CH04, 42, None), (CH04, 62, None), (CH04, 63, None),
    (CH05, 31, None), (CH05, 33, None), (CH05, 34, None), (CH05, 47, None),
    (CH05, 50, None),
    (CH10, 202, None),
    (CH01, 49, None), (CH02, 117, None), (CH03, 924, None),
]

# F3's corrected statement names these lines.
F3_SITES = [
    (CH04, 44, None), (CH04, 47, None), (CH04, 49, None), (CH04, 51, None),
    (CH04, 119, None), (CH04, 122, None), (CH04, 132, None),
]

# The review's own finding headers, so each round-2 correction is pinned to the line that made it.
# A fragment spec of None quotes the whole stripped line; a string spec quotes everything
# before that marker in the line. Both are extracted from the live bytes: the review's finding
# headers carry em-dashes and Greek, and retyping them is exactly the error class this folder
# recorded after round 1's shell-quoting incident.
REVIEW_SITES = [
    (REVIEW_REL, 10, None),
    (REVIEW_REL, 58, "Location:"),
    (REVIEW_REL, 67, "Location:"),
    (REVIEW_REL, 69, "Location:"),
    (REVIEW_REL, 71, "My step-4 run"),
]


# ----------------------------------------------------------------------------- the build

def main():
    sys.dont_write_bytecode = True
    with open(R1, "rb") as fh:
        raw1 = fh.read()
    assert len(raw1) == R1_BYTES, ("proposal-r1.md size moved", len(raw1))
    assert hashlib.sha1(raw1).hexdigest() == R1_SHA1, "proposal-r1.md sha1 moved"
    text = raw1.decode("utf-8")
    assert "\r" not in text, "proposal-r1.md is not LF-only"
    lines = text.split("\n")
    note("read proposal-r1.md: %d B, %d lines, sha1 %s" % (len(raw1), len(lines), R1_SHA1[:12]))

    p_lo, _p_hi = section_bounds(lines, "## Proposed changes")
    v_lo, _v_hi = section_bounds(lines, "## Verification scripts")
    assert p_lo < v_lo
    payload_before = lines[p_lo:v_lo]
    note("payload span captured: lines %d..%d (%d lines)"
         % (p_lo + 1, v_lo, len(payload_before)))

    # ---------------------------------------------------------------- 1. title
    i = find1(lines, starts("# Proposal 353-composite-metric-definition-coherence, round 1"),
              what="title")
    lines[i] = "# Proposal 353-composite-metric-definition-coherence, round 2"
    note("1. title -> round 2")

    # ---------------------------------------------------------------- 2. F3 (Result)
    r_lo, r_hi = section_bounds(lines, "## Result")
    i0 = find1(lines, starts("Neither aspect can be repaired alone."), r_lo, r_hi, "F3 opener")
    assert lines[i0 + 1].startswith("ch04 records that the object cannot be typed at all"), i0
    lines[i0:i0 + 2] = [
        "Neither aspect can be repaired alone. **Fixing only the typing is wrong**, not merely",
        "incomplete. ch04 does type the object, with three indices, and what ch04 says of the",
        "typed object is that it is not a vierbein; the dangling-index defect is specific to the",
        "sites that drop the third index:",
    ]
    note("2a. F3 opener reworded (was: cannot be typed at all within the prescription)")

    r_lo, r_hi = section_bounds(lines, "## Result")
    i_app = find1(lines, contains("`chapters/appH-microscopic-proofs.tex` L8367 -"), r_lo, r_hi,
                  "F3 appH citation")
    extra = cite_block(F3_SITES)
    lines[i_app + 1:i_app + 1] = extra
    note("2b. F3 block gained %d citations (ch04 L44, L47, L49, L51, L119, L122, L132)"
         % len(extra))

    r_lo, r_hi = section_bounds(lines, "## Result")
    i_s = find1(lines, starts("so there is no contraction to insert."), r_lo, r_hi, "F3 so-line")
    assert lines[i_s + 1].startswith("package does not make."), i_s
    lines[i_s:i_s + 2] = [
        "so the object cannot be typed *as a vierbein* within the prescription, and there is no",
        "Lorentz-equivariant linear contraction to insert that would make it one. Supplying one",
        "would be a new mathematical claim, which this package does not make. ch04's own typing",
        "also shows what \"fixing only the typing\" would buy: the prescription written with the",
        "index ch04 keeps evaluates to the zero tensor at the constant vacuum (the citations",
        "above beginning at ch04 L44), so typing it correctly does not produce a frame at all.",
        "**Fixing only the attribution** leaves an ill-typed formula displayed as the",
    ]
    note("2c. F3 conclusion reworded; the round-1 line carrying the em-dashes is untouched")

    # ---------------------------------------------------------------- 3. change log
    h = find1(lines, lambda s: s.strip() == "## Result", what="Result heading")
    j = h + 1
    while lines[j].strip() == "":
        j += 1
    assert lines[j].startswith("**One root defect"), lines[j][:60]
    block = [
        "### What changed in round 2, and what did not",
        "",
        "The gatekeeper's verdict on round 1 carried no blocking finding and stated explicitly",
        "that the payload does not change:",
        "",
    ]
    block.extend(cite_block(REVIEW_SITES[:1]))
    block += [
        "",
        "F1, F2 and F3 are errors in this proposal's own supporting prose, not in the eleven",
        "manuscript edits; F4 is the gatekeeper's own disclosure. Each is pinned below to the line",
        "of `review-r1.md` that made it:",
        "",
    ]
    block.extend(cite_block(REVIEW_SITES[1:]))
    block += [
        "",
        "| finding | class | what changed in round 2 | what did NOT change |",
        "|---|---|---|---|",
        "| F1 | MAJOR | the section 1(f) label-census table's per-file column was wrong in 4 of 5 "
        "rows. It is now **measured**, not asserted: `census_353_r2.py` reads all 34 `.tex` files "
        "under `chapters/`, `figs/` and `frontmatter/` and prints every site with its file, line "
        "and macro. The corrected column is in section 1(f), every non-appH site is cited by line, "
        "and the counting convention is stated because it is load-bearing | the five totals "
        "(24, 17, 8, 42, 2), the eleven-site census, and every edit |",
        "| F2 | MINOR | residual R8 and decision D10 called the polar-decomposition sites a "
        "\"different object\". ch04 derives its L42 from its L37, so ch04 treats the two writings "
        "as the same condensate field with the tangent index placed differently. The stated reason "
        "is corrected | the DISPOSITION: R8 stays a disclosed, uncorrected residual and D10 stays "
        "a decision not to correct it |",
        "| F3 | MINOR | \"the object cannot be typed at all within the prescription\" overstates: "
        "ch04 does type it, as a three-index object, and says of it that it is not a vierbein. "
        "Reworded to \"cannot be typed *as a vierbein*\", and the argument is strengthened with "
        "ch04's own stronger statements | the claim that \"fixing only the typing is wrong\", and "
        "the non-separability determination |",
        "| F4 | disclosure | the gatekeeper's own step-4 run left `%TEMP%\\namcg353-cert-r1` "
        "behind, as residual R10 predicts. Round 2 re-ran step 4 and records the same outcome | "
        "`scripts/payload_kit.py` is not modified here; the proposal-only rule forbids it |",
        "",
        "**The payload is unchanged.** The eleven edits E1, E2, E3a, E3b, E4, E5, E6, E7, E8, E9 "
        "and E10 are carried forward byte-identically. `patch_353_r2.py` asserts, before writing "
        "this file, that the span from `## Proposed changes` to `## Verification scripts` is "
        "byte-identical to round 1's; no anchor, substitution, guard or site list is touched. The "
        "five spliced files re-hash to the round-1 POST values, re-measured rather than recalled "
        "(step 1 of the reproduction pack).",
        "",
        "**Round-2 artefacts added.** `census_353_r2.py` and `out-r2-census.txt` (the F1 "
        "measurement, read-only over the manuscript); `audit_353_r2.py` (the citation audit "
        "retargeted at this file, with a new pass that compares the section 1(f) table against the "
        "census capture cell by cell and carries two corruption controls); `patch_353_r2.py` (this "
        "file's own construction, with its report in `out-r2-patch.txt`); `pins_353_r2.py` and "
        "`out-r2-final-pins.txt`. Every round-1 file is untouched: `proposal-r1.md` is still "
        "82714 B, sha1 `8af502ba596c8b0fa9bf9908da77b8e85c49d8b1`, and `census_353_r2.py` "
        "re-pins it on every run.",
        "",
    ]
    lines[j:j] = block
    note("3. inserted the round-2 change log at the head of Result (%d lines, %d review citations)"
         % (len(block), len(REVIEW_SITES)))

    # ---------------------------------------------------------------- 4. F1 census table
    r_lo, r_hi = section_bounds(lines, "## Research and reasoning")
    a = find1(lines, starts("**(f) The rest of the book is already written against Repair II.**"),
              r_lo, r_hi, "1(f) header")
    b = find1(lines, starts("| `eq:naive-vierbein` (the abandoned leg)"), r_lo, r_hi,
              "1(f) naive row")
    assert a < b, (a, b)
    tab = [
        "| label | defined | used, occurrences [distinct lines] | per file, occurrences |",
        "|---|---|---|---|",
        "| `eq:vev-is-frame` (Repair II frame) | 1 (ch04 L91) | **24** [22] | appH 16, ch04 3, ch09 2, ch10 2, ch16 1 |",
        "| `eq:g-from-e` (composite metric) | 1 (ch04 L161) | **17** [17] | appH 12, ch04 3, ch03 1, ch06 1 |",
        "| `def:vierbein` (Repair I record) | 1 (ch04 L117) | 8 [8] | ch04 4, ch17 2, appH 1, ch09 1 |",
        "| `ass:nondeg` | 1 (ch04 L171) | **42** [35] | appH 24, ch04 7, ch17 6, ch10 2, ch16 2, ch07 1 |",
        "| `eq:naive-vierbein` (the abandoned leg) | 1 (ch04 L46) | **2** [2] | ch04 2 |",
    ]
    head = [
        "**(f) The rest of the book is already written against Repair II.** Label census. The five",
        "**totals** are from `verify_353_r1.py` section (3). The **per-file breakdown is measured,",
        "not asserted**: `census_353_r2.py` section (2) reads every `.tex` file under `chapters/`,",
        "`figs/` and `frontmatter/` - 34 files, each pinned by byte count and sha1 in its section",
        "(0) - and prints every use site with its file, line and macro. Round 1 printed a per-file",
        "column that no script in this folder produced. The gatekeeper's finding F1 is correct; the",
        "column below replaces it, and `audit_353_r2.py` pass (E) now compares this table against",
        "the census capture cell by cell.",
        "",
        "The counting convention is stated because it is load-bearing. A **use site** is one",
        "occurrence of `\\eqref{lab}`, `\\ref{lab}`, `\\autoref{lab}` or `\\cref{lab}` whose",
        "argument is exactly the label. The count is of **occurrences, not lines**, so a line",
        "carrying two references counts twice; that is the convention `verify_353_r1.py` section",
        "(3) uses and the one that reproduces the five totals. The bracketed figure is the number",
        "of **distinct lines**, because `grep -c` counts lines and the two conventions differ for",
        "two of the five labels: `eq:vev-is-frame` has 24 occurrences on 22 lines (appH L9340 and",
        "L9344 each carry two references) and `ass:nondeg` has 42 occurrences on 35 lines (appH",
        "carries 24 on 17). A reader who checks this table with a line-counting grep will see",
        "those two rows differ and should not read the difference as a discrepancy.",
        "",
    ]
    tail = [
        "",
        "Both `eq:naive-vierbein` sites are inside ch04 (L88 and L100); that row was correct in",
        "round 1. **ch17 carries no reference to `eq:vev-is-frame` and none to `eq:g-from-e`.**",
        "Round 1 listed ch17 in both of those rows; that was spurious and is removed. A negative",
        "cannot be cited by a line, so it is established by measurement plus an accounting",
        "argument: `census_353_r2.py` section (3) classifies *every* raw occurrence of each label",
        "string in the tree and reports, per label, `raw = used + defined + unclassified` with",
        "`unclassified = 0` (25 = 24+1+0, 18 = 17+1+0, 9 = 8+1+0, 43 = 42+1+0, 3 = 2+1+0), so no",
        "occurrence is hidden by a fifth macro form; section (4) reports 0 use sites behind an",
        "unescaped `%`, so none is commented out; section (5) compares the measured per-file",
        "column against the figures the gatekeeper reports, naming the review line each figure",
        "came from, and prints `disagreements: 0`; section (6) runs four controls, the last of",
        "which recounts every file with an independent whole-text regex and requires agreement",
        "with the line-by-line census on all 170 file-by-label pairs.",
        "",
        "Every use site outside appH in the table above is cited by line immediately below, so the",
        "column can be checked without re-running anything. appH's sites - 16, 12, 1 and 24",
        "occurrences over 14, 12, 1 and 17 lines - are listed site by site in",
        "`out-r2-census.txt` section (2); quoting 53 appH occurrences here would add bulk without",
        "adding a check, since `verify_353_r1.py` section (3) already prints the first six sites",
        "of each label and the census capture lists all of them.",
        "",
    ]
    cites = []
    for lab, pairs in CENSUS_SITES:
        cites.append("- **%s** - %d non-appH sites:" % (lab, len(pairs)))
        cites.extend(cite_block(pairs))
        cites.append("")
    cites.pop()
    lines[a:b + 1] = head + tab + tail + cites
    note("4. F1: replaced the 1(f) census block with the measured table and %d site citations"
         % sum(len(p) for _l, p in CENSUS_SITES))

    # ---------------------------------------------------------------- 5. R8 row + evidence
    i = find1(lines, starts("| R8 |"), what="R8 row")
    lines[i] = (
        "| R8 | the polar decomposition writes `\\Phi^{IA}` (ch04 L62-L63, ch05 L33-L34, "
        "ch05 L47-L50, ch10 L202) while ch01 L49, ch02 L117 and ch03 L924 write `\\Phi^I{}_A` | "
        "a different **equation**, not a different field: ch04 derives its L42 "
        "(`\\langle\\partial_\\mu\\Phi^{IA}\\rangle=0`) from its L37 "
        "(`\\langle\\Phi^I{}_A\\rangle=v\\,\\delta^I{}_A`), so ch04 itself treats the two "
        "writings as the same condensate with the tangent index placed differently; the sites "
        "listed carry the polar decomposition `eq:polar` and its expansions, not the vierbein "
        "prescription; pre-existing; unexamined; outside the confirmed defect |"
    )
    note("5a. R8 reason corrected (F2); disposition unchanged")

    res_lo, res_hi = section_bounds(lines, "## Research and reasoning")
    i_r8 = find1(lines, starts("| R8 |"), res_lo, res_hi, "R8 row (2nd)")
    k = table_end(lines, i_r8)
    ev = [
        "",
        "Evidence for R8's corrected reason. ch04's own step from the constant vacuum to the",
        "derivative is the whole of the point: L42 is derived from L37, so the two index",
        "placements are one field in two equations, not two fields.",
        "",
    ]
    ev.extend(cite_block(R8_SITES))
    ev.append("")
    ev.append("ch04 states no global raise/lower convention for `\\Phi` before L42 - the only "
              "mention of a raised index in the chapter, L252, is about `\\Theta` and the "
              "auxiliary metric - so the claim above is about what ch04's own step does, not about "
              "a convention the manuscript states. That limits the correction to the reason and "
              "leaves the disposition alone: these sites carry `eq:polar` and its expansions, "
              "which is a different equation from the vierbein prescription, and nothing in this "
              "package edits them.")
    ev.append("")
    lines[k:k] = ev
    note("5b. inserted %d R8 evidence citations after the residuals table" % len(R8_SITES))

    # ---------------------------------------------------------------- 6. D10
    i = find1(lines, starts("| D10 |"), what="D10 row")
    old = "a different object, pre-existing, unexamined"
    new = ("a different equation of the same condensate field, not a different object (F2); "
           "pre-existing, unexamined")
    assert lines[i].count(old) == 1, lines[i]
    lines[i] = lines[i].replace(old, new)
    note("6. D10 reason corrected to match R8 (F2)")

    # ---------------------------------------------------------------- 7. claim classification
    cl_lo, cl_hi = section_bounds(lines, "## Claim classification")
    i = find1(lines, starts("| `eq:vev-is-frame` is the book's live frame"), cl_lo, cl_hi,
              "census row")
    lines[i] = ("| `eq:vev-is-frame` is the book's live frame (24 use sites) and "
                "`eq:naive-vierbein` has 2, both inside ch04 | **established** (label census; "
                "totals re-asserted by `verify_353_r1.py` section (3)) |")
    add = [
        "| The per-file breakdown of those use sites - 24 = appH 16 + ch04 3 + ch09 2 + ch10 2 + "
        "ch16 1; 17 = appH 12 + ch04 3 + ch03 1 + ch06 1; 8 = ch04 4 + ch17 2 + appH 1 + ch09 1; "
        "42 = appH 24 + ch04 7 + ch17 6 + ch10 2 + ch16 2 + ch07 1 - and in particular that ch17 "
        "carries no reference to `eq:vev-is-frame` or `eq:g-from-e` | **established** (measured by "
        "`census_353_r2.py` section (2) over 34 pinned files; section (3) macro-form completeness "
        "with 0 unclassified; section (4) 0 commented sites; section (5) agreement with the review "
        "figures; section (6) 4 controls). Round 1 asserted this column without measuring it: F1 |",
        "| ch04 types the prescription as a three-index object and says of it that it is not a "
        "vierbein | **established** (ch04 L47, L119, L122, L131-L133; the zero-tensor step at "
        "ch04 L44-L51). Round 1 wrote \"cannot be typed at all\"; F3 corrected the overstatement. "
        "The non-separability determination is unchanged |",
        "| `\\Phi^{IA}` and `\\Phi^I{}_A` are the same condensate field written with the tangent "
        "index in different places | **established in the manuscript as ch04 uses it** (ch04 "
        "derives L42 from L37). ch04 states no global raise/lower convention for `\\Phi` before "
        "L42, so this is a claim about ch04's own step, not about a stated convention. Round 1 "
        "called them different objects: F2 corrected that |",
    ]
    lines[i + 1:i + 1] = add
    note("7. claim classification: census row resourced and %d rows added" % len(add))

    # ---------------------------------------------------------------- 8. source reading
    sr_lo, sr_hi = section_bounds(lines, "## Source reading")
    i = find1(lines, contains("**Digest status.**"), sr_lo, sr_hi, "digest status")
    add = [
        "**Round-2 reads.** The three findings are about this proposal's prose and about ch04's own",
        "statements, so round 2 read the review and re-read ch04:",
        "",
        "- `review-r1.md` (18163 B) read in full. The verdict line and findings F1-F4 are quoted",
        "  from it; the per-file figures in its corrected snippet enter `census_353_r2.py` only in",
        "  section (5), as the comparison target, each with the review line it came from.",
        "- `chapters/ch04-vierbein-emergence.tex` re-read at L36-L57 and L116-L137 - the",
        "  `eq:naive-vierbein` display written with its three indices, and `def:vierbein` in full -",
        "  for F2 and F3. Round 1 read L31-L56, L80-L110, L116-L137, L139-L150 and L392-L400, so",
        "  L116-L137 was already covered and L36-L57 is the new part.",
        "- single-line reads, each re-verified as an exact substring by `audit_353_r2.py`, in ch01",
        "  L49, ch03 L924, ch04 L47, L62, L63, L119, L122, L132, ch05 L31, L33, L34, L47, L50,",
        "  ch06 L92, ch07 L357, ch10 L144, L180, L202, ch16 L36, L88, ch17 L30, L207, L331, L352,",
        "  L717, L737.",
        "- machine scan, not a read: `census_353_r2.py` reads all 34 `.tex` files under",
        "  `chapters/`, `figs/` and `frontmatter/` byte-wise for the five label strings. That is a",
        "  byte scan and is recorded as one.",
        "",
    ]
    lines[i:i] = add
    note("8. source reading: round-2 reads recorded (%d lines)" % len(add))

    # ---------------------------------------------------------------- 9. verification scripts table
    vs_lo, vs_hi = section_bounds(lines, "## Verification scripts")
    i = find1(lines, starts("| `out-r1-final-pins.txt` | regenerated last |"), vs_lo, vs_hi,
              "pins r1 row")
    k = table_end(lines, i)
    n_c, h_c = sha(os.path.join(HERE, "census_353_r2.py"))
    n_a, h_a = sha(os.path.join(HERE, "audit_353_r2.py"))
    add = [
        "| `census_353_r2.py` | %d | `%s` |" % (n_c, h_c),
        "| `audit_353_r2.py` | %d | `%s` |" % (n_a, h_a),
        "| `patch_353_r2.py`, `patch_353_r2b.py` | spent | spent |",
        "| `pins_353_r2.py` | not pinned | `see out-r2-final-pins.txt` - pinning it is a regress |",
        "| `out-r2-census.txt`, `out-r2-patch.txt`, `out-r2-verify.txt`, `out-r2-audit.txt`, "
        "`out-r2-cert.txt` | not pinned | not pinned - the `run_capped` footer is a clock reading "
        "(see below) |",
        "| `out-r2-final-pins.txt` | regenerated last | cannot contain its own hash |",
    ]
    lines[k:k] = add
    note("9. verification-scripts table gained %d round-2 rows (census %d B, audit %d B)"
         % (len(add), n_c, n_a))

    i = find1(lines, starts("The six run captures listed in the table above"), vs_lo, vs_hi,
              "six captures phrase")
    lines[i] = ("The run captures listed in the table above are deliberately NOT pinned by byte "
                "count or")
    note("9b. 'six run captures' -> 'run captures' (round 2 adds five more)")

    # ---------------------------------------------------------------- 10. citation convention
    i = find1(lines, starts("- **Full citation** (the mandated form)"), vs_lo, vs_hi,
              "full citation bullet")
    j = i
    while j + 1 < len(lines) and not lines[j].startswith("  are resynced"):
        j += 1
    assert j + 1 < len(lines), "scan for the full-citation bullet ran off the end"
    assert j < i + 12
    lines[i:j + 1] = [
        "- **Full citation** (the mandated form): a path, then `L<number>`, then a dash, then the",
        "  verbatim text in single quotes. The quoted text is an exact substring of that line after",
        "  splitting the file on CRLF. This proposal carries @@NCITE@@ of them; `audit_353_r2.py`",
        "  re-parses and re-tests all of them against the live bytes, and runs two controls per",
        "  citation (line+1 and a one-character corruption) that must all fail. Both counts move by",
        "  two per citation added, so they are resynced whenever a citation is added; the audit",
        "  prints all of them. Round 1 carried 79, audited by `audit_353_r1.py`; round 2 adds 65,",
        "  every one generated from the live manuscript bytes by `patch_353_r2.py` rather than",
        "  typed, which is the discipline the round-1 shell-quoting incident taught.",
    ]
    note("10a. citation-convention bullet updated (counts substituted after the build)")

    i = find1(lines, starts("- **Shorthand**: `chNN L<n>` in running text"), vs_lo, vs_hi,
              "shorthand bullet")
    j = i
    while j + 1 < len(lines) and lines[j].strip() != "tokens, 0 uncovered.":
        j += 1
    assert j + 1 < len(lines), "scan for the shorthand bullet ran off the end"
    lines[i:j + 1] = [
        "- **Shorthand**: `chNN L<n>` in running text, resolved through the audit's `ALIAS` table.",
        "  @@NSHORT@@ tokens, 0 uncovered. `ALIAS` gained ch06 and ch07 in round 2, because F1's",
        "  corrected column names a line in each of them for the first time.",
    ]
    note("10b. shorthand bullet updated")

    i = find1(lines, starts("Every number in this proposal is either quoted"), vs_lo, vs_hi,
              "sourcing claim")
    assert lines[i + 1].startswith("folder. No number is unsourced.")
    lines[i:i + 2] = [
        "Every number in this proposal is either quoted from a cited line or measured by a script in this",
        "folder. No number is unsourced.",
        "",
        "Round 1 breached that in one place and the gatekeeper's F1 found it: the section 1(f)",
        "per-file column was neither quoted nor measured, while the five totals beside it were. It",
        "is measured now, by `census_353_r2.py`, whose capture is `out-r2-census.txt`; section (5)",
        "of that script also compares the measured column against the review's figures, names the",
        "review line each figure came from, and prints the agreement. The totals were already",
        "sourced from `verify_353_r1.py` section (3) and are unchanged. Every other number in this",
        "proposal is either a byte count or a sha1 read off a file by a script in this folder, or a",
        "line quoted from the manuscript.",
    ]
    note("10c. sourcing claim qualified: the round-1 breach is recorded, not silently fixed")

    # ---------------------------------------------------------------- 11. reproduction pack
    rp_lo, rp_hi = section_bounds(lines, "## Verification scripts")
    i = find1(lines, starts("**3. Proposal-citation audit**"), rp_lo, rp_hi, "step 3")
    step2b = [
        "**2b. Independent label census** - the measurement behind the corrected section 1(f)",
        "table. Read-only over the manuscript; writes nothing. Run it after step 2 and before",
        "step 3, because `audit_353_r2.py` pass (E) compares the proposal's table against this",
        "script's capture.",
        "",
        "```",
        "python -I scripts/run_capped.py --timeout 280 -- python -I proposals/353-composite-metric-definition-coherence/census_353_r2.py",
        "```",
        "",
        "Expected invariant output (exit 0), final line verbatim:",
        "```",
        "CENSUS-353-R2 PASS - per-file census measured from 34 .tex files over 5 labels; 0 unclassified raw occurrences; 0 commented use sites; 0 disagreements with the review figures; 4 controls fired",
        "```",
        "Intermediate invariants that must hold: the section (0) pin line",
        "`PASS  proposal-r1.md   82714 B sha1 8af502ba596c`; `34 .tex files under",
        "chapters/figs/frontmatter`; the five `raw = used + defined + unclassified   OK` lines;",
        "`disagreements: 0`; and four `CTRL-` lines, of which CTRL-D must report",
        "`on 170 file x label pairs`. The `run_capped` footer is a clock reading and is not",
        "pinned, for the reason recorded under the shipped-file table.",
        "",
    ]
    lines[i:i] = step2b
    note("11a. reproduction pack gained step 2b (the census)")

    i = find1(lines,
              starts("python -I proposals/353-composite-metric-definition-coherence/audit_353_r1.py"),
              rp_lo, rp_hi, "step 3 command")
    lines[i] = ("python -I proposals/353-composite-metric-definition-coherence/audit_353_r2.py")
    note("11b. step 3 retargeted at audit_353_r2.py")

    i = find1(lines, starts("AUDIT-353 PASS - 79/79 full citations verified"), rp_lo, rp_hi,
              "step 3 expected output")
    lines[i] = ("AUDIT-353-R2 PASS - @@NCITE@@/@@NCITE@@ full citations verified against the live "
                "bytes; @@NSHORT@@ shorthand tokens covered; @@NCTRL@@ controls run with 0 "
                "spurious passes; negative control OK; census agreement cell-by-cell with 2 "
                "corruption controls; F1/F2/F3 corrections present and round-1 wording absent")
    note("11c. step 3 expected output updated")

    i = find1(lines, starts("Intermediate invariants that must hold: `parsed 79 citations`"),
              rp_lo, rp_hi, "step 3 intermediates")
    j = i
    while j + 1 < len(lines) and not lines[j].startswith("a citation known to be wrong and requiring its rejection"):
        j += 1
    assert j + 1 < len(lines), "scan for the step-3 invariants ran off the end"
    lines[i:j + 1] = [
        "Intermediate invariants that must hold: `parsed @@NCITE@@ citations`; `@@NCITE@@ OK, 0 BAD`;",
        "`verify_353_r1.py CITES covers 175 (path, line) pairs`; `@@NSHORT@@ shorthand tokens; 0",
        "uncovered`; `parsed 5 table rows from the proposal, 5 label blocks from the census`;",
        "both corruption controls report `detected: True`; `meta-control: injected wrong citation",
        "rejected: True`; `8 required strings present, 4 banned strings absent`; and pass (D)",
        "`POST text of E3b at ch02 L120 of the LIVE file: CTRL-OK (absent)`, which proves the",
        "correction has not already been integrated. **0 spurious passes is the correct outcome**:",
        "each control is a deliberately wrong citation and must FAIL. A control that passes means",
        "the parser is broken and every PASS above is void; the meta-control closes that vacuity",
        "risk by injecting a citation known to be wrong and requiring its rejection. Pass (E) has",
        "the same structure: it compares the proposal's section 1(f) table against the census",
        "capture cell by cell, then re-runs the comparison against a copy with one total changed",
        "and a copy with one per-file entry removed, and both must be caught.",
    ]
    note("11d. step 3 intermediate invariants updated")

    # ---------------------------------------------------------------- 12. author decision
    ad_lo, ad_hi = section_bounds(lines, "## Author decision needed")
    i = find1(lines, lambda s: s.strip() == "**None.**", ad_lo, ad_hi, "None.")
    j = i
    while j + 1 < len(lines) and not lines[j].endswith("is not recommended."):
        j += 1
    assert j + 1 < len(lines), "scan for the author-decision block ran off the end"
    new = [
        "**One question is pending with the author. It is not resolved here, and round 2 does not",
        "narrow the package in anticipation of an answer.**",
        "",
        "The gatekeeper's verdict on round 1 carried `FLAGS: PRIOR-CLAIM-ERROR, AUTHOR-DECISION`.",
        "Round 1 read the file-scope question as a routine decision recorded in D1 and wrote",
        "`**None.**` here. The gatekeeper overrode that reading, so the question now stands with",
        "the author and round 1's characterisation of it is withdrawn. The eleven edits stand",
        "exactly as in round 1.",
        "",
        "The question: the correction reaches `frontmatter/notation.tex` (E10) and",
        "`figs/fig02-derivation-spine.tex` (E9), both outside `chapters/`, while CLAUDE.md names",
        "the integrator's editing scope as `chapters/`. The two options, as the gatekeeper framed",
        "them:",
        "",
        "1. **Authorise both files.** The correction integrates as specified.",
        "2. **Narrow to `chapters/`.** E9 and E10 are dropped. No other edit depends on them and",
        "   the remaining nine are byte-independent of them. The consequence is that",
        "   `frontmatter/notation.tex` L18 - the book's *default* gloss for `e^A_\\mu` - keeps the",
        "   abandoned prescription, and fig02's spine keeps the identification implicit.",
        "",
        "What round 1 recommended, and what remains recommended, is option 1: a ch01-ch03-only fix",
        "is overridden by the front matter it corrects, because the notation table declares itself",
        "the default at L34-L36. That is D1, and it is the gatekeeper's recommendation as well. It",
        "is a recommendation, not a decision, and the package is submitted at eleven edits either",
        "way.",
        "",
        "`PRIOR-CLAIM-ERROR` is not a pending question. It records that round 1's section 1(f)",
        "per-file column was unsourced; F1 corrects it by measurement, and `audit_353_r2.py` pass",
        "(E) now makes the same column checkable mechanically.",
    ]
    lines[i:j + 1] = new
    note("12. Author decision needed: the AUTHOR-DECISION scope question recorded as pending")

    # ---------------------------------------------------------------- 13. remaining open step
    ro_lo, ro_hi = section_bounds(lines, "## Remaining open step")
    i = find1(lines, starts("4. **Residuals R1-R8** above"), ro_lo, ro_hi, "item 4")
    j = i
    while j + 1 < len(lines) and not lines[j].endswith("**not** examined beyond the census in this round."):
        j += 1
    assert j + 1 < len(lines), "scan for open-step item 4 ran off the end"
    lines[i:j + 1] = [
        "4. **Residuals R1-R8** above, each of which is a separate, smaller judgement call. R8 (the polar",
        "   decomposition's `\\Phi^{IA}` versus `\\Phi^I{}_A`) is the one most likely to grow into a real",
        "   index-convention question and is recorded here as the candidate for a follow-up package; it was",
        "   **not** examined beyond the census in round 1 or in round 2. Round 2 corrected only",
        "   R8's stated reason (F2): the two writings are the same condensate field in a different",
        "   equation, not two different objects. A follow-up package on R8 would therefore be a",
        "   question about index-placement convention rather than about two distinct fields - a",
        "   narrower question than round 1's wording implied. The disposition (uncorrected,",
        "   outside the confirmed defect) is unchanged.",
    ]
    note("13. remaining open step item 4 updated for F2")

    # ---------------------------------------------------------------- 14. special instructions
    k = len(lines)
    while k > 0 and lines[k - 1].strip() == "":
        k -= 1
    add = [
        "",
        "**Round 2 - what to re-check hardest, given that the payload did not change.**",
        "",
        "1. **The payload is unchanged.** The span of this file from `## Proposed changes` to",
        "   `## Verification scripts` is byte-identical to round 1's; `patch_353_r2.py` asserts",
        "   that before writing, and `verify_353_r1.py` re-lands all eleven edits and re-hashes the",
        "   five spliced files. If that assertion ever fails, a prose correction has contaminated",
        "   the accepted payload.",
        "2. **The corrected section 1(f) column is measured, not transcribed.**",
        "   `census_353_r2.py` was written before the table was edited and reads the manuscript",
        "   itself; the review's figures enter only in its section (5), as the comparison target,",
        "   with the review line each came from. Re-run it and check `disagreements: 0`. Then check",
        "   the one thing it cannot check for itself: that section (5)'s right-hand column really is",
        "   what `review-r1.md` L58, L67, L69 and L71 say.",
        "3. **The occurrence/line distinction.** The table counts occurrences; `grep -c` counts",
        "   lines. The two differ for `eq:vev-is-frame` (24 against 22) and `ass:nondeg` (42",
        "   against 35), and the table says so in advance. A re-check that reports a discrepancy on",
        "   those two rows has found the convention, not an error.",
        "4. **F2 and F3 are reason corrections, not disposition corrections.** R8 stays a",
        "   disclosed, uncorrected residual and D10 stays a decision not to correct it. Check that",
        "   no edit changed and that neither residual was quietly promoted into a claim.",
        "5. **The F3 rewording does not weaken the non-separability argument.** ch04 L131-L133 says",
        "   the three-index object is not a vierbein and that no Lorentz-equivariant linear",
        "   contraction of it yields a vierbein fluctuation; ch04 L44-L51 says the prescription",
        "   typed as ch04 types it evaluates to the zero tensor at the constant vacuum. Both are",
        "   cited. The argument that \"fixing only the typing is wrong\" now rests on ch04's own",
        "   stronger statements rather than on a claim that the object is untypable, which is a",
        "   narrower and better-supported claim.",
        "6. **The scope question is still open.** \"Author decision needed\" records it; nothing in",
        "   this round resolves it and nothing in this round narrows the package for it.",
    ]
    lines[k:k] = add
    note("14. special instructions gained the round-2 re-check list (%d lines)" % len(add))

    # ---------------------------------------------------------------- 15. capped runs
    i = find1(lines, starts("| `patch11_353_r1.py` |"), what="patch11 row")
    j = table_end(lines, i)
    add = [
        "| `census_353_r2.py`, first run | `python -I scripts/run_capped.py --timeout 280 -- python -I .../census_353_r2.py` | 280 s | **rc=1, and the failure was the script's, not the measurement's**: CTRL-C's probe string carried a literal backslash-percent, which `uncommented_prefix` correctly skips, so the probe was not behind a comment; CTRL-D called `len()` on an int. Both fixed by a byte-exact patch with exactly-once anchors; second run rc=0, wall 1.0 s |",
        "| `audit_353_r2.py`, first draft | never run | - | **discarded before execution**: its pass (E) tested whether a bare total string (\"24\") occurs somewhere in the proposal, which is vacuous - any prose contains \"24\". Rewritten, before `proposal-r2.md` existed, to parse the section 1(f) table and the census capture and compare them cell by cell, with two corruption controls that must fire |",
        "| `patch_353_r2.py` | `python -I scripts/run_capped.py --timeout 280 -- python -I .../patch_353_r2.py` | 280 s | recorded in `out-r2-patch.txt` |",
    ]
    lines[j:j] = add
    note("15. capped-or-dropped table gained %d round-2 rows" % len(add))

    # ---------------------------------------------------------------- 16. gatekeeper notes
    i = find1(lines, starts("- **The scripts were revised in place during round 1.**"),
              what="round-1 revision note")
    j = i
    while j + 1 < len(lines) and not lines[j].endswith("regenerated after the last edit to this file."):
        j += 1
    assert j + 1 < len(lines), "scan for the round-1 revision note ran off the end"
    add = [
        "- **Round 2 adds scripts and touches none of the round-1 ones.** `proposal-r1.md`,",
        "  `review-r1.md`, `verify_353_r1.py`, `gen_payload_353_r1.py`, `cert_353_r1.py`,",
        "  `diag_353_r1_probe.py`, `tworun_353_r1.py`, `pins_353_r1.py`,",
        "  `apply_353_r1_fixes.py`, the spent `patch*_353_r1.py` files, the five `*.spliced.tex`",
        "  files and all six `out-r1-*.txt` captures are untouched. `census_353_r2.py` section (0)",
        "  re-pins `proposal-r1.md` on every run and `out-r2-final-pins.txt` records the rest.",
        "- **Two audits now exist and they audit different files.** `audit_353_r1.py` audits",
        "  `proposal-r1.md` and still passes against the unchanged round-1 artefact;",
        "  `audit_353_r2.py` audits `proposal-r2.md`. Run both. The round-1 audit is the evidence",
        "  that the prose round 1 was built on still says what the manuscript says.",
        "- **`proposal-r2.md` is generated, not hand-written.** Every citation in it is extracted",
        "  from the live manuscript bytes by `patch_353_r2.py`; the prose blocks are literal strings",
        "  in that script. Re-running the script on an unchanged `proposal-r1.md` reproduces the",
        "  file, and `out-r2-patch.txt` records what it did. If a citation ever fails in",
        "  `audit_353_r2.py`, the fix is in the manuscript or in the script's site list, not in the",
        "  proposal text.",
    ]
    lines[j + 1:j + 1] = add
    note("16. gatekeeper notes gained %d round-2 bullets" % len(add))

    # ---------------------------------------------------------------- payload invariant
    q_lo, q_hi = section_bounds(lines, "## Proposed changes")
    payload_after = lines[q_lo:q_hi]
    assert payload_after == payload_before, (
        "PAYLOAD CONTAMINATED: the span between '## Proposed changes' and '## Verification "
        "scripts' changed; %d -> %d lines" % (len(payload_before), len(payload_after)))
    note("payload invariant: %d lines byte-identical between round 1 and round 2"
         % len(payload_before))

    out = "\n".join(lines)
    assert "\r" not in out
    ncite = len(CITE_RX.findall(out))
    nshort = len(SHORT_RX.findall(out))
    assert "@@NCITE@@" in out and "@@NSHORT@@" in out
    out = out.replace("@@NCITE@@", str(ncite)).replace("@@NSHORT@@", str(nshort)) \
             .replace("@@NCTRL@@", str(2 * ncite))
    assert "@@" not in out, "a placeholder survived substitution"
    assert len(CITE_RX.findall(out)) == ncite, "substitution changed the citation count"
    with open(R2, "wb") as fh:
        fh.write(out.encode("utf-8"))
    nb = len(out.encode("utf-8"))
    note("counts: %d full citations, %d shorthand tokens, %d controls" % (ncite, nshort, 2 * ncite))
    note("wrote proposal-r2.md: %d B, %d lines, sha1 %s"
         % (nb, len(lines), hashlib.sha1(out.encode("utf-8")).hexdigest()))
    note("round-1 artefact untouched: proposal-r1.md still %d B sha1 %s"
         % (R1_BYTES, R1_SHA1[:12]))
    note("PATCH-353-R2 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())