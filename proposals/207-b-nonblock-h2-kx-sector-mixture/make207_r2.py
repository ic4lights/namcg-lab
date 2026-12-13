# -*- coding: utf-8 -*-
"""Generator for proposal 207 round 2 (revision of r1; no new mathematics).
Step 0: byte surgery payload_src_r1.tex -> payload_src_r2.tex applying review-r1 snippet (a)-(e) verbatim,
each replacement asserted exactly once, then zero remaining N_w. Steps 1-: as r1 (PRE pin, kit guards with
positive controls, canonical splice before the unique two-line anchor), writing appH-spliced-r2.tex, splice-r2.txt.
Run from the repository root:
    python -B proposals/207-b-nonblock-h2-kx-sector-mixture/make207_r2.py"""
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
# ---- step 0: surgery
r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert (pk.sha1(r1), len(r1)) == ('52ecff1991050e0a3832ee143ea86b1a0d7ffcd7', 6168), 'r1 source pin'
A_START = b'With the weights of the paragraph on the replica cone coefficient'
A_END = b'at Poisson bivectors.'
assert r1.count(A_START) == 1 and r1.count(A_END) == 1, 'snippet (a) boundaries not unique'
a0 = r1.index(A_START); a1 = r1.index(A_END) + len(A_END)
assert a0 < a1
A_OLD = r1[a0:a1]
A_NEW = (r'With the weights of the paragraph on the replica cone coefficient and of the paragraph on fermionic content (scalars \(1\), connection sector \(1\), ghosts \(-2\) with the endomorphism \(E_s\), Dirac fields \(-1\)),' '\n'
         r'\[' '\n'
         r'  \sum_iw_i\operatorname{tr}E_i=N_{\mathrm{tot}}E_s+\kappa_X\operatorname{tr}(B_\sigma B^\sigma),' '\n'
         r'\]' '\n'
         r"with \(N_{\mathrm{tot}}=N_s+2-4n_D\) and \(\kappa_X=1-\tfrac12n_D\) as in the paragraph on content dependence of the logarithmic comparison, where this split is recorded as \(\bar a_1=N_{\mathrm{tot}}(\tfrac R6-e)+\kappa_XX'\); \(\kappa_X\) is the coefficient of \(\rho^2X\), since \(\operatorname{tr}(B_\sigma B^\sigma)=-X\) at Poisson bivectors.").encode('ascii')
REPL = [
    ('a', A_OLD, A_NEW),
    ('b', r'For \(n_D=0\) one has \(N_w=N_{\mathrm{tot}}=N_s+2\geq2\)'.encode(), r'For \(n_D=0\) one has \(N_{\mathrm{tot}}=N_s+2\geq2\)'.encode()),
    ('c', r'The value \(N_w=0\) occurs at \((N_s,n_D)=(6,2)\), where also \(\kappa_X=0\).'.encode(),
          r'The value \(N_{\mathrm{tot}}=0\) requires \(N_s+2=4n_D\), for example \((N_s,n_D)=(6,2)\), where also \(\kappa_X=0\).'.encode()),
    ('d', r'This is the Weitzenb\"ock identity quoted in'.encode(), r'This follows from the Weitzenb\"ock identity quoted in'.encode()),
    ('e', r'The equality of the entropy and induced coefficients recorded in that paragraph holds for each sector separately, with vanishing contact terms, so it is linear in the weights and selects no other combination.'.encode(),
          r'The equality of the entropy and induced coefficients recorded in that paragraph holds for each sector separately at order \(\LUV^2\), with vanishing contact terms and no dependence on the endomorphisms, so it is linear in the weights and selects no combination.'.encode()),
]
src = r1
for tag, old, new in REPL:
    n = src.count(old)
    assert n == 1, 'replacement (%s) old text occurs %d times' % (tag, n)
    src = src.replace(old, new, 1)
    assert src.count(new) == 1, 'replacement (%s) new text not unique' % tag
    print('SURGERY (%s) exactly once: -%d B +%d B' % (tag, len(old), len(new)))
NW, NTOT = b'N_w', b'N_' + b'{' + BS + b'mathrm{tot}}'
n_rem = src.count(NW)
assert n_rem == 3, 'expected 3 remaining N_w after (a)-(c), found %d' % n_rem
src = src.replace(NW, NTOT)
assert src.count(NW) == 0, 'N_w survived'
print('SURGERY (b) remaining N_w -> N_{\\mathrm{tot}}: %d replaced; N_w left: %d' % (n_rem, src.count(NW)))
# negative guards on the r2 source, each with a firing control (injected into a copy)
NEG = [(NW, 'N_w'), (r'The value \(N_w=0\) occurs at'.encode(), 'old-c'), (b'This is the Weitzenb', 'old-d'),
       (REPL[4][1], 'old-e'), (b'selects no other combination', 'old-e-tail'), (b'N_w=N_' + b'{', 'old-b')]
for tok, lab in NEG:
    assert src.count(tok) == 0, 'negative %s present' % lab
    ctl = src + tok
    assert ctl.count(tok) == 1, 'negative %s control dead' % lab
print('GUARD  negatives absent in r2 source (%d): %s; CTRL fires on each injection' % (len(NEG), ', '.join(l for _, l in NEG)))
assert src.count(NTOT) == 8, 'N_tot count %d' % src.count(NTOT)
print('GUARD  N_{\\mathrm{tot}} occurs 8x in r2 source (a:3, b:1, c:1, remaining:3)')
assert all(c in (9, 10) or 32 <= c < 127 for c in src) and b'\r' not in src and b'\t' not in src, 'control/non-ASCII bytes'
assert any(not (c in (9, 10) or 32 <= c < 127) for c in src + bytes([7])), 'control-byte guard vacuous'
print('GUARD  r2 source pure printable ASCII + LF; CTRL fires on injected BEL')
assert src.endswith(b'\n') and not src.endswith(b'\n\n')
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(src)
raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert raw == src
print('SOURCE r2 %d B sha1 %s (r1 %d B -> r2 %d B, delta %+d)' % (len(raw), pk.sha1(raw), len(r1), len(raw), len(raw) - len(r1)))

# ---- step 1: PRE pin and anchor (unchanged from r1)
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
for tok, lab in NEG + [(b'This follows from the Weitzenb', 'new-d'), (b'where this split is recorded as', 'new-a')]:
    assert pre.count(tok) == 0, 'PRE already contains %s' % lab
print('GUARD  PRE contains none of the negative or new phrases (so POST counts are payload counts)')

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
for cmd in (b'mathrm', b'LUV', b'bar', b'tfrac', b'kappa', b'rho', b'beta'):
    assert raw.count(BS + cmd) == payload.count(BS + cmd) > 0, 'backslash-%s lost' % cmd.decode()
print('GUARD  backslash survival of new-text commands (mathrm, LUV, bar, tfrac, kappa, rho, beta) counted')
cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=CLOSER)
with contextlib.redirect_stdout(io.StringIO()) as kb:
    pk.check_payload(payload, cfg)
for line in kb.getvalue().splitlines():
    if line.startswith(('payload guards', 'CTRL')):
        print(line)

# ---- content pins (each exactly once), each with a mutation control
PINS = [
    (BS + b'paragraph{Sector mixtures of the first-order ' + BS + b'(' + BS + b'Sigma' + BS + b')-data and the weight ' + BS + b'(' + BS + b'kappa_X' + BS + b') (conditional; not closure).}', 'heading'),
    (BS + b'sum_iw_i' + BS + b'operatorname{tr}E_i=N_{' + BS + b'mathrm{tot}}E_s+' + BS + b'kappa_X', 'split'),
    (b'as in the paragraph on content dependence of the logarithmic comparison, where this split is recorded as', 'recorded'),
    (BS + b'tfrac12' + BS + b'operatorname{tr}(B_' + BS + b'sigma B^' + BS + b'sigma)', 'dirac-identity'),
    (BS + b'mathsf D[E_s]=-4F\'(0)F(0)^{-3}' + BS + b',' + BS + b'delta a', 'datum-Es'),
    (BS + b'mathsf D[' + BS + b'operatorname{tr}(B_' + BS + b'sigma B^' + BS + b'sigma)]=' + BS + b'mathsf D[X]=0', 'silence'),
    (b'differ by the fibre trace ' + BS + b'(4' + BS + b')', 'fibre-trace'),
    (b'-4(4a+c)F\'(0)F(0)^{-3}', 'mixture'),
    (b'if and only if ' + BS + b'(c=-4a' + BS + b')', 'cancel-iff'),
    (b'enters the first-order datum of no combination', 'kappa-drops'),
    (b'-4N_{' + BS + b'mathrm{tot}}F\'(0)F(0)^{-3}', 'weighted'),
    (b'vanishes for no content', 'no-content'),
    (b'requires ' + BS + b'(N_s+2=4n_D' + BS + b'), for example', 'm1-line'),
    (b'at order ' + BS + b'(' + BS + b'LUV^2' + BS + b'), with vanishing contact terms and no dependence on the endomorphisms', 'm3-why'),
    (b'selects no combination', 'SU-linear'),
    (b'8b^2' + BS + b'bigl(F(0)Q\'(0)+4F\'(0)Q(0)' + BS + b'bigr)F(0)^{-3}', 'DR'),
    (BS + b'tfrac14N_{' + BS + b'mathrm{tot}}' + BS + b'mathsf D[R_G]', 'quarter-RG'),
    (b'This follows from the Weitzenb' + BS + b'"ock identity quoted in', 'm2-follows'),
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
for tok, lab in NEG:
    assert payload.count(tok) == 0, 'negative %s in INS' % lab
    assert (payload + tok).count(tok) == 1, 'INS negative %s control dead' % lab
print('GUARD  negatives absent in INS (%d); CTRL fires on each injection' % len(NEG))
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
for tok, lab in NEG:
    assert post.count(tok) == pre.count(tok) == 0, 'negative %s in POST' % lab
print('GUARD  negatives absent in POST')
with open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb') as fh:
    fh.write(post)
with contextlib.redirect_stdout(io.StringIO()) as rb:
    lines = pk.splice_report(pre, payload, post, ANCHOR)
lines += ['B closer count PRE %d -> POST %d' % (n_closer_pre, post.count(CLOSER)),
          'POST CRLF=%d bareLF=0' % post.count(CRLF),
          'payload source r2 sha1 %s %d B' % (pk.sha1(raw), len(raw))]
open(os.path.join(HERE, 'splice-r2.txt'), 'w', newline='\n').write('\n'.join(lines) + '\n')
for l in lines:
    print(l)
print('MAKE207 r2 PASS')
