# apply_344_r2_payload_edit.py -- proposal 344-every-order-dressed-symbol-cut, round 2.
#
# Performs the single documented byte edit that turns payload_src_344_r1.tex into
# payload_src_344_r2.tex (gatekeeper review-r1, Finding 2, "Corrected snippet - Finding 2"):
# the 343-corroboration display at r1 L73-74 -- a verbatim duplicate of the already-integrated
# appH L3894-3896 -- is replaced by the coefficient-wise identity
#   theta_0^{alpha beta} partial_alpha partial_beta s_n^mu = 0,   n >= 1,
# which carries the NEW content of this package (the 343 correspondence on the symbol data,
# checked by the pack as F1 and listed by the review as derived relative to the corpus) and
# removes the duplication.
#
# No new physics and no new assumption: the same antisymmetry-against-symmetric-Hessian
# mechanism, applied coefficient by coefficient to the symbol data instead of restating the
# total-sigma identity already recorded in the tree.
#
# Every assertion ships an injected positive control that must FIRE (item-117 vacuous-guard
# lesson). Idempotent: with --write it creates payload_src_344_r2.tex; without --write it
# verifies the file on disk against the computed bytes.
#
# Run from anywhere:  python -I proposals/344-every-order-dressed-symbol-cut/apply_344_r2_payload_edit.py
import hashlib
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(HERE, "payload_src_344_r1.tex")
DST = os.path.join(HERE, "payload_src_344_r2.tex")
APP = os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex")

FAILS = []
N = [0]


def ck(name, cond, detail=""):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAILS.append(name)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


# ---------------------------------------------------------------- the edit, verbatim from review-r1
# r1 L73-74 (exact bytes, CRLF-terminated). The display is appH L3894 modulo a trailing comma.
OLD = (b"\\[\\operatorname{div}X_\\epsilon^\\mu=\\theta_0^{\\alpha\\beta}\\partial_\\alpha"
       b"\\partial_\\beta\\sigma^\\mu=0,\\]\r\n"
       b"that is \\(\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0\\) "
       b"for every \\(n\\),\r\n")
# review-r1.md "Corrected snippet - Finding 2", lines 3-4 of the snippet. Lines 1-2 ("The symbol
# data also carry the every-order / identity of the second-order dressed derivative paragraph,")
# are already in r1 and are unchanged.
NEW = (b"\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad "
       b"n\\ge1,\\]\r\n")

# Expected backslash-command multiset delta of this edit (item-144 escape-eating guard, computed
# rather than assumed). OLD carries \operatorname{div}, X_\epsilon^\mu and the Hessian of
# \sigma^\mu twice (display + "that is" gloss); NEW carries it once, plus \qquad and \ge.
DELTA = {"\\operatorname": -1, "\\epsilon": -1, "\\sigma": -1, "\\mu": -2, "\\theta": -1, "\\alpha": -2, "\\beta": -2, "\\partial": -2, "\\qquad": 1, "\\ge": 1}


def cmd_delta(a, b):
    rx = rb"\\[A-Za-z]+"
    ca, cb = Counter(re.findall(rx, a)), Counter(re.findall(rx, b))
    return {k.decode("latin-1"): cb[k] - ca[k] for k in set(ca) | set(cb) if ca[k] != cb[k]}


r1 = open(SRC, "rb").read()
appH = open(APP, "rb").read()

print("== X0  the edit target is unique and the edit is not already applied ==")
ck("X0a r1 contains OLD exactly once", r1.count(OLD) == 1, "count=%d" % r1.count(OLD))
ck("X0b r1 does not contain NEW", NEW not in r1)
# positive control: a one-character corruption of OLD must not match (the surgery has teeth)
ck("X0c CTRL a corrupted OLD (comma dropped in the display) does not match",
   r1.count(OLD.replace(b"\\sigma^\\mu=0,\\]", b"\\sigma^\\mu=0\\]", 1)) == 0)

print("\n== X1  perform the edit ==")
post = r1.replace(OLD, NEW, 1)
i = r1.index(OLD)
ck("X1a byte accounting len(post) == len(r1) - len(OLD) + len(NEW)",
   len(post) == len(r1) - len(OLD) + len(NEW),
   "%d - %d + %d = %d" % (len(r1), len(OLD), len(NEW), len(post)))
ck("X1b OLD absent from post", OLD not in post)
ck("X1c NEW present exactly once in post", post.count(NEW) == 1)
ck("X1d post == r1[:i] + NEW + r1[i+len(OLD):] (independent slice recomputation)",
   post == r1[:i] + NEW + r1[i + len(OLD):])
ck("X1e the two unchanged snippet lines survive immediately before the new display",
   b"The symbol data also carry the every-order\r\n"
   b"identity of the second-order dressed derivative paragraph,\r\n" + NEW in post)
ck("X1f the trailing appositive survives immediately after the new display",
   NEW + b"the antisymmetric \\(\\theta_0\\) against the symmetric Hessian.\r\n" in post)

print("\n== X2  duplication against appH L3894-3896 is removed (control fires on r1 and on a mutant) ==")
m = re.search(rb"\\\[\\operatorname\{div\}X_\\epsilon\^\\mu=[^\]]*\\\]", appH)
ck("X2a appH holds the div X_eps display exactly once",
   m is not None and appH.count(m.group(0)) == 1,
   repr(m.group(0)) if m else "not found")
corp = m.group(0) if m else b""
base = corp[2:-2].rstrip(b",") if corp else b""


def dup(payload):
    """True iff payload re-records the appH div X_eps display (trailing-comma insensitive)."""
    return bool(base) and re.search(re.escape(base) + rb",?\\\]", payload) is not None


ck("X2b CTRL the detector FIRES on r1 (the duplicate is present there)", dup(r1))
ck("X2c the detector does NOT fire on r2 (the duplicate is removed)", not dup(post))
ck("X2d CTRL the detector FIRES on a mutant r2 with OLD restored (control has teeth)",
   dup(post.replace(NEW, OLD, 1)))
ck("X2e the coefficient-wise identity is present in r2",
   b"\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1,\\]" in post)
ck("X2f the payload still names the paragraph it consumes (consume-by-reference kept)",
   b"identity of the second-order dressed derivative paragraph" in post)

print("\n== X3  hygiene of the edited payload (pure CRLF, no BOM, closer intact) ==")
ck("X3a pure CRLF: 0 bare LF", post.replace(b"\r\n", b"").count(b"\n") == 0)
ck("X3b pure CRLF: 0 bare CR", post.replace(b"\r\n", b"").count(b"\r") == 0)
ck("X3c no BOM", not post.startswith(b"\xef\xbb\xbf"))
ck("X3d ASCII only", all(c < 128 for c in post))
ck("X3e ends CRLF CRLF (blank-line join preserved)",
   post.endswith(b"PROGRAMME CONDITIONAL.\r\n\r\n"))
ck("X3f starts with \\paragraph{", post.startswith(b"\\paragraph{"))
ck("X3g no triple CRLF", b"\r\n\r\n\r\n" not in post)
ck("X3h no trailing whitespace on any line", re.search(rb"[ \t]\r\n", post) is None)
ck("X3i closer token 'formal continuation leaves' occurs exactly once",
   post.count(b"formal continuation leaves") == 1)
ck("X3j no \\label and no \\cite", b"\\label{" not in post and b"\\cite" not in post)
ck("X3k display balance", post.count(b"\\[") == post.count(b"\\]"),
   "%d / %d" % (post.count(b"\\["), post.count(b"\\]")))
ck("X3l inline balance per line (allow_inline_split=False)",
   all(ln.count(b"\\(") == ln.count(b"\\)") for ln in post.split(b"\r\n")))
ck("X3m line count drops by exactly one (two lines collapse to one)",
   post.count(b"\r\n") == r1.count(b"\r\n") - 1,
   "%d -> %d" % (r1.count(b"\r\n"), post.count(b"\r\n")))

print("\n== X4  the replacement is narrower (right-margin argument) ==")
old_disp = OLD[OLD.index(b"\\["):OLD.index(b"\\]\r\n") + 2]
new_disp = NEW[NEW.index(b"\\["):NEW.index(b"\\]\r\n") + 2]
ck("X4a the new display is no longer than the appH L3894 display (which compiles clean)",
   len(new_disp) <= len(corp) + 2,
   "new %d B vs appH %d B" % (len(new_disp), len(corp)))
ck("X4b the new display is shorter than the OLD display it replaces",
   len(new_disp) < len(old_disp), "new %d B vs old %d B" % (len(new_disp), len(old_disp)))
inline = re.findall(rb"\\\((.*?)\\\)", post, re.S)
ck("X4c the longest inline math body is under max_inline=90",
   max((len(x) for x in inline), default=0) <= 90,
   "max inline body %d B" % max((len(x) for x in inline), default=0))
ck("X4d the longest source line is no longer than in r1 (cosmetic; TeX reflows)",
   max(len(x) for x in post.split(b"\r\n")) <= max(len(x) for x in r1.split(b"\r\n")),
   "%d vs %d" % (max(len(x) for x in post.split(b"\r\n")),
                 max(len(x) for x in r1.split(b"\r\n"))))

print("\n== X5  escape survival of the edit (item-144 guard, computed delta + per-command teeth) ==")
got = cmd_delta(r1, post)
ck("X5a backslash-command delta equals the expected delta exactly", got == DELTA, "got %r" % (got,))
# positive control 1: simulate the item-144 corruption (a backslash eaten before "qquad") and
# require the delta detector to reject it.
corrupt = post.replace(b"\\qquad", b"\rquad", 1)
ck("X5b CTRL the eaten-backslash corruption changes the delta (detector has teeth)",
   cmd_delta(r1, corrupt) != DELTA, "corrupt delta %r" % (cmd_delta(r1, corrupt),))
# positive control 2: eating the backslash of ANY command in the new display must be caught.
cmds = sorted(set(re.findall(rb"\\[A-Za-z]+", NEW)))
dead = []
for c in cmds:
    mut = post.replace(c, c[1:], 1)
    if cmd_delta(r1, mut) == DELTA:
        dead.append(c.decode("latin-1"))
ck("X5c CTRL every one-backslash-eaten mutant of the new display is caught (%d/%d teeth fire)"
   % (len(cmds) - len(dead), len(cmds)), not dead, "dead teeth: %r" % (dead,))

print("\n== X6  artifact on disk ==")
if "--write" in sys.argv:
    open(DST, "wb").write(post)
    ck("X6a the written file equals the computed bytes", open(DST, "rb").read() == post)
    print("wrote %s (%d B) sha1 %s CRLF=%d" % (DST, len(post), sha1(post), post.count(b"\r\n")))
elif os.path.exists(DST):
    disk = open(DST, "rb").read()
    ck("X6a payload_src_344_r2.tex on disk equals the computed bytes", disk == post,
       "disk sha1 %s" % sha1(disk))
else:
    ck("X6a payload_src_344_r2.tex exists (run with --write to create it)", False,
       "file absent; verify-only mode")

if FAILS:
    print("\nFAILURES (%d of %d): %r" % (len(FAILS), N[0], FAILS))
else:
    print("\nALL CHECKS PASS (%d checks)" % N[0])
print("EXIT %d" % (1 if FAILS else 0))
sys.exit(1 if FAILS else 0)