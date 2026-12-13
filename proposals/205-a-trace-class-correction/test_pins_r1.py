#!/usr/bin/env python3
"""Item 205 r1: independent pin test (calls no payload_kit function). Run from repo root:
    python -B proposals/205-a-trace-class-correction/test_pins_r1.py
Recomputes POST from PRE by plain bytes.replace on the three pairs imported from make205_r1 (strings only),
pins PRE/POST sha1 and sizes, byte accounting, unchanged prefix/suffix, CRLF, and fires positive controls."""
import hashlib, os, sys
sys.path.insert(0, 'proposals/205-a-trace-class-correction')
import make205_r1 as m

H = lambda b: hashlib.sha1(b).hexdigest()
PRE = ('a109bed8cfac5b23981a67d14e9fbca768553c78', 1223839)
POST = ('4d65cdfa1000ea3c888b2863c7e5e9cd53739d12', 1224169)
R = []
def ok(name, c, info=''):
    R.append(bool(c)); print('%s %s %s' % ('PASS' if c else 'FAIL', name, info))

pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
ok('PRE-pin', (H(pre), len(pre)) == PRE, '%s %d' % (H(pre), len(pre)))
post = pre
for o, n, _ in m.PAIRS:
    ok('old-once', post.count(o) == 1); post = post.replace(o, n)
spl = open('proposals/205-a-trace-class-correction/appH-spliced-r1.tex', 'rb').read()
ok('POST-pin', (H(post), len(post)) == POST, '%s %d' % (H(post), len(post)))
ok('spliced-file==recomputed', spl == post)
rem = sum(len(o) for o, _, _ in m.PAIRS); ins = sum(len(n) for _, n, _ in m.PAIRS)
ok('byte-accounting', len(post) - len(pre) == ins - rem == 330, 'removed %d, inserted %d, net %+d' % (rem, ins, ins - rem))
a = pre.index(m.OLD1); z = pre.index(m.OLD3) + len(m.OLD3)
ok('prefix-identical', post[:a] == pre[:a], 'first %d B' % a)
ok('suffix-identical', post[len(post) - (len(pre) - z):] == pre[z:], 'last %d B' % (len(pre) - z))
mid_pre, mid_post = pre[a:z], post[a:len(post) - (len(pre) - z)]
ok('middle-only-pairs', mid_pre.replace(m.OLD1, m.NEW1).replace(m.OLD2, m.NEW2).replace(m.OLD3, m.NEW3) == mid_post,
   'changed window %d B -> %d B' % (len(mid_pre), len(mid_post)))
ok('CRLF', post.count(b'\r\n') == pre.count(b'\r\n') == post.count(b'\n'), '%d' % post.count(b'\r\n'))
ok('old-phrase-absent', b'are trace class, because' not in post and b'are integrable functions' in post)
# positive controls: corrupted POST / PRE must fail the pins
bad = post[:a] + bytes([post[a] ^ 1]) + post[a + 1:]
ok('CTRL post-pin fires', (H(bad), len(bad)) != POST)
ok('CTRL pre-pin fires', (H(pre + b' '), len(pre) + 1) != PRE)
ok('CTRL crlf fires', (post.replace(b'\r\n', b'\n', 1)).count(b'\r\n') != pre.count(b'\r\n'))
print('test_pins_r1: %d PASS / %d FAIL -> %s' % (sum(R), len(R) - sum(R), 'PINS PASS' if all(R) else 'PINS FAIL'))
