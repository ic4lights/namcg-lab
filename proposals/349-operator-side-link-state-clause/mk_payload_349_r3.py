# mk_payload_349_r3.py -- build payload_src_349_r3.tex from review-r2.md VERBATIM.
#
# Round 3 of proposal 349.  The ONLY manuscript change is review-r2.md MAJOR 1:
# carry the hypothesis M_1 != 0 at both locations inside statement S4.
#
# Discipline (proposal-r2.md §9: "a control must test the artefact, never a
# transcription of it"):  the OLD and NEW blocks are SLICED out of review-r2.md
# by their fence markers, never retyped, and the OLD block is asserted to occur
# exactly once inside payload_src_349_r2.tex before the replacement.  A
# transcription drift or a stale review file therefore fails HERE rather than
# reaching the manuscript.
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/mk_payload_349_r3.py
# It writes ONLY payload_src_349_r3.tex inside the proposal folder.
# It never writes chapters/ or bib/.

import hashlib
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

REVIEW = os.path.join(HERE, "review-r2.md")
SRC_R2 = os.path.join(HERE, "payload_src_349_r2.tex")
SRC_R3 = os.path.join(HERE, "payload_src_349_r3.tex")

REVIEW_SHA1_PREFIX = "6e003091"   # the prefix the dispatch records for review-r2.md
SRC_R2_SHA1 = "1578b8a6d30bd450ba3282d01826ad19cd082b03"

fail = []


def note(ok, msg):
    print("  [%s] %s" % ("OK" if ok else "FAIL", msg))
    if not ok:
        fail.append(msg)
    return bool(ok)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


# ------------------------------------------------------------------ 0. slices
print("== 0. slice the OLD and NEW blocks out of review-r2.md ==")
rev_b = open(REVIEW, "rb").read()
rev_sha = sha1(rev_b)
note(rev_sha.startswith(REVIEW_SHA1_PREFIX),
     "review-r2.md is the reviewed file: sha1 %s (dispatch records %s...), %d B"
     % (rev_sha, REVIEW_SHA1_PREFIX, len(rev_b)))
note(len(rev_b.splitlines()) == 245,
     "review-r2.md is %d lines (dispatch records 245)" % len(rev_b.splitlines()))
rev = rev_b.decode("utf-8")

i0 = rev.index("**MAJOR 1 \u2014 lines 78\u201390.** Replace")
tail = rev[i0:]
fences = [m.start() for m in re.finditer(r"^```$", tail, re.M)]
if not note(len(fences) >= 4,
            "found %d fence markers in the MAJOR-1 snippet section (need 4)"
            % len(fences)):
    sys.exit(1)

OLD = tail[fences[0] + 4:fences[1]].strip("\n")
NEW = tail[fences[2] + 4:fences[3]].strip("\n")
between = tail[fences[1] + 4:fences[2]].strip()
note(between == "with", "the two fenced blocks are separated by exactly 'with': %r"
     % between[:40])

old_lines, new_lines = OLD.split("\n"), NEW.split("\n")
note(len(old_lines) == 13, "OLD block is %d lines (expected 13)" % len(old_lines))
note(len(new_lines) == 13, "NEW block is %d lines (expected 13)" % len(new_lines))
note(all(l == l.rstrip() for l in new_lines), "no trailing whitespace in the NEW block")
note(all(l.isascii() for l in new_lines), "the NEW block is ASCII")
longest = max(len(l.encode("utf-8")) for l in new_lines)
note(longest <= 80, "longest NEW line is %d B (<= 80)" % longest)
print("  longest NEW line: %d B" % longest)
for i, l in enumerate(new_lines):
    if len(l.encode("utf-8")) >= 74:
        print("    line %2d (%2d B): %s" % (i + 1, len(l.encode("utf-8")), l))

# --- the two changes the review names, located mechanically -------------------
note(any("recorded above, on" in l for l in new_lines),
     "change 1: the opening clause ends 'recorded above, on'")
note(any("its members with \\(M_1\\ne0\\)" in l for l in new_lines),
     "change 1: 'its members with \\(M_1\\ne0\\)'")
note(any("is unbounded whenever \\(M_1\\ne0\\)" in l for l in new_lines),
     "change 2: 'is unbounded whenever \\(M_1\\ne0\\)'")
note(NEW.count("\\ne0") == 2, "the NEW block carries exactly two \\ne0")
note("\\neq" not in NEW, "the NEW block does NOT use \\neq0 (the dispatch's warning)")
note(OLD.count("\\ne0") == 0, "the OLD block carries no qualifier at all")

# --- nothing else moved -------------------------------------------------------
INS1 = ", on its members with \\(M_1\\ne0\\)"
o_flat = re.sub(r"\s+", " ", OLD).strip()
n_flat = re.sub(r"\s+", " ", NEW).strip()
n_minus = n_flat.replace(INS1, "", 1).replace(
    "is unbounded whenever \\(M_1\\ne0\\)", "is unbounded", 1)
note(n_minus == o_flat,
     "deleting the two inserted phrases from the NEW block reproduces the OLD block "
     "exactly (whitespace-normalized): no other word moved")
if n_minus != o_flat:
    print("    OLD    : %r" % o_flat)
    print("    NEW-   : %r" % n_minus)
    for i, (a, b) in enumerate(zip(o_flat.split(" "), n_minus.split(" "))):
        if a != b:
            print("    first word difference at %d: OLD %r vs NEW %r" % (i, a, b))
            break

# ------------------------------------------------------------------ 1. splice
print("\n== 1. replace the OLD block inside payload_src_349_r2.tex ==")
src2 = open(SRC_R2, "rb").read()
if not note(sha1(src2) == SRC_R2_SHA1,
            "round-2 source is the pinned bytes: %s %d B" % (sha1(src2)[:12], len(src2))):
    sys.exit(1)
old_b, new_b = OLD.encode("utf-8"), NEW.encode("utf-8")
c = src2.count(old_b)
if not note(c == 1, "the OLD block occurs %d time(s) in payload_src_349_r2.tex "
                    "(expected 1)" % c):
    sys.exit(1)
src3 = src2.replace(old_b, new_b, 1)
note(len(src3) == len(src2) - len(old_b) + len(new_b),
     "byte arithmetic: %d - %d + %d = %d"
     % (len(src2), len(old_b), len(new_b), len(src3)))
note(src3.count(b"\n") == src2.count(b"\n"),
     "line count unchanged: %d LF" % src3.count(b"\n"))

# everything outside the S4 block is byte-identical
head2, _, tail2 = src2.partition(old_b)
head3, _, tail3 = src3.partition(new_b)
note(head3 == head2 and tail3 == tail2,
     "everything outside the S4 block is BYTE-IDENTICAL to round 2 "
     "(%d B head + %d B tail = %d of %d B)"
     % (len(head3), len(tail3), len(head3) + len(tail3), len(src2)))

# ------------------------------------------------------------------ 2. hygiene
print("\n== 2. source hygiene on the round-3 source ==")
note(not src3.startswith(b"\xef\xbb\xbf"), "no BOM")
note(b"\r" not in src3, "LF-only before to_crlf_payload")
note(not any(cc < 9 or (13 < cc < 32) for cc in src3), "no control byte")
note(not any(l.endswith((b" ", b"\t")) for l in src3.split(b"\n")), "no trailing whitespace")
note(b"\n\n\n" not in src3, "no double blank line")
note(all(cc < 128 for cc in src3), "ASCII")
note(src3.startswith(b"\\paragraph{"), "starts with \\paragraph{")
note(src3.rstrip(b"\n").endswith(b"PROGRAMME CONDITIONAL."),
     "ends with the scoped status sentence (Problem A labels untouched)")
note(not re.search(rb"\\\([^)]*\n[^)]*?\\\)", src3), "no inline math split across lines")
note(src3.count(b"\\label{") == 0, "no \\label")
note(src3.count(b"\\cite{") == 0, "no \\cite")
refs = sorted(set(re.findall(rb"\\(?:ref|eqref|autoref)\{([^}]*)\}", src3)))
note([r.decode() for r in refs] == ["ass:dictionary", "def:rhoD"],
     "the only \\ref targets are %r" % [r.decode() for r in refs])

# rule 7: no measured number enters the payload.  The two insertions each add one
# \(M_1\ne0\), i.e. exactly two structural digit runs ("1" and "0"); the
# review-r2.md digit scan records 83 runs for round 2, so round 3 must carry 87
# and the multiset difference must be exactly {0:2, 1:2} -- nothing measured.
d3 = re.findall(rb"\d+", src3)
d2 = re.findall(rb"\d+", src2)
note(set(d3) <= {b"0", b"1", b"2", b"3"},
     "rule 7: the only digit runs are %r (all structural)"
     % sorted({d.decode() for d in d3}))
note(len(d2) == 83, "round 2 carries %d digit runs (review-r2.md records 83)" % len(d2))
diff = Counter(d3) - Counter(d2)
note(len(d3) == len(d2) + 4 and dict(diff) == {b"0": 2, b"1": 2},
     "round 3 carries %d digit runs: exactly the +4 structural digits of the two "
     "inserted M_1\\ne0 (delta %r); no measured number added"
     % (len(d3), {k.decode(): v for k, v in diff.items()}))
note(src3.count(b"\\[") == src2.count(b"\\["),
     "display count unchanged (%d)" % src3.count(b"\\["))

open(SRC_R3, "wb").write(src3)
print("\nwrote %s" % os.path.basename(SRC_R3))
print("  SRC_r3  %s  %d B  %d LF" % (sha1(src3), len(src3), src3.count(b"\n")))
print("  SRC_r2  %s  %d B  %d LF" % (sha1(src2), len(src2), src2.count(b"\n")))
print("  delta   %+d B" % (len(src3) - len(src2)))

print("\n%s  (%d failure(s))" % ("MK PASS" if not fail else "MK FAIL", len(fail)))
sys.exit(1 if fail else 0)