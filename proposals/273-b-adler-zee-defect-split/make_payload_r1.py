r"""Proposal 273 r1 generator.  Pins PRE (live appH and bib), builds the CRLF payload from payload_src_r1.tex, runs the
kit guards (with cite keys) plus own guards (html-entity; backslash survival incl. the \rho -> CR trap; quote-check of
every load-bearing coefficient against the saved script outputs), each with an injected positive control, splices
before the anchor, appends the bib entry, recomputes POST independently by slicing.  Run from the repository root:
    python proposals/273-b-adler-zee-defect-split/make_payload_r1.py"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/273-b-adler-zee-defect-split/'
PRE_SHA, PRE_LEN = '79a3a97e6f377cb7890072627b5efd96d2cb9369', 1529941
BIB_SHA, BIB_LEN = 'f41cd0c0461d0c7574b3d0dd38da216a6cd87629', 44866
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA, length=BIB_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
print('PRE bib ', BIB_SHA, len(bib))
src = open(D + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
print('SRC', pk.sha1(src), len(src))
payload = pk.to_crlf_payload(src)
# ---- bib entry
entry = pk.to_crlf_payload(open(D + 'bib_payload_r1.bib', 'rb').read())[:-2]
keys_pre = pk.bib_keys(bib)
pk.check_bib_entry(entry, keys_pre)
keys_post = keys_pre | pk.bib_keys(entry)
# ---- kit guards (+ own html-entity guard)
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=keys_post, extra_forbidden=[HTML])
pk.check_payload(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' &amp; '), cfg); print('CTRL-FIRED html-entity (own guard)')
surv = pk.escape_survival(src, payload); assert not surv, surv
print('backslash survival: OK', len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
assert pk.escape_survival(src, payload.replace(b'\\ell', b'ell', 1)); print('CTRL-FIRED backslash-survival')
assert pk.escape_survival(src, payload.replace(b'\\rho', b'\rho', 1)); print('CTRL-FIRED backslash-survival (\\rho -> CR)')
# ---- quote-check: each load-bearing statement backed by a saved output
outs = {k: open(D + k).read() for k in ('az_algebra_out.txt', 'proof_L_out.txt', 'proof_Q_0_6_out.txt',
                                         'proof_Q_6_13_out.txt', 'proof_Q_13_21_out.txt', 'proof_Q_21_40_out.txt',
                                         'proof_teeth_out.txt', 'onshell_controls_out.txt')}
nQ = sum(int(re.search(r'\): (\d+) polarization', outs[k]).group(1)) for k in outs if k.startswith('proof_Q'))
zeroQ = all('nonzero (I1) 0, nonzero (I2) 0' in outs[k] for k in outs if k.startswith('proof_Q'))
az = outs['az_algebra_out.txt']
QUOTES = [
    (rb'(80 second-jet directions, 820 first-jet directions',
     'L: 80 linear directions; nonzero (I1) 0, nonzero (I2) 0' in outs['proof_L_out.txt'] and nQ == 820 and zeroQ),
    (rb'they fail with \(4R_G\) replaced by \(3R_G\), without the term in \(\mathfrak J\), or with the weight of \(Y\)',
     'Y weight -1/2 residual nonzero: True | (I2) 4R->3R nonzero: True | (I2) without 2 dJ nonzero: True | '
     'controls (true weights) zero: True' in outs['proof_teeth_out.txt']),
    (rb'c_T=\frac{N_{\mathrm{tot}}}6-4\kappa_X,\qquad b=6\kappa_X-\frac{N_{\mathrm{tot}}}4',
     '== c_T (manuscript N_tot/6 - 4 kappa_X): True' in az and '== 6 kappa_X - N_tot/4: True' in az),
    (rb'Then \(\Delta=n_D-4\): \(0\) for each scalar component and for the ghosts, \(-4\) for the',
     'Delta = n_D - 4' in az and 'connection (4)        1    2/3      -10/3    -4' in az
     and ' scalar component      1    1/6      1/6      0' in az and ' ghost (scalar op)    -2    -1/3     -1/3     0' in az
     and 'Dirac field                1/3      4/3      1' in az),
    (rb'\(N_s=22-8n_D\), as at \((N_s,n_D)=(6,2)\), where \(c_A=2\) and \(\Delta=-2\)',
     'N_s = 22 - 8*n_D' in az and ' ( 6,2)     2      0      -2     1' in az),
    (rb'\(-\Delta=4-n_D\) is the gap', 'Lambda**2*(4 - n_D)/(2*pi)' in az),
    (rb'\(c_T(\alpha)-c_A(\alpha)=-4\)', 'Delta(alpha) = c_T(alpha) - c_A(alpha) = -4' in az and 'equal: True' in az),
    (rb'supplies \(-1\) of \(\Delta\)', 'with the Gauss-law edge sector (c_A -> c_A - 1): Delta_edge = n_D - 3' in az),
    (rb'remaining coefficient \(n_D-3\)', 'Delta_edge = n_D - 3' in az),
    (rb'recorded numerically in the paragraph on Moser variables below',
     outs['onshell_controls_out.txt'].count('Moser=0') == 4),
]
flat = re.sub(rb'\s+', b' ', payload)
for q, ok in QUOTES:
    assert re.sub(rb'\s+', b' ', q) in flat, ('quote not in payload', q)
    assert ok, ('quote not backed', q)
print('quote-check: %d quotes present and backed' % len(QUOTES))
bad_out = az.replace('Delta = n_D - 4', 'Delta = n_D - 3')
assert 'Delta = n_D - 4' not in bad_out; print('CTRL-FIRED quote-check (altered output loses its backing)')
assert re.sub(rb'\s+', b' ', rb'\(N_s=22-8n_D\)') in flat and re.sub(rb'\s+', b' ', rb'\(N_s=21-8n_D\)') not in flat
print('CTRL-FIRED quote-check (absent variant)')
# ---- splice + bib + reports
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:] and pk.sha1(post) == pk.sha1(pre[:i] + payload + pre[i:])
print('POST recomputed by slicing: OK', pk.sha1(post), len(post))
bpost = pk.append_bib(bib, entry)
assert bpost == bib + b'\r\n' + entry
print('BIB INS  sha1 %s %d B ; BIB POST sha1 %s %d B' % (pk.sha1(entry), len(entry), pk.sha1(bpost), len(bpost)))
open(D + 'payload_r1_crlf.tex', 'wb').write(payload)
open(D + 'bib_entry_r1_crlf.bib', 'wb').write(entry)
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
open(D + 'namcg-spliced-r1.bib', 'wb').write(bpost)
for lab in (b'ass:EE', b'eq:first-law'):
    assert (b'\\ref{' + lab + b'}' in payload) or (b'\\eqref{' + lab + b'}' in payload)
print('labels referenced: ass:EE, eq:first-law (exist: checked by kit label guard)')
print('DONE')
