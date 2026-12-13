"""Item 207 r1: independent finite-difference check (mpmath, no jets, no truncation) on
non-polynomial profiles at off-default points of Sigma. Compares with the jet closed forms
D[E_s] = 8 Q0 b^2 F1/F0^3, D[X] = D[tr BB] = 0, D[R_G] = 8 b^2 (F0 Q1 + 4 F1 Q0)/F0^3.
Run: python -B proposals/207-b-nonblock-h2-kx-sector-mixture/fd207_r1.py"""
import time
from mpmath import mp, mpf, exp, sin, cos, log, diff
mp.dps = 30
T0 = time.time()
CASES = [  # (label, F(u), F0, F1, Q(u), Q0, Q1, b(x3,x4), point on Sigma)
    ('A', lambda u: mpf('1.3')*exp(mpf('0.4')*u) + mpf('0.1')*u**2, mpf('1.3'), mpf('0.52'),
     lambda u: mpf('0.7') + mpf('0.3')*u - mpf('0.2')*u**2, mpf('0.7'), mpf('0.3'),
     lambda y, z: mpf('1.1') + mpf('0.2')*y - mpf('0.15')*z + mpf('0.1')*y*z + mpf('0.05')*y**2 + mpf('0.02')*sin(z),
     (mpf('0.3'), mpf('-0.2'))),
    ('B', lambda u: mpf('0.8')/(1 + mpf('0.9')*u), mpf('0.8'), mpf('-0.72'),
     lambda u: mpf('-2.5') + mpf('0.4')*u**2, mpf('-2.5'), mpf(0),
     lambda y, z: mpf('2.0') + mpf('0.5')*cos(y) - mpf('0.3')*z**2, (mpf('-0.7'), mpf('0.4'))),
]


def build(Ff, Qf, bf):
    r2 = lambda x: x[0]**2 + x[1]**2
    f = lambda x, t: Ff(r2(x))*(1 + t*Qf(r2(x)))
    bt = lambda x, t: bf(x[2], x[3])*(1 - t*Qf(r2(x)))
    g = [lambda x, t: f(x, t)**2]*2 + [lambda x, t: bt(x, t)**2]*2
    return f, bt, g


def partial(fun, x, t, orders):
    return diff(lambda a, b, c, d: fun((a, b, c, d), t), tuple(x), tuple(orders))


def unit(i, k=1):
    return tuple(k if j == i else 0 for j in range(4))


def E_s(f, bt, g, x, t):
    lr = lambda y, s: log(f(y, s)*bt(y, s))
    out = mpf(0)
    for m in range(4):
        Gi = 1/g[m](x, t)
        d1 = partial(lr, x, t, unit(m)); d2 = partial(lr, x, t, unit(m, 2))
        other = (lambda y, s: 2*log(bt(y, s))) if m < 2 else (lambda y, s: 2*log(f(y, s)))
        out += -Gi*(d2 + partial(other, x, t, unit(m))*d1)/2 + Gi*d1**2/4
    return out


def X_and_BB(f, bt, g, x, t):
    th = [[None]*4 for _ in range(4)]
    for (i, j, fun, sgn) in ((0, 1, f, 1), (1, 0, f, -1), (2, 3, bt, 1), (3, 2, bt, -1)):
        th[i][j] = (lambda F_, s_: (lambda y, u: s_/F_(y, u)))(fun, sgn)
    dth = {(i, j, r): partial(th[i][j], x, t, unit(r)) for i in range(4) for j in range(4) if th[i][j] for r in range(4)}
    val = {(i, j): th[i][j](x, t) for i in range(4) for j in range(4) if th[i][j]}
    X = sum(v**2 for v in dth.values())
    BB = mpf(0)
    for s in range(4):
        Bs = [[sum(val.get((r, s), 0)*dth.get((m, n, r), 0) for r in range(4)) for n in range(4)] for m in range(4)]
        BB += g[s](x, t)*sum(Bs[m][n]*Bs[n][m] for m in range(4) for n in range(4))
    return X, BB


def ricci(g, x, t):
    gv = [g[a](x, t) for a in range(4)]
    dg = [[partial(g[a], x, t, unit(c)) for c in range(4)] for a in range(4)]
    ddg = [[[partial(g[a], x, t, tuple(unit(c)[k] + unit(d)[k] for k in range(4))) for d in range(4)] for c in range(4)] for a in range(4)]
    dl = lambda i, j: 1 if i == j else 0
    Gam = lambda a, b, c: (dl(a, b)*dg[a][c] + dl(a, c)*dg[a][b] - dl(b, c)*dg[b][a])/(2*gv[a])
    dGam = lambda a, b, c, d: (-dg[a][d]*(dl(a, b)*dg[a][c] + dl(a, c)*dg[a][b] - dl(b, c)*dg[b][a])/(2*gv[a]**2)
                               + (dl(a, b)*ddg[a][c][d] + dl(a, c)*ddg[a][b][d] - dl(b, c)*ddg[b][a][d])/(2*gv[a]))
    R = mpf(0)
    for b in range(4):
        r = sum(dGam(a, b, b, a) - dGam(a, b, a, b) for a in range(4))
        r += sum(Gam(a, a, e)*Gam(e, b, b) - Gam(a, b, e)*Gam(e, b, a) for a in range(4) for e in range(4))
        R += r/gv[b]
    return R


worst = mpf(0); fails = 0
for lab, Ff, F0, F1, Qf, Q0, Q1, bf, (y, z) in CASES:
    f, bt, g = build(Ff, Qf, bf)
    x = (mpf(0), mpf(0), y, z); b0 = bf(y, z)
    Dt = lambda q: diff(lambda s: bt(x, s)**2*q(s), 0)
    vals = {'E_s': (Dt(lambda s: E_s(f, bt, g, x, s)), 8*Q0*b0**2*F1/F0**3),
            'X': (Dt(lambda s: X_and_BB(f, bt, g, x, s)[0]), mpf(0)),
            'trBB': (Dt(lambda s: X_and_BB(f, bt, g, x, s)[1]), mpf(0)),
            'R_G': (Dt(lambda s: ricci(g, x, s)), 8*b0**2*(F0*Q1 + 4*F1*Q0)/F0**3)}
    for k, (num, ref) in vals.items():
        err = abs(num - ref); worst = max(worst, err)
        good = err < mpf('1e-12')
        fails += (not good)
        print('case %s %-5s FD %s  closed form %s  |diff| %.2e  %s' % (lab, k, mp.nstr(num, 15), mp.nstr(ref, 15), float(err), 'ok' if good else 'FAIL'), flush=True)
    wrong = 9*Q0*b0**2*F1/F0**3                   # tooth: coefficient 8 -> 9 must be rejected
    bites = abs(vals['E_s'][0] - wrong) > mpf('1e-3')
    fails += (not bites)
    print('case %s control %s: coefficient 9 rejected (|diff| %.2e)' % (lab, 'FIRED' if bites else 'DEAD', float(abs(vals['E_s'][0] - wrong))))
    if Q1 == 0:
        e4 = abs(vals['E_s'][0] - vals['R_G'][0]/4); fails += (e4 > mpf('1e-12'))
        print('case %s Q1 = 0: |D[E_s] - D[R_G]/4| = %.2e %s' % (lab, float(e4), 'ok' if e4 < mpf('1e-12') else 'FAIL'))
# control: leave the class (Q depends on x3) -> the X channel is no longer silent (FD probe has teeth)
lab, Ff, F0, F1, Qf, Q0, Q1, bf, (y, z) = CASES[0]
f, bt0, g0 = build(Ff, Qf, bf)
btx = lambda x, t: bf(x[2], x[3])*(1 - t*(Qf(x[0]**2 + x[1]**2) + mpf('0.2')*x[2]))
gx = [g0[0], g0[1], (lambda x, t: btx(x, t)**2), (lambda x, t: btx(x, t)**2)]
xp = (mpf(0), mpf(0), y, z)
dxo = diff(lambda s: btx(xp, s)**2*X_and_BB(f, btx, gx, xp, s)[0], 0)
bites = abs(dxo) > mpf('1e-6'); fails += (not bites)
print('control %s: off-class path (Q += 0.2 x3) gives D[X] = %s' % ('FIRED' if bites else 'DEAD', mp.nstr(dxo, 10)))
print('FD207 %s worst %.2e time %.1fs' % ('PASS' if fails == 0 else 'FAIL', float(worst), time.time() - T0))
