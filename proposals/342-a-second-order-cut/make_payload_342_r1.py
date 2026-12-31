# make_payload_342_r1.py -- proposal 342-a-second-order-cut, round 1
#
# Builds the round-1 payload for chapters/appH-microscopic-proofs.tex:
#   * pins PRE by sha1 and length (the post-341 integration pin: the 341
#     operator-identity paragraph is already in the tree, so the second-order
#     cut paragraph is spliced after it and before the Problem-A "Missing step.");
#   * runs the payload-kit self-test (every guard + injected positive control);
#   * loads payload_src_342_r1.tex, normalizes to CRLF, and checks the
#     backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with positive controls (they must all FIRE);
#   * splices the payload before the unique two-line "Missing step." anchor
#     (stem + first body line; the stem alone occurs nine times in appH);
#   * writes the spliced file for the out-of-repo compile certificate and
#     reports PRE/INS/POST with POST recomputed by slicing.
#
# Run from the repository root:
#   python -I proposals/342-a-second-order-cut/make_payload_342_r1.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

# PRE pin: current tree state (341 already integrated). Re-hashed 2026-12-31.
PRE_SHA1 = "acc516e794a51139d61d240848982612eb60e75d"
PRE_LEN = 1835788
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
src = open(os.path.join(ROOT, "proposals", "342-a-second-order-cut",
                        "payload_src_342_r1.tex"), "rb").read()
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
    closer_token=b"This second-order cut determination leaves Problem~A",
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
out = os.path.join(ROOT, "proposals", "342-a-second-order-cut",
                   "appH-spliced-342-r1.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B)" % (out, len(post)))
print("GENERATE OK")