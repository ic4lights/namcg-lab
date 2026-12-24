"""Independent POST recomputation for item 272 r2 (no payload_kit; different parser and splice method).

    python proposals/272-ch07-Top-FP-full-theory/indep_post_r2.py
Path A: splits edits_r2.txt by line markers, splices by index arithmetic on the CRLF bytes, prints sha1/size of
each POST and compares with the generator's spliced files; reverse-applies NEW->OLD and checks PRE returns.
"""
import hashlib

HERE = 'proposals/272-ch07-Top-FP-full-theory/'
lines = open(HERE + 'edits_r2.txt', 'rb').read().split(b'\n')
edits, cur, mode = [], None, None
for ln in lines:
    if ln.startswith(b'@@@ FILE '):
        cur = {'f': ln[9:].decode(), 'old': [], 'new': []}
    elif ln == b'@@@ OLD':
        mode = 'old'
    elif ln == b'@@@ NEW':
        mode = 'new'
    elif ln == b'@@@ END':
        edits.append(cur); mode = None
    elif mode:
        cur[mode].append(ln)
files = {}
for e in edits:
    f = e['f']
    data = files.get(f) or open(f, 'rb').read()
    pre0 = files.get(f + '#pre') or data
    files.setdefault(f + '#pre', data)
    old, new = b'\r\n'.join(e['old']), b'\r\n'.join(e['new'])
    i = data.find(old)
    assert i >= 0 and data.find(old, i + 1) < 0
    files[f] = data[:i] + new + data[i + len(old):]
names = {'chapters/ch07-massless-tensor.tex': 'ch07-massless-tensor-spliced-r2.tex',
         'chapters/appH-microscopic-proofs.tex': 'appH-microscopic-proofs-spliced-r2.tex'}
for f, out in names.items():
    d = files[f]
    gen = open(HERE + out, 'rb').read()
    back = d
    for e in reversed([x for x in edits if x['f'] == f]):
        old, new = b'\r\n'.join(e['old']), b'\r\n'.join(e['new'])
        j = back.find(new); back = back[:j] + old + back[j + len(new):]
    print('INDEP POST %s %s %d B  equal-to-generator=%s  reverse-to-PRE=%s' % (
        f, hashlib.sha1(d).hexdigest(), len(d), d == gen, back == files[f + '#pre']))

# Path B: start from the r1 spliced POSTs and substitute the review-r1 fences (line-scan extraction, no regex)
rl = open(HERE + 'review-r1.md', 'rb').read().replace(b'\r\n', b'\n').split(b'\n')
k0 = rl.index(b'## Corrected snippet')
fences, buf = [], None
for ln in rl[k0:]:
    if ln == b'```latex':
        buf = []
    elif ln == b'```' and buf is not None:
        fences.append(b'\r\n'.join(buf)); buf = None
    elif buf is not None:
        buf.append(ln)
assert len(fences) == 3
spans = [(names_k, a, b) for names_k, a, b in [
    ('chapters/ch07-massless-tensor.tex',
     b'is therefore not a consequence of~\\eqref{eq:T-def} for the full\r\ntheory. It is a posited form: the Euler--Lagrange expression with unit\r\ncoefficient, plus the divergence of a superpotential', fences[0]),
    ('chapters/ch07-massless-tensor.tex',
     b'The case \\(\\Sigma_{\\rho\\mu\\nu}=0\\), which the\r\nsecond reading gives for \\(c=2\\), is the bulk response', fences[1]),
    ('chapters/appH-microscopic-proofs.tex',
     b'Here \\(\\delta\\langle T^{\\mathrm{op}}_{\\mu\\nu}\\rangle\\) has the sign of the stress that the field equation of the block assigns to its sources, \\(\\lambda=-2/c\\) in the remark that follows Theorem~\\ref{thm:mT}.', fences[2])]]
for f, out in names.items():
    d = open(HERE + out.replace('-r2.tex', '-r1.tex'), 'rb').read()
    for ff, a, b in spans:
        if ff == f:
            assert d.count(a) == 1
            d = d.replace(a, b)
    print('PATH-B POST %s %s %d B  equal-to-path-A=%s' % (f, hashlib.sha1(d).hexdigest(), len(d), d == files[f]))
