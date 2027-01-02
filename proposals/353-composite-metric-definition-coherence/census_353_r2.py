#!/usr/bin/env python3
"""census_353_r2.py - independent per-file label census, proposal 353 round 2 (finding F1).

READ-ONLY over the manuscript and over this folder. Writes nothing.

WHY THIS SCRIPT EXISTS
----------------------
Round 1 tabulated a per-file "where" column for five labels (proposal-r1.md, "Research and
reasoning" section 1(f)). The gatekeeper's finding F1 is that the per-file attribution is wrong
in four of the five rows while the five TOTALS are right, and that the per-file breakdown was
neither quoted from a cited line nor measured by a script in the folder: `verify_353_r1.py`
section (3) prints only the total and the first six use sites, so it could not have produced the
column.

This script measures the per-file breakdown from the live manuscript bytes. It does NOT read the
review's figures to produce its measurement. The review's figures enter only in section (5), as
the comparison target, and are labelled there as quoted review text with line provenance.

COUNTING CONVENTION (stated because it is load-bearing)
-------------------------------------------------------
A "use site" is one occurrence of a reference macro whose argument is exactly the label:

    \\eqref{lab}   \\ref{lab}   \\autoref{lab}   \\cref{lab}

Occurrences are counted, not lines: a line carrying two references to the same label counts
twice. That is the convention `verify_353_r1.py` section (3) uses and the one that reproduces
the five published totals. Section (2) also prints the number of DISTINCT LINES per file, so a
gatekeeper who prefers `grep -c` (lines) can reconcile the two. Section (3) classifies every raw
occurrence of the label string by what precedes or contains it, so a fifth macro form (\\Cref,
\\pageref, \\autopageref, a bare mention, ...) cannot be silently dropped; UNCLASSIFIED must be
0 and the raw count must equal used + defined + unclassified. Section (4) checks that no use
site sits behind an unescaped '%'.

SECTIONS
--------
  (0) pins of the round-1 artefacts that must survive, and of every scanned .tex file
  (1) scope: the files scanned
  (2) per-label, per-file census: definitions, use occurrences, distinct use lines
  (3) macro-form completeness: every raw occurrence classified; UNCLASSIFIED must be 0
  (4) comment check: no use site behind an unescaped %
  (5) COMPARISON against the figures quoted from review-r1.md (the comparison target only)
  (6) POSITIVE CONTROLS - four; if any fails this script's counters are not trustworthy

Exit status 0 only if every control fires and there is no UNCLASSIFIED occurrence, no commented
use site and no DISAGREEMENT with the review. A disagreement is reported, never hidden: it makes
the run exit 1 and prints both figures in full.

Run:  python -I proposals/353-composite-metric-definition-coherence/census_353_r2.py
"""
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SCAN_DIRS = ["chapters", "figs", "frontmatter"]

LABELS = [
    "eq:vev-is-frame",
    "eq:g-from-e",
    "def:vierbein",
    "ass:nondeg",
    "eq:naive-vierbein",
]

MACROS = ("eqref", "ref", "autoref", "cref")
# Each macro form is matched with a backslash immediately in front of the macro name, so
# \Cref / \autopageref / \pageref / \vref / \nameref are NOT captured by \ref.
USE_RX = {(m, l): re.compile(r"\\(?:" + m + r")\{" + re.escape(l) + r"\}")
          for m in MACROS for l in LABELS}
LABEL_PRE = "\\label{"

# ---------------------------------------------------------------- (5) comparison target
# QUOTED FROM review-r1.md. NOT measured here; this is the comparison target only.
REVIEW_PER_FILE = {
    "eq:vev-is-frame": {
        "src": "review-r1.md L60 (prose) and L122 (corrected snippet)",
        "counts": {"appH": 16, "ch04": 3, "ch09": 2, "ch10": 2, "ch16": 1},
        "total": 24,
    },
    "eq:g-from-e": {
        "src": "review-r1.md L61 (prose) and L123 (corrected snippet)",
        "counts": {"appH": 12, "ch04": 3, "ch03": 1, "ch06": 1},
        "total": 17,
    },
    "def:vierbein": {
        "src": "review-r1.md L62 (prose, states the omission only) and L124 (snippet)",
        "counts": {"ch04": 4, "ch17": 2, "appH": 1, "ch09": 1},
        "total": 8,
    },
    "ass:nondeg": {
        "src": "review-r1.md L63 (prose, states the omission only) and L125 (snippet)",
        "counts": {"appH": 24, "ch04": 7, "ch17": 6, "ch10": 2, "ch16": 2, "ch07": 1},
        "total": 42,
    },
}
# review-r1.md L58 states the five TOTALS are correct and match verify_353_r1.py section (3).
# For eq:naive-vierbein the review gives no per-file breakdown, so only the total is compared.
REVIEW_TOTALS_ONLY = {"eq:naive-vierbein": 2}

# Round-1 artefacts that must survive untouched (pins from out-r1-final-pins.txt).
ARTEFACTS = [
    ("proposals/353-composite-metric-definition-coherence/proposal-r1.md",
     82714, "8af502ba596c8b0fa9bf9908da77b8e85c49d8b1"),
]


def read_bytes(rel):
    with open(os.path.join(ROOT, rel), "rb") as fh:
        return fh.read()


def split_lines(raw):
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    return raw.split(eol)


def short(rel):
    """chapters/appH-microscopic-proofs.tex -> appH ; chapters/ch07-... -> ch07."""
    base = os.path.basename(rel)
    m = re.match(r"(ch\d\d|app[A-Z])", base)
    return m.group(1) if m else base


def uncommented_prefix(line):
    """Index of the first unescaped '%', or len(line) if there is none."""
    i = 0
    while i < len(line):
        if line[i] == "\\":
            i += 2
            continue
        if line[i] == "%":
            return i
        i += 1
    return len(line)


def classify(s, l):
    """Yield (start, kind) for every raw occurrence of the label string in s.

    kind is one of 'use:<macro>', 'def', 'other'. A use is recognised when the occurrence is
    the argument of a reference macro; a def when it is the argument of \\label.
    """
    out = []
    for m in re.finditer(re.escape(l), s):
        st = m.start()
        en = m.end()
        if s[st - 1:en + 1] != "{" + l + "}":
            out.append((st, "other"))
            continue
        kind = "other"
        for mac in MACROS:
            rx = USE_RX[(mac, l)]
            for mm in rx.finditer(s):
                if mm.start() < st and mm.end() == en + 1:
                    kind = "use:" + mac
                    break
            if kind != "other":
                break
        if kind == "other" and s[st - len(LABEL_PRE):st] == LABEL_PRE:
            kind = "def"
        out.append((st, kind))
    return out


def census_file(lines):
    """{label: {'def': [ln], 'use': [(ln, macro)], 'raw': [ln], 'other': [(ln, ctx)],
                'commented': [(ln, macro)]}}"""
    out = {l: {"def": [], "use": [], "raw": [], "other": [], "commented": []} for l in LABELS}
    for i, raw in enumerate(lines, 1):
        s = raw.decode("utf-8", "replace")
        cut = uncommented_prefix(s)
        for l in LABELS:
            for st, kind in classify(s, l):
                out[l]["raw"].append(i)
                if kind == "def":
                    out[l]["def"].append(i)
                elif kind.startswith("use:"):
                    out[l]["use"].append((i, kind[4:]))
                    if st >= cut:
                        out[l]["commented"].append((i, kind[4:]))
                else:
                    out[l]["other"].append((i, s.strip()[:110]))
    return out


def whole_file_recount(text, l):
    """Independent method: one regex over the WHOLE file text, not line by line."""
    n = 0
    for mac in MACROS:
        n += len(re.findall(r"(?<![A-Za-z])\\" + mac + r"\{" + re.escape(l) + r"\}", text))
    return n


def main():
    fails = []
    print("=" * 74)
    print("(0) PINS - round-1 artefacts that must survive, then the scanned tree")
    for rel, nbytes, sha in ARTEFACTS:
        raw = read_bytes(rel)
        got = hashlib.sha1(raw).hexdigest()
        ok = len(raw) == nbytes and got == sha
        print("  %s  %-62s %6d B sha1 %s"
              % ("PASS" if ok else "FAIL", os.path.basename(rel), len(raw), got[:12]))
        if not ok:
            fails.append(("artefact-pin", rel))

    files = sorted([d + "/" + f for d in SCAN_DIRS
                    for f in os.listdir(os.path.join(ROOT, d)) if f.endswith(".tex")])
    text = {}
    for f in files:
        raw = read_bytes(f)
        text[f] = raw
        lines = split_lines(raw)
        bare = raw.count(b"\n") - raw.count(b"\r\n")
        print("  pin   %-46s %8d B  CRLF %5d  bareLF %d  sha1 %s"
              % (f, len(raw), raw.count(b"\r\n"), bare,
                 hashlib.sha1(raw).hexdigest()[:12]))

    print("=" * 74)
    print("(1) SCOPE")
    print("  %d .tex files under %s" % (len(files), "/".join(SCAN_DIRS)))

    lines_of = {f: split_lines(text[f]) for f in files}
    data = {f: census_file(lines_of[f]) for f in files}

    print("=" * 74)
    print("(2) PER-FILE CENSUS  (use = one occurrence of \\eqref/\\ref/\\autoref/\\cref{lab})")
    measured = {}
    for l in LABELS:
        per, perlines, sites, defs = {}, {}, [], []
        for f in files:
            d = data[f][l]
            if d["def"]:
                defs.append("%s L%s" % (f, ",".join(str(x) for x in d["def"])))
            if d["use"]:
                per[short(f)] = len(d["use"])
                perlines[short(f)] = len({ln for ln, _ in d["use"]})
                for ln, mac in sorted(d["use"]):
                    sites.append("%s L%d:%s" % (f, ln, mac))
        tot = sum(per.values())
        totl = sum(perlines.values())
        measured[l] = {"per": per, "perlines": perlines, "total": tot,
                       "totlines": totl, "sites": sites, "defs": defs}
        print("  %s" % l)
        print("      defined  %d: %s" % (len(defs), "; ".join(defs) if defs else "NONE"))
        print("      used     %d occurrences on %d distinct lines" % (tot, totl))
        for k in sorted(per, key=lambda x: (-per[x], x)):
            print("         %-10s %2d occ  (%2d lines)" % (k, per[k], perlines[k]))
        for s in sites:
            print("           site %s" % s)
        if len(defs) != 1:
            fails.append(("def-count", "%s has %d definitions" % (l, len(defs))))
        if tot != totl:
            print("         NOTE  occurrences != distinct lines for this label: the two "
                  "conventions differ here and the table must say which it uses")

    print("=" * 74)
    print("(3) MACRO-FORM COMPLETENESS - every raw occurrence of the label string classified")
    nunclass = 0
    for l in LABELS:
        nraw = sum(len(data[f][l]["raw"]) for f in files)
        nuse = measured[l]["total"]
        ndef = sum(len(data[f][l]["def"]) for f in files)
        noth = [(f, ln, ctx) for f in files for ln, ctx in data[f][l]["other"]]
        nunclass += len(noth)
        ok = nraw == nuse + ndef + len(noth)
        print("  %-18s raw %2d = used %2d + defined %d + unclassified %d   %s"
              % (l, nraw, nuse, ndef, len(noth), "OK" if ok else "MISMATCH"))
        for f, ln, ctx in noth:
            print("      UNCLASSIFIED %s L%d  %r" % (f, ln, ctx))
            fails.append(("unclassified", "%s L%d" % (f, ln)))
        if not ok:
            fails.append(("raw-accounting", l))

    print("=" * 74)
    print("(4) COMMENT CHECK - a use site behind an unescaped '%' would not be typeset")
    ncom = sum(len(data[f][l]["commented"]) for f in files for l in LABELS)
    print("  commented use sites: %d" % ncom)
    for f in files:
        for l in LABELS:
            for ln, mac in data[f][l]["commented"]:
                print("      COMMENTED %s L%d:%s" % (f, ln, mac))
                fails.append(("commented", "%s L%d" % (f, ln)))

    print("=" * 74)
    print("(5) COMPARISON AGAINST THE FIGURES QUOTED FROM review-r1.md")
    print("    left column = measured in (2); right column = quoted review text, provenance given")
    ndis = 0
    for l, rev in REVIEW_PER_FILE.items():
        mine = measured[l]
        same = rev["counts"] == mine["per"] and rev["total"] == mine["total"]
        print("  %-18s %s" % (l, "AGREE" if same else "DISAGREE"))
        print("      review  : total %2d  %s" % (rev["total"], sorted(rev["counts"].items())))
        print("      measured: total %2d  %s" % (mine["total"], sorted(mine["per"].items())))
        print("      source  : %s" % rev["src"])
        if not same:
            ndis += 1
            print("      differing keys: %s"
                  % sorted({k for k in set(rev["counts"]) | set(mine["per"])
                            if rev["counts"].get(k) != mine["per"].get(k)}))
            fails.append(("disagreement", l))
    for l, t in REVIEW_TOTALS_ONLY.items():
        same = measured[l]["total"] == t
        print("  %-18s %s  review gives the total only (%d); measured %d"
              % (l, "AGREE" if same else "DISAGREE", t, measured[l]["total"]))
        if not same:
            ndis += 1
            fails.append(("disagreement", l))
    print("  disagreements: %d" % ndis)

    print("=" * 74)
    print("(6) POSITIVE CONTROLS - each MUST behave as stated")
    nctrl = 0

    # CTRL-A  a label that does not exist must census to zero raw occurrences.
    fake = "eq:vev-is-frameX"
    n = sum(len(re.findall(re.escape(fake), text[f].decode("utf-8", "replace")))
            for f in files)
    okA = n == 0
    print("  CTRL-A  nonexistent label %r: %d raw occurrences (must be 0): %s"
          % (fake, n, "OK" if okA else "FAIL"))
    nctrl += 1
    if not okA:
        fails.append(("control-A", fake))

    # CTRL-B  inject a synthetic line carrying two references into a COPY and require the
    #         classifier to see both. A vacuous counter would still report 0.
    probe = "  text \\eqref{eq:vev-is-frame} and \\ref{eq:vev-is-frame} end\r\n"
    inj = census_file([probe.encode("utf-8")])
    nB = len(inj["eq:vev-is-frame"]["use"])
    okB = nB == 2
    print("  CTRL-B  synthetic line yields %d eq:vev-is-frame uses (must be 2): %s"
          % (nB, "OK" if okB else "FAIL"))
    nctrl += 1
    if not okB:
        fails.append(("control-B", nB))

    # CTRL-C  the same reference behind an unescaped '%' must be caught by section (4)'s test.
    com = "  50% of the time \\eqref{eq:vev-is-frame} is used"
    cut = uncommented_prefix(com)
    pos = com.find("\\eqref{eq:vev-is-frame}")
    okC = pos >= cut
    print("  CTRL-C  commented probe at %d, first unescape-%% at %d, behind comment: %s "
          "(must be True): %s" % (pos, cut, pos >= cut, "OK" if okC else "FAIL"))
    nctrl += 1
    if not okC:
        fails.append(("control-C", (pos, cut)))

    # CTRL-D  cross-method recount. For EVERY file and EVERY label, one regex over the whole
    #         file text must equal the line-by-line per-file count. This tests the CRLF line
    #         splitting and the per-line loop against an independent traversal, and it is what
    #         makes the ch17 zeros in section (5) a measurement rather than an assumption.
    bad = []
    shorts = [short(f) for f in files]
    if len(set(shorts)) != len(shorts):
        fails.append(("short-collision", [s for s in set(shorts) if shorts.count(s) > 1]))
        print("  CTRL-D-pre  short names are not unique; section (2) aggregation is unsafe")
    for f in files:
        whole = text[f].decode("utf-8", "replace")
        for l in LABELS:
            w = whole_file_recount(whole, l)
            line = len(data[f][l]["use"])
            if w != line:
                bad.append((f, l, w, line))
    okD = not bad
    print("  CTRL-D  whole-file regex recount equals the line-by-line census on %d file x "
          "label pairs: %s" % (len(files) * len(LABELS), "OK" if okD else "FAIL"))
    for f, l, w, line in bad[:10]:
        print("      MISMATCH %s %s whole=%d line=%d" % (f, l, w, line))
        fails.append(("control-D", (f, l)))
    nctrl += 1
    if not okD:
        fails.append(("control-D", bad[:3]))

    print("  %d controls run" % nctrl)

    print("=" * 74)
    if fails:
        print("CENSUS-353-R2 FAIL - %d problem(s): %s" % (len(fails), sorted(set(fails))))
        return 1
    print("CENSUS-353-R2 PASS - per-file census measured from %d .tex files over %d labels; "
          "0 unclassified raw occurrences; 0 commented use sites; %d disagreements with the "
          "review figures; %d controls fired"
          % (len(files), len(LABELS), ndis, nctrl))
    return 0


if __name__ == "__main__":
    sys.exit(main())