#!/usr/bin/env python3
"""One-shot pin filler for make_payload_r1.py (proposal-folder-internal).
Recomputes the source pins from the generator's own PAYLOAD and rewrites only the
pin lines (SRC_SHA/SRC_SIZE/BS_TOTAL/TOKEN_PINS block) by slice surgery. Verifies
byte-exact backslash survival of PAYLOAD before patching. Abort = no write."""
import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, 'make_payload_r1.py')

src_code = open(GEN, 'r', encoding='ascii', newline='').read()
mgen = re.search(r'PAYLOAD = r"""(.*?)"""\n', src_code, re.S)
assert mgen, 'PAYLOAD block not found'
pay = mgen.group(1)
assert pay.startswith('\\paragraph{Fibre Weyl thresholds'), 'payload head lost'
assert 'do not close Problem~A.' in pay
assert pay.rstrip().endswith('do not close Problem~A.')
assert '\\lambda' in pay and '\\operatorname{Re}\\nu_c' in pay and '\\Gamma\\bigl' in pay
bs_total = pay.count('\\')
assert bs_total > 200, 'backslash total implausible: %d' % bs_total

s_b = pay.replace('\r\n', '\n').encode('ascii')
assert b'\r' not in s_b
sha = hashlib.sha1(s_b).hexdigest()
toks = [b'\\mu', b'\\tau', b'\\lambda', b'\\sigma', b'\\nu', b'\\psi',
        b'\\Gamma', b'\\kappa', b'\\dagger', b'\\infty', b'\\tfrac',
        b'\\operatorname', b'\\widetilde', b'\\mathrm', b'\\pm', b'\\neq']
counts = {t: len(re.findall(re.escape(t) + rb'(?![A-Za-z])', s_b)) for t in toks}

block = ('SRC_SHA = %r\n'
         'SRC_SIZE = %d\n'
         'BS_TOTAL = %d\n'
         'INS_SHA = %r\n'
         'INS_SIZE = 0\n'
         'POST_SHA = %r\n'
         'POST_SIZE = 0\n'
         'TOKEN_PINS = {\n' % (sha, len(s_b), bs_total, '0', '0')
         + ''.join('    %r: %d,\n' % (t, counts[t]) for t in toks) + '}\n')
i0 = src_code.index("SRC_SHA = '0'\n")
i1 = src_code.index('TOKEN_PINS = {}\n') + len('TOKEN_PINS = {}\n')
new = src_code[:i0] + block + src_code[i1:]
assert new != src_code
assert new.count('SRC_SHA = %r' % sha) == 1
open(GEN, 'w', encoding='ascii', newline='').write(new)
print('PATCHED GEN sha1 %s ; SRC %s %d B ; BS %d'
      % (hashlib.sha1(new.encode('ascii')).hexdigest(), sha, len(s_b), bs_total))
print('PATCH-PINS-OK')
