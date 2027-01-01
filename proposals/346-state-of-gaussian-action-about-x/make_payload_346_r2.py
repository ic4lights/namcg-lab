# make_payload_346_r2.py -- proposal 346-state-of-gaussian-action-about-x, round 2
#
# Round-2 generator. Identical to make_payload_346_r1.py except that it loads the ROUND-2
# payload source (payload_src_346_r2.tex), which differs from round 1 in exactly one place
# (gatekeeper review-r1, Finding 1, "Corrected snippet", option (a) -- minimal deletion,
# the gatekeeper's recommended disposition): the false clause ", with the gauge directions
# in its kernel" attached to the P_X weighted-Laplacian reduction is deleted. The true
# kernel statement (gauge directions lie in the kernel of the recorded S_2 operator D_X,
# appH L1365/L2358) is untouched: it is recorded in the corpus and, inside this payload,
# by the R5 gauge-variation identity ("it vanishes for a Darboux tuple"). The edit is
# performed by apply_346_r2_payload_edit.py (35 checks, all controls fired); the round-1
# files are preserved untouched and their hashes are recorded in proposal-r2.md.
#
# Builds the round-2 payload for chapters/appH-microscopic-proofs.tex:
#   * pins PRE by sha1 and length (the post-345 integration pin: the 345
#     beyond-first-order momenta/slice/density/flux/cut paragraph is already in
#     the tree, so this state-of-the-Gaussian-action / kernel Q_X paragraph is
#     spliced after it and before the Problem-A "Missing step."); the r1 payload was
#     NOT integrated, so PRE is unchanged from round 1 (re-verified live, abort on mismatch);
#   * runs the payload-kit self-test (every guard + injected positive control);
#   * loads payload_src_346_r2.tex, normalizes to CRLF, and checks the
#     backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with positive controls (they must all FIRE), plus a round-2
#     false-kernel-clause guard whose positive control FIRES on the round-1 payload
#     (whose only guard failure is then exactly that clause);
#   * splices the payload before the unique two-line "Missing step." anchor
#     (stem + first body line; the stem alone occurs many times in appH);
#   * writes the spliced file for the out-of-repo compile certificate and
#     reports PRE/INS/POST with POST recomputed by slicing.
#
# Run from the repository root:
#   python -I proposals/346-state-of-gaussian-action-about-x/make_payload_346_r2.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

HERE = os.path.join(ROOT, "proposals", "346-state-of-gaussian-action-about-x")

# PRE pin: current tree state (unchanged from round 1 -- the r1 payload was not integrated;
# re-verified live at the start of round 2: 1854298 B, sha1 below, 11468 CRLF, 0 bare LF, no BOM).
PRE_SHA1 = "3254a1a4e25bb9b0fe9a03922bc2403126744d1b"
PRE_LEN = 1854298
REL = "chapters/appH-microscopic-proofs.tex"
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")

# Round-2 guard: the refuted clause must not occur in the payload (review-r1 Finding 1).
FORBIDDEN = rb"gauge directions in its kernel"

# 0. kit self-test on synthetic bytes (no repository file touched).
print("== kit selftest ==")
pk.selftest()

# 1. pin PRE
print("\n== PRE pin ==")
pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print("PRE sha1 %s  %d B  -- pin OK" % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1, "anchor not unique in PRE"
i = pre.index(ANCHOR)
assert pre[i - 4:i] == b"\r\n\r\n", "anchor not preceded by a CRLF blank line"
print("anchor unique; PRE line %d; preceded by blank line" % pk.line_of(pre, i))

# 2. payload source -> CRLF payload
src = open(os.path.join(HERE, "payload_src_346_r2.tex"), "rb").read()
payload = pk.to_crlf_payload(src)
print("\n== payload ==")
print("source sha1 %s  %d B (LF)" % (pk.sha1(src), len(src)))
print("INS sha1 %s  %d B  CRLF=%d" % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))

# 3. backslash-survival guard (item 144).
diff = pk.escape_survival(src, payload)
assert diff == {}, "escape survival: %r" % diff
print("escape-survival: OK (backslash multiset identical)")

# 4. guards + positive controls, plus the round-2 false-kernel-clause guard.
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"state-of-the-Gaussian-action paragraph leaves",
    ascii_only=True,
    max_inline=90,
    extra_forbidden=[("false-kernel-clause", FORBIDDEN)],
)
# check_payload would initialize cfg.labels itself; initialize it here so the direct
# guards() control call below sees the real chapter label set (empty set would flag
# every \ref, including the payload's legitimate ass:dictionary).
cfg.labels = pk.chapter_labels()
print("\n== payload guards + controls ==")
bad_r2 = pk.guards(payload, cfg)
assert bad_r2 == [], "r2 payload guards: %r" % bad_r2
# Positive control for the round-2 guard (the kit's control set does not mutate for
# extra_forbidden): the SAME config must flag the round-1 payload, whose only guard
# failure is then exactly the false clause.
src_r1 = open(os.path.join(HERE, "payload_src_346_r1.tex"), "rb").read()
payload_r1 = pk.to_crlf_payload(src_r1)
bad_r1 = pk.guards(payload_r1, cfg)
assert bad_r1 == ["false-kernel-clause"], "CTRL false-kernel-clause not the sole r1 failure: %r" % bad_r1
print("CTRL-FIRED false-kernel-clause (the r1 payload's only guard failure is the false clause: %r;"
      " r2 payload fully clean)" % (bad_r1,))
pk.check_payload(payload, cfg)

# 5. splice
print("\n== splice ==")
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

# 6. write the spliced file for the compile certificate
out = os.path.join(HERE, "appH-spliced-346-r2.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B)" % (out, len(post)))
print("GENERATE OK")