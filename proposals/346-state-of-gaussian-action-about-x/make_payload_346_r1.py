# make_payload_346_r1.py -- proposal 346-state-of-gaussian-action-about-x, round 1
#
# Builds the round-1 payload for chapters/appH-microscopic-proofs.tex:
#   * pins PRE by sha1 and length (the post-345 integration pin: the 345
#     beyond-first-order momenta/slice/density/flux/cut paragraph is already in
#     the tree, so this state-of-the-Gaussian-action / kernel Q_X paragraph is
#     spliced after it and before the Problem-A "Missing step.");
#   * runs the payload-kit self-test (every guard + injected positive control);
#   * loads payload_src_346_r1.tex, normalizes to CRLF, and checks the
#     backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with positive controls (they must all FIRE);
#   * splices the payload before the unique two-line "Missing step." anchor
#     (stem + first body line; the stem alone occurs many times in appH);
#   * writes the spliced file for the out-of-repo compile certificate and
#     reports PRE/INS/POST with POST recomputed by slicing.
#
# Run from the repository root:
#   python -I proposals/346-state-of-gaussian-action-about-x/make_payload_346_r1.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

# PRE pin: current tree state (345 already integrated; current == the post-345 tree).
# Re-hashed 2026-12-31 against the live tree: 1854298 B, 11468 CRLF, 0 bare LF, no BOM.
PRE_SHA1 = "3254a1a4e25bb9b0fe9a03922bc2403126744d1b"
PRE_LEN = 1854298
REL = "chapters/appH-microscopic-proofs.tex"
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")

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
src = open(os.path.join(ROOT, "proposals", "346-state-of-gaussian-action-about-x",
                        "payload_src_346_r1.tex"), "rb").read()
payload = pk.to_crlf_payload(src)
print("\n== payload ==")
print("INS sha1 %s  %d B  CRLF=%d" % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))

# 3. backslash-survival guard (item 144).
diff = pk.escape_survival(src, payload)
assert diff == {}, "escape survival: %r" % diff
print("escape-survival: OK (backslash multiset identical)")

# 4. guards + positive controls
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"state-of-the-Gaussian-action paragraph leaves",
    ascii_only=True,
    max_inline=90,
)
print("\n== payload guards + controls ==")
pk.check_payload(payload, cfg)

# 5. splice
print("\n== splice ==")
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

# 6. write the spliced file for the compile certificate
out = os.path.join(ROOT, "proposals", "346-state-of-gaussian-action-about-x",
                   "appH-spliced-346-r1.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B)" % (out, len(post)))
print("GENERATE OK")