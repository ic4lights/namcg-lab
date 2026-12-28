import numpy as np, gens
e=np.einsum
ok=True
for D in (2,3,4,5,6,8,10):
    pairs=[(a,b) for a in range(D) for b in range(a+1,D)]
    _,spec10,_=gens.content(10,-0.5)
    spec=[(w,[S[:D,:D] for S in Ss]) for w,Ss in spec10]
    def mine(Fs): return sum(w*np.trace(np.linalg.multi_dot([sum(S[k]*F[a,b] for k,(a,b) in enumerate(pairs)) for F in Fs])) for w,S in spec)
    ikkt=lambda Fs:(-e('mn,nl,lr,rm->',*Fs)-2*e('mn,lr,mr,ln->',*Fs)+0.5*e('mn,mn,lr,lr->',*Fs)+0.25*e('mn,lr,mn,lr->',*Fs))
    rng=np.random.default_rng(11); errs=[]
    for _ in range(6):
        F4=[(lambda A:A-A.T)(rng.normal(size=(D,D))) for _ in range(4)]
        cyc=lambda f:sum(f([F4[(i+k)%4] for i in range(4)]) for k in range(4))/4
        a,b=cyc(mine),cyc(ikkt); errs.append(abs(a-b)/abs(b))
    g=max(errs)<1e-9; ok&=g
    print(('PASS ' if g else 'FAIL ')+'V2 cyclic D=%d max rel %.1e'%(D,max(errs)))
print('OK' if ok else 'SOME FAIL')
