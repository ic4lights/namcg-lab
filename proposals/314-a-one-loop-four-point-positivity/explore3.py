import numpy as np, kernel as K, time
rng=np.random.default_rng(13)
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
T=time.time()
Th=K.Theta(1.0,1.0)
E=np.eye(6)
# designed: three/four waves, orthogonal momenta and orthogonal real polarisations (commuting-limit t8 form negative)
for nw in (3,4):
    for scale in (0.3,1.0,2.5):
        waves=[(scale*np.eye(4)[j],E[j].astype(complex)) for j in range(nw)]
        g=K.quartic(real_modes(waves),Th,0,0,m=7)
        print('designed nw=%d scale=%.1f Gamma4=%.5e Im=%.1e'%(nw,scale,g.real,g.imag),flush=True)
for trial in range(8):
    waves=[(rng.normal(size=4)*rng.uniform(0.2,2), rng.normal(size=6).astype(complex)) for _ in range(3)]
    g=K.quartic(real_modes(waves),K.Theta(*rng.uniform(0.4,1.6,2)),0,0,m=7)
    print('random 3-wave %d Gamma4=%.5e'%(trial,g.real),flush=True)
print('time',time.time()-T)
