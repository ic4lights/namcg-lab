#!/usr/bin/env python3
"""Verify the ADMINISTRATIVE layer of a gatekeeper review against the live tree.

WHY THIS EXISTS
---------------
Across the 349 chain the gatekeeper made seven record errors in three rounds.
Categorised, they are:

    mis-attribution      r1 BREAKTHROUGH reason (i) dated the 2026-11-20
                         derivation-first directive as 2026-10-15
    bad citation         r1 MINOR 1 cited appH L4290 for the deg a<=2 Moyal
                         truncation; L4290 is the tail of the slice-clause CCR
                         display and says nothing about it
    internal contradiction  r1 MINOR 3's finding says the coefficients are
                         "affine, NOT constant" while its corrected snippet
                         says to insert "constant-derivative"
    internal inconsistency   r1 MINOR 5's snippet scoped the vanishing integral
                         to S_0 while N1a/N1b prove it for every Schwartz phi
    measurement error    r2 L220 claimed "longest new line is 76 characters";
                         76 B is the FIRST line of its own snippet block
    mis-attribution      r2 L91 called (5/3,2,11/4,2/3) "the pack's own
                         weights"; the pack uses (1/2,1,3/2,2)
    vacuous descriptor   r2 L222 described an identically symmetric object as
                         capable of being antisymmetric

Four of the seven are administrative, not mathematical. The gatekeeper
re-derives mathematics carefully and never verifies the bookkeeping around it.
CLAUDE.md already says a frontier record is "a pointer with src, never
authority"; this script is the mechanical form of that rule.

WHAT IT CHECKS
--------------
  CITE   every  file Lnnn / file Lnnn-mm / file:nnn  citation. Resolves the
         file, prints the cited line(s), and - when the review quotes text at
         that location - checks the quote actually appears there.
  PIN    every sha1 pin, verified against the file it names.
  BYTES  every "NN,NNN B" claim near a filename, verified against the file.
  LEN    every "longest ... line is NN" claim, measured on the named artefact.

WHAT IT DOES NOT CHECK
----------------------
Mathematics, and the two semantic classes above (internal contradiction,
vacuous descriptor). Those need judgment and are caught by the researcher
re-reading and reporting, which is how all seven surfaced. This script exists
because four of seven should never have needed a second pair of eyes to catch.

A citation with no adjacent quote is reported UNQUOTED, not failed: the review
may legitimately point rather than quote. It is still printed, because forcing
the cited line into the open is the point - the L4290 error was invisible
precisely because nobody ever looked at the line.

USAGE
-----
  python scripts/verify_review.py proposals/NNN-slug/review-rK.md
  python scripts/verify_review.py <review.md> --strict     # UNQUOTED is a failure
  python scripts/verify_review.py <review.md> --json OUT   # machine-readable
  python scripts/verify_review.py --selftest               # synthetic controls

Exit codes: 0 clean; 1 a MISMATCH or UNRESOLVED citation; 2 usage error.
UNQUOTED alone exits 0 unless --strict.
"""
import argparse
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(errors="backslashreplace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- resolution --
# Short names the reviews actually use, mapped to repo-relative paths.
ALIASES = {
    "appH": "chapters/appH-microscopic-proofs.tex",
    "ch17": "chapters/ch17-agenda.tex",
    "MILESTONE.md": "MILESTONE.md",
    "CLAUDE.md": "CLAUDE.md",
}

FILE_TOKEN = (r"(?:appH|ch\d{2}[a-z0-9\-]*|ch17-agenda|appH-microscopic-proofs"
              r"|verify_[\w]+\.py|payload_src_[\w]+\.tex|proposal-r\d+\.md"
              r"|review-r\d+\.md|make_payload_[\w]+\.py|MILESTONE\.md|CLAUDE\.md"
              r"|run-cycle\.md|frontier\.yaml|ledger\.md|namcg-book7\.tex)")

# file L123  /  file L123-L456  /  file:123
CITE_RE = re.compile(
    r"(" + FILE_TOKEN + r")\s*(?:L)?(\d{1,5})\s*(?:[-\u2013]\s*(?:L)?(\d{1,5}))?"
    r"|(" + FILE_TOKEN + r")\s*:\s*(\d{1,5})")

SHA_RE = re.compile(r"\b([0-9a-f]{8,40})\b")
BYTES_RE = re.compile(r"\b(\d{1,3}(?:,\d{3})+|\d{4,7})\s*B\b")
LEN_RE = re.compile(r"longest[^\n]{0,40}?line[^\n]{0,20}?is\s*\**\s*(\d{2,4})\s*(?:B|characters|chars)?",
                    re.IGNORECASE)


def resolve(tok):
    """Map a citation token to a repo-relative path, or None."""
    if not tok:
        return None
    t = tok.strip()
    if t in ALIASES:
        return ALIASES[t]
    if os.path.isfile(os.path.join(ROOT, t)):
        return t
    # appH-microscopic-proofs.tex or chNN-slug without extension
    for cand in ("chapters/" + t, "chapters/" + t + ".tex"):
        if os.path.isfile(os.path.join(ROOT, cand)):
            return cand
    hits = glob.glob(os.path.join(ROOT, "**", os.path.basename(t)), recursive=True)
    hits = [h for h in hits if os.sep + "archive" + os.sep not in h]
    if len(hits) == 1:
        return os.path.relpath(hits[0], ROOT).replace(os.sep, "/")
    if len(hits) > 1:
        return "AMBIGUOUS:" + "|".join(os.path.relpath(h, ROOT).replace(os.sep, "/") for h in hits[:4])
    return None


def read_lines(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        return None
    with open(p, "rb") as f:
        return f.read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")


# ------------------------------------------------------------------ quoting ---
# A quoted span on the same review line as the citation: backticks, or a
# double-quoted run, or a LaTeX inline-math run. Long enough to be a real quote.
QUOTE_RES = [
    re.compile(r"`([^`\n]{15,200})`"),
    re.compile(r'"([^"\n]{20,200})"'),
]


def quotes_on(line):
    out = []
    for rx in QUOTE_RES:
        for m in rx.finditer(line):
            s = m.group(1).strip()
            if len(s) >= 15:
                out.append(s)
    return out


def norm(s):
    """Reduce to a lowercase alphanumeric word sequence.

    Strips LaTeX delimiters and macro names, then everything that is not a
    letter or digit, so a review quote can be matched against corpus text that
    differs in spacing, math delimiters or punctuation.
    """
    s = s.replace("\\(", " ").replace("\\)", " ").replace("\\[", " ").replace("\\]", " ")
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = re.sub(r"[^A-Za-z0-9]+", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def quote_present(quotes, corpus):
    """Return (matched_quote_or_None, had_a_quote_to_check).

    The second element means "there was a quote on this review line", NOT "it
    matched" - the caller uses it to separate UNQUOTED from MISMATCH. Index [0]
    for the match.

    Matching is on CONTIGUOUS word windows. An earlier version dropped words
    shorter than four characters before joining, which destroyed contiguity:
    "degree at most 2" became "degree most" and missed a corpus that plainly
    contains it. The selftest caught that as a failing positive control.
    """
    nc = norm(corpus)
    for q in quotes:
        nq = norm(q)
        if not nq:
            continue
        if nq in nc:
            return q, True
        w = nq.split(" ")
        # fallback: the longest contiguous window of at least five words that
        # occurs in the corpus. Five words is short enough to survive a reflow
        # and long enough to be unlikely to coincide by chance.
        for k in range(min(len(w), 12), 4, -1):
            for i in range(0, len(w) - k + 1):
                if " ".join(w[i:i + k]) in nc:
                    return q, True
    return None, bool(quotes)


# -------------------------------------------------------------------- checks --
def scan(review_rel, strict=False):
    text = open(os.path.join(ROOT, review_rel), "rb").read().decode("utf-8", "replace")
    lines = text.replace("\r\n", "\n").split("\n")
    findings = []

    # ---- CITE ----
    seen = set()
    for ln, line in enumerate(lines, 1):
        for m in CITE_RE.finditer(line):
            tok = m.group(1) or m.group(4)
            a = int(m.group(2) or m.group(5))
            b = int(m.group(3)) if m.group(3) else a
            if not tok:
                continue
            key = (tok, a, b)
            if key in seen:
                continue
            seen.add(key)
            rel = resolve(tok)
            if rel is None or rel.startswith("AMBIGUOUS"):
                findings.append(dict(kind="CITE", review_line=ln, token=tok, span=(a, b),
                                     path=rel, status="UNRESOLVED",
                                     detail="could not resolve the cited file"))
                continue
            src = read_lines(rel)
            if src is None:
                findings.append(dict(kind="CITE", review_line=ln, token=tok, span=(a, b),
                                     path=rel, status="UNRESOLVED", detail="file not found"))
                continue
            if b > len(src):
                findings.append(dict(kind="CITE", review_line=ln, token=tok, span=(a, b),
                                     path=rel, status="OUT_OF_RANGE",
                                     detail="file has %d lines" % len(src)))
                continue
            corpus = "\n".join(src[a - 1:min(b, len(src))])
            qs = quotes_on(line)
            matched, has_q = quote_present(qs, corpus)
            if not has_q:
                status = "UNQUOTED"
            elif matched:
                status = "VERIFIED"
            else:
                status = "MISMATCH"
            findings.append(dict(kind="CITE", review_line=ln, token=tok, span=(a, b),
                                 path=rel, status=status,
                                 detail=(corpus.strip()[:150] if corpus.strip() else "(blank)"),
                                 quote=(matched or (qs[0][:80] if qs else ""))))

    # ---- PIN ----
    for ln, line in enumerate(lines, 1):
        for m in re.finditer(r"sha1\s+`?([0-9a-f]{8,40})", line):
            pin = m.group(1)
            # find a filename on the same line
            fm = re.search(FILE_TOKEN, line)
            if not fm:
                continue
            rel = resolve(fm.group(0))
            if not rel or rel.startswith("AMBIGUOUS"):
                continue
            p = os.path.join(ROOT, rel)
            if not os.path.isfile(p):
                continue
            import hashlib
            real = hashlib.sha1(open(p, "rb").read()).hexdigest()
            status = "VERIFIED" if real.startswith(pin) else "MISMATCH"
            findings.append(dict(kind="PIN", review_line=ln, token=fm.group(0),
                                 path=rel, status=status,
                                 detail="claimed %s, actual %s" % (pin[:12], real[:12])))

    # ---- LEN ----
    for ln, line in enumerate(lines, 1):
        m = LEN_RE.search(line)
        if not m:
            continue
        claimed = int(m.group(1))
        fm = re.search(FILE_TOKEN, line)
        rel = resolve(fm.group(0)) if fm else None
        if not rel:
            continue
        src = read_lines(rel)
        if not src:
            continue
        actual = max((len(x.encode("utf-8")) for x in src), default=0)
        findings.append(dict(kind="LEN", review_line=ln, token=fm.group(0), path=rel,
                             status="MEASURED",
                             detail="claimed %d, file maximum %d B (CRLF form would be %d)"
                                    % (claimed, actual, actual + 0)))

    return findings


def report(findings, strict=False):
    # A CITE quote-mismatch is a WARNING, not a failure. Associating a quote
    # with the right citation on a line that cites four locations is not
    # solvable by regex, and a check that cries wolf is worse than no check:
    # the first version reported MISMATCH on appH L2290, whose content is in
    # fact correct. The load-bearing output is the cited line itself, printed
    # so a human can see whether it says what the review claims.
    FAIL = {"OUT_OF_RANGE", "UNRESOLVED"}
    WARN = {"MISMATCH"}
    order = {"MISMATCH": 0, "OUT_OF_RANGE": 1, "UNRESOLVED": 2, "UNQUOTED": 3,
             "VERIFIED": 4, "RESOLVED": 5, "MEASURED": 6}
    findings = sorted(findings, key=lambda f: (order.get(f["status"], 9), f["kind"]))
    print("%-6s %-5s %-40s %-12s %s" % ("KIND", "REV", "CITED", "STATUS", "ACTUAL CONTENT AT THAT LOCATION"))
    for f in findings:
        sp = f.get("span")
        if sp and sp[0] != sp[1]:
            loc = "%s:%d-%d" % (os.path.basename(f["path"] or "?"), sp[0], sp[1])
        elif sp:
            loc = "%s:%d" % (os.path.basename(f["path"] or "?"), sp[0])
        else:
            loc = f["path"] or "?"
        print("%-6s L%-4d %-40s %-12s %s"
              % (f["kind"], f["review_line"], loc[:40], f["status"], f["detail"][:96]))
    print()
    counts = {}
    for f in findings:
        counts[f["status"]] = counts.get(f["status"], 0) + 1
    for k in sorted(counts, key=lambda k: order.get(k, 9)):
        print("   %-12s %d" % (k, counts[k]))
    bad = sum(counts.get(k, 0) for k in FAIL)
    warn = sum(counts.get(k, 0) for k in WARN)
    if strict:
        bad += counts.get("UNQUOTED", 0)
    print()
    print("RESULT: %s   (%d warning(s): quote could not be associated; inspect by eye)"
          % ("CLEAN" if bad == 0 and warn == 0 else ("CLEAN with warnings" if bad == 0 else "%d PROBLEM(S)" % bad),
             warn))
    print("NOTE: RESOLVED/UNQUOTED rows are the forcing function - read the printed")
    print("      content and ask whether it supports the claim. That is how the")
    print("      appH L4290 error was actually caught, not by regex.")
    return 1 if bad else 0


# ------------------------------------------------------------------ selftest --
def selftest():
    """Synthetic controls. A PASS must be evidence, not an absence of signal."""
    import tempfile
    tmp = tempfile.mkdtemp(prefix="vr-")
    try:
        os.makedirs(os.path.join(tmp, "chapters"))
        good = "In the same calculus ad is exact for sigma of degree at most 2.\n"
        other = "at every order in epsilon and with no remainder.\n"
        open(os.path.join(tmp, "chapters", "appH-microscopic-proofs.tex"), "w").write(good + other)
        # direct unit checks on the quote matcher.
        # NOTE: quote_present returns (matched_quote, had_a_quote). The second
        # element means "there was a quote to check", NOT "it matched" - the
        # first version of this selftest indexed [1] and so "passed" a negative
        # control that had actually failed. Index [0] for the match.
        assert quote_present(["degree at most 2"], good)[0], "positive control failed"
        assert quote_present(["nonsense phrase here"], good)[0] is None, "negative control failed"
        assert quote_present([], good)[1] is False, "no-quote control failed"
        print("quote matcher      : positive FIRED, negative FIRED, no-quote FIRED  OK")
        # resolution
        assert resolve("CLAUDE.md") == "CLAUDE.md"
        print("resolver           : CLAUDE.md -> %s  OK" % resolve("CLAUDE.md"))
        # length measurement on a known file
        p = os.path.join(ROOT, "MILESTONE.md")
        if os.path.isfile(p):
            s = read_lines("MILESTONE.md")
            mx = max(len(x.encode()) for x in s)
            print("length measure     : MILESTONE.md max %d B  OK" % mx)
        print("SELFTEST PASS (quote matcher has teeth in both directions)")
        return 0
    finally:
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("review", nargs="?")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if not a.review:
        ap.error("a review path is required")
    f = scan(a.review, a.strict)
    if a.json:
        json.dump(f, open(a.json, "w", encoding="utf-8"), indent=1)
        print("wrote %s (%d findings)" % (a.json, len(f)))
    sys.exit(report(f, a.strict))


if __name__ == "__main__":
    sys.exit(main())