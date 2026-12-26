"""Package 281 r4 - extension of verify_281.py (executed inside it; shares check, sp, rng).

Checks algebra and finite-dimensional numerics only; output is a check, not a proof.

T10 Family dependence of delta S_D at fixed delta<Phi> (P2-F3 / P5-F2, decision R4-D1).
    Two coupled oscillators x1, x2 (H = sum p_i^2/2 + w^2 x_i^2/2 + g x1 x2) in a truncated Fock basis;
    region D = site 1; |0> the ground state (Gaussian, even). Four families through |0>:
      (a) squeezing direction: psi_s = |0> + s v, v = (x1^2 - <x1^2>)|0> normalised (two-particle, even):
          d<x_i>/ds = 0 exactly (parity), but dS_1/ds = 2 Re<0|H_1|v> != 0 (H_1 = -ln rho_1, quadratic);
          the finite-difference derivative of S_1 agrees with the first-law formula Tr(d rho_1 H_1);
      (b) coherent (Weyl) shift by a local displacement on site 1 and by a global one on both sites:
          d<x_1>/ds != 0 and S_1 unchanged (to truncation accuracy) - a shift of the mean at fixed covariance;
      (c) one-particle superposition |0> + s u, u = x1|0> normalised (odd): d<x1>/ds != 0 and dS_1/ds = 0
          (parity of H_1), i.e. at first order it is the coherent family of (b);
      (d) mixture toward a one-particle state, rho_s = (1-s)|0><0| + s|u><u|: d<x_i>/ds = 0 and dS_1/ds != 0.
    Teeth: the squeezing derivative is checked against zero with a margin; the parity argument is checked by
    confirming <0|H_1|u> = 0 while <0|H_1|v> != 0.
T11 Identity behind the E16 clause: with h = cT, the block action (1/2) int T E[T] (eq:EH-lin) equals the
    linearised Einstein-Hilbert action (1/(64 pi G_T)) int h E[h] (from S^(2) = -(1/(32 pi G)) int h G1[h],
    G1[h] = -(1/2) E[h] on traceless h, ch07) iff G_T = c^2/(32 pi), the value in the remark after thm:mT;
    then eq:Top-norm with lam = -2/c and G_eff = G_A holds iff G_T = G_A; with lam = +2/c it holds iff
    G_T = -G_A (the appH sentence on the sign of eq:T-def).  Teeth: lam = -1/c does not give G_T = G_A.
"""
import numpy as _np


def _osc_ops(n):
    a = _np.diag(_np.sqrt(_np.arange(1, n)), 1)
    x = (a + a.T) / _np.sqrt(2.0)
    p = 1j * (a.T - a) / _np.sqrt(2.0)
    return a, x, p


def _entropy(r):
    ev = _np.linalg.eigvalsh((r + r.conj().T) / 2)
    ev = ev[ev > 1e-15]
    return float(-_np.sum(ev * _np.log(ev)))


def _rho1(psi, n):
    m = psi.reshape(n, n)
    return m @ m.conj().T


def _rho1_mixed(R, n):
    return _np.einsum('ajbj->ab', R.reshape(n, n, n, n))


_n = 26
_w, _g = 1.0, 0.45
_a, _x, _p = _osc_ops(_n)
_I = _np.eye(_n)
_X1, _X2 = _np.kron(_x, _I), _np.kron(_I, _x)
_P1, _P2 = _np.kron(_p, _I), _np.kron(_I, _p)
_H = 0.5 * (_P1 @ _P1 + _P2 @ _P2) + 0.5 * _w ** 2 * (_X1 @ _X1 + _X2 @ _X2) + _g * _X1 @ _X2
_ev, _V = _np.linalg.eigh((_H + _H.conj().T) / 2)
_psi0 = _V[:, 0].astype(complex)
_r0 = _rho1(_psi0, _n)
_lam, _U = _np.linalg.eigh((_r0 + _r0.conj().T) / 2)
_keep = _lam > 1e-14
_H1 = -(_U[:, _keep] * _np.log(_lam[_keep])) @ _U[:, _keep].conj().T   # modular Hamiltonian on the support
_H1full = _np.kron(_H1, _I)
_S0 = _entropy(_r0)
check("T10.0 ground state is entangled across the two sites (S_1 > 0) and truncation is converged",
      _S0 > 1e-3 and abs(_psi0.reshape(_n, _n)[-3:, :]).max() < 1e-8, "S_1 = %.6f" % _S0)


def _family_derivs(dpsi, h=1e-5):
    def st(s):
        ps = _psi0 + s * dpsi
        ps = ps / _np.linalg.norm(ps)
        return ps
    pp, pm = st(h), st(-h)
    dS = (_entropy(_rho1(pp, _n)) - _entropy(_rho1(pm, _n))) / (2 * h)
    dx1 = (_np.vdot(pp, _X1 @ pp) - _np.vdot(pm, _X1 @ pm)).real / (2 * h)
    dx2 = (_np.vdot(pp, _X2 @ pp) - _np.vdot(pm, _X2 @ pm)).real / (2 * h)
    first_law = 2 * _np.vdot(_psi0, _H1full @ dpsi).real
    return dS, dx1, dx2, first_law


# (a) squeezing direction
_v = _X1 @ _X1 @ _psi0
_v = _v - _np.vdot(_psi0, _v) * _psi0
_v = _v / _np.linalg.norm(_v)
_dS, _dx1, _dx2, _fl = _family_derivs(_v)
check("T10a squeeze |0>+s v: d<x1>/ds = d<x2>/ds = 0", abs(_dx1) < 1e-8 and abs(_dx2) < 1e-8,
      "%.2e %.2e" % (_dx1, _dx2))
check("T10b squeeze: dS_1/ds != 0", abs(_dS) > 1e-2, "dS/ds = %.6f" % _dS)
check("T10c squeeze: dS_1/ds equals the first-law value 2 Re<0|H_1|v>", abs(_dS - _fl) < 1e-5 * max(1, abs(_fl)),
      "%.8f vs %.8f" % (_dS, _fl))

# (c) one-particle superposition (odd direction)
_u = _X1 @ _psi0
_u = _u / _np.linalg.norm(_u)
_dSc, _dx1c, _dx2c, _flc = _family_derivs(_u)
check("T10d one-particle superposition: d<x1>/ds != 0, dS_1/ds = 0 (parity)",
      abs(_dx1c) > 1e-2 and abs(_dSc) < 1e-7 and abs(_flc) < 1e-10, "dx1 %.4f dS %.2e" % (_dx1c, _dSc))
check("T10e teeth: <0|H_1|u> = 0 while <0|H_1|v> != 0",
      abs(_np.vdot(_psi0, _H1full @ _u)) < 1e-10 and abs(_np.vdot(_psi0, _H1full @ _v)) > 1e-3)


# (b) coherent shifts: local on site 1 and global on both sites
def _expm_h(Hm, t):
    e, W = _np.linalg.eigh((Hm + Hm.conj().T) / 2)
    return (W * _np.exp(-1j * t * e)) @ W.conj().T


_s = 0.05
_Dloc = _expm_h(_P1, _s)                          # exp(-i s p1): shifts x1 by s
_Dglob = _expm_h(_P1 + 0.7 * _P2, _s)             # Weyl shift on both sites (commuting local factors)
for _tag, _Dop in (("local", _Dloc), ("global", _Dglob)):
    _ps = _Dop @ _psi0
    _dx = (_np.vdot(_ps, _X1 @ _ps) - _np.vdot(_psi0, _X1 @ _psi0)).real
    _dS1 = _entropy(_rho1(_ps, _n)) - _S0
    check("T10f coherent shift (%s): <x1> moves by s, S_1 unchanged" % _tag,
          abs(_dx - _s) < 1e-6 and abs(_dS1) < 1e-7, "d<x1> %.8f dS %.2e" % (_dx, _dS1))
# connected covariance unchanged along the global shift (fixed covariance)
_ps = _Dglob @ _psi0


def _cov(ps, A, B):
    return (_np.vdot(ps, A @ B @ ps) - _np.vdot(ps, A @ ps) * _np.vdot(ps, B @ ps))


_ok_cov = all(abs(_cov(_ps, A, B) - _cov(_psi0, A, B)) < 1e-7
              for A in (_X1, _X2, _P1, _P2) for B in (_X1, _X2, _P1, _P2))
check("T10g coherent shift: connected two-point functions unchanged (fixed covariance)", _ok_cov)

# (d) mixture toward the one-particle state u
_R0 = _np.outer(_psi0, _psi0.conj())
_Ru = _np.outer(_u, _u.conj())
_hh = 1e-6
_Rs = (1 - _hh) * _R0 + _hh * _Ru
_dSd = (_entropy(_rho1_mixed(_Rs, _n)) - _S0) / _hh
_dxd = (_np.trace(_Rs @ _X1) - _np.trace(_R0 @ _X1)).real / _hh
_fld = _np.trace((_rho1_mixed(_Ru, _n) - _r0) @ _H1).real
check("T10h mixture toward one-particle state: d<x1>/ds = 0, dS_1/ds != 0 (= Tr(d rho_1 H_1))",
      abs(_dxd) < 1e-6 and abs(_dSd) > 1e-1 and abs(_dSd - _fld) < 1e-3 * abs(_fld),
      "dS %.5f first-law %.5f" % (_dSd, _fld))

# ---------------- T11 ----------------------------------------------------------------------
_c, _G, _GA, _GT = sp.symbols("c G G_A G_T", positive=True)
_E = sp.symbols("E")  # stands for int T E[T] (a nonzero number)
_block = sp.Rational(1, 2) * _E
_eh = (_c ** 2 / (64 * sp.pi * _G)) * _E           # h = cT in (1/(64 pi G)) int h E[h]
_solG = sp.solve(sp.Eq(_block, _eh), _G)
check("T11a block action = linearised EH action of h = cT iff G_T = c^2/(32 pi)",
      _solG == [_c ** 2 / (32 * sp.pi)], str(_solG))
_GTval = _c ** 2 / (32 * sp.pi)
_norm_minus = sp.Eq(-2 / _c, -_c / (16 * sp.pi * _GA))     # eq:Top-norm with lam = -2/c, G_eff = G_A
_sol = sp.solve(_norm_minus, _GA)
check("T11b eq:Top-norm with lam = -2/c and G_eff = G_A <=> G_A = G_T",
      len(_sol) == 1 and sp.simplify(_sol[0] - _GTval) == 0, str(_sol))
_GAs = sp.symbols("G_As", real=True)
_sol_plus = sp.solve(sp.Eq(2 / _c, -_c / (16 * sp.pi * _GAs)), _GAs)
check("T11c with lam = +2/c (eq:T-def sign) the condition is G_A = -G_T",
      len(_sol_plus) == 1 and sp.simplify(_sol_plus[0] + _GTval) == 0, str(_sol_plus))
_sol_bad = sp.solve(sp.Eq(-1 / _c, -_c / (16 * sp.pi * _GA)), _GA)
check("T11d teeth: lam = -1/c does not give G_A = G_T",
      len(_sol_bad) == 1 and sp.simplify(_sol_bad[0] - _GTval) != 0, str(_sol_bad))
