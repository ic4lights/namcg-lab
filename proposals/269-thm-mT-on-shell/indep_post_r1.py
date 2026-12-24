"""Independent POST for item 269 r1 (does not import payload_kit). Line-based splice from the live PRE.

Usage (repo root): python proposals/269-thm-mT-on-shell/indep_post_r1.py
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
pre = open(os.path.join(ROOT, 'chapters', 'ch07-massless-tensor.tex'), 'rb').read()
print('PRE sha1', hashlib.sha1(pre).hexdigest(), len(pre), 'B')
lines = pre.split(b'\r\n')
src = open(os.path.join(HERE, 'payload_prop_r1.tex'), 'rb').read().decode('ascii').replace('\r\n', '\n')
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
spl = open(os.path.join(HERE, 'ch07-massless-tensor-spliced-r1.tex'), 'rb').read()
bare_lf = sum(1 for k in range(len(post)) if post[k] == 10 and (k == 0 or post[k - 1] != 13))
bare_cr = sum(1 for k in range(len(post)) if post[k] == 13 and (k + 1 >= len(post) or post[k + 1] != 10))
print('POST sha1', hashlib.sha1(post).hexdigest(), len(post), 'B; equals spliced-r1:', post == spl,
      '| bare LF', bare_lf, 'bare CR', bare_cr)
