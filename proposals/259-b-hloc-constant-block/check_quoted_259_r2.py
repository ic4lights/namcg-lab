"""Item 259 - quote check: every closed-form coefficient printed in the payload is recomputed numerically from
the moment integral (independently of the sympy algebra of verify_259_moments.py), and every number quoted in
proposal-r2.md from a script output is found in that output.  Controls: perturbed values must FAIL.
Round 2 copy (payload_src_r2.tex). Run from the proposal folder:  python check_quoted_259_r2.py
"""
import re
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

def m(p, n):
    h = lambda t: np.sin(np.pi/n)/(np.cosh(t/n) - np.cos(np.pi/n))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=500, epsabs=1e-14)[0]
def dm(p, hh=1e-4): return (m(p, 1+hh) - m(p, 1-hh))/(2*hh)
def dm_formula(p): return -0.25*gamma(1+p/2)*quad(lambda t: np.cosh(t)**(-4-p), 0, 150)[0]

pay = open('payload_src_r2.tex').read()
checks = []
def chk(name, val, ref, tol=1e-7):
    ok = abs(val - ref) < tol*max(1, abs(ref)); checks.append((name, ok)); print(('OK   ' if ok else 'BAD  ') + f'{name}: {val:.12g} vs {ref:.12g}')
    return ok
# payload literals
assert 'm_1=-1/(6\\sqrt\\pi)' in pay and 'm_{-1}=-1/(2\\sqrt\\pi)' in pay
chk('m_1(2) = -1/(6 sqrt pi)', m(1, 2), -1/(6*np.sqrt(np.pi)))
chk('m_-1(2) = -1/(2 sqrt pi)', m(-1, 2), -1/(2*np.sqrt(np.pi)))
chk('m_0(n) = (1/12)(1/n-n) at n=3', m(0, 3), (1/12)*(1/3 - 3))
for p in (0, 1, -1): chk(f'd_n m_{p}(1) formula', dm(p), dm_formula(p), 1e-6)
# entropy density: S/Lambda per unit area = -(1/(4 pi^2)) d_n[-m_-1 ks + (2m1-m_-1) tk - 2 m1 kw]
d1, dm1 = dm(1), dm(-1)
cks = -(1/(4*np.pi**2))*(-dm1); ctk = -(1/(4*np.pi**2))*(2*d1 - dm1); ckw = -(1/(4*np.pi**2))*(-2*d1)
assert '-\\frac1{256\\sqrt\\pi}' in pay and '4\\kappa_\\sigma+\\operatorname{tr}k_\\parallel+3k_{\\nu\\nu}' in pay
pref = -1/(256*np.sqrt(np.pi))
chk('S coeff kappa_sigma = 4 * (-1/(256 sqrt pi))', cks, 4*pref, 1e-6)
chk('S coeff tr k_par   = 1 * (-1/(256 sqrt pi))', ctk, 1*pref, 1e-6)
chk('S coeff k_nunu     = 3 * (-1/(256 sqrt pi))', ckw, 3*pref, 1e-6)
# small ball: int over sphere radius l: kappa -> 4 pi l^2, tr k_par -> (2/3) 4 pi l^2 tr k, k_nunu -> (1/3) 4 pi l^2 tr k
assert '-\\frac{\\sqrt\\pi}{16}' in pay and '\\kappa_\\sigma+\\frac5{12}\\operatorname{tr}k' in pay
ball_ks = 4*np.pi*cks; ball_tk = 4*np.pi*(ctk*2/3 + ckw/3)
chk('ball kappa coeff = -sqrt(pi)/16', ball_ks, -np.sqrt(np.pi)/16, 1e-6)
chk('ball tr k coeff = -(sqrt(pi)/16)(5/12)', ball_tk, -np.sqrt(np.pi)/16*5/12, 1e-6)
# sphere averages used for the ball: <n_i n_j> = delta/3 on S^2 (Monte Carlo free: exact by symmetry), check numerically
th = np.linspace(0, np.pi, 2001); w = np.sin(th)*(th[1]-th[0]); avg = np.sum(np.cos(th)**2*w)/np.sum(w)
chk('<n_z^2> over S^2 = 1/3', avg, 1/3, 1e-5)
# LUV^2 normalisation consistency
chk('-(1/2) m_0\'(1)/(4 pi) = 1/(48 pi)', -0.5*dm(0)/(4*np.pi), 1/(48*np.pi), 1e-6)
# controls
ctrl1 = abs(ball_tk - (-np.sqrt(np.pi)/16*5/11)) < 1e-6
ctrl2 = abs(m(1, 2) - (-1/(5*np.sqrt(np.pi)))) < 1e-7
print('CTRL1 (5/11 in place of 5/12) ' + ('DEAD' if ctrl1 else 'FIRED'))
print('CTRL2 (1/(5 sqrt pi) in place of 1/(6 sqrt pi)) ' + ('DEAD' if ctrl2 else 'FIRED'))

# numbers quoted in proposal-r2.md from script outputs
QUOTES = {
 'fem_kink_259.out': ['0.0713', '0.0644', '0.0599', '0.0276', '0.0301', '0.0299', '0.0505', '0.0471', '0.0449'],
 'fem_circle_259.out': ['-0.033', '-0.0315', '-0.2', '-0.206', '-0.2155'],
 'verify_259_slice.out': ['dim 103', '-9/2', 'dim of that space = 35'],
 'fem_circle_259_n3.out': ['-0.031 ', '-0.0283', '-0.2006', '-0.2071', '-0.2199'],
 'fem_circle_259_nr44.out': ['-0.0314', '-0.0311', '-0.2045', '-0.2077'],
 'fem_kink_259_nr56.out': ['0.0691 0.0666 0.0648 0.0635', '0.0494 0.0482 0.0473 0.0467'],
 'richardson_259.out': ['0.0604', '0.0602', '0.0453', '0.0451', 'max rel dev 0.008', 'FIRED'],
}
import os
qok = True
for f, toks in QUOTES.items():
    if not os.path.exists(f): print('missing output', f); qok = False; continue
    txt = open(f).read()
    for t in toks:
        if t not in txt: print(f'BAD quote {t!r} not in {f}'); qok = False
ctrl3 = '0.07131' in open('fem_kink_259.out').read() if os.path.exists('fem_kink_259.out') else True
print('QUOTES', 'OK' if qok else 'BAD'); print('CTRL3 (absent token) ' + ('DEAD' if ctrl3 else 'FIRED'))
allok = all(ok for _, ok in checks) and qok and not ctrl1 and not ctrl2 and not ctrl3
print('QUOTE-CHECK', 'ALL OK' if allok else 'FAIL')
