# -*- coding: utf-8 -*-
"""Generator for proposal 214 round 1 (insert-only paragraph before "Missing step." of Problem A).

Records, after the item-213 paragraph: gauge covariance of a family of transformations uniform in the
coupling (T_g' = delta_{g'/g} T_g delta_{g/g'}) over an open interval of couplings, with the kinetic action
at one coupling, gives T = T_c + kappa with sigma an arbitrary function; the scaling property holds modulo
constant shifts; (S) = uniformity + coupling independence of the configuration maps; witnesses; truncation.
Pins PRE (sha1 d10cee02..., 1,291,111 B), loads payload_src_r1.tex, runs the kit guards with positive
controls, splices before the unique two-line anchor.
Template: proposals/213-a-rank4-affinity-from-scaling/make213_r1.py.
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

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip()
print(SELFTEST_LINE)

BS = bytes([92])
CRLF = bytes([13, 10])

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'd10cee0251cc955ae38193bc305f00ff68dfe036'
PRE_LEN = 1291111

ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

SRC_SHA1 = '07a2eef9b87d68e8a01130a693f7cf0343c1f481'
SRC_LEN = 8012
INS_SHA1 = '8da96401923ef1750812acd65a39df2a5cbb0111'
INS_LEN = 8048
POST_SHA1 = '52826d8ffa56a5dade8c8f61801d69e18078e862'
POST_LEN = 1299159
INS_CRLF = 35
CLOSER = b'and close nothing in Problem~A.'

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
assert pre[:i].endswith(b'derive the dictionary assumption, and close nothing in Problem~A.' + CRLF + CRLF)
assert pre[max(0, i - 9500):i].count(BS + b'paragraph{The scaling property in place of the affinity property at the rank-') == 1, \
    'anchor not after the item-213 paragraph'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-213 paragraph; heading-only occurs 9 times'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
print('SRC    sha1 %s  %d B' % (hashlib.sha1(raw).hexdigest(), len(raw)))
if SRC_SHA1 != 'TBD':
    assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r1 source pin mismatch'
    assert len(raw) == SRC_LEN, 'r1 source length mismatch: %d' % len(raw)
assert b'\r' not in raw, 'payload source is not pure LF'
assert all(x < 128 for x in raw), 'payload source is not ASCII'
assert not raw.startswith(bytes([0xEF, 0xBB, 0xBF])), 'BOM in payload source'
payload = pk.to_crlf_payload(raw)
print('INS    sha1 %s  %d B  CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(CRLF)))
if INS_SHA1 != 'TBD':
    assert hashlib.sha1(payload).hexdigest() == INS_SHA1, 'CRLF payload pin mismatch'
    assert len(payload) == INS_LEN
assert payload.count(CRLF) == INS_CRLF, payload.count(CRLF)

ind = raw.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
ind = ind.replace(b'\n', CRLF)
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
assert payload.endswith(CLOSER + CRLF + CRLF)
assert b'\n' not in payload.replace(CRLF, b'')
print('GUARD  independent CRLF re-derivation matches the kit payload')

diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed between source and payload: %r' % diff
print('GUARD  escape survival: identical command multiset')
bad = payload.replace(BS + b'paragraph', b'paragraph', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('CTRL   escape-survival guard fires on a removed backslash')
SURV = (b'mathsf', b'mathcal', b'mathrm', b'operatorname', b'kappa', b'gamma', b'delta', b'sigma', b'lambda',
        b'theta', b'neq', b'otimes', b'circ', b'colon', b'infty', b'Delta', b'Psi', b'lim', b'tfrac', b'pi',
        b'qquad', b'mathbb', b'ref', b'eqref', b'subset', b'mapsto', b'to', b'cdot', b'in', b'mu', b'nu')
for cmd in SURV:
    n_src, n_pay = raw.count(BS + cmd), payload.count(BS + cmd)
    assert n_src == n_pay and n_src > 0, (cmd, n_src, n_pay)
    pat = rb'(?<![A-Za-z' + BS + BS + rb'])' + cmd + rb'(?![A-Za-z])'
    _m = re.search(BS + BS + cmd + rb'(?![A-Za-z])', raw)
    assert _m is not None, 'no standalone %r command to build the control from' % cmd
    if cmd in (b'in', b'ref', b'circ', b'colon', b'delta', b'gamma', b'theta', b'sigma', b'kappa', b'lambda',
               b'lim', b'pi', b'to', b'mu', b'nu', b'Delta', b'Psi', b'infty', b'subset', b'cdot', b'mapsto'):
        # these letters also occur as plain words or inside \mathrm/\operatorname arguments: compare counts only
        base = len(re.findall(pat, raw))
        _ctl = raw[:_m.start()] + b' ' + raw[_m.start() + 1:]
        assert len(re.findall(pat, _ctl)) == base + 1, 'bare-%r count guard vacuous' % cmd
        continue
    assert len(re.findall(pat, raw)) == 0, 'bare %r token without backslash' % cmd
    _ctl = raw[:_m.start()] + b' ' + raw[_m.start() + 1:]
    assert len(re.findall(pat, _ctl)) == 1, 'bare-%r guard vacuous' % cmd
print('GUARD  backslash survival (%d commands, each with a removed-backslash control)' % len(SURV))
for delim in ((BS + b'(', BS + b')'), (BS + b'[', BS + b']')):
    assert payload.count(delim[0]) == payload.count(delim[1]), 'unbalanced math delimiters %r' % (delim,)
print('GUARD  math delimiters balanced: ( %d/%d, [ %d/%d' % (
    payload.count(BS + b'('), payload.count(BS + b')'), payload.count(BS + b'['), payload.count(BS + b']')))


def pin(payload_bytes, needle, label):
    n = payload_bytes.count(needle)
    assert n == 1, 'content pin %r occurs %d times (must be exactly once)' % (label, n)
    return payload_bytes.replace(needle, b'', 1)


PINS = [
    (BS + b'paragraph{Uniformity in the coupling in place of the scaling property at the rank-' + BS + b'(4' + BS + b') point.}', 'heading'),
    (b'S_g[X+g' + BS + b'mathsf f]-S_g[X]=s_2(' + BS + b'mathsf f)+g' + BS + b',s_3(' + BS + b'mathsf f)+g^2s_4(' + BS + b'mathsf f)', 'expansion'),
    (b'the first-order term vanishes at the stationary point', 'stationary'),
    (b'changes the coupling from', 'dilation-coupling'),
    (b'which depends on the coupling', 'gauge-g-dependent'),
    (b'uniform in the coupling when all its members act by one map', 'uniform-def'),
    (b'with one unitary or antiunitary', 'one-U'),
    (b'without any continuity', 'no-continuity'),
    (b'is a constant shift.', 'n0-scalar'),
    (b'is any function', 'sigma-arbitrary'),
    (b'which does not use homogeneity', 'converse'),
    (b': the scaling property holds modulo constant shifts, and the statements', 'scaling-mod-shifts'),
    (b'hold with the scaling property replaced by uniformity in the coupling', 'replacement'),
    (b'exactly when ' + BS + b'(' + BS + b'sigma' + BS + b') is positively homogeneous of degree one', 'S-iff-homog'),
    (b'together with that independence is the scaling property', 'S-equivalence'),
    (b'uniformity alone is strictly weaker', 'strictly-weaker'),
    (b'Gauge covariance at the one coupling', 'single-coupling'),
    (b'Without that continuity the shift need not vanish', 'truncation-cex'),
    (b'They do not derive uniformity in the coupling', 'scope'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS) + ', '.join(lbl for _, lbl in PINS))

mut_closer = payload.replace(CLOSER, b'', 1)
assert mut_closer != payload and mut_closer.count(CLOSER) == 0
print('CTRL   closer-presence pin fires when the closer is removed')
scope = b'They do not derive uniformity in the coupling'
mut_scope = payload.replace(scope, b'', 1)
assert mut_scope != payload and mut_scope.count(scope) == 0
print('CTRL   scope pin fires when the scoping sentence is removed')
assert payload.count(BS + b'label{') == 0
assert payload.count(BS + b'cite') == 0
assert b'Status:' not in payload
OVERCLAIM = [b'affinity property is derived', b'derives the affinity', b'affinity is derived', b'scaling property is derived',
             b'follows from the matrix model', b'derived from the matrix model', b'the matrix model implies',
             b'Problem~A is closed', b'is now closed', b'is full:', b'is therefore the full symmetry group',
             b'fullness is proved', b'the open step holds', b'proves the open step', b'is pure gauge',
             b'identifies the generator', b'is identified with ' + BS + b'(H_D', b'kappa=0 is derived',
             b'every transformation that preserves the action and fixes the background is of the recorded form',
             b'smoothness suffices', b'equivalent to the affinity property', b'uniformity is derived',
             b'uniformity in the coupling is derived', b'the scaling property follows', b'removes the scaling property as an input']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim token present: %r' % tok
_ctl = payload.replace(b'Gauge covariance at the one coupling', b'The scaling property is derived. Gauge covariance at the one coupling', 1)
assert _ctl != payload and any(_ctl.count(t) for t in OVERCLAIM), 'overclaim guard is vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL overclaim guard fires on an injected "scaling property is derived"' % len(OVERCLAIM))

cfg = pk.GuardConfig(
    closer=CLOSER + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL'),
                     ('item-number', rb'(?i)\bitems?~?\s*\d')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))
mut_status = payload.replace(b'Gauge covariance at the one coupling', b'CRITICAL PATH: Gauge covariance at the one coupling', 1)
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
mut_item = payload.replace(b'Gauge covariance at the one coupling', b'As in item 213, gauge covariance at the one coupling', 1)
assert 'item-number' in pk.guards(mut_item, cfg), 'item-number guard is vacuous'
print('CTRL   item-number guard fires on an injected process reference')
uniq = b'without any continuity'
bad_pay = payload.replace(uniq, uniq + BS + b'ref{def:no-such-label}', 1)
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
if POST_SHA1 != 'TBD':
    assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN == PRE_LEN + INS_LEN, 'POST pin mismatch'
print('POST   sha1 %s  %d B  (PRE + %d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
assert post.count(ANCHOR) == 1
j = post.index(payload)
assert post[:j] + post[j + len(payload):] == pre, 'POST minus payload != PRE (not insert-only)'
assert post[j + len(payload):].startswith(ANCHOR)
print('GUARD  POST minus payload == PRE byte-exact (insert-only); INS immediately precedes the anchor')
assert pre.count(CLOSER) == 30 and post.count(CLOSER) == 31, (pre.count(CLOSER), post.count(CLOSER))
print('GUARD  closer count 30 -> 31')
try:
    pk.splice_before(post, ANCHOR, payload)
    raise RuntimeError('idempotence control did not fire')
except AssertionError:
    print('CTRL   idempotence control fires when the payload is spliced a second time')

out = os.path.join(HERE, 'appH-spliced-r1.tex')
with open(out, 'wb') as fh:
    fh.write(post)
got = open(out, 'rb').read()
assert pk.sha1(got) == pk.sha1(post)
print('GUARD  written spliced file matches POST')

lines = pk.splice_report(pre, payload, post, ANCHOR)
n_lines = raw.count(b'\n') + (0 if raw.endswith(b'\n') else 1)
lines.append('payload_src_r1.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0' % (SRC_SHA1, SRC_LEN, n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (pk.sha1(payload), len(payload), payload.count(CRLF)))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
lines.append('anchor: TWO-LINE form "paragraph{Missing step.}" + the line beginning '
             '"An error-controlled identification of the algebraic inclusion generated"; '
             'the single-line heading occurs %d times in PRE and is never the anchor' % pre.count(HEADING))
lines.append('insert-only: POST minus the INS slice equals PRE byte-exact (verified by slicing); closer count 30 -> 31')
lines.append('kit selftest: %s' % SELFTEST_LINE)
lines.append('kit payload guards: CLEAN; kit positive controls: all fired; generator CTRLs: escape-survival, '
             'closer-presence, scope, overclaim, status-token, item-number, label, anchor-uniqueness, wrong-anchor, '
             'blank-line-join, idempotence')
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')
print('report -> splice-r1.txt')
print('spliced -> appH-spliced-r1.tex')
