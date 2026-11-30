"""Item 141 r1: d=1.2 case of the sweep, where the ring response is near a sign change; T1 normalised by |m0|.
Run: python proposals/141-b-nonconstant-f-n1/lattice_d12_r1.py"""
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/',1)[0] if '/' in __file__ else '.')
import lattice_angular_r1 as la
from scipy.special import i0e
la.d=1.2
la.hs['bump']=lambda x,y: np.exp(-((x-la.d)**2+y**2)/la.w**2)
la.hs['ring']=lambda x,y: np.exp(-(x*x+y*y+la.d**2)/la.w**2+2*np.sqrt(x*x+y*y)*la.d/la.w**2)*i0e(2*np.sqrt(x*x+y*y)*la.d/la.w**2)
for N in (60,120,180):
    r={k:la.dS(N,la.hs[k],ns=(1,2)) for k in ('bump','ring','m0')}
    for m in (1,2):
        print('d=1.2 N=%d n=%d bump=% .4e ring=% .4e  (bump-ring)/|m0| = % .3e' % (N,m,r['bump'][m],r['ring'][m],(r['bump'][m]-r['ring'][m])/abs(r['m0'][m])))
