# Proposal 215-b-mixed-logorder-sigma-functional, round 2

## Result

The mathematical content is the r1 result, with its one sampled ingredient now verified symbolically for general jets.

**Finding 1 resolved by verification, not by a qualifier.** D[tau_Omega] = -D[R_ijij] now holds as an exact identity at a point of Sigma on a general radial block background. The check is exact symbolic arithmetic (sym215_r2.py):
- all eight background jet parameters F0, F1, b0, b3, b4, b33, b34, b44 are kept as symbols (only F0, b0 > 0 assumed);
- the identity is checked on a basis of the 56-dimensional space of second-order jets, at the point, of closed first-order directions with delta rho = 0;
- the data are linear in those jets, which is stated and also checked on a random combination.

This is the same kind of verification item 211 used for E_s and X. The same run also re-verifies the formulas for R_G, R_ijij, R_ii and R_Sigma as general-jet identities, and shows that the frame-transported and fixed matrix-index J give the same datum. Consequently:
- the completed and fixed-state functionals hold on every radial block background in the class (they no longer rest on a sampled relation);
- so do the (6,2) value -4Y/24pi and the contact split (+16A + 2Y, -16A + 2Y).

The τ identity is verified by computer algebra over general jets. It is not derived analytically by hand; Claim classification records this as C5.

With A = F'(0)F(0)^-3 Int delta a, Y = F(0)^-2 Int b Delta_perp delta omega_34 and Z = Int R_Sigma delta a (unchanged from r1):
- 24 pi Int D[sigma_per] = (4/5) N_tot A - (3/10) N_tot Y + (6 - N_s)/8 Z
- 24 pi Int D[sigma_cmp] = (16 kappa_X - (6/5) N_tot) A + (2 kappa_X - N_tot/20) Y - (6 - N_s)/16 Z
- 24 pi Int D[sigma_fs] = (4/5) N_tot A - ((3/10) N_tot + 2 n_D) Y + (6 - N_s)/8 Z

The positive identities are unchanged:
- at N_s = 6 the kappa_X datum Z cancels, in every replica and for every n_D;
- at (6,2) the periodic and completed functionals vanish identically, and the fixed-state functional is exactly the d-term -4Y/24pi;
- the two completion contacts each carry +2Y, with area parts +-16A that cancel.

**Finding 2, corrected independence statement.** (indep215_r2.py)
- For constant b: Y = Z = 0. Closedness gives Delta_perp delta omega_34 = d_3 d_4 - d_4 d_3, so Y = b F^-2 Int curl d = 0 for compact d_gamma; and R_Sigma = 0.
- For nonconstant b the three data are independent. In the construction, chi = d_3 v with v of compact support; equivalently Int chi dx^3 = 0 on every line. Then d_3 = 0 and d_4 = 2v, so d_gamma has compact support and the class is respected. The construction gives Y = -2 F^-2 Int v d_3 b, which is nonzero for a suitable compact v. If d_3 b vanishes identically, swap x^3 and x^4.

**Not established (unchanged):**
- stationarity of S_D;
- replica selection by the matrix state;
- the induced-action side of these data;
- H1, the connection-sector reduced density matrix along P-breaking directions;
- second order in t, non-radial backgrounds, Moyal corrections, the Lorentzian section and the emergent metric.

Everything stays conditional on Assumption dictionary and Assumption emergent-op. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Changes from r1

Review: review-r1.md (ACCEPT WITH REQUIRED REVISIONS, OPEN 0/2). Every finding is addressed below. The payload changes are exactly the four edits listed, made by edit215_r2.py: exactly-once byte replacements on payload_src_r1.tex, with backslashes built from bytes([92]). No other payload text changed (see payload_r1_r2.diff).

| Finding | Severity | Edit | Verification |
|---|---|---|---|
| 1: the τ relation was sampled but stated generally; the closing check sentence mixed derived and sampled formulas | major | (a) τ sentence: "exact arithmetic at the backgrounds stated below gives D[τ_Ω] = -D[R_ijij]" becomes "one has D[τ_Ω] = -D[R_ijij] at every point of Σ and on every radial block background". (b) Closing check sentence rewritten: "The pointwise formulas, including the one for τ_Ω, were checked in exact symbolic arithmetic at a point of Σ, with general jets of F and b, on a basis of the space of second-order jets at the point of closed first-order directions with δρ = 0, which has dimension 56; the data are linear in these jets, so the formulas hold for every such direction on every radial block background". The integrated display (∫D[τ_Ω] = 16A + 2Y) needs no qualifier because it is now general | **sym215_r2.py: the identity was proved symbolically on general jets (the preferred route), so the review's qualifier route was not needed.** SYM215-R2 PASS 24/0, 7 controls fired, 0 dead; off-default SYM_SEED=777 with 6 workers also PASS |
| 2: the independence sentence is false for constant b, and the construction leaves the compact-support class | major | Replaced by: "Since Δ_⊥δω_34 = ∂_3 d_4 - ∂_4 d_3 on Σ, constant b gives Y = 0, and also Z = 0 since then R_Σ = 0. For nonconstant b the three are independent: δω_34 = ψ + ½r²χ, with ψ, χ of compact support on Σ and ∫χ dx³ = 0 for every x⁴, so that χ = ∂_3 v with v of compact support, ... has δa = -2bψ, Δ_⊥δω_34 = 2χ, d_3 = 0 and d_4 = 2v, hence compact d_γ, and [display] Y = -2F(0)^-2 ∫_Σ v ∂_3 b d²x, which is nonzero for a suitable v, with x³ and x⁴ exchanged if ∂_3 b vanishes identically; so ..." The A/Z clause is kept | indep215_r2.py: INDEP215-R2 PASS 17/0, 5 controls fired. The construction was checked under the added condition, both pointwise (exact jets) and globally (exact integrals with C² compact bumps); Y = -8192/30625 ≠ 0 on a nonconstant b |
| 3: Y carriers omitted E_s | minor | "carried only by R_G, by R_ijij through W, and by τ_Ω" becomes "carried only by R_G (also through E_s, whose datum is ¼D[R_G] + ¼ ∂_γ ln b ∂_γ(δa/b²)), by R_ijij and by τ_Ω". The tangential term is the one in the item-211 formula for D[E_s] | sym-level: D[E_s] - ¼D[R_G] = tang/4 follows from the item-211 E_s formula (verify211_sym) and the R_G formula (sym215_r2 (R)). coeff215 is unchanged and gives Int D[E_s] = -4A + Y/2 + Z/8 |
| 4: "56" was attached to the infinite-dimensional direction space | minor | Merged into edit 1(b): "...on a basis of the space of second-order jets at the point of closed first-order directions with δρ = 0, which has dimension 56" | sym215_r2.py: the gauge-fixed parametrisation has 71 jet parameters, 15 of them solved by δρ = 0, leaving 56 free (printed on line 1 of the output); verify215_span.py also gives dim V = 56 |

The make215_r2.py guards confirm the edits were applied cleanly:
- replaced-wording guards: the six r1 phrases are absent from r2, and each injection control fires;
- per-command backslash deltas r1 -> r2 match the four edits exactly: 21 commands changed, 622 -> 712 backslashes, and the control fires on a dropped backslash;
- 32 content pins (8 new);
- no control bytes.

Diff of the payload source, r1 -> r2 (payload_r1_r2.diff; LF source):

```diff
@@DIFF@@
```

## Target and status

Unchanged from r1, re-checked against the live sources (appH sha1 36c529d76d2961804a2dba2e95457b0da177fa66 = PRE):
- **Problem:** B (replica Ward identity / entanglement equilibrium).
- **Ledger label, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17:** CRITICAL PATH; OPEN. The completion list is A, B, C, D1, E, F, G-derived, N, matching the dispatch; there is no discrepancy.
- **Original target (Missing step):** derive delta S_D = 0 for fixed-volume variations, including the tensor block, from the microscopic dynamics, together with the area term and its relation to the emergent metric.
- **Dependencies:**
  - Assumption dictionary and Assumption emergent-op;
  - the recorded replica densities of the content-dependence paragraph, including Equation (70) of Solodukhin2011 and the Dirac weights for n_D > 0.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED for Problem B.

## Source reading

Digest + targeted reads. The live appH was re-hashed: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B. It equals PRE, so no integration has moved the anchor.

Read for r2:
- review-r1.md in full;
- the item-211 paragraph in appH (POST/PRE L2816-2855), for the definition d_γ = Σ_i ∂_i δω_{iγ} on Σ, the closedness identity ∂_3 d_4 - ∂_4 d_3 = Δ_⊥δω_34, and the D[E_s] display with the tangential term;
- proposal 211's verify211_sym.py, as the template for the general-jet check.

Everything else is as recorded in proposal-r1.md "Source reading". No definition, assumption, scope or status passage is edited (the payload is insert-only), so no full scan is required.

## Research and reasoning

Steps 1-4, 6 and 8 of proposal-r1.md are unchanged and are not repeated: the first-order metric; D[R_G], D[R_ijij], D[R_Sigma] and D[R_ii] by hand; integration and the replica functionals (coeff215); edge, extrinsic and Kabat terms. The gatekeeper re-derived them in review-r1. Steps 5 and 7 are replaced below.

### Step 5 (r2): D[tau_Omega] = -D[R_ijij] as a general-jet identity

**Locality.** Every quantity in the formulas is a scalar at a point of Sigma. It uses at most two nested x-derivatives of omega, Theta or G there:
- the bundle curvature Omega = dB + [B, B] has B ~ G Theta dTheta;
- the Riemann tensor uses second derivatives of G.

Its value at the origin is therefore a rational function of the x-degree <= 2 jets of the background and of d varpi there (jet215.py; same argument as jet211.py). The only square roots are sqrt(det G_Sigma) = b0^2 and the unit-normal normalisation sqrt(det G^{ij}) = F0^-2, which use only F0, b0 > 0.

**Background generality.**
- F = F(r^2) contributes F0 = F(0) and F1 = F'(0); terms in r^4 have x-degree 4 and do not enter.
- b(x^3, x^4) contributes b0 and five derivatives up to second order.
- The six parameters other than F0 and b0 are real symbols of either sign.
- A translation in (x^3, x^4) preserves the radial block form and moves the origin to any point of Sigma.

So an identity at the origin with these eight symbols holds at every point of Sigma on every radial block background.

**Direction generality (gauge-fixed parametrisation).** The space of closed 2-form jets of x-degree <= 2 is d(cubic one-forms) and has dimension 140 - 69 = 71: the kernel is d of quartic functions modulo constants. Fix the gauge:
- varpi_1 = 0;
- varpi_2 contains only monomials with x^1;
- varpi_3 contains only monomials with x^1 or x^2;
- varpi_4 contains only monomials with x^1, x^2 or x^3;
- in each component, degree 1 to 3.

That gives 15 + 25 + 31 = 71 coefficients. The map to d varpi is injective: a gauge function f that keeps the slice must have d_1 f = 0, then d_2 f = 0, then d_3 f = 0, then d_4 f = 0, so df = 0. Since 71 equals the dimension of the target, it is also onto.

delta rho = 0 through x-degree 2 is 15 linear equations, solved uniquely for the 15 coefficients of varpi_2. The solution is rational in the background symbols. That leaves 56 free coefficients, a basis of the space of second-order jets at the point of closed first-order directions with delta rho = 0; dim V = 56 was found independently in r1 by verify215_span.py.

**Linearity.**
- The t-truncation at degree 1 is exact for first-order data.
- The t^1 parts of Theta, G, G^-1, rho, sqrt(G_Sigma), the curvatures and tau are linear in d varpi.
- The delta-rho solution is linear in the free coefficients.

Hence each D[Q] is a linear form in the 56 coefficients, with coefficients in Q(F0, ..., b44). An identity between such forms holds for every direction if and only if it holds on the 56 basis vectors. sym215_r2.py checks this on the basis with the background symbolic. It also recomputes a random rational combination of 8 basis directions from scratch and confirms both linearity and the identities on it.

**Checks** (all exact: sp.cancel of the difference is 0):
- (R), (Rn), (Ri), (RS) of r1;
- (T) D[tau] + D[R_ijij] = 0;
- (Tfix): the fixed matrix-index J gives the same D[tau];
- the background values tau = -R_ijij = 8 F1/F0^3 for both J.

**Teeth** (each fires):
- D[tau] is not identically zero on the basis;
- the sign flip D[tau] = +D[R_ijij] is rejected;
- adding Jt/F0^2 is rejected;
- D[tau] = -D[R_G] is rejected;
- dropping the lpw term of (Rn) is rejected;
- every formula term (delta a, lpw, Jt, Delta_par(delta a/b^2)) is exercised;
- delta a, lpw and Jt are linearly independent forms on the jet space.

The r1 teeth for the hypotheses (delta rho, closedness, non-radial) stay in verify215.py, which was re-run.

**Status of the τ identity.** It is an established identity in the class, verified by exact computer algebra on general jets. I give no analytic hand derivation. A partial reason for it is that the first-order change of the unit generator J pairs to zero with Omega-bar_12 proportional to J-bar, which explains the J-independence. The value itself is computed, not explained.

### Step 7 (r2): independence of A, Y, Z, corrected

**Constant b.** By closedness (item-211 paragraph), Delta_perp delta omega_34 = d_3 d_4 - d_4 d_3 on Sigma, so Y = b F^-2 Int (d_3 d_4 - d_4 d_3) = 0 for compact d_gamma. R_Sigma = -2 b^-2 Delta ln b = 0, so Z = 0. Only A survives.

**Nonconstant b.**
- Take psi, v of compact support on Sigma and chi = d_3 v. This is equivalent to chi compact with Int chi dx^3 = 0 for every x^4.
- Set varpi_4 = Int^{x^3} psi + (1/2) r^2 v, plus the fixed-volume completion in varpi_2, a multiple of x^1. Then delta omega_34 = psi + (1/2) r^2 chi.
- delta omega_{i4} = x^i v, so d_4 = 2v and d_3 = 0. The completion term has no x^2-linear part without x^1, so it does not enter d_gamma. Hence d_gamma has compact support.
- On Sigma, delta a = -2 b psi and Delta_perp delta omega_34 = 2 chi.
- Y = F^-2 Int b 2 d_3 v = -2 F^-2 Int v d_3 b. If d_3 b is not identically zero, take v a bump where d_3 b has fixed sign; then Y != 0. If d_3 b vanishes identically, b depends on x^4 only and d_4 b is not identically zero, so use the swapped construction (chi = d_4 v, varpi_3 = -Int^{x^4} psi - (1/2) r^2 v, d_3 = -2v), which gives Y = -2 F^-2 Int v d_4 b.
- The psi part gives A = -2 F'F^-3 Int b psi and Z = -2 Int R_Sigma b psi with Y = 0. The chi part gives Y with A = Z = 0. So Y is independent of A and Z.
- A and Z are independent when F'(0) != 0 and R_Sigma is not constant, by two psi's with independent (Int b psi, Int R_Sigma b psi).

**indep215_r2.py checks:**
- Pointwise (exact jets, both versions): delta rho = 0, (d_3, d_4) as constructed, lpw = 2 chi, delta a = -2 b psi, and closedness lpw = curl d.
- Globally (exact integrals over [-1, 1]^2 with v = (1 - x3^2)^3 (1 - x4^2)^3 (1 + x3/2)):
  - Int chi dx^3 = 0;
  - d_4 = 2v vanishes at x^3 = 1;
  - Y = -8192/30625 on b = 3 + x3 + x4^2/2;
  - Int Jt = -Int b lpw;
  - Y = 0 for constant b, both on the construction and on a generic compact d;
  - the swap for b = b(x^4).
- Rank 3 of (A, Y, Z) at 30-digit quadrature, |det| = 0.00315.
- Teeth:
  - without the line-integral condition, d_4 is not compact;
  - Int Jt = -Int b lpw then fails by the boundary term;
  - constant b would then give Y != 0;
  - the unswapped construction is blind when d_3 b = 0;
  - F1 = 0 drops the rank.

### Literature

No citation is added or changed. As in r1, Solodukhin2011 enters only through the recorded densities.

### Comparison with the original target

Unchanged from r1. The package records one exact piece: the complete first-order log-order Sigma functional along tensor (mixed, delta rho = 0) directions in the conditional class. It is now general on radial block backgrounds without a sampled ingredient. It does not establish stationarity, does not derive the replica, and does not relate the data to the emergent metric.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | delta G = 2 phi (G_perp - G_par) + mixed; h conformally flat on Sigma; k = O(t) | established derivation (class) |
| C2 | D[R_G] = -16F'F^-3 delta a - 2Jt/F^2 | established derivation; general-jet symbolic verification (r2) |
| C3 | D[R_ijij] = -16F'F^-3 delta a - 2 b lpw/F^2 | established derivation; general-jet symbolic verification (r2) |
| C4 | D[R_Sigma] = -Delta_par(delta a/b^2); D[R_ii] via Gauss | established derivation; general-jet symbolic verification (r2) |
| C5 | D[tau_Omega] = -D[R_ijij], independent of the unit J | established identity in the class by exact general-jet computer algebra on a basis of the 56-dim jet space (r2; was "sampled" in r1). No analytic hand derivation |
| C6 | Integrated data and the three replica functionals | conditional result (recorded densities, H1, H2, formal Dirac weights for n_D > 0); no longer rests on sampling |
| C7 | Z coefficient proportional to (6 - N_s) in all replicas and for every n_D; the kappa_X datum is a Liouville-type variation | conditional result (C6) |
| C8 | Edge, extrinsic and Kabat terms carry no Y; Y only via R_G (also through E_s), R_ijij, tau | conditional (H2; recorded densities) |
| C9 | (6,2): per = cmp = 0; fs = -4Y/24pi, pointwise 2(Jt - b lpw)/(24 pi F^2); contacts +-16A + 2Y | conditional result |
| C10 | Constant b: Y = Z = 0. Nonconstant b: A, Y, Z independent (compact construction; A/Z need F'(0) != 0 and nonconstant R_Sigma) | established derivation (r2 corrected) |
| H1 | Replica partition function = background integral on the cover along P-breaking directions | hypothesis (explicit) |
| H2 | Log coefficient = integral of the recorded density + O(k^2) | hypothesis (form argument) |
| - | Stationarity of S_D; induced-action side; replica selection; emergent metric | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Placement and splice:** the same as r1.
- One paragraph, insert-only, directly after the item-211 paragraph (which ends with "...do not derive Assumption~ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.").
- It goes before the unique two-line anchor at PRE L2856: "paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}" + CRLF + "The nearest published analogues compute entanglement". The backslash before "paragraph" and "ref" is omitted here; make215_r2.py builds it from bytes([92]).
- The anchor occurs exactly once, and is preceded by a blank CRLF line (asserted in make215_r2.py).
- All existing text is kept, and no sentence is replaced.

**Closer:** "Problem~B remains open and PROGRAMME CONDITIONAL." occurs once, at the end. The count goes 12 -> 13 (source and PDF).

**References:** ass:dictionary, ass:emergent-op, ass:EE, each used once and defined (checked against the kit's 598 labels).

**Not added:** no label, no citation, no status token. "PROGRAMME CONDITIONAL" appears only in the closer.

**Stale passages elsewhere:** none.

The block below is payload_src_r2.tex byte for byte (LF). INS is its CRLF form plus a trailing blank CRLF.

```latex
@@PAYLOAD@@
```

## Verification scripts

All scripts are in `proposals/215-b-mixed-logorder-sigma-functional/`. The r1 files are untouched.

| Script | sha1 (12) | What it checks |
|---|---|---|
| sym215_r2.py (new) | @@H:sym215_r2.py@@ | general-jet symbolic verification of (R), (Rn), (Ri), (RS), (T) and (Tfix) on a basis of the 56-dim jet space, plus a linearity check and 7 teeth |
| indep215_r2.py (new) | @@H:indep215_r2.py@@ | Finding 2 construction: pointwise jets, exact global integrals, constant-b and swap cases, rank, 5 teeth |
| edit215_r2.py (new) | @@H:edit215_r2.py@@ | r1 -> r2 payload byte edits (exactly once; r1 source pinned; TeX backslash = bytes([92]); newline placeholder) |
| make215_r2.py (new) | @@H:make215_r2.py@@ | PRE pin, anchor, kit guards with 23 controls, escape survival, 42 command counts, r1 -> r2 per-command deltas, 6 replaced-wording guards, 32 content pins, overclaim/label/Kabat controls, splice, POST |
| test_pins_r2.py (new) | @@H:test_pins_r2.py@@ | PRE/SRC/INS/POST pins, insert-only, placement, closer 12 -> 13, mutation controls |
| cert215_r2.py (new) | @@H:cert215_r2.py@@ | out-of-repo compile of POST; overfull/undefined scan; new probes absent from live appH and present once in the PDF; negative probes |
| build_proposal215_r2.py (new) | @@H:build_proposal215_r2.py@@ | assembles this file; latex block == payload_src_r2.tex |
| jet215.py / jet211.py | @@H:jet215.py@@ / @@H:jet211.py@@ | unchanged r1 jet libraries |
| verify215.py, verify215_span.py, coeff215.py | @@H:verify215.py@@, @@H:verify215_span.py@@, @@H:coeff215.py@@ | unchanged; re-run for r2 (verify215 default and seed 4471, coeff215) |

### Reproduction pack

Run from the repository root (python 3, sympy, mpmath). Every run stays under the 5-minute cap.

```
python proposals/215-b-mixed-logorder-sigma-functional/sym215_r2.py            (12 workers; ~30 s wall)
  -> line 1 "15 coefficients solved by delta rho = 0, 56 free"; "(T) holds identically on every basis direction";
     "(Tfix) ..."; "background: tau_Omega = -R_ijij at t^0 (both J), R_ijij = -8*F1/F0**3";
     "checks PASS=24 FAIL=0 | CONTROLS fired=7 dead=0"; "SYM215-R2 PASS"
SYM_SEED=777 python proposals/215-b-mixed-logorder-sigma-functional/sym215_r2.py 6     (off-default; ~65 s)
  -> "SYM215-R2 PASS (PASS=24 FAIL=0)"
python proposals/215-b-mixed-logorder-sigma-functional/indep215_r2.py          (~6 s)
  -> "Y = -2 F^-2 int d_3 b v = -8192/30625 != 0"; "checks PASS=17 FAIL=0 | CONTROLS fired=5 dead=0"; "INDEP215-R2 PASS"
python proposals/215-b-mixed-logorder-sigma-functional/verify215.py            -> "VERIFY215 PASS (PASS=27 FAIL=0)", 17 controls fired
VERIFY_SEED=4471 python proposals/215-b-mixed-logorder-sigma-functional/verify215.py   -> "VERIFY215 PASS (PASS=27 FAIL=0)"
python proposals/215-b-mixed-logorder-sigma-functional/coeff215.py             -> "COEFF215 PASS"
python proposals/215-b-mixed-logorder-sigma-functional/edit215_r2.py           -> four "applied", payload_src_r2.tex 9920 B sha1 a8abbbde...
python proposals/215-b-mixed-logorder-sigma-functional/make215_r2.py           -> kit lines below; POST 6568bdcf...
python proposals/215-b-mixed-logorder-sigma-functional/test_pins_r2.py         -> "ALL PINS VERIFIED"
python proposals/215-b-mixed-logorder-sigma-functional/cert215_r2.py           -> "CERT215-R2 PASS"
```

Saved outputs:
- sym215_r2-output.txt and sym215_r2-seed777-output.txt;
- indep215_r2-output.txt;
- verify215-r2-default-output.txt and verify215-r2-seed4471-output.txt;
- coeff215-r2-output.txt;
- edit215_r2-output.txt;
- make215_r2-output.txt;
- test_pins_r2-output.txt;
- cert215_r2-output.txt;
- splice-r2.txt and pins_r2.txt.

**sym215_r2-output.txt:**

```
@@SYM@@
```

**indep215_r2-output.txt:**

```
@@INDEP@@
```

**Kit and generator lines (make215_r2-output.txt):**

```
@@MAKE@@
```

**Pins:**
- PRE: 36c529d76d2961804a2dba2e95457b0da177fa66, 1299457 B (unchanged; re-hashed against live appH).
- SRC: @@SRC@@ (LF).
- INS: @@INS@@ (CRLF, ending in a blank CRLF).
- POST: @@POST@@.
- Placement: payload at POST L2856-2905, anchor at PRE L2856 / POST L2906.
- B closer count: 12 -> 13.

**CERT (cert215_r2-output.txt):**

```
@@CERT@@
```

**Invariants to reproduce by hand:**
- The integrated data and functionals are unchanged from r1.
- On the basis, D[tau] + D[R_ijij] cancels to 0 as a rational function of the eight background symbols.
- Y on the compact construction = -2F^-2 Int v d_3 b = -8192/30625 for F0 = 5/2, b = 3 + x3 + x4^2/2, v as above.

## Decisions Taken

- **Finding 1 route: prove rather than qualify.** I took the review's top avenue, a general-jet symbolic verification. It turns the completed and fixed-state functionals and the (6,2) statements into results on every radial block background, which favours the derivation, and it fits the cap (~30 s wall). I rejected the qualifier-only route: it would leave a sampled premise under the two functionals that matter for (6,2) replica selection.
- **Basis-plus-linearity instead of one fully symbolic run.** A single run with all 64 symbols (8 background + 56 direction) did not finish its curvature stage within the 10-minute cap. Linearity in the direction jet is exact at first order and is stated in the script; I also checked it on an independent random combination.
- **Background symbols.** Only F0, b0 > 0 are assumed; they are the only quantities under square roots. The other six are real symbols of either sign.
- **Finding 2 wording.** I followed the review's corrected snippet, and added d_3 = 0, d_4 = 2v and the display for Y, so that the compact-support claim and the nonvanishing can be checked on the page. The display is used to respect right-margin discipline.
- **Finding 3 wording.** I made the tangential term explicit (¼ ∂_γ ln b ∂_γ(δa/b²), from the item-211 D[E_s] formula) instead of "the tangential term of the preceding paragraph", because that paragraph does not use that name.
- **Finding 4.** Merged into the rewritten closing check sentence, since that sentence had to change for Finding 1 anyway.

## Milestone assessment

Routine. The r2 change makes one sampled ingredient a general-jet identity and corrects a scope error. It derives no critical-path step and closes no missing link.

## Status-label recommendation

- Critical-path list (ch17 completion list and the appH ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B only. It stays unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL), and no change is recommended.

## Author decision needed

None.

## Remaining open step

As in r1:
- the fixed-volume stationarity of S_D derived from the microscopic dynamics, including the area term and its relation to the emergent metric;
- removal of Assumption dictionary (via A) and of Assumption emergent-op.

Ranked follow-ups, derivation-first (review-r1 avenue 1 is now done):
1. **Matrix-side replica selection at (6,2).** Dirac gluing and contact content decide between 0 and -4Y on these tensor directions. This is gated on the fermion replica gluing and on A. What transfers: the exact target values and the contact split, now valid on every radial block background.
2. **Removing H1.** This needs the connection-sector reduced density matrix along P-breaking directions on nonconstant b. Alternatively, a P-preserving direction with D[X] != 0.
3. **The induced-action (Wald-type) side of A, Y and Z** at log order.
4. **Non-radial F (the (12) channel), and second order in t.** At second order the squashed-cone k^2 terms enter.

## Special instructions for the gatekeeper

**Must not be asserted:**
- stationarity of S_D;
- replica selection;
- the area term or the emergent metric;
- an analytic derivation of the tau identity. It is a computer-algebra identity over general jets, which is what the payload says ("checked in exact symbolic arithmetic ... with general jets of F and b, on a basis ...").

**Please re-check:**
1. The completeness of the gauge-fixed parametrisation (71 = 140 - 69; injectivity argument in Step 5) and the linearity argument. Off-default: SYM_SEED=<n> with any worker count.
2. That positivity is assumed only for F0 and b0 (header of sym215_r2.py; the six other symbols are real).
3. The sign Y = -2F^-2 Int v d_3 b and d_4 = 2v from d_gamma = sum_i d_i delta omega_{i gamma} (item-211 definition).
4. The payload diff: only the four edits (payload_r1_r2.diff; make215_r2 replaced-wording guards and r1 -> r2 backslash deltas).
