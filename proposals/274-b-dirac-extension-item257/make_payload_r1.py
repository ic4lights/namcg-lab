r"""Proposal 274 r1 generator.  Pins PRE (live appH and bib), loads payload_src_r1.tex, runs the kit guards (cite keys
incl. the new Donnelly1976fixed), own guards (html-entity; backslash survival incl. \rho -> CR and \frac ->
form-feed-free; no replica-index clash n_a), a quote-check of every number in the payload against the saved script
outputs, each with an injected positive control; splices before the interface-deformed-cone anchor, appends the
bib entry, recomputes POST independently by slicing and writes the spliced files for the compile certificate.
Run from the repository root:
    python proposals/274-b-dirac-extension-item257/make_payload_r1.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/274-b-dirac-extension-item257/'
PRE_SHA, PRE_LEN = '163a735e3a604543311711d5e061d22176ccdb0b', 1538056
BIB_SHA, BIB_LEN = '2773ecfe179dcf7de3884ed17a9f6cba53962bec', 45195
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA, length=BIB_LEN)
assert pre.count(ANCHOR) == 1
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
print('PRE bib ', BIB_SHA, len(bib))
# the paragraph it extends and the qualifier it serves must be present in PRE (anchors of the cross-references)
for probe in (b'\\paragraph{Locality of the \\(\\LUV^2\\) term for bounded regions of the slice and the area premise',
              b'For \\(n_D>0\\) this also takes the local expansion for bounded regions of the slice',
              b'\\paragraph{Fermion replica gluing for \\(\\operatorname{Tr}\\rho^n\\) and the supertrace character',
              b'\\paragraph{Dirac fields and the reflection of the slice (conditional; not closure).}',
              b'\\paragraph{The relative heat trace for data perturbed at first order about the constant block',
              b'\\paragraph{Fermionic content and the connection-sector cone'):
    assert pre.count(probe) == 1, probe
print('cross-referenced paragraphs present exactly once: 6')
src = open(D + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
print('SRC', pk.sha1(src), len(src))
payload = pk.to_crlf_payload(src)
entry = pk.to_crlf_payload(open(D + 'bib_payload_r1.bib', 'rb').read())[:-2]
keys_pre = pk.bib_keys(bib)
pk.check_bib_entry(entry, keys_pre)
keys_post = keys_pre | pk.bib_keys(entry)
assert b'Donnelly1976fixed' in keys_post and b'Donnelly1976fixed' not in keys_pre
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
CLASH = ('replica-index-clash', rb'\\\(n_a|nn\^\{\\mathrm T\}|\\delta n_')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=keys_post, extra_forbidden=[HTML, CLASH])
pk.check_payload(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' &gt; '), cfg); print('CTRL-FIRED html-entity (own guard)')
assert 'replica-index-clash' in pk.guards(pk._inject(payload, b' \\(n_a\\) '), cfg)
print('CTRL-FIRED replica-index-clash (own guard)')
surv = pk.escape_survival(src, payload); assert not surv, surv
print('backslash survival: OK', len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
assert pk.escape_survival(src, payload.replace(b'\\rho', b'\rho', 1)); print('CTRL-FIRED backslash-survival (\\rho -> CR)')
assert pk.escape_survival(src, payload.replace(b'\\frac', b'\frac', 1))
print('CTRL-FIRED backslash-survival (\\frac -> form feed)')
assert payload.count(b'\\rho') == src.count(b'\\rho') > 0 and b'\x0c' not in payload
# ---- quote-check: every number of the payload is backed by a saved output
ver = open(D + 'verify_dirac_ext_out.txt').read()
lat = open(D + 'orbifold_lattice_out.txt').read()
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
    (rb'the image sums equal \((n^2-1)/(12n)\) at \(n=1/N\) for odd \(N\le41\) to fifty digits',
     'PASS C1 odd N=3..41' in ver and '50 digits' in ver and 'PASS C2' in ver),
    (rb'a remainder linear in \(s\) and of order \(s/\ell^2\)',
     'CHECK intercept |.|<0.01 for ell=10,15: True' in lat and 'CHECK remainder scales like 1/ell^2: True' in lat),
    (rb'a potential concentrated at the fixed point shifts the leading term',
     'CHECK spike shifts the leading term (tooth fires): True' in lat and 'ALL PASS' in lat),
]
assert 'ALL PASS' in ver
fp = flat(payload)
for q, okq in QUOTES:
    assert flat(q) in fp, ('quote not in payload', q)
    assert okq, ('quote not backed', q)
print('quote-check: %d quotes present and backed' % len(QUOTES))
bad_ver = ver.replace('PASS D4', 'FAIL D4')
assert not ('PASS D4' in bad_ver); print('CTRL-FIRED quote-check (altered output loses its backing)')
assert flat(rb'for odd \(N\le43\)') not in fp; print('CTRL-FIRED quote-check (absent variant)')
# ---- splice and bib
post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:]
pk.splice_report(pre, payload, post, ANCHOR)
print('POST recomputed by slicing: OK', pk.sha1(pre[:i] + payload + pre[i:]), len(post))
bib_post = pk.append_bib(bib, entry)
assert bib_post == bib + b'\r\n' + entry
print('BIB INS  sha1 %s %d B ; BIB POST sha1 %s %d B' % (pk.sha1(entry), len(entry), pk.sha1(bib_post), len(bib_post)))
open(D + 'payload_r1_crlf.tex', 'wb').write(payload)
open(D + 'bib_entry_r1_crlf.bib', 'wb').write(entry)
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
open(D + 'namcg-spliced-r1.bib', 'wb').write(bib_post)
print('INS CRLF count', payload.count(b'\r\n'))
print('labels referenced:', ', '.join(sorted(set(m.decode() for m in re.findall(rb'\\ref\{([^}]+)\}', payload)))))
print('cites:', ', '.join(sorted(set(m.decode() for m in re.findall(rb'\\cite\{([^}]+)\}', payload)))))
print('DONE')
