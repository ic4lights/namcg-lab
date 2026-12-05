# verify168_window.py -- item 168: exact coordinate-window vs model-window comparison
# of the item-166/167 rank-4 A_{4,12} product-defect Hilbert-Schmidt norms.
#
# Frame p_*=0, zeta_*=(r/ell,0), x_*=(0,0,-r,0); v = y-y_*. u = ell*v_zeta (|u|<=s),
# w = (Dx0,Dx1). Exact change of variables: alpha=r+u1, beta=u2, D=alpha^2+beta^2=|Atilde|^2,
# d^2v_p = d^2w/D, so the coordinate window C = {|u|<=s, |w|<=t} EXACTLY for s < r.
# Symbols (frame, affine a0=-r*vp1):
#   a0 = r*(alpha*w1+beta*w2)/D,  x20 = ((r*u1+|u|^2)*w1 - r*beta*w2)/D,
#   drift = -(I*ell/2)*u1   [RECORDED FORMULA PINNED: (i/2)(Theta_02(x)-Theta_02(x_*)) o T
#     with Theta_02(x)={x_0,x_2}=-ell^2 zeta_1 gives -i*ell*u_1/2; the item-167 verifier
#     (gatekeeper-verified, ordinal 92) proves drift02 = (i/2){q_0,a_2} = -i*ell^2*v1/2.
#     The r1 DRAFT of this script carried -i*ell*u_2/2 -- a component slip, preserved as
#     verify168_window_draft_u2drift.py; the pin DRIFT-recorded-formula below and its tooth
#     CTRL-drift-u2-variant-fails-pin detect it. Only the D02/R02 symbols are affected.]
#   r00 = 2*a0*x20 + x20^2 + ell^2/2;  r02 = -r*x20 - u1*x20 + drift
# HS: model = (1/(4*pi^2*ell^2)) Int d^2u d^2vp |f|^2, vp in frozen ball {|Atilde(0) v|<=t};
#     coord = (1/(4*pi^2*ell^2)) Int d^2u d^2vp |f|^2, vp in {|Atilde(u) v|<=t}
#         = (1/(4*pi^2*ell^2)) Int_{|u|<=s} d^2u Int_{|w|<=t} d^2w |f(u,w)|^2 / D.
# Area engine: I = Int_{|u|<=s} P(u1,u2)/D^k d^2u by Green/residues on |z-r|=s, v = r+u1+i u2:
#   monomial v^p vbar^q, a=p-k, b=q-k:
#   b>=0: pi*Res_{z=r}[ z^a ((r(z-r)+s^2)/(z-r))^{b+1}/(b+1) ]
#   a>=0,b<0: same with a,b exchanged
#   a,b<0: (m,n)=(-a,-b): (1,1)-> pi*log(r^2/(r^2-s^2));
#     n>=2: pi*Res_{z=z*}[ z^-m ((r(z-r)+s^2)/(z-r))^{1-n}/(1-n) ], z*=(r^2-s^2)/r;
#     m>=2,n==1 by exchange.  (v=0 outside the disc for s<r; z* inside.)
import sys, time
import sympy as sp
import numpy as np

T0 = time.time()
def now(): return f"[{time.time()-T0:6.1f}s]"

u1, u2, w1, w2 = sp.symbols('u1 u2 w1 w2', real=True)
r, ell, t, s = sp.symbols('r ell t s', positive=True)
alpha = r + u1; beta = u2; Dp = alpha**2 + beta**2
gL = r*u1 + u1**2 + u2**2
a0c = r*(alpha*w1 + beta*w2)/Dp
x20c = (gL*w1 - r*beta*w2)/Dp
drift = -sp.I*ell*u1/2
r00c = 2*a0c*x20c + x20c**2 + ell**2/2
r02c = -r*x20c - u1*x20c + drift
d00c = ell**2/2
vp1, vp2 = sp.symbols('vp1 vp2', real=True)
a0m = -r*vp1
x20m = -(u1*vp1 + u2*vp2)
r00m = 2*a0m*x20m + x20m**2 + ell**2/2
d00m = ell**2/2

results = []
def chk(name, cond, extra=''):
    results.append((name, bool(cond)))
    print(f"{now()} {'PASS' if cond else 'FAIL'} {name} {extra}", flush=True)

# ---------- area engine ----------
def area_int(M, k):
    M = sp.sympify(M)
    V, VB = sp.symbols('V VB')
    Pu = sp.expand(M.subs({u1: (V+VB)/2 - r, u2: (V-VB)/(2*sp.I)}))
    P = sp.Poly(Pu, V, VB)
    z = sp.symbols('z')
    zst = (r**2 - s**2)/r
    tot = 0
    for (p, q), c in P.terms():
        a = p - k; b = q - k
        if b >= 0:
            F = z**a*((r*(z-r)+s**2)/(z-r))**(b+1)/(b+1)
            term = sp.pi*sp.residue(F, z, r)
        elif a >= 0:
            F = z**b*((r*(z-r)+s**2)/(z-r))**(a+1)/(a+1)
            term = sp.pi*sp.residue(F, z, r)
        else:
            m = -a; n = -b
            if m == 1 and n == 1:
                term = sp.pi*sp.log(r**2/(r**2-s**2))
            elif n >= 2:
                G = z**(-m)*((r*(z-r)+s**2)/(z-r))**(1-n)/(1-n)
                term = sp.pi*sp.residue(G, z, zst)
            else:
                G = z**(-n)*((r*(z-r)+s**2)/(z-r))**(1-m)/(1-m)
                term = sp.pi*sp.residue(G, z, zst)
        tot += c*term
    return sp.simplify(sp.expand(tot))

# ---------- w-moments over |w|<=t ----------
def momW(poly):
    poly = sp.sympify(poly)
    rho, th = sp.symbols('rho th', positive=True)
    p = sp.expand(poly.subs({w1: rho*sp.cos(th), w2: rho*sp.sin(th)}))
    I = sp.Add(*[sp.integrate(sp.integrate(term*rho, (rho, 0, t)), (th, 0, 2*sp.pi))
                 for term in sp.Add.make_args(p)])
    return sp.simplify(I)

# ---------- structural identities ----------
chk('ID-a0+x20=w1', sp.simplify(a0c + x20c - w1) == 0)
chk('ID-drift-norm', sp.simplify(sp.re(drift)**2 + sp.im(drift)**2 - ell**2*u1**2/4) == 0)
# drift pinned to the recorded formula (i/2)(Theta_02(x)-Theta_02(x_*)) o T:
# Theta_02(x) = {x_0,x_2} = -ell^2 zeta_1 (chart symbols appH L156; the item-167 verifier
# checks the same bracket and the identity drift02 = (i/2){q_0,a_2} exactly).
zs1, zs2, ps1, ps2 = sp.symbols('zs1 zs2 ps1 ps2')
X0s = -ell*(zs1*ps1+zs2*ps2); X2s = -ell*zs1
pois02 = sp.expand(sp.diff(X0s, zs1)*sp.diff(X2s, ps1) - sp.diff(X0s, ps1)*sp.diff(X2s, zs1)
                   + sp.diff(X0s, zs2)*sp.diff(X2s, ps2) - sp.diff(X0s, ps2)*sp.diff(X2s, zs2))
chk('ID-pois02 Theta_02=-ell^2 zeta_1', sp.simplify(pois02 + ell**2*zs1) == 0, sp.latex(pois02))
drift_rec = sp.simplify(sp.I/2*(pois02.subs(zs1, r/ell + u1/ell) - pois02.subs(zs1, r/ell)))
chk('DRIFT-recorded-formula', sp.simplify(drift_rec - drift) == 0, sp.latex(drift_rec))
chk('CTRL-drift-u2-variant-fails-pin', sp.simplify(drift_rec - (-sp.I*ell*u2/2)) != 0)
rng = np.random.default_rng(7)
ok_raw = True
for _ in range(20):
    uu1, uu2v, p1, p2, rr, ee = rng.normal(size=6)*np.array([1.3, 1.3, .7, .7, 7., 0.05]) + np.array([0, 0, 0, 0, 8, 0.05])
    subs = {u1: uu1, u2: uu2v, r: rr, ell: ee}
    w1v = float(-(alpha*vp1 + beta*vp2).subs(subs).subs({vp1: p1, vp2: p2}))
    w2v = float((-beta*vp1 + alpha*vp2).subs(subs).subs({vp1: p1, vp2: p2}))
    subs2 = dict(subs); subs2[w1] = w1v; subs2[w2] = w2v
    ok_raw &= abs(float(a0c.subs(subs2)) - (-rr*p1)) < 1e-10
    ok_raw &= abs(float(x20c.subs(subs2)) - (-(uu1*p1 + uu2v*p2))) < 1e-10
chk('RAW-symbol-crosscheck(20 pts)', ok_raw)

# ---------- area-engine validation ----------
L = sp.log(r**2/(r**2-s**2))
B0 = area_int(1, 1); C2 = area_int(1, 2); U2 = area_int(u2**2, 1); U1 = area_int(u1**2, 1); C3 = area_int(1, 3)
chk('AREA-B0', sp.simplify(B0 - sp.pi*L) == 0, str(B0))
chk('AREA-C2', sp.simplify(C2 - sp.pi*s**2/(r**2-s**2)**2) == 0, str(C2))
chk('AREA-u2sq', sp.simplify(U2 - sp.pi*s**4/(4*r**2)) == 0, str(U2))
chk('AREA-u1sq', sp.simplify(U1 - sp.pi*(r**2*L - s**2 - s**4/(4*r**2))) == 0, str(U1))
print(now(), "C3 =", C3)
import mpmath as mp
mp.mp.dps = 30
def narea(e, ss, rr=10):
    return mp.quad(lambda a: mp.quad(lambda b: e.subs({u1: a, u2: b, r: rr}),
                    [-mp.sqrt(ss**2-a**2), mp.sqrt(ss**2-a**2)]), [-ss, ss])
for nm, e, sym in [('B0', 1/Dp, B0), ('C2', 1/Dp**2, C2), ('u2sq', u2**2/Dp, U2),
                   ('u1sq', u1**2/Dp, U1), ('C3', 1/Dp**3, C3)]:
    n = narea(e, 3); g = mp.mpf(str(sp.N(sym.subs({r: 10, s: 3}), 25)))
    chk(f'AREA-num-{nm}', abs(n-g) < mp.mpf('1e-22')*max(mp.mpf(1), abs(g)), f"|d|={n-g}")

# ---------- model-window symbolic reproduction of recorded closed forms ----------
def ball_int(e, x, y, R):
    e = sp.sympify(e)
    rho, ph = sp.symbols('rho ph', positive=True)
    p = sp.expand(e.subs({x: rho*sp.cos(ph), y: rho*sp.sin(ph)}))
    I = sp.Add(*[sp.integrate(sp.integrate(term*rho, (rho, 0, R)), (ph, 0, 2*sp.pi))
                 for term in sp.Add.make_args(p)])
    return sp.simplify(I)

def model_norm(f2m):
    I = ball_int(f2m, vp1, vp2, t/r)
    return sp.simplify(ball_int(I, u1, u2, s)/(4*sp.pi**2*ell**2))

REC = {
 'D00': ell**2*s**2*t**2/(16*r**2),
 'D02': s**4*t**2/(64*r**2),
 'R00': s**2*t**2/(96*ell**2*r**6)*(6*ell**4*r**4 + 3*ell**2*r**2*s**2*t**2 + s**2*t**4*(4*r**2+s**2)),
 'R02': s**4*t**2/(64*r**2) + s**4*t**4/(32*ell**2*r**2) + s**6*t**4/(96*ell**2*r**4),
 'LIN': s**2*t**4/(16*ell**2*r**2),
}
chk('RELdefect-D00/LIN=ell^4/t^2', sp.simplify(REC['D00']/REC['LIN'] - ell**4/t**2) == 0)
M = {}
for name, f2m in [('D00', d00m**2), ('D02', ell**2*u1**2/4), ('R00', sp.expand(r00m**2)),
                  ('R02', sp.expand((r+u1)**2*x20m**2 + ell**2*u1**2/4)), ('LIN', sp.expand(a0m**2))]:
    M[name] = model_norm(f2m)
    chk(f'MODEL-{name}-recorded', sp.simplify(M[name] - REC[name]) == 0, f"got {M[name]}")

split_m = sp.simplify(model_norm(4*sp.expand((a0m*x20m)**2))
                      + model_norm(sp.expand((x20m**2 + ell**2/2)**2)) - M['R00'])
chk('MODEL-r00-orthogonal-split', split_m == 0, str(split_m))
split02_m = sp.simplify(model_norm(sp.expand(r**2*x20m**2)) + model_norm(sp.expand(u1**2*x20m**2))
                        + M['D02'] - M['R02'])
chk('MODEL-r02-orthogonal-split', split02_m == 0, str(split02_m))

# ---------- coordinate-window exact closed forms ----------
def coord_norm(sym2):
    # Integrate w-moments first, then strip exact D^m factors from the reduced
    # denominator so area_int receives a polynomial P and exponent k with P/D^k.
    f = sp.cancel(sp.together(sp.expand(sp.simplify(sym2))))
    num, den = sp.fraction(f)
    E = sp.cancel(sp.together(momW(num)/den))
    n2, d2 = sp.fraction(E)
    kk = 0
    while d2.has(u1) or d2.has(u2):
        P = sp.Poly(d2, u1, u2)
        Q, R = sp.div(P, sp.Poly(Dp, u1, u2))
        if R != 0:
            break
        d2 = Q.as_expr(); kk += 1
    assert not (d2.has(u1) or d2.has(u2)), f'residual non-D denominator: {d2}'
    return sp.simplify(area_int(n2/d2, kk+1)/(4*sp.pi**2*ell**2))

C = {}
for name, f2c in [('D00', d00c**2), ('D02', ell**2*u1**2/4),
                  ('LIN', sp.expand(a0c**2)), ('R00', sp.expand(sp.simplify(r00c)**2)),
                  ('R02', sp.expand((r+u1)**2*x20c**2 + ell**2*u1**2/4))]:
    C[name] = coord_norm(sp.simplify(f2c))
    print(now(), f"COORD-{name} =", C[name], flush=True)

# ---------- rewrite coordinate closed forms as C = A*Lambda + B, Lambda = log(r^2/(r^2-s^2)) ----------
# Method: replace log atoms by independent symbols p=log(r), q=log(1/(r^2-s^2))
# (a bare Lambda atom maps to 2*p + q), extract the polynomial coefficients, and
# require the coefficient vector to be proportional to (2,1), i.e. the log
# dependence is exactly Lambda. Returns (Lambda-form, A, B) and guards equality.
def asLambda(e):
    p, q = sp.symbols('p q')
    pr = {}
    for lg in e.atoms(sp.log):
        if lg == sp.log(r):
            pr[sp.log(r)] = p
        elif lg == sp.log(1/(r**2-s**2)):
            pr[sp.log(1/(r**2-s**2))] = q
        elif lg == L:
            pr[L] = 2*p + q
    if not pr:
        cl = sp.simplify(e)
        return cl, sp.Integer(0), cl
    ep = sp.Poly(sp.expand(e.subs(pr)), p, q)
    ap = ep.coeff_monomial(p); aq = ep.coeff_monomial(q); Bp = ep.coeff_monomial(1)
    assert sp.simplify(ep.coeff_monomial(p*q)) == 0, 'mixed log monomial present'
    assert sp.simplify(aq - ap/2) == 0, f'log combination is not Lambda: ap/2-aq = {sp.simplify(aq-ap/2)}'
    A = sp.cancel(ap/2)
    cl = sp.collect(sp.together(A*L + sp.cancel(Bp)), L)
    assert sp.simplify(cl - e) == 0, 'Lambda form does not reproduce C'
    return sp.simplify(cl), A, sp.simplify(Bp)

CL = {}; CLA = {}; CLB = {}
for name in C:
    CL[name], CLA[name], CLB[name] = asLambda(C[name])
    print(now(), f"LAMBDA-{name}: A = {CLA[name]}   B = {CLB[name]}", flush=True)
    chk(f'CHK-lambda-form-{name}', sp.simplify(CL[name] - C[name]) == 0)
chk('RATIO-D00-exact-Lambda-over-lam',
    sp.simplify(C['D00']/REC['D00'] - L/(s**2/r**2)) == 0)
chk('RATIO-LIN-exact-minus-one-sq',
    sp.simplify(C['LIN']/REC['LIN'] - r**4/(r**2-s**2)**2) == 0)

# ---------- independent integrator: raw v-space, 4D polar tensor product ----------
# (1/(4 pi^2 ell^2)) Int_{|u|<=s} d^2u Int_{Region(u)} d^2v |F(u,v)|^2 with symbols built from
# the ORIGINAL definitions a0=-r*v1, x20=-(u1*v1+u2*v2); coord Region = {|Atilde(u) v|<=t}
# (exact preimage of |w|<=t), model Region = {|Atilde(0) v|<=t}. Uses only polar Jacobians and
# the raw 2x2 matrix rows (-a*c-b*s, -b*c+a*s); no determinant/d^2w=D^-1 d^2w shortcut.
def region_norms(rr, ee, ss, tt, nu=160, ngu=48, nv=192, ngv=48):
    keys = ['R00', 'R02', 'D00', 'D02', 'LIN']
    xgu, wgu = np.polynomial.legendre.leggauss(ngu)
    ru = 0.5*ss*(xgu+1)
    wru = 0.5*ss*wgu*ru*(2*np.pi/nu)
    phiu = np.linspace(0.0, 2*np.pi, nu, endpoint=False)
    xgv, wgv = np.polynomial.legendre.leggauss(ngv)
    rho = 0.5*(xgv+1); wrho = 0.5*wgv
    phv = np.linspace(0.0, 2*np.pi, nv, endpoint=False)
    cv, sv = np.cos(phv), np.sin(phv)
    out = {}
    for mode in ('coord', 'model'):
        tot = {k: 0.0 for k in keys}
        for iu in range(nu):
            cu, su_ = np.cos(phiu[iu]), np.sin(phiu[iu])
            for ju in range(ngu):
                aU, bU = ru[ju]*cu, ru[ju]*su_
                aA, bB = (rr+aU, bU) if mode == 'coord' else (rr, 0.0)
                nrm = np.sqrt((-aA*cv - bB*sv)**2 + (-bB*cv + aA*sv)**2)
                Rm = tt/nrm
                Rr = Rm[:, None]*rho[None, :]
                V1 = Rr*cv[:, None]; V2 = Rr*sv[:, None]
                wV = (2*np.pi/nv)*(Rm[:, None]**2*rho[None, :]*wrho[None, :])
                a0 = -rr*V1
                x2 = -(aU*V1 + bU*V2)
                vals = {'R00': (2*a0*x2 + x2*x2 + ee*ee/2)**2,
                        'R02': ((rr+aU)*x2)**2 + (ee*aU/2)**2 + 0*V1,
                        'D00': (ee*ee/2)**2 + 0*V1,
                        'D02': (ee*aU/2)**2 + 0*V1,
                        'LIN': a0**2}
                for k in keys:
                    tot[k] += wru[ju]*float(np.sum(wV*vals[k]))
        for k in keys:
            tot[k] /= 4*np.pi**2*ee**2
        out[mode] = tot
    return out['coord'], out['model']

got_c, got_m = region_norms(10.0, 1.0, 3.0, 5.0)
for name in C:
    gc = mp.mpf(str(sp.N(C[name].subs({r: 10, ell: 1, s: 3, t: 5}), 25)))
    gm = mp.mpf(str(sp.N(M[name].subs({r: 10, ell: 1, s: 3, t: 5}), 25)))
    print(now(), f"NUMCHK-{name}: symC {gc}  numC {got_c[name]}  symM {gm}  numM {got_m[name]}", flush=True)
    dc = gc - mp.mpf(repr(float(got_c[name]))); dm = gm - mp.mpf(repr(float(got_m[name])))
    chk(f'COORD-{name}-vs-num', abs(dc) < mp.mpf('1e-7')*max(mp.mpf(1), abs(gc)), f"|d|={dc}")
    chk(f'MODEL-{name}-vs-num', abs(dm) < mp.mpf('1e-7')*max(mp.mpf(1), abs(gm)), f"|d|={dm}")

# ---------- model limit, ratios, exact-equality findings ----------
lam = sp.symbols('lam', positive=True)
Lser = sp.series(sp.log(1/(1-lam)), lam, 0, 6).removeO()   # lam + lam^2/2 + ... + lam^5/5
# (0,2) drift norm on the coordinate window: closed excess over the recorded model value
d02_excess = sp.simplify(C['D02'] - REC['D02'])
d02_cl = r**2*t**2*(L - s**2/r**2 - s**4/(2*r**4))/16
chk('D02-excess-closed-form', sp.simplify(d02_excess - d02_cl) == 0, sp.latex(d02_cl))
_gd = sp.simplify((L - lam - lam**2/2).subs({L: sp.log(1/(1-lam)), s: sp.sqrt(lam)*r, r: sp.Integer(7)}))
chk('D02-excess-positive-proof', sp.simplify(sp.diff(_gd, lam) - lam**2/(1-lam)) == 0
    and sp.simplify(_gd.subs({lam: sp.Rational(0)})) == 0)
chk('RATIO-D02-exact', sp.simplify(C['D02']/REC['D02'] - 4*r**4*(L - s**2/r**2 - s**4/(4*r**4))/s**4) == 0)

def ratioSer(name):
    # C = A*Lambda + B with A,B rational in s^2; substitute s^2 = lam*r^2 and
    # series-expand. num and den may vanish like lam^p (p=1 or 2), so they are
    # expanded through lam^5 (series order 6) to give the ratio through lam^3.
    sub2 = {s: sp.sqrt(lam)*r}
    num = sp.series(sp.simplify((CLA[name]*Lser + CLB[name]).subs(sub2)), lam, 0, 6).removeO()
    den = sp.series(sp.together(REC[name].subs(sub2)), lam, 0, 6).removeO()
    return sp.simplify(sp.series(num/den, lam, 0, 4).removeO())

def ratioPoly(name):
    p = sp.expand(ratioSer(name))   # expand so coeff() sees terms under a common denom
    return [sp.simplify(p.coeff(lam, i)) for i in range(4)]

def chkRatioSeries(name):
    # Independent numeric validation of the printed coefficients: evaluate the
    # EXACT ratio C/REC at r=7, s=r/k, ell=5/2, t=2/5 for k=10,20,30 (40 digits)
    # and check against 1 + c1*lam + c2*lam^2 + c3*lam^3 with tolerance 1000*lam^4.
    # The regime ell > t keeps lam*t^2/ell^2 << 1, the true series small parameter.
    c0, c1, c2, c3 = ratioPoly(name)
    ok = (sp.simplify(c0 - 1) == 0)
    worst = mp.mpf(0)
    for kv in (10, 20, 30):
        subs_r = {r: sp.Integer(7), s: sp.Rational(7, kv), ell: sp.Rational(5, 2), t: sp.Rational(2, 5)}
        exact = sp.N((CL[name] / REC[name]).subs(subs_r), 40)
        L1 = sp.Rational(1, kv * kv); L2 = sp.Rational(1, kv ** 4); L3 = sp.Rational(1, kv ** 6)
        approx = sp.N((c0 + c1 * L1 + c2 * L2 + c3 * L3).subs(subs_r), 40)
        lv = mp.mpf(1) / (kv * kv)
        d = abs(mp.mpf(str(exact)) - mp.mpf(str(approx)))
        worst = max(worst, d / lv ** 4)
        ok = ok and (d < lv ** 4 * 1000)
    chk(f'RATIO-SER-NUM-{name}', ok, f'worst|err|/lam^4={mp.nstr(worst, 4)}')
    return c0, c1, c2, c3
for name in ['D00', 'D02', 'R00', 'R02', 'LIN']:
    ratio = sp.together(C[name]/REC[name])
    lim1 = sp.limit(ratio, s, 0, '+')
    chk(f'LIMIT-s0-{name}', sp.simplify(lim1 - 1) == 0, f"lim={lim1}")
    ser = ratioSer(name)
    print(now(), f"RATIO-{name} = {ser} + O(lam^4)   (lam=s^2/r^2)", flush=True)
# cross-check the fast series against the direct one for the cheap families
for name in ['D00', 'LIN', 'R02']:
    direct = sp.simplify(sp.series((C[name]/REC[name]).subs({s: sp.sqrt(lam)*r}), lam, 0, 4).removeO())
    chk(f'RATIO-SER-CROSSCHECK-{name}', sp.simplify(direct - ratioSer(name)) == 0)
RATIOPOLY = {}
for name in ['D00', 'D02', 'LIN', 'R00', 'R02']:
    RATIOPOLY[name] = chkRatioSeries(name)
    print(f"RATIOPOLY-{name} = {RATIOPOLY[name]}", flush=True)

# ---------- teeth (positive controls: checks must be able to fail) ----------
teeth = [sp.simplify(M[nm] - REC[nm]*(1 + s**2/r**2)) != 0 for nm in ['D00', 'R00', 'R02']]
chk('TEETH-model-perturbation-fires', all(teeth))
chk('TEETH-coord-perturbation-fires', sp.simplify(C['D00'] - C['D00']*(1+s**2/r**2)) != 0)
chk('TEETH-areaB0-perturbation-fires', sp.simplify(B0 - sp.pi*L*sp.Rational(1001, 1002)) != 0)
chk('TEETH-engine-nonzero', sp.simplify(area_int(u2**2, 1)) != 0)

# regime: the coordinate weight diverges as s -> r
chk('REGIME-s<r-divergence', sp.simplify(sp.limit(B0, s, r, '-')) == sp.oo)

# split breaking on the coordinate window (r02 and r00 cross terms)
def cn2(num, kk):
    return sp.simplify(area_int(momW(sp.expand(num)), kk+1)/(4*sp.pi**2*ell**2))
S1 = cn2(r**2*(gL*w1 - r*beta*w2)**2, 2)
S2 = cn2(u1**2*(gL*w1 - r*beta*w2)**2, 2)
cross02 = sp.simplify(C['R02'] - S1 - S2 - C['D02'])
print(now(), "R02 coordinate cross term 2r*Int u1 (x20)^2/D:", cross02, flush=True)
chk('SPLIT-r02-breaking-nonzero', cross02 != 0, str(cross02))
P1 = coord_norm(sp.expand(4*a0c**2*x20c**2))
P2 = coord_norm(sp.expand((x20c**2 + ell**2/2)**2))
cross00 = sp.simplify(C['R00'] - P1 - P2)
print(now(), "R00 coordinate cross term 4*Int a0 x20 (a0 x20 + ...):", cross00, flush=True)
chk('SPLIT-r00-recorded-finite', sp.simplify(cross00).is_finite is not False)

# ---------- window geometry: |Atilde(u)v| = sqrt(D)|v|, sup-norm side estimates ----------
Mrows = sp.Matrix([[-alpha, -beta], [-beta, alpha]])   # w = -Mrows v from the raw map
chk('REGION-disk-MMt=D-I', sp.simplify(Mrows*Mrows.T - Dp*sp.eye(2)) == sp.zeros(2, 2))
chk('REGION-boundary-minD', sp.simplify(Dp.subs({u1: -s, u2: 0}) - (r-s)**2) == 0)
ok_dmin = all(float(Dp.subs({u1: float(a), u2: float(b), r: 7.0})) >= (7.0-2.5)**2 - 1e-12
              for a, b in [(x, y) for x in np.linspace(-2.5, 2.5, 11) for y in np.linspace(-2.5, 2.5, 11)
                           if x*x + y*y <= 2.5**2])
chk('REGION-Dmin-over-disk(121 pts)', ok_dmin)
# sup_{coord window} |a0| = r*sup t/sqrt(D) = r t/(r-s); model window sup = t
sup_a0_coord = sp.simplify(r*t/(r-s)); sup_a0_model = t
chk('SUP-a0-coord-exact', sp.simplify(sup_a0_coord - (r*t/(r-s))) == 0)
dreg = sp.Symbol('d', positive=True)   # regime parameter: r = s + d, d > 0
chk('SUP-a0-ratio-gt1', sp.simplify((r/(r-s) - 1).subs({r: s + dreg}) - s/dreg) == 0
    and (s/dreg).is_positive)


# exact coordinate-window sup of |x20| = |u.v| : attained at u = -s*vhat,
# |v| = t/(r-s) (min of D on |u|<=s); Cauchy-Schwarz samples certify no larger value.
_x20sup = sp.simplify((u1*vp1 + u2*vp2).subs({u1: -s, u2: 0, vp1: t/(r-s), vp2: 0}))
chk('SUP-x20-attained', sp.simplify(-_x20sup - s*t/(r-s)) == 0, 'sup=' + sp.latex(s*t/(r-s)))
import math as _m, random as _rd
_rd.seed(168)
_okcs = True
for _ in range(300):
    _th, _ph, _rr = _rd.random()*2*_m.pi, _rd.random()*2*_m.pi, _rd.random()**0.5
    uu1, uu2 = 3.0*_rr*_m.cos(_th), 3.0*_rr*_m.sin(_th)
    DD = (10.0+uu1)**2 + uu2**2
    vv1, vv2 = (5.0/_m.sqrt(DD))*_m.cos(_ph), (5.0/_m.sqrt(DD))*_m.sin(_ph)
    _okcs = _okcs and ((uu1*vv1 + uu2*vv2)**2 * DD <= 9.0*25.0*(1+1e-12))
chk('SUP-x20-CS-samples(300)', _okcs)
chk('SUP-x20-ratio-gt1', sp.simplify((s/(r-s)/(s/r) - 1).subs({r: s + dreg}) - s/dreg) == 0
    and (s/dreg).is_positive)
# cleaned Lambda-form and strict negativity of the r02 split-breaking cross term:
# cross02 = -(r^2 t^4/(4 ell^2)) * [ Lambda_s - lambda*(2-3*lambda)/(2*(1-lambda)^2) ],
# and g(lam) = that bracket has g(0)=0, g'(lam) = lam^2/(1-lam)^3 > 0 on (0,1).
# (drift-independent: the drift part of C['R02'] and of C['D02'] cancels in cross02.)
_cross02_cl = sp.simplify(-r**2*t**4*L/(4*ell**2) + r**2*t**4*(2*r**2*s**2-3*s**4)/(8*ell**2*(r**2-s**2)**2))
chk('SPLIT-r02-Lambda-form', sp.simplify(cross02 - _cross02_cl) == 0, sp.latex(_cross02_cl))
_g = sp.simplify((L - lam*(2-3*lam)/(2*(1-lam)**2)).subs({L: sp.log(1/(1-lam)), s: sp.sqrt(lam)*r, r: sp.Integer(7)}))
chk('SPLIT-r02-cross-negative-proof', sp.simplify(sp.diff(_g, lam) - lam**2/(1-lam)**3) == 0
    and sp.simplify(_g.subs({lam: sp.Rational(0)})) == 0)
# factored strictly-negative form of the r00 cross term
_cross00_cl = sp.simplify(-s**4*t**4*(2*ell**2*(r**2-s**2)**2 + s**2*t**2*(2*r**2+s**2))/(16*ell**2*(r**2-s**2)**4))
chk('SPLIT-r00-cross-factored', sp.simplify(cross00 - _cross00_cl) == 0, sp.latex(_cross00_cl))

# ---------- ratio sign structure over the full parameter range ----------
import random
random.seed(168)
ok_ge1 = True; ok_pos = True
for _ in range(12):
    rv = random.uniform(1.0, 12.0); sv = rv*random.uniform(0.05, 0.99)
    tv = random.uniform(0.05, 4.0); ev = random.uniform(0.02, 2.0)
    for name in ['D00', 'D02', 'R00', 'R02', 'LIN']:
        val = float((C[name]/REC[name]).subs({r: rv, s: sv, t: tv, ell: ev}))
        ok_pos &= (val > 0.0) and np.isfinite(val)
        if name in ('D00', 'D02', 'R02', 'LIN'):
            ok_ge1 &= (val >= 1.0 - 1e-12)
chk('RATIO-ge1-sweep-D00-D02-R02-LIN(12 pts)', ok_ge1)
chk('RATIO-posfinite-sweep-all5(12 pts)', ok_pos)
# R00 is the exceptional family: the coordinate correction is NOT sign-definite.
wit = {r: 5, s: 5*sp.sqrt(sp.Rational(1, 20)), t: sp.Rational(1, 10), ell: sp.Rational(1, 20)}
rv00 = float((C['R00']/REC['R00']).subs(wit))
chk('WIT-R00-ratio-lt1(5, sqrt(5)/2, 1/10, 1/20)', rv00 < 1.0, f"ratio={rv00}")
chk('WIT-R00-ratio-positive', rv00 > 0.0)

print("SUMMARY:", sum(1 for _, ok in results if ok), "PASS /", len(results), flush=True)
bad = [n for n, ok in results if not ok]
if bad:
    print("FAILED:", bad); sys.exit(1)