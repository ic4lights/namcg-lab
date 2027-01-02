"""Remove the applied document-chain note from proposal-r2.md.

The note was inserted by the first version of patch_352_r2_chain_note.py, which
has since been rewritten so that its text counts FOUR later patches instead of
three (a further patch, patch_352_r2_recording2.py, is being applied).  The
applied text and the rewritten text therefore differ, and the rewritten script
cannot simply be re-run or reversed: its replacement string is not the one on
disk.  This script removes the applied note by structural location rather than
by string match, and pins the result to the recorded pre-note digest, so a
wrong cut is caught rather than written.

Method: locate the note heading, take the span from the newline immediately
before it up to the newline immediately before the next `### ` heading, assert
that span is exactly the inserted note (it must begin with the heading and end
with the closing code fence), remove it, and assert the resulting bytes equal
the recorded pre-note file.  Nothing is written unless every assertion holds.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")

PRE_SHA1 = "86b3b6c4d73299cf7285937f8d6b1bce81377eb9"
PRE_LEN = 53739
POST_SHA1 = "49b095c0cb2a3231243e5bbf79f5c68c2d1a6903"
POST_LEN = 52884
ANCHOR = "No other capped or dropped runs. No background work is live.\n"

raw = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
if hashlib.sha1(raw).hexdigest() != PRE_SHA1 or len(raw) != PRE_LEN:
    print("FAIL  the file on disk is not the recorded pre-note state")
    sys.exit(1)
text = raw.decode("utf-8")

H = "### Reproducing the document edits from the file on disk"
if text.count(H) != 1:
    print("FAIL  note heading occurs %d times, expected 1" % text.count(H))
    sys.exit(1)
if text.count(ANCHOR) != 1:
    print("FAIL  anchor occurs %d times, expected 1" % text.count(ANCHOR))
    sys.exit(1)

j = text.index(H)
k = text.index("\n### ", j)
span = text[j - 1:k]
if not span.startswith("\n" + H):
    print("FAIL  span does not start at the heading")
    sys.exit(1)
if not span.endswith("```\n"):
    print("FAIL  span does not end at the closing code fence: %r" % span[-40:])
    sys.exit(1)
if text.count(span) != 1:
    print("FAIL  span occurs %d times" % text.count(span))
    sys.exit(1)

# the anchor must sit immediately before the note, with exactly one blank line
i = text.index(ANCHOR) + len(ANCHOR)
if text[i:j] != "\n":
    print("FAIL  gap between anchor and note is %r, expected '\\n'" % text[i:j])
    sys.exit(1)
print("  OK    note located: %d B, heading at char %d, next heading at char %d"
      % (len(span.encode("utf-8")), j, k))

out_text = text.replace(span, "", 1)
out = out_text.encode("utf-8")
h = hashlib.sha1(out).hexdigest()
ok = (h == POST_SHA1 and len(out) == POST_LEN)
print("  %s  POST %d B  sha1 %s  (recorded pre-note %d B %s)"
      % ("OK  " if ok else "FAIL", len(out), h, POST_LEN, POST_SHA1))
if not ok:
    print("\nVERDICT: FAIL - the cut does not reproduce the recorded pre-note file")
    sys.exit(1)

open(TARGET, "wb").write(out)
print("VERDICT: ALL OK")