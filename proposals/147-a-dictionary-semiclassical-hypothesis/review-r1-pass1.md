VERDICT: ACCEPT WITH REQUIRED REVISIONS (PROVISIONAL, pass 1) | MILESTONE: M5 | FLAGS: none | PROGRESS: first | OPEN: 0/3

## Verdict
The mathematics holds: N1 is correct within its stated hypotheses, and I re-derived the rescaling claim and checked it independently on quartic symbols. The mechanics also reproduce exactly. Three things still need fixing: N1 has two hidden hypotheses, the framing of the "inconsistency" leaves out a third reading, and one sentence in E6 can be read as closure. The verdict stays provisional until the pass-2 full scan under rule 3(c).

## Source reading
Digest plus targeted reads. This is not a full scan; that is deferred to pass 2.
- **Tree state.** HEAD is b423d32, and `make_digest.py --check` printed DIGEST CURRENT.
- **Live pins re-hashed and matching.** ch03 97f4fd9c3ea6…, 38011 B. appH d442e4e23f46…, 971672 B.
- **Read in full:**
  - ch03 L50-170, L205-225, L300-420, L870-919;
  - appH L1-217 (all of sec:status-A), L1945-1953, L3536-3578, and the L708/L743 sentences;
  - ch04 L220-235; ch06 L118-135;
  - ch17 L374-400 and L665-710;
  - ass:emergent-op (ch08 L285-310);
  - MILESTONE.md triggers; ledger tail; adversary report L40-66.
- **New since the snapshot:** `proposals/148-b-h8-relational-edge-sector/` is now untracked in the tree.

## Claim under review
- **E1:** reword the hypothesis clause of ass:dictionary to the semiclassical reading.
- **E2:** add a reading paragraph containing N1, the one-point-value manifold, noncentral Θ, and the statement that the matrix-built chart is not identified with emergent spacetime.
- **E3-E5:** re-word the three appH "commutative form / commutative condensate" clauses.
- **E6:** add an appH paragraph placing the rank-4 A_{4,12} point in the hypothesis class.

Target: Problem A. Verbatim from the problem-ledger appendix: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Chapter 17: "OPEN; CRITICAL PATH for the matrix-derived label." No label change is proposed.

## Checks performed
1. **N1, re-derived.**
   - Setting: X_μ = x_μ⊗1 + A_μ and Φ in C(M)⊗M_n, all acting by multiplication. Then [X_μ, φ1] = 0.
   - With the left action of eq:Dmu-Phi, φ = 1 gives iΘ(−iA) = ΘA = 0. General φ then gives Θ_{μν}∂^νφ = 0.
   - Taking local linear φ, or working order by order in Θ (which removes Θ∂Θ-type corrections), gives Θ(x) = 0. This holds even when Θ is internal-matrix valued.
   - The Bopp form x + (i/2)Θ∂ lies outside the class, as claimed.
   - Two hypotheses are used but not stated:
     - (a) eq:dictionary holds for every field configuration in a class containing φδ^I_A;
     - (b) "↔" is read as an equality, order by order in Θ.
   - Without (a), N1 only gives Θ_{μν}D^νΦ = 0 for the one field. That still kills the kinetic transfer, but it does not give Θ = 0.
   - So N1 is a theorem about one reading, not about the literal text. "To leading order" in the printed clause already admits a semiclassical reading.
2. **Two-readings audit, site by site.**
   - The ch03 remark and exercise, appH L120 and L1951 all use the Moyal setting. L1951 writes X̂ = x𝕀 + ΘA(x) under ⋆, so under the strict reading it would be out of class.
   - ch04 L228-229 is only weak support: it is compatible with any semiclassical reading.
   - ch06 L128-131 and ch03 L68-70 ("eigenvalue data of a complete commuting subset") are the only loci that lean toward the strict, spectral reading.
   - The audit misses a third reading, R1: semiclassical with a c-number Θ. Support for R1: def:matrix-coords (ch03 L111-113: "the notes treat the leading infrared analysis with a \(c\)-number \(\Theta^{\mu\nu}\)"), the constant-Θ titles of the remark, and the remark's own exclusion of "nonconstant Θ".
   - Under R1, appH L162 ("not of the commutative form") is correct as written, because the A_{4,12} Θ is noncentral. Only the L208 contrast reads oddly.
   - See F1.
3. **Rank-4 rescaling, re-derived and independently checked.**
   - In (u, p) = (ℓζ, p): x₀ = −u·p, x₁ = u₁p₂ − u₂p₁, x₂ = −u₁, x₃ = −u₂, all ℓ-independent, and [u, p] = iℓ.
   - The Moyal bidifferential scales as ∂_ζ = ℓ∂_u, so W₁(F) = W_ℓ(F̃) exactly.
   - Because the chart is ℓ-independent and bijective on u ≠ 0, fixed x means fixed (u, p), and the ℓ-expansion is the ħ = ℓ Moyal series.
   - My script compared the ζ-Weyl and u-Weyl commutators on three quartic symbol pairs. It found agreement, commutator ℓ-powers {1,3,5,(7)} (odd only), a linear term equal to i{f,g}, a nonzero ℓ³ term, f⋆g − fg = O(ℓ), the exact coordinate identity for quartic f, and {x_k, x_l} = c_kl^m x_m.
   - The script is `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\85305feb-23dc-4881-b6d7-983e17b6e62d\scratchpad\gk147.py`; it printed ALL OK.
   - ℓ → 0 runs along a family of exact stationary points, since the equation is homogeneous.
   - Against items 142, 143 and 145, the four data are re-assemblies of integrated content (L170-174 Q_{α,n}; L182 exact coordinate identity; L196-204 s/r_*). "Coordinate part only" is honest: it is the same kinematic identity as rem:ch3-moyal-check, now at noncentral Θ. One caveat: the quadratic-symbol requirement is recorded as an input at L188, while E6 says "fixed by" (F3).
4. **E1-E6.**
   - E1 does not weaken any critical-path requirement. It widens the hypothesis to noncentral Θ, so the assumption asserts more and completion item 1 becomes no easier.
   - The "one-point values" chart narrows the construction only nominally, because spectral charts are not jointly defined for noncommuting X.
   - Emergence is preserved. The manifold is built from states, carries no metric, and its identification with emergent spacetime is left outside the assumption. That matches appH L708/L743 (identification via ass:emergent-op) and is compatible with 061 L3547-3548 (∂M "available only through" the dictionary, a necessary condition).
   - No status, priority or completion label is touched; I verified this in the diff of both spliced files.
   - The downstream consumers (ch04 vierbein, ch08, appH B/F) use the conclusion, not the hypothesis. The pass-2 scan must confirm this.
5. **Adversary items.**
   - A-3: correct. Θ₀₁ = Θ₂₃ = 0, no block form, no transfer claimed.
   - A-4: correct. No cut and no M are supplied.
   - A-5: correctly not engaged.
   - A-6: the answer holds for L708/L743. Proposal 148 now exists, so its wedge sentence must be checked against E2.
6. **Mechanics.**
   - s147 rc = 0, output byte-identical to `.out` (12/12 checks pass, 4/4 controls fire).
   - payload_kit selftest PASS.
   - Generator re-run gives output identical to `mk_payload_147_r1.out`, including the escape-survival checks. POST hashes: ch03 4f3de8c2…/39549 B, appH 425f390e…/973521 B. Payloads: 58455c7f…/1494 B and 7865d309…/1709 B.
   - Fresh out-of-repo cert: CERT PASS, rc [0,0,0,0], 0 undefined or multiply defined, 0 Overfull hbox, 477 pp, probes 1/1/2, diff-check control FIRED.
   - Both payloads are ASCII and CRLF with no BOM. No process language. The diff touches only E1-E6.

## Findings
- **F1, major.** Location: proposal §Result 2, Options, Recommendation, M3 note; E2 framing.
  - Finding: the "two readings, inconsistent" framing leaves out R1 (semiclassical, c-number Θ), which def:matrix-coords L111-113 states explicitly. Under R1, L162 and L174 are correct.
  - Consequence: the real structural decision is to extend the hypothesis class to noncentral Θ, which def:matrix-coords already allows. It is not resolving a contradiction, and the "5 loci versus 3" count is not evidence for R2 over R1.
  - Required action: recast the decision record with R1 as an explicit option and O1 as an extension. The E1-E6 text can stay largely as it is.
- **F2, major.** Location: E2 sentences 2-3; proposal N1.
  - Finding: hypotheses (a) and (b) from check 1 are used but not stated.
  - Required action: smallest correction is "Equation~\eqref{eq:dictionary}, read as an equality order by order in \(\Theta\) for every field configuration, applied to \(\mathbb{I}\) and to \(\phi\,\mathbb{I}\) …".
- **F3, major.** Location: E6, first and third sentences.
  - Finding: "supply … the four data that Section~\ref{sec:ch17-coeff} asks of a derivation" invites a closure-by-scope reading on a critical-path problem. Separately, "fixed by the quadratic-symbol requirement" hides that the requirement is an input (appH L188).
  - Required action: change to "exhibit … the four data listed in Section~\ref{sec:ch17-coeff}". Add "with the quadratic-symbol requirement as an input". Mirror the remark's phrasing: "a coordinate-background kinematic identity at a nonconstant, noncentral bivector".
- **F4, minor.** Location: E2 ("have this form").
  - Finding: for the rank-4 point this holds only on Ω. Off Ω, Θ = 0, and non-Gaussian or mixed states reach x₂ = x₃ = 0.
  - Required action: add "on \(\Omega\)". Optionally qualify E3 with "in the reading recorded after the statement of the assumption".
- **F5, minor.** Location: E1.
  - Finding: "quantizations \(x^\mu\mathbb{I}\) of commutative coordinates" uses one symbol for both the function and its quantization. This matches the usage at L1951, so it is optional; "quantizations of commutative coordinates \(x^\mu\), times \(\mathbb{I}\)" would be clearer.
- **F6, minor.** Location: ch03 L337-341 ("from the spectra of \(\hat X^\mu\), a commutative manifold") and L68-70.
  - Finding: after E2, these describe the derivation target with a different construction (spectra rather than one-point values of states).
  - Required action: re-word L338 in this package, or record it for the author alongside ch06 L128-131.
- **F7, minor.** Location: s147 control 4.
  - Finding: control 4 tests diag(1,2)Φ − ΦN, which is not a commutator, so it does not test the N1 zero-test. R4(c) also tests only one pair of symbols; my quartic run covers that gap.

## Scope of what is established
- **Established:**
  - N1, under hypotheses (a) and (b);
  - the ℓ-independence of the chart in (ℓζ, p), with its consequences: a formal ℓ-series, odd commutator powers, and the commutative limit ℓ → 0 at fixed x on Ω;
  - that the manuscript text admits at least three readings of the hypothesis.
- **Conditional on adopting R2:** rank-4 membership in the hypothesis class, for the coordinate part only, with quadratic-symbol Q as an input.
- **Not derived:** Φ^I_A, its connection, the kinetic sign, fluctuations, selection, the Lorentzian contraction, the modular Missing step.
- Problem A stays OPEN and PROGRAMME CONDITIONAL. This is not a breakthrough.
- **Avenues, ranked:**
  1. Does the L1951 left-action incompatibility persist at noncentral Θ on A_{4,12}? This relaxes L1951's constant-Θ hypothesis.
  2. A matrix-side criterion replacing the quadratic-symbol input.
  3. Fluctuations about the rank-4 background with per-order error.

## Recommended disposition
Revise F1-F3 (F4-F7 minor). The verdict is provisional until the pass-2 scan. M5 holds: this changes the core hypothesis clause of a load-bearing assumption. Not M2, because no route the manuscript keeps open depends on the strict reading. Not M3, because L162, L174 and L208 are not demonstrably false under the current text (R1).

## Pass-2 full-scan targets
- **Every `\ref{ass:dictionary}` site** (21 appH, 7 ch03, 1 ch05, 4 ch06, 1 ch07, 6 ch16, 8 ch17, 1 ch18). For each, determine whether it assumes the strict, R1 (central Θ) or R2 reading.
- **ch03:** L60-120 (eigenvalue data; c-number Θ in def:matrix-coords), L334-345, L872-885, L905-919.
- **ch04 in full:** commutative manifold, SW map at constant Θ, vierbein on x.
- **ch06:** L118-135 and sec:ch6-replica (spectral projections "after the dictionary").
- **ch08:** around ass:emergent-op.
- **ch14:** Weyl map / star-product premises (constant Θ?).
- **ch16, ch18:** the dictionary falsifiers and the epilogue.
- **ch17:** L373-400 and L640-720.
- **appH:**
  - all of sec:status-A;
  - L629, L708, L743 (wedge / Poisson-limit chart);
  - L1835-1953;
  - L2206-2261;
  - sec:status-D (the A_{4,12} record);
  - sec:status-F;
  - L3358, L3536-3578 (061), L3654, L3969, L4316-4319.
- **Appendices A-G and I-L:** any "condensate phase", "commutative limit" or "c-number Θ" premise (appB L152 and appL L43 were judged by line only).
- **Grep sweep:** `c-number|central|noncentral|semiclassical|Poisson limit|eigenvalue|spectral|condensate phase|commutative`.
- **Cross-chain:** `proposals/148-b-h8-relational-edge-sector/` payload wedge sentence against E2 (A-6).

## Corrected snippet
No new physics and no extra assumptions are needed.
- E2, sentence 3: "Equation~\eqref{eq:dictionary}, read as an equality order by order in \(\Theta\) for every field configuration, applied to \(\mathbb{I}\) and to \(\phi\,\mathbb{I}\) then requires …"
- E2: "… and the noncentral rank-\(4\) stationary point of Appendix~\ref{app:status}, on \(\Omega\), have this form."
- E6, sentence 1: "… the paragraphs above exhibit, for the coordinate part of Equation~\eqref{eq:dictionary} at a nonconstant and noncentral bivector, the four data listed in Section~\ref{sec:ch17-coeff}."
- E6, sentence 3: "… the map \(Q\) of a Weyl pair, fixed, with the quadratic-symbol requirement as an input, up to the family \(Q_{\alpha,n}\) …"
