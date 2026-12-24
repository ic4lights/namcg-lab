import numpy as np, sys
sys.dont_write_bytecode = True
from onshell2 import onshell
from scalars import invariants
rows=[]; rows_off=[]
for seed in range(12):
    g,_ = onshell(seed, exact=False, D=2)
    I = invariants(g)
    rows.append([I[k] for k in ('R','X','Y','V2','box','Vt2','VtV','W2')])
    g2,_ = onshell(seed+100, exact=False, D=2, impose=False)
    I2 = invariants(g2)
    rows_off.append([I2[k] for k in ('R','X','Y','V2','box','Vt2','VtV','W2')])
for name, M in (('onshell',np.array(rows)),('offshell',np.array(rows_off))):
    M = np.array(M,dtype=float)
    s = np.linalg.svd(M/np.abs(M).max(axis=0), compute_uv=False)
    print(name,'sv', s)
    # moser test X +4R -6V2 +10 box
    print(name,'moser resid', [float(r[1]+4*r[0]-6*r[3]+10*r[4]) for r in M][:5])
    # null space
    _,_,Vt = np.linalg.svd(M)
    print(name,'last null vec', np.round(Vt[-1]/Vt[-1][np.argmax(abs(Vt[-1]))],6))
