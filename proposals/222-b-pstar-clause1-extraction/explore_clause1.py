"""Item 222 exploration: the clause-(1) forcing structure at SYMBOLIC theta.

Builds the 64 P_*-coupling residuals (Method B, general-function profiles, symbolic t1,t2),
extracts the (x1,x2)-monomial coefficients, and searches each of the four reduced conditions
for coefficients proportional to it:
  STRICT:  c = lambda(theta) * R   (lambda a rational function of theta only)
  WEAK:    c = p(S,x3,x4) * lambda(theta) * R   (common p factor allowed)

EXPLORATION script (not the final verification pack). Exact sympy arithmetic.
Run from the repository root:
    python proposals/222-b-pstar-clause1-extraction/explore_clause1.py
"""
import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
t1, t2 = sp.symbols('t1 t2', nonzero=True)
P4 = [1, -1, 1, 1]
L4 = [-1, 1, 1, 1]


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


AgF = sp.Function('A')(S, x3, x4)
CF = sp.Function('C')(S, x3, x4)
B3F = sp.Function('B3')(S, x3, x4)
B4F = sp.Function('B4')(S, x3, x4)
varpiG = [-AgF * x2 + CF * x1, AgF * x1 + CF * x2, B3F, B4F]

Thb = blockTh(t1, t2)
dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpiG[j], i) - Dx(varpiG[i], j)))
Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
N = [[[sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
       for m in range(4)] for n in range(4)] for c in range(4)]

coup = []
for c in range(4):
    for n in range(4):
        for m in range(4):
            coup.append(((c, n, m), sp.expand(N[c][n][m]
                         - sp.Integer(P4[c] * L4[n] * L4[m]) * N[c][n][m].subs(x2, -x2))))

coeffs = []
for (c, n, m), e in coup:
    for mono, cf in sp.Poly(e, x1, x2).terms():
        coeffs.append(((c, n, m), mono, sp.expand(cf)))

print('number of coupling residuals:', len(coup))
print('number of (x1,x2)-monomial coefficients:', len(coeffs))

all_atoms = set()
for _, _, cf in coeffs:
    all_atoms |= cf.atoms(sp.Derivative)
print('jet atoms appearing in coefficients (count):', len(all_atoms))

R = {
    'd3A': sp.diff(AgF, x3),
    'd4A': sp.diff(AgF, x4),
    'C3': 2 * sp.diff(B3F, S) - sp.diff(CF, x3),
    'C4': 2 * sp.diff(B4F, S) - sp.diff(CF, x4),
}


def atom_content(expr):
    """Jet-atom content of a LINEAR expression: {atom: coeff in Q(t1,t2,S,x3,x4)}."""
    out = {}
    e = sp.expand(expr)
    for a in e.atoms(sp.Derivative):
        cf = sp.expand(e.coeff(a, 1))
        if cf != 0:
            out[a] = cf
    return out


def theta_only(expr):
    return expr != 0 and expr.free_symbols <= {t1, t2}


for rname, rtarget in R.items():
    rcontent = atom_content(rtarget)
    print('\n=== reduced condition %s = %s ===' % (rname, rtarget))
    strict, weak = [], []
    for idx, mono, cf in coeffs:
        cc = atom_content(cf)
        if set(cc.keys()) != set(rcontent.keys()):
            continue
        # STRICT: all atom-coefficients equal lambda * rcontent[a], lambda theta-only
        lams = [sp.simplify(cc[a] / rcontent[a]) for a in rcontent if rcontent[a] != 0]
        if len(set(lams)) == 1 and theta_only(lams[0]):
            strict.append((idx, mono, lams[0]))
            continue
        # WEAK: cc[a] = p(S,x3,x4)*rcontent[a]*lambda(theta); recover p by dividing by rcontent
        ps = [sp.simplify(cc[a] / rcontent[a]) for a in rcontent if rcontent[a] != 0]
        if len(set(ps)) == 1:
            p = ps[0]
            # p must be a nonzero rational function of (S,x3,x4) only (theta-free after removing lambda)
            if p.free_symbols <= {S, x3, x4}:
                weak.append((idx, mono, p))
    print('  STRICT proportional coefficients:', len(strict))
    for idx, mono, lam in strict[:30]:
        print('    resid %s  mono %s  lambda = %s' % (idx, mono, sp.factor(lam)))
    print('  WEAK proportional coefficients (p factor, theta-free p):', len(weak))
    for idx, mono, p in weak[:30]:
        print('    resid %s  mono %s  p = %s' % (idx, mono, sp.factor(p)))