# Item 138 r1 generator: applies the nine pinned in-line replacements to the live appH.
import hashlib, os, re, glob, random, itertools, sys
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
APPH = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
PRE_SHA, PRE_LEN = '2fcc0e50d4847178702b05d6a21c4bfc21089a9b', 922635
sha = lambda b: hashlib.sha1(b).hexdigest()
pre = open(APPH, 'rb').read()
print('PRE', sha(pre), len(pre)); assert sha(pre) == PRE_SHA and len(pre) == PRE_LEN
pins = []
for k in range(1, 10):
    o = open(os.path.join(D, f's{k}-old.txt'), 'rb').read()
    n = open(os.path.join(D, f's{k}-new.txt'), 'rb').read()
    pins.append((o, n))
    print(f's{k} old {sha(o)} {len(o)} B | new {sha(n)} {len(n)} B | delta {len(n)-len(o)}')
# hygiene guard with injected positive controls
WS = re.compile(rb'[ \t]\r?\n'); WS_EOF = re.compile(rb'[ \t]$')
def ws_bad(b): return bool(WS.search(b)) or bool(WS_EOF.search(b))
assert ws_bad(b'x \r\n') and ws_bad(b'x\t\n') and ws_bad(b'x ') and not ws_bad(b'x\r\ny'), 'guard self-test failed'
def nonascii(b): return any(c > 127 for c in b)
assert nonascii('—'.encode()) and not nonascii(b'abc'), 'ascii guard self-test failed'
def ctrl(b): return any((c < 32 and c not in (10, 13)) or c == 127 for c in b)
assert ctrl(b'a\x07') and not ctrl(b'a\r\n'), 'ctrl guard self-test failed'
for k, (o, n) in enumerate(pins, 1):
    for b in (o, n):
        assert not ws_bad(b) and not nonascii(b) and not ctrl(b) and b'\n' not in b and b'\r' not in b, k
# counts: exactly one in appH, exactly one in all chapters
chap = {p: open(p, 'rb').read() for p in glob.glob(os.path.join(ROOT, 'chapters', '**', '*.tex'), recursive=True)}
print('chapters files', len(chap))
spans = []
for k, (o, n) in enumerate(pins, 1):
    c = pre.count(o); call = sum(v.count(o) for v in chap.values()); cn = pre.count(n)
    print(f's{k} OLD count appH {c} chapters {call} | NEW count in PRE {cn}')
    assert c == 1 and call == 1 and cn == 0
    i = pre.index(o); spans.append((i, i + len(o), k))
    ln = pre[:i].count(bytes([10])) + 1
    print(f's{k} at PRE line {ln}')
spans.sort()
for (a, b, k), (c, d, j) in zip(spans, spans[1:]):
    assert b < c, ('overlap', k, j)
# cross non-interference: no OLD occurs in any NEW, no NEW of one pin contains another OLD
for j, (oj, nj) in enumerate(pins, 1):
    for k, (ok, nk) in enumerate(pins, 1):
        assert nj.count(ok) == 0, (j, k)
# sequential application in stated order s1..s9
cur = pre
for k, (o, n) in enumerate(pins, 1):
    assert cur.count(o) == 1
    cur = cur.replace(o, n, 1)
    print(f'after s{k}: {sha(cur)} {len(cur)} B')
post = cur
# direct span splice (order-free construction)
out, last = [], 0
for a, b, k in spans:
    out += [pre[last:a], pins[k-1][1]]; last = b
out.append(pre[last:]); direct = b''.join(out)
assert direct == post
# reverse order and 200 random permutations
perms = [list(range(9))[::-1]] + [random.Random(s).sample(range(9), 9) for s in range(200)]
for p in perms:
    cur = pre
    for k in p:
        o, n = pins[k]; assert cur.count(o) == 1; cur = cur.replace(o, n, 1)
    assert cur == post
print('commutation: reverse + 200 random orders + direct splice identical')
# post checks
assert len(post) - len(pre) == sum(len(n) - len(o) for o, n in pins)
for k, (o, n) in enumerate(pins, 1):
    assert post.count(o) == 0 and post.count(n) == 1, k
assert post.count(b'\n') == pre.count(b'\n') and post.count(b'\r\n') == pre.count(b'\r\n')
assert post.replace(b'\r\n', b'').count(b'\n') == 0
assert not WS.search(post), 'trailing whitespace in POST'
pl, ql = pre.split(b'\r\n'), post.split(b'\r\n')
changed = [i+1 for i, (x, y) in enumerate(zip(pl, ql)) if x != y]
print('changed lines', changed)
for i in changed:
    assert not nonascii(ql[i-1]) and not ctrl(ql[i-1])
print('nonascii bytes PRE', sum(c > 127 for c in pre), 'POST', sum(c > 127 for c in post))
# status/closer invariance: count of status keywords unchanged
for kw in [b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'remains OPEN', b'remain open', b'remains open', b'CLOSED CONDITIONALLY', b'\\label{', b'\\ref{', b'\\cite{']:
    a, b = pre.count(kw), post.count(kw)
    print(f'count {kw.decode()!r}: PRE {a} POST {b}')
    if kw != b'\\ref{': assert a == b
assert post.count(b'\\ref{') == pre.count(b'\\ref{') + 1
assert b'\\label{sec:status-D}' in post and b'\\label{sec:status-F}' in post
outp = os.path.join(D, 'appH-spliced-138-r1.tex')
open(outp, 'wb').write(post)
print('POST', sha(post), len(post), 'lines', post.count(b'\n'))
print('ALL GENERATOR CHECKS PASS')
