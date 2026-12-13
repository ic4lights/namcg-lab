# -*- coding: utf-8 -*-
"""Generator for proposal 210 round 2 (insert-only paragraph before "Missing step.").

Records, after the item-209 paragraph: the transformations with the affinity and
gauge-covariance properties that preserve Delta S are exactly T_c + kappa(mu, M); T agrees
with T_c modulo constant shifts; norm continuity gives mu = 0; compatibility with
finite-rank truncation gives kappa = 0; covariance under U_{alpha,n} gives M = R on the
shifts of X_0, X_1.
Pins PRE (sha1 eefe0b30..., 1,261,155 B), loads payload_src_r2.tex, runs the kit
guards with positive controls, splices before the unique two-line anchor.
Template: make210_r1.py (r1 of this proposal, unchanged on disk).
"""
import contextlib
import hashlib
import io
import os
import re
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
PRE_SHA1 = 'eefe0b303ac09e34461a56d5809c018222341362'
PRE_LEN = 1261155

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r2 payload pins (computed against payload_src_r2.tex; r1 edited by review-r1 Findings 1-3 only)
SRC_SHA1 = '91bc84acbe5917b31d8a4253144ca731cfd761cd'
SRC_LEN = 6422
INS_SHA1 = '02908015915a9b26275f637bd4d61caf17c379a9'
INS_LEN = 6454
INS_CRLF = 31
POST_LEN = PRE_LEN + INS_LEN

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
# the anchor directly follows the item-209 paragraph
assert pre[:i].endswith(b'derive the dictionary assumption, and close nothing in Problem~A.' + CRLF + CRLF)
assert pre[max(0, i - 4000):i].count(b'They do not treat coefficients for') == 1, 'anchor not after the item-209 paragraph'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-209 paragraph; heading-only occurs 9 times'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r2 source pin mismatch'
assert len(raw) == SRC_LEN, 'r2 source length mismatch: %d' % len(raw)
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
for cmd, want in ((b'alpha', None), (b'rvert', None), (b'lvert', None), (b'mapsto', None), (b'kappa', None), (b'mu', None), (b'mathsf', None), (b'mathcal', None), (b'operatorname', None)):
    n_src, n_pay = raw.count(BS + cmd), payload.count(BS + cmd)
    assert n_src == n_pay and n_src > 0 and (want is None or n_src == want), (cmd, n_src, n_pay)
    if cmd == b'mu':   # 'mu' occurs inside words (commute, multiples): count bare tokens only
        assert len(re.findall(rb'(?<![A-Za-z' + BS + BS + rb'])mu(?![A-Za-z])', raw)) == 0, 'bare mu token'
        assert len(re.findall(rb'(?<![A-Za-z' + BS + BS + rb'])mu(?![A-Za-z])', raw.replace(BS + b'mu', b'mu', 1))) == 1, 'bare-mu guard vacuous'
    else:
        assert raw.count(cmd) == n_src, 'bare %r without backslash' % cmd
print('GUARD  backslash survival: alpha, rvert, lvert, mapsto, kappa, mu, mathsf, mathcal, operatorname all carry their backslash')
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
    (BS + b'paragraph{The constant shift ' + BS + b'(' + BS + b'kappa' + BS + b') of the affine gauge-covariant transformations', 'heading'),
    (b'Conversely, for every element', 'converse'),
    (b'So the transformations with these properties are exactly these maps', 'exact-family'),
    (b'neither the kinetic action nor covariance under', 'not-restricted'),
    (b'maps classes of configurations modulo constant shifts to classes', 'quotient'),
    (b'zero directions that are not Hilbert--Schmidt', 'HS-zero-directions'),
    (b'the complexified trace-free part is the irreducible adjoint representation', 'finite-N'),
    (b'by the Gram--Schmidt process', 'basis-in-D0'),
    (b'continuity in the trace norm does not suffice', 'trace-norm-teeth'),
    (b'Call ' + BS + b'(T' + BS + b') compatible with finite-rank truncation when', 'truncation-def'),
    (b'Every element of the class is compatible', 'class-compatible'),
    (b'already for one such sequence and for the constant shifts alone', 'truncation-result'),
    (b'which is of the recorded form and lies in the class', 'recorded-form'),
    (b'compatibility with finite-rank truncation is therefore equivalent to ' + BS + b'(' + BS + b'kappa=0' + BS + b')', 'F1-equivalence'),
    (b'constrain the shift on the full configuration space: the first removes ' + BS + b'(' + BS + b'mu' + BS + b'), the second the whole shift', 'F2-mu-only'),
    (b'Modulo constant shifts, which in the paragraph on quadratic fluctuations', 'F3-modulo'),
    (b'Without regularity, part of', 'Ualpha-intro'),
    (b'and this relation leaves', 'Ualpha-scope'),
    (b'They do not derive the continuity', 'scope'),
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
scope = b'They do not derive the continuity'
mut_scope = payload.replace(scope, b'', 1)
assert mut_scope != payload and mut_scope.count(scope) == 0
print('CTRL   scope pin fires when the scoping sentence is removed')
# negative pins: no closure language, no new label, no cite, no status tokens
assert payload.count(b'is now closed') == 0
assert payload.count(BS + b'label{') == 0
assert payload.count(BS + b'cite') == 0
assert b'Status:' not in payload
OVERCLAIM = [b'is full:', b'is therefore the full symmetry group', b'fullness is proved', b'resolves the selection',
             b'the open step holds', b'proves the open step', b'affinity lemma is proved', b'Problem~A is closed',
             b'kappa vanishes for every', b'is pure gauge', b'is a gauge transformation', b'derived from the matrix model',
             b'follows from the matrix model', b'the matrix model implies', b'every transformation that preserves the action and fixes the background is of the recorded form']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim token present: %r' % tok
_ctl = payload.replace(b'Two regularity properties', b'The shift is pure gauge. Two regularity properties', 1)
assert _ctl != payload and any(_ctl.count(t) for t in OVERCLAIM), 'overclaim guard is vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL overclaim guard fires on an injected "is pure gauge"' % len(OVERCLAIM))
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens')
STALE = [b'remove the shift on the full configuration space',
         b'The Hilbert--Schmidt fluctuations of the paragraph on quadratic fluctuations carry only this action',
         b'the natural compatibility']
for tok in STALE:
    assert payload.count(tok) == 0, 'stale r1 wording present: %r' % tok
_ctl = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
assert sum(_ctl.count(t) for t in STALE) == 2, 'stale-wording guard is vacuous on the r1 payload'
print('GUARD  r1 wording replaced by review-r1 Findings 2, 3 absent; CTRL stale guard fires on the r1 payload (2 hits)')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.' + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))

mut_status = payload.replace(b'Two regularity properties', b'CRITICAL PATH: Two regularity properties', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'which is of the recorded form and lies in the class'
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

out = os.path.join(HERE, 'appH-spliced-r2.tex')
with open(out, 'wb') as fh:
    fh.write(post)
got = open(out, 'rb').read()
assert pk.sha1(got) == pk.sha1(post), 'written spliced file differs from computed POST'
assert got.count(payload) == 1 and got.count(ANCHOR) == 1
print('GUARD  written spliced file matches POST and contains payload + anchor once')

lines = pk.splice_report(pre, payload, post, ANCHOR)
n_lines = raw.count(b'\n') + (0 if raw.endswith(b'\n') else 1)
lines.append('payload_src_r2.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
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
with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')
print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')
