import numpy as np, kernel as K, time
rng=np.random.default_rng(14)
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
T=time.time(); pos=0; n=0; mn=[]
for trial in range(14):
    s=rng.uniform(0.1,2.0); a=rng.normal(size=4)*s; b=rng.normal(size=4)*s
    ps=[a,b,a+b,a-b]
    waves=[(p, (rng.normal(size=6)+1j*rng.normal(size=6)*rng.integers(0,2))) for p in ps]
    Th=K.Theta(*rng.uniform(0.4,1.6,2))
    g=K.quartic(real_modes(waves),Th,0,rng.choice([0,0.3]),m=6)
    n+=1; pos+=g.real>0
    print('lattice trial %2d s=%.2f Gamma4=%.5e Im=%.1e'%(trial,s,g.real,g.imag),flush=True)
print('positive values: %d of %d; time %.1f'%(pos,n,time.time()-T))
