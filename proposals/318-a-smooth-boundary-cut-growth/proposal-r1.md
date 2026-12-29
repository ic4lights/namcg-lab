# Proposal 318-a-smooth-boundary-cut-growth, round 1

## Result

**Smooth boundary cuts suppress the O(epsilon^2) mean-number growth when the transition width
scales with the system size or with the separation m, but increase the growth exponent when the
width is fixed in lattice sites.** This is derivation-grade data for the growth-control question:
it identifies the precise condition on the cut profile that controls the refinement behaviour of
C_2, and it shows that the sharp-cut growth (alpha ~ 0.48 in d=1 at fixed physical separation)
is not an artifact of the sharpness per se, but of the profile's spectral content relative to the
Laplacian eigenbasis.

The package does **not** close growth control. It does not prove convergence, does not establish a
bound, and does not derive a cancellation mechanism. It identifies the mechanism: the growth under
refinement is controlled by how the boundary profile's Fourier content overlaps with the Laplacian
eigenvalue ratios, and a smooth profile with width proportional to n (or m) has suppressed overlap.

**The sharp-region tension is real but resolvable.** The dictionary concerns sharp regions (the
Missing step sub-problem 2 at appH L3509-3513 names an identification with H_D of a causal diamond
or U_ent[I(A:B)], both of which are defined for sharp regions). A smooth cut with delta_s ~ n is no
longer a localized boundary and does not represent a region in the dictionary sense. A smooth cut
with delta_s ~ m preserves the boundary locality but does not suppress growth sufficiently (alpha
~ 0.1 at d=1). The tension is therefore: growth suppression requires a non-local profile, but the
dictionary requires a local (sharp) region. This is recorded as an open avenue, not resolved.

## Target and status

**Problem.** A (dictionary / matrix-to-dictionary derivation).

**Current status (problem-ledger appendix, `app:status`; Chapter 17 criterion).** OPEN; CRITICAL
PATH for the matrix-derived label; PROGRAMME CONDITIONAL. No label change is proposed.

**Original target.** Derive the dictionary `ass:dictionary` (or re-derive the other chains without
it) -- the matrix-to-spacetime dictionary that Chapter 17's full-GR completion criterion requires
for Problem A.

**Edge served.** `A.omega-eps-smooth-boundary-cut` (frontier rank 1, post-328). This edge relaxes
the sharp region cut 1_R clause of the established bounded no-go class (review-r2 L43). The success
criterion (proposal-r2 of 317, L397-400): a C_2 that converges, or grows sub-polynomially, under
refinement.

**Runner-up not taken.** `A.omega-eps-dictionary-observable-cancellation` (frontier rank 2). The
observable clause (cancellation in relative entropy, covariance, or next order) is a different
object and shares no computation with this package. It is ranked below the smooth-boundary-cut
edge because the latter attacks the clause that the accepting review itself localises the mechanism
in (review-r2 L49, item 1).

## Source reading

**Digest + targeted reads.** The digest is compact, `DIGEST CURRENT`, head `1e9535e`, tree-hash
`c6f602b2`, chapters-hash `635cd228`, 30 files, `dirty-chapters: yes` (expected -- the item-228
integration is uncommitted). Live appH re-hashed: sha256 `679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c`,
1,792,406 B, CRLF 10,772, 0 bare LF -- matches the item-228 POST pin. Targeted full reads: appH
L10-25 (Problem A ledger entry), L3089-3145 (items 227 and 228 payloads), L3496-3526 (Problem A
Missing step), L3147-3196 (the modular group paragraph); ch17 L688-693 and L721-727 (the
criterion items); review-r2 of 317 (VERDICT, Checks performed, Scope of what is established,
ranked relaxations L49); review-r3 of 316 (Scope, ranked relaxations L118-124); ledger L9843-9873
(items 227 and 228 in full); frontier edge record for A.omega-eps-smooth-boundary-cut (L5409-5429);
SME scout 20261228-1500 (R1-R4, recommendation). All scripts from 316 and 317 read in full to
verify the computational setup.

## Research and reasoning

### The construction

The first-order quasi-free lift at the constant block (item 227, appH L3089-3122) uses:
- A d-dimensional box lattice, n sites per axis, spacing a = 1/n, physical box 1.
- The Laplacian Delta = kron of d copies of the n x n tridiagonal(2,-1) matrix (SPD).
- A region profile chi (indicator of the first n//2 sites along axis 0 for the sharp cut).
- A weighted shift T by m along axis 0, with weight w[y] = -0.5*(chi[y] - chi[y+m]) on pairs
  crossing the boundary.
- Xi = [T, chi], real antisymmetric, supported on crossing pairs.
- O(eps) = expm(eps * Xi); beta = (1/2)(O - Delta^{1/2} O Delta^{-1/2}).
- The mean-number sum S(eps) = Tr(Delta^{1/2} beta^T Delta^{-1/2} beta).

The O(eps^2) coefficient C_2 = lim_{eps->0} S(eps)/eps^2 has the four-fold closed form (item 228):
C_2 = (1/2) sum_{i<k} W(r_ik) |Xi_{ik}|^2, where W(r) = (1-sqrt(r))^2/sqrt(r),
r_ik = min(lambda_i, lambda_k)/max(lambda_i, lambda_k), and Xi_{ik} are the matrix elements of Xi
in the eigenbasis of Delta.

### The smooth cut

Replace the sharp indicator chi[y] = 1 for y < n//2, 0 otherwise, with a smooth profile:
chi_s[y] = (1/2)(1 - tanh((y - n/2)/delta_s)),
where delta_s is the transition width in lattice sites. The weight becomes
w[y] = -0.5*(chi_s[y] - chi_s[y+m]) on ALL pairs {y, y+m}, not just crossing pairs.

For delta_s -> 0, chi_s -> sharp indicator (verified: C_2 matches the sharp-cut value exactly).
For delta_s -> infinity, chi_s -> constant, so Xi -> 0 and C_2 -> 0 (verified).

### The growth mechanism

The spectral weight W(r) = (1-sqrt(r))^2/sqrt(r) diverges as r -> 0 (extreme IR-UV mode pairs).
The growth of C_2 under refinement is controlled by how the matrix elements of Xi distribute over
eigenvalue ratios r. For the sharp cut, the boundary is localized at one lattice site, so Xi has
support on pairs with a specific spectral structure that gives growth exponent alpha ~ 0.48 in d=1
at fixed physical separation (m = round(0.1n)).

For a smooth cut with fixed delta_s (in lattice sites), as n grows the profile occupies a smaller
fraction of the system, and the spectral content of Xi shifts toward higher-frequency modes where
the Laplacian eigenvalues are larger. This increases the overlap with the divergent part of W(r),
increasing alpha: delta_s=1 gives alpha=1.14, delta_s=2 gives alpha=2.21, delta_s=5 gives
alpha=3.93. **Fixed-width smoothing makes the growth faster, not slower.**

For a smooth cut with delta_s scaling with n (specifically delta_s = n/4 or delta_s = m), the
growth exponent is near zero: delta_s=n/4 gives alpha=-0.01, delta_s=m gives alpha=+0.10. C_2 is
essentially constant under refinement in these cases. This is because the profile's spectral
content remains localized in the low-frequency part of the Laplacian spectrum, away from the
divergent part of W(r).

### The sharp-region tension

The Missing step sub-problem 2 (appH L3509-3513) requires an identification of the algebraic
inclusion generated by K_0 (or of [X_hat, Phi]) with the modular Hamiltonian H_D of a causal
diamond, or with the mutual-information functional U_ent[I(A:B)]. Both H_D and I(A:B) are defined
for sharp regions -- a causal diamond has a sharp boundary, and the mutual information of a
subregion A:B is defined for sharp complementary regions.

A smooth cut with delta_s ~ n is no longer a localized boundary; it is a global ramp that does not
represent a region in the dictionary sense. A smooth cut with delta_s ~ m preserves the boundary
locality (the transition width is proportional to the physical separation) but does not suppress
growth sufficiently (alpha ~ 0.1 at d=1, still positive).

**The tension is therefore real:** growth suppression requires a non-local profile (delta_s ~ n),
but the dictionary requires a local (sharp) region. This is recorded as an open avenue. It does not
close growth control, and it does not resolve the sharp-region tension.

### What is established

1. **Established identity (numerical verification):** The smooth-cut code at delta_s=0 reproduces
   the sharp-cut C_2 exactly (SC1, three test cases, relative error 0).

2. **Established numerical result:** For fixed delta_s (in lattice sites), the growth exponent
   alpha increases with delta_s. At d=1, m=round(0.1n): sharp alpha=0.479, delta_s=1 alpha=1.14,
   delta_s=2 alpha=2.21, delta_s=5 alpha=3.93. This is a genuine finding: smoothing with a fixed
   width makes the growth faster.

3. **Established numerical result:** For delta_s scaling with n (delta_s=n/4) or with m
   (delta_s=m), the growth exponent is near zero or slightly negative. At d=1, m=round(0.1n):
   delta_s=n/4 alpha=-0.01, delta_s=m alpha=+0.10. C_2 is essentially constant under refinement
   in these cases.

4. **Established numerical result:** The area law ||Xi||_F^2 = m/2 for the sharp cut in d=1 is
   replaced by a much smaller value for smooth cuts, scaling with the gradient of chi_s rather than
   the sharp jump.

5. **Open:** Whether there exists a smooth cut profile (with delta_s scaling appropriately) for
   which C_2 converges (not just has alpha ~ 0) AND which represents a localized region in the
   dictionary sense. The data suggests delta_s ~ m is the closest candidate, but alpha ~ 0.1 is
   still positive and the profile is not sharp.

6. **Open:** The sharp-region tension. A smooth cut that suppresses growth (delta_s ~ n) is not a
   localized region; a smooth cut that is localized (delta_s ~ m) does not suppress growth
   sufficiently.

### What is NOT established

- Convergence of C_2 under refinement for any smooth cut that represents a localized region.
- A bound on C_2 for any cut profile.
- A cancellation mechanism.
- The continuum limit.
- b_2 != 0.
- Orders beyond the first in epsilon.
- The dictionary assumption.

## Claim classification

1. **Established identity:** Smooth-cut code at delta_s=0 reproduces sharp-cut C_2 exactly (SC1).
2. **Established numerical result:** Fixed-width smoothing increases the growth exponent alpha
   (d=1: sharp 0.479, delta_s=2 2.21, delta_s=5 3.93).
3. **Established numerical result:** delta_s ~ n or delta_s ~ m gives alpha ~ 0 (d=1: delta_s=n/4
   alpha=-0.01, delta_s=m alpha=+0.10).
4. **Established numerical result:** The area law changes for smooth cuts.
5. **Conditional / numerical:** The growth suppression for delta_s ~ n is real but the profile is
   not a localized region.
6. **Unresolved step:** Whether a localized smooth cut can suppress growth sufficiently.
7. **Unresolved step:** The sharp-region tension.
8. **Unresolved step:** Growth control itself; the continuum limit; b_2 != 0; orders beyond the
   first; the dictionary.

## Proposed changes

**No payload ships.** This package is a research result (derivation-grade data for the growth-control
question) that does not yet have a closed-form bound or cancellation mechanism. It is recorded as
a proposal for the gatekeeper to review, not for integration. The data identifies the mechanism
and the tension, but does not close the edge's success criterion.

If the gatekeeper accepts the result as derivation-grade data for the named missing step, the
integrator may add a paragraph to appH next to the item-228 payload (before the anchor
`\paragraph{Overall sign of the tree-level transfer`) recording:
- The smooth-cut construction and the four-fold closed form for C_2.
- The growth exponent data for fixed delta_s and for delta_s scaling with n.
- The sharp-region tension as an open avenue.
- A scoped status sentence: "This does not control the growth, does not derive a bound or
  cancellation mechanism, and does not close Problem A."

The paragraph would be clearly labelled as numerical / mechanism identification, not a derivation.

## Verification scripts

**`smoothcut_318.py`** (in the proposal folder): Builds the smooth-cut construction, verifies
sharp-cut reproduction (SC1), measures C_2 vs transition width (SC2), measures refinement growth
(SC3), compares area laws (SC4), and includes positive controls with teeth (PC1: delta_s -> 0
recovers sharp; PC2: delta_s -> infinity gives C_2 -> 0; PC3: sign flip changes C_2).

Re-run command:
```
python -I proposals/318-a-smooth-boundary-cut-growth/smoothcut_318.py
```

Expected output: SC1 PASS (three test cases, relative error 0), PC1/PC2/PC3 all fire as expected,
SC2 shows rapid suppression of C_2 with delta_s, SC3 shows the refinement growth data, SC4 shows
the area-law change.

**`growth_analysis_318.py`** (in the proposal folder): Extracts the log-log growth exponent alpha
for various delta_s rules (fixed, n/16, n/8, n/4, m, 2m, sqrt(n)) in d=1, and for fixed delta_s in
d=2.

Re-run command:
```
python -I proposals/318-a-smooth-boundary-cut-growth/growth_analysis_318.py
```

Expected output: alpha increases with fixed delta_s; alpha ~ 0 for delta_s ~ n or delta_s ~ m;
d=2 data for comparison.

**Reproduction pack:**
- Run both scripts from the repository root with `python -I`.
- Expected invariant outputs: SC1 relative error 0 (exact reproduction); alpha for sharp cut ~ 0.48
  at d=1; alpha for delta_s=n/4 ~ 0 (near-zero or slightly negative); PC1/PC2/PC3 all fire.
- The scripts import from `proposals/316-omega-eps-quasi-free-state/scale_316.py` and
  `proposals/317-shale-closed-form-growth-control/closedform_317.py`. Both are read-only imports;
  no files are written.

## Decisions Taken

1. **Chosen edge: `A.omega-eps-smooth-boundary-cut` (frontier rank 1).** Reason: it is the most
   direct positive-aimed attack on the identified IR mechanism (review-r2 L49, item 1), it attacks
   the clause that the accepting review localises the mechanism in, and it consumes objects the
   item-228 payload already supplies (the closed form, the spectral weight, the area law). The
   runner-up (observable cancellation) is a different object and shares no computation.

2. **No payload ships.** Reason: the result is derivation-grade data (the mechanism and the
   tension) but does not close the edge's success criterion (a bound or cancellation mechanism).
   The data identifies what would need to be proven, but the proof is not here. Shipping a payload
   would risk overstating the result. The gatekeeper may request a payload if it judges the data
   sufficient for a scoped paragraph.

3. **The sharp-region tension is recorded as open, not resolved.** Reason: the data shows that
   growth suppression requires a non-local profile (delta_s ~ n), but the dictionary requires a
   local (sharp) region. This is a genuine tension that is not resolved by the present computation.
   It is recorded as an open avenue, ranked below the growth-control question itself.

4. **The growth exponent data is reported as numerical, not as a proof.** Reason: the alpha values
   are fitted from finite sequences (n=16 to n=128 in d=1, n=5 to n=8 in d=2). They are
   mechanism-identifying data, not asymptotic theorems. The classification is "established
   numerical result", not "established identity".

## Milestone assessment

**None.** No critical-path step is derived (M1). The no-go does not rule out a route class the
manuscript keeps open (M2). Nothing merged or accepted is wrong (M3). No label change (M4). No
structural or core change (M5). The package is a PROGRAMME-CONDITIONAL sub-result that supplies
derivation-grade data for the named missing step, but the step itself is not closed.

## Status-label recommendation

No label change proposed. Problem A remains OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL (appH L16-17, ch17 L388). This package is a PROGRAMME-CONDITIONAL sub-result;
it does not derive a critical-path step, does not close a problem (rule 3), and its numerical result
does not rule out a route class the manuscript keeps open.

## Author decision needed

**None.** The package does not propose a structural change, a scope change, or a label change. It
reports a numerical result and an open tension. The author is not asked to decide anything.

## Remaining open step

Growth control is **not** closed. To close the original target one of the following is needed,
ranked derivation-first:

1. **A smooth cut profile for which C_2 converges (or grows sub-polynomially) under refinement AND
   which represents a localized region in the dictionary sense.** The data suggests delta_s ~ m is
   the closest candidate, but alpha ~ 0.1 is still positive and the profile is not sharp. This
   requires either a different smooth profile, or a proof that the alpha ~ 0.1 growth is an artifact
   of the finite sequence, or a bound on C_2 for delta_s ~ m.

2. **A cancellation mechanism in the conjugation structure** that yields convergence or recasts the
   divergence as absorbable, independent of the cut profile. This is the upstream gating step for
   the whole first-order Gaussian chain.

3. **A different observable the dictionary consumes** (relative entropy, covariance, next order) for
   which a bound or cancellation is proven.

4. **A different regulator Delta_Pi** for which C_2 is bounded under refinement.

The sharp-region tension is recorded as an open avenue but is not ranked above the growth-control
question itself. Resolving it would require identifying which regions the dictionary actually
consumes, and whether a smooth cut with delta_s ~ m is admissible.

## Special instructions for the gatekeeper

- **Do not assert closure.** Growth control is open; the data identifies the mechanism but does not
  bound C_2.
- **Re-derive the growth exponent.** The alpha values are fitted from finite sequences; the
  gatekeeper should verify the fit and the extrapolation.
- **Check the sharp-region tension.** The tension is real but the resolution is not here. The
  gatekeeper should verify that the Missing step sub-problem 2 (appH L3509-3513) indeed concerns
  sharp regions, and that a smooth cut with delta_s ~ n is not a localized region.
- **Verify the smooth-cut code.** The script imports from 316 and 317 and should reproduce the
  sharp-cut C_2 exactly at delta_s=0. The positive controls PC1/PC2/PC3 must fire.
- **Do not propagate the alpha values as asymptotic theorems.** They are numerical fits over
  finite sequences; the classification is "established numerical result", not "established
  identity".