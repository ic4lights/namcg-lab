"""Item 223 r1 splice: the insert-only smooth-class coupling-step paragraph, plus the minimal
coherence fix to the one item-222 clause the new paragraph supersedes.

Two edits, both minimal and byte-accounted:
  (1) INSERT-ONLY payload (payload_src_r1.tex, CRLF-normalised) spliced immediately before the
      unique anchor (the Order-LUV^2 "locality of the coupling" paragraph, appH L2752), i.e. after
      the item-222 paragraph.  This is the main deliverable: the smooth-class coupling step (Claim 8)
      and its scoped P_*-uniqueness corollary.
  (2) COHERENCE FIX (replace_once): the item-222 clause "the extension of the coupling step to
      general smooth profiles remains open" (appH L2747) is rendered stale by edit (1); it is
      replaced by a pointer to the following paragraph.  OLD occurs exactly once (asserted).  If the
      gatekeeper rejects (2), (1) stands alone and this clause is flagged stale in the proposal.

Guards: payload_kit hygiene + positive controls; four record-preservation token pins (each exactly
once) with manual teeth for tokens 2..4; three overclaim extra_forbidden guards with manual teeth.
PRE pin b6d697076f51e6e6b81398ef95b9e05788fb112e / 1342909 B; status count 19 -> 20; CRLF additive,
no bare LF, no BOM.  Run from the repository root:
    python proposals/223-b-pstar-smooth-class-claim8/splice223_r1.py
Writes proposals/223-b-pstar-smooth-class-claim8/appH-spliced-r1.tex (for the compile certificate).
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

PRE_SHA = 'b6d697076f51e6e6b81398ef95b9e05788fb112e'
PRE_LEN = 1342909
STATUS = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
OLD_222 = b'the extension of the coupling step to general smooth profiles remains open'
NEW_222 = b'the extension of the coupling step to general smooth profiles is established in the following paragraph'
ANCHOR_PREFIX = b'locality of the coupling on the replica cover'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)

# --- locate the unique anchor line programmatically (no transcription of the full title) ---
lines = pre.split(b'\r\n')
cand = [i for i, ln in enumerate(lines) if ANCHOR_PREFIX in ln and ln.startswith(b'\\paragraph{')]
assert len(cand) == 1, 'anchor-prefix line count = %d' % len(cand)
ANCHOR = lines[cand[0]]
assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
# the anchor must be preceded by a CRLF blank line (splice_before requires it)
i_anchor = pre.index(ANCHOR)
assert pre[i_anchor - 4:i_anchor] == b'\r\n\r\n', 'anchor not preceded by a blank line'

assert pre.count(OLD_222) == 1, 'OLD_222 occurs %d times' % pre.count(OLD_222)
assert pre.count(STATUS) == 19, 'PRE status count = %d (expected 19)' % pre.count(STATUS)

# --- payload ---
payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
assert payload.startswith(b'\\paragraph{')
assert payload.endswith(b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n')

cfg = pk.GuardConfig(
    closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
    closer_token=b'Problem~B remains open',
    token_counts={
        b'at the computed degrees of polynomial profiles': 1,   # per-degree record preserved
        b'remains scoped to formal profiles': 1,                # formal-profile record preserved
        b'Osterwalder-Schrader reconstruction': 1,              # input (I) stated
        b'with the regularity hypothesis': 1,                   # smooth-class result marked conditional
    },
    extra_forbidden=[
        (b'overclaim-regularity-dropped',
         rb'(?i)(holds?|forced|established)\s+(for|to)\s+(arbitrary|any)\s+(smooth\s+)?profiles?'),
        (b'overclaim-without-regularity',
         rb'(?i)without\s+(the\s+)?regularity\s+hypothesis'),
        (b'overclaim-per-degree-unconditional',
         rb'(?i)(at|for|through)\s+(every|any|all)\s+(profile\s+)?degrees?\b'),
    ],
)
pk.check_payload(payload, cfg)   # standard guards + kit positive controls (incl. first-token control)

# --- manual teeth for token pins 2..4 (pk auto-controls only the first token) ---
toks = list(cfg.token_counts.keys())
for tok in toks[1:]:
    dup = payload.replace(tok, tok + b' ' + tok, 1)
    assert ('token-count:' + tok.decode('latin-1')) in pk.guards(dup, cfg), \
        'token control DEAD: %s' % tok.decode('latin-1')
    print('CTRL-token FIRED %s' % tok.decode('latin-1'))

# --- manual teeth for the three overclaim extra_forbidden guards ---
def _inject(p, s):
    i = p.find(b' ', min(12, max(len(p) - 1, 0)))
    return p[:i] + s + p[i:]

fc = {
    b'overclaim-regularity-dropped': _inject(payload, b' the coupling step holds for arbitrary smooth profiles'),
    b'overclaim-without-regularity': _inject(payload, b' without the regularity hypothesis'),
    b'overclaim-per-degree-unconditional': _inject(payload, b' at every degree'),
}
for name, mut in fc.items():
    assert name in pk.guards(mut, cfg), 'forbidden control DEAD: %s' % name.decode('latin-1')
    print('CTRL-%s FIRED' % name.decode('latin-1'))

# --- backslash-survival guard (item 144): payload must not corrupt backslash commands ---
diff = pk.escape_survival(payload, payload)
assert diff == {}, 'escape-survival diff: %r' % diff

# --- edit (2): coherence fix to the stale item-222 clause ---
mid = pk.replace_once(pre, OLD_222, NEW_222)
assert mid.count(NEW_222) == 1
assert mid.count(OLD_222) == 0

# --- edit (1): insert-only payload before the anchor ---
post = pk.splice_before(mid, ANCHOR, payload)

# --- POST accounting ---
assert post.count(STATUS) == 20, 'POST status count = %d (expected 20)' % post.count(STATUS)
assert not post.startswith(b'\xef\xbb\xbf'), 'BOM present'
assert post.count(b'\n') == post.count(b'\r\n'), 'bare LF introduced'
assert len(post) == len(pre) + len(payload) + (len(NEW_222) - len(OLD_222)), \
    'byte accounting: %d != %d + %d + %d' % (len(post), len(pre), len(payload), len(NEW_222) - len(OLD_222))
assert post.count(ANCHOR) == 1 and post.count(payload) == 1

out = os.path.join(HERE, 'appH-spliced-r1.tex')
with open(out, 'wb') as f:
    f.write(post)

pk.splice_report(pre, payload, post, ANCHOR)
print('PRE  sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s  %d B  (written to appH-spliced-r1.tex)' % (pk.sha1(post), len(post)))
print('INS  sha1 %s  %d B' % (pk.sha1(payload), len(payload)))
print('OLD_222 -> NEW_222 delta %+d B' % (len(NEW_222) - len(OLD_222)))
print('SPlice223_r1 OK')