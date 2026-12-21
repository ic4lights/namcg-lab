# explore245_e.py -- item 245 round 1, part e
# RIGOROUS endpoint derivation, verified to the precision floor.
# Uses the Bessel generating function e^{x cos theta}=sum_{n in Z} I_n(x) e^{i n theta}
# at theta=0 and theta=pi:
#   e^x   = sum_{n in Z} I_n(x)
#   e^{-x}= sum_{n in Z} (-1)^n I_n(x)
# adding/subtracting:
#   cosh x = sum_{m in Z} I_{2m}(x)   = I_0(x) + 2 sum_{m>=1} I_{2m}(x)
#   sinh x = sum_{m in Z} I_{2m+1}(x) =       2 sum_{m>=0} I_{2m+1}(x)
# The offset lattice at a=0 is {0,2,4,...} with positive orders doubled  -> S(0,x)=e^{-x}cosh x.
# The offset lattice at a=1 is the odd orders, and the TWO progressions {1+2j} and
# {(2-1)+2j} COINCIDE at a=1, so each odd order enters TWICE (the factor 2 in s_odd below):
#     S(1,x) = 2 e^{-x} sum_{m>=0} I_{2m+1}(x) = e^{-x} sinh x.
# Read with multiplicity ONE the same lattice gives e^{-x} sum I_{2m+1} = (1/2)e^{-x} sinh x
# = 1/4 - e^{-2x}/4, which is NOT the endpoint value 1/2 - e^{-2x}/2.  Verified in
# explore245_f.py S3.  (review-r1 finding F3: the round-1 comment here omitted the multiplicity.)
# Hence S(0,x)=1/2+e^{-2x}/2 and S(1,x)=1/2-e^{-2x}/2 EXACTLY.
import mpmath as mp
import sys
mp.mp.dps = 40
def p(*a):
    print(*a); sys.stdout.flush()

def chk(x):
    I0 = mp.besseli(0, x)
    s_even = I0 + 2*sum(mp.besseli(2*m, x) for m in range(1, 40))
    s_odd  = 2*sum(mp.besseli(2*m+1, x) for m in range(0, 40))
    p(f"x={x}: cosh-sum err={mp.nstr(s_even-mp.cosh(x),3)}  sinh-sum err={mp.nstr(s_odd-mp.sinh(x),3)}")
    S0 = mp.e**(-x)*(I0 + 2*sum(mp.besseli(2*m, x) for m in range(1, 40)))
    S1 = mp.e**(-x)*(2*sum(mp.besseli(2*m+1, x) for m in range(0, 40)))
    p(f"   S0-(1/2+e^-2x/2)={mp.nstr(S0-(mp.mpf(1)/2+mp.e**(-2*x)/2),3)}")
    p(f"   S1-(1/2-e^-2x/2)={mp.nstr(S1-(mp.mpf(1)/2-mp.e**(-2*x)/2),3)}")

p("=== endpoint identities (expected error ~1e-40 = dps floor) ===")
for x in [3, 6, 10]:
    chk(mp.mpf(x))