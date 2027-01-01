# apply_346_r2_payload_edit.py -- proposal 346-state-of-gaussian-action-about-x, round 2.
#
# Performs the single documented edit that turns payload_src_346_r1.tex into
# payload_src_346_r2.tex (gatekeeper review-r1, Finding 1, "Corrected snippet",
# OPTION (a) -- minimal deletion, the gatekeeper's recommended disposition):
# the false clause ", with the gauge directions in its kernel" attached to the
# P_X weighted-Laplacian reduction is DELETED. The first clause ("for a Darboux
# tuple c^{lk}=0 and P_X reduces to the weighted Laplacian") is TRUE (review
# C1b) and stays. No new physics, no new assumption: the true kernel statement
# (gauge directions lie in the kernel of the recorded S_2 operator D_X) is
# already recorded in the corpus (appH L1365, L2358) and is recorded exactly by
# the payload's own R5 identity ("it vanishes for a Darboux tuple"), which is
# three sentences further down the SAME paragraph and is untouched here.
#
# The edit window is the three source lines r1 L30-L32; the deletion reflows the
# window so that every source line stays <= 80 characters (the r1 file's own
# convention). The content equivalence check X2d proves the reflow introduces no
# content change: whitespace-normalized, the edited file equals the r1 source
# with the clause deleted and nothing else.
#
# Source convention: payload_src_346_r2.tex stays LF, exactly like the pinned
# round-1 source (review-r1 Finding 3 records the r1 source as LF without
# objection). The CRLF payload that enters the manuscript is produced by
# payload_kit.to_crlf_payload in make_payload_346_r2.py and verified there
# (INS CRLF count) and by the out-of-repo compile certificate on the spliced
# file (which is CRLF throughout).
#
# Every assertion ships an injected positive control that must FIRE (item-117
# vacuous-guard lesson). Idempotent: with --write it creates
# payload_src_346_r2.tex; without --write it verifies the file on disk against
# the computed bytes.
#
# Run from anywhere:  python -I proposals/346-state-of-gaussian-action-about-x/apply_346_r2_payload_edit.py
import hashlib
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "payload_src_346_r1.tex")
DST = os.path.join(HERE, "payload_src_346_r2.tex")

# Pin of the round-1 source (the auditable old bytes; hash-pinned in review-r1
# and in the round-1 output chain). Abort on any drift.
R1_SHA1 = "4f2841b34b384f45f426b253d6c8979c76d369cb"
R1_LEN = 5129

FAILS = []
N = [0]


def ck(name, cond, detail=""):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAILS.append(name)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def ws_norm(b):
    """Collapse every whitespace run to a single space and strip (TeX-relevant content)."""
    return re.sub(rb"\s+", b" ", b).strip()


def cmd_delta(a, b):
    rx = rb"\\[A-Za-z]+"
    ca, cb = Counter(re.findall(rx, a)), Counter(re.findall(rx, b))
    return {k.decode("latin-1"): cb[k] - ca[k] for k in set(ca) | set(cb) if ca[k] != cb[k]}


# ---------------------------------------------------------------- the edit, verbatim from review-r1 option (a)
# r1 L30-L32 (exact bytes, LF-terminated). The window covers the false clause
# (end of L30 + start of L31) and the reflowed continuation (L31 tail + L32).
OLD = (rb"reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\), with the" + b"\n"
       + rb"gauge directions in its kernel. Since \(X\) is linear in \(\epsilon\), \(P_X\)" + b"\n"
       + rb"is a polynomial of degree two in \(\epsilon\), exactly:")
# review-r1.md "Corrected snippet", option (a): the sentence ends at the
# weighted Laplacian; the following sentence ("Since X is linear in eps, ...")
# is content-unchanged, reflowed to keep every source line <= 80 characters.
NEW = (rb"reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\). Since" + b"\n"
       + rb"\(X\) is linear in \(\epsilon\), \(P_X\) is a polynomial of degree two in" + b"\n"
       + rb"\(\epsilon\), exactly:")
# The false clause alone (the deletion model used by the content-equivalence check).
CLAUSE = b", with the" + b"\n" + rb"gauge directions in its kernel"
# The detector phrase used by the round-2 generator guard (false-kernel-clause).
FORBIDDEN = rb"gauge directions in its kernel"

r1 = open(SRC, "rb").read()

print("== X0  round-1 source pin ==")
ck("X0a r1 source sha1 and length match the pin",
   sha1(r1) == R1_SHA1 and len(r1) == R1_LEN,
   "sha1 %s len %d" % (sha1(r1), len(r1)))
ck("X0b the correction is not already applied (r1 does not contain NEW)", NEW not in r1)

print("\n== X1  the edit target is unique and the surgery has teeth ==")
ck("X1a OLD occurs exactly once in r1", r1.count(OLD) == 1, "count=%d" % r1.count(OLD))
ck("X1b CLAUSE occurs exactly once in r1", r1.count(CLAUSE) == 1, "count=%d" % r1.count(CLAUSE))
ck("X1c CTRL a corrupted OLD (space dropped after the comma) does not match",
   r1.count(OLD.replace(rb"\), with the", rb"\),with the", 1)) == 0)

print("\n== X2  perform the edit ==")
post = r1.replace(OLD, NEW, 1)
i = r1.index(OLD)
ck("X2a byte accounting len(post) == len(r1) - len(OLD) + len(NEW)",
   len(post) == len(r1) - len(OLD) + len(NEW),
   "%d - %d + %d = %d" % (len(r1), len(OLD), len(NEW), len(post)))
ck("X2b OLD absent from post; NEW present exactly once",
   OLD not in post and post.count(NEW) == 1)
ck("X2c post == r1[:i] + NEW + r1[i+len(OLD):] (independent slice recomputation)",
   post == r1[:i] + NEW + r1[i + len(OLD):])
ck("X2d content equivalence: ws_norm(post) == ws_norm(r1 with CLAUSE deleted)",
   ws_norm(post) == ws_norm(r1.replace(CLAUSE, b"", 1)),
   "the reflow introduces no content change; the clause is the only content deletion")
ck("X2e CTRL ws_norm(post) != ws_norm(r1) (the false content is gone; detector distinguishes)",
   ws_norm(post) != ws_norm(r1))
mutant = post.replace(NEW, OLD, 1)
ck("X2f CTRL the clause-restored mutant reproduces r1 content exactly (ws_norm mutant == ws_norm r1)",
   ws_norm(mutant) == ws_norm(r1))

print("\n== X3  the false clause is gone; the true statements survive ==")
ck("X3a CTRL the detector FIRES on r1 (the false clause is present there)",
   r1.count(FORBIDDEN) == 1, "count=%d" % r1.count(FORBIDDEN))
ck("X3b the detector does NOT fire on r2 (FORBIDDEN absent)", FORBIDDEN not in post)
ck("X3c CTRL the detector FIRES on the clause-restored mutant (guard has teeth)",
   mutant.count(FORBIDDEN) == 1)
ck("X3d the true first clause survives exactly once",
   post.count(rb"reduces to the weighted Laplacian") == 1)
ck("X3e the payload's own R5 (the true kernel statement, D_X on gauge directions) is untouched",
   post.count(rb"it vanishes for a Darboux") == 1 and r1.count(rb"it vanishes for a Darboux") == 1)
ck("X3f the boundedness/scope sentence is untouched",
   post.count(rb"state-of-the-Gaussian-action paragraph leaves") == 1
   and post.endswith(b"PROGRAMME CONDITIONAL."))

print("\n== X4  hygiene of the edited source (LF convention, matching the pinned r1 source) ==")
ck("X4a pure LF: 0 CR bytes (the kit normalizes to CRLF at splice time)", b"\r" not in post)
ck("X4b no BOM", not post.startswith(b"\xef\xbb\xbf"))
ck("X4c ASCII only", all(c < 128 for c in post))
ck("X4d ends with the closer, no trailing newline (r1 convention)",
   post.endswith(b"PROGRAMME CONDITIONAL.") and not post.endswith(b"\n"))
ck("X4e starts with \\paragraph{", post.startswith(b"\\paragraph{"))
ck("X4f line count unchanged: 3-line window replaced by 3-line window",
   post.count(b"\n") == r1.count(b"\n") == 101,
   "%d -> %d" % (r1.count(b"\n"), post.count(b"\n")))
ck("X4g every source line <= 80 characters (r1 file convention)",
   max(len(x) for x in post.split(b"\n")) <= 80,
   "max %d" % max(len(x) for x in post.split(b"\n")))
ck("X4h no trailing whitespace on any line", re.search(rb"[ \t]\n", post) is None)
ck("X4i inline math balanced per line (allow_inline_split=False convention)",
   all(ln.count(b"\\(") == ln.count(b"\\)") for ln in post.split(b"\n")))
ck("X4j no \\label and no \\cite", b"\\label{" not in post and b"\\cite" not in post)
ck("X4k display balance", post.count(b"\\[") == post.count(b"\]"),
   "%d / %d" % (post.count(b"\\["), post.count(b"\]")))
ck("X4l exactly one \\ref{ass:dictionary} (the single pre-existing ref)",
   post.count(b"\\ref{ass:dictionary}") == 1)

print("\n== X5  right-margin discipline (the edit shortens; nothing lengthens) ==")
inline = re.findall(rb"\\\((.*?)\\\)", post, re.S)
ck("X5a the longest inline math body is under max_inline=90",
   max((len(x) for x in inline), default=0) <= 90,
   "max inline body %d B" % max((len(x) for x in inline), default=0))
ck("X5b the edited window is strictly shorter than the r1 window (pure deletion + reflow)",
   sum(len(x) for x in post.split(b"\n")[29:32]) < sum(len(x) for x in r1.split(b"\n")[29:32]),
   "%d -> %d" % (sum(len(x) for x in r1.split(b"\n")[29:32]),
                 sum(len(x) for x in post.split(b"\n")[29:32])))
ck("X5c no inline math body is split across lines in the window",
   all(ln.count(b"\\(") == ln.count(b"\\)") for ln in post.split(b"\n")[29:32]))

print("\n== X6  escape survival of the edit (item-144 guard, computed delta + teeth) ==")
got = cmd_delta(r1, post)
ck("X6a backslash-command delta equals {} exactly (the clause carries no commands; the reflow adds none)",
   got == {}, "got %r" % (got,))
corrupt = post.replace(rb"\(\epsilon\), exactly:", rb"(epsilon), exactly:", 1)
ck("X6b CTRL an eaten backslash in the window changes the delta (detector has teeth)",
   cmd_delta(r1, corrupt) != {}, "corrupt delta %r" % (cmd_delta(r1, corrupt),))

print("\n== X7  artifact on disk ==")
if "--write" in sys.argv:
    open(DST, "wb").write(post)
    ck("X7a the written file equals the computed bytes", open(DST, "rb").read() == post)
    print("r1 sha1 %s  %d B  (input pin)" % (sha1(r1), len(r1)))
    print("r2 sha1 %s  %d B  LF=%d" % (sha1(post), len(post), post.count(b"\n")))
    print("wrote %s" % DST)
elif os.path.exists(DST):
    disk = open(DST, "rb").read()
    ck("X7a payload_src_346_r2.tex on disk equals the computed bytes", disk == post,
       "disk sha1 %s" % sha1(disk))
    print("r1 sha1 %s  %d B  (input pin)" % (sha1(r1), len(r1)))
    print("r2 sha1 %s  %d B  LF=%d (on disk)" % (sha1(disk), len(disk), disk.count(b"\n")))
else:
    ck("X7a payload_src_346_r2.tex exists (run with --write to create it)", False,
       "file absent; verify-only mode")

if FAILS:
    print("\nFAILURES (%d of %d): %r" % (len(FAILS), N[0], FAILS))
else:
    print("\nALL CHECKS PASS (%d checks)" % N[0])
print("EXIT %d" % (1 if FAILS else 0))
sys.exit(1 if FAILS else 0)