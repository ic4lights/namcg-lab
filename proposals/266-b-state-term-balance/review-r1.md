VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3, M2 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics holds: I re-derived the CHM moment lemma, the first-law form of the item-265 defect, the tree-density stress and the Gaussian displacement statement by different methods and at other parameter values. Four sentences of the payload still need a small rewording before integration. One of them (F1, major) can be read in a way that makes candidate (ii) false, and it leans on a ch06 equation whose stated remainder is wrong as written (F4).

## Source reading
- **Method.** Digest plus targeted reads. This is not a literal full scan.
- **Digest.** `make_digest.py --check` now prints **DIGEST STALE (head changed)**. The digest was built at head 9bc24c2; HEAD is now e0843d8, so the author has committed items 252-265.
  - `git status` shows only the untracked proposal folder, and `git diff -- chapters bib` is empty. The dispatch's statement that these integrations are uncommitted is out of date.
  - The digest's per-file sha256 values still match the working tree (appH 368849f59c5b, ch06 ed9ebf84729a, ch07 8f85891690f8). The staleness is a moved HEAD only, not a content change, so 3(d) does not apply in substance.
  - Live hashes: appH sha1 6f43d091… (1,520,568 B, 8,650 CRLF lines); bib f41cd0c0….
- **Read in full:**
  - appH: L2195-2264 (Problem B ledger label, Missing step, exact criterion); L2519-2602 (item 253); L2806-2911 (item 257); L3481-3560 (item 264); L3561-3662 (item 265); L4040-4068; L4140-4205.
  - ch06: L55-89 (ass:EE), L145-279 (eq:HD-boost, eq:first-law, eq:first-law-zero, def:allowed), L355-411 (prop:ward).
  - ch07: L180-250 (eq:deltaA-G, eq:mass-identity, eq:xi-RNC), L255-270.
  - ch03: L130-160 (eq:Smatrix), L340-360 (ass:dictionary).
  - ch17: L645-712.
  - appB: L135-150.
  - Ledger ## 265; review-265-r2 relaxations; 265-r1's 3(b) statement; proposal-r1 and JOURNAL.
- **3(b) route (applies because I assign M2/M3).** This uses the certified 4-pass scan of fc20cb3a (`scratch/gk252/scan-attestation-{1..4}-of-4.md`) plus a delta attestation.
  - I checked that fc20cb3a is the CRLF form of `9bc24c2:chapters/appH-microscopic-proofs.tex`.
  - The delta is now `git diff -U0 9bc24c2 e0843d8 -- chapters bib`, because the working tree equals HEAD. Its hunks are appH L2255-2257, L2372-3662 (1291 lines), L4380 and L4596, plus bib +76 lines; no other file changed.
  - These are exactly item 265-r1's attested hunks (L2255-2257, L2372-3560, L4278, L4494; bib +62), shifted by item 265's 102 lines. I confirmed this by byte check: appH minus the 265 payload has sha1 54c307be, which is 265's PRE.
  - I rely on 265-r1's attestation for the lines through item 264. I read item 265's 102 lines (L3561-3662) and its bib entry Steinacker2020torsion myself.
  - Nothing in the delta is made false by this payload.
- **3(c).** Not triggered. This is a pure insertion, and no definition, assumption, scope or status passage is edited.
- No file was unreadable.

## Claim under review
- **Claim.**
  - For a geodesic ball D in a smooth 3-metric, with ζ = (ℓ²−r²)/(2ℓ), ∫_D ζ X dV = (4π/15)ℓ⁴X(p) + O(ℓ⁶).
  - Hence the item-265 defect is δ(cA_G)|_V = 2π∫ζ δ[(c/2π)𝔖_nn] + O(ℓ⁶), an integral of the form of the ξ-term of eq:first-law.
  - Three candidate state terms fail to cancel it: (i) the one-loop vacuum family; (ii) coherent (mean-shift) configurations; (iii) the metric stress of the tree density.
- **Original target.** Problem B Missing step (appH L2225-2234): derive δS_D = 0 for allowed fixed-volume variations from the microscopic dynamics.
- **Current label (appH L2203-2205, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Critical-path set.** ch17 L700-712 lists A, B, C, D1, E, F, G-derived and N. I found no discrepancy between ch17 and the ledger.

## Checks performed
- **Reproduction pack, re-run.**
  - `chm_moment.py`, `tree_stress.py` and `gaussian_first_law.py` produce output byte-identical to the shipped `_out.txt` files.
  - `payload_kit.py selftest` prints SELFTEST PASS (23 controls).
  - `make_payload_r1.py` output is identical to the shipped log: guards CLEAN, all 22 kit controls plus the own html-entity, backslash-survival (124 commands) and quote-check controls FIRED.
  - INS 63db5e44…, 4,290 B, 51 CRLF, no bare LF or CR, ASCII, no BOM. It matches the proposal's latex block byte for byte (modulo EOL).
- **Independent POST.** `pre.replace(anchor, payload+anchor, 1)` gives 04a0ef2a28bc55611b080766d4ebd5024f08fcb8, 1,524,858 B.
  - The anchor occurs once, at L3663, preceded by 265's closing `CONDITIONAL.\r\n\r\n`.
  - This equals `appH-spliced-r1.tex`.
- **Certificate, re-run out of repo.** pdflatex/bibtex/pdflatex/pdflatex rc = [0, 0, 0, 0]; 0 undefined, 0 multiply defined; 0 Overfull; 625 pages; probe found 1; diff-check control FIRED; CERT PASS.
- **Independent re-derivations (my scripts are in `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk266\`):**
  - **CHM moment (different method).** I used S²(a)×ℝ, which has anisotropic Ricci, in explicit ambient coordinates rather than RNC, with a non-radial X. Sympy series in ℓ:
    - the ℓ⁴ coefficient is 4πX₀/15;
    - the ℓ⁵ and ℓ⁷ coefficients are exactly 0;
    - the ℓ⁶ coefficient is 4π(−X₀ + 3a²c₃ − 3ac₅)/(315a²). This equals my analytic RNC prediction (4π/105)ℓ⁶(½ΔX − (R/6)X₀) with R = 2/a².

    So the remainder starts at ℓ⁶, and the odd orders vanish by parity under x → −x. The ζ normalisation agrees with the manuscript's own eq:xi-RNC at κ = 1, t = 0.
  - **First-law form.** 2π·(c/2π)·(4π/15)ℓ⁴δ𝔖_nn = c(4π/15)ℓ⁴δ𝔖_nn, which matches item 265 (L3621-3642).
  - **Sign.** Item 265's δA|_V = −(2π/15)ℓ⁴δR_Π comes from the 3-ball expansions, which I re-derived. In the Euclidean section the Gauss equation gives R_Π = −2Ein_nn, so the defect is +(4π/15)ℓ⁴δEin_nn. For a timelike normal, R_Π = +2G_nn, giving −(4π/15)ℓ⁴δG₀₀, which is the sign of ch07 eq:deltaA-G. So the sign does flip between the two readings, and the payload's "not treated here" is honest.
  - **(i) Vacuum family.** The fixed-algebra identity (L2207-2219) is the fixed-D part of the total ΛUV² change c·δA_G; the rest is the change of D. This is consistent with appH L4047-4067 (the area term as a variation of the algebra). The claim is correctly conditional on the local expansion, which is itself an assumption in item 257 (L2831).
  - **(ii) Displacement.** A Weyl displacement is a product of unitaries W_D ⊗ W_{D̄}, so S_D is unchanged for any state, not only Gaussian ones. I checked this on a truncated two-mode non-Gaussian state: S = 0.76009018654954 before and after. Off-default runs of the pack:
    - N = 30, k = 5, β = 1: G1 relative difference 3.8e-11; tooth gives 1.0; dE = 0.670; squeeze dS = 0.871.
    - N = 16, k = 11, β = 0.7: relative difference 2.0e-9; dE = −5.49; squeeze dS = 0.966.
  - **(iii) Tree stress (independent implementation).** I wrote L as (det H)^{-1/4} tr H in the inverse-metric variable and differentiated symmetric components directly. The result matches −(2/ρ)(η − ¼G tr_Gη) on two random G = ωᵀω, with trace 0. ρ = |Pf ω| = (det G)^{1/4} was checked. On the off-default block (θ₁, θ₂) = (5/3, 2/7), constant δω with δPf = 0 gives δT_nn = 3166427/300, 3842337/250 and 149053/30, all nonzero, while G stays flat.
- **Labels.** eq:first-law, eq:first-law-zero, ass:EE and prop:ward (ch06) and eq:Smatrix (ch03) are each defined once. There are no new labels or citations and no bib change.

## Findings
- **F1 (major, required).**
  - **Location.** Payload sentence "In the form~\eqref{eq:first-law-zero} of Assumption~\ref{ass:EE}, stationarity … requires a term of the state …", and in (ii) "A term carried by \(\rho\) and the torsion … is therefore zero at first order; a balancing term …".
  - **Finding.** "Term" is ambiguous. In eq:first-law-zero, the state term is 2π∫ζ δ⟨T^op⟩. Candidate (ii) itself shows that about a nonzero mean the local energy, the stress-type term, changes at first order while δS_D = 0. Read as the stress term, "is therefore zero at first order" is false.
  - **Second problem.** eq:first-law-zero holds only "up to O(ℓ³)" (see F4), so as written it does not constrain an ℓ⁴ term. The requirement actually follows from eq:EE (δS_D = 0).
  - **Required action.** Anchor the requirement to ass:EE as a contribution to δS_D, and say in (ii) that the classical configuration contributes nothing to δS_D (snippet below).
- **F2 (minor, required).**
  - **Location.** "the terms odd in \(r\) integrate to zero".
  - **Finding.** r ≥ 0. The terms that vanish are those of odd degree in the normal coordinates (parity x → −x), for example x·∇X.
  - **Required action.** Change the wording (snippet below).
- **F3 (minor, required).**
  - **Location.** "do not derive the coefficient \(c\), whose value depends on Problem~F, or Assumption~\ref{ass:EE}."
  - **Finding.** This can be parsed as "depends on Problem F or on ass:EE".
  - **Required action.** Reorder the sentence (snippet below).
- **F4 (prior merged text; PRIOR-CLAIM-ERROR; not blocking for this package).**
  - **Location.** ch06 eq:HD-boost (L161), eq:first-law (L228), eq:first-law-zero (L246) and prop:ward (L399, "to first order in ℓ"); ch07 eq:deltaA-G (L192), eq:mass-identity (L217) and the proof at L269; appB L142.
  - **Finding.** With eq:xi-RNC (ξ ~ ℓ) and a slice volume ~ ℓ³, the leading terms ∫dΣ ξ T and δA/(4G) are O(ℓ⁴). The ch06 volume expansion at L104-107 confirms that orders are absolute. An additive "+O(ℓ³)" remainder is therefore larger than the terms it is meant to qualify. The ch07 L269 implication "the O(ℓ³) remainder cannot cancel it as ℓ→0" is invalid as written.
  - **Why it matters.** The repair is not just a typo fix. The true order of the remainder of the working formula has to be stated and justified. ch06 L52 already marks non-conformal matter as conjectural, and that is where corrections at the leading order can appear.
  - **Required action.** A separate researcher package that restates these orders, with any change to the ch07 proof reviewed on its own. No change belongs in this package beyond F1, which removes the payload's reliance on the bad remainder.
- **F5 (minor, proposal-level).** The proposal's open avenue 1 suggests "the item-264 full-measure cut evaluated about a nonconstant background" as a non-vacuum covariance change. Item 264 (L3534-3535, L3553-3554) records that this cut prepares the vacuum, and that its ΛUV² term is the locality-paragraph term. So it lies in candidate (i)'s class and is not an example. Avenue 1 also has to be scoped against ass:EE's "preserve the local vacuum character" (ch06 L80-82) and the "no arbitrary excited-state entropy" wording of ch06 L261-264.
- **F6 (minor, informational).** In `gaussian_first_law.py`, the numerical G2 "dS_D/ds = 0" is zero by construction, because the same Γ is used on both sides. The evidence for (ii) is analytic. The payload correctly claims the lattice check only for the energy change.
- **F7 (minor, optional).** G = −ω² has paired eigenvalues, so it ranges over a constrained set, and a "metric stress" depends on how the density is extended off that set. The payload fixes the extension by writing the density as (det G)^{1/4}G^{μν}η_{μν}, a function of G alone, and says "defined as for" T^op, so the statement is correct for the object it defines. A clause such as "as a function of \(G\) alone" would make this explicit.
- **Checked and correct:**
  - T^op is not identified with c𝔖/(2π); the payload says so explicitly.
  - No value of c appears, and the c = 2 versus c^sm = 0 fork stays out of the payload.
  - Nothing is stated for Dirac sectors.
  - The Euclidean/Lorentzian sign is left open honestly.
  - There is one closing status sentence and no process language.
  - Item 265's "no such term is computed here" stays true.

## Scope of what is established
- **Derived (established).**
  - The CHM moment lemma.
  - Displacement invariance of S_D.
  - The tree-density stress formula, its tracelessness and absence of derivatives, and its nonzero first-order change on constant δρ = 0 directions.
- **Programme-conditional** (item 265's class H1-H8 plus the two-jet qualifier; the local expansion; constant proper-time limits; ass:dictionary, ass:emergent-op and ass:lorentzian):
  - the first-law form of the defect;
  - the requirement on a compensating contribution to δS_D;
  - (i) within the vacuum family.
- **The no-go and its class (M2).** Inside item 265's class, with the local expansion holding for every background of the family and every ball, and c ≠ 0:
  - (i) the reduced states of the one-loop Gaussian vacua of the varied backgrounds have no ΛUV² term beyond c·δA_G;
  - (ii) Gaussian mean shifts at fixed covariance contribute nothing to δS_D;
  - (iii) the tree-density stress is not the compensator.

  Combined with item 265, this means that within this class ass:EE fails at order ΛUV²ℓ⁴ on the tested directions for the vacuum family. That is the reason I assign M2: it rules out the vacuum-family and classical-configuration readings of "the other terms of δS_D" that L3647-3648 leaves open (review-265-r2 relaxations 2 and 3). It is not a breakthrough. Problem B stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**, and no label change is proposed.
- **Open relaxations, ranked:**
  1. **The entropy of ass:EE is not the replica entropy of the doubled chart vacuum.** Item 257 explicitly does not identify the two (L2905-2906). A matrix-algebra subsystem, such as the Jordan cut or its fixed-G-separation MI area term (paragraph at L3285), taken about nonconstant backgrounds would sidestep the premise of (i). This is positive-aimed and touches A.
  2. **Replica/state selection** (fixed-state versus smooth reading, L4173-4176). It changes c, and at (6,2) it needs the Dirac extension of item 257. Note that c = 0 removes the area term at ΛUV² as well as the defect, so it is F-coupled.
  3. **A first-order covariance change outside the vacuum family.** It must be reconciled with def:allowed and ch06 L261-264. The item-264 cut is not such a change (F5).
  4. **Configuration-dependent proper-time limits** (F/N-gated; item 257 L2875-2892).
  5. **H4, the induced ΛUV² source** (F-gated; zero at (6,2)).
  6. **The Lorentzian section** (H2). This fixes the sign only.
  7. **The two-jet extension.** This only firms up the obstruction.
- **Advisory note (pathfinder claim; does not affect the verdict).** I agree that at (N_s, n_D) = (6, 2), N_tot = 0 and κ_X = 0. So the weighted a₁ vanishes pointwise (L4191, L4197): there is no ρR[g_ρ] or ρ²X term of order ΛUV² in the induced action. L4203 shows such terms return only with bosonic/fermionic mass splittings, which this class lacks. Their coefficients (c_T, content, limits) are Problem F's sector computation, so this is F-gated and a change to the background equation (H4), not a cover-side computation. Two qualifications:
  - The vanishing is specific to that content. For other content c_T ≠ 0 (for example c_T = N_s/6 − 11/3 at n_D = 0, α = 1), and item 265's defect is stated for general c.
  - Even at (6,2), the fixed-state replica keeps c_A = 2, so the defect stays without a one-loop source there. That relies on extending item 257 to Dirac sectors, which has not been shown.

## Recommended disposition
Revise: apply F1-F3 only, regenerate the payload, re-run every guard and control and the certificate, and recompute INS and POST against PRE 6f43d091… (anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, count 1, L3663). Re-wrap within the margin. No integrator action on r1. For reference, the r1 pins verify (INS 63db5e44…/4,290 B, POST 04a0ef2a…/1,524,858 B), but r1 is not approved. Route F4 to the researcher and the author as a separate item; M3 is raised for it.

## Corrected snippet (no new physics; no extra assumptions)
- F2:
  - Replace: `(Riemann normal coordinates; the terms odd in \(r\) integrate to zero, and`
  - With: `(Riemann normal coordinates; the terms of odd degree in these coordinates integrate to zero, and`
- F1a:
  - Replace: `In the form~\eqref{eq:first-law-zero} of Assumption~\ref{ass:EE}, stationarity on these balls at this order requires a term of the state whose first-order change cancels this integral for every \(p\) and \(n\).`
  - With: `Under Assumption~\ref{ass:EE}, stationarity on these balls at this order therefore requires a further first-order contribution of the state to \(\delta S_D\) that cancels this integral for every \(p\) and \(n\).`
- F1b:
  - Replace: `A term carried by \(\rho\) and the torsion as a classical configuration of the fluctuations is therefore zero at first order; a balancing term requires a change of the covariance.`
  - With: `Where \(\rho\) and the torsion are carried as a classical configuration of the fluctuations, their first-order change therefore contributes nothing to \(\delta S_D\), although their local energy changes; a balancing contribution requires a change of the covariance.`
- F3:
  - Replace: `and do not derive the coefficient \(c\), whose value depends on Problem~F, or Assumption~\ref{ass:EE}.`
  - With: `and do not derive Assumption~\ref{ass:EE} or the coefficient \(c\), whose value depends on Problem~F.`
