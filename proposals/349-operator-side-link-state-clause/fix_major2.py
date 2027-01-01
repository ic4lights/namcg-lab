# fix_major2.py -- proposal 349 ROUND 2, MAJOR-2 fidelity repair.
#
# WHY THIS SCRIPT EXISTS
# ----------------------
# The round-2 draft payload rendered review-r1.md's MAJOR-2 correction as
#
#     "The five measured ratios ... witness the y-dependence of the coefficients
#      and carry NEITHER DIRECTION of the unboundedness inference: five points
#      are not a recorded limit, ..."
#
# That phrasing is ambiguous at exactly the location MAJOR 2 flagged.  The
# review's own finding says, verbatim: "Read literally this is false: unbounded
# ratio growth *does* entail unboundedness".  So the direction
# "ratio growth => unboundedness" is VALID in general -- the payload derives it
# two paragraphs earlier at the concentration step -- and a sentence whose
# subject is "the unboundedness inference" can be read as denying it.  The
# intended subject is the five MEASURED POINTS, which are finite data and not a
# recorded limit.  The gatekeeper's recommended wording names that subject
# correctly ("...witness the y-dependence without witnessing unboundedness"),
# so round 2 adopts it and keeps the one additive clause ("five points are not
# a recorded limit"), which is true and which the recommendation did not carry.
#
# The ambiguous phrasing is not merely deleted: it is added to the BAN list with
# its own injected positive control, so a regression to the draft wording fails
# the generator (item-117 lesson: a guard without a control that fires is not a
# guard).
#
# WHAT IT EDITS, AND IN WHAT ORDER
# --------------------------------
#  0. back up payload_src_349_r2.tex -> .v1.bak and
#     make_payload_349_r2.py -> .v3.bak, printing BOTH hashes (MINOR 10
#     discipline; the .v3 suffix continues the generator's existing v1/v2
#     backup series).
#  1. recover the old INS and the old POST pins from the artefacts already on
#     disk, and prove the LIVE chapters/appH-microscopic-proofs.tex still has
#     the pinned PRE bytes.  Nothing in chapters/ is written.
#  2. edit the payload source: the four-line span, LF only, line-count neutral.
#  3. recompute the generator's SRC pin and POST pin from the edited source and
#     the live PRE, using the payload kit's own to_crlf_payload and
#     splice_before, with ANCHOR read back OUT of the installed generator
#     (artifact, never a transcription -- the defect class that
#     patch_349_r2_neg.py was written to repair).
#  4. assert the three POST LINE pins are unchanged (4596 / 4492 / 4595): the
#     edit is line-count neutral, so if any of them moved, the edit was not
#     what it claimed to be and this script aborts.
#  5. edit the generator: the REQ guard rename, the BAN entry, the _LIT_BAN
#     injection literal, and the explanatory comment.
#  6. re-read both files FROM DISK and assert the new bytes are present, that
#     the old bytes are gone, and that the generator still compiles.
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/fix_major2.py
# It writes ONLY inside the proposal folder.  It never writes chapters/ or bib/.

import hashlib
import os
import py_compile
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

PAY = os.path.join(HERE, "payload_src_349_r2.tex")
GEN = os.path.join(HERE, "make_payload_349_r2.py")
PRE_PATH = os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex")
OLD_POST = os.path.join(HERE, "appH-spliced-349-r2.tex")

PRE_SHA1 = "dcab5d3544d8f5c7686ae089a3576b635382bc44"
PRE_LEN = 1874194
PRE_CRLF = 11808
OLD_SRC_SHA1 = "96f9c49fd9ff186415888394fea9f9413625b3cb"
OLD_INS_SHA1 = "66e5f49b19a6797fdd57da5b437ba4e78b34178b"
OLD_INS_LEN = 6065
OLD_POST_SHA1 = "98a56ebff53f725256c0e432ec1e38a50e02619d"
OLD_POST_LEN = 1880259
ANCHOR_OFF = 594713
POST_ANCHOR_LINE = 4596
POST_PAYLOAD_FIRST = 4492
POST_PAYLOAD_LAST = 4595

fail = []


def note(ok, msg):
    print("  [%s] %s" % ("OK" if ok else "FAIL", msg))
    if not ok:
        fail.append(msg)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def rep(txt, old, new, tag, n=1):
    c = txt.count(old)
    assert c == n, "%s: %d occurrence(s) of the anchor, expected %d" % (tag, c, n)
    return txt.replace(old, new, n)


# ------------------------------------------------------------------ 0. backups
print("== 0. backups (both hashes recorded) ==")
for path, bak in ((PAY, PAY + ".v1.bak"), (GEN, GEN + ".v3.bak")):
    assert os.path.exists(path), "missing " + path
    old = open(path, "rb").read()
    if os.path.exists(bak):
        back = open(bak, "rb").read()
        assert back == old, \
            "a DIFFERENT backup already exists: %s (%s) vs %s (%s)" \
            % (bak, sha1(back), path, sha1(old))
        print("  BACKUP ALREADY PRESENT, identical to the current bytes: %s %7d B %s"
              % (os.path.basename(bak), len(back), sha1(back)))
    else:
        open(bak, "wb").write(old)
        back = open(bak, "rb").read()
        assert back == old, "backup bytes differ from source"
        print("  BACKUP %-32s %7d B  %s   (from %s)"
              % (os.path.basename(bak), len(old), sha1(old), os.path.basename(path)))

oldsrc = open(PAY, "rb").read()
oldgen_b = open(GEN, "rb").read()
note(sha1(oldsrc) == OLD_SRC_SHA1,
     "payload source is the pinned round-2 draft (%s, %d B)" % (OLD_SRC_SHA1, len(oldsrc)))
note(sha1(oldgen_b) == "c612866f16dee4d263239aed0a0aa37ba785cdd0",
     "generator is the pinned round-2 version (c612866f16de..., %d B)" % len(oldgen_b))

# ------------------------------------------------- 1. recover old INS and PRE
print("\n== 1. recover the old pins; prove the LIVE appH is the pinned PRE ==")
oldins = pk.to_crlf_payload(oldsrc)
note(sha1(oldins) == OLD_INS_SHA1 and len(oldins) == OLD_INS_LEN,
     "old INS reproduced from the old source: %s %d B %d CRLF"
     % (OLD_INS_SHA1, len(oldins), oldins.count(b"\r\n")))

oldpost = open(OLD_POST, "rb").read()
note(sha1(oldpost) == OLD_POST_SHA1 and len(oldpost) == OLD_POST_LEN,
     "old POST artefact on disk: %s %d B" % (OLD_POST_SHA1, len(oldpost)))

live = open(PRE_PATH, "rb").read()
note(sha1(live) == PRE_SHA1 and len(live) == PRE_LEN
     and live.count(b"\r\n") == PRE_CRLF,
     "LIVE chapters/appH-microscopic-proofs.tex is the pinned PRE: %s %d B %d CRLF"
     % (PRE_SHA1, len(live), live.count(b"\r\n")))

# independent check: deleting the old INS from the old POST must return the PRE
rec = oldpost[:ANCHOR_OFF] + oldpost[ANCHOR_OFF + OLD_INS_LEN:]
note(rec == live, "old POST minus old INS == LIVE PRE (slice-recomputed, %d B)" % len(rec))

# read ANCHOR back OUT of the installed generator -- never a transcription
g = oldgen_b.decode("utf-8")
j0 = g.index("ANCHOR = (")
j1 = g.index("\nANCHOR_OFF", j0)
ns = {}
exec(g[j0:j1], ns)
ANCHOR = ns["ANCHOR"]
note(live.count(ANCHOR) == 1 and live.index(ANCHOR) == ANCHOR_OFF,
     "ANCHOR read back from the generator: %d B, offset %d, count 1"
     % (len(ANCHOR), live.index(ANCHOR)))
note(oldpost == live[:ANCHOR_OFF] + oldins + ANCHOR + live[ANCHOR_OFF + len(ANCHOR):],
     "old POST == PRE[:off] + oldINS + ANCHOR + PRE[off+len(ANCHOR):] (splice arithmetic;"
     " splice_before CONSUMES the anchor and re-emits it once)")

# ---------------------------------------------------------------- 2. payload
print("\n== 2. payload edit (line-count neutral, LF only) ==")
OLD_SPAN = (b"coefficients and carry neither direction of the unboundedness inference: five\n"
            b"points are not a recorded limit, and on the affine subclass the ratio is\n"
            b"constant while \\(P_1\\) is unbounded. The unboundedness itself is supplied by\n"
            b"the concentration step above.\n")
NEW_SPAN = (b"coefficients without witnessing unboundedness: five points are not a\n"
            b"recorded limit, and on the affine subclass the ratio is constant while\n"
            b"\\(P_1\\) is unbounded. The unboundedness itself is supplied by the\n"
            b"concentration step above.\n")
note(oldsrc.count(OLD_SPAN) == 1, "the draft four-line span occurs exactly once")
note(oldsrc.count(b"\r") == 0, "payload source is LF-only before the edit")
note(OLD_SPAN.count(b"\n") == NEW_SPAN.count(b"\n") == 4,
     "both spans are 4 lines, so the payload line count cannot move")
note(OLD_SPAN.count(b"\\") == NEW_SPAN.count(b"\\"),
     "backslash count preserved across the edit (%d == %d)"
     % (OLD_SPAN.count(b"\\"), NEW_SPAN.count(b"\\")))

newsrc = oldsrc.replace(OLD_SPAN, NEW_SPAN, 1)
note(newsrc.count(NEW_SPAN) == 1 and newsrc.count(OLD_SPAN) == 0,
     "after the edit the new span occurs once and the draft span is gone")
note(b"\r" not in newsrc, "payload source still LF-only after the edit")
try:
    newsrc.decode("ascii")
    ascii_ok = True
except UnicodeDecodeError:
    ascii_ok = False
note(ascii_ok, "payload source is still ASCII")
_lines = newsrc.split(b"\n")
note(not any(l != l.rstrip() for l in _lines), "no trailing whitespace on any line")
note(max(len(l) for l in NEW_SPAN.split(b"\n")) <= 72,
     "longest NEW source line %d B <= 72 (right-margin discipline at the source level)"
     % max(len(l) for l in NEW_SPAN.split(b"\n")))
note(newsrc.count(b"\n") == oldsrc.count(b"\n"),
     "line count unchanged: %d LF" % newsrc.count(b"\n"))
open(PAY, "wb").write(newsrc)
disk = open(PAY, "rb").read()
note(disk == newsrc, "payload re-read from disk equals the edited bytes")
note(sha1(disk) != OLD_SRC_SHA1, "payload sha1 moved: %s -> %s"
     % (OLD_SRC_SHA1, sha1(disk)))
print("  NEW SRC %s  %d B  %d LF" % (sha1(disk), len(disk), disk.count(b"\n")))

# ------------------------------------------------- 3. recompute the generator
print("\n== 3. recompute the generator's SRC and POST pins ==")
newins = pk.to_crlf_payload(disk)
newpost = pk.splice_before(live, ANCHOR, newins)
note(len(newpost) == len(live) + len(newins),
     "POST arithmetic: %d + %d = %d" % (len(live), len(newins), len(newpost)))
note(newpost.count(newins) == 1 and newpost.count(ANCHOR) == 1,
     "POST contains the new INS once and the anchor once")

SRC_SHA1, SRC_LEN, SRC_LF = sha1(disk), len(disk), disk.count(b"\n")
POST_SHA1, POST_LEN = sha1(newpost), len(newpost)
POST_CRLF = newpost.count(b"\r\n")
pfirst = pk.line_of(newpost, newpost.index(newins))
plast = pfirst + newins.count(b"\n") - 1
panchor = pk.line_of(newpost, newpost.index(ANCHOR))
note((pfirst, plast, panchor) == (POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST, POST_ANCHOR_LINE),
     "POST LINE pins unchanged: payload %d-%d, anchor %d (edit was line-neutral)"
     % (pfirst, plast, panchor))
note(POST_CRLF == 11912, "POST CRLF count unchanged: %d" % POST_CRLF)

gen = g
gen = rep(gen, 'SRC_SHA1 = "%s"' % OLD_SRC_SHA1, 'SRC_SHA1 = "%s"' % SRC_SHA1, "SRC_SHA1")
gen = rep(gen, "SRC_LEN = 5959", "SRC_LEN = %d" % SRC_LEN, "SRC_LEN")
gen = rep(gen, "SRC_LF = 102", "SRC_LF = %d" % SRC_LF, "SRC_LF")
gen = rep(gen, 'INS_SHA1 = "%s"' % OLD_INS_SHA1, 'INS_SHA1 = "%s"' % sha1(newins),
          "INS_SHA1")
gen = rep(gen, "INS_LEN = %d" % OLD_INS_LEN, "INS_LEN = %d" % len(newins), "INS_LEN")
note(newins.count(b"\r\n") == 104,
     "INS CRLF count unchanged: %d (line-count neutral edit)"
     % newins.count(b"\r\n"))
gen = rep(gen, 'POST_SHA1 = "%s"' % OLD_POST_SHA1, 'POST_SHA1 = "%s"' % POST_SHA1,
          "POST_SHA1")
gen = rep(gen, "POST_LEN = %d" % OLD_POST_LEN, "POST_LEN = %d" % POST_LEN, "POST_LEN")
gen = rep(gen, "POST_CRLF = 11912", "POST_CRLF = %d" % POST_CRLF, "POST_CRLF")
note(gen != g, "the eight pin lines were rewritten (SRC x3, INS x2, POST x3)")
print("  NEW SRC %s %d B %d LF | NEW INS %s %d B %d CRLF | NEW POST %s %d B %d CRLF"
      % (SRC_SHA1, SRC_LEN, SRC_LF, sha1(newins), len(newins), newins.count(b"\r\n"),
         POST_SHA1, POST_LEN, POST_CRLF))

# ------------------------------------------------------------- 4. guard edits
print("\n== 4. guard edits: REQ rename, BAN entry, injection literal, comment ==")
OLD_CMT = ("    # MAJOR 2: WHICH ratio growth is meant, and both directions named.\n")
NEW_CMT = (
    "    # MAJOR 2: WHICH ratio growth is meant, and what the five measured\n"
    "    # points do and do not witness.  The round-2 draft said \"carry neither\n"
    "    # direction of the unboundedness inference\", which is ambiguous at\n"
    "    # exactly the location MAJOR 2 flagged: review-r1.md records that\n"
    "    # unbounded ratio growth DOES entail unboundedness, and the payload\n"
    "    # derives that direction two paragraphs earlier at the concentration\n"
    "    # step.  The subject must therefore be the five POINTS, not the\n"
    "    # inference.  Round 2 adopts the gatekeeper's recommended wording and\n"
    "    # keeps the one additive clause the recommendation did not carry; the\n"
    "    # draft phrasing is BANned below so it cannot return.\n")
gen = rep(gen, OLD_CMT, NEW_CMT, "MAJOR-2 comment")

OLD_REQ = ('    ("s4:both-directions", b"carry neither direction of the unboundedness inference"),\n')
NEW_REQ = ('    ("s4:not-witnessing-unboundedness",\n'
           '     b"coefficients without witnessing unboundedness"),\n')
gen = rep(gen, OLD_REQ, NEW_REQ, "s4 REQ guard rename")

OLD_BAN = ('    ("ban:diagnostic-mislabel", rb"diagnostic rather than an"),\n')
NEW_BAN = OLD_BAN + ('    # the round-2 DRAFT phrasing, not a round-1 phrase: see the\n'
                     '    # MAJOR-2 comment above the REQ list.\n'
                     '    ("ban:both-directions-ambiguous",\n'
                     '     rb"carry neither direction of the unboundedness inference"),\n')
gen = rep(gen, OLD_BAN, NEW_BAN, "BAN entry")

OLD_LIT = ('    rb"diagnostic rather than an": b"diagnostic rather than an",\n')
NEW_LIT = OLD_LIT + ('    rb"carry neither direction of the unboundedness inference":\n'
                     '        b"carry neither direction of the unboundedness inference",\n')
gen = rep(gen, OLD_LIT, NEW_LIT, "_LIT_BAN entry")

# the draft phrase must now be ABSENT from the payload and PRESENT as a BAN
note(newsrc.count(b"carry neither direction") == 0,
     "the ambiguous draft phrase is absent from the edited payload")
note(gen.count("ban:both-directions-ambiguous") == 1,
     "the new BAN guard is installed exactly once")
note(gen.count("s4:both-directions") == 0,
     "the old REQ guard name is gone")
note(gen.count("s4:not-witnessing-unboundedness") == 1,
     "the new REQ guard is installed exactly once")
note(gen.count("carry neither direction of the unboundedness inference") >= 2,
     "the banned phrase appears in the BAN regex and in its injection literal")

open(GEN, "wb").write(gen.encode("utf-8"))
gdisk = open(GEN, "rb").read()
note(gdisk == gen.encode("utf-8"), "generator re-read from disk equals the edited bytes")
note(gdisk != oldgen_b, "generator sha1 moved: c612866f16de... -> %s" % sha1(gdisk))
py_compile.compile(GEN, cfile=os.path.join(HERE, "_fixmajor2.pyc"), doraise=True)
note(True, "edited generator compiles")
os.remove(os.path.join(HERE, "_fixmajor2.pyc"))

# ------------------------------------------------------- 5. cross-checks
print("\n== 5. cross-checks ==")
note(pk.sha1(live) == PRE_SHA1, "LIVE appH STILL untouched after every write (%s)" % PRE_SHA1)
note(not os.path.exists(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex.v1.bak")),
     "no backup was written into chapters/")
# the new INS must not reintroduce an adjacent doubling >= 8 bytes
def adjacent_dup(p, lmin=8, lmax=512):
    n = len(p)
    for i in range(n - 2 * lmin + 1):
        ci = p[i]
        dmax = min(lmax, (n - i) // 2)
        for d in range(lmin, dmax + 1):
            if p[i + d] == ci and p[i:i + d] == p[i + d:i + 2 * d]:
                return (i, d)
    return None


note(adjacent_dup(newins) is None,
     "new INS carries no adjacent doubled substring of 8..512 bytes")
note(re.search(rb"carry neither direction", newins) is None,
     "new INS does not contain the banned phrase")

print("\n%d failure(s)" % len(fail))
for m in fail:
    print("  FAIL: " + m)
print("FIX %s" % ("PASS" if not fail else "FAIL"))
sys.exit(1 if fail else 0)