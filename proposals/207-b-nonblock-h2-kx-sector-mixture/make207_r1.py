# -*- coding: utf-8 -*-
"""Generator for proposal 207 round 1: insert-only paragraph in the Problem B section, immediately
after the item-165 paragraph (first-order Sigma-data about radial nonconstant backgrounds) and
before the unique two-line anchor of the paragraph on the nearest published statements.
Pins PRE, loads payload_src_r1.tex, runs the kit guards with positive controls, splices, writes
appH-spliced-r1.tex and splice-r1.txt. Run from the repository root:
    python -B proposals/207-b-nonblock-h2-kx-sector-mixture/make207_r1.py"""
import contextlib, hashlib, io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
print(_buf.getvalue().strip().splitlines()[-1])

BS, CRLF = bytes([92]), bytes([13, 10])
REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '4ece007146c23cf94897b305ad01dff865b43d6b', 1232462
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
HEAD = BS + b'paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}'
ANCHOR = HEAD + CRLF + b'The nearest published analogues compute entanglement of matrix degrees of freedom'
PREV = b'and the insertion datum says nothing about stationarity of ' + BS + b'(S_D' + BS + b'). Problem~B remains open and PROGRAMME CONDITIONAL.' + CRLF + CRLF

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B  CRLF=%d bareLF=%d' % (pk.sha1(pre), len(pre), pre.count(CRLF), pre.count(b'\n') - pre.count(CRLF)))
assert pre.count(ANCHOR) == 1 and pre.count(HEAD) == 1, 'anchor/heading not unique'
i = pre.index(ANCHOR)
assert pre[i - len(PREV):i] == PREV, 'anchor is not immediately after the item-165 paragraph'
sec_b, sec_next = pre.index(BS + b'section{Problem B: replica Ward identity}'), pre.index(BS + b'section{', pre.index(BS + b'section{Problem B') + 1)
assert sec_b < i < sec_next, 'anchor outside the Problem B section'
print('GUARD  two-line anchor unique at PRE line %d, preceded by the item-165 closer, inside sec:status-B' % pk.line_of(pre, i))
n_closer_pre = pre.count(CLOSER)
print('PRE    B closer count %d' % n_closer_pre)

raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert b'\r' not in raw, 'payload source must be pure LF'
payload = pk.to_crlf_payload(raw)
ind = (raw.rstrip(b'\n') + b'\n\n').replace(b'\n', CRLF)
assert ind == payload and b'\n' not in payload.replace(CRLF, b''), 'CRLF re-derivation disagrees'
print('PAYLOAD source %d B sha1 %s -> INS %d B sha1 %s CRLF=%d' % (len(raw), pk.sha1(raw), len(payload), pk.sha1(payload), payload.count(CRLF)))
diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed: %r' % diff
bad = payload.replace(BS + b'operatorname', b'operatorname', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('GUARD  escape survival identical; CTRL fires on one removed backslash')
cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=CLOSER)
with contextlib.redirect_stdout(io.StringIO()) as kb:
    pk.check_payload(payload, cfg)
for line in kb.getvalue().splitlines():
    if line.startswith(('payload guards', 'CTRL')):
        print(line)

# ---- content pins (each exactly once), each with a mutation control
PINS = [
    (BS + b'paragraph{Sector mixtures of the first-order ' + BS + b'(' + BS + b'Sigma' + BS + b')-data and the weight ' + BS + b'(' + BS + b'kappa_X' + BS + b') (conditional; not closure).}', 'heading'),
    (b'N_w=' + BS + b'sum_iw_i' + BS + b'operatorname{tr}' + BS + b'mathbb I_i=N_s+2-4n_D', 'N_w'),
    (BS + b'mathsf D[E_s]=-4F\'(0)F(0)^{-3}' + BS + b',' + BS + b'delta a', 'datum-Es'),
    (BS + b'mathsf D[' + BS + b'operatorname{tr}(B_' + BS + b'sigma B^' + BS + b'sigma)]=' + BS + b'mathsf D[X]=0', 'silence'),
    (b'differ by the fibre trace ' + BS + b'(4' + BS + b')', 'fibre-trace'),
    (b'-4(4a+c)F\'(0)F(0)^{-3}', 'mixture'),
    (b'if and only if ' + BS + b'(c=-4a' + BS + b')', 'cancel-iff'),
    (b'enters the first-order datum of no combination', 'kappa-drops'),
    (b'-4N_wF\'(0)F(0)^{-3}', 'weighted'),
    (b'vanishes for no content', 'no-content'),
    (b'selects no other combination', 'SU-linear'),
    (b'8b^2' + BS + b'bigl(F(0)Q\'(0)+4F\'(0)Q(0)' + BS + b'bigr)F(0)^{-3}', 'DR'),
    (b'-2b^2Q\'(0)F(0)^{-2}', 'weitz-residue'),
    (b'These data depend on ' + BS + b'(Q' + BS + b') only through ' + BS + b'(Q(0)' + BS + b')', 'Q0-only'),
    (b'they say nothing about stationarity of ' + BS + b'(S_D' + BS + b')', 'scope-stationarity'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    n = payload.count(needle)
    assert n == 1, 'pin %s occurs %d times' % (label, n)
    mut = payload.replace(needle, b'', 1)
    assert mut.count(needle) == 0 and mut != payload, 'pin %s mutation control dead' % label
print('GUARD  content pins exactly once (%d), each with a firing removal control: %s' % (len(PINS), ', '.join(l for _, l in PINS)))
OVERCLAIM = [b'is derived', b'establishes stationarity', b'is closed', b'closes Problem', b'is admissible because',
             b'emergent metric is', b'Assumption~' + BS + b'ref{ass:EE} is derived', b'Status:', BS + b'cite', BS + b'label{']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, 'overclaim/forbidden token %r' % tok
ctl = payload.replace(b'vanishes for no content', b'vanishes for no content, so stationarity is derived', 1)
assert any(ctl.count(tok) for tok in OVERCLAIM), 'overclaim guard vacuous'
ctl2 = payload.replace(CLOSER, BS + b'label{x}' + CLOSER, 1)
assert any(ctl2.count(tok) for tok in OVERCLAIM), 'label guard vacuous'
print('GUARD  overclaim/forbidden tokens absent (%d); CTRL fires on injected "is derived" and on an injected label' % len(OVERCLAIM))
assert payload.count(b'PROGRAMME CONDITIONAL') == 1 and payload.count(b'Problem~B') == 1
print('GUARD  one status sentence (Problem~B 1x, PROGRAMME CONDITIONAL 1x)')

post = pk.splice_before(pre, ANCHOR, payload)
assert post == pre[:i] + payload + pre[i:] and len(post) == len(pre) + len(payload)
assert post.count(CLOSER) == n_closer_pre + 1
assert post.count(b'\n') == post.count(CRLF), 'bare LF in POST'
with open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb') as fh:
    fh.write(post)
with contextlib.redirect_stdout(io.StringIO()) as rb:
    lines = pk.splice_report(pre, payload, post, ANCHOR)
lines += ['B closer count PRE %d -> POST %d' % (n_closer_pre, post.count(CLOSER)),
          'POST CRLF=%d bareLF=0' % post.count(CRLF)]
open(os.path.join(HERE, 'splice-r1.txt'), 'w', newline='\n').write('\n'.join(lines) + '\n')
for l in lines:
    print(l)
print('MAKE207 PASS')
