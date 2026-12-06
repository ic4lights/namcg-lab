# -*- coding: utf-8 -*-
"""Item 173 r1 payload generator.
Pins PRE (current appH, items 170-172 integrated), loads payload_src_r1.tex, runs the payload_kit guards and
their positive controls, a backslash-survival guard with its own controls, required-token, no-ref and
forbidden-token guards (each with a positive control), a notation-collision check against sec:status-A of PRE
(new symbols must be absent there; reused symbols of items 170-172 must be present there; each with a positive
control), and the canonical splice directly before the Problem A Missing-step paragraph (directly after the
item-172 paragraph). Writes payload-r1.bin and appH-spliced-r1.tex in the proposal folder.
Run from the repo root:
    python proposals/173-a-rank4-higher-order-d-transcription/make173.py
All byte literals containing backslashes are raw (rb'...')."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/173-a-rank4-higher-order-d-transcription'
PRE_SHA1 = '6b78f57bfe32fe5059dffa0a689a5ef3e09396b1'
PRE_LEN = 1071999
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = (rb'These are exact operator identities at every base point, an exact layer-cake identity'
             rb' and two-sided bounds with explicit collar terms at the recorded frame, and uniform relative bounds'
             rb' whose constant is not computed; they do not treat base points off the frame for the window values,'
             rb' select the Weyl pair or the ordering datum, supply a continuum limit, treat fluctuations or identify'
             rb' the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.'
             + b'\r\n\r\n' + ANCHOR)

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE pin OK: sha1 %s %d B' % (PRE_SHA1, PRE_LEN))
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-172 paragraph'
print('anchor unique; directly preceded by the item-172 closer: OK')
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
print('payload_src_r1.tex sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
payload = pk.to_crlf_payload(src)

FORBIDDEN = [
    ('forbid-kappa', rb'\\kappa'),                        # ordering family Q^kappa
    ('forbid-delta', rb'\\delta'),                        # Weyl-pair shift
    ('forbid-real-multiindex-wirtinger', rb'\\partial_\\zeta(?![_A-Za-z])'),   # 170: \partial_\zeta^{beta} is the REAL multi-index
    ('forbid-partial-pbar', rb'\\partial_\{\\bar'),       # Wirtinger fields are \mathsf Z, \mathsf P only
    ('forbid-M-jacobian', rb'M\^a_I'),                    # M is the frozen map here
    ('forbid-N-jet', rb'N\^a_\{IK\}'),                    # N is the truncation order / N_k components here
    ('forbid-ad-subscript', rb'\\operatorname\{ad\}_'),   # existing style: \operatorname{ad}X_k
    ('forbid-comparative', rb'closer to'),
    ('forbid-old-closer', rb'remains OPEN'),
    ('forbid-stirling-word', rb'Stirling'),               # not defined in the manuscript
]
cfg = pk.GuardConfig(
    closer=b'and it closes nothing in Problem~A.\r\n\r\n',
    closer_token=b'closes nothing in Problem~A',
    cite_keys=set(),
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)
for name, inj in (('forbid-kappa', rb' \(\kappa\) '), ('forbid-delta', rb' \(\delta\) '),
                  ('forbid-real-multiindex-wirtinger', rb' \(\partial_\zeta f\) '), ('forbid-partial-pbar', rb' \(\partial_{\bar p}\) '),
                  ('forbid-M-jacobian', rb' \(M^a_I\) '), ('forbid-N-jet', rb' \(N^a_{IK}\) '),
                  ('forbid-ad-subscript', rb' \(\operatorname{ad}_w\) '), ('forbid-comparative', b' closer to '),
                  ('forbid-old-closer', b' Problem~A remains OPEN. '), ('forbid-stirling-word', b' Stirling ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
assert 'forbid-real-multiindex-wirtinger' not in pk.guards(pk._inject(payload, rb' \(\partial_{\zeta_1}\) '), cfg)
print('negative control: injected \\partial_{\\zeta_1} leaves forbid-real-multiindex-wirtinger silent')

# backslash survival
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (rb'\varepsilon', rb'\bar', rb'\binom', rb'\iota', rb'\Theta', rb'\mathsf', rb'\frac', rb'\tfrac'):
    assert tok in payload, tok
for a_, b_ in ((rb'\varepsilon', b'\x0barepsilon'), (rb'\bar', b'\x08ar'), (rb'\frac', b'\x0crac'), (rb'\tfrac', b'\tfrac')):
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())

# required tokens (central equations verbatim)
REQ = (rb'\mathsf Z=\tfrac12\bigl(\partial_{\zeta_1}-\mathrm i\partial_{\zeta_2}\bigr)',
       rb'\mathsf P=\tfrac12\bigl(\partial_{p_1}+\mathrm i\partial_{p_2}\bigr)',
       rb'D_w=D_0+\mathrm iD_1,\qquad D_z=D_2+\mathrm iD_3',
       rb'\(D_w=\ell z(\partial_2-\mathrm i\partial_3)\) and \(D_z=-\ell z(\partial_0-\mathrm i\partial_1)\)',
       rb'\([D_w,D_z]=2\ell D_z\)',
       rb'\(D_w(w/z)=-2\ell\,w/z\)',
       rb'\mathsf P=-\frac{D_z}{2\ell}',
       rb'\mathsf Z=-\frac{1}{2z}\Bigl(D_w-\frac wz\,D_z\Bigr)',
       rb'\(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\)',
       rb"\mathsf Z^m\mathsf P^{m'}=\Bigl(-\frac{\ell}{z}\Bigr)^{m}\sum_{j=0}^{m}\binom mj\Bigl(\frac wz\Bigr)^{j}",
       rb"\prod_{\iota=j}^{m-1}\Bigl(\frac{D_w}{2\ell}-\iota\Bigr)\Bigl(-\frac{D_z}{2\ell}\Bigr)^{j+m'}",
       rb'sum to \(m!/j!\)',
       rb'B_n(f,g)=\mathrm i^n\!\!\sum_{m_1+m_2+m_3+m_4=n}\!\frac{(-1)^{m_3+m_4}}{m_1!\,m_2!\,m_3!\,m_4!}',
       rb'\bigl(\mathsf Z^{m_1}\bar{\mathsf Z}^{m_2}\mathsf P^{m_3}\bar{\mathsf P}^{m_4}f\bigr)',
       rb'\bigl(\mathsf P^{m_1}\bar{\mathsf P}^{m_2}\mathsf Z^{m_3}\bar{\mathsf Z}^{m_4}g\bigr)',
       rb'\(B_1(f,g)=-\tfrac{\mathrm i}{2}(\Theta^{-1})_{kl}\,D_kf\,D_lg\)',
       rb'\frac{1}{n!}\Bigl(-\frac{\mathrm i}{2}\,(\Theta^{-1})_{kl}\,D_k\otimes D_l\Bigr)^{n}',
       rb'nonzero only for \(a=0,1\), with entries \(\pm\ell\)',
       rb'B_2(x_0,\chi)+\mathrm iB_2(x_1,\chi)=-\ell\,\mathsf Z\mathsf P\chi=-\frac{1}{4z}\Bigl(D_w-\frac wz\,D_z\Bigr)D_z\chi',
       rb'\((D^*_w/(2\ell))^{m-j}\)',
       rb'\binom mj\frac{m!}{j!}\,',
       rb"\frac{\sup|\ell/z|^{m}\,\sup|w/z|^{j}}{(2\ell)^{j+m'}}",
       rb"\frac{\sup|\ell/z|^{m}\,\sup|w/z|^{j}}{(2\ell)^{j+m'}}\,\mathcal K_j(h)",
       rb"\mathcal K_j(h)=\max_{0\le\iota\le m-j}\,(2\ell)^{-\iota}\,",
       rb"\bigl\|(\operatorname{ad}X_w)^{\iota}(\operatorname{ad}X_z)^{j+m'}Q(h)\bigr\|_{\mathrm{HS}}",
       rb"\(\ell/(r_*-s')\) and \((|w_*|+t')/(r_*-s')\)",
       rb'\le2^N\sum_{k=0}^{N}\frac{\|\mathsf Z^k\mathsf P^{N-k}f\|_A\,\bigl\|Q(\mathsf P^k\mathsf Z^{N-k}g)\bigr\|_{\mathrm{HS}}}{k!\,(N-k)!}',
       rb'\(K^{\mathbb C}_N\varepsilon^N\|Q(g)\|_{\mathrm{HS}}\)',
       rb'\(\Delta_\zeta=4\mathsf Z\bar{\mathsf Z}\) and \(\Delta_p=4\mathsf P\bar{\mathsf P}\)',
       b'give no closed form for',
       b'do not compute the norms of the shorter words for given profiles')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
assert any(t not in payload.replace(rb'\iota', rb'i') for t in REQ)
assert any(t not in payload.replace(rb'2^N\sum', rb'\sum', 1) for t in REQ)
print('CTRL-FIRED required-tokens (\\iota and 2^N mutations)')
assert rb'\ref{' not in payload and rb'\cite' not in payload
assert rb'\ref{' in payload + rb'\ref{x}'
print('CTRL-FIRED no-ref guard')

# notation-collision check against sec:status-A of PRE
a0 = pre.index(rb'\section{Problem A: matrix-to-modular map}')
a1 = pre.index(rb'\section{Problem B: replica Ward identity}')
secA = pre[a0:a1]
NEW = [rb'\mathsf Z', rb'\mathsf P', rb'D_w', rb'D_z', rb'D_{\bar w}', rb'D_{\bar z}', rb'\iota', rb'X_w', rb'X_z',
       rb'K^{\mathbb C}', rb'D^*_k', rb'D^*_w', rb'm_1', rb"m'", rb'\binom', rb'\mathcal K']
def collisions(sec):
    return [t.decode() for t in NEW if t in sec]
col = collisions(secA)
print('notation-collision (new symbols absent from sec:status-A of PRE): ' + ('CLEAN' if not col else repr(col)))
assert not col
for t in (rb'\mathsf Z', rb'D_w', rb'\iota'):
    assert t.decode() in collisions(secA + b' \\(' + t + b'\\) '), 'collision control dead for ' + t.decode()
print('CTRL-FIRED notation-collision (\\mathsf Z, D_w, \\iota injected into a copy of sec:status-A)')
REUSED = [rb'D_k=\Theta_{kl}\partial_l', rb'B^*_n(f,g)', rb'\|h\|_A', rb'\mathcal D_n', rb'\partial_{p_j}=-D_{j+1}/\ell',
          rb'\varepsilon=\frac{\ell r_*}{st}', rb'R=\operatorname{diag}(\ell/s,\ell/s,r_*/t,r_*/t)', rb'w=x_0+\mathrm ix_1',
          rb'z=x_2+\mathrm ix_3', rb'Q_*(h)=W(h\circ M)', rb'(\mathrm i^{-1}\operatorname{ad}X_k)^mQ(f)=Q(D_k^mf)',
          rb'\Delta_p=(D_2^2+D_3^2)/\ell^2', rb'\sigma(a,b)=a_\zeta\cdot b_p-a_p\cdot b_\zeta', rb'paragraph{Matrix-side selection',
          rb'\chi\) be real, smooth and compactly supported in \(\Omega\)']
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol definitions present in sec:status-A: ' + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'\mathcal D_n', b'XX')], 'reused control dead'
print('CTRL-FIRED reused-symbol check (\\mathcal D_n removed from a copy)')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
print('POST recomputed by slicing: OK')
open(os.path.join(D, 'payload-r1.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r1.tex'), 'wb').write(post)
print('wrote payload-r1.bin and appH-spliced-r1.tex')
