"""Independent POST for proposal 278 r2 (no payload_kit, no generator import). Run from the repository root:
    python proposals/278-b-dirac-lemmas-L-U/independent_post_r2.py
"""
import hashlib
D = 'proposals/278-b-dirac-lemmas-L-U/'
pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
assert hashlib.sha1(pre).hexdigest() == 'c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5' and len(pre) == 1567674
rev = open(D + 'review-r1.md', 'rb').read()
t = rev[rev.index(b'## Corrected snippet'):]
blocks = t.split(b'```\n')[1::2]
f0 = blocks[0].rsplit(b'\n', 1)[0] if blocks[0].endswith(b'\n') else blocks[0]
f1 = blocks[1].rsplit(b'\n', 1)[0] if blocks[1].endswith(b'\n') else blocks[1]
old1 = (b'phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, '
        b'are only\r\nsketched here.')
old2 = (b'constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the '
        b'Duhamel expansion are sketched, not written out.')
new1, new2 = f0.replace(b'\n', b'\r\n'), f1.replace(b'\n', b'\r\n')
anchor = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
src = open(D + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src
payload = src.replace(b'\n', b'\r\n') + b'\r\n'
assert payload == open(D + 'payload_r2_crlf.tex', 'rb').read()
for x in (old1, old2, anchor):
    assert pre.count(x) == 1
a, b, c = pre.index(old1), pre.index(old2), pre.index(anchor)
assert a < b < c
post = (pre[:a] + new1 + pre[a + len(old1):b] + new2 + pre[b + len(old2):c] + payload + pre[c:])
assert len(post) == len(pre) - len(old1) + len(new1) - len(old2) + len(new2) + len(payload)
assert post == open(D + 'appH-spliced-r2.tex', 'rb').read()
print('new1 %d B, new2 %d B, payload %d B' % (len(new1), len(new2), len(payload)))
print('INDEPENDENT POST', hashlib.sha1(post).hexdigest(), len(post), '== appH-spliced-r2.tex')
