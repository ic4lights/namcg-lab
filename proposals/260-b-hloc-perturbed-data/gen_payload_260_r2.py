#!/usr/bin/env python3
"""Item 260 generator, round 2 (gatekeeper snippets A-D of review-r1 applied in payload_src_r2.tex).
  E1 payload_src_r2.tex (LF -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-259 paragraph (the relative heat trace at the constant block ...).
  No other edit; no bib change (cites only the existing key MazzeoVertman2012).
Writes payload_r2_crlf.tex and appH-spliced-r2.tex into the proposal folder only.
Run from the repository root:  python proposals/260-b-hloc-perturbed-data/gen_payload_260_r2.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/260-b-hloc-perturbed-data/'
PRE_SHA1, PRE_LEN = 'dbfa6d127e668d5bc656860e80401b7c79dd1d72', 1470640
BIB_SHA1, BIB_LEN = '184f5bf78fc2629cce5652ed874ceb6d59ee7423', 43674
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The relative heat trace at the constant block for a closed entangling surface'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('PRE   appH sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('PRE   bib  sha1 %s  %d B (unchanged by this package)' % (pk.sha1(bib), len(bib)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1
print('anchor unique at PRE L%d, preceded by the item-259 paragraph (PRE L%d)'
      % (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))

keys = pk.bib_keys(bib)
assert b'MazzeoVertman2012' in keys
print('cite key verified in live bib: MazzeoVertman2012')
labels = pk.chapter_labels()
USED = (b'ass:EE', b'ass:emergent-op', b'ass:lorentzian', b'ass:dictionary')
for lab in USED: assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED))

src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=keys)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ---- package-specific guards (each with an injected positive control below)
NEED = [
    b'=-s\\int_{M_n}\\Bigl(\\operatorname{tr}\\mathbb I\\,\\bigl((h^{ij}+w\\bar G^{ij})D_{ij}+w\\,\\partial_sR\\bigr)',
    b'+\\operatorname{tr}E\\,R\\Bigr)\\,\\mathrm dV_{\\bar G}',
    b'h^{ij}=-\\bar G^{ik}\\bar G^{jl}g_{kl}', b'w=\\tfrac12\\bar G^{ij}g_{ij}',
    b'\\int R\\,\\mathrm d^2u=\\frac{m_0}{4\\pi s}',
    b'\\int D_{ab}\\,\\mathrm d^2u=\\frac{m_0\\,\\mathfrak h_{ab}}{8\\pi s^2}',
    b'\\int D_{\\mu\\nu}\\,\\mathrm d^2u=0', b'D_{\\mu a}=0', b'm_0=\\tfrac1{12}(\\tfrac1n-n)',
    b'\\int D_{\\mu\\mu}\\,\\mathrm d^2u=-\\partial_s\\int R\\,\\mathrm d^2u=0',
    b'\\delta A_G(\\partial D)=\\tfrac12\\int_{\\partial D}\\mathfrak h^{ab}g_{ab}\\,\\mathrm dA',
    b'=\\operatorname{tr}\\mathbb I\\,\\frac1{12}\\Bigl(\\frac1n-n\\Bigr)\\frac{\\delta A_G(\\partial D)}{4\\pi s}',
    b'C_0=\\tfrac1{12}(\\tfrac1n-n)A_G(\\partial D)/4\\pi', b'G_0=0', b'C_1=0',
    b'\\cite{MazzeoVertman2012}',
    b'\\sum_sw_s\\operatorname{tr}\\mathbb I_s\\,\\Lambda_{\\mathrm{UV},s}^2',
    b'\\ref{ass:dictionary}',
]
# r2 wording guards, matched on the whitespace-normalised payload (snippets A-D of review-r1)
NEED_WS = [
    b'the coefficients of the local expansion assumed in the paragraph on locality of the \\(\\LUV^2\\) term are thus obtained through the order \\(s^{-1/2}\\)',
    b'only the proper-time limits remain once the remainder of the parametrix is bounded.',
    b'For such \\(G\\), of any amplitude, with data on the cover smooth across \\(\\Pi\\), the torus',
    b'for \\(G\\) with constant \\(\\rho\\) and data on the cover smooth across \\(\\Pi\\)',
    b'The region is a region of the chart of the Poisson limit, which uses Assumption~\\ref{ass:dictionary}, the Jordan cut not being constructed away from the constant block;',
    b'like that of \\(G\\) with the emergent metric, uses Assumption~\\ref{ass:emergent-op},',
    b'The weight and \\(E\\) do not enter this coefficient; for data smooth across \\(\\Pi\\) they enter at order \\(s^0\\),',
    b'the coefficient of \\(s^{-1}\\) is the same for every reading.',
]
# withdrawn r1 wordings (F1-F4) must not reappear
FORBID_WS = [
    b'term is derived through the order \\(s^{-1/2}\\)',
    b'only the proper-time limits remain.',
    b'For such smooth \\(G\\)',
    b'for smooth \\(G\\) with constant',
    b'joint spectrum of the \\(J_\\mu\\)',
    b'The weight and \\(E\\) enter at order',
    b'this holds for every reading',
]
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bitem\b', rb'(?i)\bscout\b', rb'(?i)\bH_loc\b', rb'(?i)\bH_\\Lambda\b',
          rb'(?i)\bproposal\b', rb'(?i)\bresearcher\b', rb'(?i)\bgatekeeper\b', rb'(?i)\bclosed\b',
          rb'(?i)\bDERIVED\b(?! )']
QUOTED = []   # no decimal numbers are quoted in the payload


def extra(p, s=src):
    bad = []
    if pk.escape_survival(s, p): bad.append('backslash-survival')
    nums = sorted(set(re.findall(rb'(?<![A-Za-z_\\{])\d+\.\d+', p)))
    if nums != QUOTED: bad.append('quoted-decimals:%r' % nums)
    for need in NEED:
        if p.count(need) < 1: bad.append('missing:' + need.decode())
    for forb in FORBID:
        if re.search(forb, p): bad.append('forbidden:' + forb.decode())
    if p.count(b'\\begin{') != p.count(b'\\end{'): bad.append('env-balance')
    if p.count(b'\\[') != p.count(b'\\]'): bad.append('display-balance')
    flat = b' '.join(p.split())
    for need in NEED_WS:
        if flat.count(b' '.join(need.split())) != 1: bad.append('ws-missing:' + need.decode())
    for forb in FORBID_WS:
        if b' '.join(forb.split()) in flat: bad.append('ws-withdrawn:' + forb.decode())
    if re.search(rb'\\\\(?=[A-Za-z])', p): bad.append('doubled-backslash')
    if p.count(b'Problem~B remains open') != 1: bad.append('status-count')
    if re.search(rb'Status:|Priority:|Completion:', p): bad.append('label-text')
    return bad


bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\varepsilon', b'\x0barepsilon', 1),
    'quoted-decimals': payload.replace(b'\\(\\pi\\)', b'\\(3.14\\)', 1),
    'missing': payload.replace(b'\\int D_{\\mu\\nu}\\,\\mathrm d^2u=0', b'X', 1),
    'forbidden': payload.replace(b'\\emph{First-order trace.}', b'\\emph{First-order trace item.}', 1),
    'env-balance': payload + b'\\begin{x}',
    'display-balance': payload.replace(b'\\]', b'', 1),
    'doubled-backslash': payload.replace(b'\\Pi', b'\\\\Pi', 1),
    'status-count': payload + b'Problem~B remains open.',
    'label-text': payload.replace(b'\\emph{Order', b'Status: OPEN \\emph{Order', 1),
    'ws-missing': payload.replace(b'thus obtained', b'derived', 1),
    'ws-withdrawn': payload.replace(b'Assumption~\\ref{ass:lorentzian}.', b'Assumption~\\ref{ass:lorentzian}. The region is a region of the joint spectrum of the \\(J_\\mu\\).', 1),
}
# one injected control per withdrawn r1 wording (each must fire on its own)
R1W = {
    'F1': (b'only the proper-time limits\r\nremain once the remainder of the parametrix is bounded.', b'only the proper-time limits\r\nremain.'),
    'F1b': (b'are thus obtained through', b'is derived through'),
    'F2a': (b'For such \\(G\\), of any amplitude,', b'For such smooth \\(G\\), of any amplitude,'),
    'F2b': (b'for \\(G\\) with constant \\(\\rho\\) and', b'for smooth \\(G\\) with constant \\(\\rho\\) and'),
    'F4a': (b'do not enter this coefficient;', b'enter at order \\(s^0\\);'),
    'F4b': (b'is the same for\r\nevery reading.', b'is the same for\r\nevery reading; this holds for every reading.'),
}
for k, (a, b_) in R1W.items():
    assert payload.count(a) == 1, k
    controls['ws-withdrawn-' + k] = payload.replace(a, b_, 1)
for name, mut in controls.items():
    assert mut != payload, name
    key = 'ws-withdrawn' if name.startswith('ws-withdrawn') else name
    fired = any(b_.startswith(key) for b_ in extra(mut))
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
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
print('wrote payload_r2_crlf.tex, appH-spliced-r2.tex')
