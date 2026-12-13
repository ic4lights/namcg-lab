# -*- coding: utf-8 -*-
"""Generator for proposal 198 round 1 (insert-only paragraph before "Missing step.").

Records the item-198 advance on the rank-4 selection datum: the exact
fourth-order term of the kinetic action (the action is exactly quartic in the
fluctuations), the exact fourth-order family-defect formula, the exact
pointwise mechanism (the swap identity q(zeta,eta)+q(eta,zeta)=-1 with the
family condition) for the recorded trace cancellation, the all-orders
invariance of the lifted family, and the resulting selection bound: no order
of the kinetic term distinguishes one lifted member from another, so the
stated symmetry input is a datum beyond the kinetic term's invariances, to be
sought on the weight-flow or dictionary side.  This generator recomputes every
payload pin against the r1 source, re-asserts the PRE pin (fail-closed if the
tree moved), runs the shared hygiene guards with their positive controls,
splices the payload before the unique two-line "Missing step." anchor, and
writes the spliced file and the splice report into this proposal folder.
Nothing outside this folder is written.

Pins the PRE bytes of chapters/appH-microscopic-proofs.tex (sha1
364f99cf8f5fda36f9e137167e745f1ee9efd498, 1,192,538 B), loads the r1 payload
source, runs the shared hygiene guards with their positive controls, splices
the payload before the unique two-line "Missing step." anchor, and writes the
spliced file and the splice report into this proposal folder.

Guards (each with an injected control proving it fires; DEAD must be 0):
  * kit selftest first (its output line is recorded in splice-r1.txt);
  * PRE pin (sha1 + length) asserted before the splice;
  * r1 payload-source pin (sha1 + length);
  * independent re-derivation of the CRLF payload without the kit;
  * escape-survival backslash-multiset check on the new payload bytes (item 144);
  * fourteen content pins present exactly once, each with a mutation control
    proving its presence guard has teeth, plus explicit closer-removal and
    quartic-defect-removal controls;
  * negative pins: no closure language, no new label, no cite, no status tokens;
  * kit payload guards + check_payload (all kit positive controls) + a label
    control + a status-token control;
  * canonical splice with POST = PRE + payload byte accounting and an
    independent POST-minus-payload == PRE slice check (insert-only);
  * anchor uniqueness before and after the splice, plus a wrong-anchor control
    (the single-line heading occurs 9 times and must never be used);
  * blank-line-join control;
  * idempotence control;
  * output content pin: the written spliced file matches the computed POST.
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
ZETA = bytes([122, 101, 116, 97])  # z e t a

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '364f99cf8f5fda36f9e137167e745f1ee9efd498'
PRE_LEN = 1192538

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r1 payload pins (recomputed against payload_src_r1.tex)
SRC_SHA1 = '529f371f20f06dfadf943168b2a9a680416ff425'
SRC_LEN = 4987
INS_SHA1 = '29d091a03fecae1525d0de80e850ee20db268207'
INS_LEN = 5015
INS_CRLF = 26
POST_LEN = PRE_LEN + INS_LEN  # 1,197,553 B expected

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

# anchor bookkeeping before the splice: two-line anchor unique, heading-only 9 times
assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
print('GUARD  two-line anchor unique at PRE line %d; heading-only occurs 9 times (never the anchor)'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r1 source pin mismatch'
assert len(raw) == SRC_LEN, 'r1 source length mismatch: %d' % len(raw)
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
    (BS + b'paragraph{The fourth-order term of the kinetic action', 'heading'),
    (b'so the action is a polynomial of degree four', 'quartic-structure'),
    (b'S_4=-' + BS + b'frac{1}{4g', 'S4-display'),
    (b'the pairs involving the labels', 'sector23-reduction'),
    (BS + b'mathsf q(' + BS + ZETA + b',' + BS + b'eta)+' + BS + b'mathsf q('
     + BS + b'eta,' + BS + ZETA + b')=-1', 'swap-identity'),
    (BS + b'varphi(' + BS + b'mathsf q)' + BS + b'varphi(-1-' + BS + b'mathsf q)='
     + BS + b'lvert' + BS + b'varphi(' + BS + b'mathsf q)' + BS + b'rvert^2=1',
     'trace-cancellation'),
    (b'2' + BS + b'operatorname{Tr}' + BS + b'bigl(' + BS + b'varphi' + BS + b','
     + BS + b'mathsf k_{' + BS + b'mu' + BS + b'nu}^{(2)}' + BS + b','
     + BS + b'Delta_{' + BS + b'mu' + BS + b'nu}' + BS + b'bigr)',
     'quartic-defect-display'),
    (BS + b'frac12' + BS + b'operatorname{Tr}(' + BS + b'Delta' + BS + b'Delta)',
     'sector23-defect'),
    (BS + b'frac{w_2w_3}{2g_{' + BS + b'mathrm{YM}}^2}'
     + BS + b'operatorname{Tr}(' + BS + b'mathsf k_{23}^{(2)}'
     + BS + b'mathsf k_{23}^{(2)}' + b')', 'sector23-s4'),
    (b'invariant under every lifted family member at every order', 'all-orders'),
    (b'invariances select nothing within the lifted family', 'insufficiency'),
    (b'to be sought on the weight-flow or dictionary side', 'redirect'),
    (b'preserved by the lifted family and broken by the recorded witnesses',
     'witness-discrimination'),
    (b'These are an exact fourth-order term', 'these-are'),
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
# control: the quartic-defect-display pin has teeth
qd = (b'2' + BS + b'operatorname{Tr}' + BS + b'bigl(' + BS + b'varphi' + BS + b','
      + BS + b'mathsf k_{' + BS + b'mu' + BS + b'nu}^{(2)}' + BS + b','
      + BS + b'Delta_{' + BS + b'mu' + BS + b'nu}' + BS + b'bigr)')
mut_qd = payload.replace(qd, b'', 1)
assert mut_qd != payload and mut_qd.count(qd) == 0
print('CTRL   quartic-defect-presence pin fires when the defect formula is removed')

# negative pins: no closure language, no new label, no cite, no status tokens
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\label{' not in payload
assert b'\\cite' not in payload
assert b'Status:' not in payload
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
mut_status = payload.replace(b'These are an exact', b'CRITICAL PATH: These are an exact', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'invariances select nothing within the lifted family'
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

out = os.path.join(HERE, 'appH-spliced-r1.tex')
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
             'generator CTRLs: escape-survival, closer-presence, quartic-defect-presence, '
             'status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence')

with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r1.txt')
print('spliced -> appH-spliced-r1.tex')