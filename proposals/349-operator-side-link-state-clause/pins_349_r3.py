# pins_349_r3.py -- compute the round-3 SRC / INS / POST pins from the delivered
# round-3 payload source and the UNCHANGED live PRE, INDEPENDENTLY of the
# generator, so the pin table in proposal-r3.md is not a transcription of
# generator output.  READ-ONLY: this script writes nothing.  If the generator's
# spliced artefact is present it is compared byte for byte, giving a second
# independent splice that must agree.
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/pins_349_r3.py

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

SRC_R3 = os.path.join(HERE, "payload_src_349_r3.tex")
SRC_R2 = os.path.join(HERE, "payload_src_349_r2.tex")
PRE_REL = "chapters/appH-microscopic-proofs.tex"
SPLICED = os.path.join(HERE, "appH-spliced-349-r3.tex")

PRE_SHA1 = "dcab5d3544d8f5c7686ae089a3576b635382bc44"
PRE_LEN = 1874194
PRE_CRLF = 11808

ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")

fail = []


def note(ok, msg):
    print("  [%s] %s" % ("OK" if ok else "FAIL", msg))
    if not ok:
        fail.append(msg)
    return bool(ok)


src3 = open(SRC_R3, "rb").read()
src2 = open(SRC_R2, "rb").read()
pre = open(os.path.join(ROOT, PRE_REL), "rb").read()

print("== PRE (the live chapters file, must be UNCHANGED) ==")
note(pk.sha1(pre) == PRE_SHA1 and len(pre) == PRE_LEN and pre.count(b"\r\n") == PRE_CRLF,
     "PRE %s  %d B  %d CRLF" % (pk.sha1(pre), len(pre), pre.count(b"\r\n")))
note(pre.count(ANCHOR) == 1, "the two-line anchor occurs exactly once in PRE")
_i = pre.index(ANCHOR)
note(_i == 594713, "anchor offset %d (round 2 pinned 594713)" % _i)
note(pk.line_of(pre, _i) == 4492, "anchor line %d" % pk.line_of(pre, _i))

print("\n== SRC ==")
note(pk.sha1(src2) == "1578b8a6d30bd450ba3282d01826ad19cd082b03" and len(src2) == 5933,
     "SRC_r2 %s  %d B  %d LF" % (pk.sha1(src2), len(src2), src2.count(b"\n")))
print("  SRC_r3  %s  %d B  %d LF" % (pk.sha1(src3), len(src3), src3.count(b"\n")))

print("\n== INS (to_crlf_payload of the round-3 source) ==")
ins3 = pk.to_crlf_payload(src3)
ins2 = pk.to_crlf_payload(src2)
print("  INS_r2  %s  %d B  %d CRLF" % (pk.sha1(ins2), len(ins2), ins2.count(b"\r\n")))
print("  INS_r3  %s  %d B  %d CRLF" % (pk.sha1(ins3), len(ins3), ins3.count(b"\r\n")))
note(len(ins3) == len(src3) + src3.count(b"\n") + 4,
     "INS arithmetic: %d + %d LF + 4 (the CRLF CRLF tail) = %d"
     % (len(src3), src3.count(b"\n"), len(ins3)))
note(ins3.endswith(b"\r\n\r\n"), "INS ends CRLF CRLF")
note(pk.escape_survival(src3, ins3) == {}, "escape survival clean")
note(len(ins3) - len(ins2) == len(src3) - len(src2),
     "the INS delta equals the SRC delta: %+d B" % (len(ins3) - len(ins2)))

print("\n== POST (splice, recomputed independently by slicing) ==")
post = pk.splice_before(pre, ANCHOR, ins3)
ia = pre.index(ANCHOR)
alt = pre[:ia] + ins3 + ANCHOR + pre[ia + len(ANCHOR):]
note(alt == post, "slice-recomputed POST is identical to splice_before output")
note(len(post) == len(pre) + len(ins3),
     "POST arithmetic: %d + %d = %d" % (len(pre), len(ins3), len(post)))
note(post.count(ins3) == 1 and post.count(ANCHOR) == 1,
     "POST contains the payload once and the anchor once")
note(post[:ia] == pre[:ia], "the PRE prefix is unmoved")
note(post.count(b"\r\n") == PRE_CRLF + ins3.count(b"\r\n"),
     "POST CRLF %d = %d + %d" % (post.count(b"\r\n"), PRE_CRLF,
                                 ins3.count(b"\r\n")))
lo = post.index(ins3)
note(post[:lo] + post[lo + len(ins3):] == pre,
     "deleting the payload slice from POST reproduces PRE BYTE FOR BYTE "
     "(a pure insert, zero deletions)")
print("  POST   %s  %d B  %d CRLF" % (pk.sha1(post), len(post), post.count(b"\r\n")))
print("  payload at POST lines %d-%d, anchor at POST line %d"
      % (pk.line_of(post, lo),
         pk.line_of(post, lo) + ins3.count(b"\n") - 1,
         pk.line_of(post, post.index(ANCHOR))))

print("\n== cross-check against the generator's spliced artefact ==")
if os.path.exists(SPLICED):
    gen = open(SPLICED, "rb").read()
    note(gen == post, "the generator's %s is BYTE-IDENTICAL to this independent "
                      "splice (%d B, sha1 %s)" % (os.path.basename(SPLICED),
                                                  len(gen), pk.sha1(gen)))
else:
    note(False, "%s not present yet -- run the generator first"
         % os.path.basename(SPLICED))

print("\n== round-2 POST, for the diff record ==")
p2 = open(os.path.join(HERE, "appH-spliced-349-r2.tex"), "rb").read()
note(pk.sha1(p2) == "a554e2d283fdae93faeba04b584f90852510503b" and len(p2) == 1880233,
     "round-2 POST artefact %s %d B" % (pk.sha1(p2), len(p2)))
note(len(post) - len(p2) == len(src3) - len(src2),
     "the POST delta equals the SRC delta: %+d B" % (len(post) - len(p2)))

print("\n%s  (%d failure(s))" % ("PINS PASS" if not fail else "PINS FAIL", len(fail)))
sys.exit(1 if fail else 0)