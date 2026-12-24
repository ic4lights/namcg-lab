"""Independent POST for proposal 278 r3 (no payload_kit, no generator import). Run from the repository root:
    python proposals/278-b-dirac-lemmas-L-U/independent_post_r3.py
Rebuilds src3 from payload_src_r2.tex + the review-r2 fences (split on ``` markers, not regex), then the splice.
"""
import hashlib
D = 'proposals/278-b-dirac-lemmas-L-U/'
pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
assert hashlib.sha1(pre).hexdigest() == 'c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5' and len(pre) == 1567674


def blocks(path):
    rev = open(D + path, 'rb').read()
    t = rev[rev.index(b'## Corrected snippet'):]
    out = []
    for b in t.split(b'```\n')[1::2]:
        out.append(b[:-1] if b.endswith(b'\n') else b)
    return out


g = blocks('review-r2.md')
old, new = g[0], g[1]
src2 = open(D + 'payload_src_r2.tex', 'rb').read()
assert src2.count(old) == 1
j = src2.index(old)
src3 = src2[:j] + new + src2[j + len(old):]
assert src3 == open(D + 'payload_src_r3.tex', 'rb').read()
assert b'The first variation at \\(\\tau=0\\)' not in src3
f = blocks('review-r1.md')
old1 = (b'phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, '
        b'are only\r\nsketched here.')
old2 = (b'constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the '
        b'Duhamel expansion are sketched, not written out.')
new1, new2 = f[0].replace(b'\n', b'\r\n'), f[1].replace(b'\n', b'\r\n')
anchor = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
payload = src3.replace(b'\n', b'\r\n') + b'\r\n'
assert payload == open(D + 'payload_r3_crlf.tex', 'rb').read()
for x in (old1, old2, anchor):
    assert pre.count(x) == 1
a, b, c = pre.index(old1), pre.index(old2), pre.index(anchor)
assert a < b < c
post = pre[:a] + new1 + pre[a + len(old1):b] + new2 + pre[b + len(old2):c] + payload + pre[c:]
assert len(post) == len(pre) - len(old1) + len(new1) - len(old2) + len(new2) + len(payload)
assert post == open(D + 'appH-spliced-r3.tex', 'rb').read()
print('src3 %d B, new1 %d B, new2 %d B, payload %d B' % (len(src3), len(new1), len(new2), len(payload)))
print('INDEPENDENT POST', hashlib.sha1(post).hexdigest(), len(post), '== appH-spliced-r3.tex')
