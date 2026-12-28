import numpy as np, kernel as K, time
rng=np.random.default_rng(11)
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
T=time.time()
# single linearly polarised waves, random parameters incl. off-default
for trial in range(4):
    th1,th2=rng.uniform(0.3,2,2)*rng.choice([-1,1],2); Th=K.Theta(th1,th2)
    p=rng.normal(size=4)*rng.uniform(0.3,3); a=rng.normal(size=6)*np.exp(1j*rng.uniform(0,6.3))
    for t0,vs in [(0,0),(0.2,0),(0,0.5),(1.0,0.3)]:
        g=K.quartic(real_modes([(p,a)]),Th,t0,vs,m=8)
        print('single wave th=(%.2f,%.2f) |p|=%.2f t0=%.1f vs=%.1f  Gamma4=%.6e%+.1ei'%(th1,th2,np.linalg.norm(p),t0,vs,g.real,g.imag))
print('time',time.time()-T)
