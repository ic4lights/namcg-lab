# Proposal 139-b-trrho-replica, round 1

## Result

Edge `B.ncone-trrho-replica` (gating for Problem B), review-r1 F5 of item 137. Within a stated class the package decides which replica `Tr rho_D^n` of the matrix state is, and which Z_n-invariant coordinate matrix realises it.

**Class.**
- The constant-Theta member (`n = 1`, `f = 1`) of the block class of the 136/137 paragraphs.
- Gaussian (one-loop) order, `n_D = 0` in the derivation, `alpha = 1`, the `LUV^2` term.
- The wedge algebra of fields smeared in the Weyl symbol.
- Integer `n`, continued as for the commutative cone.

**What is established.**
1. **Bisognano-Wichmann step (conditional on the class).** At constant Theta the commutators `[x^a,x^b]` are central. Every bosonic operator therefore acts as `Box` on each component. The Weyl map is a unitary from Hilbert-Schmidt matrices to `L^2(R^4)` built from the coordinate matrices alone. It intertwines `Box` with `-(Theta^12)^2 (d1^2+d2^2) - (Theta^34)^2 (d3^2+d4^2)`, and `ad e^{i beta N}` with the geometric rotation. The Gaussian state is therefore the free massless field, and the BW theorem makes the wedge modular flow the rotation. `Tr rho_D^n` is then the trace of the rotation by `2 pi n`. At integer `n` this is the Casini-Huerta product over twists `k/n`: the **fixed-state (pulled-back) replica**.
2. **Selection lemma (answers F5).** Take any rotation-covariant coordinate matrix `w` whose rotation generator `J` has period `2 pi n` and whose far field is the state's constant Theta. Then:
   - `w` lies in the F5 class `X^n h(N)`;
   - `w` is a direct sum of weighted shifts on the residue classes `m = np + r`, with weights `mu^2_{np+r} = 2 theta (p + c_r)`;
   - `Box` acts on the block `(r,s)` as the `n = 1` sector chain with `l -> L = l + c_s - c_r`.

   The spectrum of `Tr rho_D^n` (each twist `k/n` with multiplicity `n`) holds **if and only if** the offsets form a coset of `(1/n)Z` mod 1. Up to labelling and tip data this is `c_r = c + r/n`, equivalently the moment-map relation `w w^dag = 2 theta (J + c)`: the `n = 1` relation `X X^dag = 2 theta (N + 1)` with `J` of period `2 pi n`.
   - The selected matrix is neither `X^n` (which gives `n' = 1/n`) nor the equal-offset constant-Theta weights (which give `n^2` untwisted copies and no replica).
   - It is not the 136 replica, whose `X X^dag = ((n+1)(N+c))^{2/(n+1)}` is not of that form.
3. **Tip (derivation plus numerics).** The twisted sectors are off-diagonal blocks, so the zero-flux (trace) selection of 136 does not apply.
   - For `c_r = 1` the twisted `l = 0` chain is exactly `2 theta (J^Lag_a - (a/2) e0 e0^T)`.
   - At threshold the Laguerre m-function is `1/a`, so `1 + v m(0) = 1/2 > 0`: there is no bound state and no resonance.
   - The Krein spectral shift then gives decay to the regular-branch constant as `a (2 theta t)^{-a}`. The chain numerics agree with the Krein integral to better than `2e-4`.
   - Other tip data and the `l = -1` and `|L| > 1` sectors approach the regular-branch values (numerics).
   - One column sums to `(1/12)(1/n - n)`, the flat-cone constant with **no** tip term `(n-1)/(4n)`.
4. **Consequences in the class.**
   - Per component the area coefficient is `1/6`, so `c_A = N_tot/6` (the fixed-state value). With Dirac fields `c_A - c_T = 4 - n_D`.
   - The values `c_A = -N_tot/12` and `N_s + 4 n_D = 14` of the replica built from the matrix algebra (136/137) are **not** those of `Tr rho_D^n` of this state.
   - Orbifold test: the Z_N-invariant fluctuations give `(N^2-1)/(12N)`, which is the fixed-state formula at `n = 1/N`. The 136 `R(n)` differs from it by `(1-N)/4`.
5. **Bounded negatives recorded with the result.**
   - (a) The connection doublet `a^1 +- i a^2`. In the matrix realisation `w` the tip offsets couple to the internal index through `ad [x^1,x^2]`. For one sign the twisted sector has a bound state, so `w` does **not** realise `Tr rho_D^n` for these two components. Their replica is still fixed by item 1.
   - (b) Dynamical replica. Within rotation-covariant `w` with this far field, every exact solution of `[w,[w,w^dag]] = 0` has `n`-periodic `[w,w^dag]`. That means `mu^2_{np+r} = (p+1) mu_r^2`, hence equal offsets and `n` untwisted copies. No twisted replica in the class is on shell at the tip. The selected `w` is on shell except on the first `n` states. The 136 `X` is on shell nowhere for `n != 1`. So the Lewkowycz-Maldacena step is not available in this class.

**Not claimed.**
- Nothing about backgrounds with non-constant Theta at `n = 1`, or about interactions or Moyal orders.
- The BW step beyond Gaussian order: the time-space noncommutativity of the transverse plane is the obstruction there (Gomis-Mehen).
- Spectral-projector or relational wedges, the gauge-sector modular flow beyond components, edge modes, or the measure.
- Fixed-volume stationarity, or Assumption `ass:EE`.

Problem B stays OPEN and PROGRAMME CONDITIONAL.

## Target and status

- **Problem B ledger label (verbatim, appH L158-161):**
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Missing step (appH L181-190).** Derive `delta S_D = 0` for the allowed fixed-volume variations, and establish the area contribution and its relation to the emergent metric, without presupposing that metric. Relating the scaffold response to the emergent metric still requires the map `g^(0) -> g`.
- **ch17 (L121-137).** "CRITICAL PATH; OPEN". Closure requires fixed-volume variations of the tensor (non-conformal) block from the microscopic action, a specified map `g^(0) -> g`, and no use of an already-existing metric.
- **ch17 criterion item 2 (L707-710).** "Problem~B is a lemma: Assumption~\ref{ass:EE} is no longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke Assumption~\ref{ass:dictionary}."
- **No discrepancy** between the ledger label and ch17. The current critical-path set re-derived from ch17 L650-668 and the appH labels is A, B, C, D1, E, F, G-derived and N, as stated in CLAUDE.md.
- **Edge.** `B.ncone-trrho-replica`, the gating edge. 137's remaining open step lists four needs; item 2 is "the identification of `Tr rho_D^n` of the matrix state with a specified replica". The live text leaves this open at L318, L357, L565 and L587.
- **Dependencies.**
  - Uses the 136 and 137 paragraphs (L548-588), the replica cone coefficient (L256-269), the fermion replica gluing (L307-312), the BW theorem and the Casini-Huerta diagonalisation.
  - Does not use `ass:dictionary`.
  - `ass:emergent-op` enters only through the already-integrated identification of `G` used by the area coefficient.
- **Classification of this package.** PROGRAMME-CONDITIONAL: a conditional sub-lemma within the class, plus two bounded negatives. It is not DERIVED for B.

## Source reading

Digest + targeted reads. `scratch/digest.md` was read (head b9811c07, `dirty-chapters: yes`, appH CHANGED). The digest is not relied on for content, and no full scan was made. This package changes no definition, assumption, scope or status passage. It adds one conditional paragraph, so protocol 3(c) does not apply.

Read in full:
- appH L155-590: the B ledger, the missing step, every B paragraph including the "which geometry carries the cone" block (L286), the state-selection sentences L318 and L357, and the 136 and 137 paragraphs.
- ch17 L121-137 and L650-712.
- The 137 review-r1 (F5), review-r2 and proposal-r2 (Route (a) note, open relaxations), the 136 review-r2 status line, and `verify_136.py` (chain/fit methods reused).
- `reports/sme-scout-20261128-1946.md`, route R3 in full plus R4-R6.
- `reports/adversary/adversary-P-20261128-1705.md` F4.
- The frontier header (chain 3 pointer) and the ledger tail.

Labels verified:
- `ass:EE` is unique, at ch06 L71.
- No new labels are added.
- Cite keys `BisognanoWichmann1976`, `CasiniHuerta2009` and `LewkowyczMaldacena2013` exist in the bib PRE. `GomisMehen2000` is new.

Adversary F4 (finite-N Hermitian Lie-type condensates have rank <= 2) does not bind here: the weighted shifts are infinite-dimensional (`N = infinity` Fock factor), which is outside its class.

## Research and reasoning

### 1. Gaussian state at constant Theta and the BW step

**Operators.** At `f = 1` one has `[X, X^dag] = 2 theta` (with `c = 1`; 136 normalisation `lambda_m^2 -> r^2`, `[X,X^dag] -> 2 Theta^12`), and `Theta^34` is constant.
- The connection coupling `2 ad [x^a,x^b]` vanishes because `[x^a,x^b]` is central.
- The ghost operator is `Box`.
- So all bosonic sectors are `Box` per component.

**Weyl symbols.** The Moyal identity `[x^mu, f] = i Theta^{mu nu} d_nu f` gives `sum_a [x^a,[x^a,f]] = -(Theta^12)^2 (d1^2+d2^2) f + ...`. This is exact for polynomial `f` (check B1). The Weyl-Wigner map is unitary from Hilbert-Schmidt operators to `L^2` (standard). The rotation generated by the quadratic `N` acts on symbols as the classical rotation (metaplectic covariance), because the Moyal bracket with a quadratic equals the Poisson bracket. The Gaussian measure `exp(-Tr phi Box phi)` is therefore the Euclidean free massless field on symbols, and it satisfies OS positivity.

**BW.** For the wedge algebra generated by the symbol fields smeared with wedge-supported test functions, BW [BisognanoWichmann1976] gives modular flow = rotation (Euclidean) / boost (Lorentzian), with modular Hamiltonian `2 pi K`, `K = dGamma(ad N)`. So `Tr rho_D^n = Tr e^{-2 pi n K} / Z^n`, the standard pulled-back cone. At integer `n` the Casini-Huerta diagonalisation [CasiniHuerta2009] gives `n` decoupled fields with monodromies `e^{2 pi i k/n}`. The vector index is unrotated at integer `n`, as the integrated text already states (L310).

**What is input.**
- The wedge subsystem is defined through the Weyl symbol: a choice, though built from the coordinate matrices only, so emergence is kept.
- BW is applied to the Gaussian measure of each real component. The indefinite-metric gauge sector is treated componentwise, as everywhere in the integrated B paragraphs.

**Limit.** Beyond Gaussian order the star product enters. The transverse plane `(x1,x2)` contains the Euclidean time of the modular flow, so the Lorentzian continuation is time-space noncommutative. Gomis and Mehen (hep-th/0005129, fetched abstract: "Field theories with space-time noncommutativity do not have a unitary S-matrix") show that the premises of BW fail there. This bounds the class and closes nothing.

### 2. Selection lemma (F5)

The setting is the replica Fock space with orthonormal `|m>`, a self-adjoint `J` with simple spectrum `(m + j0)/n`, and `w` with `e^{i b J} w e^{-i b J} = e^{-i b} w`.

- **(i) Shape of `w`.** `[J, w] = -w`, so `w|m+n> = mu_m e^{i phi_m} |m>`. The phases are removed by a diagonal unitary commuting with `J`: solve `chi_m - chi_{m+n} = phi_m` recursively. Thus `w` is in the F5 class (any operator lowering by `n` is `X^n h(N)`). It is also the direct sum, over the residue classes `m = np + r`, of weighted shifts (A1).
- **(ii) Far field.** A constant `Theta^12 = theta` far field means `mu_m^2 - mu_{m-n}^2 = 2 theta` for `m >= m0`, so `mu^2_{np+r} = 2 theta (p + c_r)` up to finitely many weights.
- **(iii) Block action.** `w` preserves residue classes, so `Box` preserves the blocks `(r,s)` (A2). On `|np+r><n(p+l)+s|` the diagonal is `2P + L - 1` and the off-diagonal is `sqrt(P(P+L))`, with `P = p + c_r` and `L = l + c_s - c_r`. This depends on `(P, L)` only, away from the tip (A3). It is the `n = 1` sector-`l` chain with `l -> L`. The `ad J` charge of the element is `l + (s-r)/n` (A3).
- **(iv) Coset lemma.** `Tr rho_D^n` (BW + CH, item 1) requires, over the `n^2` blocks, each twist `k/n` with multiplicity `n`. Hence:
  - all differences lie in `(1/n)Z` mod 1;
  - exactly `n` differences vanish (the diagonal), so the `c_r` are distinct mod 1;
  - so `{c_r}` is a full coset of `(1/n)Z/Z`.

  Conversely a coset gives every column `s` the full set `{k/n}`. Check B6b is a brute force on a grid of step `1/(6n)`, `n = 2, 3, 4`; B6 covers the column structure. Up to labelling and integer shifts (tip data), `c_r = c + r/n`, which is `w w^dag = 2 theta (J + c)` (A4).
- **(v) Teeth.**
  - Equal offsets give exactly `n^2` copies of the `n = 1` spectrum (A6, finite matrices).
  - Offsets `r/(n+1)` fail the flat-cone sum (B7).
  - The 136 `X` has `X X^dag` not affine in `N/n` (A10).
  - `X^n` gives `n' = 1/n` (A11, the F5 record).

**Interpretation.** In the selected `w` the `J`-charge equals the Bessel index argument `L`. Each column carries every angular momentum in `(1/n)Z` once, which is exactly a field on the flat cone of angle `2 pi n` with `rho` regular. The matrix coordinates do not separate the sheets, consistent with the 136 sentence on the pulled-back replica.

### 3. Tip, branch and the column sum

- **Rank-one identity.** For `c_r = 1`, `c_s = 1 + a`, the `l = 0` twisted chain equals `J^Lag_a` (diag `2p+a+1`, off-diagonal `sqrt((p+1)(p+1+a))`) except at site 0, where it is lower by `a/2` (C2, exact). The other side starts at index 0 instead of `a`.
- **Krein.** For `J = J0 + v e0 e0^T` the spectral shift is `xi = (1/pi) arg(1 + v m0(lambda + i0))`, and `Tr(e^{-tJ} - e^{-tJ0}) = -int xi d(e^{-t lambda})`. With `m0(0) = Gamma(a)/Gamma(a+1) = 1/a` (B13) and `v = -a/2`, `1 + v m0(0) = 1/2` (B14), so `xi(0+) = 0` and the difference tends to 0. The leading tail is `Im m0 ~ pi lambda^a / Gamma(a+1)`, so `xi ~ -a lambda^a / Gamma(a+1)` and `D(t) ~ a t^{-a}`. Chain numerics agree with the Krein integral at `t = 10, 100, 1000` to better than `2e-4` (C3, for `a = 1/4, 1/3, 2/5, 1/2, 2/3, 3/4` over both runs). The `a t^{-a}` asymptote holds within 15% at `t = 1000` (C3b).
- **Contrast (teeth).** A tip coefficient `-a` is the threshold resonance: `D -> a`, which switches the branch (T1). A coefficient `-3a/2` gives a bound state (T2). The 136 zero-flux selection is the resonance case realised by the identity matrix in a diagonal block. Off-diagonal blocks have no trace and no such mode.
- **Other tip data (C4).** These were `c_r` in {0.3, 0.5, 1.25, 4/3, 1.7, 2.5} plus random first-six weights.
  - The `l = 0` and `l = -1` differences, relative to `J^Lag_a` and `J^Lag_{1-a}`, decrease monotonically over the time window.
  - Their decay ratio lies within a factor 2 of the regular-branch tails `t^{-a}` and `t^{-(1-a)}`.
  - The resonance tooth fails this same test (T1).
- **Limit-point sectors and diagonal blocks.** Sectors with `|L| > 1` match `J^Lag_{|L|}` to `< 1e-3` at late times (C6). C1 is the Laguerre positive control for the Neumann-end constant `1/4 - |L|/2`. The untwisted diagonal blocks with `c_r != 1` keep the `l = 0` constant (C5).
- **Sum.** Per twisted field the relative constant is `(1/2)(B_2(a) - B_2(0)) = -a(1-a)/2` (B2, B3), with the Hurwitz sum taken as for the commutative cone. The column sum `sum_{k=0}^{n-1}` gives `(1/12)(1/n - n)` (B4); B5 has the same in flat-cone sector form. The `n` columns give `ln Z_w - n^2 ln Z_1 = n W_n` with the same entropy (B8).

**Caveat recorded in the payload.** The approach to the constant is a power law `(theta/t)^{a}` with tip-dependent coefficients, not exponential. The constant is reached at proper times large compared with the tip cell, and the corrections are not universal.

### 4. Connection doublet (bounded negative within the realisation)

The doublet coupling `+-(delta^r_p - delta^s_{p+l})`, with `delta = diag [w,w^dag]`, is nonzero only at the tip. In the `l = 0` twisted sector it adds `-+ 2 theta a` at site 0, so in units of `J^Lag` the tip coefficient is `-a/2 -+ a`. For one sign this is `-3a/2`, and `1 - 3/2 < 0` gives a bound state below the continuum (T3; seen numerically for all sampled `a`, with min eigenvalue `< 0`).

**Hypothesis class:** the realisation `w` of item 2, Feynman gauge `alpha = 1`, the internal-index coupling of `O_v`.

**Relaxations:**
- the gauge function (the gauge-function family of L295-300 changes the tip coupling);
- treating the doublet by the BW replica directly (item 1 already does this);
- a tip datum on the first `n` states that removes the `delta` offsets (not possible while keeping the offsets, which carry the twist).

This bounds only the matrix realisation, not the identification.

### 5. Orbifold (route iii)

By the Weyl map, the Z_N-invariant fluctuations (`l in N Z`) of the `n = 1` configuration are the fields on `C/Z_N`. Their relative constant is `(1/N) sum_k Tr(g^k e^{-tDelta}) - (1/N) Tr e^{-tDelta}`, which equals `(1/N) sum_{k=1}^{N-1} 1/(4 sin^2(pi k/N)) = (N^2-1)/(12N)` (B9, `N = 2..8`). This is exactly `(1/12)(1/n - n)` at `n = 1/N`. The 136 `R(n)` continued to `1/N` differs by `(1-N)/4` (B10).

A full-trace numerical version on a truncated fuzzy disc was tried (`explore4_139.py`, `explore5_139.py`). It gave an `M`- and `t`-independent extra `(1 - 1/N)/2`, an artefact of the non-smooth noncommutative edge (`f0 - f1 ~ 1` from the truncated identity zero mode). It is not used. The orbifold statement rests on the exact Weyl isomorphism and the commutative fixed-point formula.

The orbifold agreement is a consistency datum for the selected replica. It is not a proof of the continuation in `n`, since orbifold and cover are not analytically related in general (scout R3 caveat, not re-verified).

### 6. Dynamical replica (route iv): bounded no-go in the class

For rotation-covariant `w` (lowering by `n`), `[w,[w,w^dag]] = 0` is equivalent to `delta_{m+n} = delta_m` for all `m` (with `w|m+n> = mu_m |m>`). So `delta` is `n`-periodic, `delta_r = mu_r^2` for `r < n`, and `mu^2_{np+r} = (p+1) mu_r^2` (A9).

With the state's far field `theta` in every class, all `mu_r^2 = 2 theta`: equal offsets, `n` untwisted coincident copies (A6). The selected `w` violates the equations of motion only at `|m><m+n|`, `m < n` (A8). The 136 `X` violates them at every `m` (A12, `n = 2`).

**Hypothesis class:**
- one complex coordinate of the `(x1,x2)` factor;
- a single rotation generator;
- `N = infinity` weighted shifts;
- the bare classical equation `[X^b,[X^b,X^a]] = 0` (no transverse, fermion or quantum sources);
- the far field equal to the state's `theta` in every class.

**Relaxations, ranked:** see "Remaining open step".

### 7. Routes weighed

See Decisions Taken. Routes (i), (iii) and (iv) were computed. Route (ii) was not computed; it is ranked as open avenue 2.

### Literature checked

- **Gomis-Mehen**, hep-th/0005129, Nucl. Phys. B 591 (2000) 265, DOI 10.1016/S0550-3213(00)00525-3. The arXiv abstract was fetched. It supports "space-time NC field theories have no unitary S-matrix; space-only NC are perturbatively unitary". It is cited only for the first clause.
- **BW 1976** and **Casini-Huerta 2009** are already in the bib and cited by the integrated text for the same uses (appH L32, L308). They were not re-fetched.
- **He-Numasawa-Takayanagi-Watanabe 1412.5606** was fetched. Its abstract does not mention `C/Z_N` or replica `1/N`, so it is **not cited**. The orbifold formula used is the standard fixed-point sum, verified in B9.
- **Not independently verified (not cited):** Fliss-Frenkel-Hartnoll-Soni relational subsystems (already in bib; not used), Okuno-Suzuki-Tsuchiya, Brzezinski quantum cones, and the Solodukhin 2015 orbifold caveat.

### Comparison with the original target

This settles, in class, item 2 of the four 137 needs (the replica identification). Its consequence is negative for `G_A = G_T` in the class: the replica-of-the-algebra bosonic tip term `-(N_s+2)/4` is absent, and `c_A - c_T = 4 - n_D` stands. It derives neither `delta S_D = 0` nor `ass:EE` nor the map `g^(0) -> g`.

## Claim classification

| Claim | Class |
|---|---|
| At constant Theta all bosonic operators are `Box` per component; the Weyl map intertwines `Box` with `-Theta^2 d^2` and `ad e^{i beta N}` with rotation | established identity (B1; standard Weyl-Wigner/metaplectic) |
| Wedge modular flow = rotation for the Weyl-symbol wedge algebra of the Gaussian state | conditional (BW theorem applied to the free field; the wedge definition is a choice; gauge sector componentwise) |
| `Tr rho_D^n` = fixed-state replica, CH twists `k/n`, vector index unrotated at integer `n` | conditional (as above, plus usual regularisation, integer `n`) |
| Rotation-covariant `w` with period `2 pi n` is in the F5 class and a direct sum of residue-class weighted shifts; `Box` on block `(r,s)` is the sector chain with `L = l + c_s - c_r` | established (exact; A1-A3) |
| Coset lemma: twist multiset `n x {k/n}` iff offsets are a coset of `(1/n)Z`; equivalently `w w^dag = 2 theta (J+c)` | established (elementary; B6, B6b, A4) |
| Equal offsets give `n^2` untwisted copies; `X^n` gives `n' = 1/n`; 136 `X` violates the moment map | established (A6, A11, A10) |
| Twisted `l = 0` chain at `c_r = 1` is `2 theta (J^Lag_a - (a/2) e0 e0^T)`; regular-branch constant via Krein with tail `a (2 theta t)^{-a}` | established (C2 exact; B13, B14 symbolic; C3, C3b numerics confirm) |
| Tip-data independence for other `c_r`, perturbed weights, `l = -1`, `|L| > 1` | numerical evidence (C4, C6, C5; finite sample) |
| Column sum `(1/12)(1/n - n)`, no tip term | conditional on the sector-sum convention of the commutative cone (B4, B5) |
| `c_A = N_tot/6`, `c_A - c_T = 4 - n_D` for `Tr rho_D^n` in class; the 136/137 values are not those of `Tr rho_D^n` | conditional (in class) |
| Doublet bound state in the realisation `w` | established for `c_r = 1` (B14), numerical for the samples (T3) |
| Orbifold `(N^2-1)/(12N)` = fixed-state formula at `n = 1/N`; 136 `R` differs by `(1-N)/4` | established identity (B9, B10); consistency datum only |
| Exact rotation-covariant on-shell solutions with that far field are untwisted copies | established within the hypothesis class (A9) |
| BW beyond Gaussian order is unavailable (time-space NC) | literature input (Gomis-Mehen), scoped |
| Non-constant Theta, interactions, relational wedges, edge modes, measure | unresolved |

## Proposed changes

### File 1: `chapters/appH-microscopic-proofs.tex`

- **Placement.** Insert one paragraph immediately before the existing line that begins
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
  (PRE line 590; the anchor bytes `\paragraph{Nearest published statements and the reduced-action charge mechanism` occur exactly once).
- **Splice.** Canonical: `text.replace(anchor, payload + anchor, 1)`.
- **What is kept.** The anchor is preceded by `...PROGRAMME CONDITIONAL.\r\n\r\n` (the end of the 137 paragraph). The payload ends in `\r\n\r\n`, so blank lines separate 137 | payload | anchor. No existing text is removed or changed.
- **Payload bytes.** `insert-r1.tex`, generated from `payload_src_r1.tex` by `make_139_r1.py`. It occupies POST L590-616.

```latex
\paragraph{R\'enyi trace of the constant-\(\Theta\) state and the coordinate matrix of its replica (conditional; not closure).}
Keep the block class and the notation of the two preceding paragraphs at \(n=1\), that is constant \(\Theta^{12}=\theta\) and \(\Theta^{34}\), with \(n_D=0\), one loop, \(\alpha=1\) and the \(\LUV^2\) term; then \(XX^\dagger=2\theta(N+1)\) for \(c=1\). The commutators \([x^a,x^b]\) are central, the coupling of the connection operator vanishes, and the scalar, connection and ghost operators act as \(\Box\) on every component. The Weyl map, built from the coordinate matrices alone, is a unitary map from Hilbert--Schmidt matrices to \(L^2(\mathbb R^4)\); it intertwines \(\Box\) with \(-(\Theta^{12})^2(\partial_1^2+\partial_2^2)-(\Theta^{34})^2(\partial_3^2+\partial_4^2)\), and the inner rotation \(\phi\mapsto e^{\mathrm i\beta N}\phi\,e^{-\mathrm i\beta N}\) with the rotation of the \((x^1,x^2)\) plane. Each component is therefore a free massless field. For the wedge algebra generated by these fields smeared with test functions supported in the wedge, the modular flow is the rotation~\cite{BisognanoWichmann1976}. Hence \(\operatorname{Tr}\rho_D^n\) is the trace of the rotation by \(2\pi n\), at integer \(n\) the product over twisted fields with monodromies \(e^{2\pi\mathrm ik/n}\)~\cite{CasiniHuerta2009}, with the vector index unrotated at integer \(n\) as in the paragraph on fermion replica gluing: the fixed-state replica.

\emph{Selected coordinate matrix.} Let the replica carry a self-adjoint \(J\) with simple spectrum \((\mathbb N_0+j_0)/n\), so that the rotation by \(2\pi n\) is the identity on the matrices, and a coordinate matrix \(w=x^1+\mathrm ix^2\) with \(e^{\mathrm i\beta J}we^{-\mathrm i\beta J}=e^{-\mathrm i\beta}w\). Then \(w\) lowers the index \(m\) of \(J\) by \(n\), so it lies in the \(\mathbb Z_n\)-invariant class generated by \(X^n\) and \(N\), and up to a diagonal unitary it is the direct sum over the residue classes \(m=np+r\) of weighted shifts. With constant \(\Theta^{12}\) away from the tip, \(\mu_{np+r}^2=2\theta(p+c_r)\) up to finitely many weights, with offsets \(c_r\). The operator \(\Box\) preserves each block \((r,s)\) and, away from the tip, acts on \(|np+r\rangle\langle n(p+\ell)+s|\) as the chain of the sector \(\ell\) of the \(n=1\) configuration with \(\ell\) replaced by \(L=\ell+c_s-c_r\) (exact). Over the \(n^2\) blocks the twisted spectrum of \(\operatorname{Tr}\rho_D^n\) carries each twist \(k/n\) with multiplicity \(n\). This requires every difference \(c_s-c_r\) to lie in \(\tfrac1n\mathbb Z\) modulo \(1\) and the \(c_r\) to be distinct modulo \(1\), so the offsets form a coset of \(\tfrac1n\mathbb Z\) modulo \(1\). Up to the labelling of the classes and tip data,
\[
  c_r=c+\frac rn,\qquad ww^\dagger=2\theta(J+c),
\]
the relation \(XX^\dagger=2\theta(N+1)\) of the \(n=1\) configuration with \(J\) of period \(2\pi n\). Then \(L\) is the charge of the matrix element under \(J\), each column carries every angular momentum in \(\tfrac1n\mathbb Z\) once, and away from the tip the spectrum is that of a field on the flat cone of angle \(2\pi n\) with \(\rho\) regular. Equal offsets give \(n^2\) copies of the \(n=1\) configuration and no twist; the generator \(X^n\) of the replica built from the matrix algebra gives \(n'=1/n\), and the \(X\) of that replica has
\[
  XX^\dagger=\bigl((n+1)(N+c)\bigr)^{2/(n+1)},
\]
which for \(n\neq1\) is not of the displayed form.

\emph{Tip.} The twisted sectors are off-diagonal blocks, on which no trace is defined, so the zero-flux selection of the paragraph on the replica built from the matrix algebra does not apply to them. For \(c_r=1\) the \(\ell=0\) chain of the block \((r,s)\) is \(2\theta\) times the Laguerre Jacobi matrix of index \(a=c_s-c_r\in(0,1)\) minus \(\theta a\) at the tip site. The Laguerre \(m\)-function at threshold is \(1/a\), and \(1-\tfrac a2\cdot\tfrac1a=\tfrac12>0\), so there is no bound state and no zero-energy resonance. By Krein's spectral shift the heat-trace difference to the regular branch then decays as \(a(2\theta t)^{-a}\) at large proper time \(t\). The approach is a power law in \(t\), not exponential. The chains were diagonalised with \(2\times10^4\) and \(4\times10^4\) sites for \(a=\tfrac14,\tfrac13,\tfrac25,\tfrac12,\tfrac23,\tfrac34\). The difference agrees with the Krein integral to \(2\times10^{-4}\). For \(c_r\in\{\tfrac3{10},\tfrac12,\tfrac54,\tfrac43,\tfrac{17}{10},\tfrac52\}\) and for perturbed first six weights, the \(\ell=0\) and \(\ell=-1\) differences decay with the tails \(t^{-a}\) and \(t^{-(1-a)}\), and sectors with \(\lvert L\rvert>1\) take \(\tfrac14-\lvert L\rvert/2\) with the Neumann end. Each twisted sector therefore has the regular-branch constant. With the sum over \(\ell\) as for the commutative cone, one column gives
\[
  \sum_{k=0}^{n-1}\Bigl(-\frac k{2n}\Bigl(1-\frac kn\Bigr)\Bigr)=\frac1{12}\Bigl(\frac1n-n\Bigr),
\]
the flat-cone term without the tip term \((n-1)/(4n)\). For the scalar, ghost, \(a^3\) and \(a^4\) components the \(n\) columns give \(\ln Z_w-n^2\ln Z_1=n(\ln Z_n-n\ln Z_1)\), whose \((1-n\partial_n)\) at \(n=1\) is the same. For the components \(a^1\pm\mathrm ia^2\) the coupling adds \(\mp2\theta a\) at the tip site of these sectors, and for one sign \(1-\tfrac{3a}2\cdot\tfrac1a<0\), a bound state below the continuum. For these two components \(w\) is therefore not a realisation of \(\operatorname{Tr}\rho_D^n\), whose replica is fixed by the first part.

\emph{Consequences, orbifold and dynamics.} In this class the area coefficient of \(\operatorname{Tr}\rho_D^n\) is \(c_A=N_{\mathrm{tot}}/6\), the value of the paragraph on the replica cone coefficient. With Dirac fields added as in the paragraph on fermion replica gluing, whose fixed-state value \(+\tfrac13\) is also their value on the replica built from the matrix algebra, \(c_A-c_T=4-n_D\). The coefficient \(-N_{\mathrm{tot}}/12\) of that replica, and the condition \(N_s+4n_D=14\), are not those of \(\operatorname{Tr}\rho_D^n\) of this state. The \(\mathbb Z_N\)-invariant fluctuations of the \(n=1\) configuration, \(\ell\in N\mathbb Z\), are by the Weyl map the fields on \(\mathbb C/\mathbb Z_N\); their relative constant is
\[
  \frac1N\sum_{k=1}^{N-1}\frac1{4\sin^2(\pi k/N)}=\frac{N^2-1}{12N},
\]
the value of \(\tfrac1{12}(\tfrac1n-n)\) at \(n=1/N\). Continued to \(n=1/N\), the function \(R(n)\) of the paragraph on the replica built from the matrix algebra differs from it by \((1-N)/4\). For rotation-covariant \(w\) as above, \([w,[w,w^\dagger]]=0\) holds if and only if \([w,w^\dagger]\) is \(n\)-periodic in \(m\), which gives \(\mu_{np+r}^2=(p+1)\mu_r^2\). The far-field \(\theta\) of the state then forces equal offsets, that is \(n\) untwisted copies. The selected \(w\) solves the equations of motion except on the first \(n\) states, where \([w,w^\dagger]\) carries the offsets, and the replica built from the matrix algebra solves them nowhere for \(n\neq1\). In this class no twisted replica is on shell at the tip, so the step of~\cite{LewkowyczMaldacena2013} that replaces a regularised cone by a solution is not available, and a replica in which \(\Theta\) adjusts with \(n\) is not derived.

These statements are for the constant-\(\Theta\) member of the block class, the Gaussian order, the wedge algebra of fields smeared in the Weyl symbol, integer \(n\) with the continuation used for the commutative cone, the \(\LUV^2\) term and proper times large compared with the tip cell. Beyond the Gaussian order the star product enters, and the transverse plane contains the Euclidean time of the modular flow. Field theories with noncommutativity between time and space have no unitary S-matrix~\cite{GomisMehen2000}, so the Bisognano--Wichmann step is not available there by the same argument. These statements do not treat backgrounds with nonconstant \(\Theta\) at \(n=1\), wedge subsystems defined by spectral projectors or relational constructions, the gauge-sector modular flow beyond its components, edge modes or the measure of the matrix integral. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

The block above is `insert-r1.tex` shown with LF line ends. The integrated bytes are those of `insert-r1.tex` (CRLF, ending CRLF CRLF). Its structure:
- title `R\'enyi trace of the constant-\(\Theta\) state and the coordinate matrix of its replica (conditional; not closure).`;
- body paragraph (BW step);
- `\emph{Selected coordinate matrix.}` (lemma, two displays);
- `\emph{Tip.}` (Krein, numerics, column-sum display, doublet);
- `\emph{Consequences, orbifold and dynamics.}` (orbifold display, EOM statement);
- a scope paragraph closing with `Problem~B remains open and PROGRAMME CONDITIONAL.`

References and citations:
- `\ref{ass:EE}` (verified unique).
- Cites `BisognanoWichmann1976`, `CasiniHuerta2009`, `LewkowyczMaldacena2013` (existing) and `GomisMehen2000` (new).
- No new labels.

### File 2: `bib/namcg.bib`

The new entry is appended as `old + b"\r\n" + new` (bytes in `bib-insert-r1.bib`):

```bibtex
@article{GomisMehen2000,
  author  = {Gomis, Jaume and Mehen, Thomas},
  title   = {Space-Time Noncommutative Field Theories and Unitarity},
  journal = {Nucl. Phys. B},
  volume  = {591},
  pages   = {265--276},
  year    = {2000},
  doi     = {10.1016/S0550-3213(00)00525-3},
  eprint  = {hep-th/0005129},
  archivePrefix = {arXiv}
}
```

The record was verified on arXiv abs/hep-th/0005129 (title, authors, journal reference Nucl. Phys. B591 (2000) 265-276, DOI).

### Stale-sentence audit (no second splice)

- **L318** ("...which replica the matrix state selects depends on the state and the tip regularisation, which are not derived here"). Still true: "here" is that paragraph. The new paragraph derives the selection only in its class.
- **L357** ("...and which replica the matrix state selects is not derived here"). Still true for the same reason.
- **L565** ("They do not show that `Tr rho_D^n` of the matrix state is this replica"). Still true. In the class, the new paragraph shows it is not.
- **L587**, the 137 paragraph's "They do not show that `Tr rho_D^n` of the matrix state is this replica". Still true, as above.
- **L286** ("The first is the replica of the same state, since `Tr rho_D^n` is built on the cover of the same background"). Consistent, and now supported in class.
- **The 136 sentence on the pulled-back replica** ("the coordinates are pulled back by the n-to-one projection and do not separate the sheets"). Consistent: the selected `w` does not separate the sheets.

No live sentence becomes false, so no second splice is proposed.

## Verification scripts

All are in `proposals/139-b-trrho-replica/`.

| File | Purpose |
|---|---|
| `verify_139.py` | Main pack. A: exact finite-matrix identities, including teeth (A5-A7) and the EOM statements (A8, A9, A12). B: symbolic (Weyl symbol, Hurwitz, column sum, coset lemma brute force, normalisation, orbifold, area coefficients, Krein threshold). C: chain numerics (Laguerre control, rank-one identity, Krein vs chain, tip data, limit-point sectors, diagonal blocks). T: teeth (resonance, bound state, doublet, irregular branch, 136 tip term). |
| `verify_139.out` | Default run: 0 failures, 3m33s. |
| `verify_139_offdefault.out` | Off-default run (`--K 40000 --seed 1 --alist 0.25,0.4,0.75 --tipc 0.3,1.25,2.5 --times 500,1500,5000`): 0 failures, 14m49s. |
| `verify_139_v0.out` | First full run of an earlier in-place version (K=30000). Its C6 used the 136 fit window `[10,200]`, which is contaminated by the `t^{-|L|}` tip tail of the associated-Laguerre `l = -2` sector (`b = -0.5078` vs `-0.5`). It recorded 1 FAIL. C6 was replaced by a late-time difference to `J^Lag_{|L|}` (`< 1e-3` by `t = 300`), and A12 and B6b were added. The v0 script bytes were not preserved; only its output is kept. |
| `explore*_139.py` | Exploratory scripts, not part of the pack. explore4/5 contain the abandoned full-trace fuzzy-disc attempt with its edge artefact. |
| `make_139_r1.py` / `make_139_r1.out` | Generator: pins, guards with 18 payload and 6 bib injected positive controls (all FIRED), canonical splice, POST recomputed by slicing. |
| `cert_139.py` / `cert-139-r1.txt` | Out-of-repo compile certificate plus build_check-form `git diff --check`. Result: rc `[0,0,0,0]`, 462 pages, 0/0/0 undefined/undefined/multiply defined, one 1.215pt box (baseline), throwaway diff-check rc=0 (control rc=2), scratch trees removed. |

**Reproduction pack** (run from the repo root):

1. `python proposals/139-b-trrho-replica/verify_139.py`
   - Expect `SUMMARY: 0 failure(s)`.
   - Invariants:
     - B4 prints `(1 - n**2)/(12*n)`;
     - B14 gives `[1/2, 0, -1/2]`;
     - C3 `D_chain == D_Krein` to 5 decimals (`a = 1/2`: `0.10724 0.04727 0.01572`);
     - T3 doublet min eigenvalue `< 0` (`a = 1/2`: `-0.0587`).
2. `python proposals/139-b-trrho-replica/verify_139.py --K 40000 --seed 1 --alist 0.25,0.4,0.75 --tipc 0.3,1.25,2.5 --times 500,1500,5000`
   - Expect 0 failures.
   - `a = 0.25`: `D_chain = D_Krein = [0.07997 0.0604 0.03836]`.
3. `python proposals/139-b-trrho-replica/make_139_r1.py`
   - Prints `payload guards: CLEAN`, every `CTRL-FIRED` and `BCTRL-FIRED`, and the pins in the table below.
4. `python proposals/139-b-trrho-replica/cert_139.py <dir outside the repo>`
   - rc `[0,0,0,0]`;
   - 0 undefined citations or references, 0 multiply defined;
   - one Overfull box (1.215pt baseline, now at lines 3592--3593, i.e. 3565+27), none above 2pt;
   - probes found, `'??'` count 0;
   - throwaway `git diff --check` rc=0, and the control rc=2.

**Pin table**

| Object | sha1 | bytes |
|---|---|---|
| appH PRE (re-pinned immediately before generation) | 90412cc2ab5863e3d59267b835f9e3d24930c237 | 922920 |
| payload `insert-r1.tex` | 1cb3ce9f1b3734e8a4d93e21f97b0429c911ffbe | 8296 |
| appH POST `appH-spliced-139-r1.tex` | ea22f86abd9a360e57ba55989bb0c4b8d0ad12a9 | 931216 |
| bib PRE | 144d0d9b36aa1737a0dd84af5510c4c3ce602294 | 38306 |
| bib payload `bib-insert-r1.bib` | c846bfb5d3700e6e9838ff4d8e84c79151637b02 | 347 |
| bib POST `namcg-spliced-139-r1.bib` (= PRE + CRLF + payload) | f2d38e2a90c7eab9fccb140d9673e8abedf923e5 | 38655 |
| `verify_139.py` | 2a2ffbb8d684211f61455aba46752766d27f146e | - |
| `make_139_r1.py` | 4ce38b4a376948fea49e4f36ac917ce994ddcb39 | - |
| `cert_139.py` | a7ced0c2666162672238d135a12ae11be667013a | - |

Anchor: PRE line 590, POST line 617. The payload is POST L590-616 and has CRLF=27.

**Margin scan.** No Overfull `\hbox` above 2pt. The single 1.215pt box is the accepted baseline box, outside the payload.

## Decisions Taken

1. **F5 (route choice): routes (i), (iii) and (iv) were computed in one package, and (ii) was deferred.**
   - Route (i), BW, is the only route giving a derivation-grade selection in a stated class. At constant Theta, BW reduces to an established theorem via the exact Weyl isomorphism.
   - Route (iii), orbifold, costs one identity and gives a consistency datum.
   - Route (iv), dynamical, shares the selection lemma's algebra (the exact EOM for rotation-covariant `w`) and gives a bounded no-go with ranked relaxations.
   - Route (ii), the spectral-projector / relational wedge, needs a new subsystem construction and is a separate package (open avenue 2).
   - Rejected: pursuing (ii) first, whose expected output was conditional and unranked.
2. **How the F5 question is answered.** It is answered as "which coordinate matrix realises the BW `Tr rho_D^n`" (spectral criterion, coset lemma), and not by postulating the moment map. The moment-map form `w w^dag = 2 theta (J+c)` is recorded as equivalent. Reason: the spectral criterion is derived from item 1, whereas postulating the moment map would be an input.
3. **Doublet.** It is reported as a limitation of the realisation `w`, not of the identification. Reason: item 1 fixes the replica of every component independently of `w`.
4. **Not claiming the full-trace fuzzy-disc numerics.** The edge artefact was traced to the truncation; the orbifold rests on the exact Weyl identity.
5. **C6 method change after v0.** The window fit was contaminated by tip tails. A late-time difference to the Laguerre reference was adopted, and the v0 output is recorded.
6. **Bib.** `GomisMehen2000` is cited because the scope sentence makes a literature claim (no unitary S-matrix for time-space NC) that bounds the BW step. HNTW 1412.5606 is not cited because its fetched abstract does not support an orbifold claim.

## Milestone assessment

**Possible BREAKTHROUGH candidate (modest), for the gatekeeper and author to judge.** This is a derivation, within a stated class, of the gating identification for Problem B: which replica `Tr rho_D^n` of the matrix state is, and which Z_n-invariant coordinate matrix realises it (F5 answered: the coset or moment-map choice; not `X^n`, not equal offsets, not the 136 `X`). It uses no new unsupported input beyond:
- the Weyl-symbol wedge definition;
- the BW theorem for the Gaussian free field;
- the commutative-cone sector-sum convention already in use.

Against the milestone bar:
- The class is narrow: constant Theta, Gaussian order.
- The consequence for the target is negative: `G_A = G_T` still needs `n_D = 4` (fixed-state gap `4 - n_D`), and the 136/137 condition `N_s + 4 n_D = 14` does not apply to `Tr rho_D^n` in class.
- B's original target is not derived.

If the gatekeeper judges the BW step to be the manuscript's existing working assumption (L286) restated, rather than a new derivation, then this is **routine** (a consequential sub-lemma plus F5 resolution). No label changes in either case.

## Status-label recommendation

The current critical-path list, re-derived from ch17 L650-668 and the appH ledgers, is A, B, C, D1, E, F, G-derived and N (H, I, J optional). Problem B: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, **unchanged**. No label change is recommended.

## Author decision needed

None.

## Remaining open step

The original B target still needs:
- `delta S_D = 0` at fixed volume for the tensor block;
- `-4 kappa_X` (or a content mechanism) for `G_A = G_T`;
- the map `g^(0) -> g`.

The replica identification is now settled only in the constant-Theta Gaussian class.

**Open avenues, ranked derivation-first:**
1. **B.trrho-nonconstant-bw (positive-aimed).** Extend the BW identification to rotation-invariant `n = 1` backgrounds `Theta^12 = 1/f(r)` (the rest of the block class). There the Gaussian measure is no longer the free field on symbols, and a geometric modular flow needs an argument: for example Hislop-Longo-type conformal results (`HislopLongo1982` is in bib), or a perturbative modular Hamiltonian in `f - 1`. What transfers: the selection lemma (items (i)-(iv)) holds for any far field, and the coset criterion is the spectral test.
2. **B.trrho-relational-wedge (positive-aimed).** Define the wedge by a spectral projector of the coordinate matrices, or relationally (Fliss-Frenkel-Hartnoll-Soni, in bib). Then test whether its modular flow is `ad J` at Gaussian order. This would remove the Weyl-symbol choice.
3. **B.trrho-doublet-gauge.** A gauge function that cancels the tip coupling `+-(delta^r - delta^s)` of the doublet in the realisation `w` (gauge-function family L295-300). It would make `w` a full realisation, but would not change the identification.
4. **B.trrho-tip-source (dynamical, route iv relaxations).** Ranked: (a) an `n`-dependent tip source from the replica itself (cosmic-brane analogue); (b) coupling to the `(x3,x4)` factor or to the transverse matrices; (c) quantum (one-loop) corrections to the tip equation. Expected outcome: conditional.
5. *(bottom, same-class widening)* Fermion realisation in `w` (integer bimodule twists give periodic gluing; the antiperiodic twist set for even `n` is not produced) and the interacting BW obstruction beyond Gaussian order (Gomis-Mehen). Both are expected to be negatives in further named classes.

**Gating note.** Avenue 1 is gated only by B itself. The derivation of `-4 kappa_X` (`B.ncone-edge-measure` and related) remains the gating step for `G_A = G_T` and is unaffected, except that it must now be sought against the fixed-state gap `4 - n_D`.

## Special instructions for the gatekeeper

**Scope.** Do not let the text or a summary assert:
- that B, `ass:EE` or `G_A = G_T` follows;
- that the selection holds beyond constant Theta, beyond Gaussian order, or for non-symbol wedges;
- that `w` realises `Tr rho_D^n` for the doublet;
- that the orbifold agreement proves the continuation in `n`.

**Re-derive:**
- the coset lemma (iv) and its converse;
- the rank-one identity, which hinges on the bimodule chain starting at index 0 on both sides;
- `1 + v m0(0) = 1/2`, and the `a t^{-a}` tail;
- the doublet tip coefficient `-a/2 -+ a` (sign and factor: 136's coupling `+-(delta_m - delta_{m+l})` in the same units as the chain's `lambda^2`);
- the normalisation `ln Z_w - n^2 ln Z_1 = n W_n` and its entropy.

**Check** that the BW application is to the Gaussian free field on Weyl symbols, and that "Hilbert-Schmidt matrices to `L^2(R^4)`" is the correct unitary.

**Off-default.** Run `--alist 0.2,0.6,0.8 --tipc 0.4,1.6,3` (note: tails for `a = 0.2` are slow; C4's factor-2 tail test may need `--times 1000,3000,10000` with `--K 60000`).

**Process.** Not a full-scan package. One paragraph is added and one bib entry appended. No definition, assumption, scope or status passage changes.
