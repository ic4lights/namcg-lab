# Proposal 255-b-w-relative-twist-response, round 1

## Result

**Headline.** I computed the entropy response of the actual Renyi cover `w` exactly in the twist. I did not expand
in the displacement `Delta_n`. The outcome is positive and finite, which addresses the obstruction item 254 found.
The full chain then splits cleanly into a stationary twist part and an area part. On the area part, the
`delta rho = 0` test gives `delta S_D|_{LUV^2} = 0` on every rotation-invariant direction with no flux through
Sigma. That vanishing is kinematic (symplectic flux conservation). So it does **not** single out the fixed-volume
class.

What is established, by class:

1. **Exact-twist response of `w` (matrix level; derivation plus checks; positive).**
   - *Transport rule.* At `n = 1` the radial profile is `X X^+ = Phi(N)`. It is transported to the cover as
     `w w^+ = Phi(J)`, that is `mu^2_{np+r} = Phi(p + r/n)`. For `Phi = x + 1` this is the integrated `w`. In
     the Poisson limit it is the pull-back of the radial profile.
   - *Response formula.* At first order in `eps` and **all orders in the twist**, each block `(r,s)` and
     sector `l` changes its heat trace by `-t Tr(V e^{-tK}) = -t Int e^{-t lam} rho_V(lam) dlam`. This tends to
     `-rho_V(0+)` (Abelian limit).
   - *Exact threshold facts.*
     - The `(0,s)`, `l = 0` chain equals `Laguerre(a = s/n)` minus `a/2` at the tip site. Its spectral density
       at the tip is `4 lam^a / Gamma(1+a)` to leading order, by Aronszajn-Krein with the integrated
       `1 - (a/2)(1/a) = 1/2`. Hence the response is `O(t^{-a})`, with no constant, for every `V` of finite
       support.
     - On untwisted `l = 0` sectors the threshold vector is the identity's coefficient sequence, and `V 1 = 0`.
       So `rho_V = O(lam^2)` wherever the tip density is bounded (exact for `alpha = 0`: `-2t/(1+t)^3`).
   - *Numerics.* For `n = 2,3,4`, every twisted block and four profile classes, all responses decay as
     `t^{-|L|}`. They are K-independent, so there is no `ln K`. The `n = 1` block response is exactly 0.
   - *Rescaling and shift.* The rescaling `g = x + 1` is exact (`dK = K`). The common offset shift decays.
   - *Teeth.* A one-sided offset shift (which changes `L`) leaves constants of magnitude 0.40-0.58 at `t = 1e4`. A tip
     potential on an untwisted `l = 0` sector leaves the exact constant `-v`.
   - *Consequence.* The twist factor (1/6 per component) is unchanged under
     `g = alpha (x+1) + beta + h`, with `h` summable. So `delta S_D|_{LUV^2} = 0` along these deformations,
     **component by component** (scalar, ghost, `a^3`, `a^4`). It therefore holds for any weighting, ghost
     weight included.
2. **Evaluation on `delta rho = 0` (Poisson limit; exact).**
   - *Inside w's class.* Within the block class with constant `Theta^{34}` (where `w` lives), the only
     `delta rho = 0` direction is the constant relative rescaling. Along it the twist factor is inert and the
     response is the area term alone, which is nonzero per unit coordinate area.
   - *Area-density identity (any varpi).* For arbitrary first-order `varpi` about the constant block, I show
     the first-order G-area density on Sigma is `-(2/theta2) iota* delta omega`. Mixed components of `G^{-1}`
     are first order but do not enter the induced metric. Hence `delta A_G(Sigma) = -(2/theta2) x (flux of
     delta omega through Sigma)`. The flux vanishes when `iota* varpi = o(1/R)`, in particular for every
     compactly supported `delta omega`, because `H^2_c(R^4) = 0`.
   - *Combination with the integrated DtN area formula.* This gives `delta S_D|_{LUV^2} = 0` on every
     rotation-invariant `delta rho = 0` direction with zero flux. An explicit Gaussian example has nonconstant
     area density.
3. **What 2 means for Problem B (bounded; redirects).**
   - The vanishing uses neither `delta rho = 0` nor the field equations. `Int delta rho d^4x = 0` holds
     automatically too.
   - So at first order about the constant block, the `LUV^2` entropy of the whole plane carries **no**
     fixed-volume stationarity content. It is stationary by symplectic flux conservation.
   - For a bounded region `D` of Sigma, the change is `-(2/theta2) oint_{dD} iota* varpi`, which is generically
     nonzero. That is where a local (diamond) stationarity condition would have to come from.

**What is not established.** `delta S_D = 0` from the microscopic dynamics for the allowed fixed-volume class is not
derived. Nor are Assumption `ass:EE`, the area-term relation to the emergent metric, or the logarithmic and finite
terms. I also do not show that `w_Phi` with `Phi != x+1` realises `Tr rho_D^n` of the deformed state. Problem B
stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem:** B (replica Ward identity). The ledger label at appH L2203-2205 reads verbatim: "Status: OPEN.
  Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived."
- **Original target:** the missing step at appH L2225-2234. It asks to derive `delta S_D = 0` from the microscopic
  dynamics for the allowed fixed-volume variations, and to establish the area contribution and its relation to the
  emergent metric without presupposing it.
- **Chapter 17:**
  - ch17 L664-665: "Problem B: derive the fixed-volume tensor-block stationarity from the microscopic action, not
    only for conformal variations."
  - Completion item 2 (ch17 L707-710): "Problem B is a lemma: Assumption ass:EE is no longer an assumption,
    fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke
    Assumption ass:dictionary."
  - These agree with the ledger, so there is no discrepancy.
- **Critical-path set (re-derived):** A, B, C, D1, E, F, G-derived, N, from ch17 L650-676 and L695 onwards. H, I and J
  are optional.
- **Dependencies:**
  - The area-coefficient half is F-gated (appH L2998-3001: the coefficient is "only named 1/(4G_eff)"; its
    identification "depends on the open Problem F").
  - A gates the DERIVED label, because the chart, wedge and Poisson limit use `ass:dictionary`, as the
    integrated paragraphs state.
  - The stationarity content is ungated.
- **Frontier target:** `recommended_next_target_post254` = `B.stationarity-w-relative-twist-block-response` (review-254-r2
  ranked relaxation 1; ledger ## 254 lead 1).
- **Classification of this package:** PROGRAMME-CONDITIONAL derivation within its class, with a bounded redirect.
  It is not DERIVED for the critical path.

## Source reading

**Coverage: digest + targeted reads.** This is not a full scan; no definition, assumption, scope or status passage
is changed.
- **Digest:** `make_digest --check` gave DIGEST CURRENT, with `dirty-chapters: yes`. On a dirty tree that is no
  evidence of freshness, so I re-hashed appH. The live sha1 is `4346586cce850c3db2e9ca5bae728066a064f5ce`
  (1,423,305 B), which equals the PRE pin.
- **Read in full:**
  - appH L2196-2605: the B entry, the missing step, the item-251 criterion and counted family, the fixed-volume
    correction, and the item-252, 253 and 254 paragraphs.
  - appH L2987-3050 (which first law; the replica insertion identity).
  - appH L3309-3490:
    - Schwinger-Dyson insertion; measure Jacobians;
    - algebra replica; Dirac on the algebra replica;
    - Renyi trace with the coordinate matrix `w` and its column sum;
    - nonconstant-Theta modular flow;
    - rotation-covariant `delta rho = 0` directions;
    - Dirichlet-to-Neumann paragraph; the `P_*` paragraph.
  - ch06 L55-80 (`ass:EE`); ch03 L105-130 (`eq:LUV-def`); ch17 L650-710; appB L155-170 (fixed volume).
  - Ledger blocks ## 252-254.
  - Item 254: `review-r2.md` (in full), `proposal-r1.md` §3-4, `verify254.py` (machinery reused: the chain
    construction and the Duhamel trace), and the frontier entry `recommended_next_target_post254`.
- **Label check:** `python scripts/label_index.py ass:EE` gave 1 definition (ch06:71) and 19 use sites. I read the
  ones bearing on this claim (appH 2600, 3002, 3410, 3439, 3461, 3474). The only `\ref` in the payload is
  `ass:EE`.
- **Unreadable files:** none.

## Research and reasoning

### 1. The pull-back cover and the exact first-order response

**Setting.** This is the setting of the Renyi-trace paragraph (appH L3385-3410) and of the item-254 paragraph. We
use `2 theta = 1`.
- At `n = 1` a rotation-covariant background is the weighted shift with `X X^+ = Phi(N)`.
- The integrated `w` has offsets `c_r = 1 + r/n` and `w w^+ = 2theta(J + c)`, with `J` of spectrum `N_0/n` on
  the cover. Equivalently, `mu^2_{np+r} = Phi_0(p + r/n)` with `Phi_0(x) = x + 1`.

**Transport rule (definition; Poisson-limit justification).** For a deformed profile, set `w w^+ = Phi(J)`.
- In the Poisson limit `X X^+ ~ r^2`, and `N` counts symplectic cells inside radius `r`.
- On the `n`-sheeted cover, the circle at radius `r` encloses `n` times the symplectic area.
- The integrated `w` places it at cover index `J = N(r)` (constant Theta: `r^2 = 2theta J`).
- So `w w^+ = Phi(J)` is the matrix transcription of the pull-back of the radial profile `F`. That pull-back is
  the fixed-state replica of the nonconstant-Theta paragraph (L3423).
- **Not shown:** that `w_Phi` realises `Tr rho_D^n` of the deformed state. This is recorded as a premise in the
  payload.

**Exact response.** In the block `(r,s)` and the sector `l`, the chain `K` of the Renyi paragraph is built from the
left weights `Phi(p + r/n)` and the right weights `Phi(p + s/n)` (`chain()` in `verify255.py`, identical to
`verify254.blockchain`).
- Under `Phi -> Phi + eps g`, `K` changes at first order in `eps` by the symmetric Jacobi matrix
  `V = dchain(...)`. This is an exact derivative, with no expansion in the twist `L = l + (s-r)/n`.
- Duhamel gives

      d_eps Tr e^{-t(K + eps V)} |_0 = -t Tr(V e^{-tK}) = -t Int_0^inf e^{-t lam} rho_V(lam) dlam ,

  where `rho_V` is the density of `Tr(V E_K(.))`.
- **Abelian limit:** if `rho_V` is continuous at `0+`, then `t Int e^{-t lam} rho_V -> rho_V(0+)`. So the
  large-`t` constant of the first-order response is `-rho_V(0+)`.
- This replaces item 254's first-order-in-`Delta` object, whose continuation diverges as `ln K`. Here the
  derivative is taken at **fixed finite twist**.

### 2. Threshold behaviour (exact parts)

- **Laguerre (exact).** Take the Jacobi matrix with diagonal `2m+1+alpha` and off-diagonal
  `-sqrt((m+1)(m+1+alpha))`.
  - Its orthonormal polynomials are the normalised Laguerre `L_m^{(alpha)}`, so the spectral measure of `e_0` is
    `lam^alpha e^{-lam} dlam / Gamma(1+alpha)`.
  - A tip potential `V = v |0><0|` therefore gives `-v t (1+t)^{-1-alpha}`: the constant `-v` for `alpha = 0`,
    and `-v t^{-alpha}(1 + O(1/t))` for `alpha > 0` (A1, machine-exact to < 1e-7).
  - An adjoint conductance change at `alpha = 0`, `V = kappa (e0 - e1)(e0 - e1)^T`, has `V 1 = 0`, and
    `p_0 - p_1 = lam`. So the response is `-2 kappa t/(1+t)^3`, with no constant (A2, exact).
- **Block (0,s), l = 0 (exact identification).** Diagonal `p + q + c_r + c_s - 1 = 2p + 1 + a` for `p >= 1`, and
  `(c_r + c_s)/2 = 1 + a/2` at `p = 0`. Off-diagonal `-sqrt((p+1)(p+1+a))`. Hence `K = J_a - (a/2)|0><0|`
  (A3; this is the identification already used at appH L3398).
  - By Aronszajn-Krein, `F_K = F_J/(1 - (a/2) F_J)`. Since `F_J(0) = 1/a`, the denominator at threshold is `1/2`.
    Then `Im F_K(lam + i0) = 4 Im F_J (1 + o(1))`, and `mu_K'(lam) = 4 lam^a/Gamma(1+a) + o(lam^a)`.
  - The orthonormal polynomials of `K` are polynomials, so they are finite at `lam = 0`. Hence
    `rho_V(lam) = <p(lam), V p(lam)> mu_K'(lam) = O(lam^a)` for finitely supported `V`, and the response is
    `O(t^{-a})`: **no constant**.
  - A4 checks the coefficient `-4`:
    - `t^a R(t) = -3.9521, -3.9951` at `t = 1e3, 1e4` for `a = 1/2`;
    - `-4.0914, -4.0257` for `a = 2/3`;
    - for `a = 1/4` the deviation from `-4` shrinks by `0.6007` per decade, against `10^{-1/4} = 0.5623`. This
      matches the subleading `lam^{2a}` term.
- **Diagonal blocks (exact mechanism).**
  - `Box` annihilates the identity for every configuration, so `K_eps 1 = 0` for all `eps`. Hence `V 1 = 0`.
  - The threshold eigenvector of the `l = 0` chain is `p(0) = 1`, because the recurrence from `p_0 = 1` with
    `K 1 = 0`.
  - With `V` symmetric, `<p(lam), V p(lam)> = <p(lam) - 1, V(p(lam) - 1)> = O(lam^2)`. So
    `rho_V = O(lam^2)` wherever `mu'` is bounded near 0. This is exact for `alpha = 0` (A2).
  - The numerics give `t^{-2}`: decade ratio `0.0102` for all three diagonal blocks tested (B2).
- **Twisted sectors in general.** For `|L| in (0,1)`, Krein tails `t^{-|L|}` are the integrated statement at L3398.
  The numerics below show the first-order response decays as `t^{-|L|}` in every twisted sector tested. I do not
  prove `rho_V = O(lam^{|L|})` for the associated-Laguerre chains with `r > 0`, so this part is "within these
  checks".

### 3. Numerical evidence (reproduction pack below)

**Method.** I used `resp_stream`: eigenvalues `<= Lam` of the truncated chain (LAPACK bisection), the exact
eigenvectors of the truncation by forward recurrence from the tip, streamed. I validated it against the Laguerre
closed form to `< 1e-7` (A1) and against full `eigh_tridiagonal` (exploration). The sizes are `M = 2e5` sites,
`t = 3e2, 3e3, 3e4`, and `t <= M/6`, so the truncation edge is not reached.

- **B1** (`g_B = (x+1) e^{-x/8}`, all 10 twisted blocks for `n = 2,3,4`, `l = 0, -1`): 20/20 pass the decade test
  `R(3e4)/R(3e3) = 10^{-|L|}` within 25%.
  - Ratio/prediction pairs:
    - `0.3041/0.3162` and `0.3180/0.3162` for `n=2 (0,1)`;
    - `0.5298/0.4642` and `0.2175/0.2154` for `n=3 (0,1)`;
    - `0.2117/0.2154` and `0.4526/0.4642` for `n=3 (0,2)`;
    - `0.6421/0.5623` and `0.1795/0.1778` for `n=4 (0,1)`;
    - the others are in `verify255_B1_output.txt`.
  - `t^{|L|}R` is flat across the last decade: for example `-0.4673 -> -0.4700` for `n=2 (0,1), l=-1`, and
    `-0.2803 -> -0.2733` for `n=3 (0,2), l=-1`.
  - A nonzero constant would push the ratio to 1.
- **B2** (`g_A` finite support, `g_C` a bump at `x = 20`, `g_D = (x+1)^{-3/2}`, on the `n = 3` twisted blocks):
  18/18 pass.
  - Diagonal blocks: `t^{-2}`.
  - Common shift `g = 1` (pull-back): 6/6 decay as `t^{-|L|}`.
  - **Teeth:** the one-sided shift (classes `s` only) changes `L`. It leaves `R(1e4)` equal to:
    - `-0.5125, -0.4802, -0.5765` for `l = 0`;
    - `+0.4509, +0.3987, +0.4558` for `l = -1`;

    and it fails the same decade test (6/6 + 6/6 controls fired).
- **C** (all sectors `|l| <= 40`, full eigenvectors):
  - The `n = 1` block response vanishes: `|.| <= 5.3e-11` for `t <= 80`, and `1.6e-14` at `t = 320` with
    `M = 3000`. This is the item-254 lemma for finitely supported displacements, here also for `g_B`. Teeth: the
    individual sectors respond, for example `-0.2850` for `l = 0`, `t = 5`.
  - Doubling `M` from 1500 to 3000 changes the twisted-block totals by at most `2.0e-14` for `t <= 80` and `< 1e-7` at
    `t = 320`. So there is **no `ln K`**, in contrast with item 254's first-order-in-`Delta` growth `-(a^2/4) ln K`.
  - Sectors `4 <= |l| <= 40` contribute `9.6e-4` at `t = 80` and `1.1e-5` at `t = 320`.
  - The per-column response decreases.
  - Rescaling: `dK = K` exactly, so the response is `t d_t H` and has no constant.

### 4. Entropy of `w` along these deformations

**Factorisation.** With `Theta^{34}` constant, the operator of each realised component is
`A_12(w) (x) 1 + 1 (x) A_34`.
- The heat trace factorises. The `LUV^2` term is (twist factor) x (transverse-plane factor). This is the
  integrated procedure: the column sum `(1/12)(1/n - n)`, then `1/6` per component under `(1 - n d_n)` and the
  commutative-cone continuation (L3399-3404).
- Every block has a first-order response with no large-`t` constant at every integer `n`, for
  `g = alpha(x+1) + beta + h` (exact for `alpha`; numerics for `beta`; the exact mechanism plus numerics for `h`).
  So the per-column constant is unchanged at every integer `n`, and so is its continuation.
- `A_34` is untouched, so `delta S_D|_{LUV^2} = 0`.

**Components.** The scalar, ghost, `a^3` and `a^4` components all carry `Box` in this class (L3386). So the
vanishing holds component by component, for any weights. The ghost-weighting question (frontier edge
`B.stationarity-ghost-entropy-weighting`) is therefore **not needed** for this vanishing. It is needed only for the
coefficient, which is F-gated. `a^1 +- i a^2` are not realised by `w` (L3402) and are not covered.

**`delta rho`.** These deformations change `rho = f b`. Within the block class with constant `Theta^{34}` the only
`delta rho = 0` direction is the constant relative rescaling. This is the integrated statement at L3439 ("the two
modes with delta rho = 0 ... are only constant rescalings").

### 5. The `delta rho = 0` directions: flux of `delta omega` through Sigma (Poisson limit)

**Setting.** Take `Theta_bar = diag-block(theta1, theta2)`, so `omega_bar_12 = -1/theta1` and
`omega_bar_34 = -1/theta2` (E0). Let `omega = omega_bar + eps d varpi` with `varpi` arbitrary.
- The integrated paragraphs use `G^{-1} = Theta Theta^T`. This reproduces the block metric `G = f^2(...) + b^2(...)`
  of L3418 and the statement at L3450 ("block along Sigma is `(Theta^{34})^2` times the identity").

**Area density.**
- `delta(G^{-1})^{ab}` for `a,b in {3,4}` involves only `delta Theta^{34}`, because `Theta_bar` is block.
- The mixed `delta(G^{-1})^{ia}` are generically first order, and E1 teeth confirms they are nonzero. They drop out
  of the induced metric at first order, because `delta G_ab = -G_bar_aa delta G^{ab} G_bar_bb` with `G_bar` block.
- So `d_eps sqrt(det G_Sigma) = -2 delta omega_34/theta2`, with the other five components absent. E1 is exact in
  sympy for generic symbolic `delta omega`. It agrees with the integrated "-2 delta omega_34|_Sigma/theta_2" at L3450.

**Density.** `d_eps Pf(omega) = -(theta1 dw12 + theta2 dw34)/(theta1 theta2)` (E2). This is the integrated
`delta rho = 0` condition.

**Flux identity.**

    delta A_G(Sigma) = -(2/theta2) Int_Sigma iota* delta omega = -(2/theta2) lim_R oint_{|y|=R} iota* varpi .

- It vanishes when `iota* varpi = o(1/R)`.
- A compactly supported closed 2-form on `R^4` is `d` of a compactly supported 1-form, because `H^2_c(R^4) = 0` by
  Poincare duality (`H^2_c(R^4) ~ H^2(R^4)^* = 0`). So every compactly supported `delta omega` has zero flux
  through Sigma.

**Explicit allowed direction (E3, exact).** Take `q = x3^2 + x4^2`, `k = (1 - 2x3^2) e^{-q}`,
`A = -(theta2/2theta1) e^{-r^2} k`, `B4 = (1 - r^2) e^{-r^2} x3 e^{-q}` and `B3 = C = 0`. Then:
- `theta1 dw12 + theta2 dw34 = 0` identically;
- `dw34|_Sigma = k` is nonconstant;
- `Int_Sigma k = 0`.

Derivation: `dw12 = 2 d_s(sA)`, and `Int_0^s (1-s')e^{-s'} ds' = s e^{-s}`. E4 checks two random Schwartz
(non-rotation-invariant) `varpi`, and both give zero flux at two positions of Sigma. E5 gives `Int delta rho d^4x = 0`.

**Teeth.**
- The constant relative rescaling `iota* varpi = (c/2)(x3 dx4 - x4 dx3)` gives flux `c pi R^2` through a disc
  (E-T1).
- `iota* varpi = (x3 dx4 - x4 dx3)/(1+q)` gives `dw34 = 2/(1+q)^2` and flux `2 pi` (E-T2).

**Combination with the integrated DtN formula** (L3468-3471, "for every rotation-invariant varpi with
delta rho = 0 and every sector `delta S_D|_{LUV^2} = (1/48pi) Sum_s w_s tr I_s Lambda_{UV,s}^2 delta A_G(Sigma)`"):
- `delta S_D|_{LUV^2} = 0` on every rotation-invariant `delta rho = 0` direction with zero flux.
- This is a positive identity. But the vanishing of `delta A_G(Sigma)` uses neither `delta rho = 0` nor any field
  equation.
- Wherever the area formula holds, the `LUV^2` term on the infinite plane therefore **does not distinguish the
  fixed-volume class**. It is stationary by symplectic flux conservation.

**A `rho`-dependent prefactor.** If `G^{-1}` carried a prefactor depending on `rho` (a Steinacker-type convention),
the area density would gain a multiple of `delta rho`. That multiple vanishes on the `delta rho = 0` class, so the
conclusion there is convention-independent.

**Literature.** No citation is introduced. `H^2_c(R^n) = 0` for `n > 2` is standard (Bott-Tu, Poincare lemma with
compact supports). It is stated in words and not cited. Aronszajn-Krein and the Laguerre spectral measure are
standard. The integrated text already uses the Laguerre `m`-function `1/a`.

### 6. Comparison with the original target, and fork analysis (directives 2026-10-15 and 2026-11-20)

**The original target is not reached.**
- The missing step requires `delta S_D = 0` for the allowed class **from the dynamics**, in the regime where it
  carries the field equation: small diamonds, non-conformal tensor block, emergent metric.
- Here stationarity at order `LUV^2` on the plane Sigma holds **kinematically**. So the field-equation content is
  not at this order and geometry.

**Hypotheses of the bounded statement in section 5:**
- (K1) first order in `eps`;
- (K2) the whole infinite plane Sigma, not a bounded region;
- (K3) the `LUV^2` term with fixed proper-time limits;
- (K4) the constant block background;
- (K5) the Poisson limit and the fixed-state replica of the DtN paragraph;
- (K6) `G^{-1} = Theta Theta^T`, or any `rho`-dependent prefactor on the `delta rho = 0` class.

**Explored here:**
- (K5) relaxed towards the matrix level for the twist factor: positive (section 4). The cover's twist factor is
  inert at finite twist. This is exactly the ingredient item 254 could not get at first order in `Delta`.
- Ghost weighting: shown not to matter for the vanishing (component by component).

**Ranked open avenues (positive-aimed first):**
1. **Bounded regions (relax K2).**
   - `delta A_G(D) = -(2/theta2) oint_{dD} iota* varpi` is the first-order area change of a finite patch. This is
     the matrix analogue of the small-diamond setting of `ass:EE`.
   - Derivation-grade target: the entropy of a bounded wedge region in the matrix cover, a corner/edge
     contribution. Then show its fixed-volume variation is `eta delta A_G(D) + (bulk term)` and test it against
     the one-loop field equation.
   - Ungated for stationarity; F-gated only for `eta`.
   - Transfers: the flux identity and the twist inertness.
2. **Nonconstant background (relax K4).**
   - About a background with nonzero `d Theta`, the first-order area density is no longer a pure pull-back of
     `delta omega`. Terms `delta Theta^{3i} Theta_bar^{3i}` appear, so flux conservation no longer forces
     `delta A_G = 0`. A curvature-weighted residual is the natural candidate for a field-equation term.
   - Combines with frontier `B.stationarity-nonconstant-theta-ww-dagger-phi-j`, which consumes the transport rule
     `w w^+ = Phi(J)` and the exact-twist machinery of this package.
3. **Second order (relax K1).** The area density `omega_34^2` is quadratic, so `delta^2 A_G` is not a flux.
   Medium value: Jacobson's content is first order in the metric perturbation about a curved diamond, not second
   order about flat space.
4. **Logarithmic and finite terms (relax K3).** These depend on `f` near Sigma (L3439). They are a possible
   carrier of a `delta <H>` term at subleading order. Constraint-type.
5. *Record only (bottom).* Extending the kinematic vanishing to further sectors or presentations (for example
   `a^1 +- i a^2` or Dirac). The only plausible outcome is the same kinematic stationarity, so it is not proposed
   as a next package.

**Upstream gating.** The coefficient `eta` (and `G_A` vs `G_T`) is F-gated. What transfers to F:
- the area-term coefficient per component is twist-inert under pull-back profile changes, so it is a property of
  the transverse factor alone;
- ghost weighting enters only the coefficient.

## Claim classification

| # | claim | class |
|---|---|---|
| 1 | Duhamel / Abelian: large-t constant of the first-order response = `-rho_V(0+)` | established identity |
| 2 | Laguerre tip responses `-vt(1+t)^{-1-alpha}`; adjoint `-2kt/(1+t)^3` | established (exact) |
| 3 | block (0,s), l=0 chain = Laguerre(a) - a/2 at the tip; density `4 lam^a/Gamma(1+a)`; no constant for finite-support V | established (exact; Aronszajn-Krein), numerically confirmed (A4) |
| 4 | diagonal blocks: `V 1 = 0`, `rho_V = O(lam^2)` where `mu'` is bounded | established mechanism; boundedness exact at alpha=0, numerical otherwise (t^-2) |
| 5 | twisted sectors with r>0, and the other profiles: response decays as `t^{-|L|}`, no ln K | numerical within these checks |
| 6 | rescaling `g = x+1`: `dK = K`, response `t d_t H` | established (exact) |
| 7 | `w w^+ = Phi(J)` is the Poisson-limit pull-back of the radial profile | conditional (transport rule; that it realises `Tr rho_D^n` of the deformed state is unresolved) |
| 8 | twist factor unchanged, `delta S_D|_{LUV^2} = 0` along `g = alpha(x+1)+beta+h`, component by component | conditional result (on 5, 7, and the continuation used for the commutative cone) |
| 9 | first-order G-area density on Sigma = `-(2/theta2) iota* delta omega` for every varpi | established identity (Poisson limit, `G^{-1} = Theta Theta^T`) |
| 10 | `delta A_G(Sigma) = -(2/theta2)` x flux; zero for `iota* varpi = o(1/R)` and compact `delta omega` | established (Stokes, `H^2_c(R^4)=0`) |
| 11 | `delta S_D|_{LUV^2} = 0` on rotation-invariant delta rho = 0 directions with zero flux | conditional (integrated DtN formula and its premises) |
| 12 | the LUV^2 plane entropy distinguishes no fixed-volume class at first order about the constant block | conditional consequence (bounded: K1-K6) |
| 13 | `delta S_D = 0` from dynamics for the allowed class; ass:EE; emergent-metric relation | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. There is one insertion and nothing is deleted or replaced.

**Anchor.** The payload goes immediately before the unique line (count 1, PRE L2603):

    \paragraph{The interface-deformed cone operator (model classification; not closure).}

- That line is directly preceded by a blank line, and before that by the item-254 paragraph (PRE L2519-2601, which
  ends "...Problem~B remains open and PROGRAMME CONDITIONAL.").
- The generator asserts both facts.
- All existing text is kept.

**Payload.** The canonical generator file is `payload_src_r1.tex` (LF source). The kit converts it to CRLF as
`payload_r1_crlf.tex`: 8,799 B, 96 CRLF, sha1 `53e0c9b9c0777a5453bbff3f016177ca853bad56`. The full payload follows.

```latex
\paragraph{The response of the cover \(w\) at finite twist under the pull-back of radial profiles, and the flux of \(\delta\omega\) through \(\Sigma\) (derivation within the class; not closure).}
Keep the setting of the preceding paragraph and take \(2\theta=1\). For a rotation-invariant configuration with
\(XX^\dagger=\Phi(N)\) at \(n=1\), let the cover carry \(ww^\dagger=\Phi(J)\), that is \(\mu_{np+r}^2=\Phi(p+r/n)\).
For \(\Phi(x)=x+1\) this is the coordinate matrix \(w\) of the paragraph on the R\'enyi trace. In the Poisson limit,
where \(XX^\dagger\) is \(r^2\) and \(N\) counts the enclosed symplectic area, it is the pull-back of the radial
profile to the \(n\)-sheeted cover, which at a given \(J\) encloses \(n\) times the area enclosed at \(N=J\); whether
it realises \(\operatorname{Tr}\rho_D^n\) of the deformed state is not shown here. Let \(\Phi(x)=x+1+\varepsilon g(x)\).
In the block \((r,s)\) and the sector \(\ell\), with \(L=\ell+(s-r)/n\), the chain \(K\) of the paragraph on the
R\'enyi trace then changes at first order in \(\varepsilon\), exactly in the twist, by a symmetric Jacobi matrix \(V\),
and its heat trace changes by
\[
  -t\operatorname{Tr}\bigl(Ve^{-tK}\bigr)=-t\int_0^\infty e^{-t\lambda}\rho_V(\lambda)\,\mathrm d\lambda ,
\]
where \(\rho_V\) is the density of the measure \(\operatorname{Tr}(V E_K(\cdot))\) and \(E_K\) is the spectral measure
of \(K\). If \(\rho_V\) is continuous at \(0\), this tends to \(-\rho_V(0^+)\) as \(t\to\infty\). No expansion in the
displacement \(\Delta_n\) of the preceding paragraph is made.

\emph{Threshold.} For the Laguerre Jacobi matrix of index \(\alpha\), with diagonal \(2m+1+\alpha\) and off-diagonal
\(-\sqrt{(m+1)(m+1+\alpha)}\), the spectral measure of the tip site is
\(\lambda^\alpha e^{-\lambda}\,\mathrm d\lambda/\Gamma(1+\alpha)\), so a potential \(v\) at the tip site gives exactly
\(-vt(1+t)^{-1-\alpha}\): a constant \(-v\) for \(\alpha=0\) and decay as \(t^{-\alpha}\) for \(\alpha>0\). The chain of
the block \((0,s)\) with \(\ell=0\) is this matrix with \(\alpha=a=s/n\) minus \(a/2\) at the tip site. Since
\(1-\tfrac a2\cdot\tfrac1a\neq0\), as in the paragraph on the R\'enyi trace, its spectral density at the tip site is
\(4\lambda^a/\Gamma(1+a)\) to leading order, and its generalised eigenvectors stay finite on each site as
\(\lambda\to0\). Hence \(\rho_V(\lambda)=O(\lambda^a)\) for every \(V\) of finite support, and the response decays as
\(t^{-a}\). In an untwisted sector with \(\ell=0\) the generalised eigenvector at \(\lambda=0\) is the constant
sequence, the coefficients of the identity, which every operator \(\Box\) annihilates. A deformation of a diagonal block
therefore has \(V\) annihilating it, and since \(V\) is symmetric, \(\rho_V(\lambda)=O(\lambda^2)\) wherever
the spectral density at the tip site is bounded, as for \(\alpha=0\) above.

The chains of the cover were evaluated with up to \(2\times10^5\) sites, for \(n=2,3,4\), every block with \(r<s\) and
the sectors \(\ell=0,-1\). The profiles were \(g\) of finite support, \(g=(x+1)e^{-x/8}\), a bump at \(x=20\) and
\(g=(x+1)^{-3/2}\). In each case the response decays as \(t^{-\lvert L\rvert}\) between \(t=3\times10^3\) and
\(3\times10^4\), and the diagonal blocks decay as \(t^{-2}\). Summed over \(\lvert\ell\rvert\le40\) at \(t\le320\), the
response does not change when the number of sites kept is doubled from \(1500\). The block with \(r=s=0\), the
configuration at \(n=1\), has no first-order response at any \(t\), as the statement of the preceding paragraph on
displacements of finite support requires. For \(g=x+1\) the change of each chain is the chain itself, so the response
is \(t\,\partial_t\) of the heat trace and has no constant. A common shift \(g=1\) leaves \(L\) unchanged, and its
responses decay. The same shift applied to the classes \(s\) alone changes \(L\) and leaves a constant.

\emph{Entropy.} Take \(g=\alpha(x+1)+\beta+h\), with \(\alpha\) and \(\beta\) constant and \(h\) as above. Within these
checks, no block of the cover then acquires a constant in its first-order response at any integer \(n\), and with
the continuation used for the commutative cone the twist factor is unchanged. That factor is the column sum
\(\tfrac1{12}(\tfrac1n-n)\), which gives \(\tfrac16\) per component. Since \(\Theta^{34}\) is constant, the operator of
each component is the sum of an \((x^1,x^2)\) part and an \((x^3,x^4)\) part. The \(\LUV^2\) term of the entropy is
therefore the twist factor times the factor of the transverse plane, which these deformations leave unchanged. Hence
\(\delta S_D\big|_{\LUV^2}=0\) along them for each of the scalar, ghost, \(a^3\) and \(a^4\) components separately, and
so for any weighting of these components, the ghost weight included. Computed at finite twist, the response is finite
as \(K\to\infty\), unlike its expansion in \(\Delta_n\). These deformations change \(\rho\). Within the block class
with constant \(\Theta^{34}\) the only direction with \(\delta\rho=0\) is the constant relative rescaling of the two
blocks, along which the twist factor is unchanged and the response is the area term alone.

\emph{Flux through \(\Sigma\).} Keep the Poisson limit, the constant block \(\bar\Theta\) and
\(\omega=\bar\omega+\varepsilon\,\mathrm d\varpi\) of the paragraph on rotation-covariant directions, but with
\(\varpi\) arbitrary, and take \(G^{-1}=\Theta\Theta^{\mathrm T}\), the form that gives the block metric of the
paragraph on the modular flow of the block class. The mixed components of \(G^{-1}\) on \(\Sigma\) are then of first
order, but they do not enter the induced metric at first order. For every \(\varpi\),
\[
  \delta A_G(\Sigma)=-\frac2{\theta_2}\int_\Sigma\iota^*\delta\omega
  =-\frac2{\theta_2}\lim_{R\to\infty}\oint_{\lvert y\rvert=R}\iota^*\varpi ,
\]
with \(\iota\) the inclusion of \(\Sigma\) and \(y=(x^3,x^4)\). This is \(-2/\theta_2\) times the flux of
\(\delta\omega\) through \(\Sigma\), while \(\delta\rho\) is proportional to
\(\theta_1\delta\omega_{12}+\theta_2\delta\omega_{34}\). A prefactor of \(G^{-1}\) that is a function of \(\rho\) would
add a multiple of \(\delta\rho\). The flux vanishes whenever \(\iota^*\varpi\) decays faster than \(1/R\), in particular
whenever \(\delta\omega\) has compact support, since a closed two-form of compact support on \(\mathbb R^4\) is the
exterior derivative of a one-form of compact support. With the area formula of the paragraph on the
Dirichlet-to-Neumann data, \(\delta S_D\big|_{\LUV^2}=0\) on every rotation-invariant direction with \(\delta\rho=0\)
and no flux through \(\Sigma\). Such directions with nonconstant area density exist. With \(q=(x^3)^2+(x^4)^2\) and
\(k=(1-2(x^3)^2)e^{-q}\), the choice
\[
  A=-\frac{\theta_2}{2\theta_1}\,e^{-r^2}k,\qquad
  B_4=(1-r^2)\,e^{-r^2}x^3e^{-q},\qquad
  B_3=C=0
\]
has \(\delta\rho=0\), \(\delta\omega_{34}|_\Sigma=k\) and \(\int_\Sigma k\,\mathrm d^2x=0\). The constant relative
rescaling carries the flux \(\delta\omega_{34}\) per unit coordinate area, and a restriction \(\iota^*\varpi\) that
decays as \(1/R\) carries a finite flux.

The vanishing uses neither \(\delta\rho=0\) nor the field equations, and \(\int\delta\rho\,\mathrm d^4x\) also vanishes
for \(\delta\omega\) of compact support. At first order about the constant block, the \(\LUV^2\) term of the entropy of
the whole plane \(\Sigma\) is therefore stationary by conservation of the symplectic flux, and it distinguishes no
fixed-volume class. For a bounded region \(D\subset\Sigma\) the change of \(A_G(D)\) is
\(-(2/\theta_2)\oint_{\partial D}\iota^*\varpi\), which does not vanish in general.

These statements are for infinite matrix size with \(K\) Fock states kept, the constant-\(\Theta\) block background,
the cover \(w\) with the rule \(ww^\dagger=\Phi(J)\), the components that \(w\) realises and the Gaussian order. They
are first order in \(\varepsilon\) and of all orders in the twist, and they use heat traces at proper times large
compared with the tip cell and the continuation used for the commutative cone. For the flux they use the Poisson
limit, first order about the constant block, \(G^{-1}=\Theta\Theta^{\mathrm T}\), and the area formula with fixed
proper-time limits under the premises of the paragraph on the Dirichlet-to-Neumann data. They do not show that the
cover with \(\Phi\neq x+1\) realises \(\operatorname{Tr}\rho_D^n\) of the deformed state. They do not treat the
components \(a^1\pm\mathrm ia^2\), the logarithmic and finite terms, second order, bounded regions, nonconstant
backgrounds, Moyal corrections or edge modes, and they do not derive Assumption~\ref{ass:EE}. Problem~B remains open
and PROGRAMME CONDITIONAL.
```

**Notes on the payload.**
- **References:**
  - The only `\ref` is `ass:EE`, which is defined once at ch06:71. There is no `\label` and no `\cite`.
  - The paragraphs named are "the preceding paragraph" (item 254) and "the paragraph on the Renyi trace" (L3385).
  - Also named: "the paragraph on rotation-covariant directions" (L3441), "the paragraph on the modular flow of the
    block class" (L3412) and "the paragraph on the Dirichlet-to-Neumann data" (L3463). All exist with matching
    titles.
- **Status sentence:** one scoped sentence at the end. No status, priority or completion label is touched.
- **Stale passages elsewhere:** none. Three nearby passages stay true and are not edited:
  - The nonconstant-Theta paragraph (L3439) says "The vanishing of the LUV^2 part of delta S_D under variations of f
    is an identity of the class... not a stationarity condition derived from the dynamics". The new paragraph is
    consistent with this; it extends it to the matrix cover and gives the flux reading.
  - The DtN paragraph says "along directions with nonconstant area density" and records a nonzero *local* response.
    The new paragraph does not contradict this: it is the total over Sigma that vanishes.
  - Item 254's "The area term is carried by the twist between sheets and is not produced at first order in the
    displacement" stays true. The present paragraph computes at finite twist.

## Verification scripts

All are in `proposals/255-b-w-relative-twist-response/` and run from the repository root. Each run stays within the
10-minute cap.

| script | what it checks | runtime |
|---|---|---|
| `verify255.py A` | Laguerre exact anchors (A1 tip potential for 4 alphas + tooth alpha=0; A2 adjoint conductance; A3 block (0,s) l=0 = Laguerre(a)-a/2 tip, 5 cases; A4 density coefficient -4) | ~12 s |
| `verify255.py B1` | g_B on all 10 twisted blocks n=2,3,4, l=0,-1: decade test | ~108 s |
| `verify255.py B2` | g_A, g_C, g_D on n=3; diagonal blocks t^-2; common shift; right-only shift teeth | ~269 s |
| `verify255.py C` | all sectors \|l\|<=40: n=1 block zero, K-independence, high-sector tail, per-column, rescaling dK=K + teeth | ~270 s |
| `verify255.py E` | sympy: area density -2dw34/theta2 for generic dw (+ teeth: mixed comps nonzero), dPf, explicit Gaussian delta-rho=0 example with zero flux, generic Schwartz varpi zero flux and zero volume change, teeth c pi R^2 and 2 pi | ~10 s |
| `gen_payload_255.py` | kit guards + 22 kit controls; extras: backslash survival (3 controls), label words, single PROGRAMME, no label/cite, display balance, inline split, line length, scope-forbidden (4 controls), required scope phrases, numeric-token pin, decimal guard; canonical splice; POST by slicing | ~2 s |
| `check_quoted_255.py` | every quantitative payload statement backed by a PASS/CTRL line of the pinned outputs; numeric tokens = parameters used; 4 controls | ~1 s |

### Reproduction pack

    python proposals/255-b-w-relative-twist-response/verify255.py A    -> SUMMARY part A: 17 PASS, 0 FAIL, 1 controls fired
    python proposals/255-b-w-relative-twist-response/verify255.py B1   -> SUMMARY part B1: 20 PASS, 0 FAIL, 0 controls fired
    python proposals/255-b-w-relative-twist-response/verify255.py B2   -> SUMMARY part B2: 27 PASS, 0 FAIL, 12 controls fired
    python proposals/255-b-w-relative-twist-response/verify255.py C    -> SUMMARY part C: 12 PASS, 0 FAIL, 3 controls fired
    python proposals/255-b-w-relative-twist-response/verify255.py E    -> SUMMARY part E: 11 PASS, 0 FAIL, 3 controls fired
    python proposals/255-b-w-relative-twist-response/gen_payload_255.py
    python proposals/255-b-w-relative-twist-response/check_quoted_255.py
    python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/255-b-w-relative-twist-response/appH-spliced-r1.tex --probe "flux of" --probe "conservation of the symplectic flux"

**Expected invariants.**
- **A1:** `-t(1+t)^{-1-alpha}` to `< 1e-7`. At `alpha = 0`, `R(1000) = -0.99900` (tooth).
- **A4:** `t^a R = -3.9521, -3.9951` (a=1/2) and `-4.0914, -4.0257` (a=2/3). At `a = 1/4` the deviation ratio is
  `0.6007` vs `0.5623`.
- **B1:** for example `n=2 (0,1) l=-1`: ratio `0.3180` vs `0.3162`, and `t^{|L|}R = -0.4673, -0.4700`.
- **B2:**
  - Diagonal ratio `0.0102`.
  - The teeth `R(1e4)` for `l = 0` are `-0.5125, -0.4802, -0.5765`.
  - For `l = -1` they are `0.4509, 0.3987, 0.4558`.
- **C1:**
  - `gB`: `[-5.30e-11, 8.58e-15, 1.55e-14, -1.61e-14]`.
  - `gA`: entries `<= 9e-16`.
- **E1:** `dens1 = -2*w34/theta2`.
- **E-T1:** `pi*R**2*c`.
- **E-T2:** flux `2*pi`.
- **Kit and generator lines** (from `gen_output_r1.txt`):

      payload guards: CLEAN ; CTRL-FIRED x22 (bom ... orphan-name) ; extra CTRL lines x16
      PRE   sha1 4346586cce850c3db2e9ca5bae728066a064f5ce  1423305 B
      INS   sha1 53e0c9b9c0777a5453bbff3f016177ca853bad56  8799 B  CRLF=96
      POST  sha1 1665c867f838f5074dd79fc10fc691703b892fba  1432104 B
      anchor PRE line 2603, POST line 2699 ; payload POST lines 2603-2698

- **POST recomputed independently** (one-liner, outside the kit): `pre[:i] + payload + pre[i:]` with `i` the byte
  offset of the anchor. This gives `1665c867f838f5074dd79fc10fc691703b892fba` / 1,432,104 B (pasted under
  "Independent POST" below).
- **Independent POST** (outside the kit):

      Independent POST 1665c867f838f5074dd79fc10fc691703b892fba 1432104 equals spliced file: True PRE 4346586cce850c3db2e9ca5bae728066a064f5ce

- **Quote check** (`check_quoted_255_output.txt`):

      claims checked: 24, numeric tokens pinned: 7
      CTRL wrong-number FIRED / CTRL missing-PASS-line FIRED / CTRL FAIL-line FIRED / CTRL unpinned-token FIRED
      QUOTE CHECK PASS

- **CERT** (`cert_255_r1_output.txt`, scratch outside the repository, removed afterwards):

      1665c867f838f5074dd79fc10fc691703b892fba chapters/appH-microscopic-proofs.tex (1432104 B)
      sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
      undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
      bibtex Warning--: 0
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
      Output written: 599 pages, 4237345 bytes
      probe 'flux of': 17
      probe 'conservation of the symplectic flux': 1
      throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
      control (trailing space injected): git diff --check rc=2 -> FIRED
      CERT PASS

  So the payload adds no Overfull \hbox: the total is 0 and the maximum is 0.000pt.

## Decisions Taken

- **D1 (route).** I took the derivative at fixed finite twist, first order in `eps` and all orders in `L`. I did not
  expand in `Delta_n`, as item 254 / review-254-r2 required. Rejected: any expansion of the twisted blocks about the
  untwisted point (the ln K obstruction).
- **D2 (transport rule).** I used `w w^+ = Phi(J)` as the transport rule, with its Poisson-limit pull-back
  justification. That it realises `Tr rho_D^n` of the deformed state is recorded in the payload as not shown.
  - Rejected: transporting `delta Phi` to one class only, or without the `r/n` shift. For summable `g` this gives the
    same zero by the threshold mechanism. For long-range `g` it changes `L` and creates constants (teeth). It is not
    the pull-back.
- **D3 (delta rho = 0 evaluation).** `w` lives only in the block class, where `delta rho = 0` is the constant
  rescaling.
  - I therefore evaluated the nonconstant `delta rho = 0` directions in the Poisson limit, through the integrated
    DtN area formula plus the new flux identity. This favours the derivation, because it reaches the allowed class
    the target names.
  - Rejected: constructing a non-block matrix cover for mixed components. That is outside one package and its
    replica is not derived.
- **D4 (honest reading).** The zero on the allowed class is reported together with its kinematic origin and the
  bounded-region obstruction. I do not present it as stationarity derived from dynamics.
- **D5 (ghost weighting).** It is not needed: the vanishing is component by component. This is recorded so that the
  frontier edge `B.stationarity-ghost-entropy-weighting` is not consumed by this package.

## Milestone assessment

My judgement is **routine (conditional sub-lemma)**. The gatekeeper may weigh **M2** for the redirect in section 6:
at first order about the constant block, the `LUV^2` entropy of the infinite plane is kinematically stationary,
which rules out deriving a fixed-volume field equation from it.
- Not M1: no critical-path step is derived from the dynamics, and `ass:EE` is not derived.
- Not M3: no merged claim is contradicted. The DtN paragraph's nonconstant local area response stays true; only the
  total over Sigma vanishes.
- Not M4 or M5.
- **Not a BREAKTHROUGH candidate:** the `delta S_D|_{LUV^2} = 0` obtained is kinematic, holds beyond the allowed
  class, and is restricted to K1-K6.

## Status-label recommendation

- **Current critical-path list** (ch17 L650-676 with completion items L695+; appH ledger): A, B, C, D1, E, F,
  G-derived, N.
- **Affected label:** Problem B. It stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, **unchanged**. No label
  change is proposed.

## Author decision needed

None.

## Remaining open step

To close Problem B's original target, the following are still needed:
1. Derive `delta S_D = 0` from the microscopic dynamics for the fixed-volume class, including the non-conformal
   tensor block, on bounded regions / small diamonds of the emergent geometry. The first concrete sub-step is the
   entropy of a bounded wedge region in the matrix cover and its variation `eta oint iota* varpi + (bulk)`.
2. Show that the cover `w_Phi` (and non-block extensions) realises `Tr rho_D^n` of the deformed state.
3. Supply the area coefficient's relation to `G_eff`. This is F-gated.
4. Treat the log/finite terms, nonconstant backgrounds, `a^1 +- i a^2`, Moyal corrections and edge modes.
5. Remove `ass:dictionary`. This is A-gated.

## Special instructions for the gatekeeper

- **Must not be asserted:**
  - that stationarity is derived from the dynamics;
  - that the fixed-volume class is selected;
  - that `w_Phi` realises `Tr rho_D^n` of the deformed state;
  - any statement about the emergent metric.

  The generator's forbidden-phrase guard enforces these.
- **Re-check:**
  - (a) The Aronszajn-Krein step: `F_K = F_J/(1 + kappa F_J)` with `kappa = -a/2`, `F_J(0) = Int lam^{a-1}
    e^{-lam}/Gamma(a+1) = 1/a`, so `Im F_K = Im F_J/|1/2|^2 (1 + o(1))`, which gives the factor 4. A4 checks the
    coefficient at `a = 1/2, 2/3` and the subleading rate at `1/4`.
  - (b) That `delta G_ab = -G_bar delta G^{..} G_bar` restricted to Sigma involves only `delta(G^{-1})^{ab}`, with
    `a,b in {3,4}`, at first order (E1 is generic in all six components).
  - (c) The explicit example's `delta rho = 0`, by hand: `dw12 = 2 d_s(sA)` with `sA = -(theta2/2theta1) s e^{-s} k`,
    which gives `-(theta2/theta1)(1-s)e^{-s}k`; and `dw34 = d_3 B4 = (1-s)e^{-s} k`.
  - (d) Off-default parameter runs: different `x0` in `g_B`, other `n` (5), other bump positions, and the `l = 1`
    sectors.
  - (e) Whether "no constant at every integer n implies an unchanged continuation" is acceptable wording for the
    commutative-cone continuation (the function continued is identically unchanged).
- **Scope limits:** first order in `eps`; constant-Theta background; components realised by `w`; heat-trace level;
  Poisson limit and the DtN premises for the flux part.

### File hashes (round 1)

    4d2a03ea8f1188461ef699380e57aabe76694d17  payload_src_r1.tex (LF, 8,702 B; equals the latex block above)
    53e0c9b9c0777a5453bbff3f016177ca853bad56  payload_r1_crlf.tex (8,799 B, 96 CRLF)
    1665c867f838f5074dd79fc10fc691703b892fba  appH-spliced-r1.tex (1,432,104 B)
    640839ff0c23f5388cf68fb44f1d12a1fa50ab90  verify255.py (final; every verify255_*_output.txt was produced by
                                              code paths unchanged in this version)
    02dab875dc34ea8bbf0d5fb393866d0210286804  gen_payload_255.py
    d7c9144c16311d28d2ab5e3d5cd1c4df98b472bc  check_quoted_255.py

**Integrator instruction (on ACCEPT).** Check that `chapters/appH-microscopic-proofs.tex` has PRE sha1 `4346586c...` /
1,423,305 B. Insert the bytes of `payload_r1_crlf.tex` immediately before the unique line
`\paragraph{The interface-deformed cone operator (model classification; not closure).}`, as
`post = pre[:i] + payload + pre[i:]`. The expected POST is `1665c867...` / 1,432,104 B, byte-equal to
`appH-spliced-r1.tex`. No other file changes. Then run `python scripts/build_check.py`.
