#!/usr/bin/env python3
"""Item 262 generator, round 2 (review-r1 F1-F6 applied; r1 generator kept unchanged as gen_payload_262.py).
  E1 payload_src_r2.tex (LF -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-261 paragraph (the remainder of the first-order relative heat trace).
  E2 bib: append bib-insert-r1-crlf.bib (CasiniMazzitelliTeste2015) after a CRLF.
Quoted decimals are derived from the verification outputs (quote-check) and must equal the payload's set.
Writes payload_r2_crlf.tex, appH-spliced-r2.tex, namcg-spliced-r2.bib into the proposal folder only.
Run from the repository root:  python proposals/262-b-hlambda-regulator/gen_payload_262_r2.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/262-b-hlambda-regulator/'
PRE_SHA1, PRE_LEN = 'd640b42b36822b3ae781e6cddc87a0b2e0d53c1e', 1485028
BIB_SHA1, BIB_LEN = '184f5bf78fc2629cce5652ed874ceb6d59ee7423', 43674
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The remainder of the first-order relative heat trace (derivation within the class; not closure).}'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('PRE   appH sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('PRE   bib  sha1 %s  %d B' % (pk.sha1(bib), len(bib)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1
print('anchor unique at PRE L%d, preceded by the item-261 paragraph (PRE L%d)'
      % (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))

# ---- bib
entry = open(DIR + 'bib-insert-r1-crlf.bib', 'rb').read()
keys_pre = pk.bib_keys(bib)
print('[E2] bib guards')
pk.check_bib_entry(entry, keys_pre)
bib_post = pk.append_bib(bib, entry)
keys = pk.bib_keys(bib_post)
assert b'CasiniMazzitelliTeste2015' in keys and b'CasiniMazzitelliTeste2015' not in keys_pre
print('BIB   PRE sha1 %s %d B -> POST sha1 %s %d B' % (pk.sha1(bib), len(bib), pk.sha1(bib_post), len(bib_post)))

labels = pk.chapter_labels()
USED = (b'eq:LUV-def', b'eq:s-limits', b'ass:EE', b'ass:emergent-op', b'ass:lorentzian', b'ass:dictionary')
for lab in USED:
    assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED))

# ---- quote-check: decimals quoted in the payload, derived from the verification outputs
rad = open(DIR + 'mi_radial_262.out', encoding='utf-8').read()
pla = open(DIR + 'planar_regulator_262.out', encoding='utf-8').read()
moy = open(DIR + 'moyal_disc_mi_262.out', encoding='utf-8').read()
for out, n_pass in ((rad, 8), (pla, 3), (moy, 5)):
    assert out.count(' PASS') == n_pass and 'FAIL' not in out, 'verification output not all PASS'
r_small = re.search(r'd= 4  I_flat=\S+  I_pert=\S+  ratio=(\d\.\d+)', rad).group(1)
pred = re.search(r'predicted ratio A_G/delta_G\^2 : (\d\.\d+) ; area-only : (\d\.\d+)', rad)
aE = float(re.search(r'fit dI = .*a/a_0 = ([+-]\d\.\d+)\n', rad).group(1))
sp_ = float(re.search(r'entropy per area differs between regulators by (\d+\.\d)%', pla).group(1))
i8 = re.search(r'd=8: MI per area differs between regulators by (\d+\.\d+)%', pla).group(1)
i16 = re.search(r'd=16: MI per area differs between regulators by (\d+\.\d+)%', pla).group(1)
m3 = [float(x) for x in re.findall(r'\|I_block/I_comm - 1\| = \S+ \S+ (\d\.\d+) at theta/d\^2 = \S+ \S+ (0\.056)', moy) for x in [x[0]]]
assert len(m3) == 2 and abs(0.5 / 3.0 ** 2 - 1 / 18) < 1e-15
DER = {
    'NUMRATIO': r_small, 'NUMPRED': pred.group(1), 'NUMAREA': pred.group(2),
    'NUMEPCT': '%d' % int(-(-abs(aE) * 100 // 1)),          # ceiling of |a_E/a_0| in per cent
    'NUMSPCT': '%d' % round(sp_), 'NUMI8': i8, 'NUMI16': i16,
    'NUMMPCT': '%d' % int(-(-max(m3) * 100 // 1)),           # ceiling of the larger deviation at theta/d^2 = 1/18
}
print('derived quotes: %r' % DER)
QUOTED = sorted(set(v.encode() for v in DER.values() if '.' in v))
src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=keys)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

NEED = [
    b'\\cite{CasiniMazzitelliTeste2015}',
    b'\\ref{ass:dictionary}',
    b'\\eqref{eq:LUV-def}',
    b'\\eqref{eq:s-limits}',
    b'\\bigl(T^{D_-}_n+T^{D_+}_n-T^{D_-\\cup D_+}_n\\bigr)(s)',
    b'I_\\delta(D)=\\kappa_I\\,\\frac{A_G(\\partial D)}{\\delta^2}',
    b'\\delta I_\\delta(D)=\\kappa_I\\,\\frac{\\delta A_G(\\partial D)}{\\delta^2}',
    b'\\eqref{eq:LUV-def} fails off the isotropic locus',
    b'\\(1_D(J_1,J_3,J_4)\\)',
    b'\\(D\\subset\\Pi\\)',
    b'\\(x^2=0\\)',
]
NEED_WS = [
    b'and no lower limit is needed to define it.',
    b'with no hypothesis on proper-time limits.',
    b'a bound on the remainder, uniform as the two branch surfaces approach, is not given here.',
    b'is the one-loop combination, not the mutual information of a state,',
    b'do not identify \\(\\tfrac12I_\\delta\\) with the entropy of Assumption~\\ref{ass:EE}',
    b'is not the heat-kernel coefficient',
    b'is %s times its flat value' % DER['NUMRATIO'].encode(),
    b'against %s for' % DER['NUMPRED'].encode(),
    b'%s for the area alone' % DER['NUMAREA'].encode(),
    b'by less than %s~per~cent' % DER['NUMEPCT'].encode(),
    b'differ by %s~per~cent and mutual' % DER['NUMSPCT'].encode(),
    b'differ by %s~per~cent and %s~per~cent at widths' % (DER['NUMI8'].encode(), DER['NUMI16'].encode()),
    b'within %s~per~cent of the commutative value' % DER['NUMMPCT'].encode(),
    # review-r1 snippets (a)-(d), F6 wording
    b'The separation \\(\\delta\\) is held constant in \\(G\\)-units by definition and is not derived; since a '
    b'separation tied to Equation~\\eqref{eq:LUV-def} fails off the isotropic locus, in any identification with the '
    b'entropy of Assumption~\\ref{ass:EE} the choice of \\(\\delta\\) takes the place of the hypothesis on the '
    b'proper-time limits. These statements do not identify',
    b'In a regularisation in which the three reduced states are density matrices, each of the three entropies '
    b'obeys the fixed-algebra first law of this section, so',
    b'a function of \\(s/\\delta^2\\) built from the relative traces of the covers of a plane branched at one '
    b'point and at two points,',
    b'no spectral projection with a finite positive cutoff of the Laplacian of the metric that \\(G\\) induces on '
    b'\\(\\Pi\\), acting on the fields at \\(x^2=0\\), commutes with \\(1_D(J_1,J_3,J_4)\\) for bounded '
    b'\\(D\\subset\\Pi\\) with interior points',
    b'therefore requires a choice of the order in which cutoff and cut are composed',
    b'An infrared mass \\(\\mu\\), of the order of the scale of the upper limit in Equation~\\eqref{eq:s-limits},',
]
FORBID_WS = [
    b'H_\\Lambda is derived',
    b'the proper-time limits are derived',
    b'is the entropy of Assumption~\\ref{ass:EE}.',
    b'establishes fixed-volume stationarity',
    b'for every reading',
    # withdrawn r1 wordings (review-r1 F2, F3, F4, F6)
    b'Each of the three entropies in it obeys',
    b'the relative trace of the cover of a plane branched at two points',
    b'no spectral projection of the Laplacian of \\(G\\)',
    b'commutes with \\(1_D(J)\\)',
    b'depends on the order in which cutoff and cut',
    b'as in the upper limit of Equation',
]
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bitem\b', rb'(?i)\bscout\b', rb'(?i)\bH_loc\b', rb'(?i)H_\\Lambda',
          rb'(?i)\bproposal\b', rb'(?i)\bresearcher\b', rb'(?i)\bgatekeeper\b', rb'(?i)\bclosed\b(?! surface)',
          rb'(?i)\bclosure of\b', rb'NUM[A-Z]']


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
    if re.search(rb'\\kappa(?!_I)', p): bad.append('kappa-bare')
    if p.count(b'\\kappa_I') != 7: bad.append('kappa-count:%d' % p.count(b'\\kappa_I'))
    if re.search(rb'Status:|Priority:|Completion:', p): bad.append('label-text')
    return bad


bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\kappa', b'\x0bappa', 1),
    'quoted-decimals': payload.replace(b'\\(\\pi\\)', b'\\(3.14\\)', 1),
    'missing': payload.replace(b'\\cite{CasiniMazzitelliTeste2015}', b''),
    'forbidden': payload.replace(b'not closure).}', b'not closure). item}', 1),
    'env-balance': payload + b'\\begin{x}',
    'display-balance': payload.replace(b'\\]', b'', 1),
    'doubled-backslash': payload.replace(b'\\Pi', b'\\\\Pi', 1),
    'status-count': payload + b'Problem~B remains open.',
    'label-text': payload.replace(b'These statements are for', b'Status: OPEN These statements are for', 1),
    'ws-missing': payload.replace(b'no lower limit is needed', b'no limit is needed', 1),
    'kappa-bare': payload.replace(b'\\kappa_I', b'\\kappa', 1),
    'kappa-count': payload + b'\\(\\kappa_I\\)',
    'ws-withdrawn#r1': payload.replace(b'therefore requires a choice of the order in which',
                                       b'therefore depends on the order in which', 1),
    'ws-missing#a': payload.replace(b'takes the place of the hypothesis', b'replaces the hypothesis', 1),
    'ws-withdrawn': payload.replace(b'These statements are for the constant block',
                                    b'Thus the proper-time limits are derived. These statements are for the constant block', 1),
}
for name, mut in controls.items():
    assert mut != payload, name
    fired = any(b_.startswith(name.split('#')[0] + ':') or b_ == name.split('#')[0] for b_ in extra(mut))
    print('XCTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name

post = pk.splice_before(pre, ANCHOR, payload)
post_ind = pre[:i_anc] + payload + pre[i_anc:]
assert post == post_ind and len(post) == len(pre) + len(payload)
print('POST recomputed independently by slicing: equal')
bib_ind = bib + b'\r\n' + entry
assert bib_post == bib_ind
print('BIB POST recomputed independently: equal')
assert post.count(b'\\label{') == pre.count(b'\\label{')
for tag in (b'Status: OPEN', b'Priority:', b'Completion:'):
    assert post.count(tag) == pre.count(tag), tag
print('labels / Status / Priority / Completion counts unchanged: %d / %d / %d / %d' %
      (post.count(b'\\label{'), post.count(b'Status: OPEN'), post.count(b'Priority:'), post.count(b'Completion:')))
pk.splice_report(pre, payload, post, ANCHOR)
print('APPH  PRE sha1 %s %d B -> POST sha1 %s %d B' % (pk.sha1(pre), len(pre), pk.sha1(post), len(post)))
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
open(DIR + 'namcg-spliced-r2.bib', 'wb').write(bib_post)
print('wrote payload_r2_crlf.tex, appH-spliced-r2.tex, namcg-spliced-r2.bib')
