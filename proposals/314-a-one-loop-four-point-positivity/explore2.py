import numpy as np, kernel as K, time
rng=np.random.default_rng(12)
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
T=time.time(); vals=[]
for trial in range(12):
    Th=K.Theta(*rng.uniform(0.4,1.6,2))
    waves=[(rng.normal(size=4)*1.2, rng.normal(size=6)+1j*rng.normal(size=6)*(trial%2)) for _ in range(2)]
    g=K.quartic(real_modes(waves),Th,0,0,m=8); vals.append(g.real)
    print('trial %2d  circ=%d  Gamma4=%.5e  Im=%.1e'%(trial,trial%2,g.real,g.imag),flush=True)
print('time',time.time()-T)
