import numpy as np, kernel as K, gens
from scipy.integrate import quad
Th=K.Theta(0.7,1.3)
# (a) simplex volume check
for n in (2,3,4):
    R,W=K.simplex_nodes(n,10); print('simplex n=%d vol=%.12f expected %.12f'%(n,W.sum(),1/__import__("math").factorial(n-1)))
# (b) two-point reproduction vs item 224 formula, vector species only (w=1, k=-2), t0=0.3, vs=0.2
pairs,spec,_=gens.content(10,-0.5); vec=[spec[0]]
p=np.array([0.4,-0.9,0.3,0.5]); al=np.zeros(6,complex); al[0]=0.8+0.3j
modes=[(p,al),(-p,al.conj())]
t0,vs=0.3,0.2
mine=sum(K.ordered_term([modes[i],modes[j]],Th,t0,vs,m=40,spec=vec) for i,j in [(0,1),(1,0)])
# item-224: w|alpha|^2/(4pi^2 th^2th^2) int (1-e^{-|p|^2/4t}) 2 k |Thp|^2 J(t)/t e^{-t vs}, generator part only; Gamma = 1/2 delta^2
Thp2=(Th@p)@(Th@p); k=-2
J=lambda t: quad(lambda r: np.exp(-t*r*(1-r)*Thp2),0,1)[0]
ref=abs(al[0])**2/(4*np.pi**2*(0.7*1.3)**2)*quad(lambda t: np.exp(-t*vs)*(1-np.exp(-p@p/(4*t)))*2*k*Thp2*J(t)/t,t0,np.inf,limit=200)[0]
# Gamma^(2) (quadratic term) = 1/2 * second variation; second variation of u = alpha e_p + c.c. along that direction
print('2-pt generator term: mine Gamma^(2)=%.10f  item-224 second variation/2=%.10f'%(mine.real,ref/2))
