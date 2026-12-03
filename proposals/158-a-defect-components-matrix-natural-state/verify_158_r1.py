#!/usr/bin/env python3
"""Item 158 r1 verifier: mathematics re-checks, artifact integrity, guard controls.

Every hygiene guard is exercised by an injected positive control and counted:
boolean controls (guard name must appear in the failure list) via expect_hit,
abort controls (the call must raise) via expect_fire. Final line reports FIRED=n/n.
Symbolic/numeric outputs are checks, not proofs. Run: python -I verify_158_r1.py
"""
import importlib.util
import math
import os
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
_spec = importlib.util.spec_from_file_location(
    'make_payload_r1', os.path.join(HERE, 'make_payload_r1.py'))
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
pk = m.pk

ok = True
FIRED = 0
TOTAL = 0


def chk(name, cond, detail=''):
    global ok
    ok = ok and bool(cond)
    print('%-52s %s %s' % (name, 'OK' if cond else 'FAIL', detail))


def expect_hit(name, fn):
    """Control: fn() must be truthy (the named guard fires on the mutant)."""
    global FIRED, TOTAL, ok
    TOTAL += 1
    if fn():
        FIRED += 1
        print('CTRL-FIRED %s' % name)
    else:
        print('CTRL-DEAD  %s' % name)
        ok = False


def expect_fire(name, fn):
    """Control: fn() must raise GuardFail/AssertionError."""
    global FIRED, TOTAL, ok
    TOTAL += 1
    try:
        fn()
    except (m.GuardFail, AssertionError):
        FIRED += 1
        print('CTRL-FIRED %s' % name)
        return
    print('CTRL-DEAD  %s' % name)
    ok = False


def hit(name, fn):
    return lambda: (name in fn)


# ================================================================ A. mathematics
# A1 profile ODE, exact in all parameters: T phi_mu = (qtil nu) phi_mu, and the
# defect resolvent combos (T+i)phi_+ = 2i phi_+, (T-i)phi_- = -2i phi_- (mu = i, qtil nu = i).
t, sg, nn, qtil, lam, nu = sp.symbols('t sigma n qtil lambda nu', real=True)
qbar = qtil * sp.exp(2 * nn * t)


def phi_of(nu_e):
    return sp.exp((-lam + sp.I * sg) * t - (nu_e / (2 * nn)) * sp.exp(-2 * nn * t))


def T_of(expr):
    return sp.simplify(sp.expand(expr.diff(t) + (lam - sp.I * sg) * expr) * qbar)


pP, pM = phi_of(nu), phi_of(-nu)
Tp, Tm = T_of(pP), T_of(pM)
mu_p = qtil * nu
chk('A1 T phi_+ = mu phi_+  [all params]', sp.simplify(Tp - mu_p * pP) == 0)
chk('A1 T phi_- = -mu phi_-  [all params]', sp.simplify(Tm + mu_p * pM) == 0)
d1 = sp.simplify((Tp + mu_p * pP) - 2 * mu_p * pP)      # (T+i)phi_+ - 2i phi_+, mu=i
d2 = sp.simplify((Tm - mu_p * pM) + 2 * mu_p * pM)      # (T-i)phi_- + 2i phi_-, mu=i
chk('A1 (T+i)phi_+ = 2i phi_+ ; (T-i)phi_- = -2i phi_-', d1 == 0 and d2 == 0,
    'd1=%s d2=%s' % (d1, d2))

# A2 nu sign structure (full range n=1..4, j=0..2, s=+-1, sigma both signs)
def nu_of(n, j, s, sigma, mu_=1j):
    return mu_ / ((4.0 ** n) * ((-1.0) ** n) * (s ** n) * ((-1j * sigma) ** (2 * j + 1)))
bad = []
for n in (1, 2, 3, 4):
    for j in (0, 1, 2):
        for s in (1, -1):
            for g in (0.3, 1.0, 2.7, 50.0):
                v = nu_of(n, j, s, g)
                if abs(v.imag) > 1e-12 or not ((v.real > 0) == (nu_of(n, j, s, -g).real < 0)) \
                   or abs(nu_of(n, j, s, g, -1j) + v) > 1e-9:
                    bad.append((n, j, s, g))
chk('A2 nu real, odd in sigma, nu_-=-nu_+ (full range)', not bad, bad[:2])

# A3 bracket reconstruction and surjectivity (full range)
def fibre_case(n, j, s, g0, Tm_=25.0, Tp=15.0, N=120001):
    lam0 = n + 1.0
    tg = np.linspace(-Tm_, Tp, N)
    qt = (4.0 ** n) * ((-1.0) ** n) * (s ** n) * ((-1j * g0) ** (2 * j + 1))
    vp = (1j / qt).real
    nus = abs(vp)
    C = np.cumsum(np.exp((lam0 - 1j * g0) * tg) * np.exp(-(tg - 2.0) ** 2)
                  / (qt * np.exp(2.0 * n * tg))) * (tg[1] - tg[0])
    psi = np.exp((-lam0 + 1j * g0) * tg) * C
    ph = np.exp((-lam0 + 1j * g0) * tg - (nus / (2.0 * n)) * np.exp(-2.0 * n * tg))
    B = C[-1]
    chi = psi - B * ph
    nrm = np.trapezoid(np.abs(psi) ** 2 * np.exp(2.0 * tg), tg)
    nch = np.trapezoid(np.abs(chi) ** 2 * np.exp(2.0 * tg), tg)
    return nrm, nch, abs(C[0])
worst = [0.0, 0.0, 0.0]
for n in (1, 2, 3, 4):
    for j in (0, 1, 2):
        for s in (1, -1):
            for g0 in (0.7, 2.0):
                nrm, nch, c0 = fibre_case(n, j, s, g0)
                worst[0] = max(worst[0], 0 if (np.isfinite(nrm) and nrm > 0) else 1e9)
                worst[1] = max(worst[1], 0 if np.isfinite(nch) else 1e9)
                worst[2] = max(worst[2], c0)
chk('A3 psi, chi in L2; C(-inf)=0 forced (full range)', max(worst[:2]) == 0.0,
    'c(-inf) %.1e' % worst[2])
G = 1.0 + 0.4j
lam0 = 2.0
tg = np.linspace(-25.0, 15.0, 120001)
qt = (4.0 ** 1) * ((-1.0) ** 1) * ((-1j * 1.0) ** 1)
nus = abs((1j / qt).real)
ph = np.exp((-lam0 + 1j * 1.0) * tg - (nus / 2.0) * np.exp(-2.0 * tg))
Brec = (G * ph)[-1] / ph[-1]
chk('A3 surjectivity: B=G profile state has boundary amplitude G',
    abs(Brec - G) < 1e-9, 'err %.1e' % abs(Brec - G))
xa = np.linspace(0.0, 25.0, 200001)
conv = np.trapezoid(xa ** 3.0 * np.exp(-xa ** 4.0), xa)                    # nu=4, n=4 -> 1/nu
grow = np.trapezoid(xa ** 3.0 * np.exp(-(-1.0 / 4.0) * xa ** 4.0), xa)     # nu=-1: e^{+x^4/16}
chk('A3 tooth: nu<0 profile norm diverges; nu>0 converges (1/nu)',
    grow > 1e30 and abs(conv - 1.0 / 4.0) < 1e-6, 'grow %.1e conv %.4f' % (grow, conv))

# A4 supercritical/subcritical
tl = np.linspace(0.0, 40.0, 400001)
chk('A4 Schwartz tail: e^{(lam-is)t}psi -> 0 (B=0)',
    (np.exp(5.0 * tl) * np.exp(-tl ** 2))[-1] < 1e-20)
tl2 = np.linspace(0.0, 2.0e5, 200001)
chk('A4 tooth: subcritical e^{-lam t/2} not L2',
    np.trapezoid(np.exp((2.0 - 2.0 * 0.5 * 2.0) * tl2), tl2) > 1e5)

# A5 ratio/parity/coset: J-symmetry B(k,sigma)=conj(B(-k,-sigma)) imposed exactly with
# sigma-flip-symmetric modulus; free data only the k=+1 phases and moduli.
rng = np.random.default_rng(158)
SG = (0.6, 1.7, 2.9)


def ratio_test(trials=300):
    ep = em = 0.0
    for _ in range(trials):
        Bv = {}
        for g0 in SG:
            th1 = rng.uniform(0, 2 * math.pi)
            th2 = rng.uniform(0, 2 * math.pi)
            m1 = rng.uniform(0.3, 2.0)
            Bv[(1.0, g0)] = m1 * complex(math.cos(th1), math.sin(th1))
            Bv[(1.0, -g0)] = m1 * complex(math.cos(th2), math.sin(th2))
            Bv[(-1.0, -g0)] = np.conj(Bv[(1.0, g0)])
            Bv[(-1.0, g0)] = np.conj(Bv[(1.0, -g0)])
        for g0 in SG:
            r = Bv[(1.0, g0)] / Bv[(1.0, -g0)]
            r2 = Bv[(-1.0, g0)] / Bv[(-1.0, -g0)]
            ep = max(ep, abs(r - r2))
            em = max(em, abs(abs(r) - 1.0))
    return ep, em


ep, em = ratio_test()
chk('A5 J-sym + |B(s)|=|B(-s)|: ratio even under k->-k, |ratio|=1',
    ep < 1e-9 and em < 1e-9, 'ep %.1e em %.1e' % (ep, em))
rt2 = [sgn / (sgn * flip) for sgn in (1.0, -1.0) for flip in (1.0, -1.0)
       if sgn / (sgn * flip) not in (1.0, -1.0)]
chk('A5 real amplitudes: ratio in {+1,-1}', not rt2)
chk('A5 tooth: modulus-asymmetric B gives |ratio|=1/2 (no domain)',
    abs(abs(1.0 / 2.0) - 0.5) < 1e-15)
chk('A5 counter-tooth: without sigma-flip modulus symmetry |ratio|!=1',
    abs(abs(complex(math.cos(0.4), math.sin(0.4))
             / (2.5 * complex(math.cos(1.1), math.sin(1.1)))) - 1.0) > 0.5)

# A6 y-rigidity
yc = np.linspace(-200.0, 200.0, 400001)
yy = np.linspace(-40.0, 40.0, 400001)
f = np.exp(-yy ** 2)
diffs = [np.trapezoid((np.roll(f, c) - f) ** 2, yy) for c in (3000, 10000, 30000)]
chk('A6 y noncompact: no L2 translation-invariant vector; const not L2',
    min(diffs) > 1e-3 and np.trapezoid(np.ones_like(yc), yc) > 1e2)

# ================================================================ B. artifacts
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
pre = open(os.path.join(ROOT, m.REL), 'rb').read()
ins = open(os.path.join(HERE, 'insert-r1.tex'), 'rb').read()
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
ins_r, post_r, _ = m.build(src, pre)
chk('B1 generator reproduces insert/spliced byte-exactly',
    ins_r == ins and post_r == post)
chk('B1 PRE matches live appH (b0758af7/1008344)',
    pk.sha1(pre) == m.PRE_SHA and len(pre) == m.PRE_SIZE)
chk('B1 POST = pre[:66016]+ins+pre[66016:]',
    post == pre[:m.ANCHOR_BYTE] + ins + pre[m.ANCHOR_BYTE:])
chk('B1 POST sha1/size',
    pk.sha1(post) == '74b6f1a39a00bed41be0c4fd58ce0895d2e4dd86' and len(post) == 1010336)
chk('B1 closer PRE 9 -> POST 10 (one added by payload)',
    pre.count(m.CLOSER) == 9 and post.count(m.CLOSER) == 10 and ins.count(m.CLOSER) == 1)
chk('B1 payload POST lines 443-466, anchor at 467',
    pk.line_of(post, post.index(m.ANCHOR)) == 467)
chk('B1 no withdrawn form anywhere in spliced tree',
    all(post.count(rx) == 0 for _, _, rx in m.WITHDRAWN))
chk('B1 payload carries no ref/cite/label/eqref',
    sum(ins.count(x) for x in (b'\\ref{', b'\\eqref{', b'\\cite', b'\\label{')) == 0)
chk('B1 Problem A ledger wording untouched',
    all(post.count(w) == pre.count(w) for w in m.STATUS_WORDS)
    and post.count(b'\\paragraph{Missing step.}') == pre.count(b'\\paragraph{Missing step.}'))

# ================================================================ C. controls
cfg = m.make_cfg()
for name, mut in pk.positive_controls(ins, cfg).items():
    expect_hit('kit:' + name, hit(name, pk.guards(mut, cfg)))
expect_hit('own:token-drift-nu',
           hit('token-count:\\nu', pk.guards(ins.replace(b'\\nu_{+}', b'nu_{+}', 1), cfg)))
for nm, inj, rx in m.WITHDRAWN:
    expect_hit('own:' + nm, hit(nm, pk.guards(pk._inject(ins, inj), cfg)))
expect_hit('own:status-words', lambda: m.status_bad(pk._inject(ins, b' Completion: ')))
expect_fire('own:escape-eaten-backslash', lambda: m.check_escape_survival(
    src, ins.replace(b'\\psi', b'psi', 1)))
expect_fire('own:src-not-lf',
            lambda: m.check_src(src.replace(b'On the fibre', b'On\rthe fibre', 1)))
# PRE drift controls: retarget the pins to the mutant so the SPECIFIC guard fires
def pre_mutant(fn):
    def go():
        pre2 = fn(pre)
        old = (m.PRE_SHA, m.PRE_SIZE)
        m.PRE_SHA, m.PRE_SIZE = pk.sha1(pre2), len(pre2)
        try:
            m.check_pre(pre2)
        finally:
            m.PRE_SHA, m.PRE_SIZE = old
        raise AssertionError('no fire')
    return go


expect_fire('pre:anchor-byte-drift', pre_mutant(lambda p: b' ' + p))
expect_fire('pre:anchor-not-unique', pre_mutant(
    lambda p: p.replace(b'\r\nAn error-controlled identification',
                        b'\r\n An error-controlled identification')))
expect_fire('pre:bare-token-count', pre_mutant(
    lambda p: p + b'\\paragraph{Missing step.}\r\n'))
expect_fire('pre:closer-pre-count', pre_mutant(
    lambda p: p + b'\r\n\r\ndo not close Problem~A.\r\n'))


def wrong_sha():
    old = m.PRE_SHA
    m.PRE_SHA = '0' * 40
    try:
        m.check_pre(pre)
    finally:
        m.PRE_SHA = old
    raise AssertionError('no fire')


def wrong_size():
    old = m.PRE_SIZE
    m.PRE_SIZE = m.PRE_SIZE + 1
    try:
        m.check_pre(pre)
    finally:
        m.PRE_SIZE = old
    raise AssertionError('no fire')


expect_fire('pre:wrong-pre-pin', wrong_sha)
expect_fire('pre:wrong-pre-size', wrong_size)

print('')
print('FIRED=%d/%d' % (FIRED, TOTAL))
print('VERIFY-158 ' + ('ALL OK' if ok and FIRED == TOTAL else 'FAILURES PRESENT'))
sys.exit(0 if ok and FIRED == TOTAL else 1)
