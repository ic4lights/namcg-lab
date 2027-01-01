# make_payload_344_r2.py -- proposal 344-every-order-dressed-symbol-cut, round 2
#
# Round-2 generator. Identical to make_payload_344_r1.py except that it loads the ROUND-2
# payload source (payload_src_344_r2.tex), which differs from round 1 in exactly one place:
# the 343-corroboration display, a verbatim duplicate of the already-integrated appH L3894,
# is replaced by the coefficient-wise identity theta_0^{alpha beta} partial_alpha partial_beta
# s_n^mu = 0, n >= 1 (gatekeeper review-r1, Finding 2, "Corrected snippet - Finding 2"). The
# round-1 files are preserved untouched; the superseded round-1 hashes are recorded in
# proposal-r2.md, Decisions Taken.
#
# Builds the round-2 payload for chapters/appH-microscopic-proofs.tex:
#   * pins PRE by sha1 and length (the post-343 integration pin: the 342 second-order
#     cut paragraph and the 343 second-order dressed-derivative paragraph are already
#     in the tree, so this every-order formal-continuation paragraph is spliced after
#     them and before the Problem-A "Missing step.");
#   * runs the payload-kit self-test (every guard + injected positive control);
#   * loads payload_src_344_r2.tex, normalizes to CRLF, and checks the
#     backslash-survival multiset (item-144 escape-eating guard);
#   * runs the round-2 duplication guard on the appH L3894 display, with a live positive
#     control (the round-1 payload must fire it);
#   * runs check_payload with positive controls (they must all FIRE);
#   * splices the payload before the unique two-line "Missing step." anchor
#     (stem + first body line; the stem alone occurs nine times in appH);
#   * writes the spliced file for the out-of-repo compile certificate and
#     reports PRE/INS/POST with POST recomputed by slicing.
#
# Run from the repository root:
#   python -I proposals/344-every-order-dressed-symbol-cut/make_payload_344_r2.py
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

HERE = os.path.join(ROOT, "proposals", "344-every-order-dressed-symbol-cut")

# PRE pin: current tree state (342 and 343 already integrated; current == the tree the
# 343 certificate was run against). Re-hashed 2026-12-31 against the live tree, and again
# at the start of round 2 (unchanged: HEAD a3ed08d, chapters/ clean).
PRE_SHA1 = "a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d"
PRE_LEN = 1841813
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
src = open(os.path.join(HERE, "payload_src_344_r2.tex"), "rb").read()
payload = pk.to_crlf_payload(src)
print("\n== payload ==")
print("INS sha1 %s  %d B  CRLF=%d" % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))
print("INS == source bytes (already canonical CRLF): %s" % (payload == src,))

# 3. backslash-survival guard (item 144).
diff = pk.escape_survival(src, payload)
assert diff == {}, "escape survival: %r" % diff
print("escape-survival: OK (backslash multiset identical)")

# 4. round-2 duplication guard (review-r1 Finding 2), with a live positive control.
DUP = b"\\[\\operatorname{div}X_\\epsilon^\\mu="
NEW = b"\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1,\\]"
assert DUP not in payload, "payload re-records the appH L3894 display (Finding 2)"
assert payload.count(NEW) == 1, "coefficient-wise display missing or duplicated"
r1src = open(os.path.join(HERE, "payload_src_344_r1.tex"), "rb").read()
assert DUP in r1src, "CTRL dead: the round-1 payload does not carry the duplicate"
print("duplication guard: OK (appH L3894 display absent; coefficient-wise form present;")
print("                   CTRL fired on the round-1 payload)")

# 5. guards + positive controls
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"formal continuation leaves",
    ascii_only=True,
    max_inline=90,
)
print("\n== payload guards + controls ==")
pk.check_payload(payload, cfg)

# 6. splice
print("\n== splice ==")
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

# 7. write the spliced file for the compile certificate
out = os.path.join(HERE, "appH-spliced-344-r2.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B)" % (out, len(post)))
print("GENERATE OK")