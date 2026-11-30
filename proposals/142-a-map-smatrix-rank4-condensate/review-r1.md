VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics is correct and I reproduced all of it independently, including at off-default parameters. The mechanics are clean: the hash pins match, CERT PASS reproduced, and there are no overfull boxes. One headline sentence overclaims. It says the chart is "supplied by the matrices and not chosen", but nothing shows that the constant-Θ pair is unique. A small wording fix, plus a few minor precision fixes, is needed before acceptance.

## Source reading
- **Mode.** Digest + targeted reads for the mathematics, plus the mandatory 3(a) full scan for ordinal 68. The full-scan record is below.
- **Digest.** `make_digest --check` printed DIGEST CURRENT with dirty-chapters: yes (expected: 139/140 uncommitted). That check proves nothing on this tree, so I relied on live hashes instead.
- **Read in full today:**
  - appH L1-160 (all of `sec:status-A`, including 105/106/107/108 and the Missing step);
  - appH L905-934, L1755-1794 (the D-section paragraphs that cover commutant labels, the reflected form and "Bearing on", including the `A_{4,12}` record) and L3350-3358 (the cubic-term fuzzy sphere in `sec:status-F`);
  - ch03 L90-180 and L330-375 (`def:matrix-coords`, `eq:Smatrix`, `ass:dictionary`);
  - ch04 L316-333 (`ass:lorentzian`);
  - ch17 L375-394 and L645-716;
  - adversary-P-20261128-1705 F4-F6 in full.
- **Unreadable files:** none.

## Claim under review
- **Claim.** `eq:Smatrix` with C=0, no matter term and η has an exact noncentral Lie-type (`A_{4,12}`) stationary point on L²(R²). Its state-induced bivector has rank 4 on the open set Ω. The X_k are exact Weyl quantizations of quadratic symbols of a constant-Θ pair. That puts the configuration in both the 106 pullback class and the 108 noncentral class.
- **Side results:**
  - S is an ordering gauge;
  - the fuzzy sphere is stationary when C_ijk = iκε_ijk;
  - the reality condition on the cubic term;
  - finite-dimensional Hermitian realizations have a vanishing bivector;
  - a cubic term (u ≠ 0) destroys the background.
- **Original target.** ch17 L383-392: derive `eq:dict-again`, specifying the Hilbert space, Weyl map, continuum limit and per-order error.
- **Problem A** (appH L16-17, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Gating.** ch17 L674-676: "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." So A is upstream of B and F.
- **Labels.** No label change is proposed and none is warranted. Nothing in the package claims that A is closed.

## Checks performed

**Reproduction pack**
- Script hash matches (`908cb88b51e2b673`). I re-ran `s142_rank4_condensate.py`: rc 0, 55/55, and the output was byte-identical (sha256-16 `172834c3c7c682bb`).

**Independent re-derivation** (my own scripts in the scratchpad, not in the repo)
1. **Brackets and Hermiticity.**
   - All four `A_{4,12}` brackets hold, and Jacobi holds.
   - (ζ·∇)† = −ζ·∇ − 2, so E0 is anti-Hermitian.
   - The script's ad² values are ad_0² = P23, ad_1² = −P23 and ad_2² = ad_3² = 0.
   - Varying `eq:Smatrix` gives δS = Tr δX^λ(−g⁻²[X^ν,[X_λ,X_ν]] + ½C_{μνλ}[X^μ,X^ν]). The script's S3a confirms this.
   - Operator EOM residual on L²(R²) with ℓ symbolic:
     - time on E2 or E3, and Euclidean: residual 0;
     - time on E0: residual (0, 0, 2ℓ³ζ1ψ, 2ℓ³ζ2ψ);
     - time on E1: the negative of that.
   - A random O(3,1) element (exp of six generators, seed 7) times a permutation that puts time on E2 gives a residual of 2.6e-16.
2. **Noncentral commutator and rank.**
   - [X_k,X_l] = iℓ c_kl^m X_m.
   - Θ = ℓ c·x, Pf = ℓ²(x2² + x3²).
   - With time on E2, the complement of Ω is {x2 = x3 = 0}, which is spanned by the spatial labels 0 and 1.
   - The Lie–Poisson bivector is Schouten-closed by Jacobi.
   - Ω is connected with rank 4 everywhere, so it is a single open leaf.
3. **Weyl symbols and the chart.**
   - X0 = −ℓ·Sym(ζ·p), because ζ·p = Sym + i in two dimensions. X1 = ℓ(ζ1p2 − ζ2p1), X2 = −ℓζ1, X3 = −ℓζ2.
   - det J = −ℓ⁴|ζ|² (sympy).
   - The pullback JθJᵀ = Θ(x(y)) holds exactly, and Pf θ0 = −1, so the Pfaffians agree.
   - The inverse is rational and bijective onto Ω.
   - I checked the operator identities |ζ|²p1 = ζ1A + ζ2L and |ζ|²p2 = ζ2A − ζ1L by hand, with A = i − X0/ℓ = ζ·p (left-ordered).
4. **S datum.**
   - The second-order Moyal term gives S_kl = ⅛ tr(H_k θ H_l θ) = ℓ² diag(½, −½, 0, 0). On linear F, G this is the 106 B2 formula, with N the Hessian of x(ζ,p).
   - Independent operator check with symbolic width s (off-default), centre and momentum: ⟨X0²⟩ − E_W[x0²] = ℓ²/2 and ⟨X1²⟩ − E_W[x1²] = −ℓ²/2.
   - T = id − ½S∂∂ removes S. I checked this by hand.
5. **Fuzzy sphere.** The cubic term contributes −καX_i and the double commutator −2α²X_i, so α = κg²/2.
   - Off-default checks: j = 7/2 and 5, (κ, g, t) = (−1.7, 0.6, 2.2) and (0.37, 2.5, −1.0). Residuals are ≤ 6e-15; the 5%-off control gives 3e-2 to 1.4e-1.
   - This agrees with the merged appH L3355 (`sec:status-F`): C = i c3 ε/g² and "stationary at χ = c3/2", i.e. κ = c3/g².
6. **Reality.** For Hermitian A, B, C, Tr([A,B]C) is purely imaginary (numerically −26.5i). So the cubic term is real for all Hermitian X iff C_[μνλ] is imaginary.
7. **Bounds.**
   - In the label basis, the εu cubic contribution on `A_{4,12}` forces u = 0.
   - dim Der = 4 and the centre is trivial, so all derivations are inner.
   - Finite dimension: σ_min(ad_K − 1) = 1 for anti-Hermitian K (n = 3, 9), so E2 = E3 = 0.

**Mechanics**
- `payload_kit selftest`: PASS (19 controls).
- Anchor: occurs exactly once, preceded by CRLF CRLF.
- Splice: my own `pre.replace(anchor, payload+anchor)` is byte-identical to `appH-spliced-r1.tex` (sha1 98b7c40e…, 938,131 B).
- PRE pin eb0d2f84… / 932,248 B, re-hashed at the start and end of the review: no drift.
- Payload: 5,883 B, 18 CRLF, 0 bare LF, 0 non-ASCII, 0 control bytes, ends CRLF CRLF.
- The md code block equals the payload.
- My own `payload_kit cert` (out of repo): rc [0,0,0,0], 0 undefined, Overfull 0 (max 0.000pt), probe 1, diff-check control FIRED, CERT PASS.
- No process language; no status or priority tokens.
- `eq:dictionary` and `ass:dictionary` are untouched (insertion only). There are no new labels and 0 duplicates among 598.

**Citation**
- `citecheck Chatzistavrakidis2011`: VERIFIED.
- I read the arXiv:1108.1107 body directly. p.5, eq. (14) gives `A_{4,12}` as [X1,X3] = iX1, [X2,X3] = iX2, [X1,X4] = −iX2, [X2,X4] = iX1, and states it is the only 4-dimensional solution. I re-derived that the appH L1790 map (X1..X4 = i(E2, E3, −E0, E1)) reproduces all four brackets.
- p.9: for `A_{4,12}` "the method we follow here cannot be applied", so the paper gives no Hermitian representation for it. The L²(R²) realization is therefore not attributed to that source, and the payload cites the paper only for the label. **The citation is verified for the claim it carries**, so the proposal's "not independently verified" caveat can be removed.

**Adversary cross-check**
- **F4.** It binds only finite-dimensional Hermitian Lie-type condensates and explicitly leaves infinite-dimensional representations untouched. The proposal's rank-0 finite-dimensional statement is consistent with F4 and sharper than it.
- **F5.** For this instance, one configuration hosts both the central pair (ζ,p) and the state-induced Lie-type bivector, and the map between them is explicit. Because Θ is linear, the state-induced bivector at ω equals the pulled-back bivector at y = ω(X). F5's smallest test is answered at N = ∞ for this instance only.
- **F6.** Confirmed for the linear-test-function datum.

## Findings

1. **Severity: major.**
   - **Location:** payload, sentence "There the local diffeomorphism is the inverse of this map, supplied by the matrices and not chosen."; proposal Result item 5.
   - **Finding:** The package shows existence: a Heisenberg pair (ζ,p) built from the X_k, in which the X_k are quadratic Weyl symbols. It does not show uniqueness. Other pairs in the same operator algebra exist, for example (ζ, p + ∇φ(ζ)), and they give other charts.
   - **Reason:** "Not chosen" implies that the quadratic-Weyl criterion singles the pair out. That is not shown, even up to affine symplectic maps (which would leave the Moyal product unchanged). Without uniqueness, the claim that this resolves 107's chart-selection gap is overstated.
   - **Required action:** Replace with: "There the local diffeomorphism is the inverse of this map, constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown." Make the matching edit in the proposal summary.
2. **Severity: minor.**
   - **Location:** "...vanishes only at \(u=0\), so the background requires \(C_{\mu\nu\lambda}=0\)" and "which needs \(C_{\mu\nu\lambda}=0\)".
   - **Finding:** Only C_[μνλ] enters, so what is required is u = 0, not C = 0.
   - **Required action:** Write "requires the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish".
3. **Severity: minor.**
   - **Location:** "which needs ... the Lorentzian contraction of Assumption~\ref{ass:lorentzian}".
   - **Finding:** This reads as if the background needs η. The Euclidean contraction also solves the equation (my check; appH L1790(iv) records the same). What η requires is the time index on E2 or E3.
   - **Required action:** Write "and, for the Lorentzian contraction of Assumption~\ref{ass:lorentzian}, the time index on \(E_2\) or \(E_3\)".
4. **Severity: minor.**
   - **Location:** "anti-Hermitian on the Schwartz space" together with "This is the nondegenerate case of the preceding paragraph".
   - **Finding:** The 108 paragraph assumes self-adjoint X^I. Each X_k generates a strongly continuous unitary group (dilation, rotation, or multiplication by e^{itζ_j}) that leaves the Schwartz space invariant. By the core theorem, each X_k is therefore essentially self-adjoint there. This is standard, but it is not stated.
   - **Required action:** Either add "and essentially self-adjoint there, each generating a one-parameter unitary group that leaves the Schwartz space invariant", or keep the formal wording and add "formally" to "nondegenerate case".
5. **Severity: minor.**
   - **Location:** "For Hermitian matrices the cubic term is real only when..."
   - **Required action:** Write "is real for all Hermitian matrices if and only if". This is consistent with merged L3355. **3(c) judgement:** this is a derived consequence, not a change to a definition, so 3(c) is not triggered. No merged claim is contradicted, so PRIOR-CLAIM-ERROR does not apply.
6. **Severity: minor (recommended, not blocking).**
   - **Location:** fuzzy-sphere sentence.
   - **Finding:** The stationary condition repeats appH L3355 (`sec:status-F`, χ = c3/2).
   - **Required action:** Add "as on the flux directions in Section~\ref{sec:status-F}".
   - **Also recommended:** after "the inverse of this map", add "(the leaf coordinates there being the one-point coordinates \(x\) here)". This avoids the x/y role clash with 106.
7. **Severity: minor (optional).**
   - **Finding:** With time on E2, [X_time, X_0] and [X_time, X_1] are nonzero, so the background has time–space noncommutativity. appH L615 records that the Bisognano–Wichmann step is unavailable there [GomisMehen2000].
   - **Required action:** Optionally add a clause to the not-shown list, since the Missing step is a modular identification.

## Scope of what is established

**Proved, as exact identities on the Schwartz space and in symbolic and finite-matrix form** (DERIVED within the class):
- the `A_{4,12}` stationary point of `eq:Smatrix` with C_[μνλ] = 0 and no matter term, under δ or under η with time on E2/E3;
- the noncentral commutator;
- the rank-4 Lie–Poisson bivector on Ω;
- Gaussian states reaching every point of Ω;
- the Weyl-symbol chart, with Jacobian, bijection and operator reconstruction;
- S = ℓ² diag(½, −½, 0, 0) on linear test functions, which is gauge-removable;
- the cubic-term fuzzy sphere;
- the reality criterion;
- the finite-dimensional vanishing.

**Conditional / input:** η and the time assignment (`ass:lorentzian`); the C_[μνλ] = 0 branch.

**Open:**
- selection by the matrix integral;
- regulated trace and domains;
- fluctuations;
- relation to the commutative condensate of `ass:dictionary`;
- metric or modular identification;
- uniqueness of the chart pair;
- invariant Θ² data;
- the Missing step.

**Classification:** PROGRAMME-CONDITIONAL. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. This is not a breakthrough: no critical-path step is derived. Its significance is that it supplies the first noncentral rank-4 instance in the book's own action, which removes the 108 caveat for one instance.

**Avenues, ranked:**
1. Fluctuation operator about this background: does [X_k, Φ] reproduce iΘDΦ with a derived connection for r ≫ ℓ? This is the direct test of `eq:dictionary`.
2. Uniqueness of the quadratic-Weyl Heisenberg pair. This decides whether the chart is truly selected.
3. Gauge-invariant Θ²/Θ³ data beyond linear tests on this chart.
4. Selection: regulated trace, Hessian sign, comparison with commuting/Moyal saddles.
5. Rank-4 Lie-type solutions with C ≠ 0 in other algebras.

## Recommended disposition
Revise: apply finding 1 (required) and findings 2-5 (wording only, no new physics), then integrate as ordinal 68. The integrator must re-anchor if item 141 lands first; the anchor lies in `sec:status-A`, disjoint from `sec:status-B`.

## Corrected snippet
No extra assumptions are needed. Replace in the payload:
- "supplied by the matrices and not chosen." → "constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown."
- "so the background requires \(C_{\mu\nu\lambda}=0\)." → "so the background requires the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish."
- "which needs \(C_{\mu\nu\lambda}=0\) and the Lorentzian contraction of Assumption~\ref{ass:lorentzian}." → "which needs the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish and, for the Lorentzian contraction of Assumption~\ref{ass:lorentzian}, the time index on \(E_2\) or \(E_3\)."
- "the cubic term is real only when" → "the cubic term is real for all Hermitian matrices if and only if".

Then re-run the generator and the cert, and re-pin INS/POST.

## Full-scan record (3(a), ordinal 68). Journals not written: read-only role, no write tools.
- **Tree:** branch local/gpu, HEAD 376c791. Manifest: 30 `chapters/*.tex`. appH live sha1 eb0d2f84326d / 932,248 B / 4,309 lines, identical at the start and end of the review: ZERO DRIFT. bib d9b11fc1 (dirty from 139/140; not a manifest file).
- **29 non-appH files:** `sha1sum -c` against the per-file values in proposals/137-b-ncone-dirac/out-gk137-scan-S3.txt gives 29/29 OK. They are byte-identical to the 2026-11-28 full-scan baseline, so they are covered by that prior full read plus byte identity, per the established protocol.
- **appH:** I diffed the live file against the 11-28 baseline blob (proposals/136-b-ncone-replica/appH-spliced-136-r2.tex, sha1 2ec9de7d8bfc / 917,766 B). Hunks: L561, L567-616, L1893, L1895, L2227, L3387, L3556, L3582, L3592 (items 137-140, 33,193 B). I read all of them in full today. All other appH bytes are identical to the baseline that the 11-28 S1-S3 passes read in full.
- **Result:** FULL SCAN COMPLETE in that sense. Every manifest file was read in full either today (the changed appH hunks and the targeted ranges above) or at a prior full read proven byte-identical today. I did not re-read the unchanged appH bytes or the 29 unchanged files today.
- **Status discipline:**
  - Status lines L16, L159, L623, L859, L1903, L2156, L3393, L3604, L3730, L3875, L4039 are unchanged in form.
  - The single "CLOSED CONDITIONALLY" is at L3404 (G mechanism, scoped as before).
  - ch17 is byte-identical, so `sec:ch17-done` still lists A, B, C, D1, E, F, G-derived, N; H/I/J are optional.
  - No label changes; 598 labels, 0 duplicates.
- **Collisions with item 142:** none.
  - The 108 sentence "do not exhibit a noncentral condensate of the matrix model of this book" stays true of its own instances.
  - L1790 (the `A_{4,12}` record) is consistent.
  - L3355 (cubic fuzzy sphere) is consistent, see finding 6.
  - L615 (time–space noncommutativity) is relevant, see finding 7.
  - The 137-140 hunks (B/D/F/G) do not interact with `sec:status-A`.
- **New book-level defects found in the changed hunks:** none.

Files: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/142-a-map-smatrix-rank4-condensate/proposal-r1.md`, `.../payload-r1.tex`, `.../appH-spliced-r1.tex`, `.../cert_142_r1.out`; my verification scripts are in `C:/Users/redgi/AppData/Local/Temp/claude/e183f96696156b12/85305feb-23dc-4881-b6d7-983e17b6e62d/scratchpad/gk/` (`gk142.py`, `gk142b.py`, `gk142c.py`).
