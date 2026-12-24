"""Proposal 266: Gaussian bookkeeping for the state term (harmonic lattice, N sites, region D = first k sites).
(G1) first law: dS_D/de = (1/2) Tr(h_D dGamma_D/de) with J h_D = 2i arccoth(-2i Gamma_D J) (Williamson) checked against finite differences
     for a change of the Hessian (vacuum family): the first-law term IS the entropy change, not an additional term;
(G2) coherent neutrality: shifting the mean (any amplitude, any background mean) leaves Gamma and S_D unchanged, while the
     expectation of the local quadratic energy E_D changes at FIRST order in the shift when the background mean is nonzero;
(G3) tooth: a squeeze (change of covariance) at the same first order changes S_D.
Conventions: r = (x_1..x_N, p_1..p_N), Gamma = (1/2)<{r - <r>, r - <r>}>, J = [[0, I], [-I, 0]]."""
import numpy as np
from scipy.linalg import sqrtm, logm
rng = np.random.default_rng(266)
N, k = 24, 8
def hessian(eps=0.0, m2=0.3):
    K = np.diag(np.full(N, 2.0 + m2)) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)
    P = rng_fixed.normal(size=(N, N)); P = (P + P.T)/2
    return K + eps*P
rng_fixed = np.random.default_rng(7)
Pfix = rng_fixed.normal(size=(N, N)); Pfix = (Pfix + Pfix.T)/2
def K_of(eps): 
    K = np.diag(np.full(N, 2.3)) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)
    return K + eps*Pfix*0.05
def vac_cov(K, beta=np.inf):
    w2, U = np.linalg.eigh(K); w = np.sqrt(w2); c = 1.0 if beta == np.inf else 1/np.tanh(beta*w/2)
    X = U @ np.diag(c/(2*w)) @ U.T; Pm = U @ np.diag(c*w/2) @ U.T
    Z = np.zeros((N, N)); return np.block([[X, Z], [Z, Pm]])
def restrict(Gam):
    idx = list(range(k)) + [N + i for i in range(k)]; return Gam[np.ix_(idx, idx)]
Jk = np.block([[np.zeros((k, k)), np.eye(k)], [-np.eye(k), np.zeros((k, k))]])
def entropy(GD):
    nu = np.abs(np.linalg.eigvals(1j*Jk @ GD)); nu = np.sort(nu)[::2]
    nu = np.maximum(nu, 0.5 + 1e-15)
    return float(np.sum((nu + .5)*np.log(nu + .5) - np.where(nu > .5 + 1e-14, (nu - .5)*np.log(np.maximum(nu - .5, 1e-300)), 0)))
def modular_kernel(GD):
    # Williamson: Gamma = S D S^T, h = S^-T E S^-1, nu = coth(eps/2)/2  =>  J h = phi(Gamma J), phi(z) = 2i arccoth(-2i z)
    w, V = np.linalg.eig(-2j*GD @ Jk)          # real eigenvalues +-2 nu, |2 nu| >= 1
    w = np.real(w); f = 0.5*np.log((w + 1)/(w - 1))
    Phi = 2j*(V @ np.diag(f) @ np.linalg.inv(V))
    return np.real_if_close(np.linalg.inv(Jk) @ Phi)
BETA = 2.0  # faithful reference (all symplectic eigenvalues of Gamma_D well above 1/2); the identity holds for any faithful state
G0 = restrict(vac_cov(K_of(0.0), BETA)); S0 = entropy(G0); h = modular_kernel(G0)
de = 1e-5
Gp, Gm = restrict(vac_cov(K_of(de), BETA)), restrict(vac_cov(K_of(-de), BETA))
dS = (entropy(Gp) - entropy(Gm))/(2*de); dG = (Gp - Gm)/(2*de)
dH = float(np.real(0.5*np.trace(h @ dG)))
print(f'G1 Hessian family (beta={BETA}): S_D = {S0:.10f}; dS/de (finite diff) = {dS:.8e}; (1/2)Tr(h dGamma) = {dH:.8e}; rel diff = {abs(dS-dH)/abs(dS):.1e}')
hbad = 2*h
print(f'G1 TOOTH (kernel doubled): rel diff = {abs(dS-float(np.real(0.5*np.trace(hbad @ dG))))/abs(dS):.1e}')
# sanity: h reproduces Gamma as Gibbs state of (1/2) r^T h r: check symplectic eigen relation nu = (1/2) coth(eps/2)
# G2 coherent neutrality
Kc = K_of(0.0); Kd = restrict(np.block([[Kc, np.zeros((N, N))], [np.zeros((N, N)), np.eye(N)]]))
rbar = rng.normal(size=2*N); dr = rng.normal(size=2*N)
def ED(mean): m = restrict(np.diag(np.ones(2*N)))  # placeholder not used
def local_energy(mean, Gam):
    mD = np.concatenate([mean[:k], mean[N:N + k]]); return 0.5*np.trace(Kd @ restrict(Gam)) + 0.5*mD @ Kd @ mD
Gv = vac_cov(Kc)
for amp, tag in ((0.0, 'vacuum reference (mean 0)'), (1.0, 'coherent reference (mean rbar)')):
    m0 = amp*rbar
    Splus, Sref = entropy(restrict(Gv)), entropy(restrict(Gv))  # displacement does not enter Gamma
    dE = (local_energy(m0 + de*dr, Gv) - local_energy(m0 - de*dr, Gv))/(2*de)
    print(f'G2 {tag}: dS_D/ds = {Splus - Sref:.1e} (exact 0: Gamma unchanged); dE_D/ds = {dE:.6e}')
# G3 tooth: squeeze in region D at first order
S_sq = rng.normal(size=(2*N, 2*N)); S_sq = S_sq - S_sq.T  # generator Jsym; use symplectic S = exp(eps J H), H sym
Hs = rng.normal(size=(2*N, 2*N)); Hs = (Hs + Hs.T)/2
JN = np.block([[np.zeros((N, N)), np.eye(N)], [-np.eye(N), np.zeros((N, N))]])
from scipy.linalg import expm
def squeezed(eps): Ssym = expm(eps*JN @ Hs); return Ssym @ Gv @ Ssym.T
dSsq = (entropy(restrict(squeezed(de))) - entropy(restrict(squeezed(-de))))/(2*de)
print(f'G3 TOOTH squeeze: dS_D/de = {dSsq:.6e} (nonzero)')
