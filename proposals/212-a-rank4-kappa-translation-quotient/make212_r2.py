# -*- coding: utf-8 -*-
"""Generator for proposal 212 round 2 (insert-only paragraph before "Missing step.").

Records, after the item-210 paragraph: the constant shifts are the joint kernel of the
derivations; the maps T_c + kappa compose by [[R,0],[mu,M]] (semidirect product); every
recorded use of the symmetry class (Delta S, j_P, h_fl, L_P, K_0, H_quad, lifting rule,
modular comparison, Fock data) reads configurations only modulo constant shifts; lifts of
the flow with nonzero shift; the uses that see kappa.
Pins PRE (sha1 e79fa4bb..., 1,274,533 B), loads payload_src_r2.tex (review-212-r1 clauses (a)-(c)), runs the kit guards
with positive controls, splices before the unique two-line anchor.
Template: proposals/210-a-rank4-affinity-kappa/make210_r2.py.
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
PRE_SHA1 = 'e79fa4bbed6fdabc0f58a9c15d5349bc021d5146'
PRE_LEN = 1274533

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r2 payload pins (computed against payload_src_r2.tex)
SRC_SHA1 = 'b3e3e0f81cf313dd370317fb7252ee6241ba1855'
SRC_LEN = 7769
INS_SHA1 = '8d6c5feefce5084f111b88510d228b9826b3890a'
INS_LEN = 7800
INS_CRLF = 30
POST_LEN = PRE_LEN + INS_LEN

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
# the anchor directly follows the item-210 paragraph
assert pre[:i].endswith(b'derive the dictionary assumption, and close nothing in Problem~A.' + CRLF + CRLF)
assert pre[max(0, i - 4000):i].count(b'They do not derive the continuity, the compatibility with finite-rank truncation') == 1, 'anchor not after the item-210 paragraph'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-210 paragraph; heading-only occurs 9 times'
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
for cmd, want in ((b'nu', None), (b'neq', None), (b'mapsto', None), (b'kappa', None), (b'mu', None), (b'mathsf', None), (b'mathcal', None), (b'mathfrak', None), (b'operatorname', None), (b'hat', None), (b'times', None)):
    n_src, n_pay = raw.count(BS + cmd), payload.count(BS + cmd)
    assert n_src == n_pay and n_src > 0 and (want is None or n_src == want), (cmd, n_src, n_pay)
    # bare-token guard (word-boundary), with its own control: removing one backslash must create a bare token
    pat = rb'(?<![A-Za-z' + BS + BS + rb'])' + cmd + rb'(?![A-Za-z])'
    assert len(re.findall(pat, raw)) == 0, 'bare %r token without backslash' % cmd
    _m = re.search(BS + BS + cmd + rb'(?![A-Za-z])', raw)
    assert _m is not None, 'no standalone %r command to build the control from' % cmd
    _ctl = raw[:_m.start()] + b' ' + raw[_m.start() + 1:]   # backslash replaced by a space -> bare token
    assert len(re.findall(pat, _ctl)) == 1, 'bare-%r guard vacuous' % cmd
print('GUARD  backslash survival: nu, neq, mapsto, kappa, mu, mathsf, mathcal, mathfrak, operatorname, hat, times all carry their backslash')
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
    (BS + b'paragraph{The constant shift ' + BS + b'(' + BS + b'kappa' + BS + b') and the uses of the symmetry class', 'heading'),
    (b'are fixed by the background alone', 'intrinsic-quotient'),
    (b'is exactly the set of constant shifts', 'joint-kernel'),
    (b'begin{pmatrix}R&0' + BS + BS + b' ' + BS + b'mu&M' + BS + b'end{pmatrix}', 'block-matrix'),
    (b'the group is the semidirect product of the two', 'semidirect'),
    (b'bounded for the Hilbert--Schmidt norm for every', 'HS-bounded'),
    (b'lies in the constant shifts alone', 'discontinuity-location'),
    (b'continuity included, holds for', 'quotient-conditions'),
    (b'read the configurations only through these classes', 'uses-factor'),
    (b'the one-parameter groups available to that selection are those of the class', 'jP-selection'),
    (b'Lifts of the flow with a nonzero shift exist', 'lift-witness'),
    (b'has the same content for both', 'jP-same-content'),
    (b'so none of them depends on', 'comparison-blind'),
    (b'which is the same for every lift', 'HD-blind'),
    (b'The uses that do see', 'sensitive-uses'),
    (b'holds exactly when ' + BS + b'(' + BS + b'kappa=0' + BS + b')', 'recorded-form-iff'),
    (b'is harmless without compatibility with finite-rank truncation and without norm continuity', 'harmless'),
    (b'The shift itself stays undetermined', 'undetermined'),
    (b'They do not derive compatibility with finite-rank truncation', 'scope'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS)
      + ', '.join(lbl for _, lbl in PINS))
# ---- r2: review-212-r1 findings 1-3 -- the replaced r1 wordings are gone, the r2 wordings present once
R1_GONE = [
    (b'and an identification of the generator of the flow with', 'F1 r1 H_D clause'),
    (b'which would compare operators on the Fock space over', 'F1 r1 Fock-space clause'),
    (b'sees the flow only through its action on the fluctuations', 'F1 r1 sees-the-flow clause'),
    (b'such as a mass term.', 'F2 r1 unqualified mass term'),
    (b'no covariance under conjugations fixes', 'F3 r1 general covariance claim'),
    (b'the trace being invariant under them', 'F3 r1 trace-invariance reason'),
]
R2_NEW = [
    (b'so none of them depends on ' + BS + b'(' + BS + b'kappa' + BS + b'); the generator ' + BS + b'(' + BS
     + b'mathsf L_{' + BS + b'mathrm P}' + BS + b') of the flow, whose identification with ' + BS + b'(H_D' + BS
     + b') of Definition~' + BS + b'ref{def:rhoD} is not treated here, is the generator of its action on the fluctuations', 'F1 r2 clause'),
    (b'such as a mass term, where it is defined.', 'F2 r2 clause'),
    (b'and, by the preceding paragraph, covariance under ' + BS + b'(' + BS + b'mathcal U_0' + BS + b') and under the '
     + BS + b'(U_{' + BS + b'alpha,n}' + BS + b') leaves ' + BS + b'(' + BS + b'mu' + BS + b') free.', 'F3 r2 clause'),
]
for needle, label in R1_GONE:
    assert payload.count(needle) == 0, 'replaced r1 wording still present: %s' % label
    r1_payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
    assert r1_payload.count(needle) == 1, 'r1-gone guard vacuous for %s (not found in r1)' % label
for needle, label in R2_NEW:
    mut = pin(payload, needle, label)
    assert mut.count(needle) == 0
print('GUARD  replaced r1 wordings absent (%d); CTRL each one is present exactly once in the r1 payload' % len(R1_GONE))
print('GUARD  r2 clause pins present exactly once (%d): %s' % (len(R2_NEW), ', '.join(l for _, l in R2_NEW)))
_inj = payload.replace(b'such as a mass term, where it is defined.', b'such as a mass term.', 1)
assert _inj != payload and any(_inj.count(n) for n, _ in R1_GONE), 'r1-gone guard does not fire on a reverted clause'
print('CTRL   r1-gone guard fires when clause (b) is reverted to its r1 wording')
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')
scope = b'They do not derive compatibility with finite-rank truncation'
mut_scope = payload.replace(scope, b'', 1)
assert mut_scope != payload and mut_scope.count(scope) == 0
print('CTRL   scope pin fires when the scoping sentence is removed')
assert payload.count(b'is now closed') == 0
assert payload.count(BS + b'label{') == 0
assert payload.count(BS + b'cite') == 0
assert b'Status:' not in payload
OVERCLAIM = [b'is full:', b'is therefore the full symmetry group', b'fullness is proved', b'resolves the selection',
             b'the open step holds', b'proves the open step', b'affinity lemma is proved', b'Problem~A is closed',
             b'kappa vanishes for every', b'is pure gauge', b'is a gauge transformation', b'derived from the matrix model',
             b'follows from the matrix model', b'the matrix model implies', b'kappa=0 is derived', b'removes ' + BS + b'(' + BS + b'kappa',
             b'identifies the generator', b'is identified with ' + BS + b'(H_D', b'selection of ' + BS + b'(' + BS + b'mathsf j_{' + BS + b'mathrm P}' + BS + b') is derived',
             b'every transformation that preserves the action and fixes the background is of the recorded form',
             b'no covariance under conjugations fixes', b'which would compare operators on the Fock space']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim token present: %r' % tok
_ctl = payload.replace(b'The shift itself stays undetermined', b'The shift is pure gauge. The shift itself stays undetermined', 1)
assert _ctl != payload and any(_ctl.count(t) for t in OVERCLAIM), 'overclaim guard is vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL overclaim guard fires on an injected "is pure gauge"' % len(OVERCLAIM))
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.' + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))

mut_status = payload.replace(b'The shift itself stays undetermined', b'CRITICAL PATH: The shift itself stays undetermined', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'has the same content for both'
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
