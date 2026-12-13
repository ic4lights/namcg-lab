"""Item 207: exact jet arithmetic for the block class on the 165 path (Euclidean eta=delta).

Fields are polynomials in (x1..x4, t) over the field Q(F0,F1,q0,q1,b0,b3,b4,b33,b34,b44),
truncated to x-degree <= 2 and t-degree <= 1. Each x-derivative lowers the accurate
x-degree by one; every density below uses at most two nested derivatives, so its value
at the origin (a point of Sigma = {x1=x2=0}, placed there by translation) is exact.
Inverse: 1/(c+d) = sum_k (-d)^k / c^(k+1) with d nilpotent under the truncation."""
import sympy as sp
from sympy import QQ
from sympy.polys.rings import ring

PAR = sp.symbols('F0 F1 q0 q1 b0 b3 b4 b33 b34 b44')
K = QQ.frac_field(*PAR)
Rg, x1, x2, x3, x4, t = ring('x1 x2 x3 x4 t', K)
X = (x1, x2, x3, x4)
F0, F1, q0, q1, b0, b3, b4, b33, b34, b44 = [K.from_sympy(s) for s in PAR]


def trunc(p):
    return Rg({m: c for m, c in p.items() if sum(m[:4]) <= 2 and m[4] <= 1})


def mul(*ps):
    out = Rg.one
    for p in ps:
        out = trunc(out*p)
    return out


def inv(p):
    c = dict(p.items()).get((0, 0, 0, 0, 0), K.zero)
    assert c != K.zero, 'jet inverse needs a nonzero constant term'
    d = p - Rg(c)
    out, term = Rg.zero, Rg(1/c)
    for _ in range(8):
        out = out + term
        term = trunc(-term*d*Rg(1/c))
        if term == Rg.zero:
            break
    assert term == Rg.zero, 'nilpotency failed'
    return out


def D(p, i):
    return p.diff(X[i])


def path(F=None, Q=None, b=None):
    r2 = x1**2 + x2**2
    F = F if F is not None else Rg(F0) + Rg(F1)*r2
    Q = Q if Q is not None else Rg(q0) + Rg(q1)*r2
    b = b if b is not None else (Rg(b0) + Rg(b3)*x3 + Rg(b4)*x4 + Rg(b33)*x3**2/2
                                 + Rg(b34)*x3*x4 + Rg(b44)*x4**2/2)
    f = mul(F, Rg.one + t*Q)
    bb = mul(b, Rg.one - t*Q)
    return f, bb


def at(p, order):
    """value at the origin of the coefficient of t^order."""
    return dict(p.items()).get((0, 0, 0, 0, order), K.zero)
