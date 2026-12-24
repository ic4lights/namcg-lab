"""Independent POST recomputation for item 268 r3 (both files): line-based parser of edits_r3.txt,
per-file position-sorted byte splice from the live PREs."""
import hashlib
d = 'proposals/268-ch07-deltaA-G-normalisation/'
PIN = {b'chapters/ch07-massless-tensor.tex': '95524cc09f1e3ccd825f20e5e24a48c77030f3f2',
       b'chapters/ch06-entanglement-equilibrium.tex': '54ae3e868f0e306d37d03c777919cbb486857435'}
SPL = {b'chapters/ch07-massless-tensor.tex': 'ch07-massless-tensor-spliced-r3.tex',
       b'chapters/ch06-entanglement-equilibrium.tex': 'ch06-entanglement-equilibrium-spliced-r3.tex'}
eds, mode, f, old, new = [], None, None, [], []
for ln in open(d + 'edits_r3.txt', 'rb').read().split(b'\n'):
    if ln.startswith(b'@@@ FILE '): f, old, new, mode = ln[9:], [], [], None
    elif ln == b'@@@ OLD': mode = 'o'
    elif ln == b'@@@ NEW': mode = 'n'
    elif ln == b'@@@ END': eds.append((f, b'\r\n'.join(old), b'\r\n'.join(new))); mode = None
    elif mode == 'o': old.append(ln)
    elif mode == 'n': new.append(ln)
print('edits', len(eds))
for fn, pin in PIN.items():
    pre = open(fn.decode(), 'rb').read()
    assert hashlib.sha1(pre).hexdigest() == pin
    pos = []
    for g, o, n in eds:
        if g != fn: continue
        i = pre.find(o); assert i >= 0 and pre.find(o, i + 1) < 0
        pos.append((i, o, n))
    pos.sort()
    for a, b in zip(pos, pos[1:]): assert a[0] + len(a[1]) <= b[0]
    out, cur = b'', 0
    for i, o, n in pos: out += pre[cur:i] + n; cur = i + len(o)
    out += pre[cur:]
    spl = open(d + SPL[fn], 'rb').read()
    print(fn.decode(), 'edits', len(pos), 'POST sha1', hashlib.sha1(out).hexdigest(), len(out), 'B; equals', SPL[fn] + ':', out == spl,
          '| bare LF', out.count(b'\n') - out.count(b'\r\n'), 'bare CR', out.count(b'\r') - out.count(b'\r\n'))
