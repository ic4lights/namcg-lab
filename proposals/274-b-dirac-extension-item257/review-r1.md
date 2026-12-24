VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The core result holds and is correctly scoped as conditional. The SME reply confirms that the Donnelly 1976 attribution cannot be verified. Its bundle and lift content, the leading-coefficient form and the noncompact localisation are all unread. So finding 1 is settled as option (a): replace the citation with a self-contained, hedged parametrix statement that includes an explicit locality sentence, and drop the bib append. Two small wording fixes (m1, m2) are also required.

## Source reading
Digest + targeted reads; this is not a full scan.
- **Digest and pins:** `make_digest.py --check` printed DIGEST CURRENT, which proves nothing on this dirty tree. I re-hashed the live files:
  - appH: sha1 `163a735e3a604543311711d5e061d22176ccdb0b`, 1,538,056 B (matches the pin);
  - bib: sha1 `2773ecfe179dcf7de3884ed17a9f6cba53962bec`, 45,195 B.
- The tree is dirty only from accepted integrations 266–273.
- **Full-scan rules:** no 3(a) scan is owed at ordinal 188 (next at 192). 3(c) does not apply: the payload adds one conditional paragraph and changes no definition, Assumption environment, scope statement or status passage. H_ext, H_pair and H_J are stated inline as hypotheses of this paragraph only.
- **Passages read in full:**
  - appH L2200–2235 (sec:status-B), L2705–2730 and L2766–2774, L2806–2911 (item 257);
  - appH L3126–3140, L3180–3230, L3270–3284 (items 260–261, Mazzeo–Vertman/Friedrichs);
  - appH L3740–3859 (item 273 Adler–Zee, and the anchor);
  - appH L4305–4312, L4351–4361 (fermionic content, fermion gluing), L4616–4638, L4787–4813 (locality on the cover, Gauss-law edge, Pairing), L4968–5004 (P versus P_*);
  - ch17 L121–137 (Problem B) and L700–740 (completion criterion);
  - `proposals/274-b-dirac-extension-item257/sme-consult-r1.md`.

## Claim under review
- **Claim.** The item-257 result extends to the Dirac sectors: the L_UV² term of S_D is the flat-cone value times A_G(∂D).
  - It holds under H_loc together with H_ext (the covariant less-singular extension).
  - It also needs H_pair: the frame-normal pairing, or the transition matrix, or L_0 at first order under H_J.
  - Under these, the per-Dirac term is (n²−1)/(6n)·A_G/4πs and c_A = N_tot/6 + n_D, which is 2 at (6,2).
- **Supporting results:**
  - exact lemmas for the gluing, the pairing and the P jump;
  - an orbifold branch at n = 1/N for odd N, without H_loc;
  - a bounded domain obstruction: the less-singular domain is not preserved by non-conformal maps of the normal plane, so the items 259–261 route does not transfer.
- **Target.** The item-273 n_D > 0 qualifier (L3820–3821).
- **Status.** Problem B, verbatim from the ledger: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17 says "CRITICAL PATH; OPEN." The critical path is A, B, C, D1, E, F, G-derived and N. The ledger and ch17 agree.

## Checks performed
**Re-derived by hand:**
- **Central gluing (C1).** At integer n the monodromy is −e^{2πinσ} = (−1)^{n+1}·Id. The twists are a_k = k/n with k = −(n−1)/2, …, (n−1)/2, which holds for both parities of n, and Σa_k² = (n²−1)/(12n).
- **Weight conjugation (C2).** Conjugating by ρ^{−1/2} removes the term −½∂lnρ.
- **Pairing lemma (C3).** Continuity requires the G-reflection of the frame, L = 1 − 2N̂N̂ᵀ, and this L is unique. The lift N̂·γ gives sign −, the lift γ5N̂·γ gives sign +. On the radial block class L reduces to P_*.
- **P jump (C4).** On {x² = 0}, N̂_2 = 0, so P leaves a jump that is a rotation by π in span(e_2, N̂).
- **L_0 first order (C5).** The jump is 1 + 2ε(N̂_0δN̂ᵀ − δN̂N̂_0ᵀ).
- **Parity argument.** It needs a linear (Fréchet) derivative, i.e. H_J. H_J is stated, but the extension of the model with a jump is not (finding m1).
- **Coefficient.** (1−n∂_n) of (n²−1)/(6n) at n = 1 is −1/3. With weight −1 this gives +1/3, which is 2Λ²A/48π. The excess over the periodic value is +1. c_A = N_tot/6 + n_D, and c_A(6,2) = 2.
- **Orbifold.**
  - The Gaussian normal-plane integral is 1/det(1−R_θ) = 1/(4sin²(θ/2)).
  - At N = 3 the image sum is −2/9.
  - M^N = (−1)^{N+1}.
  - For N ≥ 3 a g-invariant linear form on the normal plane vanishes, and odd Gaussian moments vanish. So the dimension-1 data enter only at relative order s.
- **Domain obstruction.** The coefficient is a(1−λ), the degree is −a−1, and the function is not L² at the tip. Only the fixed-domain / MV-Friedrichs route is excluded; the frozen argument is unaffected.

**Scripts:**
- `verify_dirac_ext.py`: ALL PASS, 30 checks.
- `orbifold_lattice.py`: reproduces the pack exactly. Intercepts are 1.21e-3+1.16e-3i and 3.54e-4+4.28e-4i, the ratio is 2.30, the spike gives −0.0215(1+i), ALL PASS.
- **My off-default lattice run:**
  - lifts M = diag(−1, i) and M = diag(i, −i);
  - stronger data at ℓ = 12 and ℓ = 18;
  - the flat values equal tr M/2;
  - intercepts are at most 2.5e-3 and 5.8e-4;
  - the remainder ratio is 2.25 = (18/12)².
- `make_payload_r1.py`:
  - all guards CLEAN and all controls FIRED; 19/19 quotes;
  - the spliced output is byte-identical to the shipped file.
- `payload_kit.py selftest`: PASS.
- **Independent splice:**
  - the anchor occurs once, at PRE line 3857;
  - POST `83af6100…`, 1,547,985 B;
  - INS `daa5a88d…`, 9,929 B, 100 CRLF, ASCII only;
  - bib POST `e134875d…`, 45,487 B (bib + CRLF + entry).
- **Out-of-repo certificate:** CERT PASS.
  - 0 undefined references; Overfull hbox total 0; 633 pages.
- **Citecheck:** citecheck VERIFIED covers the Donnelly record only.

**Literature.** Neither I nor the SME read the content of Donnelly 1976, Donnelly–Patodi 1977, Berline–Vergne 1985 or Berline–Getzler–Vergne. No theorem number is verified, and no read source confirms the noncompact localisation. So no attribution can stand.

**Consistency.** The item-273 qualifier stays literally true. The L4787 and L4990 passages are consistent with the payload and are generalised by C4. All four labels exist. There is no process language, and nothing claims closure, a derived ass:EE, stationarity or a value of G_eff.

## Findings
1. **Major (R1). Payload L79–81, `\cite{Donnelly1976fixed}`, and the bib append.**
   - *Finding:* the only step claimed to hold without H_loc is attributed to a paper whose content is unread, and that attribution includes a spinor lift, a connection, an endomorphism and a noncompact chart. The SME could not verify it either.
   - *Required action:* apply option (a), using snippet R1+m3 below.
     - Remove `\cite{Donnelly1976fixed}` and do not append the bib entry; `bib/namcg.bib` stays unchanged.
     - The replacement states the leading term as the Gaussian integral of the leading term of the parametrix. It adds an explicit locality sentence for the noncompact chart, as the SME advised: off-diagonal Gaussian decay for g-invariant data of bounded geometry.
     - It hedges the existence of the expansion as the standard parametrix argument, not computed here beyond the leading term.
   - *Proposal record:* reclassify C8 in the proposal as "standard parametrix leading term (locality + Gaussian model), lattice-supported". Drop "theorem import".
2. **Minor (m1). Payload L60–61.** The extension of the frozen model with a jump must be specified for the claim that the lifts "keep the extension" to apply. Apply snippet m1.
3. **Minor (m2). Payload, after L54.** State explicitly which item-257 readings now supply the item-273 premise for n_D > 0, and that the reflection P is not among them. Apply snippet m2.
4. **Minor (m3). Payload L75–76.** "fixes ∂D" must read "whose fixed set is ∂D". This is folded into snippet R1+m3.
5. **Note, no action.** Payload L70–72 runs together the MV existence statement of item 260 and the MV structure theorem of item 261. The wording is acceptable as it stands.

## Scope of what is established
**Proved exactly:**
- C1: the central integer-n gluing for every closed ∂D, and the twists.
- C2: the weight conjugation.
- C3: the frame-normal pairing lemma (it gives P_* on the radial block).
- C4: the π-rotation jump of P on {x² = 0} for every Θ.
- C5: the first-order L_0 jump.
- C9: the bounded obstruction. It excludes only the fixed-domain / MV-Friedrichs route.

**PROGRAMME-CONDITIONAL:**
- C6, the Dirac value, c_A = N_tot/6 + n_D and c_A(6,2) = 2. This needs H_loc (applied to O_f, including jump-locality), H_ext, H_pair and constant proper-time limits.
- C7, the L_0 version at first order, needs H_J in addition.

**Standard leading-order parametrix statement, once R1 is applied:**
- C8: the s^{-1} coefficient of the quotient at n = 1/N, for odd N and smooth g-invariant data of bounded geometry. This is consistency data only. It does not reach integer n or even N.

**Still open:**
- H_loc and H_ext for O_f on nonconstant backgrounds.
- The frozen model with the jump of P.
- Order-L_UV, logarithmic and finite terms; edge modes; Moyal corrections.
- Matrix-state selection of the replica, the pairing and the extension.
- ass:EE.

Problem B remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL, and no label changes. This is not a breakthrough.

**Open avenues, ranked.** Each names the hypothesis it would relax:
1. A heat-kernel structure theorem plus a domain-variation first-variation formula for the covariant less-singular edge condition. This relaxes H_ext and H_loc at first order, which is the item-273 (6,2) premise.
2. The first-order trace-free normal-plane shear on the frozen Dirac cone. This tests H_ext directly.
3. Matrix-state selection of the pairing and the extension. This relaxes H_pair and is gated by Problem A.
4. Continuation from the orbifold n = 1/N to integer n. Low priority.
5. The frozen model with the jump of P. Bottom: it only quantifies an obstruction.

## Recommended disposition
Revise. The r2 package should:
- apply the snippets below verbatim to `payload_src_r1.tex`, as an r2 source file;
- remove the bib append and every Donnelly reference, including the generator's `keys_post` assertion and the cite list;
- update the quote-check backing if the wording moves;
- regenerate against the unchanged PRE pins (appH `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B; bib not touched);
- report the new INS and POST hashes, the splice method (insert immediately before the single anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}`) and a fresh CERT PASS with 0 Overfull boxes over 2pt, since the new display must be checked.

Integration is not authorised at r1.

## Corrected snippet
No new physics is added. The only content added is the standard leading term of the equivariant parametrix and the heat-kernel locality that it uses; both are hedged in the text.

**R1 + m3.** Replace payload lines 75–81, from `\emph{Orbifold values.}` through `surface.` inclusive, with:

```latex
\emph{Orbifold values.} For odd \(N\), let the data be invariant under an isometry \(g\) of order \(N\) whose fixed
set is \(\partial D\) and which rotates its normal planes by \(2\pi/N\), lifted to the spinors by
\(M=-e^{2\pi\mathrm i\sigma/N}\), so that \(M^N=1\), and let them have bounded geometry. The heat trace of the
quotient is the mean of \(\operatorname{Tr}(g^ke^{-s\mathcal O_f})\) over \(k\), and on the flat model its relative
part is the continuation of the value of the cover to \(n=1/N\). For \(k\neq0\) the off-diagonal Gaussian decay of
the heat kernel of the smooth operator localises the equivariant trace at \(\partial D\), up to terms of order
\(s^\infty\), and the leading term of its parametrix, integrated over the normal planes with
\[
  \int_{\mathbb R^2}e^{-\lvert(1-R)y\rvert^2/4s}\,\frac{\mathrm d^2y}{4\pi s}=\frac1{\det(1-R)}
\]
for the rotation \(R\) by \(2\pi k/N\), gives \(\operatorname{tr}M^k/(4\sin^2(\pi k/N))\) times
\(A_G(\partial D)/4\pi s\); data of dimension one enter only through odd moments of the Gaussian or through linear
forms on the normal plane invariant under \(R\), which vanish, so the connection, the endomorphism and the weight
enter at relative order \(s\). This is the standard parametrix argument, not carried beyond the leading term here,
and the leading term depends only on \(M\) and on the area element at the fixed surface.
```

Keep the remainder of the original paragraph unchanged, starting from `For every such background, its connection, endomorphism and weight included, …`.

**m1.** In payload lines 60–61, replace:

```latex
Where the coefficient of \(s^{-1}\) of the frozen model with
a jump is differentiable in the jump,
```

with:

```latex
Where the coefficient of \(s^{-1}\) of the frozen model with
a jump, its extension fixed by the same condition on the spin of the normal plane, is differentiable in the jump,
```

**m2.** Immediately after `\(2\) at \((N_s,n_D)=(6,2)\).` in payload line 54, insert:

```latex
For \(n_D>0\) this is the value of the Dirac sectors that the preceding paragraph takes, here under the local
expansion and the stated extension and pairing; with the reflection \(P\) it is not established.
```

**Bib.** Do not append `Donnelly1976fixed`; `bib/namcg.bib` stays at sha1 `2773ecfe179dcf7de3884ed17a9f6cba53962bec`.

Relevant paths:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\payload_src_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\sme-consult-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
- Off-default lattice script: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\orb_off.py
- Its output: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\orb_off.txt
