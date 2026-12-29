"""Byte-patch gen_317r2.py for the round-2 hypothesis tightening (rewrap) and its control.

Run:  python -I proposals/317-shale-closed-form-growth-control/patch_gen_317r2.py
Idempotent: it refuses to run twice (checks for the new text first).
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_317r2.py')

HYP = r"""OLD_HYP = (b'be positive definite on\n'
           b'the support of \\(\\Xi\\). The coefficient of \\(\\epsilon^2\\) in the mean number '
           b'of the first-order\nlift equals')
NEW_HYP = (b'be positive definite,\n'
           b'so that \\(\\Delta_\\Pi^{-1/2}\\) exists, as in the identity above. The coefficient\n'
           b'of \\(\\epsilon^2\\) in the mean number of the first-order\nlift equals')"""

DIFF = r"""# the heading and the hypothesis sentence are the only sanctioned differences
r1_lines, new_lines = draft.split(b'\n'), src.split(b'\n')
assert len(new_lines) == len(r1_lines) + 1, 'line count %d -> %d' % (len(r1_lines), len(new_lines))
assert r1_lines[:3] + r1_lines[5:] == new_lines[:3] + new_lines[6:], \
    'a line beyond the heading/hypothesis sentence changed'


def wds(x):
    return re.sub(rb'\s+', b' ', x).strip()


w_old = wds(draft)
w_old = w_old.replace(b'(package 317; established identity; growth still uncontrolled).}',
                      b'(finite-size identity; growth still uncontrolled; not closure).}', 1)
w_old = w_old.replace(b'be positive definite on the support of \\(\\Xi\\).',
                      b'be positive definite, so that \\(\\Delta_\\Pi^{-1/2}\\) exists, '
                      b'as in the identity above.', 1)
assert w_old == wds(src), 'a word beyond the two sanctioned edits changed'
print('word-level invariant: nothing outside the heading and the hypothesis clause changed')
for i in range(3, 7):
    print('  r2 L%d (%3d B): %s' % (i, len(new_lines[i]), new_lines[i].decode()))
assert all(len(l) <= 100 for l in new_lines[:7]), [len(l) for l in new_lines[:7]]"""

CTRL = r"    'hypothesis-replaced': b' be positive definite on the support of \\(\\Xi\\) ',"

raw = open(P, 'rb').read()
if b'word-level invariant' in raw:
    print('already patched; nothing to do')
    raise SystemExit(0)

lines = raw.split(b'\n')
i_hyp = [i for i, l in enumerate(lines) if l.startswith(b'OLD_HYP = ')]
assert len(i_hyp) == 1, i_hyp
assert lines[i_hyp[0] + 2].strip().endswith(b"')"), lines[i_hyp[0] + 2]
lines[i_hyp[0]:i_hyp[0] + 3] = [x.encode() for x in HYP.split('\n')]

i0 = [i for i, l in enumerate(lines) if l.startswith(b'# only the heading')]
assert len(i0) == 1, i0
i1 = [i for i, l in enumerate(lines)
      if l.strip() == b"print('  r2: %s' % new_lines[i].decode())"]
assert len(i1) == 1, i1
lines[i0[0]:i1[0] + 1] = [x.encode() for x in DIFF.split('\n')]

j = [i for i, l in enumerate(lines) if l.strip().startswith(b"'hypothesis-replaced':")]
assert len(j) == 1, j
lines[j[0]] = CTRL.encode()

open(P, 'wb').write(b'\n'.join(lines))
print('patched gen_317r2.py')