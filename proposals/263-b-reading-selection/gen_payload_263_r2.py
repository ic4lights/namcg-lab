#!/usr/bin/env python3
"""Item 263 generator, round 2 (review-r1 F1-F4 applied; payload_src_r2.tex from make_src_r2.py).
  E1 payload_src_r2.tex (LF -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-262 paragraph (mutual information of the Jordan cut).
  E2 bib: append bib-insert-r1-crlf.bib (Mollabashi2021) after a CRLF.
The payload quotes no decimal number (guard: zero decimals). Writes only into the proposal folder.
Run from the repository root:  python proposals/263-b-reading-selection/gen_payload_263_r2.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/263-b-reading-selection/'
PRE_SHA1, PRE_LEN = 'a373d096cac373a8f8bcaadccb796261187f07da', 1494580
BIB_SHA1, BIB_LEN = '4f0008831b07f7c1277f0dd8a5c8a44b17698ada', 44044
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The mutual information of the Jordan cut at a fixed \\(G\\)-separation'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('PRE   appH sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('PRE   bib  sha1 %s  %d B' % (pk.sha1(bib), len(bib)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1
print('anchor unique at PRE L%d, preceded by the item-262 paragraph (PRE L%d)'
      % (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))

# paragraphs referred to by name must exist in PRE (titles, exactly once)
TITLES = [
    b'\\paragraph{Locality of the \\(\\LUV^2\\) term for bounded regions of the slice',
    b'\\paragraph{The relative heat trace at the constant block for a closed entangling surface',
    b'\\paragraph{The reduced density matrix along directions that break the reflection of the slice',
    b'\\paragraph{The conjugate of the half-space state and the matrix gauge transformations',
    b'\\paragraph{Stationarity of the tensor block: an exact criterion',
]
for t in TITLES:
    assert pre.count(t) == 1, t
    print('title present once (PRE L%d): %s' % (pk.line_of(pre, pre.index(t)), t.decode()[11:70]))
assert pre.index(TITLES[2]) > i_anc and pre.index(TITLES[3]) > i_anc   # referred to as "below"
assert pre.index(TITLES[0]) < i_anc and pre.index(TITLES[1]) < i_anc and pre.index(TITLES[4]) < i_anc
assert b'the transition matrix of \\(\\Psi_-\\) and \\(\\Psi_+\\)' in pre

# ---- bib
entry = open(DIR + 'bib-insert-r1-crlf.bib', 'rb').read()
keys_pre = pk.bib_keys(bib)
print('[E2] bib guards')
pk.check_bib_entry(entry, keys_pre)
bib_post = pk.append_bib(bib, entry)
keys = pk.bib_keys(bib_post)
assert b'Mollabashi2021' in keys and b'Mollabashi2021' not in keys_pre

labels = pk.chapter_labels()
USED = (b'eq:Smatrix', b'ass:EE', b'ass:emergent-op', b'ass:lorentzian')
for lab in USED:
    assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED))

# ---- verification outputs must be all PASS (the payload states their outcomes qualitatively)
for f, n in (('verify_263_lemma.out', 7), ('verify_263_lattice.out', 7), ('verify_263_lattice_offdefault.out', 7)):
    out = open(DIR + f, encoding='utf-8').read()
    assert out.count('PASS ') == n and 'FAIL' not in out and 'ALL PASS' in out, f
print('verification outputs: all PASS')

src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src
# quote-check: every fenced latex snippet of review-r1.md must occur in the source (whitespace-normalised)
rev = open(DIR + 'review-r1.md', 'rb').read().replace(b'\r\n', b'\n')
snips = re.findall(rb'```latex\n(.*?)```', rev, re.S)
assert len(snips) == 4, len(snips)
_flat = b' '.join(src.split())
for _s in snips:
    assert _flat.count(b' '.join(_s.split())) == 1, _s[:60]
print('quote-check: %d/%d review-r1 latex snippets present verbatim (ws-normalised)' % (len(snips), len(snips)))
_ctl = _flat.replace(b'depend neither on', b'do not depend on', 1)
print('QCTRL-%s snippet-missing' % ('FIRED' if any(_ctl.count(b' '.join(_s.split())) != 1 for _s in snips) else 'DEAD'))
assert any(_ctl.count(b' '.join(_s.split())) != 1 for _s in snips)
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=keys)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

NEED_WS = [
    b'\\partial_\\varepsilon\\mathcal R_n(\\tau_D) =\\langle\\Psi_0|A_n|\\dot\\Psi_-\\rangle+\\langle\\dot\\Psi_+|A_n|\\Psi_0\\rangle,',
    b'\\partial_\\varepsilon\\mathcal R_n(\\rho_\\mp)=2\\operatorname{Re}\\langle\\Psi_0|A_n|\\dot\\Psi_\\mp\\rangle',
    b'F_{r,+}[c,D]=F_{r,-}[Rc,RD],\\qquad F_\\tau[Rc,RD]=F_\\tau[c,D],\\qquad F_{r,-}+F_{r,+}=2F_\\tau .',
    b'so \\(\\Omega=0\\): the data are those of \\(\\tau_D\\).',
    b'Covariance is a condition on the assignment, not derived from Equation~\\eqref{eq:Smatrix},',
    b'is not covered and belongs to Problem~E.',
    b'do not show that the vacuum of Assumption~\\ref{ass:EE} is one of the states above,',
    b'do not remove the order-\\(\\LUV\\) term from the readings with the doubled data of one half-space,',
    b'\\(\\tau_D\\) is not shown to be a positive operator, and a transition matrix of this kind need not be one.',
    b'the kernel of the transition matrix is',
    b'with weights that depend neither on \\(c\\) nor on \\(D\\) and sum to \\(1\\).',
    b'For weights that depend on \\(D\\) the same argument applies to regions with \\(RD=D\\), such as balls about \\(p\\).',
    b'this holds for every assignment defined by a rule invariant under \\(R\\), and fails for a fixed choice of one half-space.',
    b'with the constant proper-time limits used there, contains the order-\\(\\LUV\\) term recorded above',
    b'\\exp\\bigl(-\\tfrac12q(x^2+x\'^2)-bxx\'\\bigr)',
    b'and its sign is not fixed in general~\\cite{Mollabashi2021}.',
    b'apply to the covariant density matrices above and not to \\(\\tau_D\\).',
]
FORBID_WS = [
    b'is the entropy of Assumption~\\ref{ass:EE}.',
    b'establishes fixed-volume stationarity',
    b'the matrix theory selects',
    b'reflection positivity is derived',
    b'pseudo-entropy equals the von Neumann entropy',
    # withdrawn r1 wording (review-r1 F1-F4)
    b'\\(\\tau_D\\) need not be a positive operator.',
    b'\\tfrac12s(',
    b'the kernel of \\(\\tau_D\\) is',
    b'that uses no datum beyond the configuration and the region',
    b'with weights that do not depend on \\(c\\) and sum',
    b'\\(\\tau_D\\) has negative eigenvalues',
]
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bitem\b', rb'(?i)\bscout\b', rb'(?i)H_\\Lambda', rb'(?i)\bproposal\b',
          rb'(?i)\bresearcher\b', rb'(?i)\bgatekeeper\b', rb'(?i)\bclosure of\b', rb'(?i)\bR1\b|\bR3\b']


def extra(p, s=src):
    bad = []
    if pk.escape_survival(s, p): bad.append('backslash-survival')
    if re.search(rb'(?<![A-Za-z_\\{])\d+\.\d+', p): bad.append('quoted-decimals')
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
    if p.count(b'Problem~B remains open') != 1: bad.append('status-count')
    if re.search(rb'Status:|Priority:|Completion:', p): bad.append('label-text')
    if p.count(b'\\cite{Mollabashi2021}') != 3: bad.append('cite-count')
    return bad


bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\tau_D', b'\tau_D', 1),
    'quoted-decimals': payload.replace(b'by \\(\\pi\\)', b'by \\(3.14\\)', 1),
    'forbidden': payload.replace(b'not closure).}', b'not closure). item}', 1),
    'env-balance': payload + b'\\begin{x}',
    'display-balance': payload.replace(b'\\]', b'', 1),
    'doubled-backslash': payload.replace(b'\\Pi', b'\\\\Pi', 1),
    'status-count': payload + b'Problem~B remains open.',
    'label-text': payload.replace(b'These statements are for', b'Status: OPEN These statements are for', 1),
    'ws-missing': payload.replace(b'so \\(\\Omega=0\\)', b'hence \\(\\Omega=0\\)', 1),
    'ws-withdrawn': payload.replace(b'These statements are for', b'This establishes fixed-volume stationarity. These statements are for', 1),
    'ws-withdrawn-r1': payload.replace(b'\\tfrac12q(', b'\\tfrac12s(', 1),
    'cite-count': payload.replace(b'~\\cite{Mollabashi2021}', b'', 1),
}
for name, mut in controls.items():
    assert mut != payload, name
    fired = any(b_.split(':')[0] == name.replace('-r1', '') for b_ in extra(mut))
    print('XCTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name

post = pk.splice_before(pre, ANCHOR, payload)
post_ind = pre[:i_anc] + payload + pre[i_anc:]
assert post == post_ind and len(post) == len(pre) + len(payload)
print('POST recomputed independently by slicing: equal')
assert bib_post == bib + b'\r\n' + entry
print('BIB POST recomputed independently: equal')
assert post.count(b'\\label{') == pre.count(b'\\label{')
for tag in (b'Status: OPEN', b'Priority:', b'Completion:'):
    assert post.count(tag) == pre.count(tag), tag
print('labels / Status / Priority / Completion counts unchanged: %d / %d / %d / %d' %
      (post.count(b'\\label{'), post.count(b'Status: OPEN'), post.count(b'Priority:'), post.count(b'Completion:')))
pk.splice_report(pre, payload, post, ANCHOR)
print('APPH  PRE sha1 %s %d B -> POST sha1 %s %d B' % (pk.sha1(pre), len(pre), pk.sha1(post), len(post)))
print('BIB   PRE sha1 %s %d B -> POST sha1 %s %d B' % (pk.sha1(bib), len(bib), pk.sha1(bib_post), len(bib_post)))
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
open(DIR + 'namcg-spliced-r2.bib', 'wb').write(bib_post)
print('wrote payload_r2_crlf.tex, appH-spliced-r2.tex, namcg-spliced-r2.bib')
