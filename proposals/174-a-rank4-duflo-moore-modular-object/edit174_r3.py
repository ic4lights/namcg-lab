# -*- coding: utf-8 -*-
"""Item 174 r3: one byte-wise edit of payload_src_r2.tex -> payload_src_r3.tex (review-r2 finding 1, payload L50).
Pins the r2 source, applies the gatekeeper's corrected L50 verbatim exactly once, asserts the stale r2 text is gone
and the new text present once, fires stale-text positive controls, and checks that nothing else changed (all other
lines byte-identical).  All TeX literals are raw bytes.  Writes payload_src_r3.tex and SRC_PIN_r3.txt.
Run from the repo root:
    python proposals/174-a-rank4-duflo-moore-modular-object/edit174_r3.py"""
import os, hashlib

D = 'proposals/174-a-rank4-duflo-moore-modular-object'
R2_SHA1, R2_LEN = '36949149245fc9f89d2523f567a5b08b613ac2e8', 9230

src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == R2_SHA1 and len(src) == R2_LEN, 'r2 source pin'
assert b'\r' not in src
print('payload_src_r2.tex pin OK: sha1 %s %d B' % (R2_SHA1, R2_LEN))

OLD = (rb'One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the'
       rb' Plancherel modular Hamiltonian.' + b'\n')
NEW = (rb'One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the'
       rb' Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).' + b'\n')
STALE = rb'Plancherel modular Hamiltonian.'

lines = src.split(b'\n')
assert lines[49] + b'\n' == OLD, 'L50 is not the expected r2 line'
assert src.count(OLD) == 1, 'old line occurs %d times' % src.count(OLD)
assert NEW not in src


def stale(buf):
    return STALE in buf or buf.count(NEW) != 1


out = src.replace(OLD, NEW, 1)
i = src.index(OLD)
assert out == src[:i] + NEW + src[i + len(OLD):]
assert len(out) == len(src) - len(OLD) + len(NEW)
print('EDIT L50 applied exactly once (%+d B)' % (len(NEW) - len(OLD)))
assert not stale(out)
print('stale-text check: CLEAN (r2 L50 wording gone; r3 L50 occurs once)')
assert stale(out.replace(NEW, OLD, 1)), 'stale control (restore) dead'
print('CTRL-FIRED stale-text L50 (r2 text restored)')
assert stale(out + OLD), 'stale control (append) dead'
print('CTRL-FIRED stale-text L50 (r2 text re-injected)')
assert stale(out + NEW), 'duplicate control dead'
print('CTRL-FIRED stale-text L50 (r3 text duplicated)')

ol = out.split(b'\n')
assert len(ol) == len(lines)
changed = [k + 1 for k in range(len(lines)) if lines[k] != ol[k]]
assert changed == [50], changed
print('line diff: only L50 changed (%d lines total)' % (len(lines) - 1))
assert b'\r' not in out and all(c < 128 for c in out)
assert NEW.count(b'\\') - OLD.count(b'\\') == 4
assert out.count(b'\\') == src.count(b'\\') + 4
print('backslash accounting: r2 %d + 4 = r3 %d' % (src.count(b'\\'), out.count(b'\\')))

open(os.path.join(D, 'payload_src_r3.tex'), 'wb').write(out)
pin = '%s %d\n' % (hashlib.sha1(out).hexdigest(), len(out))
open(os.path.join(D, 'SRC_PIN_r3.txt'), 'w', newline='\n').write(pin)
print('wrote payload_src_r3.tex: sha1 %s' % pin.strip())
