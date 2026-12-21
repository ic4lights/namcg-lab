# explore245_c.py  -- item 245 round 1, part c
# Two foundational questions for an analytic proof:
#  (A) Is the leading 1/2 the CONTINUUM density  Int_0^inf e^{-x} I_nu(x) dnu ?
#      If so, S(a,x) - Int = discreteness correction = O(e^{-2x}).
#  (B) Which exact integral representation of I_nu(x) holds for NON-INTEGER nu,
#      and what is the correction to the "naive" (1/pi)Int_0^pi e^{x cos th} cos(nu th) dth ?
import mpmath as mp
mp.mp.dps = 50

def E(x): return mp.e ** x

# ---- (A) continuum integral  G(x) = Int_0^inf e^{-x} I_nu(x) dnu ----
def G(x, nuptop=None):
    if nuptop is None:
        nuptop = x + 12 * mp.sqrt(x) + 20   # integrand negligible beyond
    f = lambda nu: E(-x) * mp.besseli(nu, x)
    return mp.quad(f, [0, x, nuptop])

print("=== (A) continuum integral G(x)=Int_0^inf e^{-x} I_nu(x) dnu ===")
for x in [mp.mpf(3), mp.mpf(5), mp.mpf(8), mp.mpf(12), mp.mpf(20)]:
    g = G(x)
    print(f"x={x}: G(x)={mp.nstr(g,12)}   G-1/2={mp.nstr(g-mp.mpf('0.5'),4)}   (G-1/2)e^2x={mp.nstr((g-mp.mpf('0.5'))*E(2*x),6)}")

print()
print("=== (B) integral representation tests at nu=0.3, x=5 ===")
nu = mp.mpf('0.3'); x = mp.mpf(5)
Iv = mp.besseli(nu, x)
print(f"I_nu(x) = {mp.nstr(Iv,12)}")
# naive cosine transform
A1 = mp.quad(lambda th: mp.exp(x*mp.cos(th))*mp.cos(nu*th)/mp.pi, [0, mp.pi])
print(f"(1/pi)Int e^(x cos) cos(nu th) dth = {mp.nstr(A1,12)}   A1-Iv={mp.nstr(A1-Iv,6)}")
A2 = mp.quad(lambda th: mp.exp(-x*mp.cos(th))*mp.cos(nu*th)/mp.pi, [0, mp.pi])
print(f"(1/pi)Int e^(-x cos) cos(nu th) dth = {mp.nstr(A2,12)}   A2-Iv={mp.nstr(A2-Iv,6)}")
# candidate correction: (sin(nu pi)/pi) K_nu(x)
corr = mp.sin(nu*mp.pi)/mp.pi * mp.besselsK if False else mp.sin(nu*mp.pi)/mp.pi * mp.besselk(nu, x)
print(f"(sin(nu pi)/pi) K_nu(x) = {mp.nstr(corr,6)}")
print(f"A1 - Iv - (sin(nu pi)/pi)K_nu = {mp.nstr(A1-Iv-corr,6)}")
# check the reflection-form residual instead: A1 = Iv + (sin(nu pi)/pi) * Int_0^inf e^{-x cosh t - nu t} dt
B = mp.quad(lambda t: mp.exp(-x*mp.cosh(t)-nu*t), [0, mp.inf])
print(f"Int_0^inf e^(-x cosh t - nu t) dt = {mp.nstr(B,6)}")
print(f"A1 - Iv - (sin(nu pi)/pi)*B = {mp.nstr(A1-Iv-(mp.sin(nu*mp.pi)/mp.pi)*B,6)}")
print(f"(sin(nu pi)/pi)*B vs (sin(nu pi)/pi)K_nu ratio B/K={mp.nstr(B/mp.besselk(nu,x),6)}")

print()
print("=== (B') same at nu=0.7, x=8 ===")
nu2 = mp.mpf('0.7'); x2 = mp.mpf(8)
Iv2 = mp.besseli(nu2, x2)
A1b = mp.quad(lambda th: mp.exp(x2*mp.cos(th))*mp.cos(nu2*th)/mp.pi, [0, mp.pi])
Bb = mp.quad(lambda t: mp.exp(-x2*mp.cosh(t)-nu2*t), [0, mp.inf])
print(f"Iv={mp.nstr(Iv2,12)} A1={mp.nstr(A1b,12)} A1-Iv={mp.nstr(A1b-Iv2,8)}")
print(f"B={mp.nstr(Bb,8)} (sin/pi)*B={mp.nstr((mp.sin(nu2*mp.pi)/mp.pi)*Bb,8)} A1-Iv-(sin/pi)B={mp.nstr(A1b-Iv2-(mp.sin(nu2*mp.pi)/mp.pi)*Bb,8)}")