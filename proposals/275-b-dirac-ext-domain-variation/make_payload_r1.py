r"""Proposal 275 r1 generator (run from the repository root):
    python proposals/275-b-dirac-ext-domain-variation/make_payload_r1.py
- pins the live PRE of chapters/appH-microscopic-proofs.tex; bib is not touched (no \cite in the payload);
- builds the CRLF payload from payload_src_r1.tex, runs the payload_kit guards with all positive controls, plus own
  guards with injected positive controls: html-entity, backslash survival (\rho -> CR, \frac -> form feed),
  pinned-anchor context (the preceding paragraph is the item-274 paragraph), quote-check of numbers against outputs;
- splices immediately before the single interface-deformed-cone anchor; POST recomputed independently by slicing.
"""
import hashlib, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/275-b-dirac-ext-domain-variation/'
PRE_SHA, PRE_LEN = '9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5', 1549001
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
ia = pre.index(ANCHOR)
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, ia))
prev = pre.rfind(b'\\paragraph{', 0, ia)
assert pre[prev:].startswith(b'\\paragraph{The local expansion for bounded regions of the slice with the Dirac sectors')
assert b'The extension is therefore taken covariantly' in pre[prev:ia].replace(b'\r\n', b' ')
print('preceding paragraph is the item-274 Dirac paragraph (covariant extension sentence present): OK')
for probe in (b'\\paragraph{The \\(\\LUV^2\\) defect about nonconstant backgrounds and the Adler--Zee split',
              b'\\paragraph{The relative heat trace for data perturbed at first order about the constant block'):
    assert pre.count(probe) == 1, probe
print('referenced paragraphs present exactly once: 2')

src = open(D + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
print('SRC r1', pk.sha1(src), len(src))
payload = pk.to_crlf_payload(src)
open(D + 'payload_r1_crlf.tex', 'wb').write(payload)

cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=set())
pk.check_payload(payload, cfg)

# ---- own guards, each with an injected positive control
def html_entity(p):
    return re.search(rb'&(?:gt|lt|amp|quot|#\d+);', p) is not None
assert not html_entity(payload)
assert html_entity(payload.replace(b'\\lvert a\\rvert<\\tfrac12', b'\\lvert a\\rvert&lt;\\tfrac12', 1))
print('own guard html-entity: CLEAN; CTRL-FIRED html-entity')

diff = pk.escape_survival(src, payload)
assert diff == {}, diff
ncmd = len(re.findall(rb'\\[A-Za-z]+', payload))
bad1 = payload.replace(b'\\rho', b'\r', 1) if b'\\rho' in payload else payload.replace(b'\\rvert', b'\rvert', 1)
bad2 = payload.replace(b'\\frac', b'\x0crac', 1)
assert pk.escape_survival(src, bad1) != {} and pk.escape_survival(src, bad2) != {}
assert b'\\frac' in payload
print('backslash survival: OK %d commands; CTRL-FIRED backslash-survival (\\rho or \\rvert -> CR); CTRL-FIRED (\\frac -> form feed)' % ncmd)

# ---- quote-check: numbers stated in the payload are backed by the saved outputs
dens = open(D + 'verify_densities_out.txt').read()
strt = open(D + 'verify_straightening_out.txt').read()
quotes = [
    (b'to \\(10^{-9}\\)', 'N1 max deviation over the six twists', dens),
    (b'\\(C_N=\\sum_k2a_k^2=(n^2-1)/(6n)\\)', 'PASS N1 n=12: sum_k 2 a_k^2 = 143/72', dens),
    (b'\\(a^2-\\lvert a\\rvert\\)', 'componentwise-regular: int h_rel', dens),
    (b'order \\(r^{-\\lvert a\\rvert-1}\\)', 'PASS C3a trace-free shear on Phi has tip order -a-1', strt),
    (b'\\(r^{-2\\lvert a\\rvert}\\) for \\(K_N^2\\)', 'leading singular term harmonic', dens),
    (b'decrease as \\(e^{-r^2/s}\\)', "e^{2z} sqrt(z) at z=4..20", dens),
    (b'\\(\\gamma^i\\mathfrak s_{ij}\\partial_{u^j}=[Z,K_0]\\)', 'PASS C4b delta K = [X, K0]', strt),
    (b'lifted by \\(\\gamma^1\\gamma^2\\gamma^3\\gamma^4\\)', 'PASS C6b Gamma commutes with gamma^1 gamma^2', strt),
]
flat = payload.replace(b'\r\n', b' ')
for q, backing, out in quotes:
    assert flat.count(q) >= 1, q
    assert backing in out and 'FAIL' not in out and 'ALL PASS' in out, backing
assert 'quote' and not (b'to \\(10^{-12}\\)' in flat)
# control: an altered number loses its backing / is absent
alt = flat.replace(b'to \\(10^{-9}\\)', b'to \\(10^{-15}\\)')
assert alt.count(b'to \\(10^{-9}\\)') == 0
assert 'N1 max deviation over the six twists: 6.6e-14' in dens or re.search(r'max deviation over the six twists: (\d\.\de-1[0-9])', dens)
dev = float(re.search(r'max deviation over the six twists: ([0-9.e+-]+)', dens).group(1))
assert dev < 1e-9 and not dev < 1e-30
print('quote-check: %d quotes present and backed (N1 max deviation %.1e < 1e-9); CTRL-FIRED quote-check (altered 10^{-9} absent)' % (len(quotes), dev))

post = pk.splice_before(pre, ANCHOR, payload)
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
# independent POST by slicing (not the kit)
i = pre.index(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post2 == post and hashlib.sha1(post2).hexdigest() == pk.sha1(post)
assert len(post2) == PRE_LEN + len(payload)
print('POST recomputed by slicing: OK', hashlib.sha1(post2).hexdigest(), len(post2))
print('cites: none; bib unchanged')
