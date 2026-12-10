"""Line patches for payload_src_r1.tex, round 1, pass c.

Two honesty fixes found while writing the proposal:

(c1) "dim H = 2" is misleading. The rank-4 realization is on L^2(R^2), so the
     actual one-particle space h_fl is infinite-dimensional and the formula
     Tr_{Sym^n} dGamma_F(h) = n(n+1)/2 Tr h is a FINITE-DIMENSIONAL MODEL
     computation (d = 2), not a statement about h_fl. Label it as a model.

(c2) The comparison at appH L1456 is an operator identity, not a trace identity,
     so the conclusion must be tied to what the comparison actually uses.

Matches on prefixes and asserts exactly one hit each, so it cannot silently miss.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, 'payload_src_r1.tex')
lines = io.open(p, encoding='utf-8').read().split('\n')


def find(prefix):
    hits = [i for i, ln in enumerate(lines) if ln.startswith(prefix)]
    assert len(hits) == 1, 'expected 1 hit for %r, got %d' % (prefix, len(hits))
    return hits[0]


# ---- c1: the display dimension label becomes a model dimension ----
i = find('\\dim\\mathcal H=2,')
lines[i] = 'd=2,'

# ---- c2: the prose conclusion ----
i = find('whose sum over the particle number diverges')
lines[i] = ('computed on a \(d\)-dimensional one-particle model with \(d=2\); its sum over the'
            ' particle number diverges and its one-particle term is \(\operatorname{Tr}\mathsf h\),'
            ' so the finite reading is the one-particle sector alone, which is also the sector the'
            ' comparison uses, that comparison being the one-particle operator identity.')

io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('patched payload (pass c)')