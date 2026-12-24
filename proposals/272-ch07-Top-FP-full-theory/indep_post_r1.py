"""Independent POST recomputation for item 272 r1 (no payload_kit; different parser and splice method).

    python proposals/272-ch07-Top-FP-full-theory/indep_post_r1.py
Splits edits_r1.txt by line markers, splices by index arithmetic on the CRLF bytes, prints sha1/size of
each POST and compares with the generator's spliced files; reverse-applies NEW->OLD and checks PRE returns.
"""
import hashlib

HERE = 'proposals/272-ch07-Top-FP-full-theory/'
lines = open(HERE + 'edits_r1.txt', 'rb').read().split(b'\n')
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
names = {'chapters/ch07-massless-tensor.tex': 'ch07-massless-tensor-spliced-r1.tex',
         'chapters/appH-microscopic-proofs.tex': 'appH-microscopic-proofs-spliced-r1.tex'}
for f, out in names.items():
    d = files[f]
    gen = open(HERE + out, 'rb').read()
    back = d
    for e in reversed([x for x in edits if x['f'] == f]):
        old, new = b'\r\n'.join(e['old']), b'\r\n'.join(e['new'])
        j = back.find(new); back = back[:j] + old + back[j + len(new):]
    print('INDEP POST %s %s %d B  equal-to-generator=%s  reverse-to-PRE=%s' % (
        f, hashlib.sha1(d).hexdigest(), len(d), d == gen, back == files[f + '#pre']))
