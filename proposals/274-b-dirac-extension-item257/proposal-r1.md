# Proposal 274-b-dirac-extension-item257, round 1

## Result

This extends the item-257 bounded-region locality statement, "the L_UV^2 term of S_D is the flat-cone coefficient times A_G(∂D)", to the Dirac sectors of the fixed-state replica. Those sectors carry the antiperiodic gluing and the less singular extension. The result is a derivation within the class. It is PROGRAMME CONDITIONAL and does not close anything.

What is established:

1. **Gluing and weight (exact).** At integer n the Cartesian monodromy −e^{2πinσ} equals (−1)^{n+1}·Id, which is central. So the antiperiodic gluing is the item-257 cyclic gluing with one sign on one crossing of D. It needs no frame along ∂D, exists for every closed ∂D and every background, and commutes with γ^a, the fibre connection and the endomorphism. Diagonalising the cyclic shift gives twisted single copies with a_k = k/n, |a_k| < 1/2, for every D. Conjugation by ρ^{-1/2} removes the −½∂lnρ part of the O_f connection, as in the scalar case, and keeps the singular asymptotics.
2. **Pairing lemma (exact).** For a reflected copy with kernel ±S⁻¹KS, where S⁻¹γ^aS = ±L_ab γ^b, the doubled Dirac principal symbol is continuous at a point of Π if and only if L = 1 − 2N̂N̂ᵀ there. Here N̂_a = Θ^{aν}N_ν/|N|_G is the frame-normal. The lifts are N̂·γ and γ5 N̂·γ; they give identical data because the coefficients of K have rank one.
   - On the radial block class this L is P_* (X_1 → −X_1).
   - For Π = {x² = 0}, N̂_2 = Θ^{22} = 0 for every Θ. So P (L = 1 − 2e_2e_2ᵀ) leaves an O(1) jump of the principal symbol on all of Π for every background: a rotation by π in span(e_2, N̂). This generalises the radial-block statement at L4990.
   - About the constant block, the constant pairing L_0 is an exact symmetry of the background for every reflection plane. At first order it leaves a jump by a rotation of angle 2ε|δN̂_⊥| in span(N̂_0, δN̂_⊥), with δN̂_⊥ tangent to Π.
3. **Frozen-model value (conditional on the item-257 local expansion, H_loc, applied to O_f).** Two further Dirac-specific hypotheses are made explicit:
   - (H_ext) the extension is taken at each y ∈ ∂D as the less singular extension of the frozen model of G(y), a dilation-invariant edge condition;
   - (H_pair) the pairing is L = 1 − 2N̂N̂ᵀ or the transition matrix.

   Under these, for every smooth bounded D and every regular background,

   Tr e^{−sO_f}|_n − n Tr e^{−sO_f}|_1 = (n²−1)/(6n) · A_G(∂D)/(4πs) + O(s^{−1/2}),

   so each Dirac field adds 2Λ_f² A_G/48π to S_D at order L_UV^2. That is the value +1/3 in units of L_UV² A_G/8π, and it contains the excess +1 over −2/3. Hence c_A = N_tot/6 + n_D on these backgrounds with constant limits, and c_A = 2 at (6,2). **This is exactly the input that the item-273 Adler–Zee paragraph flags as "not derived here" for n_D > 0.** It now holds under the same local-expansion hypothesis class as the bosonic sectors, plus H_ext and H_pair.
4. **Constant pairing at first order (conditional).** With L_0 about the constant block, two maps act on the frozen model with a jump J:
   - the rotation by π about ∂D takes the frozen model with jump J in span(N̂_0, v) to the model with J⁻¹ (v is the normal of ∂D in Π);
   - the reflection of a tangent direction t of ∂D does the same for J in span(N̂_0, t).

   Both lifts commute with the gluing and with γ^{uv}, so they preserve the extension. If the frozen s^{-1} coefficient is differentiable in the jump (H_J), the first-order jump of L_0 does not change it. The first-order item-273 setting therefore also holds with the constant pairing.
5. **Orbifold branch (established, without H_loc).** Take odd N and data invariant under an isometry g of order N that fixes ∂D, with spinor lift M = −e^{2πiσ/N} (so M^N = 1).
   - By the equivariant heat-trace theorem [Donnelly 1976], the leading term is tr M^k/(4 sin²(πk/N)) · A_G/(4πs). It depends only on M and the area element at the fixed surface. So the s^{-1} coefficient of the quotient equals the frozen value at n = 1/N, the excess included, for every such background, whatever its connection, endomorphism, weight and gradients.
   - The image sums equal (n²−1)/(12n) at n = 1/N for odd N ≤ 41 to 50 digits.
   - Independent lattice check (Z_4, a non-central lift with M⁴ = 1, nonconstant conformal factor, connection and endomorphism at the fixed point): the remainder is linear in s and scales like s/ℓ². A potential concentrated at the fixed point shifts the leading term (counterexample tooth).
6. **Bounded obstruction (domain).** Unlike the Friedrichs extension, the less singular extension's domain is **not** preserved by non-conformal linear maps of the normal plane. σ_1∂_x + σ_2∂_y annihilates (0, (x−iy)^{−a}). After x → λx the same operator gives a(1−λ)(λx−iy)^{−a−1}, which is not L² at the tip. Consequences:
   - the fixed-domain first-variation formula of items 259/260 (appH L3126) does not transfer to O_f along directions that change the shape of the normal planes of ∂D;
   - the Mazzeo–Vertman structure theorem used in item 261 (L3219) is for the Friedrichs extension.

   So the Dirac analogue of items 259–261, which would derive H_loc at first order instead of assuming it, needs a structure theorem for the covariant less-singular edge condition. This is ranked open avenue 1.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label changes.

## Target and status

- **Problem B.** The ledger appendix sec:status-B (appH L2200–2235) gives Status OPEN, Priority CRITICAL PATH, completion PROGRAMME CONDITIONAL. The Missing step at L2225 is unchanged. ch17 Problem B L121–137 and the completion criterion L700–735 were re-read: B is a lemma only when Assumption ass:EE is derived for a non-conformal tensor block without invoking ass:dictionary, and A gates the DERIVED label.
- **Target.** Frontier edge `B.dirac-extension-item257-bounded-region-local-expansion` (rank 8). src: review-273-r4 Scope "Ranked avenues 1"; proposal-273-r4 "Remaining open step 1"; ledger ## 266 pending item. The goal was to decide whether the L_UV^2 area coefficient of the fixed-state replica on the nonconstant backgrounds of the class is the flat-cone value for the Dirac sectors, the +n_D antiperiodic excess included.
- **Dependencies.** The target depends on the item-257 locality paragraph (L2806–2911, n_D = 0), the item-273 Adler–Zee paragraph (L3768–3856; the qualifier at "For n_D>0 this also takes the local expansion ... which is not derived here"), and the paragraphs on fermionic content (L4351), fermion replica gluing (L4356), Dirac fields on the matrix replica (L4616) and Dirac fields and the reflection of the slice (L4990).
- **Classification of the outcome.** PROGRAMME-CONDITIONAL. Items 2 and 6 are exact; item 5 is established (theorem plus checks); items 3 and 4 are conditional on H_loc + H_ext + H_pair (+ H_J).

No discrepancy between the ledger and ch17 was found for B.

## Source reading

Digest + targeted reads. `make_digest.py --check` reported DIGEST CURRENT, which is vacuous on this dirty tree, so the appH sha1 163a735e… was re-hashed live and matches the orchestrator's pin.

Read in full:
- appH: L2202–2235 (ledger), L2705–2730 and L2766–2774 (reflection planes), L2806–2911 (item 257), L3126–3284 (items 260–261), L3740–3856 (items 270/273), L4305–4370 (replica cone coefficient, fermionic content, fermion gluing, spin term), L4616–4637, L4787–4812 (locality on the cover), L4990–5003 (Dirac reflection);
- reports: ledger ## 257, ## 261, and the ## 266/## 273 excerpts;
- frontier lines 12–22;
- review-273-r4 Scope, and proposal-273-r4 "Remaining open step".

The scout report 20261222-1830 was grepped: it contains no Dirac or fermion lead. This is not a full scan; 3(c) is not triggered, because no definition, assumption, scope or status passage is changed.

## Research and reasoning

**Hypothesis audit of the item-257 argument for O_f.** The item-257 argument uses: (a) the replica as a pulled-back cover; (b) removal of the weight by conjugation; (c) data at dimension 0 consisting of G(y) alone, with the doubled metric continuous; (d) H_loc (Solodukhin structure plus the jump-locality assumption); (e) a flat-cone value at the frozen model; (f) constant limits. For Dirac:
- (a): the gluing is central at integer n. This is the gluing lemma; it needs no frame field along a curved ∂D.
- (b): ρ^{-1/2} is a scalar, so it commutes with everything.
- (c): this is where a Dirac field differs. Its dimension-0 datum includes the frame identification at Π, hence the pairing lemma. The frame-normal Householder reflection is forced and unique up to lift; it is the spin double of the metric double. Its y-dependence gives only a connection (dimension 1). Only for P is the dimension-0 datum discontinuous, for every background.
- (e): the extension is a dimension-0 choice that is invariant under dilations. Under H_ext the frozen model at y is the flat cone with the less singular extension, whose value is (n²−1)/(12n) per block (L4356; reproduced in B1–B5). Other data enter only at dimension ≥ 1, so the s^{-1} coefficient is frozen.

**Is H_ext automatic? No.** Script G gives an explicit singular function whose stretched image leaves D_max. So the covariant choice is a genuine hypothesis, and items 259–261 (fixed domain, Friedrichs/MV) do not discharge H_loc for O_f. This is the precise place where the Dirac case still needs an analytic input.

**Constant pairing at first order.** The parity argument is a frame-level and spinor-level identity, checked in E1/E2:
- R_π conjugation fixes a span(u,v) rotation and, combined with the exchange of sides, sends J → J⁻¹;
- the t-reflection conjugates a span(u,t) rotation to its inverse;
- both lifts commute with γ^{uv}.

Tooth E3: a span(v,t) rotation is acted on non-trivially by both maps. It is not of the first-order form, because δN̂_⊥ always pairs with N̂_0 (D6). The argument rests on differentiability in J (H_J).

**Orbifold branch.** The image sums (C1) reproduce the continuation of the cover formula at n = 1/N, and they would not with the scalar lift (C2). For even N the antiperiodic lift is not a Z_N action (C3). Donnelly's theorem gives the leading equivariant term from data at the fixed set. The lattice check (orbifold_lattice.py) tests exactly the claim used here: nonconstant smooth data at the fixed point do not change the leading term when the lift is non-central. A tip-concentrated potential (data that are not bounded at the fixed point) does shift it, at first order by −λ tr M/(4π): −0.0216 against −0.0239.

**Literature.**
- Donnelly, H., Math. Ann. 224 (1976) 161–170, doi:10.1007/BF01436198. citecheck VERIFIED (record existence and match). The paper itself was not read (paywalled). The use made of it is the standard statement of equivariant heat asymptotics: an expansion in integer powers of t localised at the fixed-point set, with leading coefficient tr(lift)/|det(1 − dg|_normal)| times (4πt)^{−dim F/2} ∫_F. This is **not independently verified from the paper**. It is supported by the lattice check, and the gatekeeper may substitute a direct parametrix computation of b_0 (a Gaussian integral; see the reproduction pack).
- MazzeoVertman2012 is cited only for what it is already cited for (Friedrichs) in L3219–3275.
- No other new citations.

**Comparison with the original target.** The goal was the L_UV^2 coefficient for Dirac on nonconstant backgrounds of the class. The answer is that it equals the flat-cone value, excess included, under the item-257 hypothesis class plus H_ext/H_pair: positive, conditional. It is derived without H_loc on the orbifold class at n = 1/N for odd N. The P-pairing and the fixed-domain route are bounded obstructions with stated classes.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Integer-n Dirac monodromy is central, (−1)^{n+1}; the gluing exists for every closed ∂D and every background; twists a_k = k/n | established (exact; A1–A3) |
| C2 | ρ^{-1/2} conjugation removes −½∂lnρ, commutes with the gluing and γ^a, keeps the singular asymptotics | established (exact, elementary) |
| C3 | Continuity at Π ⇔ L = 1 − 2N̂N̂ᵀ; lifts N̂·γ, γ5N̂·γ; lift-independent data; reduces to P_* on the radial block class | established (exact; D1–D3, D5, D7) |
| C4 | For Π = {x² = 0}, P leaves an O(1) jump (rotation by π in span(e_2, N̂)) on every background | established (exact; D4) |
| C5 | L_0 is an exact symmetry of the constant block for every reflection plane; its first-order jump is a rotation by 2ε\|δN̂_⊥\| in span(N̂_0, δN̂_⊥) | established (exact; D6) |
| C6 | Frozen-model value (n²−1)/(6n)·A_G/(4πs) per Dirac field; +1/3, excess +1; c_A = N_tot/6 + n_D; c_A(6,2) = 2 on nonconstant backgrounds | conditional (H_loc, H_ext, H_pair, constant limits) |
| C7 | The first-order jump of L_0 does not change the s^{-1} coefficient | conditional (H_loc for jump data, H_J) |
| C8 | Orbifold branch: s^{-1} coefficient of the quotient = frozen value at n = 1/N for Z_N-invariant smooth data, odd N | established (theorem import, record VERIFIED, content not read; numerically supported) |
| C9 | The less-singular domain is not invariant under non-conformal normal-plane linear maps; the items 259–261 route does not transfer | established (exact; G1–G3); bounded obstruction |
| C10 | The matrix state selects this replica, pairing and extension | unresolved (not claimed) |

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex` only.** Insert one new paragraph (payload_r1_crlf.tex, 9,929 B, 100 CRLF lines) immediately before the anchor, which occurs exactly once (asserted):

```
\paragraph{The interface-deformed cone operator (model classification; not closure).}
```

(PRE line 3857). The paragraph thus follows directly after the item-273 Adler–Zee paragraph. No existing sentence is replaced or removed.

The Adler–Zee qualifier "which is not derived here" stays accurate. The new paragraph states the conditions under which the expansion holds and does not claim a derivation of H_loc.

The full LaTeX is `proposals/274-b-dirac-extension-item257/payload_src_r1.tex` (LF source, sha1 f5e582c8…); the CRLF payload is payload_r1_crlf.tex, INS sha1 daa5a88d…. Its first line is:

```latex
\paragraph{The local expansion for bounded regions of the slice with the Dirac sectors (derivation within the class; bounded obstruction; not closure).}
```

Its last line is `Problem~B remains open and PROGRAMME CONDITIONAL.` (single closer).

**File: `bib/namcg.bib`.** Append (integrator):

```bibtex
@article{Donnelly1976fixed,
  author  = {Donnelly, Harold},
  title   = {Spectrum and the fixed point sets of isometries. {I}},
  journal = {Mathematische Annalen},
  volume  = {224},
  number  = {2},
  pages   = {161--170},
  year    = {1976},
  doi     = {10.1007/BF01436198}
}
```

`python scripts/citecheck.py proposals/274-b-dirac-extension-item257/bib_payload_r1.bib` → `Donnelly1976fixed VERIFIED doi ok`. An earlier DOI typo (…197) gave MISMATCH and was corrected.

Labels referenced: ass:dictionary, ass:emergent-op, ass:lorentzian, ass:EE, all of which exist (kit label guard; `label_index.py ass:emergent-op` → ch08 L288). No new labels. Cites: MazzeoVertman2012 (existing) and Donnelly1976fixed (new).

**Stale passages elsewhere.** None are required.
- The L2806–2911 scope sentence ("do not treat … Dirac fields") is still true of that paragraph.
- The L3768 qualifier is still literally true.
- The L4787 Pairing subparagraph ("with the reflection P it is so for the bosonic sectors only") is consistent and is generalised by C4.

## Verification scripts

- `verify_dirac_ext.py` (sha1 ea9a753c…): sections A–G, 30 checks with teeth (A2 non-integer n, B6 parity-dependent componentwise domain, C2 scalar lift, C3 even N, D7 L = Id, E3 non-vacuous maps, G2 stretch). Output in `verify_dirac_ext_out.txt`.
- `orbifold_lattice.py` (sha1 4d663ec5…): Z_4 equivariant lattice trace, about 2 min. Output in `orbifold_lattice_out.txt`.
- `make_payload_r1.py` (sha1 37ad93c2…): PRE pins, kit guards plus own guards and controls, 19-quote check, splice, bib append, spliced files. Output in `make_payload_r1_out.txt`.
- `cert_r1_out.txt`: out-of-repo compile certificate.

**Reproduction pack** (run from the repository root):
```
python proposals/274-b-dirac-extension-item257/verify_dirac_ext.py      -> 30 lines "PASS ...", last line "ALL PASS"
python proposals/274-b-dirac-extension-item257/orbifold_lattice.py      -> flat F(s) = 0.5+0.5j (trM/2, M=diag(i,1));
      ell=10 intercept 1.21e-03+1.16e-03i, ell=15 3.54e-04+4.28e-04i; remainder ratio 2.30 (~2.25);
      spike lambda=0.3 shift -0.0216(1+i) vs first-order -0.0239(1+i); "ALL PASS"
python proposals/274-b-dirac-extension-item257/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/274-b-dirac-extension-item257/appH-spliced-r1.tex bib/namcg.bib=proposals/274-b-dirac-extension-item257/namcg-spliced-r1.bib --probe "with the Dirac sectors" --probe "Orbifold values"
```

Expected invariants:
- (n²−1)/(12n) = Σ a_k² (B1); per block (1 − n∂_n)|_1 = −1/6, per scalar +1/6; Dirac c = +1/3, excess +1 (B5);
- image sum = (1−N²)/(12N) for N = 3 (−2/9) up to 41;
- N̂_2 ≡ 0; J_P = rotation by π (eigenvalues −1, −1, 1, 1);
- first-order generator 2(N̂_0 δN̂ᵀ − δN̂ N̂_0ᵀ);
- stretch coefficient a(1−λ)(λx−iy)^{−a−1}.

For C8 the gatekeeper can check b_0 by hand: ∫_{R²} e^{−|(1−R_θ)y|²/4s} d²y/(4πs) = 1/det(1−R_θ) = 1/(4 sin²(θ/2)).

Kit lines (make_payload_r1_out.txt):
```
payload guards: CLEAN   (CTRL-FIRED: bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display/inline/brace-balance,
                         long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, cite, new-label,
                         escape-tail, inline-split, double-backslash-cmd, orphan-name)
bib guards: CLEAN (BCTRL-FIRED x6)
CTRL-FIRED html-entity (own guard); CTRL-FIRED replica-index-clash (own guard)
backslash survival: OK 185 commands; CTRL-FIRED backslash-survival (\rho -> CR); CTRL-FIRED backslash-survival (\frac -> form feed)
quote-check: 19 quotes present and backed; CTRL-FIRED quote-check (altered output); CTRL-FIRED quote-check (absent variant)
PRE   sha1 163a735e3a604543311711d5e061d22176ccdb0b  1538056 B
INS   sha1 daa5a88df4d47d3f9441bbd577efe730b17d099f  9929 B  CRLF=100
POST  sha1 83af61009ff99e84158e30d4dd3dbb8699d368fc  1547985 B
anchor PRE line 3857, POST line 3957; payload POST lines 3857-3956
POST recomputed by slicing: OK
BIB INS sha1 3ddd7083c01acdc8cc17e7f8aa272464f7efa587 290 B ; BIB PRE 2773ecfe… 45195 B ; BIB POST e134875d6763a715437e8ddef2952e465db67559 45487 B
CERT: rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0;
      Overfull hbox total 0, >2pt 0; 633 pages; probes 1/1; git diff --check clean, control FIRED; CERT PASS
```

## Decisions Taken

- **D1: Placement.** The paragraph goes after the item-273 Adler–Zee paragraph, before the shared interface-deformed anchor, rather than after item 257 (L2912). The n_D > 0 qualifier sits there, and the paragraph cites the fermion paragraphs, which come later, as "below". The alternative placement after item 257 was rejected because it would forward-reference the "preceding paragraph" fixed-state replica.
- **D2: Pairing.** The frame-normal pairing L = 1 − 2N̂N̂ᵀ is the primary reading because it is forced by continuity and reduces to P_*. The constant L_0 is treated at first order under H_J. P is recorded as an obstruction. This favours the derivation: the item-273 first-order setting is served by both readings.
- **D3: Extension.** H_ext (covariant less-singular edge condition) is stated as a hypothesis rather than claimed. The fixed-domain route was shown not to apply (C9), so claiming it would be an overstatement.
- **D4: Citation.** The orbifold-branch result is included with the Donnelly citation (record verified, content standard and lattice-supported) because it is the only part derived without H_loc. The option of omitting it was rejected because it supplies independent positive data for the missing analytic input.
- **D5: Item-273 text unchanged.** The item-273 qualifier is not edited (minimal change); it remains true.

## Milestone assessment

Routine (none). This is a conditional sub-lemma that replaces an extra hypothesis by the item-257 class plus two explicit Dirac hypotheses. It is not M1, since H_loc and H_ext are assumed and ass:EE is not derived. It is not M2: the P obstruction generalises an existing radial-block statement and P was not used for Dirac. It is not M3, since no merged claim is wrong. Proposed milestone code: **none**.

## Status-label recommendation

Critical-path set re-derived (ch17 L700–735 with the ledger): A, B, C, D1, E, F, G-derived, N. Affected label: Problem B, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Unchanged; no label edit in the payload.

## Author decision needed

none

## Remaining open step

Ranked derivation-first. (Fork: hypotheses of the remaining gap and their relaxations.)

1. **H_ext/H_loc for O_f at first order about the constant block** (the Dirac analogue of items 259–261). This needs:
   - a heat-kernel structure theorem for the covariant less-singular edge condition on the branched torus. The Albin–Gell-Redman edge Dirac framework is a lead, not verified;
   - a first-variation formula with a domain-variation term, or a covariant pull-back that turns the anisotropic metric change into a fixed-domain perturbation (conformal part plus frame rotation: by C9 these keep the domain, and only the trace-free normal-plane shear needs the extra term).

   Positive-aimed: it would discharge H_loc for Dirac at the order item 273 uses. Transfers to: item 273 C10/C11/C13 at (6,2).
2. **Shear term of the normal plane.** Compute the first-order effect of a trace-free shear of the normal plane on the frozen Dirac cone with the covariant extension (explicit Bessel data). By the frozen argument it must vanish at s^{-1}; computing it would test H_ext directly. Positive-aimed and small.
3. **Integer n from the orbifold branch.** The orbifold result covers n = 1/N, odd N, with symmetric data. Extending it requires a uniqueness or continuation argument in n, which is not available (the points 1/N accumulate at a pole). Lower.
4. **Matrix-state selection** of the replica, the pairing (P_* versus P) and the extension: the 4990/5005 open questions, which touch A. Gated.
5. **(Bottom; same-class negative expected)** Compute the frozen model with the O(1) jump of P. This would only quantify an obstruction for a pairing that is already not used.

## Special instructions for the gatekeeper

- Do not read C6 as derived: it is conditional on H_loc + H_ext + H_pair with constant limits. The payload says the statements "do not prove the local expansion or the existence of the extension on a nonconstant background".
- Re-check C9: the coefficient a(1−λ) and the failure of square-integrability at the tip. Re-check that the items 259–261 fixed-domain route is the one excluded, not the frozen argument.
- Re-check the parity argument at the spinor level (E2), and that H_J is stated in the payload ("Where the coefficient … is differentiable in the jump").
- C8: confirm the Donnelly leading-term statement, or replace the citation by the Gaussian computation given above. Run orbifold_lattice.py at an off-default ℓ or s grid if desired (the ℓ = 10 and 15 grids are in the script).
- The Adler–Zee qualifier is intentionally not edited.
- Must not be asserted: that the matrix state selects this replica, pairing or extension; any value or sign of G_eff; derivation of ass:EE; closure of B.

No files outside the assigned proposals/ folder were changed.
