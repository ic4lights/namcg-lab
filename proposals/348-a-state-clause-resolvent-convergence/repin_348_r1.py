# repin_348_r1.py -- fix the additive duplication artifact in the round-1 payload
# source and recompute every generator pin.
#
# Background: edit_src_348_r1.py replaced a span whose end boundary was the
# fragment F = b"constant for affine dressing), so" with new text that also
# ended in F, leaving F+F in the source (line 105: "soconstant for affine
# dressing), so").  The corruption is purely additive: every req guard still
# matched, the token counts were unchanged, and the compile certificate still
# passed -- it was caught by line-by-line manual proofreading of the source.
# This script removes the duplicated fragment and recomputes the pins.
#
# Replication discipline: before touching the source, the script recomputes the
# generator's pins (INS via pk.to_crlf_payload, POST via pk.splice_before) from
# the CURRENT source and asserts they reproduce the pinned values exactly.  If
# the replication fails, nothing is written.
#
# No backslash literals appear in this file (CRLF is bytes([13, 10]); the
# anchor is extracted from PRE by byte offset), so the script is immune to the
# shell/heredoc backslash mangling that bit earlier edits.
#
# Run from the repository root:
#   python -I proposals/348-a-state-clause-resolvent-convergence/repin_348_r1.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

CR, LF, CRLF = bytes([13]), bytes([10]), bytes([13, 10])
REL = "chapters/appH-microscopic-proofs.tex"
HERE = os.path.join(ROOT, "proposals", "348-a-state-clause-resolvent-convergence")
SRC = os.path.join(HERE, "payload_src_348_r1.tex")

PRE_SHA1 = "79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3"
PRE_LEN = 1866556
PRE_CRLF = 11682
ANCHOR_OFF, ANCHOR_LINE = 587075, 4366

# pins currently asserted by make_payload_348_r1.py (the corrupted-source run)
OLD = {
    "src_sha1": "b74d54f5fb6c791717b921ea605e292c708e4c1a",
    "src_len": 7437,
    "ins_sha1": "867fd996bd297ddb2d508f3cbc172e7212129fba",
    "ins_len": 7562,
    "ins_crlf": 124,
    "post_sha1": "cb21396af7933a626d3295c69fe00f725385f72b",
    "post_len": 1874118,
    "post_crlf": 11806,
    "post_anchor_line": 4490,
    "payload_first": 4366,
    "payload_last": 4489,
}

pre = open(os.path.join(ROOT, REL), "rb").read()
assert pk.sha1(pre) == PRE_SHA1 and len(pre) == PRE_LEN and pre.count(CRLF) == PRE_CRLF, \
    "PRE pin mismatch"
print("PRE pin OK  %s  %d B  %d CRLF" % (PRE_SHA1, len(pre), pre.count(CRLF)))

# extract the two-line anchor from PRE by offset; its second line ends with the
# marker b"sec:ch17-done}:" and the anchor itself carries no trailing CRLF
marker = b"sec:ch17-done}:"
mi = pre.index(marker, ANCHOR_OFF)
end = mi + len(marker)
ANCHOR = pre[ANCHOR_OFF:end]
assert pre.count(ANCHOR) == 1, "anchor not unique: %d" % pre.count(ANCHOR)
assert pre[end] == 13 and pre[end + 1] == 10, "anchor not followed by CRLF"
assert pk.line_of(pre, ANCHOR_OFF) == ANCHOR_LINE, "anchor line %d" % pk.line_of(pre, ANCHOR_OFF)
print("anchor OK   %d B at offset %d line %d (unique)" % (len(ANCHOR), ANCHOR_OFF, ANCHOR_LINE))


def pins(src):
    ins = pk.to_crlf_payload(src)
    post = pk.splice_before(pre, ANCHOR, ins)
    return {
        "src_sha1": pk.sha1(src),
        "src_len": len(src),
        "ins_sha1": pk.sha1(ins),
        "ins_len": len(ins),
        "ins_crlf": ins.count(CRLF),
        "post_sha1": pk.sha1(post),
        "post_len": len(post),
        "post_crlf": post.count(CRLF),
        "post_anchor_line": pk.line_of(post, post.index(ANCHOR)),
        "payload_first": pk.line_of(pre, pre.index(ANCHOR)),
        "payload_last": pk.line_of(pre, pre.index(ANCHOR)) + ins.count(LF) - 1,
    }


# -- 1. replication: the computation must reproduce the generator's pins on the
#       current (corrupted) source, or the replication logic is wrong and we stop
src = open(SRC, "rb").read()
p = pins(src)
for k in OLD:
    assert p[k] == OLD[k], "replication mismatch %s: computed %r vs pinned %r" % (k, p[k], OLD[k])
print("replication OK: computed pins reproduce the generator pins on the current source")

# -- 2. fix: remove the duplicated fragment (F+F -> F)
F = b"constant for affine dressing), so"
span_old = F + F
assert src.count(span_old) == 1, "doubled fragment occurs %d times" % src.count(span_old)
fixed = src.replace(span_old, F, 1)
assert len(fixed) == len(src) - len(F), "length delta %d" % (len(src) - len(fixed))
assert fixed.count(F) == 1, "fragment count after fix %d" % fixed.count(F)
assert fixed.count(LF) == src.count(LF), "newline count changed"
assert fixed.count(CR) == 0, "CR introduced"
assert b"soconstant" not in fixed, "soconstant survived"
lines = fixed.split(LF)
print("fixed line 105: %r" % lines[104])
open(SRC, "wb").write(fixed)
print("wrote fixed source: %d B (was %d), sha1 %s" % (len(fixed), len(src), pk.sha1(fixed)))

# -- 3. new pins
q = pins(fixed)
print("\nnew pins:")
for k in sorted(q):
    print("  %-18s %r" % (k, q[k]))
assert q["src_len"] == OLD["src_len"] - len(F)
assert q["ins_len"] == OLD["ins_len"] - len(F)
assert q["ins_crlf"] == OLD["ins_crlf"]
assert q["post_len"] == OLD["post_len"] - len(F)
assert q["post_crlf"] == OLD["post_crlf"]
assert q["post_anchor_line"] == OLD["post_anchor_line"]
assert q["payload_first"] == OLD["payload_first"]
assert q["payload_last"] == OLD["payload_last"]
print("\nREPIN OK (line numbers unchanged; sha1/length deltas = %d B)" % len(F))