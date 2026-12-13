# -*- coding: utf-8 -*-
"""Generator for proposal 206 round 2 (insert-only paragraph before "Missing step.").

Round 2 = round 1 plus four exactly-once wording replacements (review-r1
findings 1, 2 and the optional finding 3), applied by byte surgery to the
pinned payload_src_r1.tex; payload_src_r2.tex must equal the surgery result.

Records, for the open step of the rank-4 symmetry class: under an affinity
property (configuration-independent real-linear part) and a gauge-covariance
property with an implementing unitary or antiunitary, a transformation that
preserves the kinetic action reduces to the conjugation form with constant
parameters and R in O(w), up to an explicit configuration-dependent constant
shift; the item-204 lemma then places the conjugation part in the class.
Pins PRE (sha1 4d65cdfa..., 1,224,169 B), builds/loads payload_src_r2.tex, runs the kit
guards with positive controls, splices before the unique two-line anchor.
Template: proposals/204-a-rank4-affinity-lemma/make204_r2.py.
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

# ---- r2 byte surgery: payload_src_r1.tex -> payload_src_r2.tex (review-r1 findings 1-3)
R1_SRC_SHA1 = '99b021e158c0eed43f45358e2b508bb76fa39d20'
R1_SRC_LEN = 7972
SURGERY = [
    ('F1', rb'The elements of the class that fix \(X\) have both properties, with',
     rb'The elements of the class whose \(U\) maps \(\mathcal D_0\) onto itself have both properties, with'),
    ('F2', rb"The map \(T'_s\) is affine only for linear \(g\), and then its linear part \(\mathsf f\mapsto\mathsf f+s\langle u,\mathsf f_2u\rangle\delta\) is not gauge covariant, since \(\langle u,V\mathsf a_2V^*u\rangle\) depends on \(V\).",
     rb"For \(s\neq0\) and \(\delta\neq0\) the map \(T'_s\) is affine only for linear \(g\), \(g(x)=\gamma x\), and then for \(\gamma\neq0\) its linear part \(\mathsf f\mapsto\mathsf f+s\gamma\langle u,\mathsf f_2u\rangle\delta\) is not gauge covariant, since \(\langle u,V\mathsf a_2V^*u\rangle\) depends on \(V\)."),
    ('F3a', rb'the choices \(\mathsf b_2=\mathsf b_0\) and \(\mathsf b_2=\mathsf b_1\) show that',
     rb'taking the same operator in labels \(2\) and \(0\), and then in labels \(2\) and \(1\), shows that'),
    ('F3b', rb'is the same expression with \(\operatorname{diag}(w)\) in place of \(G\).',
     rb'is the same expression with \(\operatorname{diag}(w)\) in place of \(G\), also for antiunitary \(U\), because each trace \(\operatorname{Tr}(\mathsf C_p\mathsf C_q)\) of a product of anti-Hermitian operators is real.'),
]
# withdrawn r1 wordings that must be absent from r2 (negative probes)
WITHDRAWN = [
    rb'The elements of the class that fix \(X\) have both properties',
    rb'is affine only for linear \(g\), and then its linear part',
    rb'the choices \(\mathsf b_2=\mathsf b_0\)',
]
r1src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(r1src).hexdigest() == R1_SRC_SHA1 and len(r1src) == R1_SRC_LEN, 'r1 source pin'
r2src = r1src
for tag, old, new in SURGERY:
    assert BS + b'(' in old and b'\\\\' not in old, 'raw-bytes sanity %s' % tag
    assert r2src.count(old) == 1, 'surgery %s: old occurs %d times' % (tag, r2src.count(old))
    assert r2src.count(new) == 0, 'surgery %s: new already present' % tag
    r2src = r2src.replace(old, new, 1)
    assert r2src.count(old) == 0 and r2src.count(new) == 1, 'surgery %s not exactly-once' % tag
    print('SURGERY %s exactly-once: -%d B +%d B' % (tag, len(old), len(new)))
for w in WITHDRAWN:
    assert r1src.count(w) == 1, 'withdrawn probe has no teeth on r1: %r' % w
    assert r2src.count(w) == 0, 'withdrawn wording survives in r2: %r' % w
print('NEG    withdrawn r1 wordings absent from r2 (%d); CTRL each probe fires on r1 source' % len(WITHDRAWN))
# only the surgery lines changed: line-by-line diff touches exactly the expected lines
l1, l2 = r1src.split(b'\n'), r2src.split(b'\n')
assert len(l1) == len(l2), 'line count changed'
changed = [k + 1 for k in range(len(l1)) if l1[k] != l2[k]]
print('DIFF   changed source lines: %s' % changed)
p2 = os.path.join(HERE, 'payload_src_r2.tex')
if not os.path.exists(p2):
    with open(p2, 'wb') as fh:
        fh.write(r2src)
    print('WROTE  payload_src_r2.tex')
assert open(p2, 'rb').read() == r2src, 'payload_src_r2.tex on disk differs from the surgery result'
print('GUARD  payload_src_r2.tex == surgery(payload_src_r1.tex)')


REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '4d65cdfa1000ea3c888b2863c7e5e9cd53739d12'
PRE_LEN = 1224169

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r2 payload pins (computed against payload_src_r2.tex)
SRC_SHA1 = 'aaf164c044dfe0b7f61ce538eb9fb1253b45965c'
SRC_LEN = 8243
INS_SHA1 = '51b44e007b1089e7db046520452f72cc7389c286'
INS_LEN = 8293
INS_CRLF = 49
POST_LEN = PRE_LEN + INS_LEN  # 1,232,462 B expected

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
assert raw == r2src, 'r2 source is not the surgery result'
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
    (BS + b'paragraph{Affine gauge-covariant transformations of the rank-' + BS + b'(4' + BS + b') point and the conjugation form.}', 'heading'),
    (b'two properties that do not refer to the recorded form', 'not-the-conclusion'),
    (b'First, ' + BS + b'(T' + BS + b') is affine with a linear part that does not depend on the configuration', 'affinity'),
    (b'Second, ' + BS + b'(L' + BS + b') is gauge covariant', 'covariance'),
    (b'The elements of the class whose ' + BS + b'(U' + BS + b') maps ' + BS + b'(' + BS + b'mathcal D_0' + BS + b') onto itself have both properties', 'class-satisfies-D0'),
    (b'excluded by the first property', 'cfg-dependent-excluded'),
    (b'is not gauge covariant, since', 'Tprime-excluded'),
    (b'For ' + BS + b'(s' + BS + b'neq0' + BS + b') and ' + BS + b'(' + BS + b'delta' + BS + b'neq0' + BS + b') the map', 'Tprime-nondegenerate'),
    (b'linear ' + BS + b'(g' + BS + b'), ' + BS + b'(g(x)=' + BS + b'gamma x' + BS + b')', 'Tprime-linear-g'),
    (b'and then for ' + BS + b'(' + BS + b'gamma' + BS + b'neq0' + BS + b') its linear part', 'Tprime-gamma-nonzero'),
    (b'+s' + BS + b'gamma' + BS + b'langle u,', 'Tprime-coefficient'),
    (b'taking the same operator in labels ' + BS + b'(2' + BS + b') and ' + BS + b'(0' + BS + b')', 'same-operator-labels'),
    (b'also for antiunitary ' + BS + b'(U' + BS + b'), because each trace', 'antiunitary-real-trace'),
    (b'with a common eigenvalue that vanishes because ' + BS + b'(F' + BS + b') has finite rank', 'commutant'),
    (b'Hence there are real constant matrices', 'linear-form'),
    (b'which is the Jacobi identity', 'jacobi'),
    (b'That pattern violates the first Bianchi identity', 'bianchi'),
    (b'have different inertia', 'sylvester'),
    (b'By the preceding paragraph ' + BS + b'(T_{' + BS + b'mathrm c}' + BS + b') is of the recorded form and lies in the class.', 'lemma-204'),
    (b'without the bracket condition', 'no-bracket'),
    (b'The shift is not excluded by the three conditions', 'residual'),
    (b'They do not treat gauge-covariant maps whose automorphism of', 'scope'),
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
scope = b'They do not treat gauge-covariant maps whose automorphism of'
mut_scope = payload.replace(scope, b'', 1)
assert mut_scope != payload and mut_scope.count(scope) == 0
print('CTRL   scope pin fires when the scoping sentence is removed')
# negative pins: no closure language, no new label, no cite, no status tokens
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\label{' not in payload
assert b'\\cite' not in payload
assert b'Status:' not in payload
OVERCLAIM = [b'is full:', b'is therefore the full symmetry group', b'fullness is proved', b'is derived', b'resolves the selection', b'every transformation that preserves the action and fixes the background is of the recorded form.', b'the open step holds', b'proves the open step', b'affinity lemma is proved']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim token present: %r' % tok
_ctl = payload.replace(b'Hence there are real constant matrices', b'Hence the open step holds and there are real constant matrices', 1)
assert _ctl != payload and any(_ctl.count(t) for t in OVERCLAIM), 'overclaim guard is vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL overclaim guard fires on injected "the open step holds"' % len(OVERCLAIM))
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens')
# negative probes on the CRLF insertion: withdrawn r1 wordings absent; each probe
# fires when its wording is injected back (positive control)
for w in WITHDRAWN:
    assert payload.count(w) == 0, 'withdrawn r1 wording in INS: %r' % w
    _inj = payload.replace(b'Hence there are real constant matrices', w + b' Hence there are real constant matrices', 1)
    assert _inj != payload and _inj.count(w) == 1, 'withdrawn-wording probe is vacuous: %r' % w
print('NEG    INS free of %d withdrawn r1 wordings; CTRL each probe fires on injection' % len(WITHDRAWN))

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.' + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))

# controls for the two generator-side guards
mut_status = payload.replace(b'Hence there are real constant matrices', b'CRITICAL PATH: Hence there are real constant matrices', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'Hence there are real constant matrices'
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
lines.append('r2 source = byte surgery of payload_src_r1.tex (sha1 %s, %d B): F1, F2, F3a, F3b exactly once; changed LF source lines %s' % (R1_SRC_SHA1, R1_SRC_LEN, changed))
lines.append('negative probes: %d withdrawn r1 wordings absent from r2, each probe fires on the r1 source' % len(WITHDRAWN))
lines.append('kit selftest: %s' % SELFTEST_LINE)
lines.append('kit payload guards: CLEAN; kit positive controls: all fired; '
             'generator CTRLs: escape-survival, closer-presence, scope, overclaim, '
             'status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence')

with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')