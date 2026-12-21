# -*- coding: utf-8 -*-
"""
r4_verify.py -- INDEPENDENT post-edit verification for round 4 of item 245.

Deliberately shares no code with r4_record_edit.py: it re-locates every object
by its own search and re-derives every figure from the bytes on disk.

Checks
  1. payload_r3.tex pins: sha1 e9c291b8..., 1,710 B, 24 lines, CR count 0,
     no trailing LF, no BOM, decodes as UTF-8.
  2. the fenced payload block inside proposal-r3.md is byte-identical to
     payload_r3.tex; its fence markers are located independently by line.
  3. the two round-4 record regions in proposal-r3.md match, character for
     character, the gatekeeper's "## Corrected snippet" blocks in review-r3.md,
     and the gatekeeper's intentional review-r2.md reference is preserved.
  4. the superseded figures 1,760 and 1,391,256 occur nowhere in
     proposal-r3.md; the corrected figures occur with the measured counts.
  5. nothing outside the two edited regions moved: the round-3 text of both
     regions is recovered from _r3_part3.md (the assembly source), substituted
     back into the edited file, and the result must hash to the recorded
     round-3 sha1 90913085592882fdb2bdd404ac83fa74318b0d56 / 58,106 B.
     assemble245_r3.py is NOT run: it would overwrite the round-4 corrections.

Usage: python -I -X utf8 r4_verify.py
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.join(HERE, "proposal-r3.md")
REVIEW = os.path.join(HERE, "review-r3.md")
PAYLOAD = os.path.join(HERE, "payload_r3.tex")
PART3 = os.path.join(HERE, "_r3_part3.md")

R3_SHA1 = "90913085592882fdb2bdd404ac83fa74318b0d56"   # proposal-r3.md before round 4
R3_BYTES = 58106
PAYLOAD_SHA1 = "e9c291b83adff55d90a2d7d4ea2b26944117719a"
PAYLOAD_BYTES = 1710
PAYLOAD_LINES = 24
POST_SHA1 = "160d9fbb9f18f592a39de3f4d9dd7f572bae869e"

nfail = 0


def check(cond, msg):
    global nfail
    print(("ok   : " if cond else "FAIL : ") + msg)
    if not cond:
        nfail += 1
    return cond


def die(msg):
    print("ABORT: " + msg)
    sys.exit(2)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


# ---- 1. payload pins -------------------------------------------------------
disk = open(PAYLOAD, "rb").read()
print("== payload_r3.tex ==")
check(sha1(disk) == PAYLOAD_SHA1, "sha1 %s (pin %s)" % (sha1(disk), PAYLOAD_SHA1))
check(len(disk) == PAYLOAD_BYTES, "%d B (pin %d B)" % (len(disk), PAYLOAD_BYTES))
check(disk.count(b"\n") + 1 == PAYLOAD_LINES,
      "%d lines (pin %d)" % (disk.count(b"\n") + 1, PAYLOAD_LINES))
check(disk.count(b"\r") == 0, "CR count %d (pin 0)" % disk.count(b"\r"))
check(not disk.endswith(b"\n"), "no trailing LF")
check(not disk.endswith(b"\n\n"), "not double-newline terminated")
check(not disk.startswith(b"\xef\xbb\xbf"), "no BOM")
disk.decode("utf-8")
print("ok   : decodes as UTF-8")

# ---- 2. fenced block inside the record -------------------------------------
prop = open(PROP, "rb").read()
pt = prop.decode("utf-8")
lines = pt.split("\n")
open_idx = [i for i, l in enumerate(lines) if l == "```latex"]
print("\n== fenced payload block in proposal-r3.md ==")
check(len(open_idx) == 1, "exactly one ```latex fence line (got %d) at file line %s"
      % (len(open_idx), [i + 1 for i in open_idx]))
fi = open_idx[0]
cj = next(i for i in range(fi + 1, len(lines)) if lines[i] == "```")
print("ok   : fence markers at file lines %d and %d (block = lines %d-%d)"
      % (fi + 1, cj + 1, fi + 2, cj))
block = ("\n".join(lines[fi + 1:cj])).encode("utf-8")
check(sha1(block) == PAYLOAD_SHA1, "block sha1 %s (pin %s)" % (sha1(block), PAYLOAD_SHA1))
check(len(block) == PAYLOAD_BYTES, "block %d B (pin %d B)" % (len(block), PAYLOAD_BYTES))
check(block.count(b"\n") + 1 == PAYLOAD_LINES, "block %d lines (pin %d)"
      % (block.count(b"\n") + 1, PAYLOAD_LINES))
check(b"\r" not in block, "block CR count %d (pin 0)" % block.count(b"\r"))
check(not block.endswith(b"\n"), "block has no trailing LF")
check(block == disk, "block byte-identical to payload_r3.tex")

# ---- 3. the two edited regions vs review-r3.md -----------------------------
rev = open(REVIEW, "rb").read().decode("utf-8")
if "## Corrected snippet" not in rev:
    die("review-r3.md has no '## Corrected snippet' section")
sec = rev[rev.index("## Corrected snippet"):]


def blocks_of(text):
    out, i = [], 0
    while True:
        a = text.find("```\n", i)
        if a < 0:
            return out
        b = text.find("\n```", a + 4)
        if b < 0:
            die("unterminated fence in review-r3.md")
        out.append(text[a + 4:b])
        i = b + 4


rb = blocks_of(sec)
check(len(rb) == 2, "review-r3.md corrected snippet yields 2 blocks (got %d)" % len(rb))
edit1, edit2 = rb[0].split("\n"), rb[1].split("\n")

m1s = "Under that join, with the payload converted by"
m1e = "and that no line lost its CR."
i1 = pt.index(m1s)
e1 = pt.index(m1e) + len(m1e)
got1 = pt[pt.rfind("\n", 0, i1) + 1:e1].split("\n")
check(got1 == edit1, "Edit-1 region is character-for-character the gatekeeper's block "
                     "(%d lines, match=%s)" % (len(got1), got1 == edit1))

m2s = "Recorded here so the integrator's POST arithmetic uses 22 for the byte delta"
m2e = "does not exist in the payload."
i2 = pt.index(m2s)
e2 = pt.index(m2e, i2) + len(m2e)
got2 = pt[pt.rfind("\n", 0, i2) + 1:e2].split("\n")
check(got2 == edit2, "Edit-2 region is character-for-character the gatekeeper's block "
                     "(%d lines, match=%s)" % (len(got2), got2 == edit2))
check("review-r2.md" in pt[i1:e1], "Edit-1 keeps the gatekeeper's review-r2.md MODEL reference")

# ---- 4. figures -------------------------------------------------------------
print("\n== figures ==")
for bad in ("1,760", "1,391,256"):
    check(pt.count(bad) == 0, "superseded figure %r count in proposal-r3.md = %d (pin 0)"
          % (bad, pt.count(bad)))
# expected counts MEASURED on the edited file (2026-12-21): the corrected
# figures enter only through the two gatekeeper blocks checked in section 3.
for good, want in (("1,737", 4), ("1,391,233", 2), ("7,162", 1), (POST_SHA1, 1)):
    check(pt.count(good) == want, "figure %r count = %d (expected %d)"
          % (good, pt.count(good), want))

# ---- 5. nothing else moved --------------------------------------------------
print("\n== rest of the record ==")
p3 = open(PART3, "rb").read().decode("utf-8")


def region3(text, start_marker, end_marker, pre_marker, from_line_start):
    """Recover a round-3 region ending at end_marker + NL.

    from_line_start=True  -> the region starts at the beginning of the line that
                             carries pre_marker (Edit 1: the 2-space indent is part
                             of the round-3 region, exactly as r4_record_edit.py
                             sliced it).
    from_line_start=False -> the region starts AT pre_marker, mid-line (Edit 2: the
                             round-3 region begins right after "byte delta is +22. ",
                             which round 4 leaves untouched).
    """
    i = text.index(start_marker)
    j = text.index(end_marker, i) + len(end_marker)
    k = text.rfind(pre_marker, 0, i)
    if not (k >= 0 and text[k:i] == pre_marker + " "):
        die("region prefix mismatch: %r" % text[k:i])
    if text[j:j + 1] != "\n":
        die("region not line-terminated")
    if from_line_start:
        k = text.rfind("\n", 0, k) + 1
    return text[k:j + 1]


old1 = region3(p3, "Under that join the arithmetic is:",
               "and that no line lost its CR.", "payload's last line and the anchor.", True)
old2 = region3(p3, "Recorded here so the integrator's POST arithmetic uses 22 and",
               "does not exist in\nthe payload.", "The phrase alone is 21.", False)
check("1,760" in old1 and "1,391,256" in old1,
      "recovered round-3 Edit-1 region carries both superseded figures")
check("1,760" in old2, "recovered round-3 Edit-2 region carries the superseded figure")

# Edit 1's round-4 region includes the preserved prefix line, because the
# round-3 region old1 (717 B) starts at that line's beginning.
k1p = pt.rfind("payload's last line and the anchor.", 0, i1)
if not pt[k1p:i1].startswith("payload's last line and the anchor.\n"):
    die("Edit-1 in-file prefix mismatch: %r" % pt[k1p:i1])
new1 = pt[pt.rfind("\n", 0, k1p) + 1:e1] + "\n"
k2p = pt.rfind("The phrase alone is 21.", 0, i2)
if pt[k2p:i2] != "The phrase alone is 21.\n":
    die("Edit-2 in-file prefix mismatch: %r" % pt[k2p:i2])
new2 = pt[k2p:e2] + "\n"
check(pt.count(new1) == 1 and pt.count(new2) == 1, "both edited regions occur exactly once")
restored = pt.replace(new1, old1, 1).replace(new2, old2, 1)
rb_bytes = restored.encode("utf-8")
check(sha1(rb_bytes) == R3_SHA1,
      "restoring the two round-3 regions (recovered from _r3_part3.md) reproduces the "
      "round-3 file exactly (sha1 %s)" % sha1(rb_bytes))
check(len(rb_bytes) == R3_BYTES, "restored length %d B (round-3 pin %d B)"
      % (len(rb_bytes), R3_BYTES))

print("\nproposal-r3.md now: sha1 %s  %d B  %d lines  CR %d"
      % (sha1(prop), len(prop), prop.count(b"\n"), prop.count(b"\r")))
print("\n%s  (%d failed check%s)"
      % ("ALL CHECKS PASSED" if nfail == 0 else "CHECKS FAILED", nfail,
         "" if nfail == 1 else "s"))
sys.exit(0 if nfail == 0 else 1)