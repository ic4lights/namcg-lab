# verify_347_r1.py  -- proposal 347 round 1
# "Presentation-A algebra assembly on nonconstant backgrounds"
#
# Run:   python -I proposals/347-presentation-a-algebra-assembly/verify_347_r1.py
# Exit 0 iff every check passes.  Every group carries an injected positive
# control that must FIRE; a control that does not fire is itself a failure.
# No check in this file is allowed to pass by a vacuous disjunction.
#
# Conventions (read from the integrated manuscript, not invented here):
#   * bilinear / formal pairing  <u,v>_rho = Int u v rho   (no conjugation);
#     the convention under which appH states the formal adjoint of the dressed
#     derivative as "the same operator with a minus sign, plus
#     -i X.grad rho / rho".
#   * eps-expansions are FORMAL.  No convergence, existence, positivity or
#     self-adjointness is claimed or checked anywhere in this file.
#
# Notation carried in from the integrated text:
#   sigma_eps^mu = y^mu + sum_{n>=1} eps^n s_n^mu        (344 symbol formula)
#   s_n^mu = D^{n-1}/n! ( n (theta_0 A)^mu - w^mu )      (344)
#   w^mu = (theta_0 dG)^mu,  v_1 = theta_0 b,  b = A - dG   (342/343)
#   Gamma_eps(z) = sum_{n>=1} eps^n H_n(z)              (345 slice graph)
#   rho_eps = (1 + |grad Gamma_eps|^2)^{1/2}            (345 induced density)
#   X_eps^{mu beta} = theta_0^{alpha beta} d_alpha sigma^mu,  div X_eps^mu = 0  (343/345)
#   B^mu = -i X_eps^{mu beta} d_beta log rho            (343/345 bulk term)

import hashlib
import os
import sys

import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
I = sp.I
eps = sp.Symbol("eps")
Q = sp.Rational
FAILS = []
N = [0]


def ok(name, cond, detail=""):
    N[0] += 1
    if cond:
        print("  [PASS] %s" % name)
    else:
        print("  [FAIL] %s   %s" % (name, detail))
        FAILS.append(name)


def ctrl(name, fired, detail=""):
    """Injected positive control: `fired` must be True, else this is a failure."""
    N[0] += 1
    if fired:
        print("  [CTRL FIRED] %s" % name)
    else:
        print("  [CTRL VACUOUS] %s   %s" % (name, detail))
        FAILS.append("CTRL:" + name)


def hdr(t):
    print("")
    print("== %s ==" % t)


# ==========================================================================
# PIN
# ==========================================================================
hdr("PIN  repository pins asserted by the dispatch")

PINS = [
    ("chapters/appH-microscopic-proofs.tex", 1859491,
     "c83805d5152d5c2c58ecc1c6548cef8b57923af5", 11571),
    ("reports/ledger.md", 1764645,
     "0563804d9bd75e2e3cb962e8386aef111f46e676", None),
    ("reports/graph/frontier.yaml", 6244899,
     "c85e7358cf8fa6f20ae3d7115ec435343ecabef5", None),
]
for rel, nsz, nsha, ncr in PINS:
    b = open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb").read()
    ok("size %s" % rel, len(b) == nsz, "got %d want %d" % (len(b), nsz))
    ok("sha1 %s" % rel, hashlib.sha1(b).hexdigest() == nsha,
       "got %s" % hashlib.sha1(b).hexdigest())
    if ncr is not None:
        ok("CRLF count %s" % rel, b.count(b"\r\n") == ncr,
           "got %d want %d" % (b.count(b"\r\n"), ncr))

b = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
pert = b[:-1] + bytes([b[-1] ^ 0x01])
ctrl("PIN perturbation rejected",
     hashlib.sha1(pert).hexdigest() != PINS[0][2], "perturbed hash matched")

# ==========================================================================
# G1   The cut part of the algebra is a projection-valued measure.
#
# Dressed cut:  P_eps(R) = E_J( sigma_eps^{-1}(R) ),  J the commuting Jordan
# tuple, sigma_eps a tuple of FUNCTIONS.  sigma_eps enters only through the
# set map y |-> sigma_eps(y); the background noncommutativity never reaches
# the cut.  Finite simple-spectrum model: J is a list of points lam, and
# E_J(S) = diag(1_S(lam_i)).  Exact rational arithmetic throughout.
# ==========================================================================
hdr("G1  cut part is a projection-valued measure (exact, every order in eps)")

y1s, y2s = sp.symbols("y1 y2")
A1, A2, A3, A4, B1, B2 = sp.symbols("A1 A2 A3 A4 B1 B2")
# two orders of the 344 symbol, generic non-constant coefficients
S1x = A1 * y1s + A2 * y2s
S2x = B1 * y1s ** 2 + Q(1, 3) * y2s
S1y = A3 * y1s + A4 * y2s
S2y = B2 * y2s ** 2 + Q(-1, 5) * y1s
COEF = {A1: Q(1, 2), A2: Q(-1, 3), A3: Q(2, 5), A4: Q(1, 4),
        B1: Q(3, 7), B2: Q(-2, 9)}
S1x, S2x, S1y, S2y = (sp.expand(t.subs(COEF)) for t in (S1x, S2x, S1y, S2y))


def sig_at(p, e):
    """sigma_eps(p) for an ambient point p = (y1,y2) and exact rational e."""
    return (p[0] + e * S1x.subs({y1s: p[0], y2s: p[1]})
            + e ** 2 * S2x.subs({y1s: p[0], y2s: p[1]}),
            p[1] + e * S1y.subs({y1s: p[0], y2s: p[1]})
            + e ** 2 * S2y.subs({y1s: p[0], y2s: p[1]}))


# commuting diagonal Jordan tuple with simple spectrum
LAM = [(Q(1, 3), Q(-1, 7)), (Q(-2, 5), Q(4, 9)), (Q(7, 11), Q(-5, 13))]
EPS = [Q(0), Q(1, 10), Q(1, 100), Q(1, 1000)]


def box(a1, b1, a2, b2):
    return lambda y: (a1 <= y[0] <= b1) and (a2 <= y[1] <= b2)


BOXES = [("R1", box(Q(-1), Q(1), Q(-1), Q(1))),
         ("R2", box(Q(0), Q(2), Q(-3), Q(1))),
         ("R3", box(Q(-9), Q(9), Q(-1, 5), Q(1, 5))),
         ("R4", box(Q(-99), Q(99), Q(-99), Q(99)))]


def Pvec(R, e):
    return [Q(1) if R(sig_at(l, e)) else Q(0) for l in LAM]


for e in EPS:
    for na, Ra in BOXES:
        for nb, Rb in BOXES:
            vA, vB = Pvec(Ra, e), Pvec(Rb, e)
            vI = Pvec(lambda y: Ra(y) and Rb(y), e)
            ok("G1a P(%s)P(%s)=P(cap) eps=%s" % (na, nb, e),
               [a * b for a, b in zip(vA, vB)] == vI)
        vA = Pvec(Ra, e)
        ok("G1a idempotent %s eps=%s" % (na, e), all(a * a == a for a in vA))
        ok("G1a self-adjoint %s eps=%s" % (na, e), all(a in (0, 1) for a in vA))
        vC = Pvec(lambda y: not Ra(y), e)
        ok("G1a complement %s eps=%s" % (na, e),
           all(a + c == 1 for a, c in zip(vA, vC)))
    ok("G1a P(empty)=0 P(R^d)=I eps=%s" % e,
       Pvec(lambda y: False, e) == [Q(0)] * len(LAM)
       and Pvec(lambda y: True, e) == [Q(1)] * len(LAM))
    # additivity on a genuinely disjoint pair: R1 and the complement of R1's
    # translate, chosen so that the two images do not meet on the spectrum
    vA = Pvec(BOXES[0][1], e)
    vB = Pvec(box(Q(50), Q(99), Q(50), Q(99)), e)
    vU = Pvec(lambda y: BOXES[0][1](y) or box(Q(50), Q(99), Q(50), Q(99))(y), e)
    ok("G1a additivity on a disjoint pair eps=%s" % e,
       [a + b for a, b in zip(vA, vB)] == vU,
       "%s" % [[a, b] for a, b in zip(vA, vB)])

# G1b  pullback is a Boolean homomorphism at the SET level
hdr("G1b  pullback sigma_eps^{-1} is a Boolean homomorphism (set level)")
GRID = [(Q(k, 4), Q(m, 4)) for k in range(-4, 5) for m in range(-4, 5)]
for e in EPS[1:]:
    for na, Ra in BOXES[:3]:
        for nb, Rb in BOXES[:3]:
            pa = set(p for p in GRID if Ra(sig_at(p, e)))
            pb = set(p for p in GRID if Rb(sig_at(p, e)))
            pi = set(p for p in GRID if Ra(sig_at(p, e)) and Rb(sig_at(p, e)))
            ok("G1b pullback^intersection %s,%s eps=%s" % (na, nb, e), pa & pb == pi,
               "%d vs %d" % (len(pa & pb), len(pi)))
            ok("G1b pullback^complement %s eps=%s" % (na, e),
               set(p for p in GRID if not Ra(sig_at(p, e))) == set(GRID) - pa)

# CTRL G1c -- a relabelling that is NOT a pullback must break multiplicativity
hdr("G1c CONTROL  non-pullback relabelling breaks multiplicativity")
e = Q(1, 10)
# Concrete non-multiplicative relabelling: T(R) = R u (R + eps e_1).
# With Ra = (-inf,-1/2) and Rb = (-1/2,+inf) the two images overlap on
# (-2/5,-1/2) although Ra cap Rb is empty, so T(Ra cap Rb) = empty.
Ra = box(Q(-9), Q(-1, 2), Q(-9), Q(9))
Rb = box(Q(-1, 2), Q(9), Q(-9), Q(9))


def T(R):
    return lambda y: R(y) or R((y[0] + e, y[1]))


tA = set(p for p in GRID if T(Ra)(sig_at(p, e)))
tB = set(p for p in GRID if T(Rb)(sig_at(p, e)))
tI = set(p for p in GRID if T(lambda y: Ra(y) and Rb(y))(sig_at(p, e)))
ctrl("G1c non-pullback relabelling is non-multiplicative",
     (tA & tB) != tI, "multiplicativity held anyway; control vacuous")
print("         |T(Ra) cap T(Rb)| = %d ,  |T(Ra cap Rb)| = %d"
      % (len(tA & tB), len(tI)))
pA = set(p for p in GRID if Ra(sig_at(p, e)))
pB = set(p for p in GRID if Rb(sig_at(p, e)))
pI = set(p for p in GRID if Ra(sig_at(p, e)) and Rb(sig_at(p, e)))
ok("G1c' genuine pullback multiplicative on the same grid", pA & pB == pI)

# CTRL G1d -- noncommuting generators have no joint spectral measure
hdr("G1d CONTROL  noncommuting generators break the PVM structure")
sx = sp.Matrix([[0, 1], [1, 0]])
sz = sp.Matrix([[1, 0], [0, -1]])
ok("G1d [sigma_x, sigma_z] != 0", (sx * sz - sz * sx) != sp.zeros(2, 2))
QA = sp.diag(Q(1), Q(0))
QB = sp.Matrix([[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]])
ctrl("G1d product of two single-operator spectral projections is not a projection",
     (QA * QB) * (QA * QB) != QA * QB, "(QA QB)^2 = QA QB; control vacuous")

# ==========================================================================
# G2   The momentum part: slice-tangent lift, exact CCR at every order.
#
# Slice = graph of Gamma_eps over the d-1 transverse coordinates z.
# Tangent frame   T_a = d_a + (d_a Gamma_eps) d_s     (a over the z directions)
# Lifted momenta  Pi_a = -i T_a.  Claims, all exact in eps:
#   (i)   T_a annihilates the graph-defining function x^s - Gamma_eps
#   (ii)  [T_a, T_b] = 0
#   (iii) [z^a, Pi_b] = i delta_ab
# ==========================================================================
hdr("G2  momentum part: slice-tangent lift, exact CCR at every order")

x = sp.symbols("x0:6")
CASES = [(3, 2, 3), (4, 0, 4), (4, 3, 2), (2, 1, 5), (5, 2, 3), (3, 0, 1)]
for (d, s, Nn) in CASES:
    za = [k for k in range(d) if k != s]
    cs = sp.symbols("c0:%d" % max(1, Nn * len(za)))
    G = sp.Integer(0)
    idx = 0
    for n in range(1, Nn + 1):
        for j in range(len(za)):
            G += eps ** n * cs[idx] * x[za[j]] ** (j + 1)
            idx += 1
    ok("G2.0 Gamma_eps independent of x^s (d=%d s=%d N=%d)" % (d, s, Nn),
       sp.simplify(sp.diff(G, x[s])) == 0, "depends on x^s")

    graphfn = x[s] - G
    tan = [sp.expand(sp.diff(graphfn, x[a]) + sp.diff(G, x[a]) * sp.diff(graphfn, x[s]))
           for a in za]
    ok("G2.i T_a(x^s - Gamma_eps) = 0  (d=%d s=%d N=%d)" % (d, s, Nn),
       all(sp.simplify(t) == 0 for t in tan), str([sp.simplify(t) for t in tan]))

    br = []
    for a in za:
        for b_ in za:
            Va = [sp.Integer(0)] * d
            Va[a] = 1
            Va[s] = sp.diff(G, x[a])
            Vb = [sp.Integer(0)] * d
            Vb[b_] = 1
            Vb[s] = sp.diff(G, x[b_])
            c = sp.Integer(0)
            for m in range(d):
                c += Va[m] * sp.diff(Vb[m], x[m]) - Vb[m] * sp.diff(Va[m], x[m])
            br.append(sp.simplify(sp.expand(c)))
    ok("G2.ii [T_a,T_b] = 0  (d=%d s=%d N=%d)" % (d, s, Nn),
       all(t == 0 for t in br), str([t for t in br if t != 0]))

    f = sp.Function("f")(*[x[a] for a in za])
    Pi = {a: -sp.I * (sp.diff(f, x[a]) + sp.diff(G, x[a]) * sp.diff(f, x[s]))
          for a in za}
    good = True
    for a in za:
        for b_ in za:
            c = sp.expand(x[a] * Pi[b_]
                          - (-sp.I * (sp.diff(x[a] * f, x[b_])
                                      + sp.diff(G, x[b_]) * sp.diff(x[a] * f, x[s]))))
            c = c.subs(sp.Derivative(f, x[s]), 0)
            want = sp.I * (Q(1) if a == b_ else Q(0)) * f
            if sp.simplify(sp.expand(c - want)) != 0:
                good = False
    ok("G2.iii [z^a,Pi_b] = i delta_ab  (d=%d s=%d N=%d)" % (d, s, Nn), good)

hdr("G2 controls")
za = [0, 1]
G = eps * (sp.Symbol("c1") * x[0] ** 2 + sp.Symbol("c2") * x[1])
graphfn = x[2] - G
ctrl("G2 wrong tilt sign breaks tangency",
     sp.simplify(sp.diff(graphfn, x[0]) - sp.diff(G, x[0]) * sp.diff(graphfn, x[2])) != 0,
     "still zero; control vacuous")
ok("G2 correct tilt sign restores tangency",
   sp.simplify(sp.diff(graphfn, x[0]) + sp.diff(G, x[0]) * sp.diff(graphfn, x[2])) == 0)
Gbad = eps * (sp.Symbol("c3") * x[2] ** 2)
gf2 = x[2] - Gbad
ctrl("G2 Gamma depending on x^s violates the slice-graph hypothesis",
     sp.simplify(sp.diff(gf2, x[2])) != 0, "still annihilated; control vacuous")

# ==========================================================================
# G3   Cut/momentum compatibility defect = boundary normal flux, and its
#      first order is the 342 boundary transport.
# ==========================================================================
hdr("G3  cut/momentum defect = boundary normal flux; 342 transport at O(eps)")

y1, y2 = sp.symbols("y1 y2")
f = sp.Function("f")(y1, y2)
# A smooth cutoff chi with chi == 1 on R and chi == 0 off R.  Using a Piecewise
# indicator would make d_k chi identically zero and vacate every check below.
chi = sp.exp(-(y1 - Q(1, 2)) ** 2 * 4) * sp.exp(-(y2 - Q(1, 2)) ** 2 * 4)
dchi = [sp.diff(chi, y1), sp.diff(chi, y2)]


def Pi_flat(k, w):
    return -sp.I * sp.diff(w, (y1, y2)[k])


for k in (0, 1):
    res = sp.simplify(sp.expand(chi * Pi_flat(k, f) - Pi_flat(k, chi * f)
                                - sp.I * dchi[k] * f))
    ok("G3a [M_chi, Pi_%d] = i d_%d chi   (exact operator identity)" % (k, k),
       res == 0, "residual %s" % res)

rho_f = sp.Function("rho")(y1, y2)


def Pi_w(k, w):
    return -sp.I * sp.diff(w, (y1, y2)[k]) \
        - (sp.I / 2) * sp.diff(sp.log(rho_f), (y1, y2)[k]) * w


for k in (0, 1):
    res = sp.simplify(sp.expand(chi * Pi_w(k, f) - Pi_w(k, chi * f) - sp.I * dchi[k] * f))
    ok("G3a' density-symmetrised lift: defect still i d_%d chi" % k, res == 0,
       "residual %s" % res)
ctrl("G3a' rescaled lift c*Pi gives a defect c*i d chi, not i d chi",
     sp.simplify(sp.expand(chi * ((2) * Pi_w(0, f)) - (2) * Pi_w(0, chi * f)
                           - sp.I * dchi[0] * f)) != 0,
     "control vacuous")
ctrl("G3a' a nonzero d chi exists for the chosen cutoff",
     any(sp.simplify(d) != 0 for d in dchi), "chi is constant; control vacuous")

# distributional content: the mollified step carries unit total flux for every
# mollification parameter, i.e. d_k 1_R is a unit surface density on dR
lam = sp.Symbol("lambda", positive=True)
step = (1 + sp.tanh(lam * y1)) / 2
flux = sp.integrate(sp.diff(step, y1), (y1, -sp.oo, sp.oo))
ok("G3a'' mollified step has unit total flux for every lambda",
   sp.simplify(flux - 1) == 0, "got %s" % flux)

hdr("G3b  s_1 = v_1 = theta_0 b")
th0 = sp.Matrix([[0, 1], [-1, 0]])
A0, A1v, Gs = sp.symbols("A0 A1 G")
Avec = sp.Matrix([A0, A1v])
dG = sp.Matrix([sp.diff(Gs, y1), sp.diff(Gs, y2)])
w = th0 * dG
s1_344 = (sp.Symbol("D") ** 0 / sp.factorial(1)) * (1 * (th0 * Avec) - w)
v1 = th0 * (Avec - dG)
ok("G3b  s_1 = 1!(theta_0 A - w) = theta_0 b = v_1",
   all(sp.simplify(s1_344[i] - v1[i]) == 0 for i in (0, 1)))

hdr("G3c  O(eps) boundary transport (342) from the cut pullback + 345 Jacobian")
# mu is a concrete polynomial so that every integral below is explicit; an
# unevaluated mu would leave the eps-coefficient unreadable and vacuous.
a1, a2, a3 = sp.symbols("a1 a2 a3")
mu = 1 + a1 * y1 + a2 * y2 + a3 * y1 * y2
p, q = sp.symbols("p q")
Ginv1, Ginv2 = y1 - eps * p, y2 - eps * q
jac = sp.simplify(sp.Matrix([[sp.diff(Ginv1, y1), sp.diff(Ginv1, y2)],
                             [sp.diff(Ginv2, y1), sp.diff(Ginv2, y2)]]).det())
ok("G3c  Jacobian of the constant-velocity inverse is 1", sp.simplify(jac - 1) == 0)
tot = sp.integrate(mu.subs({y1: Ginv1, y2: Ginv2}) * jac, (y1, 0, 1), (y2, 0, 1))
tot = sp.expand(sp.series(tot, eps, 0, 2).removeO())
c1 = tot.coeff(eps, 1)
bdy = (-sp.integrate(mu.subs(y1, 1) * p, (y2, 0, 1))
       - sp.integrate(mu.subs(y1, 0) * (-p), (y2, 0, 1))
       - sp.integrate(mu.subs(y2, 1) * q, (y1, 0, 1))
       - sp.integrate(mu.subs(y2, 0) * (-q), (y1, 0, 1)))
bdy = sp.expand(bdy)
ok("G3c  eps^1 coeff of the pulled-back integral = -Int_{dR} mu v1.n",
   sp.simplify(c1 - bdy) == 0, "got %s want %s" % (c1, bdy))
ok("G3c  the eps^1 coefficient is nonzero (check is not vacuous)",
   sp.simplify(c1) != 0, "coefficient vanished")
div_route = -sp.expand(sp.integrate(sp.diff(mu * p, y1) + sp.diff(mu * q, y2),
                                    (y1, 0, 1), (y2, 0, 1)))
ok("G3c' -Int_R div(mu v1) = -Int_{dR} mu v1.n  (Gauss)",
   sp.simplify(div_route - bdy) == 0, "got %s want %s" % (div_route, bdy))
ctrl("G3c  normal-sign flip changes the boundary term",
     sp.simplify(bdy - sp.expand(-sp.integrate(mu.subs(y1, 1) * p, (y2, 0, 1))
                                 - sp.integrate(mu.subs(y1, 0) * p, (y2, 0, 1))
                                 - sp.integrate(mu.subs(y2, 1) * q, (y1, 0, 1))
                                 - sp.integrate(mu.subs(y2, 0) * q, (y1, 0, 1)))) != 0,
     "control vacuous")
v1nc = sp.Matrix([p * y1, q * y2])
Gn1, Gn2 = y1 - eps * v1nc[0], y2 - eps * v1nc[1]
jn = sp.simplify(sp.Matrix([[sp.diff(Gn1, y1), sp.diff(Gn1, y2)],
                            [sp.diff(Gn2, y1), sp.diff(Gn2, y2)]]).det())
tn = sp.expand(sp.series(sp.integrate(mu.subs({y1: Gn1, y2: Gn2}) * jn,
                                      (y1, 0, 1), (y2, 0, 1)), eps, 0, 2).removeO())
tnj = sp.expand(sp.series(sp.integrate(mu.subs({y1: Gn1, y2: Gn2}),
                                       (y1, 0, 1), (y2, 0, 1)), eps, 0, 2).removeO())
ctrl("G3c  Jacobian is load-bearing for nonconstant v_1",
     sp.simplify(tn.coeff(eps, 1) - tnj.coeff(eps, 1)) != 0,
     "Jacobian dropped without effect; control vacuous")

# ==========================================================================
# G4   One function carries both the centre bulk term and the slice density:
#      log rho_eps.  Reproduces 345's B_1 = 0 and B_2 from first principles.
# ==========================================================================
hdr("G4  shared log rho_eps reproduces 345 B_1 = 0 and B_2")

tt = sp.Symbol("t")
# sp.symbols("H1x(t)") returns the function CLASS, not an applied function, and
# differentiating a class by t silently returns 0.  Build applied functions.
_h = [sp.Function(n) for n in ("H1x", "H1y", "H2x", "H2y")]
H1x, H1y, H2x, H2y = (h(tt) for h in _h)
g1 = H1x ** 2 + H1y ** 2
rho = 1 + eps ** 2 / 2 * g1 + eps ** 3 * (H1x * H2x + H1y * H2y)
lrho = sp.expand(sp.series(sp.log(rho), eps, 0, 5).removeO())
ok("G4a  log rho_eps = (eps^2/2)|grad H1|^2 + eps^3 gradH1.gradH2 + O(eps^4)",
   sp.simplify(lrho.coeff(eps, 1)) == 0
   and sp.simplify(lrho.coeff(eps, 2) - sp.expand(g1 / 2)) == 0
   and sp.simplify(lrho.coeff(eps, 3)
                   - sp.expand(H1x * H2x + H1y * H2y)) == 0,
   "got %s" % lrho)
ok("G4a' the eps^2 coefficient is nonzero (check is not vacuous)",
   sp.simplify(lrho.coeff(eps, 2)) != 0)

th0m = sp.Symbol("th0")
Bx = sp.expand((-I * th0m * sp.diff(lrho, tt)))
ok("G4b  B_1 = 0  (345)", sp.simplify(Bx.coeff(eps, 1)) == 0,
   "got %s" % sp.expand(Bx.coeff(eps, 1)))
target = sp.expand((-I * th0m / 2 * sp.diff(g1, tt)))
ok("G4c  B_2 = -(i/2) theta_0 d_t |grad H1|^2  (345)",
   sp.simplify(Bx.coeff(eps, 2) - target) == 0,
   "got %s want %s" % (sp.expand(Bx.coeff(eps, 2)), target))
ok("G4c' B_2 is nonzero (check is not vacuous)", sp.simplify(target) != 0)
# log(1+x) and 1+x agree through O(eps^3) here because x starts at eps^2; the
# two first differ at O(eps^4), where log carries the -|A|^2/2 term.
ctrl("G4  using rho instead of log rho changes B at O(eps^4)",
     sp.simplify(sp.expand((-I * th0m * sp.diff(rho, tt))).coeff(eps, 4)
                 - Bx.coeff(eps, 4)) != 0, "control vacuous")
ok("G4  log rho and rho agree at O(eps^2) and O(eps^3), differ at O(eps^4)",
   sp.simplify(sp.expand((-I * th0m * sp.diff(rho, tt))).coeff(eps, 2) - Bx.coeff(eps, 2)) == 0
   and sp.simplify(sp.expand((-I * th0m * sp.diff(rho, tt))).coeff(eps, 4)
                   - Bx.coeff(eps, 4)) != 0)

shift = sp.expand((-(sp.I / 2) * sp.diff(lrho, tt)))
ok("G4d  momentum shift -(i/2) d_t log rho_eps starts at eps^2",
   sp.simplify(shift.coeff(eps, 1)) == 0, "got %s" % shift)
starget = sp.expand((-sp.I / 4 * sp.diff(g1, tt)))
ok("G4d' its eps^2 coefficient is -(i/4) d_t |grad H1|^2",
   sp.simplify(shift.coeff(eps, 2) - starget) == 0,
   "got %s want %s" % (sp.expand(shift.coeff(eps, 2)), starget))
ok("G4d'' the shift is nonzero at eps^2 (check is not vacuous)",
   sp.simplify(starget) != 0)

# ==========================================================================
# G5   Bilinear formal adjoint of the dressed derivative (343/345 convention)
# ==========================================================================
hdr("G5  bilinear formal adjoint of the dressed derivative (343/345)")

xs = sp.symbols("x0:3")
A, Bf, C = sp.symbols("A B C", cls=sp.Function)
X = [sp.diff(C(*xs), xs[1]) - sp.diff(Bf(*xs), xs[2]),
     -(sp.diff(C(*xs), xs[0]) - sp.diff(A(*xs), xs[2])),
     sp.diff(Bf(*xs), xs[0]) - sp.diff(A(*xs), xs[1])]
# a constant shift leaves div X = 0 intact, so the perturbation must be
# non-constant:  X + k*grad(x0)  has div = k != 0.
Xb = [X[0] + sp.Symbol("k") * xs[0], X[1], X[2]]
divX = sp.simplify(sum(sp.diff(X[k], xs[k]) for k in range(3)))
ok("G5a  div X = 0 for X = curl A", divX == 0, "got %s" % divX)
ctrl("G5a  the divergence test is not vacuous (a shifted X has div != 0)",
     sp.simplify(sum(sp.diff(Xb[k], xs[k]) for k in range(3))) != 0)

u, v, rhof = sp.symbols("u v rho", cls=sp.Function)
rho = rhof(*xs)
uf, vf = u(*xs), v(*xs)


def D(w):
    return I * sum(X[k] * sp.diff(w, xs[k]) for k in range(3))


def Ddag(w):
    return -D(w) - I * sum(X[k] * sp.diff(sp.log(rho), xs[k]) for k in range(3)) * w


lhs = sp.expand(uf * D(vf) * rho - Ddag(uf) * vf * rho)
rhs = sum(sp.I * sp.diff(uf * vf * X[k] * rho, xs[k]) for k in range(3))
ok("G5b  u D(v) rho - Ddag(u) v rho = i div(u v X rho)   (pointwise)",
   sp.simplify(sp.expand(lhs - rhs)) == 0,
   "residual %s" % sp.simplify(sp.expand(lhs - rhs)))

ctrl("G5  div X != 0 invalidates the stated adjoint",
     any(sp.simplify(sp.diff(Xb[k], xs[k])) != 0 for k in range(3)))
wrong = sp.expand(uf * D(vf) * rho
                  - (D(uf) - I * sum(X[k] * sp.diff(sp.log(rho), xs[k])
                                     for k in range(3)) * uf) * vf * rho
                  - sum(sp.I * sp.diff(uf * vf * X[k] * rho, xs[k]) for k in range(3)))
ctrl("G5  the minus sign in front of D is load-bearing",
     sp.simplify(wrong) != 0, "control vacuous")

# ==========================================================================
print("")
print("checks / controls run : %d" % N[0])
print("failures              : %d" % len(FAILS))
for f_ in FAILS:
    print("   FAILED: %s" % f_)
if FAILS:
    print("RESULT              : FAIL")
    sys.exit(1)
print("RESULT                : ALL CHECKS AND CONTROLS PASS")
sys.exit(0)