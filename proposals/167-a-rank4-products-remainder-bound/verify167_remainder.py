# verify167_remainder.py -- item 167 r1: products remainder of the chart-vs-frozen
# Moyal comparison bounded by the recorded N components (A_{4,12} background).
# Exact star-algebra identities (sections A,B) and exact model-window HS integrals
# with the recorded (2pi)^-2 weight (sections C,D,E,F).
# Run:  python -I verify167_remainder.py     (hard cap 300 s via caller)
# Expected final line:  MOY167 PASS=<n> FAIL=0 TEETH_FIRED=<n>
import sys, itertools, random, time
import sympy as sp

T0 = time.time()
P = 0; F = 0; FIRED = 0
def chk(name, cond):
    global P, F
    if cond: P += 1; print("  ok   " + name)
    else:    F += 1; print("  FAIL " + name)
def tooth(name, cond):
    global FIRED, F
    if cond: FIRED += 1; print("  FIRE " + name)
    else:    F += 1;      print("  DEAD " + name)

z1, z2, p1, p2, ell = sp.symbols('zeta1 zeta2 p1 p2 ell', real=True)
Zs = [z1, z2]; Ps = [p1, p2]
I2 = sp.I

def X(i):   # chart coordinates x_i(y), appH L146-163
    if i == 0: return -ell*(z1*p1 + z2*p2)
    if i == 1: return  ell*(z1*p2 - z2*p1)
    if i == 2: return -ell*z1
    return -ell*z2

# ---------- exact monomial Moyal product, standard bivector of (zeta,p) ----------
def moyal(a, b):
    out = {}
    for aa, ca in a.items():
        for bb, cb in b.items():
            A1, B1, A2, B2 = aa; C1, D1, C2, D2 = bb
            for k1 in range(min(A1, D1) + 1):
              for l1 in range(min(B1, C1) + 1):
                for k2 in range(min(A2, D2) + 1):
                  for l2 in range(min(B2, C2) + 1):
                    n = k1 + l1 + k2 + l2
                    cf = 1
                    if n:
                        cf *= (sp.factorial(A1)/sp.factorial(A1-k1) * sp.factorial(B1)/sp.factorial(B1-l1)
                               * sp.factorial(C1)/sp.factorial(C1-l1) * sp.factorial(D1)/sp.factorial(D1-k1))
                        cf *= (sp.factorial(A2)/sp.factorial(A2-k2) * sp.factorial(B2)/sp.factorial(B2-l2)
                               * sp.factorial(C2)/sp.factorial(C2-l2) * sp.factorial(D2)/sp.factorial(D2-k2))
                        cf *= (-1)**(l1+l2) * (I2/2)**n/(sp.factorial(k1)*sp.factorial(l1)
                               * sp.factorial(k2)*sp.factorial(l2))
                    ex = (A1+C1-k1-l1, B1+D1-k1-l1, A2+C2-k2-l2, B2+D2-k2-l2)
                    out[ex] = out.get(ex, 0) + ca*cb*cf
    # expand(p)=0 iff p=0 in Q(ell,I)[v]: exact zero test, no per-coefficient simplify
    out2 = {k: sp.expand(v) for k, v in out.items()}
    return {k: v for k, v in out2.items() if v != 0}

def pol(expr):
    d = sp.Poly(sp.expand(expr), z1, z2, p1, p2)
    return {(m[0], m[2], m[1], m[3]): c for m, c in d.as_dict().items()}

def toexpr(d):
    return sp.expand(sum(c*z1**A1*z2**A2*p1**B1*p2**B2 for (A1, B1, A2, B2), c in d.items()))

def star(f, g):
    return toexpr(moyal(pol(f), pol(g)))

def pois(f, g):   # Poisson bracket in (zeta, p)
    return sp.expand(sum(sp.diff(f, Zs[i])*sp.diff(g, Ps[i]) - sp.diff(f, Ps[i])*sp.diff(g, Zs[i]) for i in range(2)))

chk("CTRL-symplectic: z1 star p1 - p1 star z1 = i", sp.simplify(star(z1,p1)-star(p1,z1)-I2) == 0)

v1, v2, w1, w2 = sp.symbols('v1 v2 w1 w2', real=True)   # v_zeta1, v_zeta2, v_p1, v_p2
def polv(expr):
    d = sp.Poly(sp.expand(expr), v1, v2, w1, w2)
    return {(m[0], m[2], m[1], m[3]): c for m, c in d.as_dict().items()}
def toexprv(d):
    return sp.expand(sum(c*v1**A1*v2**A2*w1**B1*w2**B2 for (A1, B1, A2, B2), c in d.items()))
def starv(f, g):
    return toexprv(moyal(polv(f), polv(g)))
def poisv(f, g):  # Poisson bracket in (v_zeta, v_p)
    return sp.expand(sum(sp.diff(f, a)*sp.diff(g, b) - sp.diff(f, b)*sp.diff(g, a) for a, b in ((v1, w1), (v2, w2))))

q = [-ell*(v1*w1 + v2*w2), ell*(v1*w2 - v2*w1), sp.Integer(0), sp.Integer(0)]
Sd = {0: ell**2/2, 1: -ell**2/2}   # S_kk

print("A1: v-remainder symbols q_k and their exact star algebra (recorded N components)")
chk("q_2 = q_3 = 0 (N_2 = N_3 = 0 as recorded)", q[2] == 0 and q[3] == 0)
chk("starv(q_0,q_0) = q_0^2 + S_00 exactly (no Poisson, const = S_00)",
    sp.simplify(starv(q[0], q[0]) - (q[0]**2 + Sd[0])) == 0)
chk("starv(q_1,q_1) = q_1^2 + S_11 exactly",
    sp.simplify(starv(q[1], q[1]) - (q[1]**2 + Sd[1])) == 0)
chk("starv(q_0,q_1) = q_0 q_1 exactly (Poisson {q0,q1}=0 and Pi^2 = 0)",
    sp.simplify(starv(q[0], q[1]) - q[0]*q[1]) == 0)
tooth("CTRL-A: dropping the constant term breaks the q-star algebra (q0 star q0 != q0^2)",
      sp.simplify(starv(q[0], q[0]) - q[0]**2) != 0)
chk("Lagrange identity q_0^2 + q_1^2 = ell^2 |v_zeta|^2 |v_p|^2",
    sp.simplify(q[0]**2 + q[1]**2 - ell**2*(v1**2+v2**2)*(w1**2+w2**2)) == 0)

print("A2: remainder symbol identity r_kl = aff_k star q_l + q_k star aff_l + q_k star q_l")
ag = {}
for k in range(4):
    a_ = sp.symbols('a%d' % k)
    m = sp.symbols('mv%d_1 mv%d_2 mv%d_3 mv%d_4' % (k, k, k, k))
    ag[k] = a_ + m[0]*v1 + m[1]*v2 + m[2]*w1 + m[3]*w2
closed = {}
for k in range(4):
    for l in range(4):
        r = sp.expand(starv(ag[k], q[l]) + starv(q[k], ag[l]) + starv(q[k], q[l]))
        c2 = Sd.get(k, 0) if k == l else 0
        tgt = sp.expand(ag[k]*q[l] + q[k]*ag[l] + q[k]*q[l]
                        + I2/2*(poisv(ag[k], q[l]) + poisv(q[k], ag[l])) + c2)
        closed[(k, l)] = sp.simplify(r - tgt) == 0
chk("all 16 pairs: r_kl = aff_k q_l + q_k aff_l + (i/2)({aff_k,q_l}+{q_k,aff_l}) + q_k q_l + delta_kl S_kk",
    all(closed.values()))
tooth("CTRL-B: cross-Moyal terms are live (starv(aff,q) - starv(q,aff) = i{aff,q} != 0 for aff_0,q_0)",
      sp.simplify(starv(ag[0], q[0]) - starv(q[0], ag[0]) - I2*poisv(ag[0], q[0])) == 0
      and sp.simplify(poisv(ag[0], q[0])) != 0)
chk("r_22 = 0 identically (coordinate 2 is affine: q_2 = 0 kills its diagonal remainder)",
    sp.simplify(starv(ag[2], q[2]) + starv(q[2], ag[2]) + starv(q[2], q[2])) == 0)

print("A3: consistency with the item-166 defect identity at a generic freeze point")
zs, zsf, ps, psf = sp.Rational(3, 2), sp.Rational(-2, 5), sp.Rational(7, 5), sp.Rational(-1, 3)
SHIFT = {z1: zs+v1, z2: zsf+v2, p1: ps+w1, p2: psf+w2}
ystar = {z1: zs, z2: zsf, p1: ps, p2: psf}
xst = [sp.expand(X(i).subs(ystar)) for i in range(4)]     # x_*
AFF = [sp.expand(sum(sp.diff(X(i), yv).subs(ystar)*dv
                     for yv, dv in zip((z1, z2, p1, p2), (v1, v2, w1, w2)))) for i in range(4)]
ok_dec = all(sp.simplify(X(i).subs(SHIFT) - (xst[i] + AFF[i] + q[i])) == 0 for i in range(4))
chk("exact decomposition x_k(y_*+v) = x_*_k + (Dx(y_*)v)_k + q_k, all four k (Delta x_k = x^{(2)}_k)", ok_dec)
tooth("CTRL-Z: the quadratic content q is nonzero (the decomposition is not just the affine map)",
      sp.expand(q[0]) != 0 and sp.expand(q[1]) != 0)
Ths = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        Ths[i, j] = sp.simplify(pois(X(i), X(j)).subs(ystar))   # Theta_kl(x_*)
Sex = {0: ell**2/2, 1: -ell**2/2, 2: 0, 3: 0}
ok_fz = True; ok_ch = True; ok_dr = True; ok_r = True
for (k, l) in itertools.product(range(4), repeat=2):
    ok_fz &= sp.simplify(starv(AFF[k], AFF[l]) - (AFF[k]*AFF[l] + I2/2*Ths[k, l])) == 0
    ok_ch &= sp.simplify(star(X(k), X(l)) - X(k)*X(l) - I2/2*pois(X(k), X(l))
                        - (Sex[k] if k == l else 0)) == 0    # recorded element identity in y
    lhsP = sp.expand(star(X(k), X(l)).subs(SHIFT))           # (x_k star x_l) o T = f_k star f_l
    fzP  = sp.expand((xst[k] + AFF[k])*(xst[l] + AFF[l]) + I2/2*Ths[k, l])  # a_k star_{Theta_*} a_l
    ak = xst[k] + AFF[k]; al = xst[l] + AFF[l]   # a_k = x_*k + (Dx(y_*)v)_k, constant included
    ok_dr &= sp.simplify(I2/2*(pois(X(k), X(l)).subs(SHIFT) - Ths[k, l])
                         - I2/2*(poisv(ak, q[l]) + poisv(q[k], al) + poisv(q[k], q[l]))) == 0
    rkl = sp.expand(starv(ak, q[l]) + starv(q[k], al) + starv(q[k], q[l]))
    ok_r &= sp.simplify(lhsP - fzP - rkl) == 0
chk("frozen product on the affine part: a_k star a_l = a_k a_l + (i/2)Theta_*kl, all 16 pairs "
    "(Dx pushes the (zeta,p) bivector to Theta(x_*))", ok_fz)
chk("recorded chart element identity x_k star x_l = x_k x_l + (i/2)Theta_kl(x) + S_kl verified for "
    "the Moyal product used here, all 16 pairs (validates the item-166 anchor formula)", ok_ch)
tooth("CTRL-J: the chart identity fails without the S term (S_00 = ell^2/2 is live in it)",
      sp.simplify(star(X(0), X(0)) - X(0)*X(0)) == Sex[0] and Sex[0] != 0)
chk("Theta-drift sector of the gap: (i/2)(Theta_kl(x) - Theta_kl(x_*)) o T equals "
    "(i/2)({a_k,q_l}+{q_k,a_l}+{q_k,q_l}), all 16 pairs (the drift content carried by r_kl)", ok_dr)
tooth("CTRL-K: the drift is nonzero for (0,2) (the drift sector is not vacuous)",
      sp.simplify(pois(X(0), X(2)).subs(SHIFT) - Ths[0, 2]) != 0)
chk("gap decomposition at the chart argument: (x_k star x_l) o T - a_k star_{Theta_*} a_l = "
    "a_k star q_l + q_k star a_l + q_k star q_l, all 16 pairs at generic y_*", ok_r)
rkl0z = sp.expand(starv(AFF[0], sp.Integer(0)) + starv(sp.Integer(0), AFF[0]) + starv(sp.Integer(0), sp.Integer(0)))
tooth("CTRL-C: the remainder vanishes on affine symbols (q=0) while the chart S-defect S_00 is nonzero "
      "(remainder and S-defect are different objects)",
      rkl0z == 0 and Sex[0] != 0)

print("B: exact telescoping for general symbols and hypothesis class")
U = list(sp.symbols('u0:4'))
def randpoly(deg, seed=0, n=6):
    r2 = random.Random(seed)
    s = 0
    for _ in range(n):
        expo = tuple(r2.randint(0, deg) for _ in range(4))
        cf = sp.Rational(r2.randint(-5, 5), max(1, r2.randint(1, 5)))
        if cf == 0: cf = sp.Integer(1)
        s += cf*sp.Mul(*[U[i]**expo[i] for i in range(4)])
    return sp.expand(s)
def compose(f, subs_list):
    return sp.expand(f.subs({U[i]: subs_list[i] for i in range(4)}))
CHART = [xst[i] + AFF[i] + q[i] for i in range(4)]
FROZ  = [xst[i] + AFF[i] for i in range(4)]           # affine (frozen) map a
QEX = sp.Rational(1, 7)
FROZ2 = [FROZ[i] + (QEX*(v1*w1) if i == 0 else 0) for i in range(4)]
ok_tel = True
# starv is bilinear by construction, so monomial-level checks after composition with the
# quadratic chart map test the full content; random cubic dense pairs only explode cost.
for trial in range(3):
    f = randpoly(1, seed=trial, n=4); g = randpoly(1, seed=trial+50, n=4)   # random linear forms
    fx = compose(f, CHART); gx = compose(g, CHART)
    fa = compose(f, FROZ2); ga = compose(g, FROZ2)
    Df = sp.expand(fx - fa); Dg = sp.expand(gx - ga)
    lhs = sp.expand(starv(fx, gx) - starv(fa, ga))
    rhs = sp.expand(starv(Df, gx) + starv(fa, Dg))
    ok_tel &= (lhs - rhs) == 0   # canonical expanded dict-starv forms: structural equality
fm = randpoly(2, seed=7, n=2); gm = randpoly(1, seed=8, n=3)                 # mixed quadratic-linear
fxm = compose(fm, CHART); gxm = compose(gm, CHART); fam = compose(fm, FROZ2); gam = compose(gm, FROZ2)
Dfm = sp.expand(fxm - fam); Dgm = sp.expand(gxm - gam)
ok_tel &= (sp.expand(starv(fxm, gxm) - starv(fam, gam))
           - sp.expand(starv(Dfm, gxm) + starv(fam, Dgm))) == 0
chk("exact telescoping f o x star g o x - f o M star g o M = Df star g o x + f o M star Dg "
    "(random linear pairs and one mixed quadratic/linear pair; M carries a genuine quadratic offset; "
    "star bilinearity upgrades this to all symbols)", ok_tel)
f = randpoly(2, seed=991, n=2); g = randpoly(2, seed=992, n=2)   # sparse quadratics: same hypothesis class (generic quadratic symbols, mixed monomials); dense pairs stall sympy Moyal-expand, disclosed trim
fx = compose(f, CHART); gx = compose(g, CHART); fa = compose(f, FROZ2); ga = compose(g, FROZ2)
Df = sp.expand(fx - fa)
ok_n = (sp.expand(starv(fx, gx) - starv(fa, ga)) - sp.expand(starv(Df, gx))) != 0
tooth("CTRL-T: one-sided telescoping (only Delta f) fails; both terms are needed", ok_n)
ok_dx = all(sp.expand(CHART[i] - FROZ[i] - q[i]) == 0 for i in range(4))  # whole-diff canonical form
chk("Delta x_k = x^{(2)}_k exactly as maps (chart map minus affine map = q)", ok_dx)
tooth("CTRL-T2: Delta x is NOT zero (the two maps genuinely differ; telescoping is not vacuous)",
      sp.expand(CHART[0] - FROZ[0]) != 0)

print("C: exact model-window HS integrals (frame p_*=0, zeta_*=(r_*/ell,0): x_* = (0,0,-r_*,0))")
s_, t_, r_ = sp.symbols('s t rstar', positive=True)
sZ = s_/ell; sP = t_/r_
_d2cache = {}
def d2(poly_expr, xv, yv, rad):
    pe = sp.expand(sp.sympify(poly_expr))
    key = (sp.srepr(pe), sp.srepr(sp.sympify(rad)), str(xv), str(yv))
    hit = _d2cache.get(key)
    if hit is not None:
        return hit
    R = sp.Dummy('R', positive=True); TH = sp.Dummy('TH', real=True)
    ex = sp.expand(pe.subs({xv: R*sp.cos(TH), yv: R*sp.sin(TH)})*R)
    res = sp.expand(sp.integrate(sp.integrate(ex, (TH, 0, 2*sp.pi)), (R, 0, rad)))
    _d2cache[key] = res
    return res
def ip(f, g):
    return sp.expand(d2(d2(sp.expand(f*g), v1, v2, sZ), w1, w2, sP)/(2*sp.pi)**2)
def normsq(f):
    return sp.expand(ip(sp.re(f), sp.re(f)) + ip(sp.im(f), sp.im(f)))
vol = sp.simplify(sp.pi*sZ**2 * sp.pi*sP**2)
chk("window 4-volume = pi^2 s^2 t^2/(ell^2 r_*^2) (recorded weight numerator)",
    sp.simplify(vol - sp.pi**2*s_**2*t_**2/(ell**2*r_**2)) == 0)
q0w = q[0]; q1w = q[1]
N2 = sp.simplify(d2(d2(q0w**2, v1, v2, sZ), w1, w2, sP))
chk("int q_0^2 = pi^2 s^4 t^4/(8 ell^2 r_*^4), i.e. ||N_0||^2 = s^4 t^4/(32 ell^2 r_*^4)",
    sp.simplify(N2 - sp.pi**2*s_**4*t_**4/(8*ell**2*r_**4)) == 0)
N2b = sp.simplify(d2(d2(q1w**2, v1, v2, sZ), w1, w2, sP))
chk("int q_1^2 = int q_0^2 (windowed HS of N_0 and N_1 agree)", sp.simplify(N2b - N2) == 0)
Q4 = sp.simplify(d2(d2(q0w**4, v1, v2, sZ), w1, w2, sP))
chk("int q_0^4 = pi^2 s^6 t^6/(24 ell^2 r_*^6) (exact)",
    sp.simplify(Q4 - sp.pi**2*s_**6*t_**6/(24*ell**2*r_**6)) == 0)
aff0 = -r_*w1                      # a_0 at the frame (x_*0 = 0, p_*=0)
aff1 = -r_*w2                      # a_1 at the frame
a2f  = -r_ - ell*v1                # a_2 = x_*2 + (Dx v)_2 at the frame
C0 = sp.simplify(d2(d2(aff0*q0w, v1, v2, sZ), w1, w2, sP))
C1 = sp.simplify(d2(d2(aff0*q0w**3, v1, v2, sZ), w1, w2, sP))
chk("parity orthogonality on the window: int aff_0 q_0 = 0 and int aff_0 q_0^3 = 0 (Pythagoras inputs)",
    C0 == 0 and C1 == 0)
P2 = sp.simplify(d2(d2(aff0**2*q0w**2, v1, v2, sZ), w1, w2, sP))
T00 = sp.simplify((P2*4 + Q4 + ell**2*N2 + ell**4/4*vol)/(2*sp.pi)**2)
gk = s_**2*t_**2*(6*ell**4*r_**4 + 3*ell**2*r_**2*s_**2*t_**2 + s_**2*t_**4*(4*r_**2 + s_**2))/(96*ell**2*r_**6)
chk("exact Pythagorean (0,0): ||W(r_00)||^2 = 4||W(aff_0 q_0)||^2 + ||W(q_0^2 + S_00)||^2 reproduces "
    "the review-166-r1 gatekeeper closed form exactly",
    sp.simplify(T00 - gk) == 0)
chk("numeric agreement at ell=1, r_*=2, s=2, t=3: value 657/16",
    sp.simplify(T00.subs({ell: 1, r_: 2, s_: 2, t_: 3}) - sp.Rational(657, 16)) == 0)
chk("chart-side (Q-side) (0,0) defect on the same weight: S_00-only symbol gives ell^2 s^2 t^2/(16 r_*^2) "
    "as recorded (Theta_00 = 0, so the 166 (0,0) value is the S-sector)",
    sp.simplify((ell**4/4*vol/(2*sp.pi)**2) - ell**2*s_**2*t_**2/(16*r_**2)) == 0)
tooth("CTRL-D: the Q-side S-only value and the Q_*-side full value are DIFFERENT objects (9/16 != 657/16)",
      sp.simplify((ell**4/4*vol/(2*sp.pi)**2).subs({ell: 1, r_: 2, s_: 2, t_: 3}) - sp.Rational(9, 16)) == 0
      and sp.Rational(9, 16) != sp.Rational(657, 16))
P2b = sp.simplify(d2(d2(aff1**2*q1w**2, v1, v2, sZ), w1, w2, sP))
Q4b = sp.simplify(d2(d2(q1w**4, v1, v2, sZ), w1, w2, sP))
T11 = sp.simplify((P2b*4 + Q4b - ell**2*N2b + ell**4/4*vol)/(2*sp.pi)**2)
chk("(1,1) exact value differs from (0,0) by 2 S_00 int q_1^2 (the S sign), exact",
    sp.simplify((T00 - T11) - 2*ell**2*N2/(2*sp.pi)**2) == 0)
drift02 = sp.simplify(sp.I/2*(pois(X(0), X(2)).subs(SHIFT) - Ths[0, 2]))   # (i/2)(Theta_02(x)-Theta_02(x_*)) o T
drift12 = sp.simplify(sp.I/2*(pois(X(1), X(2)).subs(SHIFT) - Ths[1, 2]))
n_dr02 = normsq(drift02); n_dr12 = normsq(drift12)
chk("(0,2) Theta-drift norm^2 = s^4 t^2/(64 r_*^2): the item-166 (0,2) recorded value is the drift content",
    sp.simplify(n_dr02 - s_**4*t_**2/(64*r_**2)) == 0)
chk("(1,2) Theta-drift norm^2 = s^4 t^2/(64 r_*^2) (same value)",
    sp.simplify(n_dr12 - s_**4*t_**2/(64*r_**2)) == 0)
chk("drift_02 = (i/2){q_0, a_2} exactly (drift equals the Poisson part of q_0 star a_2 at the frame)",
    sp.simplify(drift02 - I2/2*poisv(q0w, a2f)) == 0)
r02f = sp.expand(starv(q0w, a2f))     # r_02 = q_0 star a_2 at the frame (q_2 = 0)
parts = [-r_*q0w, -ell*q0w*v1, drift02]
chk("(0,2) full remainder r_02 = q_0 star a_2 equals the explicit three-part sum",
    sp.simplify(r02f - sum(parts)) == 0)
chk("(0,2) parts are mutually orthogonal on the window (exact Pythagoras)",
    sp.simplify(normsq(sum(parts)) - sum(normsq(p) for p in parts)) == 0
    and sp.simplify(ip(parts[0], parts[1])) == 0)
full02 = sum(normsq(p) for p in parts)
chk("(0,2) full remainder norm^2 = s^4t^2/(64 r_*^2) + s^4t^4/(32 ell^2 r_*^2) + s^6t^4/(96 ell^2 r_*^4) (exact)",
    sp.simplify(full02 - (s_**4*t_**2/(64*r_**2) + s_**4*t_**4/(32*ell**2*r_**2)
                          + s_**6*t_**4/(96*ell**2*r_**4))) == 0)

print("D: Poisson cancellation for the diagonal and the exact-gap bound in terms of ||N_0||")
r00g = sp.expand(starv(ag[0], q[0]) + starv(q[0], ag[0]) + starv(q[0], q[0]))
chk("generic affine: aff_0 star q_0 + q_0 star aff_0 = 2 aff_0 q_0 exactly (Poisson antisymmetry)",
    sp.simplify(starv(ag[0], q[0]) + starv(q[0], ag[0]) - 2*ag[0]*q[0]) == 0)
chk("r_00 symbol = 2 (aff_0) q_0 + q_0^2 + S_00 for generic affine aff_0 (the review-166-r1 excess form)",
    sp.simplify(r00g - (2*ag[0]*q[0] + q[0]**2 + ell**2/2)) == 0)
tooth("CTRL-E: Poisson terms are individually nonzero (cancellation is exact, not vacuous)",
      sp.simplify(poisv(ag[0], q[0])) != 0 and sp.simplify(poisv(q[0], ag[0])) != 0
      and sp.simplify(poisv(ag[0], q[0]) + poisv(q[0], ag[0])) == 0)
S00 = ell**2/2
Qsup = s_*t_/r_                       # sup_W |q_0| (Lagrange identity)
A0f  = t_                             # sup_W |a_0| = r_* sup|w1| = t
r00f = sp.expand(2*aff0*q0w + q0w**2 + S00)
cross = ip(2*aff0*q0w, q0w**2 + S00)
chk("frame: cross term <2 aff_0 q_0, q_0^2 + S_00> = 0 exactly (parity)", sp.simplify(cross) == 0)
exact00 = normsq(r00f)
chk("frame: exact ||r_00||^2 equals the T00 closed form (consistency of the norm machinery)",
    sp.simplify(exact00 - T00) == 0)
UB = sp.expand((4*A0f**2 + Qsup**2 + 2*S00)*ip(q0w, q0w) + S00**2*ip(1, 1))
gap  = sp.simplify(UB - exact00)
gap1 = sp.expand(4*(ip(q0w*q0w, A0f**2) - ip(aff0*aff0*q0w*q0w, 1)))   # = 4 int q0^2 (t^2 - r_*^2 w1^2)
gap2 = sp.simplify(Qsup**2*ip(q0w, q0w) - ip(q0w*q0w, q0w*q0w))
chk("frame: bound gap = gap1 + gap2 exactly, both nonnegative on the window",
    sp.simplify(gap - (gap1 + gap2)) == 0)
num = {ell: sp.Rational(2,5), r_: sp.Rational(7,2), s_: sp.Rational(5,3), t_: sp.Rational(3,2)}
chk("frame: gap1 > 0 and gap2 > 0 at random positive parameters (bound is strict, gap explicit)",
    gap1.subs(num) > 0 and gap2.subs(num) > 0)
chk("frame: UB - exact > 0 at random positive parameters (bound holds strictly)", gap.subs(num) > 0)
tooth("CTRL-F: dropping the Q^2 term breaks the bound when q_0^4 dominates (gap2 - Q^2 ||N||^2 < 0)",
      (gap2 - Qsup**2*ip(q0w, q0w)).subs(num) < 0)
tooth("CTRL-G: dropping the 4 A_0^2 term breaks the bound (affine cross sector needed)",
      (UB - 4*A0f**2*ip(q0w, q0w) - exact00).subs(num) < 0)

ipqq = ip(q0w, q0w); ip11 = ip(1, 1)   # cached symbolic window norms, substituted per point
print("E: full-range sweep at generic y_* (p_* != 0, zeta_* off-frame) against the CS/Young bound")
xst0g = sp.Rational(-1, 1)*(zs*ps + zsf*psf)*ell
aff0Y = sp.expand(xst0g - ell*(ps*v1 + psf*v2 + zs*w1 + zsf*w2))   # true affine a_0 at the A3 freeze point
chk("aff0Y is affine in v and equals a_0 = x_*0 + (Dx(y_*)v)_0 at the freeze point",
    sp.Poly(aff0Y, v1, v2, w1, w2).total_degree() == 1
    and sp.simplify(aff0Y - (X(0).subs(SHIFT) - q[0])) == 0)
m1 = abs(-ell*ps) + abs(-ell*psf); n1 = abs(-ell*zs) + abs(-ell*zsf)
def sweep(sv, tv, rv, lv):
    su = {s_: sv, t_: tv, r_: rv, ell: lv}
    ryy = sp.expand((2*aff0Y*q0w + q0w**2 + S00).subs(su))   # fully numeric coeffs
    def d2n(poly_expr, xv, yv, rad):
        R = sp.Dummy('R', positive=True); TH = sp.Dummy('TH', real=True)
        ex = sp.expand(sp.sympify(poly_expr).subs({xv: R*sp.cos(TH), yv: R*sp.sin(TH)})*R)
        return sp.expand(sp.integrate(sp.integrate(ex, (TH, 0, 2*sp.pi)), (R, 0, rad)))
    def ipn(f, g):
        return sp.expand(d2n(d2n(sp.expand(f*g), v1, v2, sv/lv), w1, w2, tv/rv)/(2*sp.pi)**2)
    def nsn(f):
        return sp.expand(ipn(sp.re(f), sp.re(f)) + ipn(sp.im(f), sp.im(f)))
    lhs = nsn(ryy)
    A0 = sp.Abs(xst0g.subs({ell: lv})) + (m1.subs({ell: lv})*sv/lv) + (n1.subs({ell: lv})*tv/rv)
    Qs = (sv*tv/rv); SS = (lv**2/2)
    rhs = sp.simplify(((2*A0 + Qs)**2*ipqq + SS**2*ip11
                       + 2*(2*A0 + Qs)*SS*sp.sqrt(ipqq*ip11))).subs(su)
    return sp.N(lhs, 25), sp.N(rhs, 25)   # both real numbers: no relational may reach the check
pts = [(sp.Rational(5,3), sp.Rational(3,2), sp.Rational(7,2), sp.Rational(2,5)),
       (sp.Rational(1,2), sp.Rational(4,3), sp.Rational(9,1), sp.Rational(1,3)),
       (sp.Rational(7,4), sp.Rational(2,1), sp.Rational(3,1), sp.Rational(3,10)),
       (sp.Rational(3,5), sp.Rational(9,4), sp.Rational(5,2), sp.Rational(1,7))]
ok_sw = True
num_sw = True
for (sv, tv, rv, lv) in pts:
    lhs_v, rhs_v = sweep(sv, tv, rv, lv)
    dlt = (rhs_v - lhs_v).evalf(25)
    num_sw &= bool(getattr(dlt, 'is_number', False))
    ok_sw &= num_sw and bool(dlt > 0)
chk("sweep: bound >= exact at 4 generic-y_* parameter sets (p_* != 0, off-frame zeta_*): "
    "||r_00||^2 <= ((2A_0 + Q_W)||N_0|| + S||I||)^2", ok_sw and num_sw)
tooth("CTRL-V: numericity guard has teeth (a symbolic lhs stays non-numeric under evalf, so the "
      "pre-fix relational could have passed vacuously; it can no longer)",
      sp.sympify(1 - sp.Symbol('xq')).evalf(25).is_number is False)
lhs0, rhs0 = sweep(*pts[0])
hp = (sp.Rational(5,3), sp.Rational(3,2), sp.Rational(7,2), sp.Integer(20))   # large-ell witness
lhs0h, _ = sweep(*hp)
noc = sp.simplify(((2*(sp.Abs(xst0g.subs({ell: hp[3]}))
                       + m1.subs({ell: hp[3]})*hp[0]/hp[3]
                       + n1.subs({ell: hp[3]})*hp[1]/hp[2])
                   + hp[0]*hp[1]/hp[2])**2 * ip(q0w, q0w))
                  .subs({s_: hp[0], t_: hp[1], r_: hp[2], ell: hp[3]}))
tooth("CTRL-H: dropping the S||I|| sectors breaks the bound at generic y_* (large ell; constant part needed)",
      float(noc - lhs0h) < 0 and float(rhs0 - lhs0) > 0)

print("F: relative error-control statement")
lin0 = ip(aff0, aff0)
Srel = sp.simplify((S00**2*ip(1, 1))/lin0)
chk("relative S-sector defect = ell^4/t^2 exactly: recovers the recorded item-166 relative defect",
    sp.simplify(Srel - ell**4/t_**2) == 0)
Nrel = sp.simplify(((4*A0f**2 + Qsup**2 + 2*S00)*ip(q0w, q0w))/lin0)
print("  N-sector relative bound closed form: " + str(Nrel))
chk("N-sector relative bound = (4t^2 + s^2t^2/r_*^2 + ell^2) s^2/(2 r_*^2) (exact, erratum-corrected) and positive",
    sp.simplify(Nrel - (4*t_**2 + s_**2*t_**2/r_**2 + ell**2)*s_**2/(2*r_**2)) == 0
    and Nrel.subs(num) > 0)
tooth("CTRL-I: N-sector relative bound is window-regime-dependent: EXCEEDS 1 outside the window regime, < 1 inside",
      (Nrel.subs({s_: 50, t_: 50, r_: 10, ell: 1}) > 1)
      and (Nrel.subs({s_: 1, t_: 1, r_: 100, ell: sp.Rational(1,10)}) < 1)
      and (Nrel.subs({s_: 2, t_: 2, r_: 10, ell: sp.Rational(3,10)}) < 1))
r01f = sp.expand(starv(aff0, q1w) + starv(q0w, aff1) + starv(q0w, q1w))
n01 = normsq(r01f)
chk("(0,1) remainder r_01 = a_0 star q_1 + q_0 star a_1 + q_0 star q_1 has a nonzero closed window norm "
    "(recorded as data, no bound asserted)", sp.expand(n01) != 0)
print("  (0,1) window norm^2: " + str(sp.simplify(n01)))
r13f = sp.expand(starv(q[1], -ell*v2))
chk("(1,3) remainder equals q_1 star a_3 with a_3 = -ell v_2 at the frame (drift-type structure, data)",
    sp.simplify(r13f - (q[1]*(-ell*v2) + I2/2*poisv(q[1], -ell*v2))) == 0)
print("MOY167 PASS=%d FAIL=%d TEETH_FIRED=%d  (%.1f s)" % (P, F, FIRED, time.time() - T0))
sys.exit(1 if F else 0)
