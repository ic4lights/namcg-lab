# -*- coding: utf-8 -*-
"""Generator for proposal 209 round 1 (insert-only paragraph before "Missing step.").

Records, after the item-208 paragraph: for the one-to-one homomorphisms
sigma_I(V) = I(V (x) 1)I* + 1 - II* of U_0 (I a linear isometry of H (x) C^m into H),
with factorized coefficients (automatic for m = 1, and containing the item-208 witness),
the affinity property and the second-, third- and fourth-order terms of the kinetic
action together with the irreducibility of the X_k force m = 1 and sigma = Ad U with
U unitary, U D_0 = D_0, so the item-206 paragraph applies; and the S_4-preserving
non-factorized plane-splitting example is excluded by S_2 and S_3.
Pins PRE (sha1 5beb9bdc..., 1,248,591 B), loads payload_src_r1.tex, runs the kit
guards with positive controls, splices before the unique two-line anchor.
Template: proposals/208-a-rank4-affinity-implementability/make208_r1.py.
"""
import contextlib
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

# ---- the kit self-test runs before any guard is relied on
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip()
print(SELFTEST_LINE)

# backslash / CRLF built from byte codes so no source-level escaping is involved
BS = bytes([92])
CRLF = bytes([13, 10])

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '5beb9bdcf2bf702770f1c8e5c2b6580f761b236e'
PRE_LEN = 1248591

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r1 payload pins (computed against payload_src_r1.tex)
SRC_SHA1 = 'f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f'
SRC_LEN = 12500
INS_SHA1 = '561549ff4b9c10319bfc20a3412b8faca48b241d'
INS_LEN = 12564
INS_CRLF = 63
POST_LEN = PRE_LEN + INS_LEN  # 1,261,155 B expected

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
# the anchor directly follows the item-208 paragraph
assert pre[:i].endswith(b'derive the dictionary assumption, and close nothing in Problem~A.' + CRLF + CRLF)
assert pre[max(0, i - 4000):i].count(b'that is one-to-one but not onto is not covered') == 1, 'anchor not after the item-208 paragraph'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-208 paragraph; heading-only occurs 9 times'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r1 source pin mismatch'
assert len(raw) == SRC_LEN, 'r1 source length mismatch: %d' % len(raw)
assert b'\r' not in raw, 'payload source is not pure LF'
assert all(x < 128 for x in raw), 'payload source is not ASCII'
assert not raw.startswith(bytes([0xEF, 0xBB, 0xBF])), 'BOM in payload source'
payload = pk.to_crlf_payload(raw)
assert hashlib.sha1(payload).hexdigest() == INS_SHA1, 'CRLF payload pin mismatch'
assert len(payload) == INS_LEN and payload.count(CRLF) == INS_CRLF
print('PAYLOAD source %d B -> CRLF INS %d B, CRLF=%d' % (len(raw), len(payload), INS_CRLF))

# independent re-derivation of the CRLF form, without calling the kit
ind = raw.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
ind = ind.replace(b'\n', CRLF)
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
assert payload.endswith(b'and close nothing in Problem~A.' + CRLF + CRLF)
assert b'\n' not in payload.replace(CRLF, b'')
print('GUARD  independent CRLF re-derivation matches the kit payload')

# backslash-survival guard (item 144 lesson), with an injected positive control
diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed between source and payload: %r' % diff
print('GUARD  escape survival: identical command multiset')
bad = payload.replace(BS + b'paragraph', b'paragraph', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('CTRL   escape-survival guard fires on a removed backslash')
# explicit survival counts of commands whose first letter is a Python escape
for cmd, want in ((b'alpha', None), (b'beta', None), (b'rangle', None), (b'rVert', None), (b'begin{aligned}', 1), (b'end{aligned}', 1)):
    n_src, n_pay = raw.count(BS + cmd), payload.count(BS + cmd)
    assert n_src == n_pay and n_src > 0 and (want is None or n_src == want), (cmd, n_src, n_pay)
    assert raw.count(cmd) == n_src, 'bare %r without backslash' % cmd
print('GUARD  backslash survival: alpha, beta, rangle, rVert, aligned all carry their backslash')
for delim in ((BS + b'(', BS + b')'), (BS + b'[', BS + b']')):
    assert payload.count(delim[0]) == payload.count(delim[1]), 'unbalanced math delimiters %r' % (delim,)
print('GUARD  math delimiters balanced: \\( %d/%d, \\[ %d/%d' % (
    payload.count(BS + b'('), payload.count(BS + b')'), payload.count(BS + b'['), payload.count(BS + b']')))


# ---- content pins, each with an injected control proving it has teeth -------
def pin(payload_bytes, needle, label):
    """Assert needle occurs exactly once; return the mutation that removes it."""
    n = payload_bytes.count(needle)
    assert n == 1, 'content pin %r occurs %d times (must be exactly once)' % (label, n)
    return payload_bytes.replace(needle, b'', 1)


PINS = [
    (BS + b'paragraph{One-to-one endomorphisms of the gauge group of the rank-' + BS + b'(4' + BS + b') point and the terms', 'heading'),
    (b'that is one-to-one, with', 'injective-hypothesis'),
    (b'onto exactly when', 'onto-criterion'),
    (b'it contains the compression with', 'compression-example'),
    (b'without nonzero invariant vectors', 'commutant'),
    (b'Call the coefficients factorized when', 'factorized-def'),
    (b'The third-order term is the derivative of the fourth-order term in the direction of the background', 'S3-current'),
    (b'is a real multiple of the identity on', 'S3-lemma'),
    (b'not zero since', 'S4-nondegenerate'),
    (b'which the signature allows', 'non-split-choice'),
    (b'by the Cauchy--Schwarz inequality', 'S2-CS'),
    (b'The brackets of ' + BS + b'(' + BS + b'mathcal A_{4,12}' + BS + b') pass through this relation', 'brackets'),
    (b'gives ' + BS + b"(m'=1" + BS + b')', 'multiplicity-one'),
    (b'by the irreducibility of the paragraph on Weyl pairs', 'irreducibility'),
    (b'is a unimodular constant', 'implementer'),
    (b'with ' + BS + b'(T_{' + BS + b'mathrm c}' + BS + b') in the class', 'reduces-to-206'),
    (b'already the third-order term excludes it', 'witness-killed'),
    (b'The fourth-order term alone does not force factorized coefficients', 'S4-insufficient'),
    (b'whose two sides have traces', 'plane-splitting-killed'),
    (b'They do not treat coefficients for', 'scope'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS)
      + ', '.join(lbl for _, lbl in PINS))
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')
scope = b'They do not treat coefficients for'
mut_scope = payload.replace(scope, b'', 1)
assert mut_scope != payload and mut_scope.count(scope) == 0
print('CTRL   scope pin fires when the scoping sentence is removed')
# negative pins: no closure language, no new label, no cite, no status tokens
assert payload.count(b'is now closed') == 0
assert payload.count(BS + b'label{') == 0
assert payload.count(BS + b'cite') == 0
assert b'Status:' not in payload
OVERCLAIM = [b'is full:', b'is therefore the full symmetry group', b'fullness is proved', b'resolves the selection',
             b'every transformation that preserves the action and fixes the background is of the recorded form.',
             b'the open step holds', b'proves the open step', b'affinity lemma is proved',
             b'every one-to-one homomorphism', b'every injective', b'kappa vanishes', b'Problem~A is closed',
             b'for every one-to-one', b'all one-to-one homomorphisms']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim token present: %r' % tok
_ctl = payload.replace(b'Now let ', b'Hence every one-to-one homomorphism is onto. Now let ', 1)
assert _ctl != payload and any(_ctl.count(t) for t in OVERCLAIM), 'overclaim guard is vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL overclaim guard fires on an injected "every one-to-one homomorphism"' % len(OVERCLAIM))
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.' + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))

mut_status = payload.replace(b'Now let ', b'CRITICAL PATH: Now let ', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'is a unimodular constant'
assert payload.count(uniq) == 1
bad_pay = payload.replace(uniq, uniq + BS + b'ref{def:no-such-label}', 1)
assert bad_pay != payload
assert 'label:def:no-such-label' in pk.guards(bad_pay, cfg), 'label guard is vacuous'
print('CTRL   label guard fires on an undefined reference')

pk.check_payload(payload, cfg)

try:
    pk.splice_before(pre + ANCHOR, ANCHOR, payload)
    raise RuntimeError('anchor-uniqueness control did not fire')
except AssertionError:
    print('CTRL   anchor-uniqueness control fires on a duplicated anchor')
try:
    pk.splice_before(pre, HEADING, payload)
    raise RuntimeError('wrong-anchor control did not fire')
except AssertionError:
    print('CTRL   wrong-anchor control fires on the 9-occurrence heading-only anchor')
badpre = pre[:i - 2] + pre[i:]
assert badpre.count(ANCHOR) == 1
try:
    pk.splice_before(badpre, ANCHOR, payload)
    raise RuntimeError('blank-line-join control did not fire')
except AssertionError:
    print('CTRL   blank-line-join control fires when the anchor loses its blank line')

assert pre.count(payload) == 0, 'payload already present in PRE (not idempotent)'
post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) - len(pre) == len(payload), 'splice byte accounting failed'
assert len(post) == POST_LEN, 'POST length %d != expected %d' % (len(post), POST_LEN)
print('POST   sha1 %s  %d B  (PRE + %d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
assert post.count(ANCHOR) == 1, 'anchor no longer unique after splice'
print('GUARD  anchor unique after splice')
j = post.index(payload)
assert post[:j] + post[j + len(payload):] == pre, 'POST minus payload != PRE (not insert-only)'
print('GUARD  POST minus payload == PRE byte-exact (insert-only)')
try:
    pk.splice_before(post, ANCHOR, payload)
    raise RuntimeError('idempotence control did not fire')
except AssertionError:
    print('CTRL   idempotence control fires when the payload is spliced a second time')

out = os.path.join(HERE, 'appH-spliced-r1.tex')
with open(out, 'wb') as fh:
    fh.write(post)
got = open(out, 'rb').read()
assert pk.sha1(got) == pk.sha1(post), 'written spliced file differs from computed POST'
assert got.count(payload) == 1 and got.count(ANCHOR) == 1
print('GUARD  written spliced file matches POST and contains payload + anchor once')

lines = pk.splice_report(pre, payload, post, ANCHOR)
n_lines = raw.count(b'\n') + (0 if raw.endswith(b'\n') else 1)
lines.append('payload_src_r1.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
             % (SRC_SHA1, SRC_LEN, n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (INS_SHA1, INS_LEN, INS_CRLF))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
lines.append('anchor: TWO-LINE form "paragraph{Missing step.}" + the line beginning '
             '"An error-controlled identification of the algebraic inclusion generated"; '
             'the single-line heading occurs %d times in PRE and is never the anchor'
             % pre.count(HEADING))
lines.append('insert-only: POST minus the INS slice equals PRE byte-exact (verified by slicing)')
lines.append('kit selftest: %s' % SELFTEST_LINE)
lines.append('kit payload guards: CLEAN; kit positive controls: all fired; '
             'generator CTRLs: escape-survival, closer-presence, scope, overclaim, '
             'status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence')
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')
print('report -> splice-r1.txt')
print('spliced -> appH-spliced-r1.tex')
