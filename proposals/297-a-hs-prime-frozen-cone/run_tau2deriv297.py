"""Package 297: continuum tau_2(beta) near beta = 1, 1.5, 2 (central differences) and
small-beta points for the exponent fits (levels 14).  Run: python run_tau2deriv297.py"""
import time
from multiprocessing import Pool
from cone297 import tau

JOBS = []
for b0 in (1.0, 1.5, 2.0):
    for d in (-0.05, 0.05):
        JOBS.append((2.0, b0 + d, 12))
for n in (2.0, 3.0, 4.0):
    JOBS.append((n, 0.0, 14))
    JOBS.append((n, 0.05, 14))
    JOBS.append((n, 0.025, 14))


def work(j):
    n, b, lev = j
    t0 = time.time()
    return (n, b, lev, tau(n, b, levels=lev), time.time() - t0)


if __name__ == "__main__":
    with Pool(15) as p:
        for r in p.map(work, JOBS):
            print("tau n=%.1f beta=%.4f levels=%d value=%.15e (%.1fs)" % r)
