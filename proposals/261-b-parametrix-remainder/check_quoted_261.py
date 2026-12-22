"""Item 261 - quote check: every number quoted in proposal-r1.md from the numerics is recomputed from the saved outputs.
QUOTES maps a label to (quoted value, recomputation, tolerance).  CTRL1: a perturbed quote must FAIL.  CTRL2: the
payload contains no decimal number.  CTRL3: the payload's integer/fraction tokens are exactly the derived set
(exponents of the scaling lemma, 1/12, 4 pi, k >= -1), and an injected foreign number is detected.
Run (from the proposal folder): python check_quoted_261.py
"""
import json, re
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

def mom(p, nn):
    h = lambda t: np.sin(np.pi/nn)/(np.cosh(t/nn) - np.cos(np.pi/nn))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]
def slope(s, r): return np.polyfit(-np.log(s), np.log(np.abs(np.asarray(r)) + 1e-300), 1)[0]

def wsum(fn):
    d = json.load(open(fn)); s = np.array(d['s']); n = d['n']
    T = {k: np.array(v) for k, v in d['TOT'].items()}; R = {k: np.array(v) for k, v in d['REF'].items()}
    FL = {k: np.array(v) for k, v in d['flat'].items()}
    m0, m1, mm1 = (1/12)*(1/n - n), mom(1, n), mom(-1, n)
    out = {}
    for k in ('F_one', 'F_u', 'F_abst'): out['p_'+k] = slope(s, T[k] - R[k])
    for k in ('G_delta', 'G_kdelta'): out['p_'+k] = slope(s, s*(T[k] - R[k]))
    out['p_T1'] = slope(s, T['F_abst']); out['p_T2'] = slope(s, s*T['G_kdelta'])
    out['p_T3'] = slope(s, T['F_one'] - 1.1*R['F_one']); out['p_T4'] = slope(s, s*T['G_delta'])
    kF = T['F_abst']*np.sqrt(s)/(FL['F_abst']/((2/np.pi)*m1*np.sqrt(s)))
    kG = s*T['G_kdelta']*np.sqrt(s)/(s*FL['G_kdelta']/((1/np.pi)*(mm1 - m1)*np.sqrt(s)))
    out['kF_mean'] = kF.mean(); out['kG_mean'] = kG.mean()
    out['kF_pred'] = (2/np.pi)*m1; out['kG_pred'] = (1/np.pi)*(mm1 - m1)
    out['lat_F_one_s001'] = FL['F_one'][0]/m0
    out['rem_F_one_s001'] = (T['F_one'] - R['F_one'])[0]
    return out
def dsum(fn, tooth):
    d = json.load(open(fn)); s = np.array(d['s']); dT, dR = np.array(d['dT']), np.array(d['dR'])
    return slope(s, d['rem2']), slope(s, dT - dR if tooth == 'kink' else dT)

w2 = wsum('fem_weighted_261_n2_nr24.json'); w3 = wsum('fem_weighted_261_n3_nr20.json')
ps, pts = dsum('fem_deriv_261_smooth_nr32.json', 'area'); pk_, ptk = dsum('fem_deriv_261_kinkb_nr32.json', 'kink')
QUOTES = {
    'n2 p F_one': (-0.035, w2['p_F_one'], 0.0015), 'n2 p F_u': (0.137, w2['p_F_u'], 0.0015),
    'n2 p F_abst': (-0.524, w2['p_F_abst'], 0.0015), 'n2 p G_delta': (0.013, w2['p_G_delta'], 0.0015),
    'n2 p G_kdelta': (-0.174, w2['p_G_kdelta'], 0.0015),
    'n2 tooth T1': (0.558, w2['p_T1'], 0.0015), 'n2 tooth T2': (0.543, w2['p_T2'], 0.0015),
    'n2 tooth T3': (0.989, w2['p_T3'], 0.0015), 'n2 tooth T4': (1.402, w2['p_T4'], 0.0015),
    'n3 tooth T1': (0.577, w3['p_T1'], 0.0015), 'n3 tooth T2': (0.557, w3['p_T2'], 0.0015),
    'n3 tooth T3': (1.018, w3['p_T3'], 0.0015), 'n3 tooth T4': (1.388, w3['p_T4'], 0.0015),
    'n2 kink F mean': (-0.0599, w2['kF_mean'], 0.00006), 'n2 kink F pred': (-0.05986, w2['kF_pred'], 0.000006),
    'n2 kink G mean': (-0.0605, w2['kG_mean'], 0.00006),
    'n3 kink F mean': (-0.1055, w3['kF_mean'], 0.00006), 'n3 kink F pred': (-0.10556, w3['kF_pred'], 0.000006),
    'n3 kink G mean': (-0.1112, w3['kG_mean'], 0.00006), 'n3 kink G pred': (-0.11009, w3['kG_pred'], 0.000006),
    'n2 lattice F_one s=0.01': (1.21, w2['lat_F_one_s001'], 0.006), 'n2 rem F_one s=0.01': (0.046, w2['rem_F_one_s001'], 0.0006),
    'deriv smooth p rem2': (0.058, ps, 0.0015), 'deriv smooth tooth': (1.051, pts, 0.0015),
    'deriv kinkb p rem2': (-0.489, pk_, 0.0015), 'deriv kinkb tooth': (0.509, ptk, 0.0015),
}
ok = True
for k, (q, v, tol) in QUOTES.items():
    good = abs(q - v) <= tol; ok = ok and good
    print(f"{'OK ' if good else 'BAD'} {k:26s} quoted {q:+.5f} recomputed {v:+.5f}")
# CTRL1: a perturbed quote must fail
q, v, tol = QUOTES['n2 tooth T1']
ctrl1 = abs((q + 0.01) - v) > tol
print('CTRL1 perturbed quote detected:', ctrl1)
# CTRL2/3: payload numbers
pay = open('payload_src_r1.tex', encoding='utf-8').read()
dec = re.findall(r'(?<![A-Za-z_\\{])\d+\.\d+', pay)
print('CTRL2 payload decimals:', dec)
toks = sorted(set(re.findall(r'(?<![A-Za-z\\])\d+', re.sub(r'\\ref\{[^}]*\}|\\cite\{[^}]*\}', '', pay))))
ALLOWED = {'0', '1', '2', '3', '4', '12'}   # exponents s^{-1},s^{-2},s^{-3},s^{-1/2},(k-2)/2,s^0, k>=-1, 1/12, 4pi, R^4, M_n
print('CTRL3 payload integer tokens:', toks, ' allowed:', sorted(ALLOWED))
inj = set(re.findall(r'(?<![A-Za-z\\])\d+', pay + ' 17 '))
ctrl3 = not inj <= ALLOWED
print('CTRL3 injected foreign integer detected:', ctrl3)
ok = ok and ctrl1 and dec == [] and set(toks) <= ALLOWED and ctrl3
print('QUOTE-CHECK', 'ALL OK' if ok else 'FAIL')
