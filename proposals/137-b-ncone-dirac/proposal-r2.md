# Proposal 137-b-ncone-dirac, round 2

## Revisions in round 2 (review-r1: ACCEPT WITH REQUIRED REVISIONS)

The mathematics is unchanged. Only F1-F4 change payload bytes, and F5 changes this proposal's text.

| Finding | Disposition |
|---|---|
| F1 BLOCKING, trailing space at the end of payload line 2 | Fixed. The line now ends `the transverse part is
`. The generator has a new guard, `trailing-ws` (regex `[ 	]
?
`), with an injected control (FIRED) and a self-test run before the payload (`x<sp>CRLF` and `x<tab>LF` fire, `xCRLF` silent). The build_check form `git diff --check` gives rc 0 (r1 control: rc 2, line 568). The r1 proposal's fenced copy already lacked the space; the defect was in the pinned bytes only. |
| F2 minor, wording of the 2e-3 bound | The exact review sentence is used: "...to \(2	imes10^{-3}\); the largest deviations, at \(n=1.5\), are a fit-window systematic that falls below \(2	imes10^{-4}\) on longer proper times." Supported by C1 (bound 2e-3), new C1b (argmax at n = 1.5) and C5 (x10 window < 2e-4 at n = 1.5). |
| F3 minor, tip-data wording | The exact review sentence is used, and the clause "and \(n=1\) gives the Laguerre values." is kept. Supported by new C4b (l = +-1 shifts < 1e-3 at the default window, and decreasing at the x3 window, at every sampled (n, l)). |
| F4 nit | Taken: "this gluing is not a choice in this replica." |
| F5 minor, Route (a) note | Rewritten in the Route (a) note, in Decisions Taken and in open relaxation 2. Z1/Z2 are no longer presented as evidence against route (a). |
| F6 nit, housekeeping | Done by the orchestrator. Nothing here. |

**r1 -> r2 payload byte diff** (difflib on insert-r1.tex vs insert-r2.tex, autojunk off; every opcode listed):

| op | r1 bytes | r2 bytes | finding |
|---|---|---|---|
| delete | `' '` (end of line 2) | `''` | F1 |
| insert | `''` | `' in this replica'` | F4 |
| insert | `''` | `'; the largest deviations'` | F2 |
| insert | `''` | `' at \(n=1.5\), are'` | F2 (the r1 comma after `10^{-3}\)` is reused by the matcher) |
| replace | `'y'` (of "They") | `' \(\ell=\pm1\) constants'` | F3 |
| delete | `'3	imes'` | `''` | F3 (`3	imes10^{-4}` -> `10^{-3}`) |
| replace | `'4'` | `'3'` | F3 |
| insert | `''` | `', and the change decreases at longer proper times'` | F3 |

Read as sentences, the edits are:
- F2: `10^{-3}\), a fit-window` becomes `10^{-3}\); the largest deviations, at \(n=1.5\), are a fit-window`.
- F3: `They change by less than \(3	imes10^{-4}\) when ... are changed, and \(n=1\)` becomes `The \(\ell=\pm1\) constants change by less than \(10^{-3}\) when ... are changed, and the change decreases at longer proper times, and \(n=1\)`.

Nothing else differs. Both files have 23 CRLF and the r1 bytes are kept.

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

**Route (a) note** (not in the payload; a lead for B.ncone-trrho-replica; corrected per review-r1 F5):
- At integer `n`, the Z_n-invariant subalgebra of the 136 replica is generated by `Y = X^n` and `N`. It also contains `Y h(N)` for every `h > 0`, so the weights on each residue class are free. They include the constant-Theta weights `mu_p^2 = 2(p+c)`.
- The generator \(X^n\) gives \(n'=1/n\); which \(\mathbb Z_n\)-invariant coordinate matrix the identification uses is open.
  - Z1/Z2 of `verify_137.py` record only the first half of that sentence: the Poisson bracket of `w = z^n` is proportional to `|w|^{1-1/n}`, and `mu_p^2 ~ p^{3/2}` for `Y = X^3`.
  - The Z1 label's words "not the n = 1 algebra" refer to that one generator. The script is not re-edited for this, so the recorded output stays byte-reproducible.
  - Z1/Z2 are not evidence against route (a).
- A Bisognano-Wichmann argument for the Gaussian fluctuation sector on the fixed constant-Theta background gives the pulled-back cover. L286 already records this: "Tr rho_D^n is built on the cover of the same background". This concerns a fixed background only.
- Which coordinate matrix of the invariant subalgebra, if any, identifies Tr rho_D^n of the matrix state is the open question that route (a) must answer.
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
| Z_n note: the generator X^n gives n' = 1/n; the subalgebra contains Y h(N) for every h > 0; which invariant coordinate matrix is used is open | established (Poisson limit) for the generator only; proposal-only; not evidence against route (a) |

## Proposed changes

**File** `chapters/appH-microscopic-proofs.tex`.

- **Splice.** One insertion, immediately before the line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`. The anchor occurs once in PRE (L567), preceded by `...PROGRAMME CONDITIONAL.\r\n\r\n`, which closes the 136 paragraph.
- **Operation.** `pre.replace(anchor, payload + anchor, 1)`. The payload ends CRLF CRLF, so the joins are `...CONDITIONAL.\r\n\r\n\paragraph{D` and `...CONDITIONAL.\r\n\r\n\paragraph{N`.
- **What stays.** Nothing is removed or replaced. All existing text is kept.

Payload: `proposals/137-b-ncone-dirac/insert-r2.tex` (generated from `payload_src_r2.tex`; the r1 files are kept):

```latex
\paragraph{Dirac fields on the replica built from the matrix algebra (conditional; not closure).}
Keep the setting of the preceding paragraph and add \(n_D\) Dirac fields with the operator \(\mathcal O_f\) of the paragraph on fermionic content, realised on the weighted shift as \(\mathcal O_f=(\gamma^a[x^a,\cdot\,])^2\) without the Yukawa couplings. Only the term in \([x^1,x^2]\) contributes a spin term, since \([x^3,x^4]\) is a constant and the two factors commute. With \(\gamma^1,\gamma^2\) Pauli matrices the transverse part is
\[
  \Box+\mathrm i\sigma_3[[x^1,x^2],\cdot\,]=\operatorname{diag}\bigl([X^\dagger,[X,\cdot\,]],[X,[X^\dagger,\cdot\,]]\bigr),
\]
and two of the four components carry each sign of \(\sigma_3\). On \(|m\rangle\langle m+\ell|\) a component carries the Jacobi matrix of \(\Box\) plus \(\kappa(\delta_m-\delta_{m+\ell})\), \(\kappa=\mp\tfrac12\), half the coupling of the connection doublet and zero for \(\ell=0\). These statements are exact for every choice of the \(\lambda_m\).

\emph{Indices and gluing.} In the Poisson limit the coupling adds \(2\kappa\ell(n-1)\) to \(n^2\nu^2\). For \(\kappa=\pm\tfrac12\) the indices are therefore the perfect squares \(n\nu=\lvert\ell\pm\tfrac{n-1}2\rvert\), \(\ell\in\mathbb Z\); for the vector, \(\lvert\kappa\rvert=1\), they are not. With \(j=\ell\mp\tfrac12\in\mathbb Z+\tfrac12\) they are the orders \(\lvert j/n\pm\tfrac12\rvert\) of the Cartesian components of a Dirac field on the cone of angle \(2\pi n\) with the antiperiodic polar frame, of monodromy \(-e^{2\pi\mathrm in\sigma}\) (paragraph on fermion replica gluing). Since \(\Psi\) is a matrix, \(\ell\) is an integer and this gluing is not a choice in this replica. Half-integer \(\ell\) would give the twist of the graded trace, which is not normalised at \(n=1\). The \(\ell=0\) chain is that of the scalar, so zero flux selects the signed order \((1-n)/(2n)\), which for \(n>1\) is the less singular extension of that paragraph. Take Friedrichs values in the sectors \(\ell\neq0\) and the sum over \(\ell\) as for the commutative cone. Then for \(0<n<3\) the relative transverse heat-trace constant of one component is
\[
  R_f(n)=\frac1{12}\Bigl(\frac1n-n\Bigr)+\frac{n^2-1}{8n},
\]
which is analytic in \(n\). Moreover \(2R_f(n)=(n^2-1)/(12n)\) is the value of a two-component block of the fixed-state replica with antiperiodic gluing and the less singular extension, for every such \(n\).

The chains were diagonalised with \(3\times10^4\) and \(6\times10^4\) sites at proper times large compared with the tip cell. For \(0.8\le n\le1.5\) and \(\lvert\ell\rvert\le2\) the constants agree with \(\tfrac14-\nu/2\) (\(\ell\neq0\), also where \(\nu<1\)) and with \(\tfrac14+(n-1)/(4n)\) (\(\ell=0\)) to \(2\times10^{-3}\); the largest deviations, at \(n=1.5\), are a fit-window systematic that falls below \(2\times10^{-4}\) on longer proper times. The \(\ell=\pm1\) constants change by less than \(10^{-3}\) when \(c\) or the first six \(\lambda_m\) are changed, and the change decreases at longer proper times, and \(n=1\) gives the Laguerre values.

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

- **`verify_137.py`** (r2, sha1 `7abf185fdc8de75bae748e95db079f549291820c`). Sections:
  - A: exact finite identities, A1-A7
  - B: symbolic, B0-B18
  - C: sector numerics, C1, C1b, C2-C5, C4b
  - D: first-order cancellation, D1
  - Z: route-(a) note, Z1-Z2
  - T: teeth, T1-T6
- **Supersession chain** (pinned-file rule; every earlier version kept byte-exact):

  | File | sha1 | Content |
  |---|---|---|
  | `verify_137_v0.py` / `.out` | `1cafa010b6b623ce9ee499281fcba3bd42a4b930` / `c6123b8739152704dfb0e11c01cfd1898bd4f0a6` | r1 first version; 2 FAIL at TOL 1.5e-3 |
  | `verify_137_r1.py` / `verify_137_r1.out` | `71b7c6522de8c55174b7d52ce50dcd8e9a239687` / `d61c1f2fe872c7709abab01be98f33c43a9fb76d` | the r1 script and its default output (ALL PASS) |
  | `verify_137_r2a.py` / `verify_137_r2a.out` | `fabaeff7a17b3c5c0b47d2eb4b473d880e2a1a97` / `588a053bc27e160379a5563e06a8cf9043135a22` | r1 plus C1b and C4b; **1 FAIL** (C4b) |
  | `verify_137.py` / `verify_137.out` | `7abf185fdc8de75bae748e95db079f549291820c` / see Output hashes | r2a plus the 2K re-test inside C4b |

- **Why the C4b failure in r2a was a finite-chain effect.** Only one of 16 (n, l) cases failed to decrease: n = 0.8, l = +1, where the max went from 7.5e-5 to 1.1e-4 at the x3 window. The (c = 3) shift was then re-computed outside the script (session scratchpad `c4bK.py`, not part of the pack):

  | K | Db, window x1 | Db, window x3 | Db, window x10 |
  |---|---|---|---|
  | 15000 | -8.6e-5 | -5.8e-4 | +6.5e-4 |
  | 30000 | -7.5e-5 | -1.1e-4 | -9.8e-5 |
  | 60000 | -7.3e-5 | -1.8e-5 | -1.4e-4 |

  The default-window value is K-stable. The x3 value converges downwards as the chain grows, and the x10 window is not resolved at these K for n = 0.8 (as review-r1 F2 notes). C4b therefore re-tests any non-decreasing case with all three perturbations on a 2K chain. This is recorded in the output, and the payload's "3x10^4 and 6x10^4 sites" covers it. The decrease is not asserted at the x10 window.
- **What each reworded claim rests on:**
  - F2: C1 (all sectors within 2e-3), C1b (largest deviation 1.7e-3 at n = 1.5, all others <= 8.8e-4) and C5 (x10 window < 2e-4 at n = 1.5).
  - F3: C4 and C4b (l = +-1, c in {0.5, 3} plus the random first-six conductances; max 2.2e-4 < 1e-3; decreasing at x3).
  - Off-default (r1, K = 60000): tip shifts <= 9.2e-5 and C5 1.3e-3 / 2.3e-4 / 3.0e-5. The script changes since r1 add checks only, and the numerics of the r1 checks are unchanged.
- **`make_137_r2.py`** (r1 generator `make_137_r1.py` kept). 17 hygiene guards: the r1 16 plus `trailing-ws`, regex `[ \t]\r?\n`. Each has an injected positive control (all FIRED), and a trailing-ws self-test runs before the payload. Canonical splice plus independent slice recomputation. Output in `make_137_r2.out`.
- **`cert-137-r2.txt`.** The out-of-repo compile cert on the r2 bytes, plus the `git diff --check` emulation. The r1 cert `cert-137-r1.txt` is kept.

**Reproduction pack** (from the repo root):

| Command | Expected invariant output |
|---|---|
| `python proposals/137-b-ncone-dirac/verify_137.py` (default K = 30000, about 12 min) | `ALL PASS`, rc 0; B6/B7 closed form; B11 `-1/12`; B17 gap `(14 - N_s - 4 n_D)/4`; solutions `[(2, 3), (6, 2), (10, 1), (14, 0)]`; C1b max 1.7e-3 at n = 1.5; C5 windows `1.7e-3 / 3.1e-4 / 4.1e-5`; C4b max 2.2e-4 with every x3 max smaller (n = 0.8, l = +1 on K = 60000); output `verify_137.out` |
| r1 off-default: `python proposals/137-b-ncone-dirac/verify_137_r1.py --K 60000 --seed 1 --tipc 0.3,2 --nlist 0.85,0.95,1.0,1.05,1.3,1.5 --window 12,240 --dwindow 120,3600` (about 50 min; not re-run in r2) | `ALL PASS`, rc 0; output `verify_137_offdefault.out` (sha1 `35121e53adb3303a41ff6ff4ad13dccbc1120dd3`) |
| `python proposals/137-b-ncone-dirac/make_137_r2.py` | SELFTEST line; guards CLEAN; 17x CTRL-FIRED; PRE `2ec9de7d...` 917766 B; INS `0ca45da0...` 4869 B CRLF=23; POST `2fcc0e50...` 922635 B |

**Output hashes.** `verify_137.out` (r2 default) sha1 `bb3219deff45729d5e239295a10a4cb4db8b9075`.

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

**Pin table (r2; r1 values kept for the record):**

| Item | r2 sha1 | r2 bytes | r1 sha1 / bytes |
|---|---|---|---|
| appH PRE (live, re-pinned before r2 generation) | 2ec9de7d8bfc50958bd0c263f109155c411f77a8 | 917766 | same |
| payload_src | fd648f67080665ef982e26b54aaf6106212df279 | 4845 | c1dae154ad95b4d5abfb9a5f21ed57df6ea28abb / 4723 |
| payload insert (23 CRLF, ASCII, no BOM, no trailing whitespace, ends CRLF CRLF) | 0ca45da098c21916d5351db2984769af26c28410 | 4869 | 9dddff46c7a41610cafeb50d9a26653557850c00 / 4747 |
| appH POST (= PRE + payload; removal restores PRE) | 2fcc0e50d4847178702b05d6a21c4bfc21089a9b | 922635 | 886039aabafa03449a930602f09f3a01e306c98d / 922513 |
| generator | make_137_r2.py 13185c450861a2375b7085ad7e3fae0d09043485 | - | make_137_r1.py 773cc3e692590b4d0ab82e8a6bcc73c8cb47fb11 |
| compile cert | cert-137-r2.txt 79af42311c5fb18963830dffd8817b8737dccab9 | - | cert-137-r1.txt a3df3d7301cce180d8b28541dcec82b393261a0b |
| bib PRE = POST (unchanged) | 144d0d9b36aa1737a0dd84af5510c4c3ce602294 | - | same |

Splice checks:
- Anchor PRE L567 -> POST L590; payload at POST L567-589. Triple-blank count is 5 in both PRE and POST.
- POST equals the canonical `replace(anchor, payload + anchor, 1)` and the independent slice `pre[:i] + ins + pre[i:]`. Both blank-line joins are CRLF CRLF.
- The r2 INS and POST are 122 B longer than r1 (F2/F3/F4 add 123 B, F1 removes 1 B).

**Whitespace.**
- In-repo `git diff --no-index --check` PRE -> POST-r2 (repo config `core.autocrlf=input`) prints no whitespace line. Its rc is 1, the `--no-index` "files differ" bit only. For r1 the same command gives rc 3 (differ + whitespace, line 568).
- To get the exact rc-0 form that build_check runs (`git diff --check` against a committed PRE), an out-of-repo throwaway repo was used (scratchpad `dc137`, `core.autocrlf=input`). With PRE committed and POST-r2 written over it: **rc 0, 0 lines**. Control, POST-r1: rc 2, `appH.tex:568: trailing whitespace.`
- With `core.autocrlf=false` every CRLF line is flagged for both r1 and r2. That configuration is not the repo's.

**Compile cert** (session scratchpad `c137b`, out of repo, r2 bytes):
- pdflatex / bibtex / pdflatex / pdflatex, all rc 0; 458 pp.
- 0 undefined, 0 multiply defined, 0 bibtex warnings.
- The only Overfull box is the 1.215pt baseline box at lines 3565-3566, outside the payload.
- PDF probes, each appearing once:
  - "this gluing is not a choice in this replica" (F4)
  - "the largest deviations, at n = 1.5, are a fit-window systematic" (F2)
  - "constants change by less than" and "and the change decreases at longer proper times, and" (F3)
  - "gives the Laguerre values" (kept clause)
  - the title, "the tip supplies", "now with no gluing prescription", "which carries no information on"
- The removed r1 wording "They change by less than" appears 0 times. The closer goes 3 -> 4 and the anchor title appears once.

## Decisions Taken

- **Edge (b) B.ncone-dirac-nD over (a) B.ncone-trrho-replica.** (a) was preferred if a plausible positive derivation-grade outcome was visible, and I see none.
  - Bisognano-Wichmann-type reasoning for the Gaussian fluctuation sector on the fixed constant-Theta background yields the pulled-back cover. L286 records this.
  - The Z_n note: the generator \(X^n\) gives \(n'=1/n\); which \(\mathbb Z_n\)-invariant coordinate matrix the identification uses is open. The subalgebra contains `Y h(N)` for every `h > 0`, so Z1/Z2 are not evidence against (a). (Corrected per review-r1 F5; r1 overstated this.)
  - So no derivation route for (a) was visible at dispatch. Choosing the invariant coordinate matrix, or a dynamical replica, is the open step, and nothing in the manuscript supplies it yet.
  - (b) yields positive derivation-grade content within the class: the gluing and the extension are supplied by the algebra, and an exact closed form is obtained. It also closes review-136 avenue 3 with a reproducible bounded result.
  - The two edges share no derivation, so they are not bundled. The (a) observations are recorded here as a lead only.
- **Numerical bound.** C1/C2 report `2e-3` instead of 136's `1.5e-3`. The excess is a fit-window systematic shown by C5, and it sits at n = 1.5 (C1b). The v0 failing run is kept byte-exact for audit.
- **C4b finite-chain re-test (r2).** The F3 "decreases at longer proper times" was first tested at K = 30000 and failed at one point (n = 0.8, l = +1). The K-scan shows a finite-chain artefact. I chose a 2K re-test of exactly the non-decreasing cases, rather than weakening the sentence or raising K globally (which would add about 40 min). The failing r2a run is kept byte-exact.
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
2. **B.ncone-trrho-replica (rank 10, gating).** Needs a dynamical replica, i.e. a Lewkowycz-Maldacena-type matrix saddle in which Theta adjusts with `n`, together with a matrix-algebra wedge subsystem. The Z_n note leaves open which Z_n-invariant coordinate matrix the identification uses; the subalgebra contains `Y h(N)` for every `h > 0`, including constant-Theta weights (review-r1 open avenue 1). What transfers: the Dirac sector is replica-insensitive (`2 R_f` equals the fixed-state value for all `n`), so only the bosonic count `-(N_s+2)/4` depends on which replica is identified.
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
- **Round 2 items to re-check:**
  - The r1 -> r2 byte diff is F1-F4 only (difflib table above).
  - The trailing-ws self-test and its control.
  - The `git diff --check` emulation (rc 0 for r2, rc 2 for the r1 control).
  - That the C4b 2K re-test fires only where the x3 max does not decrease. In the recorded output that is n = 0.8, l = +1; see the indented line under it.
  - The mathematics is unchanged from r1.
