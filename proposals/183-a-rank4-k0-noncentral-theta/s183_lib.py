r"""Shared machinery for item 183 (operators of the rank-4 point on L^2(R^2), K_0 word orderings,
independent Weyl symbols).  Imported by s183_sym.py and s183_sym2.py.

Realization (appH, rank-4 stationary point): X_0 = i l (zeta.grad + 1), X_1 = i l (zeta_2 d_1 - zeta_1 d_2),
X_2 = -l zeta_1, X_3 = -l zeta_2; [X_k, X_l] = i Theta^{kl}, Theta^{kl} = l c^{kl}_m x_m.
K_0^{word}[H] = (1/2) sum_{mu,nu} word(T_{mu nu}, X^mu, C^nu), T = Theta^{-1}, C^nu = [X^nu, H].
"""
import itertools
import sympy as sp

z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
l = sp.symbols('ell', positive=True)
I = sp.I
psi = sp.Function('psi')(z1, z2)
g = sp.Function('g')(z1, z2)
r = sp.sqrt(z1**2 + z2**2)
STATE = {'pass': 0, 'fail': 0}


def check(name, cond):
    STATE['pass' if cond else 'fail'] += 1
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)


def zero(expr):
    e = sp.expand(expr)
    if e == 0:
        return True
    return sp.simplify(sp.cancel(sp.together(e))) == 0


def X(k, lam=l):
    if k == 0:
        return lambda f: I*lam*(z1*sp.diff(f, z1) + z2*sp.diff(f, z2) + f)
    if k == 1:
        return lambda f: I*lam*(z2*sp.diff(f, z1) - z1*sp.diff(f, z2))
    if k == 2:
        return lambda f: -lam*z1*f
    return lambda f: -lam*z2*f


def mul(fn):
    return lambda f: fn*f


def comp(*ops):
    def A(f):
        for op in reversed(ops):
            f = op(f)
        return f
    return A


def add(*ops, coeffs=None):
    coeffs = coeffs or [1]*len(ops)
    return lambda f: sum(c_*op(f) for c_, op in zip(coeffs, ops))


def comm(A, B):
    return lambda f: A(B(f)) - B(A(f))


def acomm_half(A, B):
    return lambda f: sp.Rational(1, 2)*(A(B(f)) + B(A(f)))


c = {}
for (a_, b_, m_, v_) in [(0, 2, 2, 1), (0, 3, 3, 1), (1, 2, 3, 1), (1, 3, 2, -1)]:
    c[(a_, b_, m_)] = v_
    c[(b_, a_, m_)] = -v_


def theta_matrix(lam=l):
    xf = {2: -lam*z1, 3: -lam*z2}
    Th = sp.zeros(4, 4)
    for a_ in range(4):
        for b_ in range(4):
            Th[a_, b_] = lam*sum(c.get((a_, b_, m_), 0)*xf[m_] for m_ in (2, 3))
    return Th


Th = theta_matrix()
T = sp.simplify(Th.inv())
XS = [-l*(z1*p1 + z2*p2), l*(z1*p2 - z2*p1), -l*z1, -l*z2]
WORDS = [''.join(w) for w in itertools.permutations('TXC')]
REV = {w: w[::-1] for w in WORDS}
ARG = I*(p1*z1 + p2*z2)


def left_symbol(A):
    e = sp.exp(ARG)
    return sp.expand(sp.powsimp(sp.expand(A(e)*sp.exp(-ARG))))


def weyl_symbol(A, order=10):
    sL = left_symbol(A)
    out, term = 0, sL
    for n in range(order + 1):
        out += term
        term = sp.expand(sum(sp.diff(term, zz, pp) for zz, pp in ((z1, p1), (z2, p2)))*I/2/(n + 1))
        if term == 0:
            break
    return sp.expand(out)


def eps(sym):
    return sp.expand(z1*sp.diff(sym, z1) + z2*sp.diff(sym, z2))


def K0_word(H, word, Tm=None, Xf=X):
    Tm = T if Tm is None else Tm

    def A(f):
        tot = 0
        for mu in range(4):
            for nu in range(4):
                if Tm[mu, nu] == 0:
                    continue
                ops = {'T': mul(Tm[mu, nu]), 'X': Xf(mu), 'C': comm(Xf(nu), H)}
                tot += comp(*[ops[s] for s in word])(f)
        return sp.Rational(1, 2)*tot
    return A


def K0_pair(H, word):
    A, B = K0_word(H, word), K0_word(H, REV[word])
    return lambda f: (A(f) + B(f))/2


def zdeg(sym):
    s_ = sp.symbols('s_', positive=True)
    e = sp.together(sp.expand(sym.subs({z1: s_*z1, z2: s_*z2}, simultaneous=True)))
    n, d = sp.fraction(e)
    return sp.Poly(sp.expand(n), s_).degree() - sp.Poly(sp.expand(d), s_).degree()


def finish():
    print('\nSUMMARY: %d PASS, %d FAIL' % (STATE['pass'], STATE['fail']))
    print('ALL PASS' if STATE['fail'] == 0 else 'SOME FAIL')
    return 1 if STATE['fail'] else 0
