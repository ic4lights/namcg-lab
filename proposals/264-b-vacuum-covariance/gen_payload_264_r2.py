#!/usr/bin/env python3
"""Item 264 generator, round 2 (addresses review-r1 F1-F5).
  E1 payload_src_r2.tex (LF -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-263 paragraph (transition-matrix reading).
No bib change. The payload quotes no decimal number (guard). Writes only into the proposal folder.
Run from the repository root:  python proposals/264-b-vacuum-covariance/gen_payload_264_r2.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/264-b-vacuum-covariance/'
PRE_SHA1, PRE_LEN = 'f06410d59e7a2ee322bcc07f466f1604a77b7076', 1503454
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The transition-matrix reading at first order: genuine states with its replica data'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   appH sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1
print('anchor unique at PRE L%d, preceded by the item-263 paragraph (PRE L%d)'
      % (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))

# paragraphs referred to by description must exist (titles, exactly once) and lie on the stated side
ABOVE = [
    b'\\paragraph{Locality of the \\(\\LUV^2\\) term for bounded regions of the slice',
    b'\\paragraph{Small balls in a reflection plane: the fixed-volume area change',
    b'\\paragraph{A bounded-region subsystem built from the coordinate matrices: the Jordan cut',
]
BELOW = [b'\\paragraph{The conjugate of the half-space state and the matrix gauge transformations']
for t in ABOVE + BELOW:
    assert pre.count(t) == 1, t
    print('title present once (PRE L%d): %s' % (pk.line_of(pre, pre.index(t)), t.decode()[11:72]))
assert all(pre.index(t) < i_anc for t in ABOVE) and all(pre.index(t) > i_anc for t in BELOW)
# objects of the preceding paragraph that the payload uses by name
seg263 = pre[i_prev:i_anc]
for need in (b'\\tau_D=\\frac{\\operatorname{Tr}_{\\bar D}', b'F_\\tau[Rc,RD]=F_\\tau[c,D]', b'c_{\\mathrm{even}}',
             b'Call an assignment \\((c,D)\\mapsto\\rho_D[c]\\) covariant', b'\\mathrm i\\,\\operatorname{Im}'):
    assert seg263.count(need) >= 1, need
print('item-263 objects present in the preceding paragraph: tau_D, F_tau relation, c_even, covariance, Im part')
seg_small = pre[pre.index(ABOVE[1]):pre.index(ABOVE[0])]
assert b'the cubic part of' in seg_small and b'tree-level equation about it is that of the Yang--Mills term' in seg_small
print('small-balls paragraph records the cubic term at the constant block')

labels = pk.chapter_labels()
USED = (b'eq:Smatrix', b'ass:EE', b'ass:emergent-op')
for lab in USED:
    assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED))

# ---- verification outputs must be all PASS
for f, n in (('verify_264_lattice.out', 10), ('verify_264_lemma.out', 9), ('verify_264_matrix.out', 5),
             ('verify_264_connection.out', 6)):
    out = open(DIR + f, encoding='utf-8').read()
    assert out.count('PASS ') == n and 'FAIL' not in out and 'ALL PASS' in out, (f, out.count('PASS '))
off = open(DIR + 'verify_264_lattice_offdefault.out', encoding='utf-8').read()
assert off.count('ALL PASS') == 3 and 'FAIL' not in off
off2 = open(DIR + 'verify_264_lemma_offdefault.out', encoding='utf-8').read()
assert off2.count('ALL PASS') == 2 and 'FAIL' not in off2
off3 = open(DIR + 'verify_264_connection_offdefault.out', encoding='utf-8').read()
assert off3.count('ALL PASS') == 3 and 'FAIL' not in off3
print('verification outputs: all PASS (default and off-default)')

# ---- quote-check: numbers quoted in proposal-r1.md must occur in the named output files
QUOTES = [
    ('verify_264_lattice.out', 'max err 2.2e-16'),
    ('verify_264_lattice.out', 'kernel err 2.2e-16, logdet err 0.0e+00'),
    ('verify_264_lattice.out', 'err 1.784e-01'),
    ('verify_264_lattice.out', 'err 1.002e-02'),
    ('verify_264_lattice.out', 'err 7.138e-01'),
    ('verify_264_lattice.out', 'max err 1.1e-11'),
    ('verify_264_lattice.out', 'odd part 9.071e-01; max err 4.4e-11'),
    ('verify_264_lattice.out', 'd ln Tr tau^n = -0.053973842, with swap-even exponent only = -0.053973842'),
    ('verify_264_lemma.out', 'ratio 3.990'),
    ('verify_264_lemma.out', 'max|Tr a f| 2.8e-17'),
    ('verify_264_lemma.out', 'Im dS(tau) -0.112109'),
    ('verify_264_lemma.out', 'sup-mix at e=2e-3: 1.11e-05'),
    ('verify_264_matrix.out', 'generic 1.863e+01'),
    ('verify_264_lattice_offdefault.out', 'N/A  L2t TEETH (b) |D| = 1'),
    ('verify_264_connection.out', 'herm err 1.8e-15'),
    ('verify_264_connection.out', 'non-Hermiticity 1.605e+00; L-twist err 1.8e-15'),
    ('verify_264_connection.out', 'non-Hermiticity 3.156e+00; L-twist 3.406e+00'),
    ('verify_264_connection.out', '|a| Lam=1 1.1e-11; |a| Lam=L 7.037e-01'),
    ('verify_264_connection.out', 'kernel err 8.9e-16, logdet err 8.5e-14; no-transpose 1.606e-01'),
    ('verify_264_connection_offdefault.out', 'non-Hermiticity 1.093e+00; L-twist err 3.5e-18'),
]


def quote_fail(qs):
    return [q for f, q in qs if q not in open(DIR + f, encoding='utf-8').read()]


assert not quote_fail(QUOTES)
print('quote-check: %d/%d quoted strings present in their output files' % (len(QUOTES), len(QUOTES)))
_qc = quote_fail(QUOTES + [('verify_264_lattice.out', 'err 1.785e-01')])
print('QCTRL-%s wrong-number' % ('FIRED' if _qc else 'DEAD'))
assert _qc
md = open(DIR + 'proposal-r2.md', encoding='utf-8').read() if __import__('os').path.exists(DIR + 'proposal-r2.md') else ''
if md:
    # r2 quotes only the new connection-check numbers; the r1 numbers stay quoted in proposal-r1.md
    R2Q = [q for f, q in QUOTES if f.startswith('verify_264_connection')]
    missing = [q for q in R2Q if q not in md]
    assert not missing, missing
    print('quote-check: all %d r2-quoted strings (connection check) also appear verbatim in proposal-r2.md' % len(R2Q))
    _mc = [q for q in R2Q + ['L-twist err 1.9e-15'] if q not in md]
    print('QCTRL-%s md-wrong-number' % ('FIRED' if _mc else 'DEAD'))
    assert _mc

src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=pk.bib_keys(open('bib/namcg.bib', 'rb').read()))
print('[E1] kit guards')
pk.check_payload(payload, cfg)

NEED_WS = [
    b'\\tau_{RD}[Rc]=U\\,\\tau_D[c]^{\\mathrm T}\\,U^{-1},\\qquad Z[Rc]=Z[c],',
    b'\\(\\tau_{RD}[Rc]=\\Theta_R\\,\\tau_D[c]^\\dagger\\,\\Theta_R^{-1}\\)',
    b'\\tau_D=\\rho_{\\mathrm m}+\\varepsilon\\,a+O(\\varepsilon^2),',
    b'and no pairing and no choice of a half-space.',
    b'preserves the cubic term if and only if the components of the totally antisymmetric part of \\(C_{\\mu\\nu\\lambda}\\) with an odd number of indices in \\(\\{1,2\\}\\) vanish;',
    b'such as components of the totally antisymmetric part of \\(C_{\\mu\\nu\\lambda}\\) with an odd number of indices in \\(\\{1,2\\}\\), would break this.',
    b'These three coincide at first order and in general differ at second order.',
    b'with the ghost determinants on the chart and on the covers invariant.',
    b'the image under \\(R\\) of a kernel \\(X\\) being \\(\\Theta_RX^\\dagger\\Theta_R^{-1}\\).',
    b'Beyond the local form of the first-order data, that is with Moyal corrections at the Gaussian order or beyond it, the star product couples \\(x^2\\) to \\(x^1\\) through \\(\\Theta^{12}\\),',
    b'its kernel and replica data need no pairing or choice of half-space.',
    b'These statements need no covariance condition.',
    b'a cut of the full matrix integral is not constructed.',
    b'Otherwise \\(\\tau_D\\) is not shown to be positive beyond first order.',
    b'That the vacuum of Assumption~\\ref{ass:EE} is the state prepared by the cut of the full measure is an input;',
    b'with the constant proper-time limits used above,',
    b'do not establish fixed-volume stationarity of the tensor block or derive Assumption~\\ref{ass:EE}.',
]
FORBID_WS = [
    b'covariance is derived for the vacuum of Assumption',
    b'establishes fixed-volume stationarity',
    b'the matrix theory selects',
    b'reflection positivity is derived',
    b'\\(\\tau_D\\) is a density matrix.',
    b'is the entropy of Assumption~\\ref{ass:EE}.',
    b'unique',
    # withdrawn r1 wording (review-r1 F1-F5)
    b'while \\(a\\) vanishes for data invariant under the pairing',
    b'\\(\\tau_D\\) is Hermitian when the data are invariant under the pairing',
    b'Beyond the Gaussian order the star product',
    b'with the ghost factors invariant',
    b'These three coincide at first order and differ at second order.',
    b'now without a pairing or a choice of half-space',
    b'if and only if the components of \\(C_{\\mu\\nu\\lambda}\\)',
    b'such as components of \\(C_{\\mu\\nu\\lambda}\\)',
]

# review-r1 corrected snippets (F1) must appear verbatim (whitespace-normalised), exactly once
_rv = open(DIR + 'review-r1.md', 'rb').read().replace(b'\r\n', b'\n')
SNIPPETS = re.findall(rb'```latex\n(.*?)```', _rv, re.S)
assert len(SNIPPETS) == 2, len(SNIPPETS)
print('review-r1 corrected snippets extracted: %d' % len(SNIPPETS))
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bitem\b', rb'(?i)\bscout\b', rb'(?i)\bproposal\b',
          rb'(?i)\bresearcher\b', rb'(?i)\bgatekeeper\b', rb'(?i)\bclosure of\b', rb'(?i)\bR1\b|\bR3\b',
          rb'(?i)\bwe\b']


def extra(p, s=src):
    bad = []
    if pk.escape_survival(s, p): bad.append('backslash-survival')
    if re.search(rb'(?<![A-Za-z_\\{])\d+\.\d+', p): bad.append('quoted-decimals')
    if re.search(rb'&(gt|lt|amp|quot|#\d+);', p): bad.append('html-entity')
    for forb in FORBID:
        if re.search(forb, p): bad.append('forbidden:' + forb.decode())
    if p.count(b'\\begin{') != p.count(b'\\end{'): bad.append('env-balance')
    if p.count(b'\\[') != p.count(b'\\]'): bad.append('display-balance')
    flat = b' '.join(p.split())
    for need in NEED_WS:
        if flat.count(b' '.join(need.split())) != 1: bad.append('ws-missing:' + need.decode()[:40])
    for forb in FORBID_WS:
        if b' '.join(forb.split()) in flat: bad.append('ws-withdrawn:' + forb.decode())
    if re.search(rb'\\\\(?=[A-Za-z])', p): bad.append('doubled-backslash')
    for sn in SNIPPETS:
        if flat.count(b' '.join(sn.split())) != 1: bad.append('snippet-verbatim')
    if p.count(b'Problem~B remains open') != 1: bad.append('status-count')
    if re.search(rb'Status:|Priority:|Completion:', p): bad.append('label-text')
    if p.count(b'\\cite{') != 0: bad.append('cite-count')
    if not re.search(rb'Problem~B remains open and\r\nPROGRAMME CONDITIONAL\.\r\n\r\n$', p): bad.append('closer')
    return bad


bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\tau_D', b'\tau_D', 1),
    'quoted-decimals': payload.replace(b'by \\(R\\)', b'by \\(3.14\\)', 1),
    'html-entity': payload.replace(b'\\(\\Pi\\)', b'\\(\\Pi&gt;0\\)', 1),
    'forbidden': payload.replace(b'not closure).}', b'not closure). item}', 1),
    'env-balance': payload + b'\\begin{x}',
    'display-balance': payload.replace(b'\\]', b'', 1),
    'doubled-backslash': payload.replace(b'\\Pi', b'\\\\Pi', 1),
    'status-count': payload.replace(b'These statements are for', b'Problem~B remains open. These statements are for', 1),
    'label-text': payload.replace(b'These statements are for', b'Status: OPEN These statements are for', 1),
    'ws-missing': payload.replace(b'These statements need no covariance condition.', b'These statements need no condition.', 1),
    'ws-withdrawn': payload.replace(b'These statements are for', b'This establishes fixed-volume stationarity. These statements are for', 1),
    'cite-count': payload.replace(b'These statements are for', b'See~\\cite{Mollabashi2021}. These statements are for', 1),
    'closer': payload[:-2] + b'X\r\n',
    'snippet-verbatim': payload.replace(b'twisted by \\(L\\)', b'twisted by \\(L^{-1}\\)', 1),
    'ws-withdrawn#r1': payload.replace(b'These statements are for', b'Beyond the Gaussian order the star product. These statements are for', 1),
}
for name, mut in controls.items():
    assert mut != payload, name
    fired = any(b_.split(':')[0] == name.split('#')[0] for b_ in extra(mut))
    print('XCTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name

post = pk.splice_before(pre, ANCHOR, payload)
post_ind = pre[:i_anc] + payload + pre[i_anc:]
assert post == post_ind and len(post) == len(pre) + len(payload)
print('POST recomputed independently by slicing: equal')
assert post.count(b'\\label{') == pre.count(b'\\label{')
for tag in (b'Status: OPEN', b'Priority:', b'Completion:'):
    assert post.count(tag) == pre.count(tag), tag
print('labels / Status / Priority / Completion counts unchanged: %d / %d / %d / %d' %
      (post.count(b'\\label{'), post.count(b'Status: OPEN'), post.count(b'Priority:'), post.count(b'Completion:')))
pk.splice_report(pre, payload, post, ANCHOR)
print('APPH  PRE sha1 %s %d B -> POST sha1 %s %d B' % (pk.sha1(pre), len(pre), pk.sha1(post), len(post)))
print('INS   sha1 %s %d B, %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
print('wrote payload_r2_crlf.tex, appH-spliced-r2.tex')
