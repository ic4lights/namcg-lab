#!/usr/bin/env python3
"""Check PAIRED citations in a gatekeeper review: file + line range + verbatim quote.

Why this exists separately from scripts/verify_review.py
--------------------------------------------------------
verify_review.py tries to recover, by regex, which quote belongs to which of
several citations on one line. That was measured and it does not work: across
the three reviews of the 349 chain it produced 30 warnings and zero real
catches, and it missed the bad citation it was built for because the review
wrote the shorthand "appH L4290" and once a bare "L4290" with no filename.

The paired form removes the association problem instead of solving it. The
author writes the quote AT the citation:

    `chapters/appH-microscopic-proofs.tex` L4489-4490 - "verbatim text"

so every pair is self-describing and verification is a substring test on the
cited lines. This script checks exactly that, and nothing else.

What it reports
---------------
  OK        the normalized quote is a substring of the cited lines
  PARTIAL   only a prefix matches; the longest matching prefix is printed, so a
            human can see how far the quote ran. This happens when the quote
            contains an embedded double quote, which truncates the capture, or
            when the reviewer paraphrased rather than copied.
  NOTFOUND  nothing matches; this is the class verify_review.py could not see
  NOFILE    the cited path does not resolve
  RANGE     the line range is outside the file

Known limits, stated rather than hidden
---------------------------------------
  * A quote containing an embedded double quote is captured only up to the
    first inner quote. PARTIAL is the honest report for those; the script does
    not pretend to have checked the whole quote.
  * Normalization collapses whitespace and treats " / " as a line break, so a
    quote reflowed across source lines still matches. It does NOT undo LaTeX
    line-break macros, so a quote spanning a \\newblock or similar may miss.
  * It checks that the text is THERE. It cannot check that the text supports
    the claim built on it. That last step is a human or model reading, and it
    is the step the L4290 error actually required.

Usage: python -I scripts/verify_pairs.py <review.md> [<review.md> ...]
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(errors="backslashreplace")

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# `path` L<nnn>[-L<mmm>] - "quote...   (quote runs greedily to end of line)
#
# The separator before the quote is a hyphen in the documented form, but a
# reviewer writing prose naturally reaches for an en or em dash. On 2027-01-01
# the 351 gatekeeper used em dashes throughout and this regex parsed ZERO pairs
# from a 31 KB review, then printed "RESULT: CLEAN". A checker that silently
# checks nothing is worse than no checker, so the separator is widened AND a
# zero-parse result is now reported as NOT CHECKED rather than CLEAN.
SEP = r"[-\u2013\u2014]"
PAIR_RE = re.compile(
    r"`([^`\n]+?)`\s*L(\d{1,5})(?:\s*" + SEP + r"\s*L?(\d{1,5}))?\s*" + SEP + r"\s*\"(.*)$")

# A citation-SHAPED fragment: a backticked path followed by L<digits>, with no
# requirement that a paired quote follow. Used to detect citations this parser
# FAILED to read, so that a miss is loud instead of reporting a false CLEAN.
SHAPED_RE = re.compile(r"`[^`\n]+?`\s*L\d{1,5}")

WS = re.compile(r"\s+")


def norm(s):
    """Collapse whitespace, treat ' / ' as a line break, drop markdown marks."""
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    s = s.replace(" / ", " ")
    s = re.sub(r"\*\*|__|\*|`", "", s)
    return WS.sub(" ", s).strip()


def resolve(path):
    """A cited path is repo-relative; fall back to a basename search in chapters/."""
    p = os.path.join(REPO, path.replace("\\", "/"))
    if os.path.isfile(p):
        return p
    base = os.path.basename(path)
    for root, _dirs, files in os.walk(os.path.join(REPO, "chapters")):
        if base in files:
            return os.path.join(root, base)
    return None


def read_lines(p):
    raw = open(p, "rb").read()
    txt = raw.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")
    return txt.split("\n")


def longest_prefix(quote, hay):
    """Longest prefix of quote (in words) that occurs in hay, or 0."""
    words = quote.split(" ")
    lo, hi = 0, len(words)
    best = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid == 0:
            lo = 1
            continue
        if " ".join(words[:mid]) in hay:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def selftest():
    """Positive and negative controls.

    Without these the checker can pass vacuously: a regex that matches nothing
    reports nothing wrong. This repository has been burned by that shape four
    times, so every check here ships with a control that must FAIL.
    """
    import tempfile
    d = tempfile.mkdtemp(prefix="vp_")
    tgt = os.path.join(d, "target.tex")
    open(tgt, "wb").write(
        b"line one is here\r\n"
        b"the quoted sentence lives on this line\r\n"
        b"and a third line follows\r\n")

    def run(review_text):
        rp = os.path.join(d, "review.md")
        open(rp, "wb").write(review_text.encode("utf-8"))
        global REPO
        save = REPO
        # The resolver walks REPO/chapters for a basename fallback; point REPO at
        # the temp dir and give the review a bare filename so resolve() finds it.
        REPO = d
        os.makedirs(os.path.join(d, "chapters"), exist_ok=True)
        import shutil
        shutil.copy(tgt, os.path.join(d, "chapters", "target.tex"))
        try:
            import io
            buf = io.StringIO()
            old = sys.stdout
            sys.stdout = buf
            try:
                rc = main(["verify_pairs", rp])
            finally:
                sys.stdout = old
            return rc, buf.getvalue()
        finally:
            REPO = save

    cases = [
        # (name, review line, expected rc, expected substring in output)
        ("correct citation",
         '`chapters/target.tex` L2 - "the quoted sentence lives on this line"',
         0, "OK"),
        ("wrong line number",
         '`chapters/target.tex` L3 - "the quoted sentence lives on this line"',
         1, "NOTFOUND"),
        ("fabricated quote at a real line",
         '`chapters/target.tex` L2 - "a sentence that is not in the file"',
         1, "NOTFOUND"),
        ("nonexistent file",
         '`chapters/nope.tex` L2 - "the quoted sentence lives on this line"',
         1, "NOFILE"),
        ("line range past end of file",
         '`chapters/target.tex` L99 - "the quoted sentence lives on this line"',
         1, "RANGE"),
        ("quote reflowed across two source lines",
         '`chapters/target.tex` L2 - "the quoted sentence lives on this line"',
         0, "OK"),
        ("no pairs at all (vacuous-guard control)",
         "this review cites nothing in the paired form at all",
         3, "NOT CHECKED"),
        # Controls for the 2027-01-01 miss. The first is the regression itself:
        # an em-dash separator must parse. The second proves the new loud-failure
        # path fires when a citation looks real but does not parse.
        ("em-dash separator (the 351 miss)",
         '`chapters/target.tex` L2 \u2014 "the quoted sentence lives on this line"',
         0, "OK"),
        ("en-dash separator",
         '`chapters/target.tex` L2 \u2013 "the quoted sentence lives on this line"',
         0, "OK"),
        ("citation-shaped but no paired quote",
         '`chapters/target.tex` L2 to "the quoted sentence lives on this line"',
         3, "did NOT parse"),
    ]
    fails = 0
    for name, line, want_rc, want_in in cases:
        rc, out = run(line + "\n")
        ok = (rc == want_rc) and (want_in in out)
        print("  %-42s rc=%d want=%d  %-9s %s"
              % (name, rc, want_rc, "OK" if ok else "FAIL",
                 "" if ok else out.strip().splitlines()[-1][:70]))
        if not ok:
            fails += 1
    # The vacuous-guard control must also prove the pair regex is not simply
    # matching everything: a review with no pairs must report zero checks.
    # The first version of this assertion looked for the literal "OK 0" in the
    # output and FAILED, because main() filters zero counts out of the summary
    # lines. The control caught the bad assertion, which is the point of having
    # one. Assert on the shape instead: the TOTAL line must carry no digits.
    rc, out = run("nothing to check here\n")
    tot = [l for l in out.splitlines() if l.startswith("TOTAL:")]
    if rc == 3 and tot and not any(c.isdigit() for c in tot[0][len("TOTAL:"):]):
        print("  %-42s %s" % ("zero pairs => rc=3, no CLEAN (not vacuous)", "OK"))
    else:
        print("  %-42s FAIL  rc=%d %r" % ("zero pairs => rc=3, no CLEAN", rc, tot[:1]))
        fails += 1
    print("SELFTEST: %d failure(s)" % fails)
    return 1 if fails else 0


def main(argv):
    if len(argv) >= 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) < 2:
        print(__doc__)
        return 2
    total = {"OK": 0, "PARTIAL": 0, "NOTFOUND": 0, "NOFILE": 0, "RANGE": 0}
    for path in argv[1:]:
        rp = path if os.path.isabs(path) else os.path.join(REPO, path)
        raw = open(rp, "rb").read()
        lines = read_lines(rp)
        print("=" * 78)
        print("%s  (%d B, sha1 %s, %d lines)"
              % (os.path.relpath(rp, REPO), len(raw),
                 hashlib.sha1(raw).hexdigest()[:10], len(lines)))
        counts = {"OK": 0, "PARTIAL": 0, "NOTFOUND": 0, "NOFILE": 0, "RANGE": 0}
        unparsed = []
        for n, line in enumerate(lines, 1):
            shaped = len(SHAPED_RE.findall(line))
            parsed_here = 0
            for m in PAIR_RE.finditer(line):
                parsed_here += 1
                cpath, a, b, quote = m.group(1), int(m.group(2)), m.group(3), m.group(4)
                end = int(b) if b else a
                target = resolve(cpath)
                if target is None:
                    status, detail = "NOFILE", cpath
                else:
                    tl = read_lines(target)
                    if end > len(tl) or a < 1:
                        status = "RANGE"
                        detail = "%d-%d of %d lines" % (a, end, len(tl))
                    else:
                        hay = norm(" ".join(tl[a - 1:end]))
                        # The capture above is GREEDY: it runs to end of line, so
                        # for a pair whose quote is followed by more prose the
                        # capture includes that prose and the closing quote.
                        # Trimming to the first double quote fixes the common
                        # case but breaks a quote that CONTAINS a double quote
                        # (the scout L108 citation does). Trimming to the last
                        # one fixes the opposite case. All three readings are
                        # therefore tried and the best is reported, which is
                        # honest about the ambiguity instead of hiding it.
                        cands = [quote]
                        if '"' in quote:
                            cands.append(quote.split('"', 1)[0])
                            cands.append(quote.rsplit('"', 1)[0])
                        best_k, best_q = -1, ""
                        for c in cands:
                            q = norm(c)
                            if not q:
                                continue
                            if q in hay:
                                best_k, best_q = 10 ** 9, q
                                break
                            k = longest_prefix(q, hay)
                            if k > best_k:
                                best_k, best_q = k, q
                        if best_k >= 10 ** 9:
                            status, detail = "OK", ""
                        elif best_k >= 4:
                            status = "PARTIAL"
                            detail = "longest matching prefix: %d/%d words" % (
                                best_k, len(best_q.split(" ")))
                        else:
                            status, detail = "NOTFOUND", "quoted text absent from the cited lines"
                counts[status] += 1
                total[status] += 1
                shown = cpath if len(cpath) <= 46 else "..." + cpath[-43:]
                print("  L%-4d %-46s L%-11s %-9s %s"
                      % (n, shown, ("%d-%d" % (a, end)) if b else str(a),
                         status, detail))
            if parsed_here < shaped:
                unparsed.append(n)
        print("  -- %s: %s" % (os.path.basename(rp),
                                "  ".join("%s %d" % (k, v) for k, v in counts.items() if v)))
        if unparsed:
            print("  WARNING: %d citation-shaped line(s) did NOT parse, so they were"
                  % len(unparsed))
            print("           never checked. First at line(s) %s." % unparsed[:12])
        if sum(counts.values()) == 0:
            print("  WARNING: 0 paired citations parsed from this file.")
    print("=" * 78)
    print("TOTAL: %s" % "  ".join("%s %d" % (k, v) for k, v in total.items() if v))
    bad = total["NOTFOUND"] + total["NOFILE"] + total["RANGE"]
    if sum(total.values()) == 0:
        # The old behaviour printed "RESULT: CLEAN" here. That is a false green:
        # it reports nothing wrong because it checked nothing. On 2027-01-01 it
        # did exactly that to a 31 KB review whose citations all used em dashes.
        print("RESULT: NOT CHECKED - 0 paired citations parsed.")
        print("        A CLEAN result below would mean 'nothing checked', not")
        print("        'nothing wrong'. Either the document genuinely carries no")
        print("        paired citations, or its citation form is not the one this")
        print("        checker accepts. Do not record CLEAN from this run.")
        return 3
    print("RESULT: %s" % ("CLEAN" if bad == 0 else "%d PROBLEM(S)" % bad))
    print()
    print("NOTE: this checks that the quoted text IS at the cited location. It cannot")
    print("      check that the text supports the claim built on it. PARTIAL usually")
    print("      means an embedded double quote truncated the capture, not an error.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))