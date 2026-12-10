"""Line patch for payload_src_r1.tex: the Jacobi chain is 95 bytes inline
(guard max_inline = 90), so it becomes a display. Matches on a prefix and
asserts exactly one hit, so it cannot silently miss.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, 'payload_src_r1.tex')
lines = io.open(p, encoding='utf-8').read().split('\n')

PREFIX = 'By Jacobi '
hits = [i for i, ln in enumerate(lines) if ln.startswith(PREFIX)]
assert len(hits) == 1, 'expected exactly one line starting with %r, got %d' % (PREFIX, len(hits))
i = hits[0]
assert 'delta_l' in lines[i] and 'mathrm{ad}' in lines[i], 'unexpected line: ' + lines[i][:80]

NEW = [
    'By Jacobi the commutator of two derivations is',
    '\\[',
    '[\\delta_k,\\delta_l]=\\mathrm i\\,\\mathrm{ad}_{[X_k,X_l]}='
    '\\mathrm i\\,\\mathrm{ad}_{\\hat\\Theta_{kl}},',
    '\\]',
    'and \\(\\hat\\Theta_{kl}=\\ell c_{kl}{}^mX_m\\) lies in \\(L\\), so the transported '
    'commutator map is \\(\\mathrm i\\hat\\Theta_{kl}\\otimes1\\).',
]
lines[i:i + 1] = NEW
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('patched line %d -> display' % (i + 1))