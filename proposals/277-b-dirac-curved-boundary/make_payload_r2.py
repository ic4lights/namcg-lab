r"""Proposal 277 r2 generator (run from the repository root):
    python proposals/277-b-dirac-curved-boundary/make_payload_r2.py
- pins the live PRE of chapters/appH-microscopic-proofs.tex; bib is not touched (no \cite in the payload);
- builds payload_src_r2.tex from the pinned r1 source by applying the three corrected snippets of review-r1.md,
  extracted from that file and asserted byte-equal in the r2 source (drift controls injected);
- builds the CRLF payload, runs the payload_kit guards with all positive controls, plus own guards with injected
  positive controls: html-entity, backslash survival (\rho synthetic, \rVert, \frac, \sqrt), r1-only wording absent,
  pinned-anchor context, quote-check of claims against saved outputs (new F8b backing from f8b_r2_out.txt);
- splices immediately before the single interface-deformed-cone anchor; POST recomputed independently by slicing.
"""
import hashlib, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/277-b-dirac-curved-boundary/'
PRE_SHA, PRE_LEN = '0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086', 1558052
SRC1_SHA, SRC1_LEN = '347b4a30e622b544de9290d54b0517a4ee46b017', 9436
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
ia = pre.index(ANCHOR)
print('PRE appH', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, ia))
prev = pre.rfind(b'\\paragraph{', 0, ia)
assert pre[prev:].startswith(b'\\paragraph{The Dirac relative heat trace at first order about the frozen model')
assert b'They do not treat a surface \\(\\partial D\\) curved at the constant' in pre[prev:ia]
assert pre[:ia].endswith(b'CONDITIONAL.\r\n\r\n')
print('preceding paragraph is the item-275 paragraph (curved-boundary exclusion sentence present): OK')
for probe in (b'\\paragraph{The \\(\\LUV^2\\) defect about nonconstant backgrounds and the Adler--Zee split',
              b'\\paragraph{The local expansion for bounded regions of the slice with the Dirac sectors',
              b'\\paragraph{The relative heat trace at the constant block for a closed entangling surface'):
    assert pre.count(probe) == 1, probe
print('referenced paragraphs present exactly once: 3')

# ---- r1 source (pinned) and the corrected snippets of review-r1.md
src1 = open(D + 'payload_src_r1.tex', 'rb').read()
assert pk.sha1(src1) == SRC1_SHA and len(src1) == SRC1_LEN
rev = open(D + 'review-r1.md', 'rb').read()
assert b'\r' not in rev
fences = re.findall(rb'```latex\n(.*?)\n```', rev, re.S)
assert len(fences) == 3, len(fences)
OLD1, NEW1, NEW2 = fences
m2 = re.search(rb'Replace `(phase; the trace-norm estimates are the standard ones[^`]*)` with', rev)
m3 = re.search(rb'In the closer, replace `([^`]*)` with `([^`]*)`', rev)
assert m2 and m3
OLD2, OLD3, NEW3 = m2.group(1), m3.group(1), m3.group(2)
print('review snippets extracted: 3 fenced + 3 inline; sha1', ' '.join(pk.sha1(x)[:12] for x in (OLD1, NEW1, NEW2, OLD3, NEW3)))

def apply(src):
    assert src.count(OLD1) == 1
    s = src.replace(OLD1, NEW1, 1)
    # OLD2 is quoted inline on one line; in the source it is broken at one newline
    pat = re.escape(OLD2).replace(rb'\ ', rb'[ \n]')
    hits = list(re.finditer(pat, s))
    assert len(hits) == 1
    a, b = hits[0].span()
    assert s[a:b].replace(b'\n', b' ') == OLD2
    s = s[:a] + NEW2 + s[b:]
    assert s.count(OLD3) == 1
    return s.replace(OLD3, NEW3, 1)

src = apply(src1)
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
for snip in (NEW1, NEW2, NEW3):
    assert src.count(snip) == 1, snip
for snip in (OLD1, OLD3):
    assert src.count(snip) == 0
# drift controls: a one-byte drift in any snippet must break byte equality
for snip in (NEW1, NEW2, NEW3):
    drift = snip.replace(b'\\', b'\\\\', 1) if b'\\' in snip else snip[:-1] + b'!'
    assert src.count(drift) == 0
print('snippets byte-equal in r2 source: 3 new present once, r1 olds absent; CTRL-FIRED snippet-drift x3')
open(D + 'payload_src_r2.tex', 'wb').write(src)
print('SRC r2', pk.sha1(src), len(src))
ml = max(len(l) for l in src.split(b'\n'))
print('max source line length', ml)

payload = pk.to_crlf_payload(src)
open(D + 'payload_r2_crlf.tex', 'wb').write(payload)

cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=set())
pk.check_payload(payload, cfg)

# ---- own guards, each with an injected positive control
def html_entity(p):
    return re.search(rb'&(?:gt|lt|amp|quot|#\d+);', p) is not None
assert not html_entity(payload)
assert payload.count(b'\\(\\kappa\\delta<\\sqrt2-1\\)') == 1
assert html_entity(payload.replace(b'\\(\\kappa\\delta<\\sqrt2-1\\)', b'\\(\\kappa\\delta&lt;\\sqrt2-1\\)', 1))
print("own guard html-entity: CLEAN (literal '<' present); CTRL-FIRED html-entity")

R1_ONLY = [b'outlined', b'\\(\\kappa\\delta<\\tfrac12\\)', b'\\frac{\\kappa\\delta}{1-\\kappa\\delta}',
           b'are the standard ones from the local trace ideals']
def r1_wording(p):
    flat = p.replace(b'\r\n', b' ')
    return [w for w in R1_ONLY if w in flat]
assert r1_wording(payload) == []
for w in R1_ONLY:
    assert r1_wording(payload.replace(b'Problem~B remains open', w + b' Problem~B remains open', 1)) == [w]
print('own guard r1-only wording absent: CLEAN; CTRL-FIRED r1-wording x%d' % len(R1_ONLY))

diff = pk.escape_survival(src, payload)
assert diff == {}, diff
ncmd = len(re.findall(rb'\\[A-Za-z]+', payload))
assert b'\\rho' not in payload
for good, bad in ((b'\\rVert', b'\rVert'), (b'\\frac', b'\x0crac'), (b'\\sqrt', b'\\sqrt'.replace(b'\\s', b' '))):
    assert good in payload
    assert pk.escape_survival(src, payload.replace(good, bad, 1)) != {}, good
synth_src = b'x \\(\\rho\\) y\n'
synth_pay = pk.to_crlf_payload(synth_src)
assert pk.escape_survival(synth_src, synth_pay) == {}
assert pk.escape_survival(synth_src, synth_pay.replace(b'\\rho', b'\rho', 1)) != {}
print('backslash survival: OK %d commands; CTRL-FIRED (\\rVert -> CR); CTRL-FIRED (\\frac -> form feed); '
      'CTRL-FIRED (\\sqrt -> lost backslash); CTRL-FIRED (\\rho -> CR, synthetic)' % ncmd)

# ---- quote-check: claims stated in the payload are backed by the saved outputs
fd = open(D + 'fermi_dirac_out.txt').read()
pp = open(D + 'product_parity_out.txt').read()
fb = open(D + 'f8b_r2_out.txt').read()
flat = payload.replace(b'\r\n', b' ')
quotes = [
    (b'checked in exact arithmetic on surfaces of revolution with an arbitrary profile', 'PASS F4 L\' formally skew', fd),
    (b'are exactly \\(\\gamma^1\\) and \\(\\gamma^2\\)', 'PASS F2 normal block of L\' is exactly gamma^1 d_u1 + gamma^2 d_u2', fd),
    (b'the term of the spin connection in the mean curvature cancels against the', 'PASS F9 B = sum_tangential', fd),
    (b'commutes with \\(\\gamma^1\\gamma^2\\)', 'PASS F7 tangential and order-zero coefficient matrices commute with gamma^1 gamma^2', fd),
    (b'\\(\\lvert\\gamma^\\alpha X_\\alpha\\rvert\\le\\sqrt2\\,\\lvert X\\rvert\\) pointwise',
     'PASS G1 Gam Gam^dag = 2 I: |gamma^alpha X_alpha| <= sqrt2 |X| pointwise', fb),
    (b'\\frac{\\sqrt2\\,\\kappa\\delta}{1-\\kappa\\delta}',
     'PASS G3 |u2 k (1 - u2 k)^{-1}| <= kappa delta/(1 - kappa delta) on |u2| < delta', fb),
    (b'For \\(\\kappa\\delta<\\sqrt2-1\\) the relative bound is less than one',
     'PASS G4 sqrt2 kappa delta/(1 - kappa delta) < 1 on [0,1) iff kappa delta in Interval.Ropen(0, -1 + sqrt(2))', fb),
    (b'2A_G(\\partial D)/(4\\pi s)+O(1)', 'PASS P2 S^2: Tr e^{-sO} - 2A/(4 pi s) -> -1/3 with error O(s)', pp),
    (b'\\frac{n^2-1}{6n}', 'PASS P1 sum_k 2 a_k^2 = (n^2-1)/(6n) for n = 1..60 (exact)', pp),
    (b'eigenvectors of the rotations of the normal plane', 'PASS P7 K_N(0, zbar^{-a}) = 0; sigma_3-eigenvector', pp),
]
for q, backing, out in quotes:
    assert flat.count(q) >= 1, q
    assert backing in out and 'ALL PASS' in out and 'Traceback' not in out, backing
assert 'PASS F8 sphere' in fd and 'G5 umbilic' in fb      # umbilic sharper constant: proposal only
# control: the r1 constant/threshold has no r2 backing line, and altering the r2 threshold loses its quote
alt = flat.replace(b'\\(\\kappa\\delta<\\sqrt2-1\\)', b'\\(\\kappa\\delta<\\tfrac12\\)')
assert alt.count(b'For \\(\\kappa\\delta<\\sqrt2-1\\) the relative bound is less than one') == 0
assert 'iff kappa delta < 1/2' not in fb.split('G5')[0]
print('quote-check: %d quotes present and backed; CTRL-FIRED quote-check (r1 threshold restored has no backing)' % len(quotes))

post = pk.splice_before(pre, ANCHOR, payload)
open(D + 'appH-spliced-r2.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post2 == post and hashlib.sha1(post2).hexdigest() == pk.sha1(post)
assert len(post2) == PRE_LEN + len(payload)
assert post2[i - 4:i] == b'\r\n\r\n' and post2[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
print('POST recomputed by slicing: OK', hashlib.sha1(post2).hexdigest(), len(post2))
print('cites: none; bib unchanged')
