import numpy as np, kernel as K
rng=np.random.default_rng(15)
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
Pr=np.diag([1,-1,1,1.])
Th=K.Theta(*rng.uniform(0.5,1.5,2))
waves=[(rng.normal(size=4), rng.normal(size=6).astype(complex)) for _ in range(2)]
for m in (6,8,12,16):
    g=K.quartic(real_modes(waves),Th,0,0,m=m).real; gr=K.quartic(real_modes([(Pr@p,a) for p,a in waves]),Th,0,0,m=m).real
    print('m=%2d W=%.10e W_rho=%.10e diff=%.6e'%(m,g,gr,g-gr),flush=True)
# UV: t0 -> 0
p=np.array([.6,-.8,.5,.3]); a=np.array([1,0.5,0,0,0,0],complex)
for t0 in (1.0,0.1,0.01,0.001,0.0):
    print('t0=%.3f single-wave W=%.10e'%(t0,K.quartic(real_modes([(p,a)]),Th,t0,0,m=10).real),flush=True)
