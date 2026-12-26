VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M5, M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1 (PROVISIONAL - pending full scan)

## Verdict
The central mathematics re-derives correctly, and the four POSTs and the certificate reproduce exactly. Two corrections stop a bare ACCEPT. First, E17 names the Jordan cut but leaves a clause in the same sentence ("not a cover path integral") that now contradicts appH L2948-2951. Second, E11 leaves an antecedent ambiguous. Both fixes are given verbatim below.

## Source reading
**Scope: digest + targeted reads. This is not a full scan.** The five literal scan passes against `scratch/gk281/manifest-sha1.txt` still have to be done.

- `make_digest.py --check` printed DIGEST CURRENT. On this tree that is no evidence of freshness, so I re-hashed the live files instead.
- All 31 manifest entries (30 chapter files plus `bib/namcg.bib`) match the live working tree by sha1 and byte count.
- The four PREs match the pins: ch06 `d56f4bf7…`/23022, ch07 `df37ddd3…`/28725, ch17 `76e2d8bf…`/39763, appH `b498394c…`/1578367.
- Read in full:
  - `proposal-r1.md` and `proposal-r2.md`
  - `register-281.md`
  - ledger section "## 281-note"
  - all of `chapters/ch06-entanglement-equilibrium.tex` (512 lines) and `chapters/ch07-massless-tensor.tex` (626 lines)
  - ch17 L60-145 and L668-712
  - appH L2200-2310 (B ledger, criterion, counted family, fixed-volume paragraph)
  - appH L2905-3013 (Jordan cut, whole paragraph)
  - appH L4720-4771 (replica insertion tail, cone coefficient, normalisation paragraph and its successor)
  - appH L8306-8346 (G replica obstruction)
  - ch01 L258-268
  - the spliced ch07 L482-512
  - `verify_281_r2_ext.py`
- There is no `review-r1.md`: r1 went to the author before any gatekeeper review. This is therefore the first gatekeeper review.

## Claim under review
The package makes 17 replacements in ch06, ch07, ch17 and appH under author decisions D1-D3 (D4 and D5 carry no text):

- **D1 (E01, E14, E17):** a chart-free Jordan-cut clause in def:rhoD.
- **D2 (E02-E12, E15, E16):** a new Condition 4 in def:allowed, so that allowed variations are first-order changes of the state. lem:arbitrary is narrowed to spatial TT solutions and gets a new witness. Dependent passages are rewritten.
- **D3 (E13):** a ch17 sentence saying when an induced-action / Schwinger-Dyson derivation counts as B's "Ward identity".

No label changes. Critical-path status, verbatim: B (appH L2203-2205) "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."; ch17 L123 "CRITICAL PATH; OPEN." A, D, F and G are unchanged and not re-quoted this pass; the scan passes must confirm them.

## Checks performed

**Reproduction, all re-run live by me:**

| Check | Result |
|---|---|
| `verify_281.py` (sha1 `33af142f…`, with `verify_281_r2_ext.py` `b4835221…`) | 27/27 PASS at seed 281 and at off-default seed 90210 |
| `payload_kit.py selftest` | PASS, 23 controls fired |
| `make_payload_r2.py` | MAKE PAYLOAD R2 PASS; 17 OLD-once; all guards clean; all controls fired |
| `post_check_r2.py` | POST CHECK R2 PASS |
| My own POST (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\indep_post.py`: LF→CRLF, sequential replace with count==1 asserted) | ch06 `b6ce6744…`/25033; ch07 `824f2191…`/30875; ch17 `3773d61a…`/40396; appH `7efb21ad…`/1578634. All equal to the pins and to the spliced copies; bare LF 0; no BOM |
| Fenced blocks in `proposal-r2.md` vs `payload_src_r2/*` | byte-equal, 0 mismatches |
| Certificate, re-run out of repo | rc [0,0,0,0]; 0 undefined, 0 multiply defined; Overfull 0 (max 0.000pt); 643 pages; 4 probes found once each; diff-check control FIRED; CERT PASS |
| Working tree after all runs | unchanged |

**Independent re-derivations:**

1. **Off-shell ⟺ state class + eq:Top-norm** (in ch07's class, modulo axis-independent terms, c≠0). Write k=c/(16πG). The integrand is (λ+k)E_uu − λm²T_uu.
   - Off-shell, T(p) is a 0-jet and E[T](p) depends only on the 2-jet (T5: rank 10 onto symmetric tensors, no T(p) term), so the two are independent. Taking T(p)=0 with E(p) not a multiple of η gives λ+k=0. Then a traceless T(p)≠0 gives λm²=0, hence m²=0 since λ=−k≠0.
   - On-shell (traceless projection), E=m²T+½η∂∂T. The integrand is km²T_uu plus an axis-independent term, so the condition is m²=0 for every λ, given the witness.
   - Hence off-shell ⟺ on-shell ∧ eq:Top-norm. E03 and E11 state exactly this. Verified.
2. **TT decoupling (the lemma's "therefore shifts" step).** I checked this at the level of the action, which is a stronger check than the proposal's T7. In my own sympy script (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\tt_action.py`), the eq:FP Lagrangian on traceless T, one Fourier mode with k∥z, has:
   - zero cross terms between the helicity-2 variables (T11−T22, T12) and every other component;
   - kernel ω²−k²−m² with the positive kinetic sign.

   The TT sector is therefore a symplectic direct summand of free fields. For linear Heisenberg dynamics, W(f)*Φ̂(t)W(f)=Φ̂(t)+f(t) when f solves the equation. So ρ_s=W(sT)ρW(sT)* has d⟨T̂⟩/ds=T at every event, the action is unchanged, and this holds for any ρ in which the field has an expectation value. Condition 4 is met. Verified, conditional on the block being quantised with eq:FP (stated in the lemma).
3. **The |k|>|m_T| witness (E09).**
   - ε(k)=Rε⁰Rᵀ satisfies kⁱε_ij=|k|(e_zᵀε⁰Rᵀ)_j=0 because the z-row of ε⁰ vanishes. It is traceless and spatial.
   - □cos(k·x−ωt)=(ω²−k²)cos=m²cos, so □T⁰=m²T⁰. With T_{0μ}=0 and ∂ⁱT_ij=0, ∂^μT_μν=0 and E[T⁰]=□T⁰.
   - For m²<0 the support lies in |k|>|m|, so ω is real and smooth there.
   - T⁰₁₂(0)=∫aε₁₂>0. The data are Schwartz because aε and aω are smooth with compact support. This needs the ball to avoid k=0 and the negative z-axis, which is only implicit (minor finding m1).
   - The no-ground-state caveat is correct: the TT modes with |k|<|m| are inverted oscillators, so the Hamiltonian is unbounded below and there is no normalisable ground state. The Weyl family exists from any state, so "exists for every real m_T²" stays true. It is true relative to a state, not to a vacuum, and the lemma's proof says so.
4. **Spatial-TT restriction downstream.** grep finds exactly 3 uses of lem:arbitrary; "independently in each small diamond" has no other use.
   - lem:point is per-T.
   - thm:mT (E08) needs one allowed T that is nonzero at some event; T⁰ supplies it.
   - prop:mT-onshell needs T⁰.
   - appH L2300 (fixed volume acts only on the trace sector) and ch07 L497-498 (gauge fixing excludes ω-mixing) rely on sentences that the new proof keeps.
   - The off-shell independence in E11 uses deformations, not allowed variations.

   Nothing downstream needs free point values or non-TT allowed variations.
5. **Jordan cut at Gaussian order.** [J_μ,J_ν]=¼ad_{C^{μν}}, which vanishes for central C. The Weyl map sends J_μ to multiplication by x^μ, so joint spectral projections exist at constant Θ (appH L2921-2934). E01's "fields and momenta on a slice in the range of the joint spectral projection of the J of the slice coordinates" is appH L2945-2946. Its caveats (centre, gauge invariance, nonconstant backgrounds, ass:emergent-op, ass:lorentzian) are those of appH L3003-3012. The clause is well-posed within that class. E14 is consistent with E01.
6. **E16.** On-shell, G⁽¹⁾[h]−8πG_Aλ(E−m²T)∝η reduces to −(c/2)m²T∝η, so only m_T=0 is required, for any G_T. Correct (T9 re-run).

**Rule-3 test of E13 (D3):** passes.
- The sentence has the form "a derivation in which the stationarity follows from [the induced field equation via Schwinger-Dyson] counts as such a Ward identity provided that [first law with O(ℓ⁶) remainder, c_ent, c_T] are derived and equal".
- Its antecedent already requires stationarity to be derived. The proviso only adds conditions; it cannot weaken anything.
- It qualifies one requirement (the Ward-identity form). The closure sentence (L134-137: tensor block, map g⁽⁰⁾→g, no existing metric), the L64-75 quote (reduced scope keeps a problem OPEN) and L674-676 (DERIVED only after A) all still apply.
- A conditional or reduced-scope derivation of c_ent=c_T therefore cannot close B through this sentence.

**Rule-3 test of E02 (state class against B's target):** passes.
- ass:EE's own wording ("variations of the condensate that preserve the local vacuum character of ρ") and Claim 2 (ch06 L42-46) are about the state.
- In ch07's class the off-shell surplus is exactly eq:Top-norm, which stays a separate posit (Hyp 6). No label moves.
- Outside ch07's class (other blocks, nonconstant backgrounds) the off-shell form could carry further normalisation-type content. That content is not part of ass:EE's statement, so dropping it narrows def:allowed, not B's target. Scan question Q1 checks whether any integrated chain consumed it.

**The 7 departures from the r1 text:**

| # | Departure | Within the 281-note? | Mathematically right? |
|---|---|---|---|
| 1 | E13 "counts as such a Ward identity provided that" | Yes (the note's own wording) | Yes; rule 3 passes |
| 2 | E01 scoped to Gaussian order and constant block; gauge invariance named | Yes | Yes (matches appH L3003-3012) |
| 3 | E17 also replaces "spectral projections of the coordinate operators" | Yes (the echo is in D1) | Yes, but the same sentence keeps a now-contradictory clause (finding M1) |
| 4 | E02 "decays at spatial infinity", "through ρ", "action unchanged along the family" | Yes | Yes. The replica source in appH L4727-4729 prepares the state and does not change the Lorentzian action |
| 5 | E03 drops the one-loop effective-action claim | Yes (narrows) | Yes |
| 6 | E07 narrowed to spatial TT and renamed; free point values dropped | Yes | Yes; nothing downstream needs free point values |
| 7 | E16 records only "m_T=0 is required" | Yes. A dependent consistency edit, like E08, E10, E12 and E15, which the note does not list but which fall under "in the same integration" | Yes |

Literature: none new; nothing cited was newly checked.

## Findings

**M1. Severity: major.** Location: appH G replica passage, spliced L8330-8331, in the sentence E17 edits.
- Finding: E17 now names "joint spectral projections of the Jordan operators", yet the same sentence still says the output is "not a cover path integral". appH L2948-2951 states that at constant Θ the Rényi traces of 𝒜^J_D "are the cover integrals" in the standard path-integral representation.
- Reason: the edit leaves an explicit contradiction inside the sentence it is meant to make current.
- Required action: the E17b snippet below. It is an echo fix within D1.

**m1. Severity: minor (required).** Location: ch07, spliced L508-510 (immediately after E11).
- Finding: "applies to such variations" now has "such deformations" (the off-shell ones) as its nearest antecedent. The intended referent is variations of the state.
- Required action: the E11b snippet below.

**m2. Severity: minor (recommended).** Location: E09 ball.
- Finding: the support should explicitly avoid k=0 and the negative z-axis, so that ε and ω are smooth there and the Schwartz-decay sentence holds.
- Recommended action: the snippet below.

**m3. Severity: minor (recommended, optional).** Location: E07 proof.
- Finding: "decoupled from the other components" is justified at the level of the action (helicity), not only at the level of the projected equation. The Weyl-shift step uses the symplectic splitting.
- Optional wording: "decoupled from the other components in the action".

**m4. Severity: informational, for the author.**
- The 281-note says the electric centre and the modular identification "become named Problem-A sub-problems". Neither r1 nor r2 text names them as such: E01 names only the nonconstant-background construction as part of Problem A and says the centre "is not constructed there". This is not a departure from the approved r1 text. A later wording package could name them in the A ledger.

**m5. Severity: informational.** Pre-existing tier issue at appH L2249-2250: "the allowed class is then a codimension-one subspace" should read "lies in". The package does not cause it. Route it to the batched correction package.

**PRIOR-CLAIM-ERROR (M3).** The merged def:rhoD Presentation-A clause (ch06 L127-130, "spectral projections of X̂^μ whose eigenvalues lie in D") is ill-posed. appH L2927-2928 has already established that the X^μ have no joint spectral projections when C≠0. E01 corrects it.

## Scope of what is established

**Established identities/derivations (exact or elementary):**
- T1-T9;
- the off-shell ⟺ on-shell ∧ eq:Top-norm equivalence (ch07 class, modulo axis-independent terms, c≠0);
- spatial-TT decoupling (verified independently at the level of the action);
- the witness's properties;
- the commutation of the J_μ at constant Θ;
- the ill-posedness of the old def:rhoD clause.

**Conditional results:**
- lem:arbitrary, given the block quantised with eq:FP and Gaussian order;
- that state variations solve the linearised equation where the dynamics is quadratic;
- E16 (inside the normalisation paragraph's hypotheses);
- T3's "stationarity ⟺ c_ent=c_T" (F-gated; not asserted in the text).

**Scope statement (author D3):** E13. Rule-3 compliant.

**Unresolved:** c_ent=c_T; the algebra on nonconstant backgrounds, its centre and gauge invariance; the modular identification; the non-conformal O(ℓ⁶) first law; whether a vacuum exists for m_T²<0.

**Labels:** A, B, D, F, G are unchanged. No closing step is derived, so this is not M1 and not BREAKTHROUGH. The package is PROGRAMME-CONDITIONAL throughout, and every critical-path problem it touches stays OPEN.

**Open avenues** (none of them a no-go; ranked):
1. c_ent=c_T including edge and centre terms on the def:rhoD algebra. This is B's decidable closing identity; the current one-loop gap is 4−n_D.
2. (A-i): the joint calculus of the J_μ on nonconstant backgrounds.
3. The non-conformal O(ℓ⁶) first law for the tensor block.

## Recommended disposition
Revise (r3, text-only): apply E17b and E11b, and optionally the E09 and E07 wording. The math, scripts and other payloads are unchanged, so only the regenerated payload, POST pins and certificate are needed. The final verdict depends on the five scan passes.

**Questions for the five scan passes** (passages likely affected outside the edits):
- Q1. Does any chain consume ass:EE / prop:ward / eq:first-law-zero over off-shell deformations, i.e. arbitrary, compactly supported, "every smooth", or independent jets, on any block (ψ, A_μ, T) or on a background? Check especially appH B/C/F/G blocks, ch04, ch05, ch08, ch10-ch12 and ch16. Are such passages now stale, or covered by the E15-style re-scoping?
- Q2. Is every appH "fixed-volume variations of the tensor block" or "every allowed variation" sentence (beyond the 148-use sweep) still true with Condition 4? Pay particular attention to class H4 background variations (items 265/266, appH ~L3680): are they realised as state families at Gaussian order?
- Q3. Do any of the following assert that A_D is generated by spectral projections of X^μ, or that the Presentation-A algebra needs ass:dictionary, in a way E01 now contradicts: ch06 L204-206 (replica "requires the dictionary" in Presentation A; judged not stale here), ch12 (ass:Sent-density), appB, appH A/G sections, ch17 A paragraph (L370-400)?
- Q4. After E17, are other "not a cover path integral", "no factorization over a region" or "undefined replica object" statements (appH G section, ch12, ch17 G paragraph) inconsistent with the constant-Θ Jordan cut?
- Q5. Do ch16 (load-bearing-assumption list), ch01 L264-268, appB L7/L145 and ch12 L181 still describe thm:mT and prop:ward correctly, now that Hyp 6 is redundant on allowed variations?
- Q6. Do any "compactly supported" or "compact support" statements about tensor or allowed variations remain outside ch07 L362 (for example appH, ch09, ch11 tensor stress)?
- Q7. Is "linearized gravitational waves, if they exist" (the old thm:mT wording) echoed elsewhere?
- Q8. Is ch06 exercise 4 (a one-particle excitation) still coherent under Condition 4?
- Q9. Do any passages cite lem:arbitrary or prop:mT-onshell by their old title or old content (the "χT⁰" name)?
- Q10. Re-quote the A, D, F and G status lines verbatim and confirm no drift between ch17 and appH.

## Corrected snippet
No new physics or assumptions are needed for any of these.

**E17b** (appH; OLD occurs once in the PRE and in the POST; LF shown):
```latex
projector, not a cover path integral and not a diffeomorphism scalar, and
```
NEW:
```latex
projector, equal at constant \(\Theta^{\mu\nu}\) to a cover path integral only
through the Weyl map (Section~\ref{sec:status-B}), not a diffeomorphism scalar, and
```

**E11b** (ch07; OLD occurs once):
```latex
does not derive that Assumption~\ref{ass:EE} applies to such
variations, or the first law
```
NEW:
```latex
does not derive that Assumption~\ref{ass:EE} applies to variations
of the state, or the first law
```

**E09, recommended.** In E09 NEW, replace
```latex
  supported in a ball about \((0,0,q)\) on which
```
with
```latex
  supported in a ball about \((0,0,q)\) of radius less than \(q\), on which
```

After applying these, regenerate `make_payload_r2` (or r3), `post_check`, the POST pins and the certificate, and confirm Overfull is still 0 above 2pt.
