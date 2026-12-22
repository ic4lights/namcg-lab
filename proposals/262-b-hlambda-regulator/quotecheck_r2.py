"""Item 262 r2 quote-check: every review-r1 corrected snippet (a)-(d) appears verbatim (whitespace-flattened)
exactly once in payload_r2_crlf.tex, the replaced r1 wordings appear zero times, and an independent splice
reproduces the generator's INS/POST. Run from the repository root."""
import hashlib, re
D = 'proposals/262-b-hlambda-regulator/'
rev = open(D + 'review-r1.md', encoding='utf-8').read()
pay = open(D + 'payload_r2_crlf.tex', 'rb').read().decode()
flat = lambda t: ' '.join(t.split())
fp = flat(pay)
blocks = re.findall(r'```latex\n(.*?)```', rev[rev.index('## Corrected snippet'):], re.S)
assert len(blocks) == 4, len(blocks)
inline = re.findall(r'with "(therefore requires a choice of the order[^"]*)"', rev)
assert len(inline) == 1
for i, b in enumerate(blocks + inline):
    b = flat(b).replace('\\kappa', '\\kappa_I') if '\\kappa' in b else flat(b)
    n = fp.count(b)
    print('snippet %d count %d %s' % (i, n, 'OK' if n == 1 else 'FAIL'))
    assert n == 1
old = ['Each of the three entropies in it obeys the fixed-algebra first law of this section, so',
       'a function of \\(s/\\delta^2\\), the relative trace of the cover of a plane branched at two points,',
       'no spectral projection of the Laplacian of \\(G\\) with a finite cutoff commutes with \\(1_D(J)\\) for bounded \\(D\\) with interior points',
       'therefore depends on the order in which cutoff and cut are composed',
       'An infrared mass \\(\\mu\\), as in the upper limit']
for o in old:
    n = fp.count(o)
    print('withdrawn r1 wording count %d %s' % (n, 'OK' if n == 0 else 'FAIL')); assert n == 0
# teeth: the same counter on the r1 payload must find the withdrawn wordings
r1 = flat(open(D + 'payload_r1_crlf.tex', 'rb').read().decode())
assert all(r1.count(o) == 1 for o in old); print('teeth: all 5 withdrawn wordings found once in r1 payload')
assert sum(r1.count(flat(b)) for b in blocks) == 0; print('teeth: no r2 snippet block present in r1 payload')
pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
raw = open(D + 'payload_r2_crlf.tex', 'rb').read()
A = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
assert pre.count(A) == 1
k = pre.index(A); post = pre[:k] + raw + pre[k:]
s = lambda x: hashlib.sha1(x).hexdigest()
print('PRE  %s %d' % (s(pre), len(pre)))
print('INS  %s %d CRLF=%d bareLF=%d nonascii=%d' % (s(raw), len(raw), raw.count(b'\r\n'),
      raw.count(b'\n') - raw.count(b'\r\n'), sum(c > 127 for c in raw)))
print('POST %s %d (independent)' % (s(post), len(post)))
assert post == open(D + 'appH-spliced-r2.tex', 'rb').read(); print('equal to appH-spliced-r2.tex')
bib = open('bib/namcg.bib', 'rb').read() + b'\r\n' + open(D + 'bib-insert-r1-crlf.bib', 'rb').read()
print('BIB POST %s %d (independent)' % (s(bib), len(bib)))
assert bib == open(D + 'namcg-spliced-r2.bib', 'rb').read() == open(D + 'namcg-spliced-r1.bib', 'rb').read()
print('equal to namcg-spliced-r2.bib and namcg-spliced-r1.bib')
prop = open(D + 'proposal-r2.md', encoding='utf-8').read()
blk = re.findall(r'```latex\n(.*?)```', prop, re.S)
assert len(blk) == 1 and blk[0] == open(D + 'payload_src_r2.tex', encoding='utf-8').read()
print('proposal-r2.md latex block == payload_src_r2.tex')
