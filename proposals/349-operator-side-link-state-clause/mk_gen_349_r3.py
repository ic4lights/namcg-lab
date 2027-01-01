# mk_gen_349_r3.py -- derive make_payload_349_r3.py from make_payload_349_r2.py by
# ASSERTED replacements, so that no guard, control or pin is silently dropped in
# the round-3 port.  Every replacement states how many occurrences it must find.
#
# What changes:
#   (a) the header comment (round 2 -> round 3), including the run-command line
#       and the section-8 description;
#   (b) the SRC / INS / POST pins and the source and output file names;
#   (c) two new REQ guards, one per carried hypothesis, so the qualifier cannot
#       be silently dropped from the payload;
#   (d) two new NEG guards, so the round-2 UNQUALIFIED wording cannot return;
#   (e) the previous-round regression list AND its comment lines AND its printed
#       labels: round-1 artefacts -> round-2 artefacts.
#
# The remaining "round-1 wording" mentions inside the NEG table's own comments are
# DELIBERATELY kept: they describe why those guards exist (phrases present in
# round 1 that a review finding banned), which is still true in round 3.
#
# What does NOT change: the kit selftest, the source-hygiene group and its ten
# injected controls, the PRE pin, the anchor pin and its controls, the escape
# survival group, the kit-guard group, the REQ deletion-control machinery, the
# duplication guard and its varying-span controls, the splice block and its
# controls, and the LIVE-appH assertion.
#
# The two new NEG regexes are deliberately BACKSLASH-FREE (a literal dot is
# written [.] rather than \.), because the round-2 lesson recorded in
# patch_349_r2_neg.py is that a mis-escaped regex in a NEG table installs a DEAD
# guard while its control still passes.  Each new regex is additionally tested
# below against BOTH the round-2 and the round-3 payload: it must MATCH the
# round-2 wording, MISS the round-3 wording, and FIRE on its own injection
# literal.  That is the teeth test, run before anything is written.
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/mk_gen_349_r3.py

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

GEN2 = os.path.join(HERE, "make_payload_349_r2.py")
GEN3 = os.path.join(HERE, "make_payload_349_r3.py")

fail = []


def note(ok, msg):
    print("  [%s] %s" % ("OK" if ok else "FAIL", msg))
    if not ok:
        fail.append(msg)
    return bool(ok)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def _norm(b):
    return re.sub(rb"\s+", b" ", b)


# ------------------------------------------------------------------ compute pins
src2 = open(os.path.join(HERE, "payload_src_349_r2.tex"), "rb").read()
src3 = open(os.path.join(HERE, "payload_src_349_r3.tex"), "rb").read()
pre = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
ins2, ins3 = pk.to_crlf_payload(src2), pk.to_crlf_payload(src3)
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
post2 = pk.splice_before(pre, ANCHOR, ins2)
post3 = pk.splice_before(pre, ANCHOR, ins3)

SRC_SHA1, SRC_LEN, SRC_LF = pk.sha1(src3), len(src3), src3.count(b"\n")
INS_SHA1, INS_LEN, INS_CRLF = pk.sha1(ins3), len(ins3), ins3.count(b"\r\n")
POST_SHA1, POST_LEN = pk.sha1(post3), len(post3)
POST_CRLF = post3.count(b"\r\n")
POST_PAYLOAD_FIRST = pk.line_of(post3, post3.index(ins3))
POST_PAYLOAD_LAST = POST_PAYLOAD_FIRST + ins3.count(b"\n") - 1
POST_ANCHOR_LINE = pk.line_of(post3, post3.index(ANCHOR))

print("== round-3 pins (computed, not transcribed) ==")
print("  SRC   %s  %d B  %d LF" % (SRC_SHA1, SRC_LEN, SRC_LF))
print("  INS   %s  %d B  %d CRLF" % (INS_SHA1, INS_LEN, INS_CRLF))
print("  POST  %s  %d B  %d CRLF" % (POST_SHA1, POST_LEN, POST_CRLF))
print("  payload at POST lines %d-%d, anchor at POST line %d"
      % (POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST, POST_ANCHOR_LINE))
note(len(post3) == len(pre) + len(ins3), "POST arithmetic closes")
note(pk.sha1(post2) == "a554e2d283fdae93faeba04b584f90852510503b",
     "the round-2 splice recomputes to the round-2 POST pin (the port is faithful)")

# ------------------------------------------------------------------ teeth test
NEW_NEG = [
    ("neg:s4-separates-unqualified",
     rb"conclusions recorded above[.] There",
     b"conclusions recorded above. There"),
    ("neg:s4-ratio-unbounded-unqualified",
     rb"is unbounded[.] The unboundedness",
     b"is unbounded. The unboundedness"),
]
print("\n== teeth test on the two new NEG regexes (before writing anything) ==")
v2, v3 = _norm(ins2), _norm(ins3)
for name, rx, lit in NEW_NEG:
    m2 = re.search(rx, v2, re.IGNORECASE)
    m3 = re.search(rx, v3, re.IGNORECASE)
    note(m2 is not None, "%s MATCHES the round-2 payload (teeth on the regression)"
         % name)
    note(m3 is None, "%s MISSES the round-3 payload (round-3 wording is clean)"
         % name)
    note(re.search(rx, _norm(v3 + b"\n" + lit), re.IGNORECASE) is not None,
         "%s FIRES when its injection literal is put back" % name)
    note(b"\\" not in rx,
         "%s contains no backslash, so no escape can silently kill it" % name)
    if m2 is not None:
        print("      round-2 match: %r" % m2.group(0)[:70])

NEW_REQ = [
    ("s4:separates-on-M1-nonzero-members",
     b"on its members with \\(M_1\\ne0\\)"),
    ("s4:ratio-unbounded-when-M1-nonzero",
     b"is unbounded whenever \\(M_1\\ne0\\)"),
]
for name, sub in NEW_REQ:
    note(_norm(sub) in v3, "%s is present in the round-3 payload" % name)
    note(_norm(sub) not in v2,
         "%s is absent from the round-2 payload (new this round)" % name)

# ------------------------------------------------------------------ round-2 pins
R2_FILES = ["payload_src_349_r2.tex", "payload_src_349_r2.tex.v1.bak",
            "make_payload_349_r2.py", "verify_349_r2.py", "make_verify_349_r2.py",
            "groupN_349_r2.py", "fix_major2.py", "patch_349_r2_neg.py",
            "diag_349_e5.py", "proposal-r2.md", "review-r2.md",
            "appH-spliced-349-r2.tex"]
print("\n== round-2 artefact hashes for the regression list ==")
r2_pins = []
for fn in R2_FILES:
    d = open(os.path.join(HERE, fn), "rb").read()
    r2_pins.append((fn, sha1(d), len(d)))
    print("  R2-PIN %-34s %s %8d B" % (fn, sha1(d)[:12], len(d)))

# ------------------------------------------------------------------ transform
print("\n== transform make_payload_349_r2.py ==")
g2 = open(GEN2, "r", encoding="utf-8").read()
g = g2
n0 = len(g)
ok = True


def rep(old, new, tag, n=1):
    global g, ok
    c = g.count(old)
    if not note(c == n, "%s: %d occurrence(s), expected %d" % (tag, c, n)):
        ok = False
        return
    g = g.replace(old, new, n)


rep("# make_payload_349_r2.py -- proposal 349 ROUND 2 payload generator.",
    "# make_payload_349_r3.py -- proposal 349 ROUND 3 payload generator.",
    "header title")
rep("#   python -I proposals/349-operator-side-link-state-clause/make_payload_349_r2.py",
    "#   python -I proposals/349-operator-side-link-state-clause/make_payload_349_r3.py",
    "header run command")
rep("#  (c) section 8 pins every round-1 artefact and the LIVE appH, proving round 2\n"
    "#      edited nothing in place (MINOR 10 discipline).\n",
    "#  (c) section 8 pins every round-2 artefact and the LIVE appH, proving round 3\n"
    "#      edited nothing in place (MINOR 10 discipline).  Round 3 adds two REQ\n"
    "#      guards and two NEG guards for review-r2.md MAJOR 1.\n",
    "header section-8 description")

# (b) pins
rep('SRC_SHA1 = "1578b8a6d30bd450ba3282d01826ad19cd082b03"',
    'SRC_SHA1 = "%s"' % SRC_SHA1, "SRC_SHA1")
rep("SRC_LEN = 5933", "SRC_LEN = %d" % SRC_LEN, "SRC_LEN")
rep('SRC_PATH = os.path.join(HERE, "payload_src_349_r2.tex")',
    'SRC_PATH = os.path.join(HERE, "payload_src_349_r3.tex")', "SRC_PATH")
rep('INS_SHA1 = "40aa39a654a591100ba2af96d098264bdf4ad442"',
    'INS_SHA1 = "%s"' % INS_SHA1, "INS_SHA1")
rep("INS_LEN = 6039", "INS_LEN = %d" % INS_LEN, "INS_LEN")
rep("INS_CRLF = 104", "INS_CRLF = %d" % INS_CRLF, "INS_CRLF")
rep('POST_SHA1 = "a554e2d283fdae93faeba04b584f90852510503b"',
    'POST_SHA1 = "%s"' % POST_SHA1, "POST_SHA1")
rep("POST_LEN = 1880233", "POST_LEN = %d" % POST_LEN, "POST_LEN")
rep("POST_CRLF = 11912", "POST_CRLF = %d" % POST_CRLF, "POST_CRLF")
rep("POST_ANCHOR_LINE = 4596", "POST_ANCHOR_LINE = %d" % POST_ANCHOR_LINE,
    "POST_ANCHOR_LINE")
rep("POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = 4492, 4595",
    "POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = %d, %d"
    % (POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST), "POST payload lines")
rep('out = os.path.join(HERE, "appH-spliced-349-r2.tex")',
    'out = os.path.join(HERE, "appH-spliced-349-r3.tex")', "output file")

# (a) header body
hdr_old = ("# Round 2 addresses the three MAJOR findings of review-r1.md (MAJOR 1 the declared\n"
           "# class pointing at a corpus record that does not exist; MAJOR 2 the ratio-growth\n"
           "# sentence read literally; MAJOR 3 the missing D_v phi != 0 hypothesis at the\n"
           "# headline of S3) and MINORs 1, 2, 3, 4, 5, 6 and 7.  No new physics.\n")
hdr_new = ("# Round 3 addresses the ONE MAJOR finding of review-r2.md: S4 stated the\n"
           "# unboundedness of the degree-two homogeneous multiplier k^T M_1 k over the whole\n"
           "# affine subclass without the hypothesis M_1 != 0.  That inference holds only for\n"
           "# a nonzero multiplier, and the declared class includes affine dressings on the\n"
           "# subvariety where M_1 = 0 (equivalently w Da antisymmetric, 6-parameter), where\n"
           "# pi_1 and P_1 vanish identically and are bounded.  The fix carries the hypothesis\n"
           "# at both locations exactly as review-r2.md's corrected snippet specifies.  The\n"
           "# round-3 payload source is built from that snippet by mk_payload_349_r3.py, which\n"
           "# SLICES the block out of review-r2.md and never retypes it.  No new physics and\n"
           "# no new assumption: M_1 != 0 is the pack's own nzM1 > 0 at\n"
           "# verify_349_r2.py L793-797.\n")
rep(hdr_old, hdr_new, "header body")
rep("# ROUND-2 ADDITIONS over r1:",
    "# ROUND-2 ADDITIONS over r1 (all carried forward unchanged into r3):",
    "round-2 additions heading")

# (c) two new REQ guards
req_anchor = ('    ("s4:concentration-supplies", b"supplied by the concentration '
              'step above"),\n')
req_new = req_anchor + r'''    # ROUND-3 (review-r2.md MAJOR 1): the hypothesis M_1 != 0 is carried at BOTH
    # locations inside S4.  "Degree-two homogeneous multiplier implies unbounded"
    # holds only for a NONZERO multiplier, and the declared class includes affine
    # dressings on the subvariety where M_1 = 0, where pi_1 and P_1 vanish
    # identically and are bounded.  The pack's own check G2 already asserts
    # nzM1 > 0, so this aligns the payload with the hypothesis it proves.
    ("s4:separates-on-M1-nonzero-members",
     b"on its members with \\(M_1\\ne0\\)"),
    ("s4:ratio-unbounded-when-M1-nonzero",
     b"is unbounded whenever \\(M_1\\ne0\\)"),
'''
rep(req_anchor, req_new, "REQ: the two round-3 hypothesis guards")

# (d) two new NEG guards
neg_anchor = ('    ("neg:exactly-second-order",\n'
              '     rb"exactly second-order differential", '
              'b"exactly second-order differential"),\n')
neg_new = neg_anchor + r'''    # ROUND-3: review-r2.md MAJOR 1.  The round-2 S4 wording asserted
    # unboundedness over the WHOLE affine subclass.  Both unqualified forms must
    # stay absent.  The regexes are deliberately backslash-free (a literal dot is
    # [.]) so that no escape can install a dead guard while its control passes;
    # mk_gen_349_r3.py tests each against both payload versions before writing.
    ("neg:s4-separates-unqualified",
     rb"conclusions recorded above[.] There",
     b"conclusions recorded above. There"),
    ("neg:s4-ratio-unbounded-unqualified",
     rb"is unbounded[.] The unboundedness",
     b"is unbounded. The unboundedness"),
'''
rep(neg_anchor, neg_new, "NEG: the two round-3 unqualified-wording guards")

# (e) previous-round regression.  The comment lines ABOVE the list are replaced
# separately, because slicing from "R1 = [" would leave them stale.
rep("# MINOR 10 discipline: round 2 creates new r2 files and edits NOTHING in place,\n"
    "# so every round-1 artefact and the LIVE appH must be unchanged bytes.\n",
    "# MINOR 10 discipline: round 3 creates new r3 files and edits NOTHING in place,\n"
    "# so every round-2 artefact and the LIVE appH must be unchanged bytes.\n"
    "# (Round-1 artefacts were pinned unchanged by the round-2 generator and are\n"
    "#  not re-pinned here: round 3 writes only files named *_r3*.)\n",
    "section 8 comment lines")

r1_start = g.index('R1 = [("payload_src_349_r1.tex"')
r1_end = g.index('1879202)]') + len('1879202)]')
r1_block = g[r1_start:r1_end]
note(r1_block.startswith("R1 = [") and r1_block.endswith(")]"),
     "located the round-1 regression list (%d B)" % len(r1_block))
r2_lines = ",\n      ".join('("%s", "%s", %d)' % t for t in r2_pins)
g = g[:r1_start] + ("R2 = [%s]" % r2_lines) + g[r1_end:]
rep("for fn, sh, ln in R1:", "for fn, sh, ln in R2:", "regression loop")
rep('"round-1 artefact %s MOVED', '"round-2 artefact %s MOVED', "regression message")
rep('"R1-PIN ok  : %-32s %s %d B"', '"R2-PIN ok  : %-32s %s %d B"', "regression print")
rep("# ------------------------------------------------------------------ "
    "8. round-1 regression",
    "# ------------------------------------------------------------------ "
    "8. round-2 regression", "section 8 banner")
rep('print("\\n== 8. round-1 artefacts and the LIVE appH unchanged '
    '(nothing edited in place) ==")',
    'print("\\n== 8. round-2 artefacts and the LIVE appH unchanged '
    '(nothing edited in place) ==")', "section 8 print label")

if not ok:
    print("\nTRANSFORM FAILED -- not writing")
    sys.exit(1)

open(GEN3, "w", encoding="utf-8", newline="\n").write(g)
print("\nwrote %s (%d B, was %d B)" % (os.path.basename(GEN3), len(g), n0))

# ------------------------------------------------------------------ self-check
print("\n== self-check on the written generator ==")
g3 = open(GEN3, "r", encoding="utf-8").read()
for token in ["must_pass", "must_fire", "pk.selftest", "check_src", "INJ_SRC",
              "pin_ok", "anchor_ok", "single_line_ambiguous", "escape_survival",
              "kit_rejects", "extra_guards", "adjacent_dup", "adjacent_dup_fixed",
              "splice_before", "splice_report", "pk.check_payload",
              "LIVE appH untouched", "GENERATOR PASS", "_LIT_BAN"]:
    note(token in g3, "carried forward: %s" % token)
# every must_pass / must_fire SITE of round 2 survives (the count may only grow)
note(g3.count("must_fire(") == g2.count("must_fire("),
     "must_fire call sites preserved exactly (%d, round 2 had %d)"
     % (g3.count("must_fire("), g2.count("must_fire(")))
note(g3.count("must_pass(") == g2.count("must_pass("),
     "must_pass call sites preserved exactly (%d)" % g3.count("must_pass("))
note(g3.count("CTRL FIRED") >= g2.count("CTRL FIRED"),
     "control reporting preserved (%d)" % g3.count("CTRL FIRED"))
note("s4:separates-on-M1-nonzero-members" in g3, "new REQ guard 1 present")
note("s4:ratio-unbounded-when-M1-nonzero" in g3, "new REQ guard 2 present")
note("neg:s4-separates-unqualified" in g3, "new NEG guard 1 present")
note("neg:s4-ratio-unbounded-unqualified" in g3, "new NEG guard 2 present")
note('SRC_PATH = os.path.join(HERE, "payload_src_349_r3.tex")' in g3,
     "SRC_PATH points at the round-3 source")
note("appH-spliced-349-r3.tex" in g3, "writes the round-3 spliced artefact")
note("make_payload_349_r3.py" in g3, "the run command names the round-3 generator")
note("R1 = [" not in g3, "no stale round-1 regression list")
note("payload_src_349_r1.tex" not in g3, "no stale round-1 file pin")
# the stale-label check is narrowed to the SECTION-8 strings, because the NEG
# table's own comments legitimately still describe round-1 wording
for stale in ["8. round-1 regression", "8. round-1 artefacts",
              "round-1 artefact %s MOVED", "R1-PIN ok",
              "pins every round-1 artefact", "round 2 creates new r2 files"]:
    note(stale not in g3, "no stale label: %r" % stale)
note(len(g3) > len(g2), "the generator grew by the added guards (%+d B)"
     % (len(g3) - len(g2)))
# ASCII: the round-2 generator is NOT pure ASCII, and legitimately so -- its
# "non-ascii" injected control embeds a literal U+00E9 to prove the source ASCII
# hygiene guard has teeth.  The correct check is that round 3 introduces no NEW
# non-ASCII beyond the two bytes round 2 already carried for that control.
b2 = open(GEN2, "rb").read()
b3 = open(GEN3, "rb").read()
na2 = sorted({b for b in b2 if b > 127})
na3 = sorted({b for b in b3 if b > 127})
note(na3 == na2,
     "no NEW non-ASCII byte introduced: round 2 carries %r, round 3 carries %r "
     "(the U+00E9 of the injected 'non-ascii' control)" % (na2, na3))
note(b3.count(b"\r\n") == 0, "the generator is LF-only, as in round 2")

# the generated tables must PARSE, have the expected sizes, and reproduce the
# teeth test above on the installed bytes
ns = {}
for tbl, want in (("REQ", 69), ("NEG", 9), ("BAN", 22)):
    m = re.search(r"^%s = \[.*?^\]" % tbl, g3, re.M | re.S)
    if not note(m is not None, "located the %s table" % tbl):
        continue
    exec(compile(m.group(0), "<%s>" % tbl, "exec"), ns)
    note(len(ns[tbl]) == want, "%s now has %d entries (expected %d)"
         % (tbl, len(ns[tbl]), want))
note(all(len(e) == 3 for e in ns["NEG"]), "every NEG entry is a 3-tuple")
note(all(len(e) == 2 for e in ns["REQ"]), "every REQ entry is a 2-tuple")
v3n = _norm(ins3)
for name, rx, _lit in ns["NEG"]:
    if name.startswith("neg:s4-"):
        note(re.search(rx, v3n, re.IGNORECASE) is None,
             "INSTALLED %s misses the round-3 payload" % name)
for name, sub in ns["REQ"]:
    if name.startswith("s4:") and "M1-nonzero" in name:
        note(_norm(sub) in v3n, "INSTALLED %s matches the round-3 payload" % name)

print("\n%s  (%d failure(s))" % ("MKGEN PASS" if not fail else "MKGEN FAIL", len(fail)))
sys.exit(1 if fail else 0)