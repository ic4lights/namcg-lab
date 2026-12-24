# JOURNAL 266-b-state-term-balance (round 1)

## 2026-12-22 checkpoint 1
- PRE appH sha1 6f43d09160d8c32a2de68688978f2a1cd94162cc ; bib f41cd0c0461d0c7574b3d0dd38da216a6cd87629 (verified live).
- Read: appH L2215-2265 (B missing step, exact criterion), L3561-3662 (item 265), review-265-r2 (H1-H8, relaxations), frontier post265.
- Idea under test: (a) first law double counting: if S_D Lambda^2 part is c_A*A only, delta<H_D> at Lambda^2 equals the same defect (identity, not compensator).
  (b) weighted-area: if the Lambda^2 coefficient is a local function of rho (density weight of the fluctuation measure rho d^4x = sqrt(G) rho^{-1} d^4x), small-ball fixed-volume change of the weighted area carries (nabla nabla - G box) ln rho terms -> compare with S = -nabla nabla ln rho + 1/2 G box ln rho + T-terms.

## checkpoint 2 (analysis decided)
Read also: appH L2806-2911 (257), L4047-4068 (which first law), L4169-4188 (fixed-state vs smooth replica, c_A=2 vs 0 at (6,2), LM dynamical metric), L4190-4205 (weighted a_1 vanishes pointwise at (6,2)), ledger 253/256/265.
Structure of result (no-go fork + exact characterisation):
 R1 (exact) CHM moment: int_B (l^2-r^2)/(2l) X dV_h = (4pi/15) l^4 X(p) + O(l^6) on curved 3-geometry -> 265 defect = first-law form with stress (c_A/2pi) S (conserved where J=0). Balance <=> state term with CHM moment -(c_A/2pi) dS_nn.
 R2 (exact) within the one-loop Gaussian vacuum family the first-law term delta<H_D^(0)> IS delta S_D (L2236-2250): not an additional term -> H7 relaxation vacuous inside the family (given local expansion, Lambda^2 part exhausted by area term).
 R3 (exact, Gaussian) displaced (coherent) states: S_D invariant -> classical tree / Maxwell-axion background carries no first-order entropy -> relaxation 3 (classical) supplies zero.
 R4 (exact) Hilbert stress of tree action int rho G^{mu nu} eta_{mu nu} = int (detG)^{1/4} G^{-1}.eta : T = -2 rho^{-1}(eta - 1/4 G tr_G eta), traceless, no derivatives -> CHM moment nonzero at constant block on delta rho=0 -> cannot be the compensator (would spoil 256).
 R5 (from page) at (6,2) weighted a_1 = 0 pointwise -> no Lambda^2 vacuum-polarisation stress -> fixed-state replica (c_A=2) defect has no one-loop compensator; smooth replica c_A^sm=0 -> no defect. Lambda^2 stationarity on these balls <=> c_A = 0 (conditional on Dirac local expansion).
 Forks ranked: replica selection; sudden/unrelaxed state; mass-split order m^2 (F); edge modes symplectic gauge sector.
Scripts planned: chm_moment.py, gaussian_first_law.py, tree_stress.py, weighted_area.py.

## checkpoint 3 (scripts done)
- chm_moment.py/_out: M1 CHM moment (4pi/15) l^4 X(p)+O(l^6) on curved 3-geometry; M2 weighted area f(p)A+(2pi/3)l^4 Lap f+O(l^6); M3 balance algebra; teeth fire.
- tree_stress.py/_out: Hilbert stress of rho G^{mu nu}eta_{mu nu} = -2 rho^{-1}(eta - G tr_G eta/4), traceless, Weyl-invariant density; at constant blocks on dPf=0 constant directions dT_nn != 0 (45/8, -5/2, 4, -16/3 ...) where area defect = 0 -> excluded.
- gaussian_first_law.py/_out: G1 first law (1/2)Tr(h dGamma)=dS rel 1.5e-9 (thermal beta=2 reference; tooth doubles -> rel 1); G2 displacement leaves Gamma,S fixed while local energy changes at first order about a coherent reference (-2.342); G3 squeeze tooth dS=0.147.
- Key reading found: ch06 eq:first-law / eq:first-law-zero / prop:ward: ass:EE in first-law form contains 2pi/kappa int xi d<T^op> + dA/4G = 0, T^op = metric variation of the block's quadratic action. So the required compensator = state term with CHM moment -(c_A/2pi) dS_nn (T^eff=(c_A/2pi)S); GR first-law form identified.
- Decision: compact payload before the interface-deformed cone anchor (L3663).

## checkpoint 4 (r1 complete)
- payload_r1_crlf.tex INS 63db5e44... 4290 B; POST 04a0ef2a... 1524858 B; CERT PASS (0 undefined, Overfull 0).
- proposal-r1.md written. Milestone: none. 3(c) not triggered.

## round 2 (2026-12-22)
- F1a/F1b/F2/F3 verbatim, F7 adopted; F5 avenue 1 rescoped; F6 displacement_product_r2.py; M2 recorded.
- INS 8f0855bd 4428 B 52 CRLF; POST 85ed18dc 1524996 B; CERT PASS (0 undef, 0 overfull). proposal-r2.md written.
