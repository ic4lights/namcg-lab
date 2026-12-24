"""Independent POST recomputation for item 268 r2: line-based parser, position-sorted byte splice."""
import hashlib, sys
d = 'proposals/268-ch07-deltaA-G-normalisation/'
pre = open('chapters/ch07-massless-tensor.tex', 'rb').read()
assert hashlib.sha1(pre).hexdigest() == '95524cc09f1e3ccd825f20e5e24a48c77030f3f2'
lines = open(d + 'edits_r2.txt', 'rb').read().split(b'\n')
eds, mode, old, new = [], None, [], []
for ln in lines:
    if ln.startswith(b'@@@ FILE'): old, new, mode = [], [], None
    elif ln == b'@@@ OLD': mode = 'o'
    elif ln == b'@@@ NEW': mode = 'n'
    elif ln == b'@@@ END': eds.append((b'\r\n'.join(old), b'\r\n'.join(new))); mode = None
    elif mode == 'o': old.append(ln)
    elif mode == 'n': new.append(ln)
pos = []
for o, n in eds:
    i = pre.find(o); assert i >= 0 and pre.find(o, i + 1) < 0
    pos.append((i, o, n))
pos.sort()
for a, b in zip(pos, pos[1:]): assert a[0] + len(a[1]) <= b[0]
out, cur = b'', 0
for i, o, n in pos: out += pre[cur:i] + n; cur = i + len(o)
out += pre[cur:]
spl = open(d + 'ch07-massless-tensor-spliced-r2.tex', 'rb').read()
print('edits', len(eds), 'POST sha1', hashlib.sha1(out).hexdigest(), len(out), 'B; equals spliced-r2:', out == spl)
print('bare LF', out.count(b'\n') - out.count(b'\r\n'), 'bare CR', out.count(b'\r') - out.count(b'\r\n'))
