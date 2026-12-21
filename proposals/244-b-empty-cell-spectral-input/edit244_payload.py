"""One-shot editor: replace the unsupported correction-origin clause in the payload.

Run from anywhere:  python -I proposals/244-b-empty-cell-spectral-input/edit244_payload.py
Idempotent: asserts the old text is present exactly once, or that the new text already is.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, 'payload_src_r1.tex')
s = io.open(p, encoding='utf-8', newline='').read()

EDITS = [
    ("which is the Poisson-summation statement that a spacing-two lattice of Bessel orders\n"
     "reproduces the uniform density, the correction coming from the endpoint \\(\\theta=\\pi\\) of the\n"
     "Schl\\\"afli integral. Summing",
     "The identity is what the computation establishes: a spacing-two lattice of\n"
     "Bessel orders reproduces the uniform density, one half per offset pair. The mechanism\n"
     "is Poisson summation, the correction being attributed to the endpoint \\(\\theta=\\pi\\) of\n"
     "the Schl\\\"afli integral, but the coefficient of that correction is not determined here.\n"
     "Summing"),
    ("exponentially small and the per-ray heat-trace constant converges: the linear coefficient\n"
     "\\(\\lim_{x\\to\\infty}\\bigl[D(x)-n\\bigr]\\) vanishes on the whole family, including the\n"
     "counterexample interval in which the zero cell is empty.",
     "exponentially small, so the integral defining the per-ray heat-trace constant converges\n"
     "across the whole family, including the counterexample interval in which the zero cell is\n"
     "empty."),
]

for old, new in EDITS:
    if new in s:
        print('already applied: %r' % new[:40])
        continue
    assert s.count(old) == 1, 'old clause count = %d for %r' % (s.count(old), old[:40])
    s = s.replace(old, new, 1)
    print('edited: %r' % new[:40])

io.open(p, 'w', encoding='utf-8', newline='').write(s)