import numpy as np, gens
e=np.einsum
pairs=None
def mine(Fs,spec):
    return sum(w*np.trace(np.linalg.multi_dot([sum(S[k]*F[a,b] for k,(a,b) in enumerate(pairs)) for F in Fs])) for w,S in spec)
def ikkt(Fs):
    return (-e('mn,nl,lr,rm->',*Fs)-2*e('mn,lr,mr,ln->',*Fs)+0.5*e('mn,mn,lr,lr->',*Fs)+0.25*e('mn,lr,mn,lr->',*Fs))
_,spec10,_=gens.content(10,-0.5)
for D in (3,4,6,10):
    globals()['pairs']=[(a,b) for a in range(D) for b in range(a+1,D)]
    spec=[(w,[S[:D,:D] for S in Ss]) for w,Ss in spec10]
    rng=np.random.default_rng(5); errs=[]
    for _ in range(5):
        F4=[(lambda A:A-A.T)(rng.normal(size=(D,D))) for _ in range(4)]
        Fs=[[F4[j][:D,:D] for j in range(4)] for k in range(4)]  # per-cycle truncated fields
        cyc=lambda f:sum(f([Fs[(i+k)%4] for i in range(4)]) for k in range(4))/4
        errs.append(abs(cyc(lambda F:mine(F,spec))-cyc(ikkt))/abs(cyc(ikkt)))
    print(D,'max rel %.1e'%max(errs))
