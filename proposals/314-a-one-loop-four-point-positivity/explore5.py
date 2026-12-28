import numpy as np, kernel as K
rng=np.random.default_rng(15)
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
Pr=np.diag([1,-1,1,1.]); Rpi=np.diag([-1,-1,1,1.])
for trial in range(4):
    Th=K.Theta(*rng.uniform(0.5,1.5,2))
    waves=[(rng.normal(size=4), rng.normal(size=6).astype(complex)) for _ in range(2)]
    g=K.quartic(real_modes(waves),Th,0,0,m=8).real
    gr=K.quartic(real_modes([(Pr@p,a) for p,a in waves]),Th,0,0,m=8).real
    gR=K.quartic(real_modes([(Rpi@p,a) for p,a in waves]),Th,0,0,m=8).real
    gt=K.quartic(real_modes(waves),K.Theta(-Th[0,1],Th[2,3]),0,0,m=8).real
    print('W=%.8e  W[u o rho]=%.8e  W[u o R_pi]=%.8e  W(theta1->-theta1)=%.8e'%(g,gr,gR,gt))
# control: momenta with no (x3,x4) part -> theta2 phases absent -> rho-invariant expected
waves=[(np.array([.7,-.4,0,0]),np.eye(6)[0].astype(complex)),(np.array([.2,.9,0,0]),np.eye(6)[1].astype(complex))]
Th=K.Theta(0.8,1.1)
print('control (no x3,x4 momenta): W=%.8e  W[u o rho]=%.8e'%(K.quartic(real_modes(waves),Th,0,0,m=8).real,K.quartic(real_modes([(Pr@p,a) for p,a in waves]),Th,0,0,m=8).real))
