"""survey_352_r1.py -- proposal 352 round 1, TASK 1: which composition convention
does the corpus actually use?

Two outputs, both saved to proposals/352-composition-convention-clause/:
  output_survey_352_r1.txt  the hit counts and the verbatim lines, for the proposal
                            to quote in paired form;
  the absence counts for "Kohn", "Nirenberg", "standard symbol", "pointwise",
  "Moyal", "Weyl", "star product", "composition" over ALL chapters/*.tex files.

The absence counts are the load-bearing part of task 1: a convention the corpus
never names cannot be the convention the corpus is using, and a name that occurs
exactly once fixes where the corpus does commit.

RUN:  python scripts/run_capped.py --timeout 120 -- \
        python -I proposals/352-composition-convention-clause/survey_352_r1.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.join("scripts"))

REPO = os.path.abspath(".")
CH = os.path.join(REPO, "chapters")

files = sorted(f for f in os.listdir(CH) if f.endswith(".tex"))
texts = {}
for f in files:
    texts[f] = open(os.path.join(CH, f), "rb").read().decode("utf-8")

# review-r1.md MINOR-3: this block originally summed len(t) over DECODED text
# and labelled the result bytes.  len(str) counts CHARACTERS.  Both numbers are
# now printed, with the measured cause of the gap, so the label cannot mislead
# a reader again.  A CRLF pair is 2 bytes and 2 decoded characters, so line
# endings cannot open a gap; the gap is non-ASCII characters, each stored as
# 3 UTF-8 bytes but decoded as 1 character, so each opens a 2-byte gap.
_raw = {f: open(os.path.join(CH, f), "rb").read() for f in files}
_nbytes = sum(len(v) for v in _raw.values())
_nchars = sum(len(t) for t in texts.values())
_bad = [(f, i + 1, hex(ord(c)))
        for f, t in texts.items()
        for i, line in enumerate(t.split("\n"))
        for c in line if ord(c) > 127]
print("=" * 78)
print("CORPUS: %d chapters/*.tex files, %d bytes on disk, %d decoded characters"
      % (len(files), _nbytes, _nchars))
print("  gap %d bytes over %d non-ASCII characters (%d bytes each)"
      % (_nbytes - _nchars, len(_bad),
         (_nbytes - _nchars) // max(1, len(_bad))))
for f, ln, cp in _bad:
    print("    %s L%d %s" % (f, ln, cp))
print("=" * 78)

TERMS = ["Kohn", "Nirenberg", "kohn", "nirenberg",
         "standard symbol", "pointwise", "Moyal", "moyal",
         "Weyl", "weyl", "star product", "composition",
         "Kohn-Nirenberg", "anti-Weyl", "Weyl order", "Weyl-ordered"]
print("")
print("%-18s %6s  %s" % ("term", "hits", "files"))
for t in TERMS:
    hits = []
    for f in files:
        n = texts[f].count(t)
        if n:
            hits.append((f, n))
    tot = sum(n for _, n in hits)
    print("%-18s %6d  %s" % (t, tot, ", ".join("%s:%d" % h for h in hits) or "-"))

# ---- every line that names a composition or symbol convention
print("")
print("=" * 78)
print("EVERY LINE IN chapters/ NAMING A SYMBOL OR COMPOSITION CONVENTION")
print("=" * 78)
PAT = re.compile(r"(standard symbol|pointwise symbol|Moyal|Weyl|star product|"
                 r"Kohn|Nirenberg|composition rule|composition symbol)")
for f in files:
    lines = texts[f].split("\r\n")
    rows = [(i + 1, l) for i, l in enumerate(lines) if PAT.search(l)]
    if not rows:
        continue
    print("")
    print("--- %s (%d matching lines) ---" % (f, len(rows)))
    for n, l in rows:
        print("%5d|%s|" % (n, l))

# ---- the two defect sites and their neighbourhoods, verbatim
print("")
print("=" * 78)
print("THE TWO DEFECT SITES, VERBATIM, WITH THEIR IMMEDIATE NEIGHBOURS")
print("=" * 78)
A = texts["appH-microscopic-proofs.tex"].split("\r\n")
for lo, hi, tag in ((4455, 4478, "site 1 (appH L4466-4469)"),
                    (4636, 4656, "site 2 (appH L4642-4645)")):
    print("")
    print("--- %s ---" % tag)
    for n in range(lo, hi + 1):
        print("%5d|%s|" % (n, A[n - 1]))

# ---- the corpus's own star-product identities, verbatim
print("")
print("=" * 78)
print("THE CORPUS'S OWN STAR-PRODUCT IDENTITIES, VERBATIM")
print("=" * 78)
for n in (2305, 2306, 2307, 2308, 4603, 4604, 4605, 4606, 4607):
    print("%5d|%s|" % (n, A[n - 1]))
print("")
for n in (4211, 4212, 4213, 4214, 4215, 4216, 4217):
    print("%5d|%s|" % (n, A[n - 1]))
print("")
for n in (4556, 4557, 4558, 4559, 4560, 4561, 4562):
    print("%5d|%s|" % (n, A[n - 1]))

print("")
print("survey done.")