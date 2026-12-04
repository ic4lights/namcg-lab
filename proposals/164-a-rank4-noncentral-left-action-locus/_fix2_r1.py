# _fix2_r1.py -- shorten the two over-length inline-math bodies in
# payload_src_r1.tex (61 B and 54 B -> <=53 B), keeping semantics and the
# '\mathcal A' token count at 2. One-shot; asserts each target occurs once.
p = 'proposals/164-a-rank4-noncentral-left-action-locus/payload_src_r1.tex'
B = chr(92).encode()  # single backslash byte
raw = open(p, 'rb').read()
old1 = (B + b'(\\Theta(v)^{' + B + b'mathsf T}' + B + b'Theta(v)=' + B + b'ell^2(v_2^2+v_3^2)'
        + B + b',' + B + b'mathbb 1' + B + b')')
new1 = (B + b'(\\Theta(v)^{' + B + b'mathsf T}' + B + b'Theta(v)=' + B + b'ell^2(v_2^2+v_3^2)'
        + B + b') times the unit matrix')
old2 = (b'equals ' + B + b'((2' + B + b'pi)^{-2}' + B + b'int_' + B + b'Omega|' + B + b'phi|^2'
        + B + b'mathcal A' + B + b',' + B + b'mathrm d^4x' + B + b')')
new2 = (b'is the integral of ' + B + b'((2' + B + b'pi)^{-2}|' + B + b'phi|^2'
        + B + b'mathcal A' + B + b') against ' + B + b'(' + B + b'mathrm d^4x' + B + b'),')
assert raw.count(old1) == 1, 'old1 count %d' % raw.count(old1)
assert raw.count(old2) == 1, 'old2 count %d' % raw.count(old2)
raw = raw.replace(old1, new1).replace(old2, new2)
open(p, 'wb').write(raw)
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

lines = [ln for ln in raw.split(b'\n') if ln and not ln.startswith(b'@@')]
pl = pk.CRLF.join(lines) + pk.CRLF + pk.CRLF
bl = re.findall(rb'\\\((.*?)\\\)', pl, re.S)
print('bodies=%d max=%d over53=%d mathcalA=%d inlbal=%d'
      % (len(bl), max(len(m) for m in bl), sum(1 for m in bl if len(m) > 53),
         len(re.findall(re.escape(B + b'mathcal A') + rb'(?![A-Za-z])', pl)),
         pl.count(B + b'(') - pl.count(B + b')')))
print('FIX2PASS')
