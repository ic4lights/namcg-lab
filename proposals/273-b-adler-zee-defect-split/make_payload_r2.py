r"""Proposal 273 r2 generator.  Builds payload_src_r2.tex from payload_src_r1.tex by applying the gatekeeper's
review-r1.md "Corrected snippet" pairs F1-F8 VERBATIM (extracted mechanically from the review file, byte equality
asserted, with drift controls), plus the optional O1 whitespace-only re-wrap; pins PRE (live appH and bib), runs
the kit guards with cite keys, own guards (html-entity; backslash survival incl. \rho -> CR; literal '>' kept),
r1-only wording absent controls, quote-check, each with an injected positive control; splices before the same
anchor, appends the (unchanged) bib entry, recomputes POST independently by slicing.  Run from the repository root:
    python proposals/273-b-adler-zee-defect-split/make_payload_r2.py"""
import re, sys, itertools, os
from fractions import Fraction as F
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/273-b-adler-zee-defect-split/'
PRE_SHA, PRE_LEN = '79a3a97e6f377cb7890072627b5efd96d2cb9369', 1529941
BIB_SHA, BIB_LEN = 'f41cd0c0461d0c7574b3d0dd38da216a6cd87629', 44866
SRC1_SHA = 'e2f2acca08af01be7c61f508494ae8375f542d93'
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA, length=BIB_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
print('PRE bib ', BIB_SHA, len(bib))
src1 = open(D + 'payload_src_r1.tex', 'rb').read()
assert pk.sha1(src1) == SRC1_SHA and b'\r' not in src1
print('SRC r1', pk.sha1(src1), len(src1))
review = open(D + 'review-r1.md', 'rb').read()
print('review-r1.md sha1', pk.sha1(review), len(review))


# ---------------------------------------------------------------- extraction of the F pairs from the review
def extract(rev):
    sec = rev.split(b'## Corrected snippet', 1)[1].split(b'No integrator instructions', 1)[0]
    blocks = re.split(rb'(?m)^(F\d) \xe2\x80\x94 ', sec)        # "F7 -- " with an em dash (UTF-8)
    pairs = []
    for tag, body in zip(blocks[1::2], blocks[2::2]):
        mode = b'after' if body.startswith(b'after') else b'replace'
        for m in re.finditer(rb'`([^`\n]+)`\s*(?:with|insert)\s*```latex\n(.*?)\n```', body, re.S):
            pairs.append((tag.decode(), mode.decode(), m.group(1), m.group(2)))
    return pairs


def resolve_old(old, text):
    """The review writes source line breaks as a literal backslash-n; LaTeX such as \neq also contains it.
    Try every reading of each backslash-n and require exactly one reading to occur, exactly once."""
    pos = [m.start() for m in re.finditer(rb'\\n', old)]
    hits = []
    for choice in itertools.product((0, 1), repeat=len(pos)):
        out, last = b'', 0
        for p, c in zip(pos, choice):
            out += old[last:p] + (b'\n' if c else b'\\n'); last = p + 2
        out += old[last:]
        n = text.count(out)
        if n:
            hits.append((out, n))
    assert len(hits) == 1 and hits[0][1] == 1, ('old not uniquely resolved', old, hits)
    return hits[0][0]


pairs = extract(review)
assert [p[0] for p in pairs] == ['F7', 'F8', 'F4', 'F6', 'F3', 'F2', 'F1', 'F5', 'F5'], [p[0] for p in pairs]
print('extracted %d OLD/NEW pairs from review-r1.md: %s' % (len(pairs), ' '.join(p[0] for p in pairs)))


def apply_pairs(src, prs):
    out, applied = src, []
    for tag, mode, old, new in prs:
        o = resolve_old(old, out)
        rep = (o + b'\n' + new) if mode == 'after' else new
        assert out.count(o) == 1
        out = out.replace(o, rep, 1)
        applied.append((tag, mode, o, new, rep))
    return out, applied


src2, applied = apply_pairs(src1, pairs)
# ---- O1 (optional, whitespace only): re-wrap the long source line of r1
O1_OLD = (b'coefficient contributes a multiple of the same change. An entropy term with coefficient \\(\\Delta\\) '
          b'therefore cancels the defect if and only if \\(c_T=0\\), that is\n')
O1_NEW = (b'coefficient contributes a multiple of the same change. An entropy term with coefficient \\(\\Delta\\) '
          b'therefore\ncancels the defect if and only if \\(c_T=0\\), that is\n')
assert src2.count(O1_OLD) == 1 and re.sub(rb'\s+', b' ', O1_OLD) == re.sub(rb'\s+', b' ', O1_NEW)
src2 = src2.replace(O1_OLD, O1_NEW, 1)
print('O1 re-wrap applied (whitespace only); max source line r1 %d -> r2 %d chars' % (
    max(map(len, src1.split(b'\n'))), max(map(len, src2.split(b'\n')))))


def verbatim_ok(text, appl):
    for tag, mode, o, new, rep in appl:
        if text.count(new) != 1 or text.count(rep) != 1:
            return False, tag
    return True, None


ok, bad = verbatim_ok(src2, applied); assert ok, bad
print('VERBATIM: all %d review NEW snippets present byte-for-byte, exactly once' % len(applied))
for tag, mode, o, new, rep in applied:
    print('  %s %-7s OLD %3d B -> NEW %3d B  sha1(NEW) %s' % (tag, mode, len(o), len(new), pk.sha1(new)))
# drift controls: (a) a drifted review snippet no longer matches the produced source
drev = review.replace(b'density in the presentation above,', b'density in this presentation,', 1)
assert drev != review
ok_d, tag_d = verbatim_ok(src2, [a for a in apply_pairs(src1, extract(drev))[1]])
assert not ok_d and tag_d == 'F2'; print('CTRL-FIRED verbatim drift (review snippet altered -> F2 mismatch)')
# (b) a drifted payload no longer contains the review bytes
ok_d, tag_d = verbatim_ok(src2.replace(b'\\(-n_D\\), the excess', b'\\(n_D\\), the excess', 1), applied)
assert not ok_d and tag_d == 'F6'; print('CTRL-FIRED verbatim drift (payload altered -> F6 mismatch)')
# (c) the \n-resolution refuses an OLD that is absent
try:
    resolve_old(b'which no term\\nof that kind cancels.', src1); raise SystemExit('resolve control did not fire')
except AssertionError:
    print('CTRL-FIRED old-resolution (absent OLD refused)')
# ---- r1-only wording must be gone (each present in r1: positive control)
flat = lambda b: re.sub(rb'\s+', b' ', b)
R1_ONLY = [b'which no term of this kind cancels', b'the published contact term', b'together with the Dirac gluing term',
           b'820 first-jet directions', b'term therefore splits into', b'of the induced density, whose',
           b'the coefficient of \\(R_G\\) is the value', b'\\(c_T\\neq0\\), a term of the form']
for s in R1_ONLY:
    assert s in flat(src1), ('control: r1 lacks', s)
    assert s not in flat(src2), ('r1-only wording survived', s)
print('r1-only wording absent: %d phrases (each CTRL-FIRED on r1)' % len(R1_ONLY))
assert b'\\(n_D>0\\)' in src2 and b'&gt;' not in src2; print('literal ">" kept: \\(n_D>0\\)')
# ---- write / idempotence of payload_src_r2.tex
p2 = D + 'payload_src_r2.tex'
if os.path.exists(p2):
    assert open(p2, 'rb').read() == src2, 'payload_src_r2.tex differs from the regenerated source'
else:
    open(p2, 'wb').write(src2)
assert src2.endswith(b'CONDITIONAL.\n') and b'\r' not in src2
print('SRC r2', pk.sha1(src2), len(src2))
payload = pk.to_crlf_payload(src2)
# ---- bib entry (unchanged from r1)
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
open(D + 'payload_r2_crlf.tex', 'wb').write(payload)
open(D + 'bib_entry_r2_crlf.bib', 'wb').write(entry)
open(D + 'appH-spliced-r2.tex', 'wb').write(post)
open(D + 'namcg-spliced-r2.bib', 'wb').write(bpost)
for lab in (b'ass:EE', b'eq:first-law'):
    assert (b'\\ref{' + lab + b'}' in payload) or (b'\\eqref{' + lab + b'}' in payload)
print('labels referenced: ass:EE, eq:first-law (exist: checked by kit label guard)')
print('DONE')
