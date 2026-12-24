"""Independent POST for item 269 r2 (does not import payload_kit). Line-based splice from the live PRE.

Usage (repo root): python proposals/269-thm-mT-on-shell/indep_post_r2.py
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
pre = open(os.path.join(ROOT, 'chapters', 'ch07-massless-tensor.tex'), 'rb').read()
print('PRE sha1', hashlib.sha1(pre).hexdigest(), len(pre), 'B')
lines = pre.split(b'\r\n')
src = open(os.path.join(HERE, 'payload_prop_r2.tex'), 'rb').read().decode('ascii').replace('\r\n', '\n')
# independent rebuild of the r2 source: r1 source + the six review-r1 latex fences (split-based, no regex)
rev = open(os.path.join(HERE, 'review-r1.md'), 'rb').read().decode('utf-8').replace('\r\n', '\n')
bodies = [part.split('```', 1)[0] for part in rev.split('```latex\n')[1:]]
assert len(bodies) == 6
r1 = open(os.path.join(HERE, 'payload_prop_r1.tex'), 'rb').read().decode('ascii')
for o, n in zip(bodies[0::2], bodies[1::2]):
    o, n = o.rstrip('\n'), n.rstrip('\n')
    assert r1.count(o) == 1
    r1 = r1.replace(o, n)
print('r2 source rebuilt from r1 + review fences equals payload_prop_r2.tex:', r1 == src)
assert r1 == src
plines = [l.encode('ascii') for l in src.rstrip('\n').split('\n')] + [b'']
idx_sec = [i for i, l in enumerate(lines) if l == b'\\section{Two transverse-traceless polarizations}']
assert len(idx_sec) == 1 and lines[idx_sec[0] - 1] == b''
i = idx_sec[0]
lines = lines[:i] + plines + lines[i:]
idx_s = [j for j, l in enumerate(lines) if l == b'normalisation~\\eqref{eq:Top-norm} posited in Theorem~\\ref{thm:mT}.']
assert len(idx_s) == 1
j = idx_s[0]
lines = lines[:j + 1] + [b'For variations that solve~\\eqref{eq:FP-eom} near the diamond no',
                         b'normalisation is needed (Proposition~\\ref{prop:mT-onshell}).'] + lines[j + 1:]
post = b'\r\n'.join(lines)
spl = open(os.path.join(HERE, 'ch07-massless-tensor-spliced-r2.tex'), 'rb').read()
bare_lf = sum(1 for k in range(len(post)) if post[k] == 10 and (k == 0 or post[k - 1] != 13))
bare_cr = sum(1 for k in range(len(post)) if post[k] == 13 and (k + 1 >= len(post) or post[k + 1] != 10))
print('POST sha1', hashlib.sha1(post).hexdigest(), len(post), 'B; equals spliced-r2:', post == spl,
      '| bare LF', bare_lf, 'bare CR', bare_cr)
