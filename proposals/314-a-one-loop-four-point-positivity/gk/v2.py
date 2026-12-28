import numpy as np, gens
ok=True
for D in (2,3,4,5,6,8,10):
    pairs=[(a,b) for a in range(D) for b in range(a+1,D)]
    _,spec10,_=gens.content(10,-0.5)
    spec=[(w,[S[:D,:D] for S in Ss]) for w,Ss in spec10]
    rng=np.random.default_rng(100+D); Fs=[(lambda A:A-A.T)(rng.normal(size=(D,D))) for _ in range(4)]
    Sd=lambda S,F: sum(S[k]*F[a,b] for k,(a,b) in enumerate(pairs))
    mine=sum(w*np.trace(np.linalg.multi_dot([Sd(S,Fs[j]) for j in range(4)])) for w,S in spec)
    e=np.einsum
    kkt=(-2*(e('mn,nl,lr,rm->',*Fs)+e('mn,lr,mr,ln->',*Fs))+e('mn,mn,lr,lr->',*Fs)+e('mn,lr,mn,lr->',*Fs))
    good=abs(mine-kkt)<1e-9*abs(kkt); ok&=good
    print(('PASS ' if good else 'FAIL ')+'V2 D=%d'%D,'%.9f %.9f'%(mine.real,kkt.real))
print('OK' if ok else 'SOME FAIL')
