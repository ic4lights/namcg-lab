# make_payload_341_r1.py -- proposal 341-a-second-order-operator-identity, round 1
#
# Builds the round-1 payload for chapters/appH-microscopic-proofs.tex:
#   * pins PRE by sha1 and length (the post-340 integration pin);
#   * runs the payload-kit self-test (every guard + injected positive control);
#   * loads payload_src_341_r1.tex, normalizes to CRLF, and checks the
#     backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with positive controls (they must all FIRE);
#   * splices the payload before the unique two-line "Missing step." anchor
#     (stem + first body line; the stem alone occurs twice, at L3782 and L3843);
#   * writes the spliced file for the out-of-repo compile certificate and
#     reports PRE/INS/POST with POST recomputed by slicing.
#
# Run from the repository root:  python -I proposals/341-a-second-order-operator-identity/make_payload_341_r1.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

PRE_SHA1 = "cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d"
PRE_LEN = 1832117
REL = "chapters/appH-microscopic-proofs.tex"
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")

# 0. kit self-test on synthetic bytes (no repository file touched): every guard
#    and every injected positive control is exercised here first.
print("== kit selftest ==")
pk.selftest()

# 1. pin PRE
print("\n== PRE pin ==")
pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print("PRE sha1 %s  %d B  -- pin OK" % (pk.sha1(pre), len(pre)))

# 2. payload source -> CRLF payload
src = open(os.path.join(ROOT, "proposals", "341-a-second-order-operator-identity",
                        "payload_src_341_r1.tex"), "rb").read()
payload = pk.to_crlf_payload(src)
print("\n== payload ==")
print("INS sha1 %s  %d B  CRLF=%d" % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))

# 3. backslash-survival guard (item 144): the backslash-command multiset of the
#    source must equal that of the payload (to_crlf changes line endings only).
diff = pk.escape_survival(src, payload)
assert diff == {}, "escape survival: %r" % diff
print("escape-survival: OK (backslash multiset identical)")

# 4. guards + positive controls
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"This operator determination leaves Problem~A",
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
out = os.path.join(ROOT, "proposals", "341-a-second-order-operator-identity",
                   "appH-spliced-341-r1.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B)" % (out, len(post)))
print("GENERATE OK")