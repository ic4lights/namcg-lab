# -*- coding: utf-8 -*-
"""Item 172 r2: derive payload_src_r2.tex from the pinned payload_src_r1.tex byte-wise.
Edits (review-r1 findings 1-3):
  H1  finding 1: gatekeeper's corrected snippet, verbatim (two sentences, CRLF join kept);
  H2  finding 2: "only on a line." -> "only on a null set.";
  H3  finding 3: scalar bracket term X_P -> \\Xi_P at its six sites (each site anchored and replaced exactly once).
Every replacement goes through payload_kit.replace_once (exactly-once + byte accounting). After all edits a
stale-text guard asserts that no old text survives, and its positive control (stale text re-injected) must fire.
All byte literals with backslashes are raw. Run from the repo root:
    python proposals/172-a-rank4-localized-coordinate-symbols/derive172_r2.py"""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/172-a-rank4-localized-coordinate-symbols'
SRC1_SHA1 = '7662e495ff68ce7ca4b95d1ac227296a272a451f'
src1 = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src1).hexdigest() == SRC1_SHA1 and len(src1) == 8304, 'payload_src_r1.tex drift'
assert src1.count(b'\r\n') == src1.count(b'\n') == 73 and b'\r\n\r\n\r\n' not in src1
print('payload_src_r1.tex sha1 %s %d B, CRLF=%d (CRLF, not LF): pinned OK' % (SRC1_SHA1, len(src1), src1.count(b'\r\n')))

H1_OLD = (rb'The recorded window values integrate the symbols of the unbounded operators \(X_kX_l-Y_kY_l\), \(N_k\) and \(Y_0\).'
          + b'\r\n' +
          rb'At a fixed collar width, the squared Hilbert--Schmidt norms of these operators localized by \(Q(\chi)\) are thus the profile averages of the recorded coordinate-window values up to')
H1_NEW = (rb'The recorded window values integrate the symbols of the unbounded operators \(X_0X_0-Y_0Y_0\), \(X_0X_2-Y_0Y_2\) and \(Y_0\) and of the frozen-model defects of the pairs \((0,0)\) and \((0,2)\); for \(N_k\) and the other pairs the values \(\mathcal G_P\) and \(\mathcal G^*_P\) are defined in the same way but not recorded in closed form.'
          + b'\r\n' +
          rb'At a fixed collar width, the squared Hilbert--Schmidt norms of these operators localized by \(Q(\chi)\) are thus the profile averages of the coordinate-window values up to')
H2_OLD = b'since the affine factor vanishes only on a line.'
H2_NEW = b'since the affine factor vanishes only on a null set.'
H3 = [(rb'+X_P+', rb'+\Xi_P+'),
      (rb'X_P&=', rb'\Xi_P&='),
      (rb'\(X_P=0\)', rb'\(\Xi_P=0\)'),
      (rb'-X_P\Bigr|', rb'-\Xi_P\Bigr|'),
      (rb'-X_P}{', rb'-\Xi_P}{'),
      (rb'\(|X_P|', rb'\(|\Xi_P|')]
assert src1.count(b'X_P') == len(H3) == 6, 'X_P site count changed'

out = src1
out = pk.replace_once(out, H1_OLD, H1_NEW); print('H1 applied exactly once (+%d B)' % (len(H1_NEW) - len(H1_OLD)))
out = pk.replace_once(out, H2_OLD, H2_NEW); print('H2 applied exactly once (+%d B)' % (len(H2_NEW) - len(H2_OLD)))
for o, n in H3:
    out = pk.replace_once(out, o, n)
print('H3 applied: 6 sites, each exactly once (+%d B)' % (6 * 3))


def stale(buf):
    hits = []
    if re.search(rb'(?<!\\Xi_P)(?<![A-Za-z\\])X_P', buf): hits.append('X_P')
    if b'vanishes only on a line' in buf: hits.append('on-a-line')
    if rb'\(X_kX_l-Y_kY_l\), \(N_k\) and \(Y_0\)' in buf: hits.append('old-operator-list')
    if b'averages of the recorded coordinate-window values' in buf: hits.append('old-recorded-averages')
    return hits


assert stale(src1) == ['X_P', 'on-a-line', 'old-operator-list', 'old-recorded-averages'], stale(src1)
print('stale guard on r1 source fires on all four: %s' % stale(src1))
assert stale(out) == [], stale(out)
print('stale guard on r2 source: CLEAN')
for name, inj in (('X_P', rb' \(X_P\) '), ('on-a-line', b' vanishes only on a line '),
                  ('old-operator-list', rb' \(X_kX_l-Y_kY_l\), \(N_k\) and \(Y_0\) '),
                  ('old-recorded-averages', b' averages of the recorded coordinate-window values ')):
    assert name in stale(pk._inject(out, inj)), name
    print('CTRL-FIRED stale:%s' % name)
assert out.count(rb'\Xi_P') == 6 and out.count(b'X_P') == 0

rx = rb'\\[A-Za-z]+'
c1, c2 = set(re.findall(rx, src1)), set(re.findall(rx, out))
assert c1 <= c2 and c2 - c1 == {rb'\Xi'}, (c1 - c2, c2 - c1)
print('command names: r1 subset of r2; new names: %s' % sorted(x.decode() for x in c2 - c1))
b1, b2 = src1.count(b'\\'), out.count(b'\\')
dH1 = H1_NEW.count(b'\\') - H1_OLD.count(b'\\')
print('backslashes: r1 %d, r2 %d, delta %+d = H1 %+d + H2 %+d + H3 %+d' % (b1, b2, b2 - b1, dH1, 0, 6))
assert b2 - b1 == dH1 + 6
assert out.count(b'\r\n') == out.count(b'\n') == 73 and b'\r' not in out.replace(b'\r\n', b'')
open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(out)
print('wrote payload_src_r2.tex sha1 %s %d B CRLF=%d (delta %+d B)' % (hashlib.sha1(out).hexdigest(), len(out),
      out.count(b'\r\n'), len(out) - len(src1)))
