r"""Proposal 274 r2 generator.
- Pins PRE (live appH and bib; the bib is read only to pin it and to collect the existing cite keys: it is NOT changed).
- Pins review-r1.md and payload_src_r1.tex, extracts the four fenced ```latex snippets of review-r1.md (R1+m3, m1-old,
  m1-new, m2) and applies them verbatim to the r1 source, giving payload_src_r2.tex; asserts byte equality of every
  snippet in the r2 source and in the CRLF payload (with drift controls that must fire).
- Kit guards with positive controls; own guards: html-entity, replica-index-clash, no-Donnelly, r1-only wording
  absent, backslash survival (\rho -> CR, \frac -> form feed), each with an injected positive control.
- Quote-check of every number of the payload against the saved script outputs (incl. verify_parametrix_r2_out.txt).
- Splices immediately before the single interface-deformed-cone anchor; recomputes POST independently by slicing.
Run from the repository root:
    python proposals/274-b-dirac-extension-item257/make_payload_r2.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/274-b-dirac-extension-item257/'
PRE_SHA, PRE_LEN = '163a735e3a604543311711d5e061d22176ccdb0b', 1538056
BIB_SHA, BIB_LEN = '2773ecfe179dcf7de3884ed17a9f6cba53962bec', 45195
REV_SHA = '96b74d139c9a46c85db2637359e121fd7fd11583'
SRC1_SHA, SRC1_LEN = 'f5e582c8c2d7f4ccd4aa91ec9233b55e4002dcb8', 9828
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA, length=BIB_LEN)
assert pre.count(ANCHOR) == 1
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
print('PRE bib ', BIB_SHA, len(bib), '(read-only; no bib change in r2)')
for probe in (b'\\paragraph{Locality of the \\(\\LUV^2\\) term for bounded regions of the slice and the area premise',
              b'For \\(n_D>0\\) this also takes the local expansion for bounded regions of the slice',
              b'\\paragraph{Fermion replica gluing for \\(\\operatorname{Tr}\\rho^n\\) and the supertrace character',
              b'\\paragraph{Dirac fields and the reflection of the slice (conditional; not closure).}',
              b'\\paragraph{The relative heat trace for data perturbed at first order about the constant block',
              b'\\paragraph{Fermionic content and the connection-sector cone'):
    assert pre.count(probe) == 1, probe
print('cross-referenced paragraphs present exactly once: 6')
# the paragraph immediately before the anchor is the item-273 paragraph that m2 calls "the preceding paragraph"
i_anchor = pre.index(ANCHOR)
prev_par = pre.rfind(b'\\paragraph{', 0, i_anchor)
assert b'For \\(n_D>0\\) this also takes the local expansion' in pre[prev_par:i_anchor]
print('preceding paragraph carries the item-273 n_D>0 qualifier: OK')

# ---------------- snippets from the final review (verbatim)
rev = pk.read(D + 'review-r1.md', sha1=REV_SHA)
assert b'\r' not in rev
blocks = re.findall(rb'```latex\n(.*?)\n```', rev, re.S)
assert len(blocks) == 4, len(blocks)
R1, M1_OLD, M1_NEW, M2 = blocks
assert R1.startswith(b'\\emph{Orbifold values.}') and R1.endswith(b'at the fixed surface.')
assert M1_OLD.startswith(b'Where the coefficient') and M1_NEW.startswith(b'Where the coefficient')
assert M2.startswith(b'For \\(n_D>0\\)') and M2.endswith(b'it is not established.')
assert b'&gt;' not in M2 and b'n_D>0' in M2
print('review snippets extracted: R1+m3 %d B, m1-old %d B, m1-new %d B, m2 %d B' % tuple(map(len, blocks)))

src1 = pk.read(D + 'payload_src_r1.tex', sha1=SRC1_SHA, length=SRC1_LEN)
# R1 + m3: replace from \emph{Orbifold values.} through the first "surface." inclusive; keep "For every such background"
a = src1.index(b'\\emph{Orbifold values.}')
b_ = src1.index(b'surface.', a) + len(b'surface.')
assert src1[b_:b_ + 1] == b' ' and src1[b_ + 1:].startswith(b'For every such background, its connection')
assert pk.line_of(src1, a) == 75 and pk.line_of(src1, b_) == 81
assert src1[a - 1:a] == b'\n'
s = src1[:a] + R1 + b'\n' + src1[b_ + 1:]
# m1
assert s.count(M1_OLD) == 1 and pk.line_of(src1, src1.index(M1_OLD)) == 60
s = s.replace(M1_OLD, M1_NEW, 1)
# m2
M2_AFTER = b'\\(2\\) at \\((N_s,n_D)=(6,2)\\).'
assert s.count(M2_AFTER) == 1 and pk.line_of(src1, src1.index(M2_AFTER)) == 54
j = s.index(M2_AFTER) + len(M2_AFTER)
assert s[j:j + 1] == b' '
s = s[:j] + b'\n' + M2 + b'\n' + s[j + 1:]
src = s
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
open(D + 'payload_src_r2.tex', 'wb').write(src)
print('SRC r2', pk.sha1(src), len(src))

# ---------------- byte equality of each snippet, with drift controls
def snippets_present(text, snips, eol=b'\n'):
    return [k for k, v in snips.items() if text.count(v.replace(b'\n', eol)) != 1]
SN = {'R1+m3': R1, 'm1': M1_NEW, 'm2': M2}
assert snippets_present(src, SN) == []
payload = pk.to_crlf_payload(src)
assert snippets_present(payload, SN, b'\r\n') == []
print('snippet byte equality (LF source and CRLF payload): R1+m3, m1, m2 OK')
for k, v in SN.items():
    drift = v[:40] + v[40:41].swapcase() + v[41:] if v[40:41].isalpha() else v[:40] + b'#' + v[41:]
    assert drift != v and k in snippets_present(src, {k: drift}); print('CTRL-FIRED snippet-drift', k)
assert M1_OLD not in src; print('m1-old text absent from r2 source: OK')

# ---------------- own guards
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
CLASH = ('replica-index-clash', rb'\\\(n_a|nn\^\{\\mathrm T\}|\\delta n_')
DONN = ('donnelly', rb'(?i)donnelly')
R1ONLY = ('r1-only-wording', rb'that fixes\s+\\\(\\partial D\\\)|frozen model with\r\na jump is differentiable'
          rb'|The leading term of the equivariant trace, \\\(\\operatorname\{tr\}M\^k|\\cite\{Donnelly')
keys = pk.bib_keys(bib)
assert b'Donnelly1976fixed' not in keys
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=keys,
                     extra_forbidden=[HTML, CLASH, DONN, R1ONLY])
pk.check_payload(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' &gt; '), cfg); print('CTRL-FIRED html-entity (own guard)')
assert 'html-entity' in pk.guards(payload.replace(b'n_D>0', b'n_D&gt;0', 1), cfg)
print('CTRL-FIRED html-entity (m2 literal > replaced by &gt;)')
assert payload.count(b'n_D>0') == 1
assert 'replica-index-clash' in pk.guards(pk._inject(payload, b' \\(n_a\\) '), cfg)
print('CTRL-FIRED replica-index-clash (own guard)')
assert 'donnelly' in pk.guards(pk._inject(payload, b' Donnelly '), cfg); print('CTRL-FIRED donnelly (own guard)')
cite_ctrl = pk.guards(pk._inject(payload, b'~\\cite{Donnelly1976fixed} '), cfg)
assert 'donnelly' in cite_ctrl and 'cite:Donnelly1976fixed' in cite_ctrl
print('CTRL-FIRED cite:Donnelly1976fixed (key absent from the unchanged bib)')
p1 = open(D + 'payload_r1_crlf.tex', 'rb').read()
r1_hits = [m.group(0) for m in re.finditer(R1ONLY[1], p1)]
assert len(r1_hits) == 4, r1_hits
assert 'r1-only-wording' in pk.guards(p1, cfg)
print('CTRL-FIRED r1-only-wording (on the r1 payload: %d hits)' % len(r1_hits))
for h in r1_hits:
    assert 'r1-only-wording' in pk.guards(pk._inject(payload, b' ' + h.replace(b'\r\n', b' ') + b' '), cfg) or \
        'r1-only-wording' in pk.guards(payload + h, cfg)
print('CTRL-FIRED r1-only-wording (each r1 phrase injected)')
surv = pk.escape_survival(src, payload); assert not surv, surv
print('backslash survival: OK', len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
assert pk.escape_survival(src, payload.replace(b'\\rho', b'\rho', 1)); print('CTRL-FIRED backslash-survival (\\rho -> CR)')
assert pk.escape_survival(src, payload.replace(b'\\frac', b'\frac', 1))
print('CTRL-FIRED backslash-survival (\\frac -> form feed)')
assert payload.count(b'\\rho') == src.count(b'\\rho') > 0 and b'\x0c' not in payload
assert re.findall(rb'\\cite\{([^}]+)\}', payload) == [b'MazzeoVertman2012']

# ---------------- quote-check
ver = open(D + 'verify_dirac_ext_out.txt').read()
lat = open(D + 'orbifold_lattice_out.txt').read()
par = open(D + 'verify_parametrix_r2_out.txt').read()
flat = lambda b: re.sub(rb'\s+', b' ', b)
QUOTES = [
    (rb'is \((-1)^{n+1}\) times the identity', 'PASS A1 integer n=1..40' in ver and 'PASS A2' in ver),
    (rb'\(a_k=k/n\), \(\lvert a_k\rvert<\tfrac12\)', 'PASS A3' in ver),
    (rb'if and only if \(L=1-2\hat N\hat N^{\mathrm T}\) there', 'PASS D2' in ver and 'PASS D7' in ver),
    (rb'(sign \(-\)) and of \(\gamma_5\hat N_a\gamma^a\) (sign \(+\))', 'PASS D3' in ver),
    (rb'\(\hat N=\pm e_1\) and \(L\) is the reflection \(X_1\mapsto-X_1\)', 'PASS D5' in ver),
    (rb'\(\hat N_2=\Theta^{22}/\lvert N\rvert_G=0\) for every \(\Theta\)', 'PASS D4' in ver),
    (rb'by \(2\varepsilon\lvert\delta\hat N_\perp\rvert\)', 'PASS D6' in ver),
    (rb'\((n^2-1)/(12n)\) per two-component block, \(-\tfrac12\) times the scalar value per component',
     'PASS B1' in ver and 'PASS B4' in ver and 'PASS B3' in ver),
    (rb'=\frac{n^2-1}{6n}\,\frac{A_G(\partial D)}{4\pi s}', 'PASS B4' in ver),
    (rb'\(2\Lambda_{\mathrm{UV},f}^2A_G(\partial D)/48\pi\)', 'PASS F3' in ver and 'PASS B5' in ver),
    (rb'\(c_A=N_{\mathrm{tot}}/6+n_D\) on these backgrounds, \(2\) at \((N_s,n_D)=(6,2)\)',
     'PASS F1' in ver and 'PASS F2' in ver),
    (rb'to the model with the jump \(J^{-1}\)', 'PASS E1' in ver and 'PASS E2' in ver and 'PASS E3' in ver),
    (rb'the central monodromy for \(n\le40\)', 'PASS A1 integer n=1..40' in ver),
    (rb'two hundred random \(\Theta\) and conormals', '200 seeds' in ver),
    (rb'with coefficient \(a(1-\lambda)\), not square integrable at the tip',
     'PASS G1' in ver and 'PASS G2' in ver and 'PASS G3' in ver),
    (rb'so that \(M^N=1\)', 'PASS C3' in ver),
    (rb'\int_{\mathbb R^2}e^{-\lvert(1-R)y\rvert^2/4s}\,\frac{\mathrm d^2y}{4\pi s}=\frac1{\det(1-R)}',
     'PASS P1' in par and 'PASS P2' in par and 'PASS P3' in par and 'PASS T1' in par),
    (rb'gives \(\operatorname{tr}M^k/(4\sin^2(\pi k/N))\) times', 'PASS P1' in par and 'PASS P6' in par),
    (rb'through odd moments of the Gaussian or through linear forms on the normal plane invariant under \(R\), which vanish',
     'PASS P4' in par and 'PASS P5' in par),
    (rb'the image sums equal \((n^2-1)/(12n)\) at \(n=1/N\) for odd \(N\le41\) to fifty digits',
     'PASS C1 odd N=3..41' in ver and '50 digits' in ver and 'PASS C2' in ver),
    (rb'a remainder linear in \(s\) and of order \(s/\ell^2\)',
     'CHECK intercept |.|<0.01 for ell=10,15: True' in lat and 'CHECK remainder scales like 1/ell^2: True' in lat),
    (rb'a potential concentrated at the fixed point shifts the leading term',
     'CHECK spike shifts the leading term (tooth fires): True' in lat and 'ALL PASS' in lat),
]
assert 'ALL PASS' in ver and 'ALL PASS' in par
fp = flat(payload)
for q, okq in QUOTES:
    assert flat(q) in fp, ('quote not in payload', q)
    assert okq, ('quote not backed', q)
print('quote-check: %d quotes present and backed' % len(QUOTES))
bad_par = par.replace('PASS P2', 'FAIL P2')
assert 'PASS P2' not in bad_par; print('CTRL-FIRED quote-check (altered parametrix output loses its backing)')
assert flat(rb'for odd \(N\le43\)') not in fp; print('CTRL-FIRED quote-check (absent variant)')

# ---------------- splice (appH only)
post = pk.splice_before(pre, ANCHOR, payload)
post_indep = pre[:i_anchor] + payload + pre[i_anchor:]
assert post == post_indep and len(post) == len(pre) + len(payload)
pk.splice_report(pre, payload, post, ANCHOR)
print('POST recomputed by slicing: OK', pk.sha1(post_indep), len(post_indep))
assert pk.sha1(bib) == BIB_SHA; print('bib unchanged: no BIB INS/POST in r2')
open(D + 'payload_r2_crlf.tex', 'wb').write(payload)
open(D + 'appH-spliced-r2.tex', 'wb').write(post)
print('INS CRLF count', payload.count(b'\r\n'))
print('labels referenced:', ', '.join(sorted(set(m.decode() for m in re.findall(rb'\\ref\{([^}]+)\}', payload)))))
print('cites:', ', '.join(sorted(set(m.decode() for m in re.findall(rb'\\cite\{([^}]+)\}', payload)))))
print('DONE')
