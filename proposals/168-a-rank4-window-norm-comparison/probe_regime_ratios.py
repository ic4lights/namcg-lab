# probe_regime_ratios.py -- item 168: behaviour of the W(r00) and W(r02) coordinate-to-model
# window ratios in the recorded regime t=s, s^2 >> ell*r_*, and validation of the closed
# forms against the canonical verifier at two recorded points.
# Closed forms transcribed from verify168_window.py LAMBDA-R00/LAMBDA-R02 outputs
# (log verify168_window_r1_fixed.log lines 36, 38) and the recorded model values
# (MODEL-*-recorded lines 20-21). Run under cap:
#   python scripts/run_capped.py --timeout 300 -- python proposals/168-a-rank4-window-norm-comparison/probe_regime_ratios.py
import math

def norms(r, s, t, ell):
    L = math.log(r*r/(r*r-s*s)); lam = s*s/(r*r)
    C_R00 = ((2*ell**4*t**2+2*ell**2*t**4+t**6)/(32*ell**2)*L
             + s**2*t**4*(-12*ell**2*r**6+24*ell**2*r**4*s**2-12*ell**2*r**2*s**4
                          -6*r**6*t**2+29*r**4*s**2*t**2-16*r**2*s**4*t**2+2*s**6*t**2)
             /(192*ell**2*(r*r-s*s)**4))
    M_R00 = s**2*t**2*(6*ell**4*r**4+r**2*s**2*t**2*(3*ell**2+4*t**2)+s**4*t**4)/(96*ell**2*r**6)
    C_R02 = ((2*ell**2*r**2*t**2+r**2*t**4)/(32*ell**2)*L
             + s**2*t**2*(-4*ell**2*r**2-ell**2*s**2-2*r**2*t**2+s**2*t**2)/(64*ell**2*r**2))
    M_R02 = s**4*t**2*(3*r**2*(ell**2+2*t**2)+2*s**2*t**2)/(192*ell**2*r**4)
    return C_R00, M_R00, C_R02, M_R02

# validation against verify168_window_r1_fixed.log NUMCHK (r,s,t,ell)=(10,3,5,1):
#   R00 symC 8.060221668458676 (M 5.69091796875), R02 symC 16.686589509649674 (M 16.611328125)
C_R00, M_R00, C_R02, M_R02 = norms(10, 3, 5, 1)
print('C_R00(10,3,5,1) = %.12f  (verifier 8.060221668458676)' % C_R00)
print('C_R02(10,3,5,1) = %.12f  (verifier 16.686589509649674)' % C_R02)

# regime points: t=s, s^2/(ell r) listed
print('regime points (t=s):')
for (r,s,t,ell) in [(10,3,3,0.01),(10,5,5,0.1),(10,2,2,0.05),(7,2.5,2.5,0.02),
                    (10,3,3,1.0),(5,1.5,1.5,0.1),(3,1.2,1.2,0.3)]:
    c0, m0, c2, m2 = norms(r,s,t,ell)
    print('  r=%g s=%g t=%g ell=%g: s^2/(ell r)=%.3f  R00=%.6f  R02=%.6f'
          % (r,s,t,ell,s*s/(ell*r),c0/m0,c2/m2))

# witness point from verify168_window.py WIT-R00: (5, sqrt(5)/2, 1/10, 1/20)
s = 5*math.sqrt(1/20)
c0, m0, c2, m2 = norms(5,s,0.1,0.05)
print('witness (5, sqrt(5)/2, 1/10, 1/20): R00=%.10f  R02=%.6f  (verifier WIT 0.8480355635087841)'
      % (c0/m0, c2/m2))
ok = (abs(C_R00-8.060221668458676) < 1e-10 and abs(C_R02-16.686589509649674) < 1e-10
      and abs(c0/m0-0.8480355635087841) < 1e-10)
print('PROBE RESULT:', 'PASS' if ok else 'FAIL')