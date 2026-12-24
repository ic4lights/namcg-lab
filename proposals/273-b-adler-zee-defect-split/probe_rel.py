import numpy as np, sys, itertools
sys.dont_write_bytecode = True
from onshell2 import onshell
from scalars import invariants
keys=('R','X','Y','V2','box','W2')
rows=[]
for seed in range(10):
    g,_ = onshell(seed, exact=False, D=2)
    I = invariants(g); rows.append([I[k] for k in keys])
M=np.array(rows,float)
for trip in itertools.combinations(range(6),3):
    sub=M[:,trip]
    s=np.linalg.svd(sub/np.abs(sub).max(0),compute_uv=False)
    if s[-1]>1e-6:
        print('basis',[keys[i] for i in trip])
        for j in range(6):
            if j in trip: continue
            c,res,*_=np.linalg.lstsq(sub,M[:,j],rcond=None)
            print('  ',keys[j],'=',np.round(c,8),'res',np.abs(sub@c-M[:,j]).max())
        break
