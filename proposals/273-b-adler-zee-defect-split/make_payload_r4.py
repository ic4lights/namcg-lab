r"""Proposal 273 r4 generator.  Builds payload_src_r4.tex from payload_src_r3.tex by applying the gatekeeper's
review-r3.md N2 "Corrected snippet" VERBATIM (OLD/NEW extracted mechanically from the review file, byte equality
asserted, with drift controls); pins PRE (live appH and bib), runs the kit guards with cite keys, own guards
(html-entity; backslash survival incl. \rho -> CR, \neq -> LF; literal '>' kept), r3-only wording absent control, quote-check,
each with an injected positive control; splices before the same anchor, appends the (unchanged) bib entry,
recomputes POST independently by slicing, and checks the gatekeeper-computed expected hashes.  Run from repo root:
    python proposals/273-b-adler-zee-defect-split/make_payload_r4.py"""
import re, sys, os
from fractions import Fraction as F
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/273-b-adler-zee-defect-split/'
PRE_SHA, PRE_LEN = '79a3a97e6f377cb7890072627b5efd96d2cb9369', 1529941
BIB_SHA, BIB_LEN = 'f41cd0c0461d0c7574b3d0dd38da216a6cd87629', 44866
SRC2_SHA, REV2_SHA = 'ebd7ac1e185959388c9c27672c9647b9cd0dd863', '0434af0e5a3d38db5f13659da0aa55e63d8ddbdd'
EXP_INS, EXP_INS_LEN, EXP_INS_CRLF = '0f3872046591f8a26b2dfd49eff6e2938d56ee04', 8115, 89
EXP_POST, EXP_POST_LEN = '163a735e3a604543311711d5e061d22176ccdb0b', 1538056
EXP_BIB_POST = '2773ecfe179dcf7de3884ed17a9f6cba53962bec'
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA, length=BIB_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
print('PRE bib ', BIB_SHA, len(bib))
src2 = open(D + 'payload_src_r3.tex', 'rb').read()
assert pk.sha1(src2) == SRC2_SHA and b'\r' not in src2
print('SRC r3', pk.sha1(src2), len(src2))
review = open(D + 'review-r3.md', 'rb').read()
assert pk.sha1(review) == REV2_SHA
print('review-r3.md sha1', pk.sha1(review), len(review))


def extract(rev):
    sec = rev.split(b'## Corrected snippet', 1)[1]
    m = re.search(rb'Replace\n`([^`\n]+)`\nwith\n```latex\n(.*?)\n```', sec, re.S)
    assert m, 'N2 snippet not found'
    return m.group(1), m.group(2)


OLD, NEW = extract(review)
print('extracted N2 OLD %d B -> NEW %d B  sha1(NEW) %s' % (len(OLD), len(NEW), pk.sha1(NEW)))
ADD = (b' and with the sign that the field equation of the block\nassigns to its sources, as in the normalisation paragraph')
assert NEW == OLD.replace(b'induced action,', b'induced action' + ADD + b',', 1) and NEW.count(b'\n') == 1


def apply_n2(src, old, new):
    assert src.count(old) == 1, ('OLD not unique', src.count(old))
    return src.replace(old, new, 1)


def verbatim_ok(text, old, new):
    return text.count(new) == 1 and text.count(old) == 0


src3 = apply_n2(src2, OLD, NEW)
assert verbatim_ok(src3, OLD, NEW)
assert len(src3) == len(src2) + len(ADD)
print('VERBATIM: review N2 NEW present byte-for-byte exactly once; OLD absent; +%d B' % (len(src3) - len(src2)))
# drift controls
drev = review.replace(b'assigns to its sources, as in the normalisation', b'assigns to its sources, as in the signature', 1)
assert drev != review
o_d, n_d = extract(drev)
assert not verbatim_ok(src3, o_d, n_d); print('CTRL-FIRED verbatim drift (review snippet altered -> mismatch)')
assert not verbatim_ok(src3.replace(b'field equation of the block', b'field equations of the block', 1), OLD, NEW)
print('CTRL-FIRED verbatim drift (payload altered -> mismatch)')
try:
    apply_n2(src3, OLD, NEW); raise SystemExit('absent-OLD control did not fire')
except AssertionError:
    print('CTRL-FIRED old-resolution (absent OLD refused)')
# r2-only wording absent (present in r2: positive control); r1-only wording still absent
flat = lambda b: re.sub(rb'\s+', b' ', b)
R3_ONLY = [b'with the stress taken from the induced action, a term of the form']
for s in R3_ONLY:
    assert s in flat(src2), ('control: r3 lacks', s)
    assert s not in flat(src3), ('r3-only wording survived', s)
print('r3-only wording absent: %d phrase (CTRL-FIRED on r3)' % len(R3_ONLY))
R2_ONLY = [b'coefficient \\(\\Delta\\), the gap of the normalisation paragraph']
assert all(s not in flat(src3) for s in R2_ONLY); print('r2-only wording still absent: %d phrase' % len(R2_ONLY))
R1_ONLY = [b'which no term of this kind cancels', b'the published contact term', b'together with the Dirac gluing term',
           b'820 first-jet directions', b'term therefore splits into', b'of the induced density, whose',
           b'the coefficient of \\(R_G\\) is the value', b'\\(c_T\\neq0\\), a term of the form']
assert all(s not in flat(src3) for s in R1_ONLY); print('r1-only wording still absent: %d phrases' % len(R1_ONLY))
# sign consistency: both statements about the gap now agree (gap = -Delta)
assert flat(rb'\(-\Delta=4-n_D\) is the gap') in flat(src3) and flat(rb'\(\Delta\), minus the gap') in flat(src3)
assert flat(rb'\(\Delta\), the gap') not in flat(src3); print('gap sign consistent: -Delta is the gap (two sites)')
assert b'\\(n_D>0\\)' in src3 and b'&gt;' not in src3; print('literal ">" kept: \\(n_D>0\\)')
p3 = D + 'payload_src_r4.tex'
if os.path.exists(p3):
    assert open(p3, 'rb').read() == src3, 'payload_src_r4.tex differs from the regenerated source'
else:
    open(p3, 'wb').write(src3)
assert src3.endswith(b'CONDITIONAL.\n') and b'\r' not in src3
print('SRC r4', pk.sha1(src3), len(src3))
src2 = src3  # downstream checks below run on the r4 source
payload = pk.to_crlf_payload(src3)
entry = pk.to_crlf_payload(open(D + 'bib_payload_r1.bib', 'rb').read())[:-2]
assert pk.sha1(entry) == '1719093c21aab81f96f7f5134b1c267a08cb94ed'
keys_pre = pk.bib_keys(bib)
pk.check_bib_entry(entry, keys_pre)
keys_post = keys_pre | pk.bib_keys(entry)
# ---- kit guards (+ own html-entity guard)
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=keys_post, extra_forbidden=[HTML])
pk.check_payload(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' &gt; '), cfg); print('CTRL-FIRED html-entity (own guard, &gt;)')
surv = pk.escape_survival(src2, payload); assert not surv, surv
print('backslash survival: OK', len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
assert pk.escape_survival(src2, payload.replace(b'\\ell', b'ell', 1)); print('CTRL-FIRED backslash-survival')
assert pk.escape_survival(src2, payload.replace(b'\\rho', b'\rho', 1)); print('CTRL-FIRED backslash-survival (\\rho -> CR)')
assert pk.escape_survival(src2, payload.replace(b'\\neq', b'\neq', 1)); print('CTRL-FIRED backslash-survival (\\neq -> LF)')
# ---- quote-check
outs = {k: open(D + k).read() for k in ('az_algebra_out.txt', 'proof_L_out.txt', 'proof_Q_0_6_out.txt',
                                         'proof_Q_6_13_out.txt', 'proof_Q_13_21_out.txt', 'proof_Q_21_40_out.txt',
                                         'proof_teeth_out.txt', 'onshell_controls_out.txt')}
nQ = sum(int(re.search(r'\): (\d+) polarization', outs[k]).group(1)) for k in outs if k.startswith('proof_Q'))
zeroQ = all('nonzero (I1) 0, nonzero (I2) 0' in outs[k] for k in outs if k.startswith('proof_Q'))
az = outs['az_algebra_out.txt']
# c_A - N_tot/6 = n_D (the gluing excess) and Delta = -4 kappa_X - n_D, on a grid of content
gl = all(F(Ns, 6) + F(nD, 3) + F(1, 3) - F(Ns + 2 - 4 * nD, 6) == nD
         and -4 * (1 - F(nD, 2)) - nD == nD - 4 for Ns in range(0, 30) for nD in range(0, 6))
QUOTES = [
    (rb'(80 second-jet directions, 40 first-jet directions and their 780 pair sums)',
     'L: 80 linear directions; nonzero (I1) 0, nonzero (I2) 0' in outs['proof_L_out.txt']
     and nQ == 40 + 40 * 39 // 2 == 820 and zeroQ),
    (rb'they fail with \(4R_G\) replaced by \(3R_G\), without the term in \(\mathfrak J\), or with the weight of \(Y\)',
     'Y weight -1/2 residual nonzero: True | (I2) 4R->3R nonzero: True | (I2) without 2 dJ nonzero: True | '
     'controls (true weights) zero: True' in outs['proof_teeth_out.txt']),
    (rb'c_T=\frac{N_{\mathrm{tot}}}6-4\kappa_X,\qquad b=6\kappa_X-\frac{N_{\mathrm{tot}}}4',
     '== c_T (manuscript N_tot/6 - 4 kappa_X): True' in az and '== 6 kappa_X - N_tot/4: True' in az),
    (rb'Then \(\Delta=n_D-4\): \(0\) for each scalar component and for the ghosts, \(-4\) for the',
     'Delta = n_D - 4' in az and 'connection (4)        1    2/3      -10/3    -4' in az
     and ' scalar component      1    1/6      1/6      0' in az and ' ghost (scalar op)    -2    -1/3     -1/3     0' in az
     and 'Dirac field                1/3      4/3      1' in az),
    (rb'together with \(-n_D\), the excess of the antiperiodic Dirac gluing in \(c_A\)',
     'total: c_A = N_s/6 + n_D/3 + 1/3' in az and gl),
    (rb'\(N_s=22-8n_D\), as at \((N_s,n_D)=(6,2)\), where \(c_A=2\) and \(\Delta=-2\)',
     'N_s = 22 - 8*n_D' in az and ' ( 6,2)     2      0      -2     1' in az),
    (rb'\(-\Delta=4-n_D\) is the gap', 'Lambda**2*(4 - n_D)/(2*pi)' in az),
    (rb'\(c_T(\alpha)-c_A(\alpha)=-4\)', 'Delta(alpha) = c_T(alpha) - c_A(alpha) = -4' in az and 'equal: True' in az),
    (rb'supplies \(-1\) of \(\Delta\)', 'with the Gauss-law edge sector (c_A -> c_A - 1): Delta_edge = n_D - 3' in az),
    (rb'remaining coefficient \(n_D-3\)', 'Delta_edge = n_D - 3' in az),
    (rb'recorded numerically in the paragraph on Moser variables below',
     outs['onshell_controls_out.txt'].count('Moser=0') == 4),
]
fp = flat(payload)
for q, okq in QUOTES:
    assert flat(q) in fp, ('quote not in payload', q)
    assert okq, ('quote not backed', q)
print('quote-check: %d quotes present and backed' % len(QUOTES))
assert 'Delta = n_D - 4' not in az.replace('Delta = n_D - 4', 'Delta = n_D - 3')
print('CTRL-FIRED quote-check (altered output loses its backing)')
assert flat(rb'\(N_s=22-8n_D\)') in fp and flat(rb'\(N_s=21-8n_D\)') not in fp
assert flat(rb'(80 second-jet directions, 820 first-jet') not in fp
print('CTRL-FIRED quote-check (absent variants)')
# ---- splice + bib + reports
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:] and pk.sha1(post) == pk.sha1(pre[:i] + payload + pre[i:])
assert len(post) == len(pre) + len(payload)
print('POST recomputed by slicing: OK', pk.sha1(post), len(post))
bpost = pk.append_bib(bib, entry)
assert bpost == bib + b'\r\n' + entry
print('BIB INS  sha1 %s %d B ; BIB POST sha1 %s %d B' % (pk.sha1(entry), len(entry), pk.sha1(bpost), len(bpost)))
open(D + 'payload_r4_crlf.tex', 'wb').write(payload)
open(D + 'bib_entry_r4_crlf.bib', 'wb').write(entry)
open(D + 'appH-spliced-r4.tex', 'wb').write(post)
open(D + 'namcg-spliced-r4.bib', 'wb').write(bpost)
for lab in (b'ass:EE', b'eq:first-law'):
    assert (b'\\ref{' + lab + b'}' in payload) or (b'\\eqref{' + lab + b'}' in payload)
assert (pk.sha1(payload), len(payload), payload.count(b'\r\n')) == (EXP_INS, EXP_INS_LEN, EXP_INS_CRLF), ('INS mismatch', pk.sha1(payload), len(payload), payload.count(b'\r\n'))
assert (pk.sha1(post), len(post)) == (EXP_POST, EXP_POST_LEN), ('POST mismatch', pk.sha1(post), len(post))
assert pk.sha1(bpost) == EXP_BIB_POST, ('BIB POST mismatch', pk.sha1(bpost))
print('INS CRLF count', payload.count(b'\r\n'))
print('EXPECTED (gatekeeper-computed) INS/POST/BIB POST: MATCH')
print('labels referenced: ass:EE, eq:first-law (exist: checked by kit label guard)')
print('DONE')
