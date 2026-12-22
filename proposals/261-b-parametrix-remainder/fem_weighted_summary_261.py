"""Item 261 - analysis of fem_weighted_261 output: remainders of weighted relative traces after the s^{-1} and s^{-1/2}
terms, with teeth.  For F-observables r_X(s) = TOT_X - REF_X, for G-observables r_X(s) = s (TOT_X - REF_X)
(the first-variation formula carries the prefactor s for D).  REF_X = same-mesh flat-cone weighted trace times the mode
sum, whose continuum expansion is c_{-1}/s + c_{-1/2}/sqrt(s) + O(1) with exactly the frozen (item 259/260)
coefficients, so the lemma predicts r_X = O(1).
Growth exponent p_X: least-squares slope of log|r_X| against -log s over s in [0.01, 0.04]:
   O(1) (or log)  -> p < 0.3 ;  an s^{-1/2} term -> p ~ 0.5 ;  an s^{-1} term -> p ~ 1.
TEETH (must fail the bound): T1 F_abst without its frozen kink term (r = TOT); T2 s G_kdelta without its frozen kink
term (r = s TOT); T3 F_one with a 10% wrong area (r = TOT - 1.1 REF); T4 s G_delta without the q_n = 0 cancellation
of the reference replaced by its uncancelled radial half (r = s (TOT - REF + REF_rr-proxy)) - implemented as
r = s TOT_delta, the raw mesh value, which carries the lattice s^{-1} term.
Run: python fem_weighted_summary_261.py fem_weighted_261_n2_nr24.json [more.json ...]
"""
import sys, json
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

def mom(p, nn):
    h = lambda t: np.sin(np.pi/nn)/(np.cosh(t/nn) - np.cos(np.pi/nn))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]

def slope(s, r):
    r = np.abs(np.asarray(r)) + 1e-300
    return np.polyfit(-np.log(s), np.log(r), 1)[0]

allok = True
for fn in sys.argv[1:]:
    d = json.load(open(fn)); s = np.array(d['s']); n = d['n']
    T = {k: np.array(v) for k, v in d['TOT'].items()}; R = {k: np.array(v) for k, v in d['REF'].items()}
    FL = {k: np.array(v) for k, v in d['flat'].items()}
    m0, m1, mm1 = (1/12)*(1/n - n), mom(1, n), mom(-1, n)
    print(f"== {fn}: n={n} NR={d['nr']} NTH={d['nth']} L<={d['L']}")
    print("s:", s)
    print("lattice factors (flat mesh / exact): F_one", np.round(FL['F_one']/m0, 4),
          " F_abst", np.round(FL['F_abst']/((2/np.pi)*m1*np.sqrt(s)), 4),
          " sG_kdelta", np.round(s*FL['G_kdelta']/((1/np.pi)*(mm1 - m1)*np.sqrt(s)), 4))
    rem = {}
    for k in ('F_one', 'F_u', 'F_abst', 'F_u2'):
        rem[k] = T[k] - R[k]
    for k in ('G_delta', 'G_tl', 'G_off', 'G_kdelta'):
        rem[k] = s*(T[k] - R[k])
    scale = abs(m0)/s                                   # size of the leading term (per A_G/(4 pi) = R^2 = 1)
    ok = {}
    for k, r in rem.items():
        p = slope(s, r)
        small = np.max(np.abs(r)) < 0.02*np.max(scale)
        print(f"  remainder {k:9s}: {np.round(r, 5)}   growth exponent p = {p:+.3f}   max|r|/(|m0|/s_min) = {np.max(np.abs(r))/np.max(scale):.4f}")
        ok[f'{k}: remainder O(1) (p < 0.3 or negligible)'] = (p < 0.3) or small
    teeth = {'T1 F_abst without kink term': T['F_abst'], 'T2 s G_kdelta without kink term': s*T['G_kdelta'],
             'T3 F_one with 10% wrong area': T['F_one'] - 1.1*R['F_one'], 'T4 raw s G_delta (no reference)': s*T['G_delta']}
    for k, r in teeth.items():
        p = slope(s, r)
        print(f"  TOOTH {k:34s}: p = {p:+.3f}  (must be >= 0.4)")
        ok[f'CTRL {k} fires (p >= 0.4)'] = p >= 0.4
    # kink coefficients on the curved edge: (TOT)*sqrt(s) for the kinked weight vs lattice-corrected frozen prediction
    kF = T['F_abst']*np.sqrt(s)/(FL['F_abst']/((2/np.pi)*m1*np.sqrt(s)))
    kG = s*T['G_kdelta']*np.sqrt(s)/(s*FL['G_kdelta']/((1/np.pi)*(mm1 - m1)*np.sqrt(s)))
    print("  F_abst sqrt(s)/lattice  :", np.round(kF, 4), " frozen (2/pi) m_1 =", round((2/np.pi)*m1, 5))
    print("  sG_kdelta sqrt(s)/latt. :", np.round(kG, 4), " frozen (1/pi)(m_-1 - m_1) =", round((1/np.pi)*(mm1 - m1), 5))
    ok['kink coefficient F_abst within 10% of frozen at s >= 0.015'] = np.all(np.abs(kF[1:]/((2/np.pi)*m1) - 1) < 0.10)
    ok['kink coefficient sG_kdelta within 10% of frozen at s >= 0.015'] = np.all(np.abs(kG[1:]/((1/np.pi)*(mm1 - m1)) - 1) < 0.10)
    for k, v in ok.items(): print(('  PASS ' if v else '  FAIL ') + k)
    allok = allok and all(ok.values())
print('ALL', 'PASS' if allok else 'FAIL')
