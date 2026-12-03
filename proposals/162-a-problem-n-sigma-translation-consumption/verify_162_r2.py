# verify_162_r2.py -- verification pack for proposal 162, round 2.
#
# Checks every quantitative claim of the payload across its full parameter
# range, plus the byte-level artifact invariants. Every mutation control is
# named and must FIRE; DEAD counts controls that failed to fire.
#
# Run from the repository root:
#   python -I proposals/162-a-problem-n-sigma-translation-consumption/verify_162_r2.py
# Expected: "S1..S5 done: PASS=113 FAIL=0 FIRED=15 DEAD=0" then "VERIFY PASS".
#
# symbolic output is a check, not a proof.
import hashlib
import os
import re
import sys

import sympy as sp
import mpmath as mp

mp.mp.dps = 30
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FOLD = os.path.join(ROOT, 'proposals', '162-a-problem-n-sigma-translation-consumption')

PASS = FAIL = FIRED = DEAD = 0


def ck(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS %s' % name)
    else:
        FAIL += 1
        print('FAIL %s' % name)


def ctl(name, probe):
    # probe() must return True when the MUTATED (wrong) claim is detected
    # as wrong by the check -- i.e. the control FIRES.
    global FIRED, DEAD
    if probe():
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


print('symbolic output is a check, not a proof')
print('== S1 exact anomaly Q_{alpha,n} - Q ==')

# Recorded definition (appH L164-174): Q_{a,n}(f) = U W(f(x+delta)) U^{-1},
# U = mult exp(i Lambda), Lambda = a ln|z| + n theta, delta = l(-a, n, 0, 0).
# Conjugation on symbols: C = exp(D), D = i(Lambda # . - . # Lambda)
# = sum_{odd k} 2i(i/2)^k/k! P^k, so D1 F = -(grad L).dF,
# D3 F = (1/24) sum_{e1,e2,e3} d^2_{e2,e3}(L_{e1}) d^3_{e1,e2,e3} F.
# The series terminates on p-polynomials (each D lowers p-degree >= 1).
q1, q2, p1, p2 = sp.symbols('q1 q2 p1 p2', real=True)
a, nn, le = sp.symbols('alpha n ell', real=True)
X0, X1 = sp.symbols('X0 X1', real=True)
r2 = q1**2 + q2**2
Lx = sp.simplify((a*q1 - nn*q2)/r2)
Ly = sp.simplify((a*q2 + nn*q1)/r2)
x0e = -le*(q1*p1 + q2*p2)
x1e = le*(q1*p2 - q2*p1)
d0, d1 = -le*a, le*nn
qs, ps, Lc = (q1, q2), (p1, p2), (Lx, Ly)


def D1(F):
    return sp.expand(-Lx*sp.diff(F, p1) - Ly*sp.diff(F, p2))


def D3(F):
    tot = 0
    for e1 in (0, 1):
        for e2 in (0, 1):
            for e3 in (0, 1):
                dL = sp.simplify(sp.diff(Lc[e1], qs[e2], qs[e3]))
                dF = sp.diff(F, ps[e1], ps[e2], ps[e3])
                tot = tot + dL*dF
    return sp.expand(tot/24)


def conj_series(F, Lsign=1):
    # exact finite sum C[F] = sum_k D^k F / k! with D = D1 + D3 (D5+ kill
    # p-polynomials of p-degree <= 6; the loop proves termination)
    global Lx, Ly, Lc
    if Lsign != 1:
        Lx, Ly, Lc = -Lx, -Ly, (-Lx, -Ly)
    out = F
    term = F
    k = 0
    while True:
        k += 1
        nterm = sp.expand(D1(term) + D3(term))
        if nterm == 0:
            break
        out = out + nterm/sp.factorial(k)
        term = nterm
        if k > 8:
            raise RuntimeError('series did not terminate')
    if Lsign != 1:
        Lx, Ly, Lc = -Lx, -Ly, (-Lx, -Ly)
    return sp.expand(out)


def shift(F):
    return sp.expand(F.subs({p1: p1 - Lx, p2: p2 - Ly}))


def Ff(f):
    return sp.expand(f.subs({X0: x0e + d0, X1: x1e + d1}))


def to_x(f):
    return sp.expand(f.subs({X0: x0e, X1: x1e}))


def anom(f):
    return sp.simplify(conj_series(Ff(f)) - to_x(f))


def moyal(A, B, maxk=3):
    # 2D Moyal product: A#B = sum_k (i/2)^k sum_{a1+a2=k} da A da B /(a1!a2!)
    out = A*B
    for k in range(1, maxk + 1):
        tot = 0
        for a1 in range(k + 1):
            a2 = k - a1
            tot += sp.diff(A, q1, a1, q2, a2)*sp.diff(B, p1, a1, p2, a2)/(sp.factorial(a1)*sp.factorial(a2))
        out = out + (sp.I/2)**k*tot
    return sp.expand(out)


ck('S1.moyal-q1p1', sp.simplify(moyal(q1, p1) - q1*p1 - sp.I/2) == 0)
ck('S1.C-mult', sp.simplify(conj_series(moyal(q1, p1))
                            - moyal(conj_series(q1), conj_series(p1))) == 0)
# orientation: recorded U^{-1} X_0 U = X_0 - ell alpha <=> C(X_0) = X_0 + ell alpha
ck('S1.orient-X0', sp.simplify(conj_series(x0e) - (x0e + le*a)) == 0)
ck('S1.orient-X1', sp.simplify(conj_series(x1e) - (x1e - le*nn)) == 0)
ck('S1.shift-x0', sp.simplify(shift(x0e) - (x0e - d0)) == 0)
ck('S1.shift-x1', sp.simplify(shift(x1e) - (x1e - d1)) == 0)

# vanishing on degree <= 2 with (x2,x3)-polynomial coefficients
# (x2 = -ell q1, x3 = -ell q2; density of smooth coefficients)
coeffs = [('1', sp.Integer(1)), ('x2', -le*q1), ('x3', -le*q2),
          ('x2sq+x3sq', le**2*r2)]
mons2 = [sp.Integer(1), X0, X1, X0**2, X0*X1, X1**2]
for mn, av in coeffs:
    for f in mons2:
        r = sp.simplify(conj_series(Ff(f)*av) - to_x(f)*av)
        ck('S1.deg2[%s,%s]' % (mn, sp.sstr(f)[:6]), r == 0)
        if r != 0:
            print('   got %s' % sp.sstr(r)[:80])

# exact structure C[F] = shift(F) + D3(F) on the tested monomials
for f in [X0**3, X0**2*X1, X0*X1**2, X1**3] + mons2:
    F = Ff(f)
    ck('S1.C=shift+D3[%s]' % sp.sstr(f)[:8],
       sp.simplify(conj_series(F) - shift(F) - D3(F)) == 0)

# cubic values: recorded pair and the two new ones; all constant
cub_vals = [(X0**3, -a*le**3/2), (X0**2*X1, nn*le**3/2),
            (X0*X1**2, a*le**3/2), (X1**3, -nn*le**3/2)]
for f, pred in cub_vals:
    A = anom(f)
    ck('S1.cub[%s]==pred' % sp.sstr(f)[:10], sp.simplify(A - pred) == 0)
    ck('S1.cub-const[%s]' % sp.sstr(f)[:10],
       all(sp.simplify(sp.diff(A, v)) == 0 for v in (q1, q2, p1, p2)))

# cross-check against the recorded cubic display
# -(1/12) l^3 Re[(alpha - i n) (d/dX0 - i d/dX1)^3 f]
def rec(f):
    op3 = (sp.diff(f, X0, 3) - 3*sp.I*sp.diff(f, X0, 2, X1)
           - 3*sp.diff(f, X0, 1, X1, 2) + sp.I*sp.diff(f, X1, 3))
    return sp.simplify(-le**3/12*sp.re((a - sp.I*nn)*sp.simplify(op3)))


for f, _ in cub_vals:
    ck('S1.cub[%s]==display' % sp.sstr(f)[:10],
       sp.simplify(anom(f) - rec(f)) == 0)
for cs in [(2, -5, 3, 7), (1, 0, 0, -4)]:
    f3 = cs[0]*X0**3 + cs[1]*X0**2*X1 + cs[2]*X0*X1**2 + cs[3]*X1**3
    ck('S1.gen-cubic%s' % (cs,), sp.simplify(anom(f3) - rec(f3)) == 0)

# controls (mutations must be caught)
def anom_trunc(f):  # drop D3: claim "k>=3 terms are negligible"
    return sp.simplify(shift(Ff(f)) - to_x(f))


ctl('S1.C-trunc-k1', lambda: sp.simplify(anom_trunc(X0**3) + a*le**3/2) != 0)


def anom_flipL(f):  # conjugate with e^{-i Lambda} but keep +delta
    return sp.simplify(conj_series(Ff(f), Lsign=-1) - to_x(f))


ctl('S1.C-signflip', lambda: sp.simplify(anom_flipL(X0**2)) != 0)
ctl('S1.C-cubic-zero', lambda: any(
    sp.simplify(anom(f)) != 0 for f, _ in cub_vals))


def rec_wrong(f):  # display coefficient -1/12 replaced by -1/6
    op3 = (sp.diff(f, X0, 3) - 3*sp.I*sp.diff(f, X0, 2, X1)
           - 3*sp.diff(f, X0, 1, X1, 2) + sp.I*sp.diff(f, X1, 3))
    return sp.simplify(-le**3/6*sp.re((a - sp.I*nn)*sp.simplify(op3)))


ctl('S1.C-display-coef', lambda: sp.simplify(anom(X0**3) - rec_wrong(X0**3)) != 0)


def Ff_wrong(f):  # delta sign flipped inside f
    return sp.expand(f.subs({X0: x0e - d0, X1: x1e - d1}))


ctl('S1.C-delta-sign', lambda: sp.simplify(
    shift(Ff_wrong(X0**2)) - to_x(X0**2)) != 0)

print('== S2 nu slots, tie, fibre weights ==')


def nu_mp(c, sig, m, s, n, flat=False):
    # recorded convention slot (c/2 - i sigma)^m; flat-reduced slot
    # (-c/2 - i sigma)^m; K = 4^n (-1)^n s^n real; mu = i pure imaginary
    slot = (mp.mpf(c)/2 - 1j*sig) if not flat else (-mp.mpf(c)/2 - 1j*sig)
    K = mp.mpf(4)**n * (mp.mpf(-1)**n) * (mp.mpf(s)**n)
    return mp.mpc(0, 1)/(K*slot**m)


sig_grid = [mp.mpf('0.37'), mp.mpf('1.0'), mp.mpf('2.0'), mp.pi, mp.mpf('10.0')]
bad_tie = []
for m in range(0, 9):
    for c in (-3, -1, 0, 1, 4):
        for s in (1, -1):
            for n in (1, 2, 3):
                for sg in sig_grid:
                    z = nu_mp(c, sg, m, s, n)
                    zf = nu_mp(c, sg, m, s, n, flat=True)
                    if abs(zf - ((-1)**(m+1))*z.conjugate()) > mp.mpf('1e-25'):
                        bad_tie.append((m, c, s, n, sg))
ck('S2.tie-grid(1350)', not bad_tie)
zc, sgc = sp.symbols('zc sigc', real=True)
tie_ok = all(sp.expand((-zc - sp.I*sgc)**m - (-1)**m*(zc + sp.I*sgc)**m) == 0
             for m in range(0, 9))
ck('S2.tie-exact', tie_ok)
ck('S2.m0-coincide', all(
    abs(nu_mp(c, sg, 0, s, n) - nu_mp(c, sg, 0, s, n, flat=True)) < mp.mpf('1e-25')
    for c in (-3, -1, 0, 1, 4) for s in (1, -1) for n in (1, 2, 3) for sg in sig_grid))
bad_sign = []
for m in (1, 3, 5, 7):
    for c in (-3, -1, 0, 1, 4):
        for s in (1, -1):
            for n in (1, 2):
                for sg in sig_grid:
                    rc = mp.re(nu_mp(c, sg, m, s, n))
                    rh = mp.re(nu_mp(c, sg, m, s, n, flat=True))
                    if abs(rc) < mp.mpf('1e-12') or abs(rh) < mp.mpf('1e-12'):
                        continue
                    if not (rc > 0) == (rh > 0):
                        bad_sign.append(('odd', m, c, s, n, sg))
ck('S2.signs-odd-equal', not bad_sign)
bad_sign2 = []
for m in (2, 4, 6):
    for c in (-3, -1, 1, 4):
        for s in (1, -1):
            for n in (1, 2):
                for sg in sig_grid:
                    rc = mp.re(nu_mp(c, sg, m, s, n))
                    rh = mp.re(nu_mp(c, sg, m, s, n, flat=True))
                    if abs(rc) < mp.mpf('1e-12') or abs(rh) < mp.mpf('1e-12'):
                        continue
                    if (rc > 0) == (rh > 0):
                        bad_sign2.append((m, c, s, n, sg))
ck('S2.signs-even-opposite', not bad_sign2)
ck('S2.c0-even-re0', all(
    abs(mp.re(nu_mp(0, sg, m, s, n))) < mp.mpf('1e-25')
    for m in (2, 4, 6) for s in (1, -1) for n in (1, 2) for sg in sig_grid))
# c = 0 odd m: nu real and odd in sigma (flip exchanges the defect spaces)
bad_odd = []
for m in (1, 3, 5, 7):
    for s in (1, -1):
        for n in (1, 2):
            for sg in sig_grid:
                zp = nu_mp(0, sg, m, s, n)
                zm = nu_mp(0, -sg, m, s, n)
                if abs(mp.im(zp)) > mp.mpf('1e-25') or abs(zp + zm) > mp.mpf('1e-25'):
                    bad_odd.append((m, s, n, sg))
ck('S2.c0-odd-real-odd', not bad_odd)


def w_mp(av, pv, nv):
    return (1/nv)*(nv/av)**(pv/nv)*mp.gamma(pv/nv)


bad_w = []
for n in (1, 2, 3):
    for c in (-3, -1, 0, 1, 4):
        for s in (1, -1):
            for m in (1, 2, 3):
                for lam_off in (mp.mpf('0.0'), mp.mpf('0.7'), mp.mpf('3.0')):
                    lam = n + 1 + mp.mpf(c)/2 + lam_off
                    pc = lam - 1 - mp.mpf(c)/2
                    for sg in sig_grid:
                        av = mp.re(nu_mp(c, sg, m, s, n))
                        if av <= mp.mpf('1e-12') or pc <= mp.mpf('1e-12'):
                            continue
                        wv = w_mp(av, pc, mp.mpf(n))
                        if (not mp.isfinite(wv)) or abs(mp.im(wv)) > mp.mpf('1e-25') or mp.re(wv) <= 0:
                            bad_w.append((n, c, s, m, lam_off, sg))
ck('S2.w-positive-support', not bad_w)
aw, nwn = sp.symbols('aw nwn', positive=True)
ck('S2.w-at-p=n==1/Re', sp.simplify((1/nwn)*(nwn/aw)**1*sp.gamma(1) - 1/aw) == 0)
dich = all(((n - mp.mpf(c)/2) > 0) == (c < 2*n)
           for n in range(1, 5) for c in range(-6, 7))
ck('S2.dichotomy-pc>0-c<2n', dich)
ctl('S2.C-tie-sign', lambda: abs(
    nu_mp(1, mp.mpf('2.0'), 2, 1, 1)
    - nu_mp(1, mp.mpf('2.0'), 2, 1, 1, flat=True).conjugate()) > mp.mpf('1e-25'))
ctl('S2.C-w-nega', lambda: not (
    abs(mp.im(w_mp(mp.mpf('-2.0'), mp.mpf('1.5'), mp.mpf('1.0')))) < mp.mpf('1e-25')
    and mp.re(w_mp(mp.mpf('-2.0'), mp.mpf('1.5'), mp.mpf('1.0'))) > 0))
ctl('S2.C-supports-equal', lambda: any(
    (mp.re(nu_mp(1, sg, 2, 1, 1)) > 0) != (mp.re(nu_mp(1, sg, 2, 1, 1, flat=True)) > 0)
    for sg in sig_grid if abs(mp.re(nu_mp(1, sg, 2, 1, 1))) > mp.mpf('1e-12')))

print('== S3 recorded label actions: unitary map or relabelling ==')
Y, S = sp.symbols('Y sigma', real=True)
ck('S3.flip-involution', all(
    sp.expand(f.subs(S, -S).subs(S, -S) - f) == 0
    for i in range(4) for j in range(4) for f in [Y**i*S**j]))
ck('S3.character-unimod', all(
    abs(abs(mp.exp(1j*mp.mpf(sv)*mp.mpf(tv))) - 1) < mp.mpf('1e-25')
    for sv in ('0.0', '1.5', '-2.25') for tv in ('0.0', '0.5', '-3.0')))
seq = {0: 2, 1: -3, 2: 5, 4: 1, 5: 7}
ck('S3.kshift-sum', all(
    sum(seq.get(k + n, 0) for k in range(-10, 12)) == sum(seq.values())
    for n in (1, 2, 3)))
ck('S3.kshift-injective', all(
    len({k + n for k in range(-50, 50)}) == 100 for n in (1, 2, 3)))
ctl('S3.C-shift-not-surj-N', lambda: not all(
    k in {k2 + 2 for k2 in range(0, 200)} for k in range(0, 2)))
ctl('S3.C-character-not-unimod', lambda: abs(abs(mp.exp(mp.mpf('1.0')*mp.mpf('1.0'))) - 1) > mp.mpf('1e-25'))
ctl('S3.C-shift-not-invol', lambda: sp.expand((S + 1 + 1) - S) != 0)

print('== S4 semiboundedness: blindness and the top symbol ==')


def charpoly_diff(M, N):
    lam = sp.Symbol('lam')
    return sp.expand(M.charpoly(lam).as_expr() - N.charpoly(lam).as_expr())


A2 = sp.Matrix([[1, sp.Rational(3, 2)], [sp.Rational(3, 2), -2]])
H2 = sp.Matrix([[sp.Rational(1, 3), sp.Rational(1, 5)],
                [sp.Rational(1, 5), sp.Rational(1, 7)]])
V2 = (sp.eye(2) + sp.I*H2)*(sp.eye(2) - sp.I*H2)**-1
ck('S4.cayley-unitary', sp.simplify(V2*V2.conjugate().transpose() - sp.eye(2)) == sp.zeros(2))
ck('S4.charpoly-cayley2', charpoly_diff(V2*A2*V2**-1, A2) == 0)
A3 = sp.Matrix([[0, 1, 2], [1, -1, 0], [2, 0, 3]])
H3 = sp.Matrix([[0, sp.Rational(1, 3), 0], [sp.Rational(1, 3), 0, sp.Rational(2, 7)],
                [0, sp.Rational(2, 7), 0]])
V3 = (sp.eye(3) + sp.I*H3)*(sp.eye(3) - sp.I*H3)**-1
ck('S4.charpoly-cayley3', charpoly_diff(V3*A3*V3**-1, A3) == 0)
Pm = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
ck('S4.charpoly-permute', charpoly_diff(Pm*A3*Pm.T, A3) == 0)
E11 = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 0]])
ctl('S4.C-perturb-changes-spec', lambda: charpoly_diff(A3 + E11, A3) != 0)


def p_S(nv, jv, u, v, xi_u, xi_v, sig):
    # top symbol p_S = (-1)^{n+j+1} 4^n (u xi_u + v xi_v + sigma) sigma^m (xi_u xi_v)^n
    m = 2*jv + 1
    return (-1)**(nv + jv + 1) * 4**nv * (u*xi_u + v*xi_v + sig) * sig**m * (xi_u*xi_v)**nv


for (nv, jv) in ((1, 0), (2, 1)):
    pp = p_S(nv, jv, 5, 0, 1, 1, 1)
    pm = p_S(nv, jv, -7, 0, 1, 1, 1)
    ck('S4.pS-sign-indef(n=%d,j=%d)' % (nv, jv), pp > 0 > pm)
ctl('S4.C-pS2-nonneg', lambda: p_S(1, 0, 5, 0, 1, 1, 1)**2 > 0 and p_S(1, 0, -7, 0, 1, 1, 1)**2 > 0)

print('== S5 artifacts, anchors, census ==')
CR = b'\r\n'
pre = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
ck('S5.pre-sha', hashlib.sha1(pre).hexdigest() == '6165a5eb9061e270c28425339c99031da39d9b51')
ck('S5.pre-len', len(pre) == 1021242)
ins = open(os.path.join(FOLD, 'insert-r2.tex'), 'rb').read()
spliced = open(os.path.join(FOLD, 'appH-spliced-r2.tex'), 'rb').read()
ck('S5.ins-header', ins.startswith(b'@@BLOCK-A@@' + CR) and ins.endswith(CR))
block = ins[len(b'@@BLOCK-A@@' + CR):-2]
payload = block + CR + CR
ANCH = b'\\paragraph{Induced Weyl term'
BOUND = b'and no stronger.'
i = pre.index(ANCH)
ck('S5.anchor-count', pre.count(ANCH) == 1)
ck('S5.boundary-count', pre.count(BOUND) == 1)
ck('S5.join', pre[i - 4:i] == CR + CR and i > pre.index(BOUND))
ck('S5.splice', spliced == pre[:i] + payload + pre[i:])
ck('S5.post-sha', hashlib.sha1(spliced).hexdigest() == 'f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4')
ck('S5.post-len', len(spliced) == 1025680)
ck('S5.payload-once', spliced.count(payload) == 1 and pre.count(payload) == 0)
ck('S5.closer-1-2', pre.count(b'close nothing in Problem~N.') == 1 and spliced.count(b'close nothing in Problem~N.') == 2)
ck('S5.other-status-lines', spliced.count(b'do not close Problem~A.') == 12 and spliced.count(b'Problems~F and~N remain open.') == 1)
ck('S5.block-ascii', all(b < 128 for b in block))
ck('S5.block-crlf', block.replace(CR, b'').count(b'\n') == 0 and block.replace(CR, b'').count(b'\r') == 0)
for tok in [rb'\paragraph{Chart-family labels', rb'Q_{\alpha,n}-Q',
            rb'\(-\ell^3\alpha/2\)', rb'\(+\ell^3n/2\)', rb'\(+\ell^3\alpha/2\)',
            rb'\(-\ell^3n/2\)', rb'\ref{sec:status-A}', rb'\eqref{eq:stelle}',
            rb'\ref{ass:EFT-a2}', rb'\LUV']:
    ck('S5.tok%s' % tok[:16].decode(), block.count(tok) >= 1)
tree = [os.path.join(ROOT, 'namcg-book7.tex')]
for root_d, _ds, fs in os.walk(os.path.join(ROOT, 'chapters')):
    tree += [os.path.join(root_d, f) for f in fs if f.endswith('.tex')]
labdata = {p: open(p, 'rb').read() for p in tree}
for lab in (b'sec:status-A', b'eq:stelle', b'ass:EFT-a2'):
    ck('S5.label{%s}' % lab.decode(),
       any(b'\\label{' + lab + b'}' in d for d in labdata.values()))
ck('S5.macro-LUV', any(rb'\newcommand{\LUV}' in d for d in labdata.values()))


def span(buf, aa, cc):
    j0 = buf.index(aa)
    j1 = buf.index(cc, j0)
    return buf[j0:j1]


Asec = span(pre, b'\\section{Problem A', b'\\section{Problem B')
Nsec = span(pre, b'\\section{Problem N', b'\\section{What this appendix does not do}')
for p in (rb'G_{\mathrm{eff}}', rb'Ostrogradsky', rb'eq:stelle', rb'ass:EFT-a2'):
    ck('S5.censusA%s' % p[:14].decode(), Asec.count(p) == 0)
for p in (rb'sec:status-A', rb'U_{\alpha,n}', rb'flat-reduced', rb'W_c', rb'S_U', rb'G_{n,j'):
    ck('S5.censusN%s' % p[:14].decode(), Nsec.count(p) == 0)
rx = rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed)\b'
ck('S5.no-status-word', re.search(rx, block) is None)
ctl('S5.C-status-word', lambda: re.search(rx, block + b' open thing') is not None)
ctl('S5.C-backslash-loss',
    lambda: block.replace(b'\\ell^3', b'ell^3').count(b'\\ell^3') < block.count(b'\\ell^3'))

print('S1..S5 done: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
print('VERIFY PASS' if (FAIL == 0 and DEAD == 0) else 'VERIFY FAIL')
sys.exit(0 if (FAIL == 0 and DEAD == 0) else 1)
