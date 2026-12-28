import sys, mpmath as mp
from mpcheck import run
N=int(sys.argv[1]); E=float(sys.argv[2]); k34=float(sys.argv[3]); dps=int(sys.argv[4])
m, r = run(N, E/N**4, 1.0, k34, dps, verbose=False)
neg=[(q,v) for q,v in r if v<=0]
nz=[(q,v) for q,v in r if q!=(0,0)]
w=min(nz,key=lambda t:t[1])
print(f'N={N} E={E:g} k34={k34} dps={dps}: #q={len(r)} negative q: {[(q,mp.nstr(v,4)) for q,v in neg]}; worst q!=0: {w[0]} {mp.nstr(w[1],5)}', flush=True)
