"""High-precision finite-N check of the time-zero rotation (Hankel) form of the resummed one-loop
two-point function on the odd-N fuzzy torus. Usage: python -u mpcheck.py N lam k12 k34 [dps] [cshift]"""
import sys, itertools
import mpmath as mp
def run(N, lam, k12, k34, dps=60, cshift=None, qlist=None, verbose=True):
    mp.mp.dps = dps
    n = (N-1)//2; R = range(n+1)
    S = [4*mp.sin(mp.pi*j/N)**2 for j in R]
    cosT = [[mp.cos(2*mp.pi*a*b/N) for b in R] for a in R]
    wt = [1 if j == 0 else 2 for j in R]
    kap = [mp.mpf(k12), mp.mpf(k12), mp.mpf(k34), mp.mpf(k34)]
    def Lam(y): return sum(kap[m]*S[y[m]] for m in range(4))
    A = {}
    for y in itertools.product(R, repeat=4):
        if y == (0,0,0,0): A[y] = mp.mpf(0); continue
        A[y] = wt[y[0]]*wt[y[1]]*wt[y[2]]*wt[y[3]]/Lam(y)
    for ax in range(4):
        B = {}
        for y in itertools.product(R, repeat=4):
            s = mp.mpf(0)
            for j in R:
                yy = list(y); yy[ax] = j
                s += cosT[y[ax]][j]*A[tuple(yy)]
            B[y] = s
        A = B
    G = A  # G(p) = sum_{y!=0} cos(2pi p.y/N)/Lam(y), p in {0..n}^4
    c = G[(0,0,0,0)] if cshift is None else mp.mpf(cshift)*G[(0,0,0,0)]
    D = {p: Lam(p) + 2*mp.mpf(lam)*(c - G[p]) for p in G}
    minD = min(D[p] for p in D if p != (0,0,0,0))
    res = []
    qs = qlist if qlist is not None else [(a,b) for a in R for b in R if a <= b]
    for q in qs:
        w = []
        for r in range(2*n+1):
            s = mp.mpf(0)
            for p1 in R:
                for p2 in R:
                    p = (p1,p2,q[0],q[1])
                    if p == (0,0,0,0): continue
                    s += wt[p1]*wt[p2]*cosT[p1][r % (n+1)]*0 if False else wt[p1]*wt[p2]*mp.cos(2*mp.pi*p1*r/N)/D[p]
            w.append(s)
        H = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                H[i,j] = w[i+j+2]
        if q == (0,0):
            # restrict to mean-zero data: basis e_i - e_{i+1}
            Bm = mp.matrix(n, n-1)
            for i in range(n-1): Bm[i,i] = 1; Bm[i+1,i] = -1
            H = Bm.T*H*Bm
        ev = mp.eigsy(H, eigvals_only=True)
        evs = sorted([ev[i] for i in range(ev.rows)])
        rel = evs[0]/max(abs(e) for e in evs)
        res.append((q, rel))
        if verbose: print(f'  q={q} minrel={mp.nstr(rel,6)}', flush=True)
    return minD, res
if __name__ == '__main__':
    N = int(sys.argv[1]); lam = float(sys.argv[2]); k12 = float(sys.argv[3]); k34 = float(sys.argv[4])
    dps = int(sys.argv[5]) if len(sys.argv) > 5 else 60
    cs = float(sys.argv[6]) if len(sys.argv) > 6 else None
    minD, res = run(N, lam, k12, k34, dps, cs)
    worst = min(res, key=lambda t: t[1])
    print(f'N={N} lam={lam} k=({k12},{k34}) dps={dps} cshift={cs} minD(p!=0)={mp.nstr(minD,8)} worst q={worst[0]} minrel={mp.nstr(worst[1],8)} ALLPOS={all(r>0 for _,r in res)}')
