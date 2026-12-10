"""Line-range patch for payload_src_r1.tex: convert the two over-long inline
math bodies (HS trace, Fock trace) into displays, for right-margin discipline.
Run from the proposal folder. Idempotent guard: asserts the old lines first.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, 'payload_src_r1.tex')
lines = io.open(p, encoding='utf-8').read().split('\n')

assert lines[23].startswith('The Hilbert--Schmidt trace on the fluctuations factorizes'), lines[23][:60]
assert lines[24].startswith('The Fock trace is'), lines[24][:60]

new24 = [
    'The Hilbert--Schmidt trace on the fluctuations factorizes,',
    '\\[',
    '\\operatorname{Tr}_{\\mathrm{HS}}\\bigl(\\mathcal Y(A\\otimes1)\\mathcal Y^*\\bigr)'
    '=\\operatorname{Tr}(A)\\,\\dim\\mathfrak K,',
    '\\]',
    'and \\(\\dim\\mathfrak K=\\infty\\), so the trace of the transferred charge diverges.',
]
new25 = [
    'The Fock trace is',
    '\\[',
    '\\operatorname{Tr}_{\\mathrm{Sym}^n}\\mathrm d\\Gamma_{\\mathrm F}(\\mathsf h)'
    '=\\tfrac{n(n+1)}2\\operatorname{Tr}\\mathsf h,',
    '\\qquad',
    '\\dim\\mathcal H=2,',
    '\\]',
    'whose sum over the particle number diverges and whose one-particle term is'
    ' \\(\\operatorname{Tr}\\mathsf h\\); the finite reading is the one-particle sector alone.',
]

lines[24:25] = new25
lines[23:24] = new24

io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('patched payload lines 24-25 -> displays')