"""Item 226 r1 splice (round 1).  INSERT-ONLY: the angular-cohomology-residue / replacement-hypothesis
paragraph, spliced immediately before the unique anchor (the Order-LUV^2 "locality of the coupling"
paragraph, appH L2773), i.e. after the item-224 paragraph (L2763-2772).  No coherence fixes: the
item-223 teeth clause (L2757) and the item-224 conditional smooth analogue (L2768) stay TRUE under
the new result (the new paragraph weakens the hypothesis on the chart minus the axis and records the
angular-class no-go; it does not contradict either record clause), so the minimal-text rule keeps
them untouched (flagged in the proposal, not rewritten).

Guards: payload_kit hygiene + positive controls (the kit control count under this GuardConfig shape:
11 base + non-ascii + start + closer + closer-count + closure-claim + process-language + new-label
+ escape-tail + inline-split + double-backslash-cmd + orphan-name + token-count:first; the cite
control is skipped because cite_keys=None); manual teeth for token pins 2..3 and for the three
overclaim extra_forbidden guards; backslash-survival guard (item 144).  PRE pin
d39752ea2e28b887f800e1f73129dc4c80562bcf / 1350461 B; status count 21 -> 22; CRLF additive, no
bare LF, no BOM.  Run from the repository root:
    python proposals/226-b-pstar-smooth-class-without-regularity/splice226_r1.py
Writes proposals/226-b-pstar-smooth-class-without-regularity/appH-spliced-r1.tex (for the cert).
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

PRE_SHA = 'd39752ea2e28b887f800e1f73129dc4c80562bcf'
PRE_LEN = 1350461
STATUS = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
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

assert pre.count(STATUS) == 21, 'PRE status count = %d (expected 21)' % pre.count(STATUS)

# --- payload ---
payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
assert payload.startswith(b'\\paragraph{')
assert payload.endswith(b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n')

cfg = pk.GuardConfig(
    closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
    closer_token=b'Problem~B remains open',
    token_counts={
        b'Osterwalder-Schrader reconstruction': 1,   # input (I) stated
        b'chart minus the axis': 2,                  # the no-regularity domain stated (title + theorem)
        b'regularity hypothesis': 2,                 # title + the replacement sentence
    },
    extra_forbidden=[
        (b'overclaim-holds-without',
         rb'(?i)(direct sum|null space)[^.]{0,40}(holds|available|true) without'),
        (b'overclaim-arbitrary-profiles',
         rb'(?i)(for|to)\s+(arbitrary|any)\s+(profile|function)'),
        (b'overclaim-unconditional',
         rb'(?i)unconditionally'),
    ],
)
pk.check_payload(payload, cfg)   # standard guards + kit positive controls (incl. first-token)

# --- manual teeth for token pins 2..3 (pk auto-controls only the first token) ---
toks = list(cfg.token_counts.keys())
for tok in toks[1:]:
    dup = payload.replace(tok, tok + b' ' + tok, 1)
    assert ('token-count:' + tok.decode('latin-1')) in pk.guards(dup, cfg), \
        'token control DEAD: %s' % tok.decode('latin-1')
    print('CTRL-token FIRED %s' % tok.decode('latin-1'))

# --- manual teeth for the three overclaim extra_forbidden guards ---
def _inject(p, s):
    i = p.find(b' ', min(12, max(len(p) - 1, 0)))
    if i < 0:
        i = len(p) // 2
    return p[:i] + s + p[i:]

fc = {
    b'overclaim-holds-without': _inject(payload, b' the direct sum holds without regularity'),
    b'overclaim-arbitrary-profiles': _inject(payload, b' for arbitrary profiles'),
    b'overclaim-unconditional': _inject(payload, b' unconditionally'),
}
for name, mut in fc.items():
    assert name in pk.guards(mut, cfg), 'forbidden control DEAD: %s' % name.decode('latin-1')
    print('CTRL-%s FIRED' % name.decode('latin-1'))

# --- backslash-survival guard (item 144): source -> payload must not corrupt backslash commands ---
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
diff = pk.escape_survival(src, payload)
assert diff == {}, 'escape-survival diff: %r' % diff

# --- insert-only payload before the anchor ---
post = pk.splice_before(pre, ANCHOR, payload)

# --- POST accounting ---
assert post.count(STATUS) == 22, 'POST status count = %d (expected 22)' % post.count(STATUS)
assert not post.startswith(b'\xef\xbb\xbf'), 'BOM present'
assert post.count(b'\n') == post.count(b'\r\n'), 'bare LF introduced'
expected_len = len(pre) + len(payload)
assert len(post) == expected_len, \
    'byte accounting: %d != %d + %d' % (len(post), len(pre), len(payload))
assert post.count(ANCHOR) == 1 and post.count(payload) == 1

out = os.path.join(HERE, 'appH-spliced-r1.tex')
with open(out, 'wb') as f:
    f.write(post)

pk.splice_report(pre, payload, post, ANCHOR)
print('PRE  sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s  %d B  (written to appH-spliced-r1.tex)' % (pk.sha1(post), len(post)))
print('INS  sha1 %s  %d B' % (pk.sha1(payload), len(payload)))
CRLFB = bytes([13, 10]); LFB = bytes([10]); BOMB = bytes([239, 187, 191])
print('PRE  CRLF %d bare-LF %d BOM %s' % (pre.count(CRLFB), pre.count(LFB) - pre.count(CRLFB), pre[:3] == BOMB))
print('POST CRLF %d bare-LF %d' % (post.count(CRLFB), post.count(LFB) - post.count(CRLFB)))
print('status exact-sentence count PRE %d -> POST %d' % (pre.count(STATUS), post.count(STATUS)))
print('byte accounting: POST %d = PRE %d + INS %d' % (len(post), len(pre), len(payload)))
print('SPLICE226_r1 OK')