# -*- coding: utf-8 -*-
"""Generator for proposal 204 round 2 (insert-only paragraph before "Missing step.").

Round 2 = round 1 with the two wording fixes of review-r1 findings 1 and 2
(source produced by surgery204_r2.py from the pinned r1 source).

Records, for the open step of the rank-4 symmetry class (appH item-202/203
paragraphs): explicit configuration-dependent transformations meeting the three
conditions without being of the recorded form, and the cubic-term derivation
that the conjugation form with configuration-independent parameters is of the
recorded form. Pins PRE (sha1 aa442858..., 1,217,165 B), loads
payload_src_r2.tex, runs the kit guards with positive controls, splices before
the unique two-line "Missing step." anchor, writes the spliced file and report.
Template: proposals/203-a-rank4-fixes-background-reading/make203_r2.py.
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

# ---- the kit self-test runs before any guard is relied on (dispatch requirement)
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip()
print(SELFTEST_LINE)

# backslash / CRLF built from byte codes so no source-level escaping is involved
BS = bytes([92])
CRLF = bytes([13, 10])

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'aa4428581812aa9a9b6e1890add03480397f93f7'
PRE_LEN = 1217165

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r2 payload pins (computed against payload_src_r2.tex)
SRC_SHA1 = '3239b01d8aba918d3d4f9a665093f3cf89d537c3'
SRC_LEN = 6637
INS_SHA1 = '029dd5da44a0541c5bde285bfdd8b4127be49230'
INS_LEN = 6674
INS_CRLF = 36
POST_LEN = PRE_LEN + INS_LEN  # 1,223,839 B expected

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

# anchor bookkeeping before the splice: two-line anchor unique, heading-only 9 times
assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
print('GUARD  two-line anchor unique at PRE line %d; heading-only occurs 9 times (never the anchor)'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
# provenance: r2 source == surgery204_r2.surgery(pinned r1 source)
import surgery204_r2 as sg
_r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(_r1).hexdigest() == sg.R1_SHA1 and len(_r1) == sg.R1_LEN, 'r1 source pin mismatch'
assert sg.surgery(_r1) == raw, 'r2 source is not the r1 source plus exactly the two review fixes'
print('GUARD  r2 source == r1 source + review-r1 F1/F2 replacements (exactly once each)')
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r2 source pin mismatch'
assert len(raw) == SRC_LEN, 'r2 source length mismatch: %d' % len(raw)
assert b'\r' not in raw, 'payload source is not pure LF'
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


# ---- content pins, each with an injected control proving it has teeth -------
def pin(payload_bytes, needle, label):
    """Assert needle occurs exactly once; return the mutation that removes it."""
    n = payload_bytes.count(needle)
    assert n == 1, 'content pin %r occurs %d times (must be exactly once)' % (label, n)
    return payload_bytes.replace(needle, b'', 1)


PINS = [
    (BS + b'paragraph{Configuration-dependent symmetries of the rank-' + BS + b'(4' + BS + b') point and the recorded form.}', 'heading'),
    (b'do not force the recorded form', 'no-force'),
    (b'each family is a one-parameter group of bijections of the configurations', 'groups'),
    (b'take values in the span of ' + BS + b'(E_2' + BS + b') and ' + BS + b'(E_3' + BS + b')', 'derived-span'),
    (b'Neither is of the recorded form.', 'neither'),
    (b'so it is not linear in ', 'nonlinear'),
    (b'differs from the identity by a gauge direction', 'gauge-direction'),
    (b'the open step can hold at most modulo these', 'at-most-modulo'),
    (b'the condition ' + BS + b'(T(X)=X' + BS + b') and the kinetic action force the recorded form, without the bracket condition', 'cubic-lemma-F1'),
    (b'D_k=(R^{-1})_k{}^l', 'D-display'),
    (b'[A,[A,B]]=B', 'double-commutator'),
    (b'is a constant, ' + BS + b'(T' + BS + b') is of the recorded form', 'conclusion'),
    (b'The third-order term is needed here', 'reflection'),
    (b'They do not prove the open step modulo configuration-dependent conjugations and shifts', 'scope'),
    (b'is of the recorded form when it fixes the background and preserves the kinetic action.', 'classification-F2'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS)
      + ', '.join(lbl for _, lbl in PINS))
# control: removing the closer makes its presence guard fire
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')
# control: the scope pin has teeth
scope = b'They do not prove the open step modulo configuration-dependent conjugations and shifts'
mut_scope = payload.replace(scope, b'', 1)
assert mut_scope != payload and mut_scope.count(scope) == 0
print('CTRL   scope pin fires when the scoping sentence is removed')
# withdrawn r1 wordings (review-r1 F1, F2) must be absent, each guard with a firing control
WITHDRAWN = [b'the kinetic action alone forces the recorded form',
             b'parameters independent of the configuration is of the recorded form.']
for tok in WITHDRAWN:
    assert payload.count(tok) == 0, 'withdrawn r1 wording present: %r' % tok
    assert (payload + tok).count(tok) == 1, 'withdrawn-wording guard vacuous: %r' % tok
_r1crlf = pk.to_crlf_payload(_r1)
assert all(_r1crlf.count(t) == 1 for t in WITHDRAWN), 'withdrawn-wording guard does not fire on the r1 payload'
print('GUARD  withdrawn r1 wordings absent (%d); CTRL both fire on the r1 payload' % len(WITHDRAWN))
# negative pins: no closure language, no new label, no cite, no status tokens
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\label{' not in payload
assert b'\\cite' not in payload
assert b'Status:' not in payload
OVERCLAIM = [b'is full:', b'is therefore the full symmetry group', b'fullness is proved', b'is derived', b'resolves the selection', b'every transformation that preserves the action and fixes the background is of the recorded form.', b'the open step holds', b'proves the open step', b'affinity lemma is proved']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim token present: %r' % tok
_ctl = payload.replace(b'Neither is of the recorded form.', b'Neither is of the recorded form; the open step holds.', 1)
assert _ctl != payload and any(_ctl.count(t) for t in OVERCLAIM), 'overclaim guard is vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL overclaim guard fires on injected "the open step holds"' % len(OVERCLAIM))
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.' + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))

# controls for the two generator-side guards
mut_status = payload.replace(b'Neither is of the recorded form.', b'CRITICAL PATH: Neither is of the recorded form.', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'Neither is of the recorded form.'
assert payload.count(uniq) == 1
bad_pay = payload.replace(uniq, uniq + BS + b'ref{def:no-such-label}', 1)
assert bad_pay != payload
assert 'label:def:no-such-label' in pk.guards(bad_pay, cfg), 'label guard is vacuous'
print('CTRL   label guard fires on an undefined reference')

# the kit's own guards + all positive controls must fire (raises on any DEAD)
pk.check_payload(payload, cfg)

# anchor-uniqueness control: a duplicated anchor must fail the splice assertion
try:
    pk.splice_before(pre + ANCHOR, ANCHOR, payload)
    raise RuntimeError('anchor-uniqueness control did not fire')
except AssertionError:
    print('CTRL   anchor-uniqueness control fires on a duplicated anchor')

# wrong-anchor control: the single-line heading occurs 9 times and must be rejected
try:
    pk.splice_before(pre, HEADING, payload)
    raise RuntimeError('wrong-anchor control did not fire')
except AssertionError:
    print('CTRL   wrong-anchor control fires on the 9-occurrence heading-only anchor')

# blank-line-join control: removing the blank line before the anchor must fail
badpre = pre[:i - 2] + pre[i:]
assert badpre.count(ANCHOR) == 1
try:
    pk.splice_before(badpre, ANCHOR, payload)
    raise RuntimeError('blank-line-join control did not fire')
except AssertionError:
    print('CTRL   blank-line-join control fires when the anchor loses its blank line')

# idempotence: the payload must not already be present in PRE, and splicing it a
# second time into the result must fail the already-present assertion
assert pre.count(payload) == 0, 'payload already present in PRE (not idempotent)'
post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) - len(pre) == len(payload), 'splice byte accounting failed'
assert len(post) == POST_LEN, 'POST length %d != expected %d' % (len(post), POST_LEN)
print('POST   sha1 %s  %d B  (PRE + %d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
assert post.count(ANCHOR) == 1, 'anchor no longer unique after splice'
print('GUARD  anchor unique after splice')
# insert-only, proved independently of the kit: removing the payload slice gives PRE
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

# output content pin: the written file matches the computed bytes
got = open(out, 'rb').read()
assert pk.sha1(got) == pk.sha1(post), 'written spliced file differs from computed POST'
assert got.count(payload) == 1 and got.count(ANCHOR) == 1
print('GUARD  written spliced file matches POST and contains payload + anchor once')

lines = pk.splice_report(pre, payload, post, ANCHOR)
# record which bytes on disk are the LF source and which are the CRLF insertion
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
             'generator CTRLs: r1->r2 provenance, escape-survival, closer-presence, scope, withdrawn-wording, overclaim, '
             'status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence')

with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')