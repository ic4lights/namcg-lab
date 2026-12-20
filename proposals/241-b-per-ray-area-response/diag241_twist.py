"""Compare the large-x tail of (A) the uniform untwisted lattice sum,
(B) the twisted (flat-cone + holonomy phase a) lattice sum, and
(C) the per-ray transfer-matrix root sum, all at n=1 where the uniform
answer is the exact plane identity 1.

Question: is the non-integrable 1/sqrt(x) tail specific to the per-ray root
set, or does the twisted lattice have it too (in which case the s2 script's
convergence to C(n,a) would be an X-truncation artifact)?
"""
import numpy as np
from scipy.special import ive
np.seterr(all='ignore')

ms = np.arange(-3000, 3001)
print('n=1 lattice sums: target = 1 (plane identity) for a=0')
print(f'{"x":>7} {"a=0 (untwisted)":>18} {"a=0.3 (twisted)":>18} {"1-sum(a=.3)":>14} {"ive(0,x)":>12} {"ratio":>9}')
for x in [1.0, 5.0, 20.0, 80.0, 300.0, 900.0, 2500.0]:
    s0 = np.sum(ive(np.abs(ms).astype(float), x))
    s3 = np.sum(ive(np.abs(ms + 0.3).astype(float), x))
    i0 = ive(0.0, x)
    print(f'{x:7.1f} {s0:18.12f} {s3:18.12f} {1-s3:14.4e} {i0:12.4e} {(1-s3)/i0:9.5f}')

print()
print('twisted lattice: is 1 - sum(a) integrable?  cumulative int_0^X (sum-1) dx')
from scipy.integrate import quad
def f3(x):
    return np.sum(ive(np.abs(ms + 0.3).astype(float), x)) - 1.0
for X in [20.0, 80.0, 300.0, 900.0]:
    v, _ = quad(f3, 1e-6, X, limit=400)
    print(f'  X={X:7.1f}  int_0^X (sum(a=.3)-1) dx = {v: .8f}')
