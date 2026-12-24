"""Exact on-shell / off-shell controls for (I1), (I2) (proposal 273).  Fraction arithmetic, generic (non-block) omega0.
On exact rational jets with J(p) = dJ(p) = 0 (onshell2.onshell(exact=True)), (I2) reduces to the relation
X = -4R + 6|V|^2 - 10 Box ln rho recorded numerically in the paragraph on Moser variables, and the second recorded
relation s|d vartheta - vartheta V|^2 = -R/2 + |V|^2 - 3/2 Box ln rho is checked in the equivalent form W2 = X/8 - Y/4
(record only).  Off shell (impose=False) the Moser relation without the d.J term must fail, (I1)/(I2) must hold."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction
from onshell2 import onshell
from scalars import invariants
for seed in (1, 2, 3, 7):
    g, _ = onshell(seed, exact=True, D=2)
    I = invariants(g)
    divJ = sum(g.J[l].d(l).c[0] for l in range(4))
    moser = I['X'] + 4 * I['R'] - 6 * I['V2'] + 10 * I['box']
    w2rel = I['W2'] - I['X'] / 8 + I['Y'] / 4
    w2man = I['W2'] - (-I['R'] / 2 + I['V2'] - Fraction(3, 2) * I['box'])
    print(f'ONSHELL seed={seed}: J={all(j == 0 for j in I["J"])} divJ={divJ} Moser={moser} W2-(X/8-Y/4)={w2rel} '
          f'W2-(-R/2+V2-3/2box)={w2man} |X|={float(abs(I["X"])):.3g} |R|={float(abs(I["R"])):.3g}')
for seed in (11, 12):
    g, _ = onshell(seed, exact=True, D=2, impose=False)
    I = invariants(g)
    divJ = sum(g.J[l].d(l).c[0] for l in range(4))
    I1 = I['box'] - I['V2'] - I['Y'] + divJ
    I2 = I['X'] + 4 * I['R'] - 6 * I['V2'] + 10 * I['box'] + 2 * divJ
    moser = I['X'] + 4 * I['R'] - 6 * I['V2'] + 10 * I['box']
    print(f'OFFSHELL seed={seed}: I1={I1} I2={I2} Moser-without-dJ nonzero={moser != 0} (value {float(moser):.4g})')
