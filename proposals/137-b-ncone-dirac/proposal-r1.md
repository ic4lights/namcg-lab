# Proposal 137-b-ncone-dirac, round 1

## Result

Edge **B.ncone-dirac-nD** (frontier rank 12; review-136-r2 open avenue 3). This adds Dirac fields to the item-136 replica built from the matrix algebra (the weighted shift `X|m+1> = lambda_m |m>` at `N = infinity`, block class, one loop, `alpha = 1`, `LUV^2` term).

**Positive part (conditional sub-lemma; derivation-grade within the class):**
1. **Exact for every `lambda_m`.**
   - `(gamma^a[x^a,.])^2 = Box + i sigma_3 ad_[x1,x2] = diag([X^dag,[X,.]], [X,[X^dag,.]])`.
   - On `|m><m+l|` each spinor component is the 136 Box chain plus `kappa(delta_m - delta_{m+l})`, with `kappa = -+1/2`. That is half the connection-doublet coupling, and it vanishes at `l = 0`.
   - The `(x3,x4)` factor adds no spin term.
2. **Poisson limit, indices.** For the spinor the indices are perfect squares, `n nu = |l +- (n-1)/2|` (not so for the vector). With `j = l -+ 1/2` in `Z + 1/2`, they are exactly the antiperiodic polar-frame cone orders `|j/n +- 1/2|`, with monodromy `-e^{2 pi i n sigma}`.
3. **The gluing is fixed by the algebra.** Psi is a matrix, so `l` is an integer and the antiperiodic gluing is not a choice. The manuscript's L303/L308/L312 record the gluing as an input; within this replica it is supplied.
4. **The extension is fixed by the algebra.** The `l = 0` chain is the scalar chain, so zero flux selects the signed order `(1-n)/(2n)`. For `n > 1` this is the less singular extension of L308, which L312 also lists as a choice.
5. **Closed form.** Take Friedrichs values in the `l != 0` sectors and the ell-sum as for the commutative cone (zeta). Then, for `0 < n < 3`:
   - `R_f(n) = (1/12)(1/n - n) + (n^2-1)/(8n)`, analytic in `n`.
   - `2 R_f(n) = (n^2-1)/(12n)` for all such `n`. This is the fixed-state two-component-block value with antiperiodic gluing and the less singular extension.
6. **Area coefficient.** Per component it is `-1/12`. A Dirac field contributes `+1/3`, its fixed-state (Tr rho^n gluing) value, so the Dirac sector adds no tip term. The spin coupling carries the Dirac part `-n_D/2` of `kappa_X`, and it cancels at first order in `n-1`.

**Bounded negative.**
- `c_A^alg = -N_tot/12`, and `c_A^alg - c_T = 4 kappa_X - N_tot/4 = (14 - N_s - 4 n_D)/4`.
- Relative to the fixed-state replica (`c_A - c_T = 4 - n_D`), the tip supplies `-(N_s+2)/4` for every `n_D`. This is a count of bosonic components, not a term in `kappa_X`.
- So the Dirac sector does not supply the missing `-4 kappa_X`. `G_A = G_T` holds in this replica iff `N_s + 4 n_D = 14`: the L329 condition, now derived on the algebra replica with no gluing prescription.
- At `(6,2)` both coefficients vanish, which is no information on G.
- Integer solutions with `N_s <= 14`, `n_D <= 4`: `(2,3)`, `(6,2)`, `(10,1)`, `(14,0)`, with common `c = 2/3, 0, -2/3, -4/3`. These are content conditions, not predictions, and none is put in the payload.

Problem B is not closed. No label change.

## Target and status

- **Problem B ledger label** (appH L159-160), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
  - ch17 L121-123: "*CRITICAL PATH; OPEN.*" This is consistent.
  - ch17 L707-710 completion item: "Problem~B is a lemma: Assumption~\ref{ass:EE} is no longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke Assumption~\ref{ass:dictionary}."
- **Original target** (appH L181-190; ch17 L124-137): derive `delta S_D = 0` at fixed volume for the non-conformal tensor block from the microscopic action, with a specified map `g^(0) -> g`.
- **Chain-3 sub-target:** the missing `-4 kappa_X` in `G_A = G_T` (appH L497, L508, L521, L538, L563).
- **Dependencies:**
  - A gates the DERIVED classification of results that invoke ass:dictionary (frontier gating note, src ch17 L664-665, L704-706).
  - This package does not invoke ass:dictionary. It works in the Poisson-limit replica class.
- **Classification:** PROGRAMME-CONDITIONAL. A conditional sub-lemma plus a bounded negative, not a derivation of the target.
- **Discrepancies:** none found between the ledger and ch17.

## Source reading

- Digest + targeted reads; not a full scan. `make_digest.py --check` printed DIGEST CURRENT, which is weak evidence on this dirty tree. The PRE sha1 was re-pinned instead.
- **Read in full:**
  - appH L150-340 (ledger, first law, insertion identity, replica cone, normalisation, gauge, fermionic content, fermion gluing, spin/Lichnerowicz/smooth cone, replica prescriptions, next order)
  - appH L396-408
  - appH L482-568 (Noether charge, matrix gauge realisation, Schwinger-Dyson, 135 measure Jacobians, 136 algebra replica, nearest published)
  - ch17 L115-137, L660-670, L704-710
- **Label definitions verified:** eq:LUV-def ch03 L119; eq:Smatrix ch03 L143; ass:EE ch06 L71; ass:emergent-op ch08 L288. The payload cites none of them.
- **Other sources read:**
  - frontier.yaml, the B.ncone-* edges and chain 3
  - reports/sme-scout-20261128-1946.md (in full)
  - 136 review-r2 (in full) and verify_136.py (in full); 135 review-r2 avenues
  - adversary-P-20261128-1705 F4
  - ledger tail (POST-60..62)
- No unreadable files.

## Research and reasoning

**Setting.** This is the 136 paragraph (appH L548-566):
- block class `Theta^12 = 1/f`, `Theta^34 = 1`;
- weighted shift `X = x1 + i x2`, `delta_m = lambda_m^2 - lambda_{m-1}^2`, and `lambda_m^2 = ((n+1)(m+c))^{2/(n+1)}`.

The Dirac operator is the matrix form of the fermionic-content paragraph (L303), `O_f = -(gamma^mu D_mu)^2` with `D_mu = {x_mu,.}`. At matrix level `[x,.] = i{x,.}`, so `O_f = (gamma^a[x^a,.])^2`. The Yukawa terms vanish on the background and are dropped, as in L303.

**Step 1 (exact).**
- With `A_a = ad_{x_a}`, `(gamma^a A_a)^2 = sum A_a^2 + (1/4)[gamma^a,gamma^b][A_a,A_b]`, and `[ad_x, ad_y] = ad_[x,y]`.
- In the block class, `[x1,x3] = ... = 0` and `[x3,x4]` is a constant (oscillator), so only the `gamma^{12}` term survives.
- In the transverse factor (Pauli `gamma^1, gamma^2`), `D = [[0, ad_{X^dag}],[ad_X, 0]]`. So `D^2 = diag(ad_{X^dag} ad_X, ad_X ad_{X^dag}) = Box + i sigma_3 ad_[x1,x2]`.
- `[x1,x2] = (i/2)[X,X^dag]` is diagonal, with entries `(i/2) delta_m`. Then `i sigma_3 ad_[x1,x2]` acts on `|m><m+l|` as `-(sigma_3/2)(delta_m - delta_{m+l})`. The sign flips on `|m+l><m|`. The connection doublet has `+-(delta_m - delta_{m+l})` (136 A7), so the spin coupling is half of it.
- Checks: verify_137 A1-A7, including the supersymmetric pairing (equal nonzero spectra of `ad_{X^dag}ad_X` and `ad_X ad_{X^dag}`).

**Step 2 (Poisson limit).**
- The 136 map B12 is linear in the coupling. A coupling `kappa(delta_m - delta_{m+l})` adds `2 kappa l (n-1)/n^2` to `nu^2` (B0).
- With the centrifugal term (136 B13), `n^2 nu^2 = l^2 + 2 kappa l (n-1) + ((n-1)/2)^2`.
- For `|kappa| = 1/2` this equals `(l +- (n-1)/2)^2` (B1). For `|kappa| = 1` the discriminant is `3(n-1)^2 != 0` (B2).
- Setting `j = l -+ 1/2` gives `|j/n +- 1/2|` (B3). The Cartesian monodromy `e^{2 pi i n q}` with `q = j/n + sigma` equals `-e^{2 pi i n sigma}` (B4), which is the L308 antiperiodic (Tr rho^n) monodromy.
- Interpretation: the scalar indices have the imaginary twist `|l + i(n-1)/2|/n` (L331), while the spinor coupling turns it into a real twist.

**Step 3 (sum).**
- For orders `|l + a|/n`, `l` in `Z`, the zeta-regularised constant is `sum(1/4 - nu/2) = B_2(a')/(2n)`, where `a'` is the fractional part of `a`. This uses `zeta(-1,x) = -B_2(x)/2` and `zeta(0,x) + zeta(0,1-x) = 0`.
- Control: the untwisted cone gives `1/(12n)`, i.e. `(1/12)(1/n - n)` relative (B5).
- Spinor component, `a = (n-1)/2`:
  - `n < 1`: `a' = (n+1)/2`. The `l = 0` order `(1-n)/(2n)` equals the signed order.
  - `1 < n < 3`: `a' = (n-1)/2`. The signed `l = 0` order replaces `|mu|`, which adds `(n-1)/(2n)`.
  - Both give `R_f = (1/12)(1/n - n) + (n^2-1)/(8n)` (B6, B7). A Friedrichs `l = 0` gives a different continuation that is non-analytic at `n = 1` (B8).
- Fixed-state comparison: the antiperiodic, less-singular per-block value is `sum_k a_k^2 = (n^2-1)/(12n)` (L308; B9 exact for `n = 1..7`). This equals `2 R_f` identically (B10).
- `n < 3` is needed because the closed form uses `a' = (n-1)/2`. For `1 < n < 3` the sector `l = -1` (lower sign) has `nu = (3-n)/(2n) < 1` (limit circle), and Friedrichs is taken there. This is checked numerically (C2).

**Step 4 (area).**
- `-R_f'(1) = 1/6 - 1/4 = -1/12` per component (B11). This agrees with the 136 scalar `R(n)` at first order and differs at second order (B12).
- Dirac: weight `-1` times 4 components times `(-1/12)` gives `+1/3` (B13). This equals the fixed-state antiperiodic value (L303) and the smooth value (L316).
- Bookkeeping: `c_A^alg = -N_tot/12` (B14). Using `c_T = N_tot/6 - 4 kappa_X` (B15, the L303 formula at `alpha = 1`), the tip term is `-(N_s+2)/4`, independent of `n_D` (B16), and the gap is `(14 - N_s - 4 n_D)/4` (B17). At `(6,2)` both are 0 (B18).
- The step "the spin coupling cancels at first order" is the 136 B11 identity at coupling scale `1/2`, checked on the chain in D1. Exactly, `nu_+ + nu_- = 2l/n` for `l >= 1`, against `2 sqrt(l^2 + ((n-1)/2)^2)/n` for the scalar pair.

**Step 5 (numerics, default K = 30000).**
- Sector constants, `l` in `{0, +-1, +-2}`, `n` in `{0.8, 0.9, 1.0, 1.1, 1.2, 1.5}`: max deviation from prediction `1.7e-3`, at `n = 1.5`, `l = -1` and `+2`.
  - The two deviations are equal (`-1.74e-3`). These two chains are supersymmetric partners (A7).
  - With windows x1/x3/x10 the deviation falls to `1.7e-3 / 3.1e-4 / 4.1e-5` (C5). It is a fit-window systematic, as in 136 D2.
  - All other deviations are `<= 8.8e-4`.
- Limit-circle sectors: Friedrichs, far from the other branch (C2).
- `n = 1`: Laguerre values to `4e-6` (C3).
- Tip data (c in {0.5, 3}, random first six conductances): `|Db| <= 2.2e-4` (C4).
- First-order cancellation: symmetric quotients about `2e-4` at `h = 0.05` and `8e-4` at `h = 0.1`. The ratio is about 4, i.e. `h^2` scaling (D1).

**Route (a) note** (not in the payload; a lead for B.ncone-trrho-replica):
- At integer `n`, the Z_n-invariant subalgebra of the 136 replica is generated by `Y = X^n` (and `N`).
- Its Poisson bracket is `{w, wbar}` proportional to `|w|^{1 - 1/n}`. That is the 136 form at `n' = 1/n`, not the `n = 1` (constant-Theta) algebra (Z1). Numerically, `mu_p^2 ~ p^{3/2}` for `n = 3` (Z2).
- So the 136 replica is not a Z_n cover of the `n = 1` algebra in the generator sense, unlike the pulled-back n-sheeted cover.
- Also, a Bisognano-Wichmann argument for the Gaussian fluctuation sector on the fixed constant-Theta background gives the pulled-back cover. L286 already records this: "Tr rho_D^n is built on the cover of the same background".
- Both points weigh against a positive identification Tr rho_D^n = 136 replica on a fixed background. Any positive route must use a dynamical (Lewkowycz-Maldacena-type) replica in which Theta adjusts with `n`.
- Adversary F4 (finite-N Lie-type rank <= 2) does not bind here: the weighted shift is infinite-dimensional and not Lie-type.

**Literature.** No new citation. Only manuscript-integrated sources are referred to, and only by paragraph name (L303, L308 cite CasiniHuerta2009, FursaevMiele1997, Solodukhin2011). The scout's Kabat / Fursaev-Miele / Solodukhin-2015 remarks were not re-fetched and are not used. Spin-1/2 having no contact term is a pattern consistent with the result, not an input.

## Claim classification

| Claim | Class |
|---|---|
| `D^2 = Box + i sigma_3 ad_[x1,x2] = diag(ad_{X^dag}ad_X, ad_X ad_{X^dag})`; sector chains with `kappa = -+1/2`; zero at `l = 0`; no spin term from `(x3,x4)` | established (exact, every lambda_m) |
| Perfect-square indices `n nu = |l +- (n-1)/2|`; equality with the antiperiodic orders and monodromy | established in the Poisson limit (symbolic) |
| Gluing fixed by integer `l` (Psi a matrix); half-integer `l` is the graded twist, not normalised at `n = 1` | established within the replica |
| `l = 0` zero-flux = signed order = less singular extension for `n > 1` | derived in the Poisson limit (inherits 136) |
| `R_f(n)` closed form; `2 R_f = (n^2-1)/(12n)` = fixed-state value | conditional: Friedrichs at `l != 0`, zeta ell-sum, `0 < n < 3` |
| Per Dirac `+1/3`, no Dirac tip term; spin coupling cancels at first order | conditional (same hypotheses) |
| `c_A^alg = -N_tot/12`; gap `(14 - N_s - 4 n_D)/4`; tip `-(N_s+2)/4` | conditional (plus block class, one loop, `alpha = 1`, `LUV^2`, `s >>` tip cell) |
| Sector constants at sampled `n`, tip-data independence, limit-circle Friedrichs | numerical only |
| `-4 kappa_X` not supplied by the Dirac sector; `G_A = G_T` iff `N_s + 4 n_D = 14` | bounded negative / content condition |
| Tr rho_D^n is this replica | unresolved (not claimed) |
| Z_n-subalgebra note | established (Poisson limit), proposal-only lead |

## Proposed changes

**File** `chapters/appH-microscopic-proofs.tex`.

- **Splice.** One insertion, immediately before the line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`. The anchor occurs once in PRE (L567), preceded by `...PROGRAMME CONDITIONAL.\r\n\r\n`, which closes the 136 paragraph.
- **Operation.** `pre.replace(anchor, payload + anchor, 1)`. The payload ends CRLF CRLF, so the joins are `...CONDITIONAL.\r\n\r\n\paragraph{D` and `...CONDITIONAL.\r\n\r\n\paragraph{N`.
- **What stays.** Nothing is removed or replaced. All existing text is kept.

Payload: `proposals/137-b-ncone-dirac/insert-r1.tex` (generated from `payload_src_r1.tex`):

```latex
\paragraph{Dirac fields on the replica built from the matrix algebra (conditional; not closure).}
Keep the setting of the preceding paragraph and add \(n_D\) Dirac fields with the operator \(\mathcal O_f\) of the paragraph on fermionic content, realised on the weighted shift as \(\mathcal O_f=(\gamma^a[x^a,\cdot\,])^2\) without the Yukawa couplings. Only the term in \([x^1,x^2]\) contributes a spin term, since \([x^3,x^4]\) is a constant and the two factors commute. With \(\gamma^1,\gamma^2\) Pauli matrices the transverse part is
\[
  \Box+\mathrm i\sigma_3[[x^1,x^2],\cdot\,]=\operatorname{diag}\bigl([X^\dagger,[X,\cdot\,]],[X,[X^\dagger,\cdot\,]]\bigr),
\]
and two of the four components carry each sign of \(\sigma_3\). On \(|m\rangle\langle m+\ell|\) a component carries the Jacobi matrix of \(\Box\) plus \(\kappa(\delta_m-\delta_{m+\ell})\), \(\kappa=\mp\tfrac12\), half the coupling of the connection doublet and zero for \(\ell=0\). These statements are exact for every choice of the \(\lambda_m\).

\emph{Indices and gluing.} In the Poisson limit the coupling adds \(2\kappa\ell(n-1)\) to \(n^2\nu^2\). For \(\kappa=\pm\tfrac12\) the indices are therefore the perfect squares \(n\nu=\lvert\ell\pm\tfrac{n-1}2\rvert\), \(\ell\in\mathbb Z\); for the vector, \(\lvert\kappa\rvert=1\), they are not. With \(j=\ell\mp\tfrac12\in\mathbb Z+\tfrac12\) they are the orders \(\lvert j/n\pm\tfrac12\rvert\) of the Cartesian components of a Dirac field on the cone of angle \(2\pi n\) with the antiperiodic polar frame, of monodromy \(-e^{2\pi\mathrm in\sigma}\) (paragraph on fermion replica gluing). Since \(\Psi\) is a matrix, \(\ell\) is an integer and this gluing is not a choice. Half-integer \(\ell\) would give the twist of the graded trace, which is not normalised at \(n=1\). The \(\ell=0\) chain is that of the scalar, so zero flux selects the signed order \((1-n)/(2n)\), which for \(n>1\) is the less singular extension of that paragraph. Take Friedrichs values in the sectors \(\ell\neq0\) and the sum over \(\ell\) as for the commutative cone. Then for \(0<n<3\) the relative transverse heat-trace constant of one component is
\[
  R_f(n)=\frac1{12}\Bigl(\frac1n-n\Bigr)+\frac{n^2-1}{8n},
\]
which is analytic in \(n\). Moreover \(2R_f(n)=(n^2-1)/(12n)\) is the value of a two-component block of the fixed-state replica with antiperiodic gluing and the less singular extension, for every such \(n\).

The chains were diagonalised with \(3\times10^4\) and \(6\times10^4\) sites at proper times large compared with the tip cell. For \(0.8\le n\le1.5\) and \(\lvert\ell\rvert\le2\) the constants agree with \(\tfrac14-\nu/2\) (\(\ell\neq0\), also where \(\nu<1\)) and with \(\tfrac14+(n-1)/(4n)\) (\(\ell=0\)) to \(2\times10^{-3}\), a fit-window systematic that falls below \(2\times10^{-4}\) on longer proper times. They change by less than \(3\times10^{-4}\) when \(c\) or the first six \(\lambda_m\) are changed, and \(n=1\) gives the Laguerre values.

\emph{Area term.} Per component \(-\partial_nR_f|_{n=1}=\tfrac16-\tfrac14=-\tfrac1{12}\), the scalar value of the preceding paragraph, and with the weight \(-1\) a Dirac field contributes \(+\tfrac13\), its fixed-state value: the Dirac sector adds no tip term. The spin coupling carries the Dirac part \(-n_D/2\) of \(\kappa_X=1-n_D/2\); it changes the sector constants but cancels from their sum at first order in \(n-1\), as for the connection doublet. Hence \(c_A=-N_{\mathrm{tot}}/12\) with \(N_{\mathrm{tot}}=N_s+2-4n_D\), and
\[
  c_A-c_T=4\kappa_X-\frac{N_{\mathrm{tot}}}4=\frac{14-N_s-4n_D}4 .
\]
Relative to the fixed-state replica, where \(c_A-c_T=4-n_D\), the tip supplies \(-(N_s+2)/4\) for every \(n_D\), a count of bosonic components, and not a term in \(\kappa_X\). In this replica \(G_A=G_T\) therefore holds if and only if \(N_s+4n_D=14\), the condition of the paragraph on replica prescriptions, now with no gluing prescription. At \(N_s=6\), \(n_D=2\) both coefficients vanish, which carries no information on \(G\).

These statements are for the block class, the Poisson limit away from the tip, one loop, \(\alpha=1\), the \(\LUV^2\) term with proper times large compared with the tip cell, and \(0<n<3\). They take Friedrichs values in the sectors \(\ell\neq0\), checked numerically for \(\lvert\ell\rvert\le2\), and the sum over \(\ell\) as for the commutative cone. They do not show that \(\operatorname{Tr}\rho_D^n\) of the matrix state is this replica. They do not treat fermion edge modes, Moyal corrections at the cutoff or the measure of the matrix integral, and they do not derive the content or the fermion coupling. They give no value or sign of \(G_{\mathrm{eff}}\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Payload facts.** `\LUV` is the manuscript macro already used in the 136 paragraph. There is no `\ref`, `\eqref`, `\cite` or `\label`. Cross-references are by paragraph name, as in the 136 paragraph.

**Checks behind each cross-reference (all in the live PRE):**
- L303 (fermionic content): `c_A - c_T = 4 - n_D`, weight `-1`, `O_f`, "Yukawa couplings ... dropped".
- L303/L310: `c_T` formula.
- L308 (fermion replica gluing): monodromy `-e^{2 pi i n sigma}`, "less singular extension", "graded trace ... not normalised there".
- L329 (replica prescriptions): "vanishes only for N_s+4n_D=14".
- L557/L561 (preceding paragraph): zero flux, the signed order and the Friedrichs values.

**Stale-sentence check** (every live sentence the result touches):
- 136 scope sentence L565, "...they do not treat Moyal corrections at the cutoff, the Dirac sector, edge modes or the measure...". It is scoped to "These statements" of the 136 paragraph (bosonic, `n_D = 0`), so it stays true. Not stale; no edit.
- L563, "G_A=G_T holds in this replica only for N_s=14, the case n_D=0 of the condition...". It stays true for `n_D = 0`, and the new paragraph extends it to `n_D > 0`. Not stale.
- L519, "...for Moyal corrections and the measure of the matrix integral it is not computed anywhere in this book". Still true: the payload computes neither. Not stale.
- L303 "The gluing selected by a quasi-free state with rotational modular flow is stated below", L312 "conditional on ... the choice of self-adjoint extension", and L318 "which replica the matrix state selects depends on the state and the tip regularisation, which are not derived here". All three are scoped to their own replicas or to the state. The new paragraph supplies the gluing and the extension only within the algebra replica, and does not derive the state, so none goes stale.
- L499/L512, "do not determine ... the Dirac sector". Scoped to their own statements. Not stale.
- No second splice is needed.

No bib change: bib PRE = POST = `144d0d9b36aa1737a0dd84af5510c4c3ce602294`.

## Verification scripts

All scripts are in `proposals/137-b-ncone-dirac/`.

- **`verify_137.py`** (sha1 `71b7c6522de8c55174b7d52ce50dcd8e9a239687`). Sections:
  - A: exact finite identities, A1-A7
  - B: symbolic, B0-B18
  - C: sector numerics, C1-C5
  - D: first-order cancellation, D1
  - Z: route-(a) note, Z1-Z2
  - T: teeth, T1-T6
- **`verify_137_v0.py` / `verify_137_v0.out`.** The byte copy of the first version (sha1 `1cafa010b6b623ce9ee499281fcba3bd42a4b930`) and its default output (sha1 `c6123b8739152704dfb0e11c01cfd1898bd4f0a6`, "2 FAIL": C1/C2 at TOL `1.5e-3`, n = 1.5).
  - The only changes from v0 to the current script: C1/C2 use the stated bound `TOLC = 2e-3`, and the window-convergence check C5 is added. C5 shows that the n = 1.5 excess is a fit systematic (`4e-5` at window x10).
  - The teeth keep `TOL = 1.5e-3`. The numerics are otherwise identical.
- **`make_137_r1.py`.** The generator, with 16 hygiene guards, each with an injected positive control (all FIRED), plus the canonical splice and independent slice recomputation. Output in `make_137_r1.out`.
- **`cert-137-r1.txt`.** The out-of-repo compile cert.

**Reproduction pack** (from the repo root):

| Command | Expected invariant output |
|---|---|
| `python proposals/137-b-ncone-dirac/verify_137.py` (default K = 30000, about 10 min) | `ALL PASS`, rc 0; B6/B7 closed form; B11 `-1/12`; B17 gap `(14 - N_s - 4 n_D)/4`; solutions `[(2, 3), (6, 2), (10, 1), (14, 0)]`; C5 windows about `1.7e-3 / 3.1e-4 / 4e-5`; output `verify_137.out` |
| `python proposals/137-b-ncone-dirac/verify_137.py --K 60000 --seed 1 --tipc 0.3,2 --nlist 0.85,0.95,1.0,1.05,1.3,1.5 --window 12,240 --dwindow 120,3600` (about 50 min) | `ALL PASS`, rc 0; max sector deviation 1.3e-3 (n = 1.5), C5 windows 1.3e-3 / 2.3e-4 / 3.0e-5; tip shifts <= 9.2e-5; D1 quotients 2.4e-4 / 9.8e-4 (l = 1); output `verify_137_offdefault.out` |
| `python proposals/137-b-ncone-dirac/make_137_r1.py` | guards CLEAN, 16x CTRL-FIRED, PRE `2ec9de7d...` 917766 B, INS `9dddff46...` 4747 B CRLF=23, POST `886039aa...` 922513 B |

**Output hashes.** `verify_137.out` sha1 `d61c1f2fe872c7709abab01be98f33c43a9fb76d` (default, ALL PASS, rc 0). `verify_137_offdefault.out` sha1 `35121e53adb3303a41ff6ff4ad13dccbc1120dd3` (ALL PASS, rc 0).

**Teeth that must fail and do** (all reported PASS = mutation rejected):

| Tooth | Mutation | Result |
|---|---|---|
| T1 | `2 i sigma_3` | breaks the exact identity |
| T2 | half-integer `l` | `C(1) = -1/24`, not normalised |
| T3 | vector coupling scale `kappa = 1` | misses by 0.062 |
| T4 | unshifted orders `\|l\|/n` | miss by 0.082 |
| T5 | Friedrichs at `l = 0` for `n > 1` | rejected |
| T6 | scalar first-order form as exact | fails B10 |

Also:
- B8: a Friedrichs `l = 0` gives a different, non-analytic continuation.
- C3 is the `n = 1` positive control.

**Pin table:**

| Item | sha1 | bytes |
|---|---|---|
| appH PRE (live, re-pinned before generation) | 2ec9de7d8bfc50958bd0c263f109155c411f77a8 | 917766 |
| payload insert-r1.tex (23 CRLF, ASCII, no BOM, ends CRLF CRLF) | 9dddff46c7a41610cafeb50d9a26653557850c00 | 4747 |
| appH POST (= PRE + payload; removal restores PRE) | 886039aabafa03449a930602f09f3a01e306c98d | 922513 |
| bib PRE = POST (unchanged) | 144d0d9b36aa1737a0dd84af5510c4c3ce602294 | - |

- Anchor PRE L567 -> POST L590; payload at POST L567-589.
- Triple-blank count is 5 in both PRE and POST.

**Compile cert** (session scratchpad `c137a`, out of repo):
- pdflatex / bibtex / pdflatex / pdflatex, all rc 0; 458 pp.
- 0 undefined, 0 multiply defined, 0 bibtex warnings.
- The only Overfull box is the 1.215pt baseline box at lines 3565-3566 (136 cert 3542-3543 + 23).
- PDF probes: the new title, "this gluing is not a choice", "the tip supplies", "now with no gluing prescription", "a fit-window systematic that falls below" and "which carries no information on" each appear once. The closer count goes 3 -> 4 in appH. The anchor title appears once.

## Decisions Taken

- **Edge (b) B.ncone-dirac-nD over (a) B.ncone-trrho-replica.** (a) was preferred if a plausible positive derivation-grade outcome was visible, and I see none.
  - Bisognano-Wichmann-type reasoning for the Gaussian fluctuation sector on the fixed constant-Theta background yields the pulled-back cover. L286 records this.
  - The Z_n-subalgebra test (Z1, Z2) shows the 136 replica is not a Z_n cover of the `n = 1` algebra in the generator sense.
  - Both point to a negative for (a) on a fixed background. A positive route needs a dynamical replica and a defined wedge subsystem of the matrix state, which nothing in the manuscript supplies.
  - (b) yields positive derivation-grade content within the class: the gluing and the extension are supplied by the algebra, and an exact closed form is obtained. It also closes review-136 avenue 3 with a reproducible bounded result.
  - The two edges share no derivation, so they are not bundled. The (a) observations are recorded here as a lead only.
- **Numerical bound.** C1/C2 report `2e-3` instead of 136's `1.5e-3`. The excess is a fit-window systematic shown by C5. The v0 failing run is kept byte-exact for audit.
- **No interpretive claim** (e.g. conformal covariance) is put in the payload. Only computed identities are stated.
- **No second splice.** No live sentence goes stale.

## Milestone assessment

Routine. A conditional sub-lemma plus a bounded negative. No critical-path step is derived, and this is not a breakthrough.

## Status-label recommendation

- Current critical-path set (ch17 L640-670 and the ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B, unchanged ("Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.").
- No change recommended.

## Author decision needed

None.

## Remaining open step

The original B target needs four things:
1. `delta S_D = 0` at fixed volume for the tensor block from the microscopic action.
2. The identification of Tr rho_D^n of the matrix state with a specified replica.
3. A term `-4 kappa_X` (`-(4 - n_D)` relative to the fixed-state replica with Dirac fields), or a content mechanism, so that `G_A = G_T`.
4. The map `g^(0) -> g`.

In this class the Dirac sector cannot supply item 3.

**Open relaxations, ranked derivation-first:**
1. **B.ncone-cellscale-tip (rank 11).** Proper times comparable with the tip cell (`LUV ~ Theta^{-1/2}`), where the sector constants are not separable. This is the only remaining in-replica regime not treated, and the Dirac sector now enters through the same chains, so the bookkeeping transfers directly.
2. **B.ncone-trrho-replica (rank 10, gating).** Needs a dynamical replica, i.e. a Lewkowycz-Maldacena-type matrix saddle in which Theta adjusts with `n`, together with a matrix-algebra wedge subsystem. The fixed-background route is disfavoured by the Z_n note. What transfers: the Dirac sector is replica-insensitive (`2 R_f` equals the fixed-state value for all `n`), so only the bosonic count `-(N_s+2)/4` depends on which replica is identified.
3. **B.ncone-rho2X-coupling (rank 13).** A first-order coupling outside the block class (non-diagonal `[x1,x2]`). In the block class, both the spin and the doublet couplings enter only at `O((n-1)^2)`.
4. **B.ncone-edge-measure (rank 17).** Fermion and symplectic edge modes and the matrix-integral measure as non-commutator tip terms.
5. **Yukawa couplings to the `N_s` transverse matrices on backgrounds where they do not vanish.** Same-class widening, recorded at the bottom.

## Special instructions for the gatekeeper

- **Scope.** Do not let the text or any summary assert:
  - that Tr rho_D^n is the algebra replica;
  - that `(6,2)` derives G or `G_A = G_T` non-trivially (both coefficients vanish);
  - that the integer content solutions are predictions;
  - that the Dirac result relaxes the need for `-4 kappa_X` beyond this class.
- **Re-check:**
  - the sign convention `kappa = -1/2` (upper) / `+1/2` (lower) on `l >= 0` (A3) and the index-set symmetry under `l -> -l`;
  - the `n < 3` restriction of the closed form;
  - B7: the signed `l = 0` replacement for `n > 1`;
  - B10 against the L308 sum `sum a_k^2`;
  - the `c_T` formula (L303) and `c_A - c_T = 4 - n_D` for the fixed-state replica.
- **Mutation suggestion.** Run off-default with `--nlist 0.7,1.4` and a larger `--window`.
- This is not a full-scan package: no definition, assumption, scope or status passage changes. Ordinal 63 is nonetheless a mandatory full scan per the orchestrator.
