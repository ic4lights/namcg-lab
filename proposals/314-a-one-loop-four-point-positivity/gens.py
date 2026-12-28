"""314: species generators of the IKKT content; weighted traces of 1..4 generators; IKKT (3.51) cross-check."""
import numpy as np, itertools as it
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex); I2=np.eye(2)
def kron(*a):
    r=np.eye(1)
    for x in a: r=np.kron(r,x)
    return r
def gammas(D):
    n=D//2; G=[]
    for k in range(n):
        G.append(kron(*([sz]*k+[sx]+[I2]*(n-k-1)))); G.append(kron(*([sz]*k+[sy]+[I2]*(n-k-1))))
    return G[:D]
def content(D, s_weight=-0.5, chiral=True):
    G=gammas(D); dim=G[0].shape[0]
    chi=np.eye(dim)
    for g in G: chi=chi@g
    chi=chi*(1j**(-(D//2)) if True else 1)
    # project onto +1 eigenspace of chirality (Hermitian, squares to 1)
    w,v=np.linalg.eigh((chi+chi.conj().T)/2); P=v[:,w>0] if chiral else v
    pairs=[(a,b) for a in range(D) for b in range(a+1,D)]
    Sv=[]; Ss=[]
    for a,b in pairs:
        M=np.zeros((D,D)); M[a,b]=1; M[b,a]=-1; Sv.append(M.astype(complex))
        Ss.append(P.conj().T@(0.5*G[a]@G[b])@P)
    return pairs, [(1.0,Sv),(s_weight,Ss)], P.shape[1]
def wtrace(spec, idx):
    tot=0
    for w,S in spec:
        M=np.eye(S[0].shape[0],dtype=complex)
        for i in idx: M=M@S[i]
        tot+=w*np.trace(M)
    return tot
if __name__=='__main__':
    for (D,sw,lab) in [(10,-0.5,'IKKT D=10 s=16'),(6,-0.5,'CONTROL D=6 chiral s=4'),(10,-0.25,'CONTROL D=10 wrong spinor weight')]:
        pairs,spec,s=content(D,sw); n=len(pairs)
        S=[np.stack(Sx) for _,Sx in spec]; W=[w for w,_ in spec]
        t1=max(abs(sum(w*np.trace(Sx[i]) for w,Sx in zip(W,S))) for i in range(n))
        t2=max(abs(sum(w*np.einsum('ij,ji->',Sx[i],Sx[j]) for w,Sx in zip(W,S))) for i in range(n) for j in range(n))
        t3=0
        for w,Sx in zip(W,S): pass
        T3=sum(w*np.einsum('aij,bjk,cki->abc',Sx,Sx,Sx,optimize=True) for w,Sx in zip(W,S))
        t3=np.abs(T3).max()
        print('%-32s s=%2d  max|w-tr 1 gen|=%.2e  2 gen=%.2e  3 gen=%.2e'%(lab,s,t1,t2,t3))
    # IKKT (3.51) ordered structure vs weighted four-generator trace, random antisymmetric F1..F4 (D=10)
    pairs,spec,s=content(10,-0.5); rng=np.random.default_rng(7)
    def SdotF(S,F): return sum(S[k]*F[a,b] for k,(a,b) in enumerate(pairs))
    def mine(Fs): return -2*sum(w*np.trace(SdotF(S,Fs[0])@SdotF(S,Fs[1])@SdotF(S,Fs[2])@SdotF(S,Fs[3])) for w,S in spec)
    def ikkt(F1,F2,F3,F4):
        e=np.einsum
        return (-e('mn,nl,lr,rm->',F1,F2,F3,F4)-2*e('mn,lr,mr,ln->',F1,F2,F3,F4)
                +0.5*e('mn,mn,lr,lr->',F1,F2,F3,F4)+0.25*e('mn,lr,mn,lr->',F1,F2,F3,F4))
    for trial in range(3):
        Fs=[]
        for _ in range(4):
            A=rng.normal(size=(10,10)); Fs.append(A-A.T)
        cyc=lambda f:sum(f(*[Fs[(i+k)%4] for i in range(4)]) for k in range(4))/4
        m=cyc(lambda *F: mine(list(F)).real); ik=cyc(ikkt)
        print('trial %d: cyclic-avg mine=%.6f  IKKT(3.51)=%.6f  ratio=%.6f'%(trial,m,ik,m/ik))
    # single unit generator: sum_i w_i tr(Sigma^4)
    print('w-tr(Sigma_{15}^4) =',wtrace(spec,[pairs.index((0,4))]*4).real)
