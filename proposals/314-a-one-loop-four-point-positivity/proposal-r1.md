# Proposal 314-a-one-loop-four-point-positivity, round 1

Proposed ordinal 225. Problem A, route (b), sub-problem 2. This is avenue (1) of item 224 (ledger "## 224"; 313 review-r2 "Open avenues").

## Result

**Tier 1: exact, derivation-grade within the class.** The class is the constant block, one loop, the IKKT content supplied (D=10, s=16, C=0, |Pf| only), the common proper-time cut-off t0 of item 224, and transverse fluctuations u_I (I=5..10) with Schwartz symbols.

1. **Reduction.** For transverse A, δ(−□)=0. Every order-u⁴ Duhamel term with fewer than four generators carries a weighted species trace of at most three generators. All of these vanish:
   - the 0- and 2-generator traces are proportional to c0 and c2;
   - the 3-generator traces vanish because the index of the chiral 16 is twice that of the vector 10, the weights are 1 and −1/2, and so(10) has no cubic invariant.

   The order-four term of Γ^{t0}_ς is therefore exactly the four-generator term:

   Γ^(4) = −2 ∫_{t0}^∞ dt t³ e^{−tς} ∫_Δ Σ_i w_i Tr[𝓕_i E_{r1} 𝓕_i E_{r2} 𝓕_i E_{r3} 𝓕_i E_{r4}] dr,

   where 𝓕_i = Σ_{μ,I} Σ_i^{μI} ad δF_{μI} and δF_{μI} = [X̄_μ, u_I].
2. **Literature anchor.** In the commuting limit the weighted ordered trace, averaged over cyclic orders, equals **exactly** the four quartic traces of IKKT1997 eq. (3.51), including the coefficients −1, −2, +1/2, +1/4 and the overall normalisation. I checked this numerically on random field strengths; the maximum relative difference is 2e−14.
3. **Closed-form plane-wave kernel.** Take legs e_{p1}..e_{p4} in trace order with Σp=0. The trace per unit volume is

   (16π²t²θ1²θ2²)^{-1} Σ_{χ∈{±1}^4} (Πχ) e^{iψ_χ − tΦ − |b_χ|²/16t}

   with
   - b_χ = Σχ_j p_j;
   - ψ_χ = ½ b_χ·ΘP̄ − ½ Σχ_j p_j·ΘP_j;
   - P_j = p_{j+1}+…+p_4 and P̄ = Σ r_j P_j;
   - Φ = Σ r_j |ΘP_j|² − |ΘP̄|² ≥ 0.

   The planar part is the two constant χ, which carry Moyal phases only. The nonplanar part is the other 14 patterns, damped by e^{−|b|²/16t}. The momentum integral agrees with a brute-force evaluation to 1e−15. The same machinery reproduces item 224's two-point generator formula to 10 digits.
4. **UV finiteness.** The t-integrand is O(t) at t→0. For ς>0, Γ^(4) has a finite limit as t0→0, so the quartic term needs no regulator. The separate planar two-point parts diverge (item 224).
5. **Sign on single waves.** Take a real linearly polarised transverse wave u_I = a_I cos(p·x+φ), a ∈ R⁶. Then:
   - all Moyal phases vanish, since p·Θp=0;
   - each ordered trace is 16∫sin⁴(p·Θk/2) against a positive Gaussian weight;
   - the weighted trace of the unit generator to the fourth power is 3/2 (2 from the vector, less ½·1 from the spinor).

   So **Γ^(4) < 0 strictly**, for every p≠0, t0≥0 and ς>0. The tree contact terms ([u_I,u_J]) and the connection source in the cubic term both vanish on this wave. Γ^(4) is therefore its leading quartic term.
6. **Symmetries.** Γ^(4) is invariant under the inner π-rotation about the edge (exact). ϱ maps Γ^(4) to the same functional with θ1 reversed (exact, as for V in item 219). Γ^(4) is **not** ϱ-invariant: a numerical witness with momenta in both planes gives a 4.5 % relative difference, stable under quadrature refinement. The control with momenta only in the (x1,x2) plane is invariant.
7. **Order counting.** The covariance of the fluctuations is ∝ g². The first-order four-leg contribution of the tree V to the reflected chaos-2 form is of relative order g²; the contribution of Γ^(4) is of relative order g⁴. **At order g² the four-point level of both forms (ϱ and rotation) is governed by the tree terms (V and connection exchange). Γ^(4) does not enter at that order.**

**Tier 2: numerical, observed values on the computed families only.** Γ^(4) is finite and negative at ς=0 on all computed configurations:
- 46 configurations with two to four waves (explore2–4 and V10);
- linear and circular polarisations, orthogonal designed families, and lattice {a, b, a+b, a−b} families.

This is not a class-wide claim.

**Tier 3: undecided / open.**
- **Rotation form.** Its positivity at order g⁴ needs the four-linear form of Γ^(4) with two legs reflected, together with the tree terms at that order. I did not compute it; the sign in item 5 does not decide it.
- **ϱ.** I did not prove that ϱ-RP of the order-g⁴ measure fails. The Hermiticity route is recorded in the proposal only; see Research §5. The standard criterion via a ϱ-invariant weight is unavailable at order g² (V) and at order g⁴ (Γ^(4)).

**Answer to the three questions.**
- **Q1:** computed (items 1–5).
- **Q2:** no positive-type statement could be established. The F⁴ term does not enter at order g², which is decided by the tree terms. At order g⁴ the F⁴ term is not ϱ-invariant. It is R_π-invariant, so the rotation form has no symmetry obstruction, but its sign with reflected legs is not computed.
- **Q3:** for item 217's input (i) beyond the two-point level, the one-loop part of the four-point function (in the background-field sense) is now an explicit, regulator-free kernel. Its positivity under either pairing remains undecided, so the input stays an input, conditional on the supplied content.

## Target and status

**Ledger and agenda status (as read):**
- Problem A in appH L15–17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- Target: the Problem A item of sec:ch17-done, ch17 L721–723: "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it."
- The current Chapter 17 full-GR critical set is A, B, C, D1, E, F, G-derived and N. There is no discrepancy between the ledger and the agenda.

**This sub-step:**
- Route (b), sub-problem 2: the matrix-derived reconstruction input (i) of item 217 beyond the Gaussian / two-point order.
- Dependencies: items 219–224, the 311 content decision (O1/O2, still with the author; here the content is supplied as input), and item 217's input (ii) (time-zero/wedge equality, untouched).
- Classification: **PROGRAMME-CONDITIONAL**, conditional on the supplied content. Not DERIVED for the target.

## Source reading

Digest + targeted reads. `make_digest --check` gave DIGEST CURRENT. Note the memory caveat that this is vacuous on the dirty tree, so I re-hashed the PRE pin myself: sha1 030cad22… / 1777989 B, which matches.

Read in full:
- appH L14–20 (ledger label);
- appH L3117–3368, which covers items 217, 219, 220, 221, 223 and 224 and all paragraphs between them;
- ch17 L719–726;
- ledger ## 215–224 and the 302/311/307 records;
- the 313 review-r2 open avenues;
- the 313 make_payload_r2.py template;
- the 307 proposal-r3 symmetrisation-lemma passage (method only; 307 is stalled and not integrated, so it is not cited in text).

`label_index ass:dictionary`: defined at ch03:362.

**Literature:**
- **IKKT1997** (hep-th/9612115): PDF pp. 11–17 read (rendered), covering eqs. (3.17), (3.21)–(3.31), (3.44)–(3.52). Eq. (3.51) is quoted from p. 17 and matches the verified tensor.
- **Chepelev–Tseytlin hep-th/9709087:** abstract only, so **not independently verified** beyond its statement that the F⁴ terms of the 1-loop SYM action reproduce the leading potentials. It is not cited in the payload.
- No new BibTeX entry; IKKT1997 is already in bib.

## Research and reasoning

1. **Normalisation.**
   - Conventions follow item 223/224: H_i = −□ + 2Σ_{a<b}Σ_i^{ab} ad F_{ab}. These give δ²Σw Tr e^{−tH} = c0τ1 + 4c2τ2.
   - Duhamel at fourth order: after cyclic merging, the coefficient is (t⁴/4)∫_{Δ3} Tr[(V E)^4]. Checked in t3/V3 against a polynomial fit; the variant without the 1/4 fails.
   - Γ = −½Σw∫dt/t e^{−tς}Tr e^{−tH}, with V1 = 2Σ·ad f. This gives the prefactor −½·¼·16 = −2.
   - Commuting limit: −2Σw tr[(Σ·F)^4]·∫dt t³ e^{−tP²}·(1/6) = −2Σw tr[…]/P⁸. This is IKKT (3.51) exactly (V2).
2. **Trace reduction.**
   - Transverse A has X̄_I = 0, so δ(−□) = Σ_I(ad X̄_I ad u_I + ad u_I ad X̄_I) = 0.
   - δ²(−□) = 2Σ ad_{u_I}² is spin-blind, so its terms carry Σw tr(1) = c0 = 0.
   - The V2 terms (ad [u_I,u_J] with Σ^{IJ}) carry at most three generators at order u⁴.
   - V1 checks all ordered 1-, 2- and 3-products over all 45 generators. The controls (D=6 chiral; spinor weight −1/4) fire.
3. **Kernel.**
   - Use e_p⋆e_k = e^{−ip·Θk/2}e_{p+k}, so ad e_p · e_k = Σ_χ χ e^{−iχ p·Θk/2} e_{k+p}.
   - E_{r_j} acts at momentum k+P_j. Substituting K = Θk gives d⁴k = d⁴K/(θ1²θ2²).
   - Completing the square gives the displayed Gaussian factor e^{−tΦ + (i/2)b·ΘP̄ − |b|²/16t}/(16π²t²).
4. **Single-wave sign.** Each leg's 𝓕 is a scalar c_± times the unit generator in the (Θp̂, â) plane, with c_+ = −|Θp||a|e^{iφ}/2 and c_− = +|Θp||a|e^{−iφ}/2.
   - With two legs of each kind, the product is c_+²c_−² > 0.
   - The trace factor is c(±p,·): (−2i)⁴(Πχ)sin⁴ = 16 sin⁴ ≥ 0, which is not identically zero.
   - The weighted trace is 3/2.
   - Hence Γ^(4) = −2·(positive) < 0. The CTRL-V6 spinor-only loop has the opposite sign.
5. **Positivity, and why it stops here.**
   - **Order counting:** with φ = u/g, the tree vertex is ∝ g² and Γ^(4)(gφ) ∝ g⁴.
   - **ϱ (remark, proposal only).** A positive sesquilinear form is Hermitian. Therefore RP of μ for ϱ requires ∫ conj(F∘ϱ) G d(μ − ϱ_*μ) = 0 for all F, G on the positive half.
     - At first order this reads ⟨(W − W∘ϱ) conj(F∘ϱ) G⟩_0 = 0.
     - For chaos-2 F and G it is the four-linear form of W − W∘ϱ on legs C f̄^ϱ, Cg.
     - W − W∘ϱ ≠ 0 on plane waves (V: item 219; Γ^(4): V8b). Concluding that it is nonzero on such half-supported legs needs a density/continuity step (C maps C_c^∞(half) densely into the energy space, and the four-linear form must be continuous there) that I have not written out. So this is not put in the payload.
   - **Rotation form.** W is R_π-invariant, so the Hermiticity obstruction does not arise. The decisive object is the four-linear form w(h̄^R, h̄^R, h, h) on time-zero legs, a 12-dimensional momentum integral of the kernel in item 3. It is not computed here.
   - **Context, not used in the text.** The negative Euclidean sign on single waves is the sign that a positive Lorentzian (∂φ)⁴-type coefficient would have. I do not assert any positivity-bound literature, and the space-time noncommutative setting (GomisMehen2000 in item 219) is outside those theorems.

## Claim classification

| Claim | Tier |
|---|---|
| δ(−□)=0 for transverse A; vanishing weighted 1–3 generator traces; reduction to the four-generator term | established (exact; numerical check) |
| Weighted four-generator trace = IKKT (3.51) in the commuting limit | established (numerical identity to 2e−14; literature read) |
| Plane-wave kernel formula | established (exact derivation; brute-force check) |
| UV finiteness as t0→0 at ς>0 | established |
| Γ^(4)<0 on real linearly polarised single waves; tree quartic vanishes there | established (exact) |
| Γ^(4) finite and negative at ς=0 on computed multi-wave families | numerical observation |
| R_π invariance; ϱ ↔ θ1 reversal | established (exact) |
| ϱ non-invariance | established numerically (witness) |
| Order counting g² vs g⁴ | established |
| Rotation-form positivity at chaos 2 | unresolved |
| ϱ-RP failure via Hermiticity | conditional on an unwritten density step (proposal only) |
| Content | input (supplied, not derived) |

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`.**

One new paragraph is inserted immediately before the unique anchor
`\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`
(PRE line 3370). It sits after item 224's paragraph, whose closer is "…beyond the two-point function at one loop the reconstruction remains an input.\r\nThey do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.", which the generator asserts. The insertion removes and replaces nothing.

- Source: `payload_src_r1.tex` (LF; the generator converts it to CRLF).
- Byte-identical spliced file: `appH-spliced-r1.tex`.
- Refs: `ass:dictionary` (verified at ch03:362). Cite: `IKKT1997` (present in bib).
- No new labels, no status line touched (17 status lines unchanged).
- Stale passages elsewhere: none. Item 224's sentence "the one-loop four-point function, whose leading term has the form of the quartic terms of IKKT (3.51) … are not treated" remains true of item 224's paragraph and is now complemented by the new paragraph. No edit is proposed.

```latex
\paragraph{The one-loop quartic term of the transverse fluctuations at the constant block with a common proper-time cut-off (conditional; not closure).}
Keep the constant block, the content, the operators \(H_i\), the weights \(w_i\), the generators \(\Sigma_i^{ab}\), the cut-off \(t_0\), the shift \(\varsigma\) and the operators \(E_r\) of the preceding paragraph, and take a transverse fluctuation with components \(u_I\), \(I=5,\dots,10\), whose Weyl symbols are Schwartz functions.
Since the transverse coordinates vanish in the background, \(\delta(-\Box)=0\), \(\delta F_{\mu I}=[\bar X_\mu,u_I]\) for \(\mu=1,\dots,4\), and \(\delta F_{\mu\nu}=\delta F_{IJ}=0\).
In the Duhamel expansion of the species sum of \(\operatorname{Tr}\mathrm e^{-tH_i}\), every term of order four in \(u\) with fewer than four generators carries a weighted trace of at most three generators: those with none or two are \(c_0\) and \(c_2\) times invariant tensors, and \(\sum_iw_i\operatorname{tr}(\Sigma_i^{ab}\Sigma_i^{cd}\Sigma_i^{ef})=0\) for all indices, since the spinor has twice the index of the vector and the rotation algebra in ten dimensions has no cubic invariant (exact, also checked numerically for all indices).
With the normalisation of the generators of the preceding paragraph the term of order four of \(\Gamma^{t_0}_\varsigma\) is therefore
\[
\Gamma^{(4)}=-2\int_{t_0}^\infty\mathrm dt\,t^3\,\mathrm e^{-t\varsigma}\int_\Delta\sum_iw_i\operatorname{Tr}\bigl[\mathcal F_iE_{r_1}\mathcal F_iE_{r_2}\mathcal F_iE_{r_3}\mathcal F_iE_{r_4}\bigr]\,\mathrm dr,
\]
with \(\mathcal F_i=\sum_{\mu,I}\Sigma_i^{\mu I}\,\mathrm{ad}\,\delta F_{\mu I}\) and \(\Delta\) the simplex \(r_j\ge0\), \(r_1+r_2+r_3+r_4=1\).
If the operators \(\mathcal F_i\) and \(E_r\) commuted, the weighted trace would reduce, after averaging over cyclic orders, to the four quartic traces of~\cite[Equation~(3.51)]{IKKT1997} (checked numerically on random field strengths); at the constant block they do not commute.
For \(u_I=\alpha_Ie_p\) the coefficient of \(\delta F_{\mu I}\) is \(-(\Theta p)_\mu\alpha_I\) times \(e_p\).
With \(e_p\star e_k=\mathrm e^{-\mathrm ip\cdot\Theta k/2}e_{p+k}\), legs \(e_{p_1},\dots,e_{p_4}\) in this order with \(p_1+\dots+p_4=0\), \(P_j=p_{j+1}+\dots+p_4\) and \(\bar P=\sum_jr_jP_j\), the trace of the product of their adjoint actions with \(E_{r_1},\dots,E_{r_4}\) is, per unit volume of the symbols,
\[
\frac{1}{16\pi^2t^2\theta_1^2\theta_2^2}\sum_{\chi\in\{\pm1\}^4}\chi_1\chi_2\chi_3\chi_4\,\mathrm e^{\mathrm i\psi_\chi-t\Phi-|b_\chi|^2/16t},
\]
where
\[
b_\chi=\sum_j\chi_jp_j,
\qquad
\psi_\chi=\tfrac12\,b_\chi\cdot\Theta\bar P-\tfrac12\sum_j\chi_j\,p_j\cdot\Theta P_j,
\qquad
\Phi=\sum_jr_j|\Theta P_j|^2-|\Theta\bar P|^2\ge0 .
\]
The two constant \(\chi\) give the planar part, with Moyal phases only, and for generic momenta the other fourteen give nonplanar parts damped by \(\mathrm e^{-|b_\chi|^2/16t}\) (exact; checked against a direct evaluation of the momentum integral, and the same expressions reproduce the two-point formula of the preceding paragraph).
The integrand in \(t\) is of order \(t\) as \(t\to0\), so for \(\varsigma>0\) the term \(\Gamma^{(4)}\) has a finite limit as \(t_0\to0\) and needs no regulator, in contrast to the separate planar parts of the two-point function.
For a real transverse wave \(u_I=a_I\cos(p\cdot x+\varphi)\) with \(a\in\mathbb R^6\) all legs are \(\pm p\), the Moyal phases vanish since \(p\cdot\Theta p=0\), each trace is \(16\) times the integral of \(\sin^4(p\cdot\Theta k/2)\) against a positive Gaussian weight, and the weighted trace of the fourth power of the unit generator of the plane of \(\Theta p\) and \(a\) is \(\tfrac32\), \(2\) from the vector less half of \(1\) from the spinor, the four leg coefficients having a positive product.
Hence \(\Gamma^{(4)}<0\) on every such wave with \(p\neq0\), for every \(t_0\ge0\) and \(\varsigma>0\) (exact); since \(p\cdot\Theta p=0\), the commutator terms of the quartic part of \(S_{\mathrm E}\) and the source of the connection fluctuations in its cubic part vanish on it, so \(\Gamma^{(4)}\) is its leading quartic term.
On the computed families of two to four waves with \(\varsigma=0\), \(\Gamma^{(4)}\) is finite and negative (numerical, values on these families only).
The rotation by \(\pi\) about the edge preserves \(\Theta\) and leaves \(\Gamma^{(4)}\) invariant, while \(\varrho\) carries it, as it carries \(V\), to the same functional with \(\theta_1\) reversed; \(\Gamma^{(4)}\) is not invariant under \(\varrho\) (numerical witness with momenta in both planes, stable under refinement).
With the covariance of the fluctuations proportional to \(g_{\mathrm{YM}}^2\), the first-order four-leg contribution of \(V\) to the reflected form on functionals of two fields is of relative order \(g_{\mathrm{YM}}^2\) and that of \(\Gamma^{(4)}\) of relative order \(g_{\mathrm{YM}}^4\), so at order \(g_{\mathrm{YM}}^2\) the four-point level of either form is decided by the tree terms, not by \(\Gamma^{(4)}\).
The sign above does not decide the rotation form at order \(g_{\mathrm{YM}}^4\), which needs the four-linear form of \(\Gamma^{(4)}\) with two legs reflected together with the tree terms at that order; this is not computed here.
These statements are for the constant block, one loop, the content supplied as in the preceding paragraphs, the cut-off stated, the modulus of the fermion determinant and transverse fluctuations, and the quartic term is that of the background-field effective action.
They do not treat the connection fluctuations, higher loops, nonconstant backgrounds, the Lorentzian contraction or the interacting measure; the content is supplied, not derived, and beyond the two-point function the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

## Verification scripts

The reproduction pack is below. Run from `proposals/314-a-one-loop-four-point-positivity/` (python 3.11, numpy, scipy), each run under 1 min.

| Command | Expected invariant output |
|---|---|
| `python gens.py` | IKKT 1/2/3-gen max 0.00e+00. Controls: D=6 chiral 1.50/0.75; weight −1/4: 1.00/0.50. Three trials with ratio=1.000000. `w-tr(Sigma_{15}^4) = 1.5`. |
| `python t1.py` | Simplex volumes 1, 1/2, 1/6. 2-pt: mine −0.0269448209 = item-224 −0.0269448209. |
| `python t2.py` | Closed form = brute force 6.451423877106e-04, rel diff ~1e-15. |
| `python t3.py` | Poly-fit 3.5962444168 vs (t⁴/4)∫Δ 3.5962444191; without 1/4: 14.38. |
| `python verify_314.py` (→ `verify_314.out`) | `ALL PASS`. Checks V1–V9 with controls CTRL-V1a/b, CTRL-V2, CTRL-V3, CTRL-V6 (spinor loop alone > 0, five parameter sets), CTRL-V8. V8b rel diff −0.04508/−0.04512. OBS V10: 6 of 6 negative. |
| `python verify_314.py --offdef` (→ `verify_314_offdef.out`) | `ALL PASS` with a different seed, θ1<0 in V4/V5, (t0, ς) = (0.15, 0.4), and witness θ = (0.7, 1.4) with rel diff −0.03171/−0.03174. |
| `python explore1.py` … `explore6.py` | Family observations as in notes.md. explore6: ρ-difference 0.1680 → 0.1695 for m=6..16; t0→0 values −2.6159e-02, −5.5425e-02, −5.6788e-02, −5.68025e-02, −5.68026e-02. |

Run the generator and certificate from the repository root:

- `python proposals/314-a-one-loop-four-point-positivity/make_payload_r1.py` → `make_payload_r1.out`:
  - `payload guards: CLEAN`;
  - 23 kit `CTRL-FIRED` lines;
  - `escape survival: OK (158 backslash commands)`;
  - `PRE sha1 030cad22f36e441ad83d24351421df3898d5085e 1777989 B`;
  - `INS sha1 60f5d6d64ae7d49d30d4f80e79598d29864df3f0 5917 B CRLF=35`;
  - `POST sha1 6a0d91f8efaaba8fe252d66fdf6904b867e0f2c2 1783906 B`;
  - anchor PRE line 3370 / POST line 3405; payload POST lines 3370–3404;
  - `GUARD status=True crlf=True noeps=True nolabel=True closer=True scope=True accounting=True slice=True`;
  - package controls fired: status-line, bare-lf, epsilon-notation, new-label, single-closer, scope-overclaim, scope-missing-open-step, scope-closure;
  - status lines unchanged: 17; refs `['ass:dictionary']`; cites `['IKKT1997']`.
- `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/314-a-one-loop-four-point-positivity/appH-spliced-r1.tex` with five `--probe` options → `cert_r1.out`:
  - `rc=[0, 0, 0, 0]`;
  - undefined citations 0, undefined references 0, multiply defined 0;
  - `Overfull hbox: total 0, > 2.0pt 0`;
  - 704 pages;
  - each of the five rendered-text probes found once: "The one-loop quartic term of the transverse fluctuations at the constant block", "the planar part, with Moyal phases only", "needs no regulator", "this is not computed here", "decided by the tree terms";
  - diff-check control FIRED;
  - `CERT PASS`.
  - The first certificate attempt failed on a 19.2pt overfull box (the Γ^(4) display with an inline `\qquad` definition). I fixed it by moving the 𝓕_i definition into the text; only the passing run is pinned.

Script sha1s:

| File | sha1 |
|---|---|
| gens.py | dd379495… |
| kernel.py | 64524fcc… |
| verify_314.py | 9b5360d3… |
| make_payload_r1.py | 3eb4a1af… |
| payload_src_r1.tex | 27e05af4… |
| appH-spliced-r1.tex | 6a0d91f8… |

## Decisions Taken

- **Order of the question.** The dispatch asked to "work at order g²" for the F⁴ term. I recorded that the F⁴ term enters only at relative order g⁴, and kept the order-g² four-leg question as tree-level. Rejected: computing an F⁴ "order-g²" form, which does not exist.
- **Rotation form vs ϱ.** I invested in the R_π-invariant (rotation) form as the live route, since ϱ is non-invariant at both orders. The ϱ Hermiticity no-go is kept out of the manuscript because of the unwritten density step. It would also be a further-class no-go (low value under the 2026-11-20 directive).
- **Multi-wave negativity.** Reported as observed values only, following the lesson from 307. No conjecture of negative semidefiniteness is put in the text.
- **Literature.** I cite only IKKT1997 (3.51), which I read. Chepelev–Tseytlin is not cited.
- **Notation.** I used χ for the sign vector, avoiding ε (item 220's coupling) and s (spinor size).

## Milestone assessment

Routine. This is a sub-lemma (an explicit regulator-free one-loop four-point kernel, which the positivity step consumes) plus scoping of where the four-point positivity question sits. No critical-path step is derived.

## Status-label recommendation

The critical-path set from ch17/appH is A, B, C, D1, E, F, G-derived, N. Affected label: Problem A, which stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No change is recommended.

## Author decision needed

None new. The 311 O1/O2 content decision remains with the author; this package supplies the content as input, as items 223 and 224 do.

## Remaining open step

Ranked, derivation-first:

1. **Tree-level four-leg reflected form at order g² on the strict time-zero class.** This covers V plus connection exchange with the IKKT content. It is the first order at which interacting four-point positivity is decided, and the 307 machinery (fuzzy torus, symmetrisation lemma) transfers. A positive outcome would give derivation-grade data for input (i) at chaos 2.
2. **The four-linear form of Γ^(4) with two legs reflected by R_π on time-zero data, at order g⁴.** The kernel (item 3) is ready. Parametrise by fixed transverse momenta and use the per-q Widder criterion of item 220 in the two-particle channel.
3. **Connection-fluctuation quartic term** (same reduction, with δ(−□) ≠ 0).
4. **The density step for the ϱ Hermiticity argument.** Listed last: its only outcome is a further no-go.

## Special instructions for the gatekeeper

- Re-run V2: the exact match to IKKT (3.51) depends on the −2 prefactor and the ordered spinor generators ½Γ^aΓ^b on the chiral 16. Check (3.51) on p. 17 of hep-th/9612115.
- Check the Duhamel 1/4 (cyclic merging of r0 and r4) and the transverse δ(−□)=0.
- The single-wave negativity uses the fact that each 𝓕 is a scalar times one generator, which holds only for linear polarisation. Circular polarisation is covered only numerically (Tier 2).
- Must not be asserted:
  - positivity of the interacting measure, or that the rotation form is nonnegative;
  - that the F⁴ term is "positive-type";
  - negative semidefiniteness of Γ^(4) beyond single waves;
  - anything at order g² from Γ^(4);
  - that ϱ-RP is proven to fail.
- IR at ς=0 is claimed only on the computed families. The exact UV/limit statement is for ς>0.
- "Quartic term of the background-field effective action": off-shell 1PI functions of the quantum field in another gauge are not claimed.
