# Proposal 190-a-rank4-hquad-class-in-transfer-form, round 1

## Result

The frontier question for edge `A.map.rank4-k0-hquad-class-in-transfer-form` (chain-4 head, rank 3,
state `untried`; review-189-r1 avenue 1, the most-promising remaining avenue, with avenue 2 recorded
on the same edge as the second named route) is settled within an exact hypothesis class by an
**evaluability confinement**. The headline is avenue 1; avenue 2 appears only as a corollary, never
as a bundled second claim.

**The comparison-selected class lies in the transfer form.** The modular comparison
`2π(−iK_0) = −lnΔ_M` (appH L1456) is an identity of operators. Its left-hand side, through the
prescription `K_0 = dΓ_F(K_0[h])` (appH L1434), is `dΓ_F` of the one-particle charge `K_0[h]`; for
it to be an operator the one-particle charge must be an operator. The recorded transfer identity
(appH L1437, re-derived item 187 at L1538–1542) supplies that charge **exactly** on the transfer form
`T = {A⊗1_{K_>}}`, with the unique witness and the forced value of item 189 (appH L1580–1582); the
multiplicity-only operators carry charge zero by the **separate** rule of the charge paragraph (appH
L1440); a genuinely mixed operator is supplied by neither (appH L1588). The comparison fixes the
charge to the transported charge `k⊗1_{K_>}`, which the multiplicity-only operators (charge zero)
carry only when it vanishes; for the nonvanishing charge of the modular comparison the multiplicity-only
case is excluded, and the comparison is an identity with both sides supplied only where the transfer
identity supplies the charge. Hence **the one-particle operator `h` of any `H_quad` for which the
comparison is the recorded identity lies in the transfer form `T`.**

**Refinement of appH L1590 — not a contradiction.** appH L1590 records that the comparison does not
*force* an operator into the transfer form: it fixes the value of the charge through the one-particle
identity and constrains the one-particle operator only **on the image of the isometry** (appH L1457),
so an operator agreeing with `2k+c·1` on the image can lie off `T` (exhibited by item 189's check T7).
That constraint statement is **true** and is re-verified here (check E3). The confinement derived here
is a statement about **evaluability**, a different aspect: the comparison, as an identity of operators
evaluated through the recorded prescription and transfer identity, has a left-hand side only on `T`.
Off `T` the image constraint can be met while the comparison is **not evaluable**; the two statements
are compatible, and this package refines rather than replaces appH L1590.

**Full transfer form on `T`.** On `T` the content of the lifting rule is the determined object of item
189, and the characterization of the charge paragraph (appH L1442–1443, item 185) gives `−iK_0[A] = k`
**exactly** when `A = 2k+c·1` in the polynomial class, with the factor `2` forced (appH L1461: `k` is
homogeneous of degree `1` for `ε` and the spread formula carries `½`). So the comparison selects the
**full transfer form**, its one-particle operator `A` being `2k+c·1`. (Domain scope: the faithfulness
reduction of item 188, appH L1552–1558, reads the comparison as the one-particle identity on the whole
one-particle space; item 189's L1587 phrases the agreement as "read on the image of the isometry". The
payload states the conclusion without settling this reading; see *Special instructions*.)

**Off-form selection not consumed (avenue 2, as a corollary).** Off `T` the comparison is not an
identity with both sides supplied, so the comparison chain never requires the lifting-rule content off
`T`; a selection of the one-particle charge beyond `T` would be a selection of a **new input**, not a
datum the comparison consumes. This upgrades the off-form silence bound (appH L1588–1589) to a
derivation *for the comparison chain* (check F4), but it is recorded as a corollary of the confinement,
never as a bundled second headline claim.

**Net.** The surviving datum (appH L1590) — *a determined object on `T` plus a selection off it* — is
refined: the comparison selects a determined object on `T` (the full transfer form `2k+c·1`), and off
`T` the comparison is not evaluable through the recorded structure, so the "selection beyond the
identity" is a selection of a new input, not a comparison datum. This is a **conditional positive
determination** with an exact scope, one hop from the Missing step; it is **not** a derivation of the
matrix theory's physical selection of `H_quad`, it does **not** close the Missing step (appH
L1594–1601), and it changes **no** status label in Problem A.

## Target and status

- **Frontier edge:** `A.map.rank4-k0-hquad-class-in-transfer-form` (chain-4 head, rank 3, state
  `untried`), `reports/graph/frontier.yaml` L911–932. Named routes (review-189-r1 Ranked open avenues
  item 1 verbatim, the most-promising remaining avenue; item 2 the second named route to the same
  consequence): avenue 1 — *show that the physical class of `H_quad` selected by the comparison has its
  one-particle operator in the transfer form (`A⊗1_{K_>}`); the determination then becomes the full
  content of the lifting rule for the comparison charge, collapsing the off-form selection gap.
  Requires deriving the class of `H_quad` (currently an input).*; avenue 2 — *derive an off-form
  selection rule from the modular comparison itself (rather than imposing one), i.e. prove the
  comparison chain never requires the lifting-rule content off `T`; this would upgrade the exact bound
  to a derivation.* `closable_now`: "yes as a derivation-first package"; "NOT closable as the Problem A
  identification".
- **Problem A ledger label** (appH L15–20): `Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- **Chapter 17 completion criterion** (`ch17-agenda.tex` L693–735): the label *Completed infrared
  derivation (matrix-derived)* applies only if every critical-path problem is DERIVED; Problem A is
  DERIVED only when Assumption `ass:dictionary` is derived, or the other chains are re-derived without
  invoking it. Problems A and E are not placed in the sequence (L671–676) and may be attacked at any
  point. The current critical-path set is A, B, C, D1, E, F, G-derived, N (H, I, J optional within
  their stated scopes).
- **Classification: PROGRAMME-CONDITIONAL.** The Missing step (appH L1594–1601) — an error-controlled
  identification of the algebraic inclusion generated by `K_0` (or of `[X̂,Φ]`) with the modular
  Hamiltonian `H_D` of `Definition~\ref{def:rhoD}` or with the mutual-information functional
  `U_ent[I(A:B)]` of `Definition~\ref{def:Uent}`, for the general (non-quadratic) matrix model before
  the composite metric is defined — is untouched by this package.

## Source reading

**digest + targeted reads.** The digest was not re-run this session; per the standing memory note the
`--check` is unreliable on this permanently-dirty tree, so every load-bearing pin was re-hashed
directly against the working tree (below). Read in full, at the stated ranges of
`chapters/appH-microscopic-proofs.tex`: L10–34 (Problem A ledger label), L1255–1322 (Euler-element
comparison requirement L1307–1312, the charge `k` at L1310, the one-particle identity L1308–1310, the
missing-data list L1314–1317), L1323–1394 (quadratic fluctuations; `h_fl` L1367; the isometries;
`S_2`-not-`H_quad` L1392), L1396–1451 (the charge `K_0`: prescription L1434, transfer identity L1437,
`K_0[c·1]=0` L1440, characterization L1442–1443, input list L1449), L1453–1472 (the item-185
specification of `H_quad`, `h=2k+c·1` L1459, factor-2 forced L1461, comparison L1456), L1474–1522 (the
two readings; content-not-forced L1500), L1523–1547 (factorwise calculus; transfer re-derived
L1538–1542; input re-recording L1543), L1548–1570 (the item-188 paragraph: lifting rule L1563–1566,
surviving datum L1566, scoped closer L1569), L1571–1593 (the item-189 paragraph: determined content on
`T` L1574–1582, comparison charge L1583–1587, off-form silence and its structural mechanism
L1588–1589, surviving-datum sentence L1590, scoped closer L1592), L1594–1601 (the Missing step),
L1603–1604 (Problem B heading). Also read: `ch17-agenda.tex` L370–444 (Problem A statement) and
L660–769 (gating and completion criterion); `reports/graph/frontier.yaml` L905–932 (the edge and its
POST-113 notes) and L4488–4501 (dispatch order); `reports/ledger.md` L4097–4197 (item-188 and item-189
entries, input bookkeeping and next avenues); `proposals/189-a-rank4-lifting-rule-content/`
(`review-r1.md` Ranked open avenues L59–64, `review-r2.md`, `proposal-r1.md`, `make189_r2.py`,
`payload_src_r2.tex`, `splice-r2.txt`, `s189_core.py`, `s189_transfer.py`);
`reports/sme-scout-20261210-1436.md` (routes R1–R4, honest bound, verification status);
`MILESTONE.md` (full); `scripts/payload_kit.py` (full). No file was unreadable. **No full scan is
claimed** (the next protocol 3(a) point is 118; 3(c) fires only if a definition/assumption/scope
passage changes — it does not here).

## Research and reasoning

**The object and the evaluability question.** Identify `h_fl = Y(H⊗K_>)` with `H⊗K_>` (appH L1367).
The comparison `2π(−iK_0) = −lnΔ_M` (appH L1456) is an identity of operators. Its left-hand side, by
the prescription (appH L1434), is `−iK_0 = −i·dΓ_F(K_0[h]) = dΓ_F(−iK_0[h])` (linearity of `dΓ_F`).
For the left-hand side to be an operator — for the comparison to be an identity with a well-defined
left-hand side — the one-particle charge `−iK_0[h]` must be an operator. The question this package
answers is: **on which one-particle operators `h` does the recorded structure supply `−iK_0[h]`?**

**The recorded supply covers exactly `T` and the multiplicity-only subclass.** The transfer identity
(appH L1437) is an identity for the operators `Y(A⊗1)Y*`; under `Y` such an operator acts as `A⊗1_K`,
does not touch the multiplicity factor, preserves `H⊗K_>` and restricts there to `A⊗1_{K_>}` (appH
L1573). So it supplies `−iK_0[h]` exactly on the transfer form `T = {A⊗1_{K_>}}`, with value
`−iK_0[A]⊗1_{K_>}` and unique witness `A[a,b]=h[a,i,b,i]` (item 189, appH L1580–1582). The
multiplicity-only operators `Y(1⊗v)Y*` carry `K_0=0` by the **separate** rule recorded in the charge
paragraph (appH L1440, L1588) — not a consequence of the transfer identity. A genuinely mixed operator
(neither `A⊗1` nor `1⊗B`) is supplied by **neither** (appH L1588: "a genuinely mixed operator has no
value supplied by either"); the structural reason is that the derivations `[X_k,·]` transport to
`X_k⊗1` (appH L1589), so the charge — built from `Θ̂^{-1}`, the coordinates and the commutators — acts
on the `H` factor alone and cannot see an operator that mixes the multiplicity factor. Verified on
finite-dimensional stand-ins across `dim H, dim K_> ∈ {2,3,4}` with injected counterexamples (script
`s190_eval.py`, checks E1–E2; the domain/witness facts are item 189's U3–U5, re-used not re-derived).

**The confinement.** The comparison fixes the charge to the transported charge `k⊗1_{K_>}` (item 189,
appH L1585–1587). The multiplicity-only operators carry charge zero, so they carry the comparison
charge only when it vanishes; for the nonvanishing charge of the modular comparison the multiplicity-only
case is **excluded**. Mixed operators are unsupplied, hence cannot satisfy the comparison as a recorded
identity. Transfer-form operators are supplied, and satisfy the comparison exactly when `−iK_0[A]=k`.
Therefore the one-particle operator `h` of any `H_quad` **for which the comparison is the recorded
identity** (both sides supplied by the recorded structure) lies in `T`. This is the headline. Verified
(`s190_eval.py` E4, with a vacuity guard requiring the sweep to meet evaluable operators, and a tooth
requiring an image-agreeing mixed operator to remain unsupplied).

**Why this refines, and does not contradict, appH L1590.** appH L1590 is a statement about the
comparison's **constraint**: the equation `h=2k+c·1` on the isometry image (appH L1457) plus the charge
value does not force `h∈T`; an operator agreeing with `2k+c·1` on the image can lie off `T`. This is
true, and is re-verified by explicit off-`T` perturbation `h=(2k+c)⊗1 + 1⊗Q` with `Qe_0=0`, `Q≠0`
(`s190_eval.py` E3; item 189's T7). The confinement derived here is a statement about
**evaluability**: the comparison, as an identity of operators evaluated through the recorded
prescription and transfer identity, has a left-hand side only on `T`. The two are compatible because
they constrain different things — the image perturbation satisfies the constraint but is not evaluable
(no supplied charge). The payload states this distinction explicitly so that the integrated text cannot
be read as reversing appH L1590.

**The full transfer form on `T` (a strengthening, conditionally scoped).** Given `h∈T`, write
`h=A⊗1_{K_>}`. The comparison fixes `−iK_0[A]=k` (the charge value; on the whole one-particle space by
the faithfulness reduction of item 188, appH L1552–1558). The characterization of the charge paragraph
(appH L1442–1443, item 185) says `−iK_0[A]=k` holds **exactly** when `A=2k+c·1` with `c` real, in the
polynomial class; the factor `2` is forced (appH L1461). Hence `A=2k+c·1` and `h=(2k+c·1)⊗1_{K_>}`, the
**full transfer form**. This strengthens the item-185 specification, which constrained `h` only **on
the image** of the isometry, to the full transfer form on the one-particle space — but the strengthening
is (i) conditional on `h∈T` (supplied by the confinement) and (ii) scoped to the polynomial class and
to the recorded prescription + transfer identity. Verified on finite models with the model charge
`charge(A)=(1/2)·(A−(tr A/dH)1)` carrying the spread-formula factor `½`, so `charge(2k)=k` and the
solution set of `charge(A)=k` is exactly the affine line `{2k+c·1}` (`s190_force.py` F1–F3, with teeth
rejecting factor-1 and off-line solutions).

**The comparison chain never consumes off-`T` content (avenue 2, corollary).** Every evaluation of
`K_0` in the comparison chain occurs at an argument in `T` (the one-particle operator `h`, via the
transfer identity) or at an operator on `H` (the symbol `A`, via the charge paragraph); the chain never
evaluates the lifting rule at a general operator on `h_fl` off `T`. Hence the comparison chain never
requires the lifting-rule content off `T` (`s190_force.py` F4). This is avenue 2's consequence, recorded
as a corollary of the confinement.

**Honest scope — what is NOT derived.** The confinement is a statement about the comparison **as the
recorded identity** (evaluated through the recorded prescription and transfer identity). It does **not**
derive the matrix theory's physical selection of `H_quad`: if the matrix theory were to select a one-particle
operator off `T`, the comparison as the recorded identity would not apply to it, and a **new** evaluation
of `K_0[h]` (a new input) would be required. The payload's closer records "derive the physical selection
of the matrix theory" as not done. The nonvanishing of the comparison charge is scoped ("for the
nonvanishing charge of the modular comparison"); the modular comparison is nontrivial, but the payload
does not separately re-derive `k≠0`.

**Comparison with the original target.** The frontier asks to derive that the physical class of
`H_quad` selected by the comparison lies in `T` (avenue 1), or to derive an off-form selection rule from
the comparison (avenue 2). This package: (i) derives avenue 1's conclusion — the comparison-selected
class lies in `T`, and on `T` the determination becomes the full content of the lifting rule for the
comparison charge; (ii) records avenue 2's consequence (the comparison chain never requires off-`T`
content) as a corollary, not a bundled headline; and (iii) proves the honest bound — the matrix theory's
physical selection is not derived, and off `T` a new input would be required. The scout routes were
weighed (below): **no published theorem directly answers whether an intertwining identity confines the
operator to a subclass**, and the reduction here is tensor-product linear algebra plus the recorded
supply structure, fully derived and verified inside the package. **No new citation is introduced**;
nothing is imported from the literature without derivation.

**Input bookkeeping (appH L1449, re-recorded appH L1543, L1592).** Order weight `o` — still an input.
Normalization `−iK_0` — still an input. One-particle reading of the trace (the lifting rule) — form
forced (item 188), content determined on `T` (item 189), and now the **comparison-selected class is
derived to lie in `T`** (this package), so the lifting rule's content is fully determined **for the
comparison charge**; as a general input it remains a selection off `T`; narrowed, not removed. Commutator
matrix of the derivations — derived (item 187, appH L1487). Class of `H_quad` — **narrowed, not
removed**: the comparison-selected class is derived to lie in `T` with the one-particle operator forced
to `2k+c·1` (this package); the class remains a labelled input for the matrix theory's physical
selection of a member (`A.map.rank4-fluct-weight-selects-j`) and beyond the comparison's evaluability.
Vacuum and `ass:dictionary` — still un-derived. **No input is removed.**

## Claim classification

| # | Statement | Class |
|---|-----------|-------|
| 1 | Prescription `K_0=dΓ_F(K_0[h])`; transfer identity `K_0[Y(A⊗1)Y*]=Y(K_0[A]⊗1)Y*` for every reversal-symmetric order | established (appH L1434, L1437; item-187 derivation L1538–1542) |
| 2 | Transfer identity supplies the one-particle charge exactly on `T`, witness unique, value forced | established *as recorded* (appH L1573–1582, item 189) |
| 3 | `K_0[c·1]=0` in every order; multiplicity-only `K_0=0` is a **separate** rule | established (appH L1440, L1567, L1588) |
| 4 | A genuinely mixed operator is supplied by neither rule | established *as recorded* (appH L1588–1589) |
| 5 | `-iK_0[A]=k` exactly when `A=2k+c·1`, factor `2` forced | established (appH L1442–1443, L1457–1461; item 185) |
| 6 | The comparison fixes a nonzero charge (the transported charge `k⊗1_{K_>}`) | established *as recorded*, scoped to the nonvanishing comparison charge (appH L1585–1587) |
| 7 | **Evaluability confinement:** the one-particle operator `h` of any `H_quad` for which the comparison is the recorded identity lies in `T` | **conditional result** (derived here, given #1–#6; it is an evaluability statement, not a constraint statement) |
| 8 | appH L1590 (the constraint does not force `T`) remains true; the confinement refines it via evaluability | established scope (appH L1457, L1590) + **conditional result** (#7); the two are compatible |
| 9 | On `T` the comparison selects the full transfer form `A=2k+c·1` | **conditional result** (given #5, #7; domain scope per the faithfulness reading, appH L1552–1558) |
| 10 | The comparison chain never requires the lifting-rule content off `T` (avenue 2, corollary) | **conditional result** (given #7; check F4) |
| 11 | Finite-model verifications of #7, #9, #10 (supply classification, confinement, factor-2 characterization, chain audit) | established *as finite-matrix checks*; not proofs of the infinite-dimensional statement |
| 12 | The matrix theory's physical selection of `H_quad` | **not derived** (separate edge `A.map.rank4-fluct-weight-selects-j`) |
| 13 | Order weight `o`, normalization `−iK_0`, class of `H_quad` (for the physical selection), vacuum, `ass:dictionary` | input / unresolved (narrowed, not removed) |
| 14 | Missing step: error-controlled identification with `H_D`/`U_ent` for the general model | unresolved (untouched) |

## Proposed changes

**One insert-only paragraph; no existing text is removed or replaced.**

- **File:** `chapters/appH-microscopic-proofs.tex`
- **Passage anchor (unique two-line anchor; the heading alone `\paragraph{Missing step.}` occurs 9
  times, this two-line anchor occurs once — re-verified this session at PRE line 1594):**

  ```latex
  \paragraph{Missing step.}
  An error-controlled identification of the algebraic inclusion generated
  ```

- **Boundary:** the payload is spliced immediately before this anchor, i.e. between the item-189
  paragraph (which ends at PRE L1592, "...and close nothing in Problem~A.") and the Missing-step
  paragraph (PRE L1594), consuming the blank line at PRE L1593 and restoring it after the payload.
- **What is kept:** every other byte of the file. The item-189 surviving-datum sentence (L1590) and
  closer (L1592) are **not** stale and are **not** replaced: L1590 records what item 189 established
  (the constraint structure), and the new paragraph refines it (evaluability confines the
  comparison-selected class to `T`). The integrator must not edit L1590 or L1592, nor the item-188
  scoped sentences L1566/L1569.
- **PRE pin (re-hashed this session):** sha1 `dedfafa15431f8f63c9b01912d898e59d8a4a84a`, 1,158,993 B
  (this is exactly the item-189 POST, `proposals/189-a-rank4-lifting-rule-content/splice-r2.txt`).
- **INS (CRLF-normalised payload):** sha1 `d9a80fc3d9995f07f101a7c0fe27a77c8a65c191`, 3,621 B, 11
  CRLF. **LF source on disk** (`payload_src_r1.tex`): sha1 `f8b3c42d634450592b817ac32d99a64202ff5993`,
  3,608 B, 10 lines. **POST:** sha1 `a003755ca56f31bee5e49fb0fc8678d1def67197`, 1,162,614 B
  (= PRE + 3,621 B). Anchor PRE line 1594 → POST line 1605; payload occupies POST lines 1594–1604.
- **New `\label`:** none. **New `\cite`:** none. **New `\ref`:** none added beyond the two existing
  labels reused in the closer (`def:rhoD`, `def:Uent`, both verified present — item-189 r2 record).
  **New macro:** none (the payload describes the transfer form in words and re-uses `\otimes1_{\mathfrak K_>}`;
  it deliberately mints no symbol for `T`).

The payload (`payload_src_r1.tex`, CRLF-normalised for insertion):

```latex
\paragraph{The comparison-selected class lies in the transfer form.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K\), the subspace \(\mathfrak K_>\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the charge \(K_0\) of the paragraph on the charge \(K_0\) at the operator bivector of the rank-\(4\) point, its prescription, its transfer identity and its multiplicity-only rule, the specification of \(H_{\mathrm{quad}}\), and the lifting rule, the transfer form and the surviving datum of the two preceding paragraphs.
The modular comparison \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) is an identity of operators, and its left-hand side, by the prescription, is \(\mathrm d\Gamma_{\mathrm F}\) of the one-particle charge \(K_0[\mathsf h]\), so for it to be an operator the one-particle charge must be an operator.
The recorded transfer identity supplies that charge exactly on the transfer form, with the unique witness and the forced value of the preceding paragraph, and the multiplicity-only operators carry charge zero by the rule of the charge paragraph, while a genuinely mixed operator is supplied by neither.
The comparison fixes the value of the charge, and the multiplicity-only operators, whose charge is zero, carry the comparison charge only when it vanishes; for the nonvanishing charge of the modular comparison the multiplicity-only case is excluded, and the comparison is an identity with both sides supplied only where the transfer identity supplies the charge, so the one-particle operator \(\mathsf h\) of any \(H_{\mathrm{quad}}\) for which the comparison is the recorded identity lies in the transfer form.
The constraint of the specification, \(\mathsf h=2k+c\,\mathbb 1\) on the image of the isometry, does not by itself force this, as the preceding paragraph records; the confinement comes from the evaluability of the charge, which the transfer identity supplies only on the transfer form.
On the transfer form the content of the lifting rule is the determined object of the preceding paragraph, and the characterization of the charge paragraph gives \(-\mathrm iK_0[A]=k\) exactly when \(A=2k+c\,\mathbb 1\) in the polynomial class, with the factor \(2\) as recorded, so the comparison selects the full transfer form, its one-particle operator \(A\) being \(2k+c\,\mathbb 1\).
Off the transfer form the comparison is not an identity with both sides supplied, so a selection of the one-particle charge beyond it would be a selection of a new input and not a datum the comparison consumes.
These are an exact determination of the domain on which the comparison is evaluable through the recorded prescription and transfer identity, an exclusion of the multiplicity-only case by the nonzero comparison charge, a characterization forcing the full transfer form on that domain, and exact finite-matrix computations of the recorded charge supply and its off-form gaps.
They do not derive the content of the one-particle operator off the transfer form, select \(\mathsf o\) or the vacuum, treat a regulated trace, interactions or symbols of higher degree, derive the prescription or the transfer identity themselves, derive the physical selection of the matrix theory, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Stale passages elsewhere:** none. The only interaction is the intended refinement of appH L1590,
which stays as written (scoped to item 189's constraint statement).

## Verification scripts

All scripts live in `proposals/190-a-rank4-hquad-class-in-transfer-form/`. Every test claim is swept
across its full parameter range and carries an injected counterexample that must be rejected (item-117
lesson). Symbolic/numeric output is a check, not a proof.

| Script | What it checks | Invariant output (last line) |
|--------|----------------|------------------------------|
| `s190_eval.py` | E1 recorded supply covers `T` and multiplicity-only, not mixed; E2 multiplicity-only charge 0 fails the nonzero comparison value; E3 honest bound — the image constraint does not force `T` (L1590 kept); E4 evaluability confinement (evaluable ⇒ `T`), with a vacuity guard and an image-agreeing-mixed-unsupplied tooth | `ALL CHECKS PASS  CONTROLS FIRED 8  DEAD 0` |
| `s190_force.py` | F1 the comparison fixes `charge(A)=k` on `T`; F2 the characterization forces `A=2k+c·1` (factor 2, off-line rejected); F3 full transfer form forced on the one-particle space; F4 chain audit — `K_0` evaluated only at `T` or at operators on `H` | `ALL CHECKS PASS  CONTROLS FIRED 8  DEAD 0` |
| `make190_r1.py` | generator: PRE pin, escape-survival + content pins + negative pins, kit guards + positive controls, canonical splice, byte accounting, output pin | `SELFTEST PASS` … `POST ... (PRE + 3621 B)` |

**Reproduction pack (exact re-run commands and expected invariant outputs).** Run from the repository
root.

1. `python scripts/payload_kit.py selftest`
   → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
2. `python proposals/190-a-rank4-hquad-class-in-transfer-form/s190_eval.py`
   → 8 `ok` lines (E1–E4 and their teeth) then `ALL CHECKS PASS  CONTROLS FIRED 8  DEAD 0`.
3. `python proposals/190-a-rank4-hquad-class-in-transfer-form/s190_force.py`
   → 8 `ok` lines (F1–F4 and their teeth) then `ALL CHECKS PASS  CONTROLS FIRED 8  DEAD 0`.
4. `python proposals/190-a-rank4-hquad-class-in-transfer-form/make190_r1.py`
   → `SELFTEST PASS (23 positive controls fired ...)`; `PRE sha1 dedfafa1... 1158993 B`;
   `payload guards: CLEAN`; every `CTRL-* FIRED` (22 kit controls) plus the custom controls
   (`escape-survival`, `closer-presence`, `anchor-uniqueness`, `blank-line-join`, `idempotence`),
   `0 DEAD`; `POST sha1 a003755c... 1162614 B (PRE + 3621 B)`; writes `appH-spliced-r1.tex` and
   `splice-r1.txt`.
5. Compile certificate (out-of-repo; `<scratch>` must be a directory **outside** the repository):
   `python scripts/payload_kit.py cert <scratch> chapters/appH-microscopic-proofs.tex=proposals/190-a-rank4-hquad-class-in-transfer-form/appH-spliced-r1.tex --probe "The comparison-selected class lies in the transfer form" --probe "close nothing in Problem"`
   → `CERT PASS`; saved output `cert190_r1-out.txt`: rc `[0,0,0,0]`, undefined citations 0,
   undefined references 0, multiply defined 0, bibtex Warning-- 0, **Overfull hbox total 0, >2pt 0**,
   **525 pages**, both probes found (1 and 42), throwaway-repo `git diff --check` rc 0 with the
   injected trailing-space control FIRED. The page count is unchanged from the item-189 POST (525 pp);
   the insertion fits within the existing pagination.

## Decisions Taken

1. **Headline: avenue 1 (the comparison-selected class lies in `T`), derived as an evaluability
   confinement; avenue 2 recorded only as a corollary.** The dispatch requires one headline; avenue 1 is
   the review's most-promising route and the direct successor of the consumed chain-4 head. Avenue 2's
   consequence (the comparison chain never requires off-`T` content) is a direct corollary of the
   confinement and is recorded as such (check F4), never as a bundled second claim. Rejected
   alternative: presenting avenue 2 as a co-headline (bundling, against the dispatch).
2. **Frame the result as evaluability, not constraint, to refine appH L1590 without contradicting it.**
   appH L1590 is a true constraint statement; the payload separates the two aspects explicitly and
   re-verifies the constraint bound (E3). Rejected alternative: a phrasing that could be read as
   reversing L1590 (would risk a trigger-3 "merged claim wrong" finding and misrepresent the record).
3. **No new symbol for the transfer form.** Consistent with item 189's Decision 2 (`\mathsf T`,
   `\mathcal T` collide); the class is described in words. Rejected: minting a symbol.
4. **The nonvanishing comparison charge is scoped, not re-derived.** The payload says "for the
   nonvanishing charge of the modular comparison"; `k≠0` is physically motivated (the comparison is
   nontrivial) but is not separately re-derived here. Rejected: asserting `k≠0` as established without
   a source (rule 7).
5. **The full-transfer-form conclusion is scoped to the polynomial class and the recorded inputs, and
   the faithfulness/image reading is left to the gatekeeper.** The payload states `A=2k+c·1` without
   settling the "all of `h_fl`" vs "image" reading. Rejected: overclaiming the domain scope.
6. **Not bundled:** the remaining inputs (order weight `o`, vacuum, dictionary assumption, regulated
   trace, higher-degree symbols — review-189-r1 avenue 5) and the matrix theory's physical selection
   (`A.map.rank4-fluct-weight-selects-j`). Both are excluded per the frontier `lead_for_researcher`.
7. **Insert-only before the Missing-step anchor** (185–189 precedent), with no change to any existing
   sentence; appH L1590/L1592 and L1566/L1569 are refined, not replaced.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires.

- **Trigger 1** (derives an important remaining step for a problem in the current completion
  criterion): the important remaining step for Problem A is the Missing step (appH L1594–1601), which
  is untouched. This package derives a sub-step — that the comparison-selected class lies in `T` —
  which is derivation-grade input the Missing-step chain consumes, but it is not the Missing step.
  Item 189, a comparable sub-step determination, was judged routine; this package is of the same
  character (in fact narrower: a confinement, not a full on-`T` determination).
- **Trigger 2** (new no-go): none — the result is positive (the class lies in `T`), not a no-go.
- **Trigger 3** (an already merged/accepted claim is wrong): none — the package refines appH L1590
  without contradicting it (evaluability vs constraint), and says so explicitly. *This is the one point
  a gatekeeper must re-derive: that the confinement does not reverse L1590.*
- **Trigger 4** (status/priority/completion change): none proposed.
- **Trigger 5** (structural change to the NAMCG core / scope change making a dependency optional):
  none.

The package advances the mission (it hands the Missing-step chain a fully determined comparison charge
on `T` and collapses the off-form selection gap for the comparison) but is not a milestone for Problem A.
Whether the orchestrator marks the edge consumed is the planner's call.

## Status-label recommendation

**None.** The current critical-path list derived from `ch17-agenda.tex` and the problem-ledger appendix
is A, B, C, D1, E, F, G-derived, N (H, I, J optional within their stated scopes). This package affects
no problem's status, priority or completion classification. Problem A stays
`OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL`.

## Author decision needed

**None.**

## Remaining open step

To close the original target — the Problem A identification, or consumption of the lifting rule by the
Missing step — the following remain:

1. **The Missing step** (appH L1594–1601), verbatim:

   > An error-controlled identification of the algebraic inclusion generated
   > by \(K_0\) (or of \([\hat X,\Phi]\)) with the modular Hamiltonian \(H_D\)
   > of a causal diamond, or with the mutual-information functional
   > \(U_{\mathrm{ent}}[I(A:B)]\), that holds for the general (non-quadratic)
   > matrix model before the composite metric is defined. Until that
   > identification is a lemma, Chapter~8 computes a heat kernel in a theory
   > whose relation to Chapter~3 is still Assumption~\ref{ass:dictionary}.

   Untouched by this package.
2. **The matrix theory's physical selection of `H_quad`.** The confinement places the
   comparison-selected class in `T`; which member the matrix theory selects (and whether the physical
   `H_quad` is comparison-selected at all) is the separate edge `A.map.rank4-fluct-weight-selects-j`.
3. **Assumption `ass:dictionary`** — un-derived; Problem A's completion criterion.
4. **The remaining inputs** (order weight `o`, vacuum, regulated trace, higher-degree symbols —
   review-189-r1 avenue 5), deliberately not bundled here.

## Scout routes weighed

The SME scout report (`reports/sme-scout-20261210-1436.md`) was read for the routes bearing on this
target. Verdicts (rule 6; verification levels per the scout's section (e), "not independently verified"
marks preserved):

- **R1 (TOP) quasi-free rigidity** (Conti–Morsella arXiv:2305.07606; Longo arXiv:2111.11266; abstracts
  read this session). *Verdict: does not directly enable.* The scout's honest bound: "Neither record
  determines `K_0[h]` from the transfer identity. They constrain algebra-level isomorphisms and
  innerness, not the derivation of a one-particle operator from an intertwining relation ... The
  reduction ... is the researcher's step and is not covered by these texts." The confinement here is
  that researcher's step, derived internally.
- **R2 Shale–Stinespring / Lill** (arXiv:2204.13407, 2208.03487; abstracts read). *Verdict: analogy
  only.* "No criterion for a derivation/charge lift, and nothing bearing on whether the transfer
  identity determines the one-particle part." NAMCG's lift is a charge lift, not a unitary symplectic
  lift.
- **R3 Guimaraes–Roditi–Sorella** (arXiv:2609.12676; abstract read). *Verdict: not directly relevant.*
  "It computes an entropy functional, not the charge `K_0`, and it does not connect to the transfer
  identity."
- **R4 free-field charge template** (Reed–Simon II; Bratteli–Robinson I — *not independently verified*,
  textbook). *Verdict: context/frame only.* "It is not a derivation."

No route supplies a published theorem that the comparison-selected class lies in `T` or that an
intertwining identity confines the operator to a subclass; the derivation is internal (tensor-product
linear algebra plus the recorded supply structure). The scout's own note that "NAMCG's transfer identity
does not by itself determine `K_0[h]`" is recorded as the scout's structural reading, not a published
result. **No new citation is introduced.**

## Special instructions for the gatekeeper

- **Scope limits — what must NOT be asserted:** that the matrix theory's physical selection of
  `H_quad` is derived; that `K_0` is defined on all of `End(h_fl)`; that the Missing step is consumable;
  that any status label changes; that the confinement reverses appH L1590 (it refines it — evaluability
  vs constraint); that the multiplicity-only `K_0=0` is a consequence of the transfer identity (it is a
  separate rule, appH L1440); that `k≠0` is separately derived here (it is scoped).
- **Re-derive / re-check:**
  1. the evaluability confinement (E4) and, critically, that it is an evaluability statement and does
     **not** contradict appH L1590 (re-derive the constraint bound E3 and the compatibility argument);
  2. the supply classification (E1) and the multiplicity-only exclusion (E2), including the scalar
     operator `c·1` (in `T`, supplied with value 0, since `K_0[c·1]=0`);
  3. the full-transfer-form forcing (F2) and the factor-2 model (`charge(2k)=k`, solution set
     `{2k+c·1}`); the domain scope of the faithfulness vs image reading (appH L1552–1558 vs L1587);
  4. the chain audit (F4) and that avenue 2 is a corollary, not a bundled headline;
  5. the certificate: 0 undefined refs/citations, 0 overfull >2pt, the 525-page count against the
     item-189 POST, and both probes.
- **Byte chain:** PRE `dedfafa1...`/1,158,993 B → INS `d9a80fc3...`/3,621 B → POST `a003755c...`/
  1,162,614 B; anchor PRE L1594 → POST L1605; payload POST L1594–1604; head (PRE L1–1593) and tail
  (PRE L1594–end) byte-identical between PRE and POST. Both payload forms recorded in `splice-r1.txt`
  (LF source `f8b3c42d...`/3,608 B; CRLF INS `d9a80fc3...`/3,621 B).
- The payload is insert-only and adds no label, no cite, no new macro. If integration proceeds, the
  integrator must re-anchor against the current tree (another chain may have moved the Missing-step
  anchor) and must not edit appH L1590, L1592, L1566 or L1569.

## Deviations from the dispatch (reported explicitly)

- **None material.** The dispatch's deliverables are all produced: `proposal-r1.md`; the manuscript
  payload (`payload_src_r1.tex`, `make190_r1.py`, `splice-r1.txt`, `appH-spliced-r1.tex`,
  `cert190_r1-out.txt`); verification scripts `s190_eval.py` and `s190_force.py`. The kit selftest was
  run first (PASS). The headline is avenue 1 with avenue 2 as a corollary (not bundled). No closure is
  claimed; no status label is touched. The two payload forms and the anchor movement are recorded.
- **One scope note carried forward from analysis:** the dispatch's phrase "the physical class of
  `H_quad` selected by the comparison" is delivered as "the class of `H_quad` for which the comparison is
  the recorded identity," because the confinement is an evaluability statement scoped to the recorded
  structure; the matrix theory's physical selection is explicitly not derived (closer + Remaining open
  step). This is an honest narrowing, not a deviation in content.