# make_payload_345_r1.py -- proposal 345-momenta-state-centre-beyond-first-order, round 1
#
# Builds the round-1 payload for chapters/appH-microscopic-proofs.tex:
#   * pins PRE by sha1 and length (the post-344 integration pin: the 344 every-order
#     dressed-symbol-and-cut paragraph is already in the tree, so this beyond-first-order
#     momenta/slice/density/flux/cut-extraction paragraph is spliced after it and before
#     the Problem-A "Missing step.");
#   * runs the payload-kit self-test (every guard + injected positive control);
#   * loads payload_src_345_r1.tex, normalizes to CRLF, and checks the
#     backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with positive controls (they must all FIRE);
#   * splices the payload before the unique two-line "Missing step." anchor
#     (stem + first body line; the stem alone occurs nine times in appH);
#   * writes the spliced file for the out-of-repo compile certificate and
#     reports PRE/INS/POST with POST recomputed by slicing.
#
# Run from the repository root:
#   python -I proposals/345-momenta-state-centre-beyond-first-order/make_payload_345_r1.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

# PRE pin: current tree state (344 already integrated; current == the post-344 tree).
# Re-hashed 2026-12-31 against the live tree: 1847715 B, 11344 CRLF, 0 bare LF/CR.
PRE_SHA1 = "30f44f5f148ff222ca9ffe6156f280194557d798"
PRE_LEN = 1847715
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
src = open(os.path.join(ROOT, "proposals", "345-momenta-state-centre-beyond-first-order",
                        "payload_src_345_r1.tex"), "rb").read()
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
    closer_token=b"beyond-first-order data paragraph leaves",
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
out = os.path.join(ROOT, "proposals", "345-momenta-state-centre-beyond-first-order",
                   "appH-spliced-345-r1.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B)" % (out, len(post)))
print("GENERATE OK")