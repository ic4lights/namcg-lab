#!/usr/bin/env python3
"""Audit of proposal-r2.md's OWN citations, round 2.

Round 1's audit (audit_353_r1.py) checks the citations written in proposal-r1.md. This is the
same instrument retargeted, with changes forced by the round-2 findings:

  * TARGET is proposal-r2.md.
  * ALIAS carries ch06 and ch07 as well. Finding F1 corrected the per-file column of the
    section 1(f) label census, and two of the newly named files (ch06, ch07) had no alias in
    round 1 because round 1 never named a line in them.
  * MIN_FULL_CITATIONS is raised, because round 2 adds citations rather than removing them.
  * Pass (E) is new.

Everything inherited from round 1 is unchanged, including the part that makes the PASS
meaningful:

  (A) every citation of the mandated form  `path` L<number> - 'verbatim text'  is tested as an
      exact substring of the claimed line of the claimed file, after splitting on CRLF.
  (B) every shorthand `chNN L<n>` token must be covered by a full citation somewhere in this
      proposal or in the CITES list of verify_353_r1.py.
  (C) two positive controls per citation - line+1, and one corrupted character - must each FAIL.
      A control that passes means the parser is broken and every PASS above is void. A
      meta-control injects a known-wrong citation and requires its rejection, which is what
      distinguishes "0 spurious passes" from a vacuous check.
  (D) the POST text of edit E3b must NOT appear at ch02 L120 of the live file, which would mean
      the correction had already been integrated.

Pass (E) exists because F1 was a SOURCING failure rather than an arithmetic one: round 1's
totals were right and its per-file column was asserted rather than measured. So (E) does not
compare the proposal against numbers held in this script. It parses the section 1(f) table out
of proposal-r2.md and parses the measurement out of out-r2-census.txt, then requires the two to
agree cell by cell - total, distinct-line count, and the ordered per-file occurrence list for
each of the five labels. A future edit that quietly reverts the column to an unmeasured number
fails here. (E) carries its own teeth: the same comparison is run against a deliberately
corrupted copy of the proposal and must report a mismatch, and a control asserts that the table
parser finds exactly five rows, so a parser that finds none cannot pass by finding nothing.

Run:  python -I proposals/353-composite-metric-definition-coherence/audit_353_r2.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
TARGET = os.path.join(HERE, "proposal-r2.md")
CENSUS_OUT = os.path.join(HERE, "out-r2-census.txt")

CITE_RX = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:tex|md|py))`\s+L(\d+)\s+-\s+'([^']*)'")
SHORT_RX = re.compile(r"\bch(\d{2})\s+L(\d+)")
MIN_FULL_CITATIONS = 110

ALIAS = {
    "ch01": "chapters/ch01-geometrogenesis.tex",
    "ch02": "chapters/ch02-preliminaries.tex",
    "ch03": "chapters/ch03-matrix-action.tex",
    "ch04": "chapters/ch04-vierbein-emergence.tex",
    "ch05": "chapters/ch05-lorentz-decomposition.tex",
    "ch06": "chapters/ch06-entanglement-equilibrium.tex",
    "ch07": "chapters/ch07-massless-tensor.tex",
    "ch09": "chapters/ch09-ultraviolet.tex",
    "ch10": "chapters/ch10-lorentz-locking.tex",
    "ch16": "chapters/ch16-falsifiers.tex",
    "ch17": "chapters/ch17-agenda.tex",
    "ch18": "chapters/ch18-epilogue.tex",
}

LABELS = ["eq:vev-is-frame", "eq:g-from-e", "def:vierbein", "ass:nondeg",
          "eq:naive-vierbein"]

# The section 1(f) table rows of proposal-r2.md:
#   | `label` (gloss) | 1 (chNN L<n>) | **24** [22] | appH 16, ch04 3, ... |
ROW_RX = re.compile(
    r"^\|\s*`([a-z:\-]+)`[^|]*\|\s*1 \(ch\d{2} L\d+\)\s*\|\s*\**(\d+)\**\s*\[(\d+)\]\s*\|\s*([^|]*)\|",
    re.M)
# The census capture's per-label block:
#   eq:vev-is-frame
#       defined  1: chapters/ch04-... L91
#       used     24 occurrences on 22 distinct lines
#          appH       16 occ  (14 lines)
CEN_LAB_RX = re.compile(r"^  ([a-z:\-]+)\s*$", re.M)
CEN_USED_RX = re.compile(r"^      used\s+(\d+) occurrences on (\d+) distinct lines\s*$", re.M)
CEN_FILE_RX = re.compile(r"^         (\S+)\s+(\d+) occ\s+\(\s*(\d+) lines\)\s*$", re.M)


def read_lines(rel):
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        return None
    with open(path, "rb") as fh:
        raw = fh.read()
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    return raw.split(eol)


def check(rel, ln, sub):
    lines = read_lines(rel)
    if lines is None:
        return False, "file not found"
    if not 1 <= ln <= len(lines):
        return False, "line out of range (file has %d)" % len(lines)
    return (sub in lines[ln - 1].decode("utf-8", "replace")), \
        lines[ln - 1].decode("utf-8", "replace")


def verify_cites_list():
    """Import the CITES list from verify_353_r1.py without running its main()."""
    path = os.path.join(HERE, "verify_353_r1.py")
    import importlib.util
    spec = importlib.util.spec_from_file_location("v353", path)
    mod = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(mod)
    return mod.CITES


def read_text(path):
    with open(path, "rb") as fh:
        return fh.read().decode("utf-8")


def parse_prop_table(text):
    """label -> (total, distinct_lines, ordered [(file, occ), ...])."""
    out = {}
    for m in ROW_RX.finditer(text):
        lab, tot, lines_, percell = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
        per = []
        for tok in percell.split(","):
            tok = tok.strip()
            if not tok:
                continue
            mm = re.match(r"^(\S+)\s+(\d+)$", tok)
            if mm:
                per.append((mm.group(1), int(mm.group(2))))
            else:
                per.append(("RAW:" + tok, -1))
        out[lab] = (tot, lines_, per)
    return out


def parse_census(text):
    """label -> (total, distinct_lines, ordered [(file, occ), ...])."""
    out = {}
    marks = [(m.start(), m.group(1)) for m in CEN_LAB_RX.finditer(text)]
    for k, (pos, lab) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(text)
        block = text[pos:end]
        mu = CEN_USED_RX.search(block)
        if not mu:
            continue
        per = [(m.group(1), int(m.group(2))) for m in CEN_FILE_RX.finditer(block)]
        out[lab] = (int(mu.group(1)), int(mu.group(2)), per)
    return out


def compare(prop, cen, fails, tag):
    bad = 0
    for lab in LABELS:
        if lab not in prop:
            print("  %sFAIL  the proposal table has no row for %s" % (tag, lab))
            fails.append("row-missing")
            bad += 1
            continue
        if lab not in cen:
            print("  %sFAIL  the census capture has no block for %s" % (tag, lab))
            fails.append("cen-missing")
            bad += 1
            continue
        pt, pl, pp = prop[lab]
        ct, cl, cp = cen[lab]
        if (pt, pl, pp) != (ct, cl, cp):
            print("  %sFAIL  %s  proposal %s  census %s" % (tag, lab, (pt, pl, pp), (ct, cl, cp)))
            fails.append("cell-mismatch")
            bad += 1
    return bad


def main():
    sys.dont_write_bytecode = True
    if not os.path.exists(TARGET):
        print("AUDIT-353-R2 FAIL - %s does not exist yet; run patch_353_r2.py first"
              % os.path.basename(TARGET))
        return 1
    text = read_text(TARGET)
    found = [(rel, int(ln), sub) for rel, ln, sub in CITE_RX.findall(text)]
    print("=" * 72)
    print("(A) full citations in proposal-r2.md")
    print("parsed %d citations" % len(found))
    if len(found) < MIN_FULL_CITATIONS:
        print("  FAIL  fewer than the expected %d; the parser is probably wrong"
              % MIN_FULL_CITATIONS)
        return 1
    fails = []
    npass = 0
    for rel, ln, sub in found:
        ok, info = check(rel, ln, sub)
        if ok:
            npass += 1
        else:
            fails.append("cite")
            print("  BAD   %s L%d\n        want: %s\n        got : %s"
                  % (rel, ln, sub[:70], str(info)[:90]))
    print("  %d OK, %d BAD" % (npass, len(fails)))

    print("=" * 72)
    print("(B) shorthand coverage")
    vcites = verify_cites_list()
    covered = {(rel, ln) for rel, ln, _s in vcites}
    print("verify_353_r1.py CITES covers %d (path, line) pairs" % len(covered))
    for rel, ln, sub in found:
        covered.add((rel, ln))
    sh = SHORT_RX.findall(text)
    miss = []
    for a, b in sh:
        rel = ALIAS.get("ch" + a)
        if rel is None:
            miss.append(("no alias", "ch" + a, b))
        elif (rel, int(b)) not in covered:
            miss.append(("uncovered", "ch" + a, b))
    print("  %d shorthand `chNN L<n>` tokens; %d uncovered" % (len(sh), len(miss)))
    for kind, ch, ln in miss:
        print("    %-10s %s L%s" % (kind, ch, ln))
        fails.append("shorthand")

    print("=" * 72)
    print("(C) positive controls (each MUST fail)")
    nctrl = 0
    for rel, ln, sub in found:
        okA, _ = check(rel, ln + 1, sub)
        bad = sub[:-1] + ("X" if sub[-1] != "X" else "Y")
        okB, _ = check(rel, ln, bad)
        if okA or okB:
            nctrl += 1
            print("  CTRL-FAIL %s L%d (line+1 matched: %s; corrupted text matched: %s)"
                  % (rel, ln, okA, okB))
            fails.append("control")
    injected = (found[0][0], found[0][1] + 7, found[0][2])
    ok_inj, _ = check(*injected)
    print("  meta-control: injected wrong citation rejected: %s" % (not ok_inj))
    if ok_inj:
        fails.append("meta-control")
        print("  META-CTRL-FAIL  the injected citation was accepted")
    print("  %d controls run on %d citations; %d spurious passes (0 is correct)"
          % (2 * len(found), len(found), nctrl))

    print("=" * 72)
    print("(D) negative control")
    neg = ("chapters/ch02-preliminaries.tex", 120,
           r"e^A_\mu(x)\equiv\langle\Phi^{A}{}_\mu(x)\rangle")
    ok, _ = check(*neg)
    print("  POST text of E3b at ch02 L120 of the LIVE file: %s"
          % ("CTRL-FAIL (already integrated?)" if ok else "CTRL-OK (absent)"))
    if ok:
        fails.append("negative")

    print("=" * 72)
    print("(E) the section 1(f) column must equal the census measurement, cell by cell")
    if not os.path.exists(CENSUS_OUT):
        print("  FAIL  out-r2-census.txt is missing; run census_353_r2.py first")
        fails.append("census-missing")
    else:
        cen = parse_census(read_text(CENSUS_OUT))
        prop = parse_prop_table(text)
        print("  parsed %d table rows from the proposal, %d label blocks from the census"
              % (len(prop), len(cen)))
        if len(prop) != 5:
            print("  FAIL  expected 5 table rows, parsed %d" % len(prop))
            fails.append("row-count")
        if len(cen) < 5:
            print("  FAIL  expected >=5 census blocks, parsed %d" % len(cen))
            fails.append("cen-count")
        compare(prop, cen, fails, "")
        # Teeth 1: a corrupted total must be caught.
        corrupt = text.replace("| **24** [22] |", "| **23** [22] |", 1)
        if corrupt == text:
            print("  FAIL  the corruption control could not be injected")
            fails.append("ctrl-inject")
        else:
            cp = parse_prop_table(corrupt)
            caught = compare(cp, cen, [], "CTRL-EXPECTED ")
            print("  CTRL: corrupted total detected: %s (expected True)" % (caught > 0))
            if caught == 0:
                fails.append("ctrl-vacuous")
        # Teeth 2: a per-file entry dropped from the proposal must be caught.
        corrupt2 = text.replace("| **24** [22] | appH 16, ch04 3, ch09 2, ch10 2, ch16 1 |",
                                "| **24** [22] | appH 16, ch04 3, ch09 2, ch10 2 |", 1)
        if corrupt2 == text:
            print("  FAIL  the per-file corruption control could not be injected")
            fails.append("ctrl-inject2")
        else:
            caught2 = compare(parse_prop_table(corrupt2), cen, [], "CTRL-EXPECTED ")
            print("  CTRL: dropped per-file entry detected: %s (expected True)"
                  % (caught2 > 0))
            if caught2 == 0:
                fails.append("ctrl-vacuous2")

    print("=" * 72)
    print("(F) the three findings must be visibly corrected, and the dispositions intact")
    must_have = [
        ("F1 accounting argument", "disagreements: 0"),
        ("F1 macro-form completeness", "unclassified"),
        ("F1 the disputed negative", "ch17 carries no reference"),
        ("F1 occurrence/line pair 1", "**24** [22]"),
        ("F1 occurrence/line pair 2", "**42** [35]"),
        ("F2 corrected reason", "not a different field"),
        ("F3 rewording", "cannot be typed *as a vierbein*"),
        ("F3 ch04 does type it", "define the three-index object"),
    ]
    for name, needle in must_have:
        if needle not in text:
            print("  FAIL  missing %s (%r)" % (name, needle))
            fails.append("finding-" + name.split()[0].lower())
    must_not = [
        ("round-1 F2 wording", "a different object (the polar form, not the vierbein"),
        ("round-1 F3 overstatement", "cannot be typed at all within the prescription"),
        ("round-1 D10 wording", "a different object, pre-existing, unexamined"),
        ("round-1 ch17 attribution", "ch04 x3, ch09 x2, ch10 x2, ch16 x1 |"),
    ]
    # A banned string is allowed to appear exactly once per place where this proposal has to
    # NAME the round-1 wording in order to record its correction - the change-log table does
    # that, and so does the claim-classification row. What is not allowed is the wording
    # surviving as an active claim. So the test is not "absent" but "every occurrence framed":
    # each line carrying a banned string must also carry a marker that ties it to round 1.
    FRAMERS = ("Round 1", "round 1", "round-1", "overstates", "withdrawn", "was spurious",
               "review-r1.md", "F3 corrected", "F2 corrected")
    nframed = 0
    for name, needle in must_not:
        hits = [ln for ln in text.split("\n") if needle in ln]
        unframed = [ln for ln in hits if not any(f in ln for f in FRAMERS)]
        nframed += len(hits) - len(unframed)
        if unframed:
            print("  FAIL  the round-1 wording survives as an active claim: %s (%r)"
                  % (name, needle))
            for u in unframed[:3]:
                print("        %s" % u.strip()[:110])
            fails.append("residue-" + name.split()[0].lower())
        elif hits:
            print("  ok    %s appears %d time(s), each on a line framed as round-1 wording"
                  % (name, len(hits)))
    print("  %d required strings present; %d banned strings, %d occurrence(s), all framed"
          % (len(must_have), len(must_not), nframed))

    print("=" * 72)
    if fails:
        print("AUDIT-353-R2 FAIL - %d problem(s): %s" % (len(fails), sorted(set(fails))))
        return 1
    print("AUDIT-353-R2 PASS - %d/%d full citations verified against the live bytes; "
          "%d shorthand tokens covered; %d controls run with 0 spurious passes; "
          "negative control OK; census agreement cell-by-cell with 2 corruption controls; "
          "F1/F2/F3 corrections present and every round-1 wording occurrence framed"
          % (npass, len(found), len(sh), 2 * len(found)))
    return 0


if __name__ == "__main__":
    sys.exit(main())