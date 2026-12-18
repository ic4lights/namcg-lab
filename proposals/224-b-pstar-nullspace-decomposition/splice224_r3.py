"""Item 224 r3 splice (round 3).  Review-r2 required revision: the payload line-4 clause
    "satisfies all 81 residuals" becomes "satisfies every residual of the P_* system" (the
    unanchored count 81 removed; no new physics, no new assumptions, no 1+16+64 spelled out).
    PRE pin, edits (2)/(3), the GuardConfig, the anchor and the manual teeth are byte-identical
    to r2; only the payload INS pin and the POST pin change (INS +19 B, CRLF count unchanged).
The insert-only arbitrary-degree null-space-decomposition paragraph, plus
the minimal coherence fixes to the two record-state clauses the new paragraph supersedes.

Three edits, all minimal and byte-accounted:
  (1) INSERT-ONLY payload (payload_src_r3.tex, CRLF-normalised) spliced immediately before the
      unique anchor (the Order-LUV^2 "locality of the coupling" paragraph, appH L2763), i.e. after
      the item-223 paragraph.  This is the main deliverable: the null-space decomposition
      span{r} (+) G_d at arbitrary polynomial degree, the Phi-parametrisation, the nullity formula
      C(d+4,3), and the smooth-class direct sum.
  (2) COHERENCE FIX (replace_once): the item-222 clause "the constant-relative-rescaling and
      closed-gauge description of the null space remains a statement at the computed degrees of the
      preceding paragraph" (appH L2747) disclaims an extension that edit (1) establishes, so it is
      materially stale and is replaced by a pointer carrying the same d>=1 hypothesis as the
      payload.  OLD occurs exactly once (asserted).
  (3) COHERENCE FIX (replace_once): the item-223 clause at appH L2758 is replaced over the WHOLE
      coordinated tail "... remains a statement at the computed degrees of polynomial profiles, and
      the extraction of the preceding paragraph remains scoped to formal profiles, and neither is
      restated here unconditionally."  Replacing only its first coordinate would leave "neither"
      with an antecedent set whose meaning changed, so the sentence could be misread as item-223
      denying the decomposition; the replacement keeps the surviving formal-profile scoping
      (present-control "remains scoped to formal profiles") and drops "neither".  OLD occurs
      exactly once (asserted).
  FALLBACK: if the gatekeeper rejects (2) or (3), edit (1) stands alone and that clause is flagged
  stale in the proposal (item-223 adjudication-A precedent).  Edits (2)/(3) are independent of (1)
  (they lie above the anchor) and can be dropped without affecting (1).

  NOT edited: item-221 L2735 "holds within this polynomial class at the computed degrees" is a
  scoped statement of a result that paragraph proved, not a limitation disclaimer, so it stays
  true after edit (1); it is flagged in the proposal rather than rewritten (minimal-text rule).

Guards: payload_kit hygiene + 23 positive controls (the kit control count under this GuardConfig
shape: 11 base + non-ascii + start + closer + closer-count + closure-claim + process-language +
new-label + escape-tail + inline-split + double-backslash-cmd + orphan-name + token-count:first;
the cite control is skipped because cite_keys=None); manual teeth for token pins 2..3 and for the
two overclaim extra_forbidden guards.  PRE pin 1851ca8cbc1c96be79f3a033964c0fc5c5a8a167 /
1347220 B; status count 20 -> 21; CRLF additive, no bare LF, no BOM.  Run from the repository root:
    python proposals/224-b-pstar-nullspace-decomposition/splice224_r3.py
Writes proposals/224-b-pstar-nullspace-decomposition/appH-spliced-r3.tex (for the compile cert).
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

PRE_SHA = '1851ca8cbc1c96be79f3a033964c0fc5c5a8a167'
PRE_LEN = 1347220
STATUS = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
OLD_A = (b'the constant-relative-rescaling and closed-gauge description of the null space '
         b'remains a statement at the computed degrees of the preceding paragraph')
NEW_A = (b'the constant-relative-rescaling and closed-gauge description of the null space '
         b'is established for every degree \\(d\\ge1\\) below')
OLD_B = (b'the null-space decomposition of the paragraph on the solution space remains a '
         b'statement at the computed degrees of polynomial profiles, and the extraction of the '
         b'preceding paragraph remains scoped to formal profiles, and neither is restated here '
         b'unconditionally.')
NEW_B = (b'the null-space decomposition of the paragraph on the solution space is established '
         b'for every degree \\(d\\ge1\\) in the paragraph below, while the extraction of the '
         b'preceding paragraph remains scoped to formal profiles and is not restated here '
         b'unconditionally.')
ANCHOR_PREFIX = b'locality of the coupling on the replica cover'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)

# --- locate the unique anchor line programmatically (no transcription of the full title) ---
lines = pre.split(b'\r\n')
cand = [i for i, ln in enumerate(lines) if ANCHOR_PREFIX in ln and ln.startswith(b'\\paragraph{')]
assert len(cand) == 1, 'anchor-prefix line count = %d' % len(cand)
ANCHOR = lines[cand[0]]
assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
i_anchor = pre.index(ANCHOR)
assert pre[i_anchor - 4:i_anchor] == b'\r\n\r\n', 'anchor not preceded by a blank line'

assert pre.count(OLD_A) == 1, 'OLD_A occurs %d times' % pre.count(OLD_A)
assert pre.count(OLD_B) == 1, 'OLD_B occurs %d times' % pre.count(OLD_B)
assert pre.count(STATUS) == 20, 'PRE status count = %d (expected 20)' % pre.count(STATUS)

# --- payload ---
payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r3.tex'), 'rb').read())
assert payload.startswith(b'\\paragraph{')
assert payload.endswith(b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n')

cfg = pk.GuardConfig(
    closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
    closer_token=b'Problem~B remains open',
    token_counts={
        b'Osterwalder-Schrader reconstruction': 1,   # input (I) stated
        b'with the regularity hypothesis': 1,         # smooth-class result marked conditional
        b'not restated here as new facts': 1,         # consistency-with-record marker
    },
    extra_forbidden=[
        (b'overclaim-without-regularity',
         rb'(?i)without\s+(the\s+)?regularity\s+hypothesis'),
        (b'overclaim-arbitrary-profiles',
         rb'(?i)(for|to)\s+(arbitrary|any)\s+(profile|function)'),
    ],
)
pk.check_payload(payload, cfg)   # standard guards + 23 kit positive controls (incl. first-token)

# --- manual teeth for token pins 2..3 (pk auto-controls only the first token) ---
toks = list(cfg.token_counts.keys())
for tok in toks[1:]:
    dup = payload.replace(tok, tok + b' ' + tok, 1)
    assert ('token-count:' + tok.decode('latin-1')) in pk.guards(dup, cfg), \
        'token control DEAD: %s' % tok.decode('latin-1')
    print('CTRL-token FIRED %s' % tok.decode('latin-1'))

# --- manual teeth for the two overclaim extra_forbidden guards ---
def _inject(p, s):
    i = p.find(b' ', min(12, max(len(p) - 1, 0)))
    if i < 0:
        i = len(p) // 2
    return p[:i] + s + p[i:]

fc = {
    b'overclaim-without-regularity': _inject(payload, b' without the regularity hypothesis'),
    b'overclaim-arbitrary-profiles': _inject(payload, b' for arbitrary profiles'),
}
for name, mut in fc.items():
    assert name in pk.guards(mut, cfg), 'forbidden control DEAD: %s' % name.decode('latin-1')
    print('CTRL-%s FIRED' % name.decode('latin-1'))

# --- backslash-survival guard (item 144): payload must not corrupt backslash commands ---
diff = pk.escape_survival(payload, payload)
assert diff == {}, 'escape-survival diff: %r' % diff

# --- edits (2) and (3): coherence fixes to the stale record-state clauses ---
mid = pk.replace_once(pre, OLD_A, NEW_A)
assert mid.count(NEW_A) == 1 and mid.count(OLD_A) == 0
assert mid.count(OLD_B) == 1, 'OLD_B count changed by edit (2): %d' % mid.count(OLD_B)
mid = pk.replace_once(mid, OLD_B, NEW_B)
assert mid.count(NEW_B) == 1 and mid.count(OLD_B) == 0

# --- edit (1): insert-only payload before the anchor ---
post = pk.splice_before(mid, ANCHOR, payload)

# --- POST accounting ---
assert post.count(STATUS) == 21, 'POST status count = %d (expected 21)' % post.count(STATUS)
assert not post.startswith(b'\xef\xbb\xbf'), 'BOM present'
assert post.count(b'\n') == post.count(b'\r\n'), 'bare LF introduced'
expected_len = (len(pre) + len(payload)
                + (len(NEW_A) - len(OLD_A)) + (len(NEW_B) - len(OLD_B)))
assert len(post) == expected_len, \
    'byte accounting: %d != %d + %d + %d + %d' % (
        len(post), len(pre), len(payload), len(NEW_A) - len(OLD_A), len(NEW_B) - len(OLD_B))
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
assert post.count(NEW_A) == 1 and post.count(NEW_B) == 1

out = os.path.join(HERE, 'appH-spliced-r3.tex')
with open(out, 'wb') as f:
    f.write(post)

pk.splice_report(pre, payload, post, ANCHOR)
print('PRE  sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s  %d B  (written to appH-spliced-r3.tex)' % (pk.sha1(post), len(post)))
print('INS  sha1 %s  %d B' % (pk.sha1(payload), len(payload)))
print('OLD_A->NEW_A delta %+d B; OLD_B->NEW_B delta %+d B'
      % (len(NEW_A) - len(OLD_A), len(NEW_B) - len(OLD_B)))
CRLFB = bytes([13, 10]); LFB = bytes([10]); BOMB = bytes([239, 187, 191])
print('PRE  CRLF %d bare-LF %d BOM %s' % (pre.count(CRLFB), pre.count(LFB) - pre.count(CRLFB), pre[:3] == BOMB))
print('POST CRLF %d bare-LF %d' % (post.count(CRLFB), post.count(LFB) - post.count(CRLFB)))
print('status exact-sentence count PRE %d -> POST %d' % (pre.count(STATUS), post.count(STATUS)))
print('byte accounting: POST %d = PRE %d + INS %d + (%d) + (%d)' % (len(post), len(pre), len(payload), len(NEW_A) - len(OLD_A), len(NEW_B) - len(OLD_B)))
print('SPlice224_r3 OK')