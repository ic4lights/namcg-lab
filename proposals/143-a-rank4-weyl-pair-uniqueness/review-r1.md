VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
I re-derived the classification independently and it is correct, and the mechanics reproduce exactly. One revision is required before acceptance: if the item-142 clause "is unique is not shown" stays in place, the integrated text will state something false. Four small precision fixes are also required.

## Source reading
Digest + targeted reads. `make_digest --check` printed DIGEST CURRENT. That check means little on this dirty tree, so I re-hashed the working-tree appH live: `3322fef563f10700472eb1b744383a8a743b02b5`, 946040 B, which matches the pin. Read in full:
- appH L13-172: all of `sec:status-A`, including the Ledger label, the 058/105/106/107/108/142 paragraphs and the Missing step;
- ch17 L370-396 (Problem A, `eq:dict-again`) and L660-682 (gating);
- ch03 L330-392 (`ass:dictionary`, start of `rem:ch3-moyal-check`);
- adversary-P-20261129-1605 L22-82 (A1-A7) and X1;
- the 142 review lines on uniqueness (r1 L97-99, r2, r3).

This was not a full scan, and none is triggered: ordinal 69 is not a scan ordinal, and neither the payload nor the required revision touches a definition, assumption, scope or status passage. There were no unreadable files.

## Claim under review
**Claim.** On the exact noncentral A_{4,12} stationary point of the item-142 paragraph, a "Weyl pair" is a canonical pair with two degrees of freedom in which every X_k is the Weyl quantization of a real polynomial of degree ≤ 2. The proposal claims:
1. **Exhaustion.** Every Weyl pair is U_{α,n} M (ζ,p) M^{-1} U_{α,n}^{-1}, with (α,n) ∈ ℝ×ℤ unique.
2. **Map fixed through order Θ².** The quantization map Q′ does not depend on M, and Q_{α,n} = Q exactly for f of degree ≤ 2 in (x_0,x_1). So S and the order-Θ² star product are fixed under the quadratic-symbol criterion.
3. **Θ³ difference.** At order Θ³ the maps differ by −(ℓ³/12) Re[(α−in)(∂_0−i∂_1)³] on cubics.

**Original target.** ch17 Problem A: derive `eq:dict-again`, specifying the Hilbert space, Weyl map, continuum limit and per-order error. The specific clause answered is the 142 sentence "whether the constant-Θ pair … is unique is not shown" (appH L162).

**Problem A ledger (appH L16-17), verbatim:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L378 agrees ("OPEN; CRITICAL PATH for the matrix-derived label"). Gating (ch17 L670-673): B and F are DERIVED only after A. No discrepancy.

## Checks performed
**Direct re-derivations (by hand, independent of the scripts):**
- **Claim 1 (the family).**
  - ζ·∇Λ = α and (ζ_2∂_1 − ζ_1∂_2)ϑ = −1. These give U^{-1}X_0U = X_0 − ℓα and U^{-1}X_1U = X_1 + ℓn.
  - At group level, U^{-1}D_tU = e^{iαt}D_t, so these hold as self-adjoint identities.
  - x(ζ, p−∇Λ) = x − δ, with δ = ℓ(−α, n, 0, 0). Confirmed.
- **R0 (irreducibility).**
  - The commutant of X_2, X_3 is L^∞(ζ).
  - Invariance under ℝ_+×SO(2), which acts transitively on ℝ²∖{0}, makes g constant a.e.
  - With H ≅ L²(ℝ²)⊗K, the commutant contains 1⊗B(K), so dim K = 1.
  - Schur gives the intertwiner up to a phase. Sound.
- **R1 (brackets).** The A_{4,12} relations hold at group level (dilation scaling e^{−ℓt}, rotation, commuting pairs). Exact metaplectic covariance for quadratic generators, plus injectivity of W, gives {q_k,q_l} = ℓc_kl^m q_m exactly, constants included. Sound, and it avoids domain issues.
- **R2 (rotation normal form).**
  - exp(2πA_1) = I in Sp(4,ℝ). By Jordan decomposition A_1 is semisimple with spectrum in iℤ.
  - The circle is compact, so it is conjugate into U(2) and then to s_1H_1 + s_2H_2.
  - The kernel part of the linear term would give a translation 2πw_k ≠ 0, so the linear term lies in the range of A_1 and can be removed.
  - Spectrum of W(s_1H_1 + s_2H_2 + c):
    - one or both s_j = 0, or equal signs: scalar or semibounded spectrum, so excluded;
    - opposite signs: the spectrum is gcd(a,b)ℤ + const, so gcd = 1.
  - This correctly handles the (1,0) case that P5 cannot exclude.
- **R3 (a = b = 1).**
  - I recomputed {x_1, x_2 + ix_3} = −iℓ(x_2 + ix_3) and {x_0, x_2 + ix_3} = ℓ(x_2 + ix_3).
  - The degree-2 part of {q_0,q_1} = 0 gives {Q_0, aH_1 − bH_2} = 0.
  - For a ≠ b the eigenvalues ±ia, ±ib are distinct, so the centraliser in sp(4,ℝ) is span(H_1,H_2).
  - ad q_0 preserves E_{−i}, which is graded by degree because ad(q_1/ℓ) preserves degree. The linear part of q_0 lowers degree, so the spectrum is that of ad Q_0, which is skew for a U(2)-invariant inner product and hence imaginary.
  - The real eigenvalue ℓ ≠ 0 is therefore impossible. Sound.
- **R4 (linearity and normal form).**
  - For H_1 − H_2 the weights are z_1: i, z̄_1: −i, z_2: −i, z̄_2: i. Quadratic weights are therefore 0 and ±2i, so E_{−i} is linear (complex dimension 2).
  - q_2, q_3 are linear, independent (since X_2 and X_3 are not proportional) and in involution, so they form a Lagrangian pair and can be normalised to −ℓζ.
  - ∂_{p}q_0 = −ℓζ, so q_0 = x_0 + F(ζ) and q_1 = x_1 + G(ζ).
  - {q_0,q_1} = 0 gives dG_d = −∂_φF_d.
  - The stabiliser of ζ in affine Sp is p → p + ∇χ with χ quadratic: 5 parameters, which remove F_1 and F_2. Dimension count 7 − 5 = 2. F_0 and G_0 are invariant, and G_0 ∈ ℓℤ by the spectrum.
- **R5 (exhaustion).** If V^{-1}XV = M_T^{-1}U^{-1}XUM_T, then UM_TV^{-1} lies in the commutant, so it is a phase. Uniqueness of (α,n) follows from injectivity of W′ and the gauge invariance of F_0 and G_0. Sound.
- **Claim 3 (Q′ independent of M, exact through degree 2).**
  - Independence of M follows from exact metaplectic covariance.
  - The Weyl-kernel phase Λ(m + d/2) − Λ(m − d/2) is odd in d.
  - For symbols polynomial of degree ≤ 2 in p, the kernel is supported on the diagonal and the d³ terms annihilate δ^{(≤2)}. So conjugation is exactly the shift p → p − ∇Λ, which cancels +δ.
  - This holds for coefficients smooth in (x_2,x_3) on Ω, as differential operators on C_c^∞(ζ ≠ 0).
  - At fixed x, ∂³Λ|_{ζ=−x/ℓ} ∝ ℓ³/r³. For general f this is a formal series statement (finding F3).
- **Claim 4 (Θ³ difference).**
  - The Euler identity ζ_iζ_jζ_k∂_{ijk}Λ = E(E−1)(E−2)Λ = 2α gives D(x_0³) = −(1/24)·6ℓ³·2α = −ℓ³α/2.
  - The compact form gives −(ℓ³/12)·6α. They agree.
  - For x_1³ the compact form gives −ℓ³n/2. It agrees.
- **Star-product consequence.** The coboundary of D on (x_0, x_0²) equals −ℓ³α/2 ≠ 0, so the order-Θ³ products genuinely differ by a nontrivial equivalence.

**Independent script.** I wrote a different Weyl implementation, Kohn–Nirenberg Op_0(e^{−(i/2)∂_ζ·∂_p}F), in the session scratchpad (gk143.py). With α real of either sign and n an integer symbol, it confirms:
- W(x_k) = X_k and U^{-1}X_kU = X_k + δ_k for all four k;
- for the general cubic c_1x_0³ + c_2x_0²x_1 + c_3x_0x_1² + c_4x_1³, the difference is −ℓ³(αc_1 − αc_3 − nc_2 + nc_4)/2, which equals the compact form exactly;
- Q_δ = Q exactly for a degree-2 f with non-polynomial coefficients e^{x_2}/(x_2² + x_3²) and sin x_3;
- for x_0³x_2 (degree 4, not claimed) the difference is −αℓ³x_2/2, which is not constant. This is consistent with the claim being restricted to cubics.

**Reproduction pack.**
- `s143_weyl_pairs.py` re-run gives `SUMMARY pass=38 fail=0 controls_fired=9`, rc 0, byte-identical to `s143_weyl_pairs.out`.
- Off-default copy (α ∈ {−7.3, 1.9}, n ∈ {−4, 5}, ℓ ∈ {0.05, 3.7}, a different evaluation point): pass=38, 24/24 evaluations, 0 mismatches.
- Mutants (to test whether the checks have teeth):
  - wrong sign of the x_0³ constant: P7 has 60 of 225 mismatches (exactly the α ≠ 0 cases), FAIL;
  - 1/12 → 1/24 in the compact form: FAIL;
  - δ_1 sign flipped: 8 FAILs;
  - 1/24 → 1/12 in the conjugation formula: 3 P1 FAILs.

  The controls would catch a wrong claim.
- Caveat: P5's anti-Hermiticity test is basis-dependent and samples a single t. It is a check only; the analytic R3 argument above carries the claim.

**Mechanics.**
- `payload_kit.py selftest`: SELFTEST PASS (19 controls).
- The generator re-run reproduces PRE 3322fef5…/946040, INS c0ae7523…/4938 B with 12 CRLF, POST 351e4ae8…/950978, and the join OK.
- The anchor `\paragraph{Missing step.}\r\nAn error-controlled…` occurs exactly once.
- The payload is all CRLF (12 CRLF, 0 bare LF), ASCII, with no BOM.
- `spliced == pre[:i] + payload + pre[i:]`: True.
- The cert, re-run out of repo, reproduces the recorded output: CERT PASS, rc [0,0,0,0], 0 undefined or multiply defined, Overfull 0 (max 0.000pt), 467 pages, each probe found once, diff-check control FIRED.
- No process language, no new label, no citation. The only `\ref` is `ass:dictionary`, defined at ch03:346. No status words in the payload, and no label change.

**Literature.** None is cited. Stone–von Neumann, metaplectic covariance and the conjugacy of compact subgroups into U(2) are textbook facts, and I checked the arguments rather than citations.

**Adversary A1-A7 (named test targets).**
- A1: the switch is justified. The adversary's own P1 shows the bracket is exact for every Φ, so the fluctuation edge cannot fail on the relation.
- A2: the payload names the class (noncentral) and disclaims the commutative condensate.
- A3: no kinetic comparator is used.
- A4: no trace is used. The function space C_c^∞(ζ ≠ 0) is stated and is correctly chosen, because |ζ|^{iα} does not preserve the Schwartz space. The self-adjoint identities hold at group level (verified).
- A5: no Φ is used.
- A6: no loops are used.
- A7: the identities hold for all r. The only order statement is the formal ℓ³ order (see F3).

All seven answers are verified.

## Findings
1. **F1 (major): the item-142 clause becomes false once this paragraph is integrated.**
   - **Location:** appH L162, "whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown." (Decision D2 keeps it.)
   - **Finding:** The very next paragraph shows the pair is *not* unique and classifies all such pairs. The 142 sentence is an unscoped statement of fact, not a "this paragraph does not…" scope sentence, so integrating 143 makes it false. It also presupposes "the" pair.
   - **Reason:** The review method requires removing stale statements that an insertion creates. Because 143 settles the question, D2's "minimal change" is not the smallest *accurate* record. The edit is not a status, definition, assumption or scope passage.
   - **Required action:** Add a pinned one-occurrence replace op to the generator (snippet below). Recompute POST and the cert, and record both edits in the proposal.
2. **F2 (minor): the payload's R3 step skips the triangularity link.**
   - **Location:** payload ¶1, "If \(a\neq b\), the centralizer … has imaginary spectrum, so \(a=b=1\)".
   - **Finding:** The real eigenvalue belongs to {q_0,·}, not to its quadratic part. The proof needs the fact that the linear part lowers degree.
   - **Required action:** Insert the clause in the snippet below.
3. **F3 (minor): the O(ℓ³) claim is formal, not an exact operator identity.**
   - **Location:** payload ¶2, "The difference \(Q_{\alpha,n}-Q\) is of order \(\ell^3\) at fixed \(x\)", and the scope sentence "These are exact operator identities…".
   - **Finding:** For f that is non-polynomial in (x_0,x_1), W(f∘x) on C_c^∞(ζ ≠ 0) is not established. The Weyl kernel samples midpoints near ζ = 0, where f∘x need not be defined. The order-ℓ³ statement, and with it "the same order-Θ² part of the star product" for general f, is a formal series statement. The proposal itself says so in its A4 response.
   - **Required action:** Add "as a formal series in \(\ell\)" and list "a formal order count in \(\ell\)" among the scope items.
4. **F4 (minor): "lies in the operator algebra" says nothing here.**
   - **Location:** payload ¶2.
   - **Finding:** Because the X_k act irreducibly, the von Neumann algebra they generate is all of B(H), so the phrase carries no information. The informative fact is that U is a bounded function of X_2, X_3.
   - **Required action:** Write "is a bounded function of \(X_2\) and \(X_3\)".
5. **F5 (minor): "metaplectic operator" should cover affine maps.**
   - **Location:** payload ¶1, "for a metaplectic operator \(M\)".
   - **Finding:** The maps T are affine, and the gauge χ_1 is a Heisenberg translation.
   - **Required action:** Write "for an operator \(M\) implementing an affine symplectic map (a metaplectic operator times a Heisenberg translation)", or define the term once at the earlier mention.
6. **F6 (minor, optional): closer wording.**
   - **Location:** the closer.
   - **Finding:** The block has two text paragraphs, but the closer says "This paragraph". It also repeats the 142 closer verbatim on the adjacent block. Past practice tolerates this.
   - **Optional action:** Use "These two paragraphs therefore do not derive the dictionary assumption and do not close Problem~A.", adjusting the generator's closer token. Alternatively, leave it as is.
7. **F7 (trivial, non-manuscript): generator comments are stale.** The generator docstring names `mk_payload_142_r1.py`, and a comment mentions the "108 paragraph" where the assertion checks 142.

The mathematics has no blocking findings.

## Scope of what is established
- **Proved (established derivation, exact within the stated class).** For the A_{4,12} background of item 142, with Weyl pairs defined by two degrees of freedom and symbols of degree ≤ 2:
  - the Weyl pairs are exactly U_{α,n}M(ζ,p)M^{-1}U_{α,n}^{-1}, with (α,n) ∈ ℝ×ℤ unique;
  - Q′ does not depend on M;
  - Q_{α,n} = Q exactly on symbols of degree ≤ 2 in (x_0,x_1) with smooth (x_2,x_3) coefficients, as operators on C_c^∞(ζ ≠ 0);
  - on cubics the difference is the exact constant −(ℓ³/12)Re[(α−in)(∂_0−i∂_1)³f].
- **Formal.** Q_{α,n} − Q = O(ℓ³) at fixed x, so the order-Θ² star product (and S) is common to all Weyl pairs.
- **Input, not derived.** The "quadratic Weyl symbol" selection criterion.
- **Not established.** The criterion is not derived from the matrix integral. Nothing here bears on the commutative condensate of `ass:dictionary`, the trace, domains or fluctuations. Order-Θ³ data are not selected.
- **Classification and status.** PROGRAMME-CONDITIONAL sub-lemma. Problem A remains **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** The Missing step is untouched. This is not a breakthrough.
- **Open avenues the non-uniqueness at Θ³ leaves (ranked):**
  1. A matrix-side selection of (α,n): the regulated trace or action, or a covariance condition under the inner translations U. This would settle whether the Θ³ freedom is pure gauge.
  2. Θ²/Θ³ invariants posed modulo the classified (α,n) family.
  3. Relaxing the criterion to higher-degree symbols, or a criterion that is not symbol-based.
  4. A bridge from this noncentral class to the commutative class of `ass:dictionary`, which is the only route to the gating target.

## Recommended disposition
Revise (r2) with F1-F5 (F6 optional), then integrate. No full scan is needed for the revision.

## Corrected snippet
No new physics and no extra assumptions.

**F1 (appH L162, replace exactly once).**

Old:
`constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown.`

New:
`constructed from the matrices; the constant-\(\Theta\) pairs in which the \(\hat X_k\) are quadratic Weyl symbols are classified in the next paragraph.`

**F2 (payload ¶1).**

Old:
`and has imaginary spectrum, so \(a=b=1\) and \(c\in\mathbb Z\).`

New:
`and has imaginary spectrum; since the linear part of \(q_0\) lowers the polynomial degree, the eigenvalues of \(\{q_0,\cdot\,\}\) on that eigenspace are those of its quadratic part, so \(a=b=1\) and \(c\in\mathbb Z\).`

**F3 (payload ¶2).**
- "The difference \(Q_{\alpha,n}-Q\) is of order \(\ell^3\) at fixed \(x\)." becomes "As a formal series in \(\ell\) at fixed \(x\), the difference \(Q_{\alpha,n}-Q\) is of order \(\ell^3\)."
- In the scope sentence, "an exact classification within the stated class of pairs, and exact symbolic computations" becomes "an exact classification within the stated class of pairs, a formal order count in \(\ell\), and exact symbolic computations".

**F4.** "lies in the operator algebra and implements" becomes "is a bounded function of \(X_2\) and \(X_3\) and implements".

Files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/143-a-rank4-weyl-pair-uniqueness/proposal-r1.md
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/143-a-rank4-weyl-pair-uniqueness/payload-r1.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex (L162, L164)
- C:/Users/redgi/AppData/Local/Temp/claude/e183f96696156b12/85305feb-23dc-4881-b6d7-983e17b6e62d/scratchpad/gk143.py (independent check script)
