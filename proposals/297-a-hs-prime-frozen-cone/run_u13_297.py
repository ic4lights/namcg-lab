"""Package 297 r2: provenance for 'thirteen values of beta' (R3).  Recomputes u(beta)=d/dn Upsilon_n|_{n=1} by the
cone297 quadrature at the four r1 values not recorded in run_cone297.out / verify_297.out (0.3, 1, 2, 4), and
lists all thirteen with the closed form.  Run: python run_u13_297.py  (about 30 s)."""
from multiprocessing import Pool
from cone297 import u_ent, u_conj

NEW = (0.3, 1.0, 2.0, 4.0)
RECORDED = {0.05: 'C4', 0.5: 'C4', 1.5: 'C4', 2.5: 'C4', 3.0: 'C4', 6.0: 'C4', 0.7: 'B1', 2.2: 'B1', 4.5: 'B1'}

if __name__ == '__main__':
    with Pool(4) as p:
        vals = p.map(u_ent, NEW)
    bad = 0
    for b, v in zip(NEW, vals):
        d = abs(v - u_conj(b))
        ok = d < 1e-12
        bad += not ok
        print('%s u(%.2f) quadrature %.15e closed %.15e |diff| %.1e' % ('PASS' if ok else 'FAIL', b, v, u_conj(b), d))
    # teeth: a 1e-3 relative change of the closed form must fail the same threshold
    teeth = all(abs(v - 1.001 * u_conj(b)) > 1e-12 for b, v in zip(NEW, vals))
    print('CTRL-%s threshold-teeth' % ('FIRED' if teeth else 'DEAD'))
    allb = sorted(set(NEW) | set(RECORDED))
    print('all beta values (%d): %s' % (len(allb), ', '.join('%g' % b for b in allb)))
    print('previously recorded: %d (%s); recomputed here: %d' % (len(RECORDED), 'C4+B1', len(NEW)))
    print('SUMMARY: %d FAIL' % bad)
