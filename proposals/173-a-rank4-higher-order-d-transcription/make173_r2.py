# -*- coding: utf-8 -*-
"""Item 173 r2 payload generator (new file; r1 generator make173.py, sha1 da0dba74f8bc10bf292d5363fa4768557409922d,
is left unchanged).
Pins PRE (appH, items 170-172 integrated; unchanged since r1), pins payload_src_r2.tex (produced by
edit173_r2.py from the pinned r1 source), checks that the gatekeeper's Corrected snippet (review-r1.md) occurs
verbatim, runs the payload_kit guards and their positive controls, a backslash-survival guard with its own
controls, required-token, no-ref, forbidden-token and stale-r1-text guards (each with a positive control), the
notation-collision check against sec:status-A of PRE (new symbols absent; reused symbols present; the renamed
truncation index q absent from the item-170..172 paragraphs; each with a positive control), and the canonical
splice directly before the Problem A Missing-step paragraph.  Writes payload-r2.bin and appH-spliced-r2.tex.
Run from the repo root:
    python proposals/173-a-rank4-higher-order-d-transcription/make173_r2.py
All byte literals containing backslashes are raw (rb'...')."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/173-a-rank4-higher-order-d-transcription'
PRE_SHA1 = '6b78f57bfe32fe5059dffa0a689a5ef3e09396b1'
PRE_LEN = 1071999
SRC_SHA1 = '96eb221e0b318f014d547e0d4b0037cd4c0d7804'
SRC_LEN = 7968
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
assert pre.count(ANCHOR.split(b'\r\n')[0]) > 1   # single-line anchor is ambiguous; the two-line anchor is required
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-172 paragraph'
print('two-line anchor unique (single-line form has %d hits); directly preceded by the item-172 closer: OK'
      % pre.count(ANCHOR.split(b'\r\n')[0]))
src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_SHA1 and len(src) == SRC_LEN, 'r2 source pin'
print('payload_src_r2.tex pin OK: sha1 %s %d B' % (SRC_SHA1, SRC_LEN))
payload = pk.to_crlf_payload(src)

# Corrected snippet of review-r1.md, verbatim (Finding 1)
rev = open(os.path.join(D, 'review-r1.md'), 'rb').read().replace(b'\r\n', b'\n')
blk = rev.split(b'## Corrected snippet', 1)[1].split(b'```latex\n', 1)[1].split(b'```', 1)[0]
assert blk.startswith(rb'With \(\Theta^{-1}\)') and blk.rstrip().endswith(b'by the formulas above.')
snip = blk.rstrip(b'\n').replace(b'\n', b'\r\n')
print('Corrected snippet (review-r1): %d B; occurs in payload %d time(s)' % (len(snip), payload.count(snip)))
assert payload.count(snip) == 1
assert pk._inject(payload, b'').count(snip) == 1
bad = payload.replace(rb'with fewer than \(n\) fields', rb'with \(n\) fields', 1)
assert bad.count(snip) == 0
print('CTRL-FIRED snippet-verbatim (one-word mutation breaks the match)')

FORBIDDEN = [
    ('forbid-kappa', rb'\\kappa'),
    ('forbid-delta', rb'\\delta'),
    ('forbid-real-multiindex-wirtinger', rb'\\partial_\\zeta(?![_A-Za-z])'),
    ('forbid-partial-pbar', rb'\\partial_\{\\bar'),
    ('forbid-M-jacobian', rb'M\^a_I'),
    ('forbid-N-jet', rb'N\^a_\{IK\}'),
    ('forbid-ad-subscript', rb'\\operatorname\{ad\}_'),
    ('forbid-comparative', rb'closer to'),
    ('forbid-old-closer', rb'remains OPEN'),
    ('forbid-stirling-word', rb'Stirling'),
    # stale r1 wording (review-r1 Findings 1, 3, 4)
    ('forbid-r1-shorter-words', rb'carrying the coefficients above'),
    ('forbid-r1-part-of-Bn', rb'the part of \\\(B_n\\\) with'),
    ('forbid-r1-euler-sum', rb'sum of two commuting Euler fields'),
    ('forbid-r1-k-index', rb'\\sum_\{k=0\}\^\{N\}'),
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
                  ('forbid-old-closer', b' Problem~A remains OPEN. '), ('forbid-stirling-word', b' Stirling '),
                  ('forbid-r1-shorter-words', b' all shorter words carrying the coefficients above. '),
                  ('forbid-r1-part-of-Bn', rb' the part of \(B_n\) with '),
                  ('forbid-r1-euler-sum', b' is the sum of two commuting Euler fields '),
                  ('forbid-r1-k-index', rb' \(\sum_{k=0}^{N}\) ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
assert 'forbid-real-multiindex-wirtinger' not in pk.guards(pk._inject(payload, rb' \(\partial_{\zeta_1}\) '), cfg)
print('negative control: injected \\partial_{\\zeta_1} leaves forbid-real-multiindex-wirtinger silent')

# backslash survival
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (rb'\varepsilon', rb'\bar', rb'\binom', rb'\iota', rb'\Theta', rb'\mathsf', rb'\frac', rb'\tfrac', rb'\mathcal W'):
    assert tok in payload, tok
for a_, b_ in ((rb'\varepsilon', b'\x0barepsilon'), (rb'\bar', b'\x08ar'), (rb'\frac', b'\x0crac'), (rb'\tfrac', b'\tfrac')):
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())

REQ = (rb'\mathsf Z=\tfrac12\bigl(\partial_{\zeta_1}-\mathrm i\partial_{\zeta_2}\bigr)',
       rb'\mathsf P=\tfrac12\bigl(\partial_{p_1}+\mathrm i\partial_{p_2}\bigr)',
       rb'D_w=D_0+\mathrm iD_1,\qquad D_z=D_2+\mathrm iD_3',
       rb'\(D_w=\ell z(\partial_2-\mathrm i\partial_3)\) and \(D_z=-\ell z(\partial_0-\mathrm i\partial_1)\)',
       rb'\([D_w,D_z]=2\ell D_z\)',
       rb'\(D_w(w/z)=-2\ell\,w/z\)',
       rb'\mathsf P=-\frac{D_z}{2\ell}',
       rb'\mathsf Z=-\frac{1}{2z}\Bigl(D_w-\frac wz\,D_z\Bigr)',
       rb'Thus \(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\), where \(\zeta\mathsf Z\) and \(\bar p\,\mathsf P\) are commuting Euler fields, ',
       rb"\mathsf Z^m\mathsf P^{m'}=\Bigl(-\frac{\ell}{z}\Bigr)^{m}\sum_{j=0}^{m}\binom mj\Bigl(\frac wz\Bigr)^{j}",
       rb"\prod_{\iota=j}^{m-1}\Bigl(\frac{D_w}{2\ell}-\iota\Bigr)\Bigl(-\frac{D_z}{2\ell}\Bigr)^{j+m'}",
       rb'sum to \(m!/j!\)',
       rb'B_n(f,g)=\mathrm i^n\!\!\sum_{m_1+m_2+m_3+m_4=n}\!\frac{(-1)^{m_3+m_4}}{m_1!\,m_2!\,m_3!\,m_4!}',
       rb'\bigl(\mathsf Z^{m_1}\bar{\mathsf Z}^{m_2}\mathsf P^{m_3}\bar{\mathsf P}^{m_4}f\bigr)',
       rb'\bigl(\mathsf P^{m_1}\bar{\mathsf P}^{m_2}\mathsf Z^{m_3}\bar{\mathsf Z}^{m_4}g\bigr)',
       rb'\(B_1(f,g)=-\tfrac{\mathrm i}{2}(\Theta^{-1})_{kl}\,D_kf\,D_lg\)',
       rb'with the coefficients on the left, \(B_n\) differs from',
       rb'\frac{1}{n!}\Bigl(-\frac{\mathrm i}{2}\,(\Theta^{-1})_{kl}\,D_k\otimes D_l\Bigr)^{n}',
       rb'by words with fewer than \(n\) fields on at least one factor, all given explicitly by the formulas above.',
       rb'nonzero only for \(a=0,1\), with entries \(\pm\ell\)',
       rb'B_2(x_0,\chi)+\mathrm iB_2(x_1,\chi)=-\ell\,\mathsf Z\mathsf P\chi=-\frac{1}{4z}\Bigl(D_w-\frac wz\,D_z\Bigr)D_z\chi',
       rb'\((D^*_w/(2\ell))^{m-j}\)',
       rb'\binom mj\frac{m!}{j!}\,',
       rb"\frac{\sup|\ell/z|^{m}\,\sup|w/z|^{j}}{(2\ell)^{j+m'}}\,\mathcal K_j(h)",
       rb"\mathcal K_j(h)=\max_{0\le\iota\le m-j}\,(2\ell)^{-\iota}\,",
       rb"\bigl\|(\operatorname{ad}X_w)^{\iota}(\operatorname{ad}X_z)^{j+m'}Q(h)\bigr\|_{\mathrm{HS}}",
       rb"On a coordinate window \(\mathcal W_{s',t'}\) of the preceding paragraph, or any coordinate window \(|z-z_*|\le s'\), \(|w-w_*|\le t'\) with widths \(s'<r_*\) and \(t'\), the suprema are at most",
       rb"\(\ell/(r_*-s')\) and \((|w_*|+t')/(r_*-s')\)",
       rb'\le2^N\sum_{q=0}^{N}\frac{\|\mathsf Z^q\mathsf P^{N-q}f\|_A\,\bigl\|Q(\mathsf P^q\mathsf Z^{N-q}g)\bigr\|_{\mathrm{HS}}}{q!\,(N-q)!}',
       rb'\(K^{\mathbb C}_N\varepsilon^N\|Q(g)\|_{\mathrm{HS}}\)',
       rb'\(\Delta_\zeta=4\mathsf Z\bar{\mathsf Z}\) and \(\Delta_p=4\mathsf P\bar{\mathsf P}\)',
       b'give no closed form for',
       b'do not compute the norms of the shorter words for given profiles')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
assert any(t not in payload.replace(rb'\iota', rb'i') for t in REQ)
assert any(t not in payload.replace(rb'2^N\sum', rb'\sum', 1) for t in REQ)
assert any(t not in payload.replace(rb"\mathcal W_{s',t'}", rb"\mathcal W_{s,t}", 1) for t in REQ)
print("CTRL-FIRED required-tokens (\\iota, 2^N and \\mathcal W_{s',t'} mutations)")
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
# renamed truncation index q (Finding 4): absent from the item-170..172 paragraphs; record its sec:status-A uses
QPAT = rb'(?<![A-Za-z\\])q(?![A-Za-z])'
b0 = pre.index(rb'\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}')
blk170 = pre[b0:pre.index(ANCHOR)]
qa = [pre[:a0 + m.start()].count(b'\n') + 1 for m in re.finditer(QPAT, secA)]
q170 = re.findall(QPAT, blk170)
print('index q: %d hits in the item-170..172 paragraphs (PRE lines %d-%d); %d hits elsewhere in sec:status-A, lines %s'
      % (len(q170), pre[:b0].count(b'\n') + 1, pre[:pre.index(ANCHOR)].count(b'\n'), len(qa), sorted(set(qa))))
assert not q170
assert re.findall(QPAT, blk170 + rb' \(\sum_{q=0}^{N}\) '), 'q control dead'
print('CTRL-FIRED q-collision (\\sum_{q=0}^{N} injected into a copy of the item-170..172 block)')
qpay = re.findall(QPAT, payload)
print('index q in payload: %d occurrences, all in the truncation display' % len(qpay))
tr0 = payload.index(rb'\le2^N\sum_{q=0}^{N}'); tr1 = payload.index(rb'{q!\,(N-q)!}') + 13
assert len(re.findall(QPAT, payload[:tr0] + payload[tr1:])) == 0
REUSED = [rb'D_k=\Theta_{kl}\partial_l', rb'B^*_n(f,g)', rb'\|h\|_A', rb'\mathcal D_n', rb'\partial_{p_j}=-D_{j+1}/\ell',
          rb'\varepsilon=\frac{\ell r_*}{st}', rb'R=\operatorname{diag}(\ell/s,\ell/s,r_*/t,r_*/t)', rb'w=x_0+\mathrm ix_1',
          rb'z=x_2+\mathrm ix_3', rb'Q_*(h)=W(h\circ M)', rb'(\mathrm i^{-1}\operatorname{ad}X_k)^mQ(f)=Q(D_k^mf)',
          rb'\Delta_p=(D_2^2+D_3^2)/\ell^2', rb'\sigma(a,b)=a_\zeta\cdot b_p-a_p\cdot b_\zeta', rb'paragraph{Matrix-side selection',
          rb'\chi\) be real, smooth and compactly supported in \(\Omega\)',
          rb"\(\mathcal W_{s,t}\) be the coordinate window \(|z-z_*|\le s\), \(|w-w_*|\le t\) in \(\Omega\)",
          rb"put \(s'=(1+\varpi)s\), \(t'=(1+\varpi)t\)", rb"\mathcal W_{s',t'}"]
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol definitions present in sec:status-A: ' + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'\mathcal D_n', b'XX')], 'reused control dead'
assert [t for t in REUSED if t not in secA.replace(rb"\mathcal W_{s',t'}", b'XX')], 'reused control dead (W)'
print("CTRL-FIRED reused-symbol check (\\mathcal D_n and \\mathcal W_{s',t'} removed from copies)")

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
print('POST recomputed by slicing and by replace(anchor, INS+anchor): OK')
open(os.path.join(D, 'payload-r2.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r2.tex'), 'wb').write(post)
print('wrote payload-r2.bin and appH-spliced-r2.tex')
