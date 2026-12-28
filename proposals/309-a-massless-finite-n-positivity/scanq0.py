import sys, mpmath as mp
from mpcheck import run
N=int(sys.argv[1]); k34=float(sys.argv[3]); dps=int(sys.argv[4])
for E in [float(x) for x in sys.argv[2].split(',')]:
    m, r = run(N, E/N**4, 1.0, k34, dps, qlist=[(0,0),(0,1),(1,1)], verbose=False)
    print(f'N={N} E={E:g} k34={k34} dps={dps}: ' + '  '.join(f'q={q}:{mp.nstr(v,6)}' for q,v in r), flush=True)
