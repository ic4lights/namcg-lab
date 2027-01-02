"""Build the corpus P_0 and P_1 as differential operators on the corpus's own
quadratic witness, from the corpus's own formulas.

Operator representation: dict {multi-index tuple of length 4: coefficient,
a polynomial in y=(y0,y1,y2,y3)}.  The operator is sum_alpha c_alpha(y) partial^alpha.

Sources, all in chapters/appH-microscopic-proofs.tex, each read in full:
  L4197   "P_0=\\sum_lw_l\\,\\mathrm{ad}^2_{y^l}"
  L4199-4202  (P_1 phi)_k = sum_l w_l ([y^l,[a^l,phi_k]]_star + [a^l,[y^l,phi_k]]_star)
                            - 2i sum_l w_l [(theta_0^T F theta_0)^{lk}, phi_l]_star
  L4604-4606  [a^l,phi]_star = i theta_0^{mn}(partial_m a^l)(partial_n phi)
              [y^l,phi]_star = i theta_0^{ln} partial_n phi   (exact for deg a <= 2)
  L4523   witness a^0 = -2 y_0^2, a^l = y_l
  L4598-4600  scalar reduction with the label index frozen at a fixed value
  L4187,4191  z^{lk} = (theta_0 partial a^k)^l, sandwich (theta_0^T F theta_0)^{lk}
  L4374   a^mu = theta_0^{mu alpha} A_alpha   (so A = theta_0^{-1} a, NOT -theta_0^{-1} a)

TWO BUGS FOUND AND FIXED WHILE WRITING THIS, both of which returned a VACUOUS
answer rather than an error, which is why the controls in verify_352_r1.py exist:

  BUG 1 (silent zero).  sympy's sp.diff(c) with no variables returns 0, not c.
  The Leibniz expansion of op_compose therefore dropped the beta = 0 term and
  op_compose(ad, ad) returned {}, so P_0 came out as the ZERO operator and its
  symbol as 0.  Fixed by special-casing beta = 0 to d = c2.

  BUG 2 (sign).  A = -theta_0^{-1} a was written against appH L4374, which reads
  "a^mu = theta_0^{mu alpha} A_alpha", i.e. A = theta_0^{-1} a.  Since
  theta_0^{-1} = -theta_0 this flipped the sign of every sandwich entry:
  sand[0][1] came out 4*y0 - 1 instead of the corpus's 1 - 4*y0.
"""
import itertools as it

import sympy as sp

I = sp.I
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]
ZERO = (0, 0, 0, 0)


def std_th0():
    """appH L2318 as pinned by the accepted 350 pack: th^{01}=th^{23}=1,
    th^{10}=th^{32}=-1, all other entries 0.  Then th^2 = -1 and th^{-1} = -th."""
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


def deriv_op(n):
    """partial_n."""
    a = [0, 0, 0, 0]
    a[n] = 1
    return {tuple(a): sp.Integer(1)}


def op_add(*ops):
    out = {}
    for op in ops:
        for alpha, c in op.items():
            out[alpha] = sp.expand(out.get(alpha, 0) + c)
    return {a: c for a, c in out.items() if c != 0}


def op_scale(g, op):
    """g(y) * op, g acting by multiplication on the LEFT of the whole operator."""
    return {a: sp.expand(sp.expand(g) * c) for a, c in op.items()}


def op_compose(op1, op2):
    """op1 . op2, i.e. apply op2 first.

    (c1 partial^{a1}) (c2 partial^{a2})
      = c1 sum_{beta<=a1} C(a1,beta) (partial^beta c2) partial^{a1+a2-beta}.
    """
    out = {}
    for a1, c1 in op1.items():
        for a2, c2 in op2.items():
            for beta in it.product(*[range(a1[j] + 1) for j in range(4)]):
                # BUG 1 FIX: beta derivatives hit c2, the remaining a1-beta hit
                # partial^{a2} phi.  sp.diff(c, ) with no variables returns 0,
                # so beta = 0 must be special-cased or the leading term vanishes.
                if all(b == 0 for b in beta):
                    d = sp.expand(c2)
                else:
                    d = sp.expand(sp.diff(
                        c2, *[Y[j] for j in range(4) for _ in range(beta[j])]))
                if d == 0:
                    continue
                binom = sp.Integer(1)
                for j in range(4):
                    binom *= sp.binomial(a1[j], beta[j])
                rest = tuple(a1[j] + a2[j] - beta[j] for j in range(4))
                out[rest] = sp.expand(out.get(rest, 0) + c1 * binom * d)
    return {a: sp.expand(c) for a, c in out.items() if c != 0}


def moyal_comm_op(g, th):
    """[g, .]_star as an operator on phi, using appH L4604:
    [g,phi]_star = i theta^{mn} (partial_m g)(partial_n phi).
    Exact for deg g <= 2 (even orders cancel in a commutator, and the n>=3 terms
    of a quadratic vanish)."""
    out = {}
    for n in range(4):
        c = sp.Integer(0)
        for m in range(4):
            if th[m, n] == 0:
                continue
            c = c + th[m, n] * sp.diff(g, Y[m])
        c = sp.expand(I * c)
        if c != 0:
            out = op_add(out, op_scale(c, deriv_op(n)))
    return out


def ad_yl_op(l, th):
    """ad_{y^l} = i theta^{ln} partial_n  (appH L4606, on the whole algebra)."""
    out = {}
    for n in range(4):
        if th[l, n] == 0:
            continue
        out = op_add(out, op_scale(sp.expand(I * th[l, n]), deriv_op(n)))
    return out


def build(th, w, a, kappa):
    """(P0, P1, extras) for the scalar reduction, label index frozen at kappa."""
    P0 = {}
    for l in range(4):
        P0 = op_add(P0, op_scale(sp.expand(w[l]),
                                 op_compose(ad_yl_op(l, th), ad_yl_op(l, th))))

    # BUG 2 FIX: appH L4374 reads a^mu = theta_0^{mu alpha} A_alpha, so
    # A = theta_0^{-1} a.  theta_0^{-1} = -theta_0, so a leading minus sign here
    # flips every sandwich entry.
    thinv = th.inv()
    A = [sp.expand(sum(thinv[r, m] * a[m] for m in range(4))) for r in range(4)]
    F = [[sp.expand(sp.diff(A[n], Y[m]) - sp.diff(A[m], Y[n]))
          for n in range(4)] for m in range(4)]
    FM, TH = sp.Matrix(F), sp.Matrix(th)
    sand = [[sp.expand((TH.T * FM * TH)[l, kk]) for kk in range(4)]
            for l in range(4)]

    P1 = {}
    for l in range(4):
        wl = sp.expand(w[l])
        comm_a = moyal_comm_op(a[l], th)
        comm_y = ad_yl_op(l, th)
        P1 = op_add(P1, op_scale(wl, op_add(op_compose(comm_y, comm_a),
                                            op_compose(comm_a, comm_y))))
        P1 = op_add(P1, op_scale(sp.expand(-2 * I * wl),
                                 moyal_comm_op(sand[l][kappa], th)))

    return P0, P1, dict(A=A, F=F, sand=sand, thinv=thinv)


def kn_symbol(op):
    """Kohn-Nirenberg (= "standard" = conjugation-on-1) symbol:
    sigma(y,k) = [e^{-ik.y} P e^{ik.y} 1](y) = sum_alpha c_alpha(y) prod_j (i k_j)^{alpha_j}."""
    s = sp.Integer(0)
    for alpha, c in op.items():
        term = sp.expand(c)
        for j in range(4):
            term = term * (I * K[j]) ** alpha[j]
        s = sp.expand(s + term)
    return s


def apply_op(op, f):
    """Apply the differential operator sum_alpha c_alpha(y) partial^alpha to f."""
    s = sp.Integer(0)
    for alpha, c in op.items():
        d = f
        for j in range(4):
            for _ in range(alpha[j]):
                d = sp.diff(d, Y[j])
        s = sp.expand(s + sp.expand(c) * d)
    return s


def total_deg_y(f):
    """total degree in (y0,y1,y2,y3); -1 for the zero polynomial."""
    if f == 0:
        return -1
    return int(sp.Poly(sp.expand(f), *Y).total_degree())


def deg_y(f, j):
    if f == 0:
        return -1
    return int(sp.degree(sp.Poly(sp.expand(f), Y[j]), Y[j]))


def deg_k(f):
    if f == 0:
        return -1
    return int(sp.Poly(sp.expand(f), *K).total_degree())


def y_coefficients(f):
    """Expand a polynomial f of total y-degree <= 1 as g0 + sum_j g_j y_j,
    returning (g0, [g0,g1,g2,g3]) with each g_j free of y."""
    f = sp.expand(f)
    g0 = sp.expand(f.subs({y: 0 for y in Y}))
    gs = []
    for j in range(4):
        gs.append(sp.expand(sp.diff(f, Y[j])))
    resid = sp.expand(f - g0 - sum(gs[j] * Y[j] for j in range(4)))
    if resid != 0:
        raise ValueError("y-degree exceeds 1; y_coefficients is not applicable")
    return g0, gs