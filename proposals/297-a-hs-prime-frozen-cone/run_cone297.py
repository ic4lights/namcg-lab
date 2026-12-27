"""Package 297: frozen-cone shifted relative trace, Renyi and entropy data.
Run: python run_cone297.py  (multiprocessing; about 3-5 min on 16 cores)"""
import sys, time
import numpy as np
from multiprocessing import Pool
from cone297 import tau, u_ent, m0, u_conj

JOBS = []
for n in (2.0, 3.0, 4.0):
    JOBS.append(("tau", n, 0.0, +1))
    for b in (0.1, 0.2, 0.4, 0.8):
        JOBS.append(("tau", n, b, +1))
# evenness teeth: shift in the opposite direction
JOBS += [("tau", 3.0, 0.8, -1), ("tau", 2.0, 0.4, -1)]
# entropy cross-check: central difference of the Bessel series in n
for n in (1.0 - 1e-3, 1.0 + 1e-3):
    JOBS.append(("tau", n, 1.0, +1))
# entropy closed integrand at off-default betas and reversed shift
for b in (0.05, 0.5, 1.5, 2.5, 3.0, 6.0):
    JOBS.append(("u", 1.0, b, +1))
JOBS.append(("u", 1.0, 1.5, -1))
# non-integer n (continuation) off-default
JOBS += [("tau", 1.5, 0.0, +1), ("tau", 1.5, 0.2, +1), ("tau", 1.5, 0.4, +1)]


def work(job):
    kind, n, b, sg = job
    t0 = time.time()
    val = tau(n, b, sg) if kind == "tau" else u_ent(b, sg)
    return (kind, n, b, sg, val, time.time() - t0)


if __name__ == "__main__":
    with Pool(16) as p:
        res = p.map(work, JOBS)
    for r in res:
        print("%s n=%.4f beta=%.3f sign=%+d value=%.15e  (%.1fs)" % r)
    sys.stdout.flush()
