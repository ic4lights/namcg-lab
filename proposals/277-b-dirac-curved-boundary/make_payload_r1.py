r"""Proposal 277 r1 generator (run from the repository root):
    python proposals/277-b-dirac-curved-boundary/make_payload_r1.py
- pins the live PRE of chapters/appH-microscopic-proofs.tex; bib is not touched (no \cite in the payload);
- builds the CRLF payload from payload_src_r1.tex, runs the payload_kit guards with all positive controls, plus own
  guards with injected positive controls: html-entity, backslash survival (\rho -> CR, \frac -> form feed),
  pinned-anchor context (the preceding paragraph is the item-275 paragraph), quote-check of claims against outputs;
- splices immediately before the single interface-deformed-cone anchor; POST recomputed independently by slicing.
"""
import hashlib, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/277-b-dirac-curved-boundary/'
PRE_SHA, PRE_LEN = '0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086', 1558052
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
ia = pre.index(ANCHOR)
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, ia))
prev = pre.rfind(b'\\paragraph{', 0, ia)
assert pre[prev:].startswith(b'\\paragraph{The Dirac relative heat trace at first order about the frozen model')
assert b'They do not treat a surface \\(\\partial D\\) curved at the constant' in pre[prev:ia]
print('preceding paragraph is the item-275 paragraph (curved-boundary exclusion sentence present): OK')
for probe in (b'\\paragraph{The \\(\\LUV^2\\) defect about nonconstant backgrounds and the Adler--Zee split',
              b'\\paragraph{The local expansion for bounded regions of the slice with the Dirac sectors',
              b'\\paragraph{The relative heat trace at the constant block for a closed entangling surface'):
    assert pre.count(probe) == 1, probe
print('referenced paragraphs present exactly once: 3')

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
assert html_entity(payload.replace(b'\\(\\kappa\\delta<\\tfrac12\\)', b'\\(\\kappa\\delta&lt;\\tfrac12\\)', 1))
print('own guard html-entity: CLEAN; CTRL-FIRED html-entity')

diff = pk.escape_survival(src, payload)
assert diff == {}, diff
ncmd = len(re.findall(rb'\\[A-Za-z]+', payload))
assert b'\\rho' not in payload  # the payload has no \rho; use \rVert for the CR control
bad1 = payload.replace(b'\\rVert', b'\rVert', 1)
bad2 = payload.replace(b'\\frac', b'\x0crac', 1)
assert pk.escape_survival(src, bad1) != {} and pk.escape_survival(src, bad2) != {}
assert b'\\frac' in payload and b'\\rVert' in payload
# explicit \rho control on a synthetic source/payload pair
synth_src = b'x \\(\\rho\\) y\n'
synth_pay = pk.to_crlf_payload(synth_src)
assert pk.escape_survival(synth_src, synth_pay) == {}
assert pk.escape_survival(synth_src, synth_pay.replace(b'\\rho', b'\rho', 1)) != {}
print('backslash survival: OK %d commands; CTRL-FIRED backslash-survival (\\rVert -> CR); CTRL-FIRED (\\frac -> form feed); '
      'CTRL-FIRED (\\rho -> CR, synthetic)' % ncmd)

# ---- quote-check: claims stated in the payload are backed by the saved outputs
fd = open(D + 'fermi_dirac_out.txt').read()
pp = open(D + 'product_parity_out.txt').read()
flat = payload.replace(b'\r\n', b' ')
quotes = [
    (b'checked in exact arithmetic on surfaces of revolution with an arbitrary profile', 'PASS F4 L\' formally skew', fd),
    (b'are exactly \\(\\gamma^1\\) and \\(\\gamma^2\\)', 'PASS F2 normal block of L\' is exactly gamma^1 d_u1 + gamma^2 d_u2', fd),
    (b'the term of the spin connection in the mean curvature cancels against the', 'PASS F9 B = sum_tangential', fd),
    (b'commutes with \\(\\gamma^1\\gamma^2\\)', 'PASS F7 tangential and order-zero coefficient matrices commute with gamma^1 gamma^2', fd),
    (b'\\frac{\\kappa\\delta}{1-\\kappa\\delta}', 'PASS F8b sup_{|u|<delta}|f - 1| = kappa delta/(1 - kappa delta) < 1 iff kappa delta < 1/2', fd),
    (b'2A_G(\\partial D)/(4\\pi s)+O(1)', 'PASS P2 S^2: Tr e^{-sO} - 2A/(4 pi s) -> -1/3 with error O(s)', pp),
    (b'\\frac{n^2-1}{6n}', 'PASS P1 sum_k 2 a_k^2 = (n^2-1)/(6n) for n = 1..60 (exact)', pp),
    (b'eigenvectors of the rotations of the normal plane', 'PASS P7 K_N(0, zbar^{-a}) = 0; sigma_3-eigenvector', pp),
]
for q, backing, out in quotes:
    assert flat.count(q) >= 1, q
    assert backing in out and 'ALL PASS' in out and 'Traceback' not in out, backing
alt = flat.replace(b'\\frac{\\kappa\\delta}{1-\\kappa\\delta}', b'\\frac{\\kappa\\delta}{1-2\\kappa\\delta}')
assert alt.count(b'\\frac{\\kappa\\delta}{1-\\kappa\\delta}') == 0
assert 'PASS F8b sup_{|u|<delta}|f - 1| = kappa delta/(1 - 2 kappa delta)' not in fd
print('quote-check: %d quotes present and backed; CTRL-FIRED quote-check (altered relative bound has no backing)' % len(quotes))

post = pk.splice_before(pre, ANCHOR, payload)
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post2 == post and hashlib.sha1(post2).hexdigest() == pk.sha1(post)
assert len(post2) == PRE_LEN + len(payload)
print('POST recomputed by slicing: OK', hashlib.sha1(post2).hexdigest(), len(post2))
print('cites: none; bib unchanged')
