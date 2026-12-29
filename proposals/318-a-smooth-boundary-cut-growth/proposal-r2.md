# Proposal 318-a-smooth-boundary-cut-growth, round 2

Round K=2. Addresses review-r1 (verdict: ACCEPT WITH REQUIRED REVISIONS; MILESTONE: none; FLAGS:
RESEARCHER-DECISION; PROGRESS: first). All ten findings F1-F10 are addressed (mapping below); the three
RESEARCHER-DECISION questions are decided here (Decisions Taken D1-D3). A scoped conditional payload ships
with a full out-of-repo compile certificate (CERT_RESULT PASS). No files outside this proposal folder were
changed; no label, scope or priority is changed; `chapters/` and `bib/` are untouched.

## Result

Round 1 established a smooth (tanh) boundary profile for the region cut of the first-order quasi-free lift at
the constant block and growth data for it; review-r1 found two headline readings wrong (F1, F2) and one
conjectured mechanism contradicted (F3). Round 2 corrects all of it and ships the corrected, scoped result as a
manuscript payload. The established facts of round 2:

1. **Closed-form extension (established; numerically verified).** The item-228 four-fold closed form for
   `C_2` applies to the smooth-profile `\Xi` without modification: its hypothesis is exactly real antisymmetry
   of `\Xi` and positive definiteness of `\Delta_\Pi`, both satisfied by the smooth construction. A first-order
   Richardson extrapolation in `\epsilon` of the mean-number sum divided by `\epsilon^2` agrees with the closed
   form to within `2.908e-09` relative at `(d=1, n=16)`, `(d=1, n=32)` and `1.858e-09` at `(d=2, n=6)`
   (`r2_limit_318.py`; the gatekeeper's independent r1 run measured 1.16e-08/1.40e-09/7.37e-09 on three other
   smooth cases, the same order).
2. **Corrected limit behaviour (F1).** As `\delta_s\to0` the tanh profile does **not** reduce to the sharp cut
   in general: at even `n` the boundary site takes value `1/2` and the measured `C_2` differs from the sharp-cut
   value by `35.7%` (`0.2771922742` vs `0.4311107071` at `n=32, m=3`), flat in `\delta_s` down to `10^{-4}`. At
   odd `n` the limit agrees with the sharp value to machine precision on the ten computed odd-`n` pairs
   (rel `\le4.233e-15`), and this agreement is an **identity**: the complement profile leaves `\Xi` invariant
   exactly (`max|\Xi-\Xi_{comp}|=0.0`) and the reflection `y\mapsto n-1-y` conjugates `\Xi` to `-R\Xi R` with `R`
   commuting with `\Delta_\Pi`, so `C_2` of the first `k` sites equals `C_2` of the first `n-k` sites
   (verified on four cases to 10 decimals; entry-wise algebra re-derived in this round, see Research).
3. **The bounded no-go is untouched.** The smooth construction lies **outside** the class of the established
   no-cancellation statement (317, review-r2 L43) in **two** clauses: the profile is not a projection
   (`max|\chi_s^2-\chi_s|=0.25`) and the support is not confined to pairs crossing the boundary (`w` nonzero on
   all `n-m` pairs). The class and its statement are unchanged; nothing in this package extends, weakens or
   closes it (F10).
4. **Corrected headline (decision D1, absolute-value-first).** At every computed refinement size (`d=1`,
   `n\le256`, separation `m` proportional to `n`) the smooth-profile `C_2` is **below** the sharp-cut value
   (ratio `<1` at every computed size; `0.018\to0.48` at `\delta_s=2`, rising but never reaching 1). Fitted
   exponents are fragile and are reported as secondary: a fitted exponent within `0.1` of zero over `n\le128`
   at `b=0.1` for `\delta_s=n/4` is **consistent with, but does not establish**, sub-polynomial growth under
   refinement; it is not a bound, not a proof of convergence, the sequence is not monotone, and its sign moves
   with the separation rule (`-0.24`, `-0.01`, `+0.13` for `b=0.05,0.1,0.2`).
5. **Payload ships.** One scoped conditional paragraph (4995 B, CRLF) inserted immediately before the unique
   anchor line at appH L3147, directly after the item-228 block, with generator guards and an out-of-repo
   compile certificate: `CERT_RESULT PASS` (rc=[0,0,0,0]; 0 undefined references/citations; 0 multiply defined;
   0 Overfull \hbox above 2pt, max 0.000pt; 5/5 PDF probes exactly once each; `git diff --check` clean with a
   trailing-space control fired; scratch removed).
6. **Nothing is closed.** Problem A remains `OPEN. Priority: CRITICAL PATH for the matrix-derived label.
   Completion: PROGRAMME CONDITIONAL` (appH L16-17, quoted verbatim). The target edge's own success criterion
   (F9), quoted verbatim: "a `C_2` that converges, or grows sub-polynomially, under refinement". This package
   does not establish either convergence or sub-polynomial growth; it establishes the closed-form extension
   (the derivation-grade fact any future smooth-cut work consumes), corrects the growth data, and scopes the
   result precisely.

## Round-2 changes (findings F1-F10 and the three decisions)

| Finding | Severity | Disposition |
|---|---|---|
| F1 (`delta_s=0` "reproduces the sharp cut exactly" is a hard-coded branch; genuine tanh limit misses by 35.7% at even n) | major | **Fixed.** New `r2_limit_318.py` + `r2_oddn_318.py`: even-n tanh limit vs sharp measured (`35.7%` deficit, flat in `\delta_s` to `10^{-4}`); ten odd-`n` pairs agree to `\le4.233e-15`; the odd-n agreement is reclassified from "verified limit" to an **identity** (complement invariance + reflection conjugation, algebra re-derived entry-wise this round and numerically checked on four cases). The r1 hard-coded branch is reclassified here as a code-path cross-check of shared machinery (valuable, passes, tests neither the tanh family nor the limit). The payload states the corrected limit behaviour and drops all "verified exactly" wording for the limit. Real limit controls with teeth replace r1's PC1 (PC-A..PC-E in `r2_limit_318.py`; PC-E wrong-coefficient control fires). |
| F2 ("fixed-width smoothing increases the growth" true only of the exponent; `C2_smooth<C2_sharp` at every computed n through 256; lattice-site unit convention) | major | **Fixed.** `r2_growth_318.py` computes the full sequences to `n=256` and the smooth/sharp ratios: sharp `2.9296e-01\to1.0126e+00`; `\delta_s=2`: `5.3648e-03\to4.8466e-01`, ratio `0.0183\to0.4786`, **0 violations** of `C_2^{smooth}<C_2^{sharp}` over the computed range; `\delta_s=n/4` ratio `\le8.18e-4`; `\delta_s=m` order `10^{-2}`. The payload names the lattice-site convention explicitly ("measured in lattice sites", physical width `\delta_s/n\to0`) and states both facts together (fixed-`\delta_s` exponent rises **while** `C_2` stays below sharp at every computed n). Headline reordered per D1(b). |
| F3 (mechanism presented as identified; causal clause contradicted at fixed n; "one lattice site" and "low-frequency part" inaccurate; drop "derivation-grade" from this package) | major | **Fixed by replacement (D2).** The mechanism paragraph is dropped, not reclassified. The payload carries the corrected band fractions (`r=\lambda_{min}/\lambda_{max}` bands; `r2_growth_318.py` reproduces the gatekeeper's independent band computation and item-228's recorded two-band statistic exactly): at fixed n smoothing moves weight **away** from the region `r<0.01` where the closed-form weight grows without bound (`0.41` sharp vs `0.20` at `\delta_s=2` and `0.004` at `\delta_s=5`, n=32); under refinement at fixed `\delta_s=2` the IR share grows (`0.0013\to0.29`) but stays below the sharp value; at `\delta_s=n/4` the weight sits mostly at large ratio (`0.63`, `0.67` of `C_2` at `r\ge0.1` for n=32,128). The causal link to the fitted exponent is explicitly "not established". "One lattice site" replaced by the accurate support statements (offsets `\pm m`; all `n-m` pairs); "low-frequency part" removed; "derivation-grade" is on the FORBID guard list (the term is reserved for item-228's closed form; the closed-form **extension** is presented as the derivation-grade fact, which review-r1's own "Scope of what is established" grants: "a genuine extension of a previously verified identity and the one thing in this package that is derivation-grade"). |
| F4 (`alpha~0` not robust: sign flips with b, non-monotone sequence, range-dependent fits; "essentially constant" overclaims) | major | **Fixed.** Payload uses the review's own corrected wording: "A fitted exponent within 0.1 of zero over `n\le128` at `b=0.1` for `\delta_s=n/4` is consistent with, but does not establish, sub-polynomial growth under refinement; it is not a bound, not a proof of convergence, the sequence is not monotone, and its sign moves with the separation rule `b=m/n` (`-0.24`, `-0.01`, `+0.13` for `b=0.05,0.1,0.2`)." `r2_growth_318.py` additionally reports the b-dependence at `\delta_s=m` (`+0.381/+0.096/+0.029`), the sharp-cut robustness (`+0.460` to `+0.525`), the non-monotone `\delta_s=n/4` sequence (`2.396e-04, 3.835e-05, 6.984e-05, 1.177e-04, 7.335e-05, 1.211e-04, 1.086e-04` over n=16..128) and first-half fits (`-1.058/-0.472/+0.314`). "essentially constant" is on the FORBID guard list. **Convention note (D6):** the review's b\ne0.1 alphas (`-0.683`, `+0.218` at `\delta_s=n/4`; `+0.366`, `+0.016` at `\delta_s=m`) do not reproduce exactly under the separation convention saved in `r2_growth_318.py`; the `b=0.1` column matches exactly in every family (`-0.011`, `+0.096`, `+0.479`, `+2.207`). The qualitative conclusions (sign not robust in b; non-monotonicity; fitted-exponent fragility) are identical under both conventions. Per rule 7 the proposal cites only numbers from saved scripts. |
| F5 (d=2 data runs the opposite way; runs use m clamped to 1 over n=5..8, i.e. decreasing physical separation) | major | **Fixed.** Payload: "In two dimensions the comparison points the other way (sharp `+1.82` against `+1.04` and `+1.34` at `\delta_s=1,2`, separation clamped to one lattice site over `5\le n\le8`, where the physical separation decreases)." The d=1 growth claim is explicitly scoped `(d=1, n\le256)`; the d=2 sentence is flagged as the contrasting case with the fixed-lattice-separation caveat carried (the caveat already recorded in `scale_316.py`'s docstring, 316 review-r1 M2 and ledger item 228). |
| F6 (`C2_spec` prefactor 0.5 vs item-228's (1/2)\sum_{i<k} = 0.25 over all (i,k); no control comparing spectral to trace form) | minor | **Fixed by control, not by edit (D4).** The r1 scripts are left untouched (audit trail; the gatekeeper's byte-identical reproduction of them must keep holding). `r2_limit_318.py` compares `C2_spec` at the correct prefactor 0.25 against `C2_trace` (rel `7.726e-16`) and documents the r1 value `0.8622214 = 2\times C2_trace` as the prefactor-0.5 artifact; PC-E (wrong-coefficient control) fires, so the control has teeth. No payload number depends on the spectral prefactor (none is cited). |
| F7 ("much smaller value" for the area law holds only for `\delta_s\gtrsim m`; smooth `\|\Xi\|_F^2` unbounded, grows with n) | minor | **Fixed.** Payload: "The area-law value `m/2` is reduced by an order of magnitude only for `\delta_s\gtrsim m`; at fixed `\delta_s=2` the smooth `\|\Xi\|_{\mathrm F}^2` grows with n (`0.046\to4.67` over `16\le n\le128`), faster than the sharp value, while remaining below it over the computed range." `r2_growth_318.py` records the sharp area law exactly (`\|\Xi\|_F^2=m/2`), the ratios at n=64,m=6 (`0.8304/0.6944/0.4106/0.0463` for `\delta_s=0.5/1/2/6`) and the PC-G3 area-law control firing on the smooth norm. |
| F8 ("tension is real but resolvable" overstates; appH L3509-3513 does not exclude smoothed regions; header contradicts "not resolved") | minor | **Fixed.** The payload's sentence is the review's corrected sentence: "The sharp-region tension with the dictionary requirement of Problem~A is conditional on the dictionary consuming only sharp regions, which is not established." The word "resolvable" is on the FORBID guard list. I re-read appH L3509-3513 in full this round: it asks for an error-controlled identification of the `K_0`-generated inclusion with `H_D` of a causal diamond or with `U_{ent}[I(A:B)]`, and nowhere states that the dictionary excludes smoothed regions; the premise is therefore conditional, as the payload now says. |
| F9 (success criterion paraphrased from the parent edge instead of the target edge's own) | minor | **Fixed.** The target's own criterion is quoted verbatim in Target and status and Remaining open step: "a `C_2` that converges, or grows sub-polynomially, under refinement" (frontier L5411, from 317 proposal-r2 L397-400, as recorded in review-r1 F9). The payload's F9 sentence is exactly the review's required statement: fitted exponents near zero are "consistent with, but do not establish, sub-polynomial growth under refinement". The parent edge's criterion ("a bound or cancellation mechanism") is not used as the target's criterion anywhere in r2. |
| F10 (scoping for any payload: the construction relaxes TWO no-go clauses, not one) | minor | **Fixed.** The payload states both clauses with the measured values (`max\|\chi_s^2-\chi_s\|=1/4`, measured `0.250000`; `w` nonzero on all `n-m` pairs, measured 29 vs 3 crossing pairs at n=32,m=3), states "The class and its statement are unchanged, and nothing below extends, weakens or closes it", and closes with the house-style scoped sentence "closes nothing in Problem~A" (6 prior uses in current appH). A FORBID guard (`(?i)clos\w*\s+Problem~?A`) makes any "closes Problem A" wording unbuildable. |
| D1 (headline) | decision | **Option (b), absolute-value-first.** See Decisions Taken. |
| D2 (mechanism) | decision | **Replace with the corrected band fractions.** See Decisions Taken. |
| D3 (payload vs record-only) | decision | **Ship the payload** with compile certificate. See Decisions Taken. |

## Target and status

- **Problem:** A (infrared dictionary), problem-ledger appendix (`chapters/appH-microscopic-proofs.tex`,
  `\paragraph{Ledger label.}` under `\section{Problem A: infrared dictionary}`, L15-24).
- **Exact current status/priority (verbatim, appH L16-17):** "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL." (ch17 carries `OPEN; CRITICAL PATH for the
  matrix-derived label.` per review-r1 L27; re-confirmed unchanged by the live PRE pin.)
- **Original target (ledger, verbatim, appH L17-22):** "The target is the Problem~A item of
  Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of the other
  critical-path problems re-derived without invoking it. Neither is achieved."
- **Target edge (frontier):** `A.omega-eps-smooth-boundary-cut`, `rank_post328: 1`, `closure_relevance: gate`,
  `state: untried` at r1 dispatch (this package tries it). **The target's own success criterion (verbatim,
  frontier L5411 via 317 proposal-r2 L397-400, quoted in review-r1 F9):** "a `C_2` that converges, or grows
  sub-polynomially, under refinement".
- **Position:** relaxation 1 of the established bounded no-go, ranked in 317 review-r2 L43/L49. The no-go
  class (verbatim, 317 review-r2 L43): "exactly within {leading order in epsilon; sharp region cut 1_R;
  quasi-free lift O_eps = e^{eps Xi}; positive-definite Delta_Pi; real antisymmetric Xi; mean-number
  observable}". This package relaxes the `1_R` clause and the crossing-pair support clause (F10) and tests no
  other hypothesis; the no-go's scope and statement are unchanged.
- **Dependencies:** the runner-up frontier edge (rank 2, `A.omega-eps-dictionary-observable-cancellation`) is
  blocked on "a source statement of which observable the dictionary actually consumes"; the prerequisite
  identified by review-r1 (avenue 2 below) is the reading of appH L3509-3513. This package depends on no open
  package.
- **Classification of this package's contribution:** not DERIVED toward the Problem A target. The
  closed-form extension is an established identity-verification (derived hypothesis check + Richardson
  confirmation); all growth data are CONDITIONAL/NUMERICAL in the ledger's vocabulary; the target remains
  OPEN. No completion claim is made.

## Source reading

**Digest + targeted reads.** Not a full scan; the protocol-3(a) literal full scan remains undischarged and is
not claimed (the STRUCTURAL scan-mechanism issue is already routed to the author at ledger item 228 and in
review-r1's last paragraph; I neither re-route nor resolve it). The digest was not re-run this round (standing
note: `make_digest --check` is vacuous on the permanently dirty tree); instead the anchor-critical pin was
re-hashed from live bytes by `build_318r2.py` and matches review-r1's pin exactly: appH sha256
`679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c`, 1,792,406 B, CRLF 10,772, 0 bare LF, no
BOM - identical to the item-228 POST pin and to the gatekeeper's r1 re-hash. No file was unreadable.

Targeted reads this round and the round-2 build: `review-r1.md` in full (112 lines); appH L8-29 (Problem A
ledger label, re-read in full this session); appH L3494-3533 (Missing step, route (b) sub-problem 2 - the F8
premise - re-read in full this session); appH L3080-3159 (item-227 block, item-228 payload, the anchor
paragraph - read in full in the prior session; the anchor region was additionally re-verified byte-wise by the
build's structural checks S1-S7); `proposal-r1.md` and the r1 scripts/outputs (prior session; re-verified
untouched on disk); `scripts/payload_kit.py` guard and splice sections (read in full for the generator design);
`proposals/316-.../build_316r3.py` and `cert_316r3.py` (pattern sources for the generator and certificate).
Grep sweeps carried over from r1 (review-r1 L19): no existing manuscript statement smooths the region cut in
this chain, so nothing here contradicts integrated text.

## Research and reasoning

### The construction (established definitions, unchanged from r1)

d-dimensional box lattice, n sites per axis, spacing `a=1/n`; `\Delta` = kron of d copies of the n x n
tridiagonal(2,-1) chain Laplacian (SPD); `\Delta_\Pi` the positive-definite regulator; `\Xi=[T,\chi_s]` with
`T[y,y+m]=T[y+m,y]=w[y]` on the first axis and `\chi_s` the cut profile on the first axis;
`O(\epsilon)=\mathrm{expm}(\epsilon\,\Xi)`; the mean-number observable
`Tr(\Delta^{1/2}\beta^T\Delta^{-1/2}\beta)` with `\beta=\tfrac12(O-\Delta^{1/2}O\Delta^{-1/2})`; and
`C_2=\lim_{\epsilon\to0}` (mean-number sum)`/\epsilon^2`. (The manuscript does not define a symbol `S(\epsilon)`;
the payload says "the mean-number sum divided by `\epsilon^2`", matching the item-228 paragraph.) Smooth cut:
`\chi_s[y]=\tfrac12(1-\tanh((y-n/2)/\delta_s))`, `w[y]=-\tfrac12(\chi_s[y]-\chi_s[y+m])` on **every** pair at
separation m. `\delta_s` is measured in lattice sites (F2): fixed `\delta_s` has physical width `\delta_s/n\to0`
(a boundary that becomes sharper in physical units); `\delta_s\propto n` is the fixed-physical-width family.
Sharp cut: `\chi=1_R`, supported on 3 crossing pairs at n=32,m=3 vs 29 for the smooth profile at the same
(n,m) (F10 measurement).

### Why the closed form extends (the derivation-grade fact; established)

Item 228 (appH L3124-3145) establishes the four-fold closed form
`C_2=\tfrac12[Tr(\Xi^2)-Tr(\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2}\Xi)]=\tfrac14 Tr[(\Xi-\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2})^2]
=\tfrac12(\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_F^2-\|\Xi\|_F^2)
=\tfrac12\sum_{i<k}(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2/\sqrt{\lambda_i\lambda_k}\,|\Xi_{ik}|^2`
under the hypothesis **real antisymmetry of `\Xi` and positive definiteness of `\Delta_\Pi`** - it does not use
sharpness, projection property, crossing-pair locality, or any bound on `\|\Xi\|`. The smooth construction gives
exactly that hypothesis: `\Xi=[T,\chi_s]` with real T and diagonal real `\chi_s` is real antisymmetric
(checked: `max|\Xi+\Xi^T|=0`), supported exactly on offsets `\pm m`; `\Delta_\Pi` is unchanged and positive
definite. Hence the closed form applies verbatim. Numerical confirmation (the eps->0 limit, not the
identity alone): first-order Richardson extrapolation in `\epsilon` of the mean-number sum divided by
`\epsilon^2` agrees with the closed form to rel `2.908e-09` (d=1,n=16,m=2,`\delta_s`=2), `3.417e-10`
(d=1,n=32,m=3,`\delta_s`=5), `1.858e-09` (d=2,n=6,m=1,`\delta_s`=1); the sharp branch gives rel
`1.15e-07`-`1.17e-07` (same extrapolator), i.e. the smooth agreement is at the extrapolator's own accuracy.
This is the fact future compact-support smooth-cut work (avenue 1) consumes: any real antisymmetric `\Xi`
gets the closed form for free.

### The corrected limit behaviour and the odd-n identity (F1; established)

- **Even n:** `\chi_s[n/2]=1/2` while `1_R[n/2]=0` (the centre site sits on the boundary). The genuine
  `\delta_s\to0` limit therefore is not the sharp cut: at n=32,m=3 it gives `C_2=0.2771922742` vs sharp
  `0.4311107071`, a `35.7%` deficit (rel `3.555e-01`), flat in `\delta_s` from `10^{-2}` down to `10^{-4}`
  (deficit constant to machine precision). The r1 "verified exactly" claim was a hard-coded
  `\delta_s\le0` branch cross-checking shared machinery against item 228 (rel_err 0 - valuable, and it still
  passes), not a limit statement. Reclassified accordingly (record here; the manuscript payload never repeats
  the r1 error).
- **Odd n:** no lattice site sits at the centre (n/2 is a half-integer), so the limit is unobstructed: all ten
  computed odd-(n,m) pairs agree with the sharp value to rel `\le4.233e-15`.
- **The identity behind it:** for the complement profile `\chi\mapsto1-\chi`, `T\mapsto-T` and
  `\chi\mapsto1-\chi`, so `\Xi_{comp}=[-T,1-\chi]=T\chi-\chi T=\Xi` exactly (measured
  `max|\Xi-\Xi_{comp}|=0.0`). For the reflection `R` (`(Rv)[y]=v[n-1-y]`), the reflected profile's
  `\Xi'=[T',\chi']` satisfies `\Xi'=-R\Xi R` entry-wise: for `v=u\pm m`,
  `\Xi'[u,v]=w'[\min(u,v)]\,(\chi[n-1-v]-\chi[n-1-u])` and
  `(R\Xi R)[u,v]=w[n-1-\max(u,v)]\,(\chi[n-1-v]-\chi[n-1-u])`, and
  `w'[u]=\tfrac12(\chi[n-1-u-m]-\chi[n-1-u])=-w[n-1-u-m]`,
  `w'[u-m]=\tfrac12(\chi[n-1-u]-\chi[n-1-u+m])=-w[n-1-u]` (both off-diagonal cases checked by hand this
  round). `R` commutes with the chain Laplacian (tridiagonal(2,-1) is reversal-invariant), hence with
  `\Delta_\Pi^{\pm1/2}`; `C_2` is quadratic in `\Xi` with `R`-invariant spectral factors
  (`RD^{\pm1/2}R=D^{\pm1/2}`, trace cyclicity), so `C_2` is reflection-invariant. Chaining:
  `C_2(first k) = C_2(last k)` (reflection) `= C_2(first n-k)` (complement invariance, applied to the last-k
  region). Numerically verified on (n,m,k) = (17,2,8), (17,3,9), (32,3,15), (33,3,17):
  `C_2(k)=C_2(comp)=C_2(refl)=C_2(n-k)` to 10 decimals. The odd-n tanh limit region is the
  complement-reflection of the sharp region, so the agreement at odd n is this identity, not a numerical
  accident. **Consequence for the target:** the 35.7% even-n deficit is a boundary-site artifact of the global
  tanh ramp, not evidence about growth; avenue 1 (compactly supported cutoff, exactly 1 away from the boundary
  and exactly 0 beyond a thin collar) removes it by construction - which is why avenue 1 stays rank 1.

### The growth data (CONDITIONAL/NUMERICAL; corrected per F2/F4/F5/F7)

All numbers from `r2_growth_318.py` (saved output), separation rule `b=m/n`, fitted over `16\le n\le128`
unless stated:

- **Absolute values (F2, D1 headline):** sharp `C_2`: `2.9296e-01` (n=16) `\to1.0126e+00` (n=256).
  `\delta_s=2`: `5.3648e-03\to4.8466e-01`. Ratio smooth/sharp at `\delta_s=2`: `0.0183\to0.4786` - rising with
  n but `<1` at every computed size (0 violations through n=256). `\delta_s=n/4`: ratio `\le8.18e-4`.
  `\delta_s=m`: `1.83e-2\to6.98e-3`.
- **Fitted exponents (F4):** `\delta_s=n/4`: `-0.240` (b=0.05), `-0.011` (b=0.1), `+0.134` (b=0.2) - sign moves
  with b; the b=0.1 sequence is non-monotone (`2.396e-04, 3.835e-05, 6.984e-05, 1.177e-04, 7.335e-05,
  1.211e-04, 1.086e-04`); first-half fits `-1.058/-0.472/+0.314`. `\delta_s=m`: `+0.381/+0.096/+0.029` (the
  stable half per the review). Sharp: `+0.525/+0.479/+0.460` (robust over b). Fixed-`\delta_s` (F4b, new code
  this round so the payload's `+2.21` traces to saved output): `\delta_s=1`: `+1.141` (full) `/+0.937`
  (first-half); `\delta_s=2`: `+2.207/+1.740` - matching the gatekeeper's r1-verified `+2.207` exactly at
  b=0.1; `\delta_s=5`: `+3.933/+3.300`.
- **d=2 (F5):** sharp `+1.816` vs `\delta_s=1`: `+1.042`, `\delta_s=2`: `+1.344` - the comparison points the
  other way; `C_2` one to three orders below sharp at every n; runs use m clamped to 1 over `5\le n\le8`, so
  the physical separation decreases under refinement (caveat carried in the payload).
- **Spectral bands (F3, D2):** bands `r<0.01 | 0.01\le r<0.1 | r\ge0.1` with `r=\lambda_{min}/\lambda_{max}`;
  band weights validated against `C_2^{trace}` and against item-228's recorded two-band statistic (the
  reproduction is exact in `r2_growth_318.py`). n=32: sharp `0.4127|0.4760|0.1113`, `\delta_s=2`
  `0.1960|0.6397|0.1643`, `\delta_s=5` IR share `0.0039`. n=128: sharp `0.5110|0.3670|0.1220`, `\delta_s=2`
  `0.2862|0.5343|0.1794`, `\delta_s=5` `0.2021|0.6041|0.1938`. `\delta_s=n/4`: `0.6322` (n=32) and `0.6703`
  (n=128) of `C_2` at `r\ge0.1`. Under refinement at fixed `\delta_s=2` the IR share grows
  (`0.0013\to0.2862` over n=16..128) but stays below the sharp value. The causal link between this
  distribution and the fitted exponent is **not established** (the payload says so explicitly).
- **Area law (F7):** sharp `\|\Xi\|_F^2=m/2` exactly (control PC-G2). Smooth at fixed `\delta_s=2`:
  `0.0463, 0.1862, 1.2318, 4.6668` over n=16..128 vs sharp `1.0, 1.5, 3.0, 6.5` (b=0.1) - grows faster than
  the sharp value, remains below it over the computed range; reduction by an order of magnitude only for
  `\delta_s\gtrsim m` (ratios at n=64,m=6: `0.8304/0.6944/0.4106/0.0463` for `\delta_s=0.5/1/2/6`).

### The no-go and its scope (unchanged; F10)

The established no-go (317 review-r2 L43, quoted in Target and status) holds exactly within its stated class.
This construction lies outside that class in two clauses (projection; crossing-pair support), measured:
`max|\chi_s^2-\chi_s|=0.250000`; `w` nonzero on 29 pairs vs 3 crossing pairs (n=32,m=3). Therefore this
package does not extend, weaken or close the no-go, and no statement about the no-go's class is changed. The
payload says exactly this.

### Comparison with the original target

The target edge asks for a `C_2` that converges or grows sub-polynomially under refinement (for the smooth
cut), or a derivation that it does not. Round 2 delivers neither, and does not claim either: the fitted
exponents near zero are consistent with sub-polynomial growth but are 4-to-7-point fits on non-monotone
sequences whose sign moves with the separation rule. What round 2 delivers is (i) the closed-form extension -
the derivation-grade object that any convergence proof or bound for the smooth cut must start from, and which
the present package verifies to extrapolator accuracy; (ii) the corrected absolute-value fact (`C_2` below
sharp at every computed size through 256), which is the robust half of the data; and (iii) precise scoping of
what remains (avenues 1-5 below). Under the author directive this is recorded as progress on a critical-path
relaxation without closure.

## Claim classification

- **Established (derived/verified):** (a) the item-228 closed form's hypothesis is real antisymmetry of `\Xi`
  + positive definiteness of `\Delta_\Pi`, and the smooth `\Xi` satisfies it - the closed form applies verbatim
  (identity-level; the Richardson runs confirm the eps->0 limit numerically at rel `\le2.908e-09`); (b) the
  complement invariance `\Xi_{comp}=\Xi` (exact algebra + measured 0.0) and the reflection conjugation
  `\Xi'=-R\Xi R` (entry-wise algebra, both off-diagonal cases; `R` commutes with `\Delta_\Pi`), giving
  `C_2(first k)=C_2(first n-k)` (numerically checked on 4 cases); (c) the two-clause outside-the-class
  measurement (`max|\chi_s^2-\chi_s|=0.25`; support on all `n-m` pairs); (d) the sharp area law
  `\|\Xi\|_F^2=m/2` (exact, controlled).
- **Measured, bounded (CONDITIONAL/NUMERICAL in the ledger vocabulary):** every sequence, ratio, fitted
  exponent, band fraction and norm above - reproducible, confined to the stated `(d, n, m, b, \delta_s)` ranges,
  4-to-7-point fits where they are fits.
- **Established measurement (not a fit):** the 35.7% even-n deficit and its flatness in `\delta_s`; the odd-n
  agreement to `\le4.233e-15` on ten pairs; the `C_2`-below-sharp fact at every computed n through 256
  (0 violations).
- **Conditional:** the sharp-region tension with the dictionary requirement (conditional on the dictionary
  consuming only sharp regions, which is not established; appH L3509-3513 re-read this round confirms no
  exclusion is stated there).
- **Not established (explicitly, in the payload and here):** the causal link between the spectral distribution
  and the fitted exponent; sub-polynomial growth (consistent with, not established); convergence of `C_2`
  under refinement for any smooth family; the continuum limit of the sum; `b_2\ne0`; orders beyond first;
  which regions the dictionary consumes.
- **Conjecture:** none shipped. The r1 mechanism narrative is dropped (D2), not carried as conjecture.
- **Unresolved microscopic/dynamical/continuum step:** the original target itself (Target and status above).

## Proposed changes

One file, applied by the integrator only (I change nothing outside this folder):
`chapters/appH-microscopic-proofs.tex`.

- **Passage anchor (full line, verified unique, occurs exactly once, preceded by a blank line at L3146):**

  `\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}`

  (appH L3147, 111 B. Note: review-r1 quoted the anchor as a line **prefix**
  `\paragraph{Overall sign of the tree-level transfer`; the splice uses the **full line** - splicing on a
  prefix would insert mid-line. The build asserts `lines[3146].startswith(prefix)` and takes the full line as
  the anchor.)
- **Operation:** insert-before (canonical `splice_before`): the payload block goes immediately before the
  anchor line, i.e. directly after the item-228 block (which ends appH L3145, "of \(C_2\), and does not treat
  \(b_2\neq0\) or orders beyond the first."), and before the "Overall sign" paragraph. This is "next to the
  item-228 block" exactly as review-r1 permits.
- **Quoted boundaries of the payload:** first sentence: "Keep the lattice, the regulator
  \(\Delta_\Pi\) and the mean-number sum of the paragraph on the closed form of the first-order mean number,
  but replace the sharp region projection \(1_R\) by the profile ..."; last sentence: "None of this controls
  the growth, derives a bound or a cancellation mechanism, or takes the continuum limit of the sum; it treats
  \(b_2=0\) and first order only, and closes nothing in Problem~A."
- **What is kept:** every existing sentence stays; nothing is replaced, deleted or reworded. The insertion
  adds one `\paragraph` block (298 -> 299 paragraph blocks; +20 lines; POST 10,793 lines). The referent
  heading (item-228, "Closed form of the first-order mean number and its spectral...", appH L3124) is unique
  and unmoved by the splice (build checks S5, S6). The referent is topic-based (no ordinal referents - 316 B1
  lesson).
- **Payload text** (authoritative bytes: `payload_318r2.tex`, CRLF, 4995 B, sha256
  `f9f0795541c36cf62fa8422caa054a9860719d3f9cb0cde3ca6d7590ae08c5ad`; the block below mirrors
  `payload_318r2_src.tex`):

```latex
\paragraph{A smooth boundary profile for the region cut (closed-form extension; conditional and numerical growth data; not closure).}
Keep the lattice, the regulator \(\Delta_\Pi\) and the mean-number sum of the paragraph on the closed form of the first-order mean number, but replace the sharp region projection \(1_R\) by the profile \(\chi_s[y]=\tfrac12\left(1-\tanh((y-n/2)/\delta_s)\right)\) on the first axis, with weight \(w[y]=-\tfrac12(\chi_s[y]-\chi_s[y+m])\) on every pair at separation \(m\), and \(\Xi=[T,\chi_s]\), real antisymmetric and supported on the offsets \(\pm m\), with \(T[y,y+m]=T[y+m,y]=w[y]\) on the first axis.
The width \(\delta_s\) is measured in lattice sites, so a fixed \(\delta_s\) has physical width \(\delta_s/n\to0\) under refinement, and \(\delta_s\) proportional to \(n\) is the fixed-physical-width family.
This construction lies outside the class of the no-cancellation statement of that paragraph in two clauses: the profile is not a projection (\(\max|\chi_s^2-\chi_s|=1/4\)), and the support is not confined to pairs crossing the boundary, \(w\) being nonzero on all \(n-m\) pairs at separation \(m\).
The class and its statement are unchanged, and nothing below extends, weakens or closes it.
As \(\delta_s\to0\) the profile approaches the sharp indicator away from the boundary site.
At even \(n\) the boundary site takes the value \(1/2\) and the measured \(C_2\) differs from the sharp-cut value by \(35.7\%\), flat in \(\delta_s\) down to \(10^{-4}\), measured at \(n=32\), \(m=3\);
at odd \(n\) the limit agrees with the sharp value to machine precision on the ten computed odd-\(n\) pairs, and this is an identity: the complement profile leaves \(\Xi\) invariant exactly, the reflection \(y\mapsto n-1-y\) conjugates \(\Xi\) to \(-R\Xi R\) with \(R\) commuting with \(\Delta_\Pi\), so \(C_2\) of the first \(k\) sites equals \(C_2\) of the first \(n-k\) sites, the odd-\(n\) limit region being the complement-reflection of the sharp region.
The closed form above applies to this \(\Xi\) without modification, since its hypothesis is real antisymmetry of \(\Xi\) and positive definiteness of \(\Delta_\Pi\), and a first-order Richardson extrapolation in \(\epsilon\) of the mean-number sum divided by \(\epsilon^2\) agrees with the closed form to within \(3\times10^{-9}\) relative at \(d=1\), \(n=16,32\) and \(d=2\), \(n=6\).
The growth data are conditional and numerical, over the ranges computed.
At every computed refinement size (\(d=1\), \(n\le256\), separation \(m\) proportional to \(n\)) the smooth-profile \(C_2\) is below the sharp-cut value, with the ratio below 1 at every computed size, rising with \(n\) at \(\delta_s=2\) from \(0.018\) to \(0.48\), while at \(\delta_s=n/4\) it stays at or below \(10^{-3}\) and at \(\delta_s=m\) of order \(10^{-2}\).
A fitted exponent within \(0.1\) of zero over \(n\le128\) at \(b=0.1\) for \(\delta_s=n/4\) is consistent with, but does not establish, sub-polynomial growth under refinement; it is not a bound, not a proof of convergence, the sequence is not monotone, and its sign moves with the separation rule \(b=m/n\) (\(-0.24\), \(-0.01\), \(+0.13\) for \(b=0.05,0.1,0.2\)).
Fixed-lattice-width smoothing raises the fitted exponent (\(\delta_s=2\): \(+2.21\) over \(16\le n\le128\)) while leaving \(C_2\) below the sharp value at every computed \(n\); the sharp-cut exponent is robust over \(b\) (\(+0.46\) to \(+0.53\)).
In two dimensions the comparison points the other way (sharp \(+1.82\) against \(+1.04\) and \(+1.34\) at \(\delta_s=1,2\), separation clamped to one lattice site over \(5\le n\le8\), where the physical separation decreases).
At fixed \(n\) smoothing moves spectral weight away from the region of small eigenvalue ratio \(r=\lambda_{\min}/\lambda_{\max}\), where the weight of the closed form grows without bound; the share of \(C_2\) at \(r<0.01\) at \(n=32\) is \(0.41\) sharp, \(0.20\) at \(\delta_s=2\) and \(0.004\) at \(\delta_s=5\), and at \(\delta_s=n/4\) the weight sits mostly at large ratio (\(0.63\) and \(0.67\) of \(C_2\) at \(r\ge0.1\) for \(n=32,128\)).
Under refinement at fixed \(\delta_s=2\) that share grows with \(n\) (\(0.0013\to0.29\) over \(16\le n\le128\)) but stays below the sharp value, and whether this distribution controls the fitted exponent is not established.
The area-law value \(m/2\) is reduced by an order of magnitude only for \(\delta_s\gtrsim m\); at fixed \(\delta_s=2\) the smooth \(\|\Xi\|_{\mathrm F}^2\) grows with \(n\) (\(0.046\to4.67\) over \(16\le n\le128\)), faster than the sharp value, while remaining below it over the computed range.
The sharp-region tension with the dictionary requirement of Problem~A is conditional on the dictionary consuming only sharp regions, which is not established.
None of this controls the growth, derives a bound or a cancellation mechanism, or takes the continuum limit of the sum; it treats \(b_2=0\) and first order only, and closes nothing in Problem~A.
```

- **Stale passages elsewhere:** none. Round 1 was record-only (no payload, no integrated text), so no
  manuscript sentence states any r1 claim; there is nothing elsewhere to correct. The r1 proposal's wording
  errors are corrected in this record and in the payload, not in `chapters/`.
- **Ledger entry (reports/ledger.md, single-writer - not edited by me):** the corrected numbers a future
  integrator will cite are recorded above with their script sources (F2 sequences and ratios; F4 alpha table
  including the F4b fixed-`\delta_s` values and the convention note; F3 band fractions; F5 d=2 with caveat;
  F7 area-law regimes; F1 deficit and odd-n identity; F10 two-clause scoping). The review's disposition that
  "F4-F10 should be carried into the ledger entry regardless" is satisfied by this record.
- **Bibliography:** no citations, no `.bib` change; `citecheck.py` not applicable (the payload contains no
  `\cite`; the kit's cite-key guard enforces this). **Labels/refs:** the payload adds no `\label` and no
  `\ref` (the kit's new-label and label-existence guards enforce this); `label_index.py` not applicable.
- **Right-margin discipline:** the certificate's log scan reports Overfull \hbox total 0, max 0.000pt, none
  above 2pt - the payload adds no margin breach.

## Verification scripts

All scripts live in this folder and run from the repo root with `python -I` (no repo-internal imports; the
math scripts import numpy/scipy only). The r1 scripts (`smoothcut_318.py`, `growth_analysis_318.py` + outputs)
are **untouched** (D4): the gatekeeper's r1 byte-identical reproduction of them must keep holding.

| Script / output | Checks |
|---|---|
| `r2_limit_318.py` + `r2_limit_318_output.txt` | F1 limit behaviour (even-n deficit 0.3570, flat to `10^{-4}`); F6 prefactor control (`C2_spec` at 0.25 vs `C2_trace`, rel `7.726e-16`; r1 artifact `0.8622214=2\times` documented); F10 measurements (`max\|\chi_s^2-\chi_s\|=0.250000`; support 29 vs 3); Richardson extension (smooth rel `2.908e-09`/`3.417e-10`/`1.858e-09`; sharp `1.15e-07`-`1.17e-07`); controls PC-A..PC-E, PC-E wrong-coefficient control fires. Ends `ALL CHECKS PASS`. |
| `r2_oddn_318.py` + `r2_oddn_318_output.txt` | (A) ten odd-(n,m) pairs, tanh limit vs sharp, rel `\le4.233e-15` all agree; (D) even-n tanh limit `0.2771922742` vs sharp `0.4311107071`, rel `3.555e-01`; (E) identity checks: `max\|\Xi-\Xi_{comp}\|=0.0` exactly and `C_2(k)=C_2(comp)=C_2(refl first-k)=C_2(n-k)` on (17,2,8), (17,3,9), (32,3,15), (33,3,17). |
| `r2_growth_318.py` + `r2_growth_318_output.txt` | F2 sequences to n=256 + ratios (0 violations); F3 band fractions + item-228 reproduction exact; F4 alphas over b, first-half fits, non-monotone sequence; F4b fixed-`\delta_s` alphas (new code, D5); F5 d=2 with clamped-separation caveat; F7 area law (sharp `m/2` exact; smooth norms; regime ratios); controls PC-G1..PC-G4 fire (PC-G3 area-law control on the smooth norm). Ends `ALL CHECKS PASS`. |
| `build_318r2.py` + `build_318r2_output.txt` | Generator: reads `payload_318r2_src.tex` (asserts no CR), CRLF-normalizes via `payload_kit.to_crlf_payload`, escape-survival guard (item 144); 9 FORBID guards + 13 REQUIRE guards with single-site-deletion positive controls (22 custom controls fired, 0 dead); kit `GuardConfig` guards (payload must start `\paragraph{`, end with the house closer `closes nothing in Problem~A.` exactly once; labels/cite-keys/ascii/inline-balance/display-balance/brace-balance/max-inline-90/process-words/closure-claim/escape-tail/double-backslash/orphan-name) -> `payload guards: CLEAN` + 22 kit CTRL lines fired; PRE pin assert; anchor full-line uniqueness; structural checks S1-S7 each with a mutating control that fires (S1 anchor unique; S2 standalone line; S3 preceded by blank; S4 PRE pin; S5 referent heading unique in POST; S6 referent unmoved; S7 payload absent from PRE); `splice_before` + `splice_report`; accounting (lines +20, paragraph blocks +1, payload heading at POST L3147). Ends `BUILD OK`. |
| `cert_318r2.py` + `cert_318r2_output.txt` | Certificate: recomputes POST by independent slice and cross-checks sha256 against the build record (regex on `build_318r2_output.txt`) -> MATCH; F1/F2/D2 correction checks (present and absent clauses); 5 probes (each present in POST, absent from PRE); `payload_kit.compile_cert` copies book+chapters+bib+figs+frontmatter+graphics to `%TEMP%/namcg-318-cert-r2` (outside the repo), runs `pdflatex; bibtex; pdflatex; pdflatex`, scans the log, probes the PDF via `pdftotext`, runs `git diff --check` in a throwaway repo with a trailing-space control that must fire, removes the scratch. Ends `CERT_RESULT PASS`. |

### Reproduction pack (exact commands and expected invariant outputs)

From the repo root, each command independent; `build`/`cert` rewrite only files inside this folder (the cert
writes outside the repo under `%TEMP%` and deletes it):

```
python -I proposals/318-a-smooth-boundary-cut-growth/r2_limit_318.py
```
Expected: ends `ALL CHECKS PASS`. Invariants: smooth Richardson rel `2.908e-09` (d=1,n=16), `3.417e-10`
(d=1,n=32), `1.858e-09` (d=2,n=6); sharp rel `1.171e-07`/`1.154e-07`; `C2_spec(0.25)` vs `C2_trace` rel
`7.726e-16`; deficit `0.3570` flat in `\delta_s` to `10^{-4}`; `max|\chi_s^2-\chi_s|=0.250000`; support 29 vs
3; `PC-E wrong-coefficient control fires: True`.

```
python -I proposals/318-a-smooth-boundary-cut-growth/r2_oddn_318.py
```
Expected: 10/10 odd pairs agree, max rel `4.233e-15`; even-n limit `0.2771922742` vs sharp `0.4311107071`
(rel `3.555e-01`); `max|Xi-Xi_comp|=0.0e+00`; `C2(k)=C2(comp)=C2(refl first-k)=C2(n-k)` on the four listed
cases.

```
python -I proposals/318-a-smooth-boundary-cut-growth/r2_growth_318.py
```
Expected: ends `ALL CHECKS PASS`. Invariants: sharp `2.9296e-01\to1.0126e+00`; `\delta_s=2`
`5.3648e-03\to4.8466e-01`, ratio `0.0183\to0.4786`, 0 violations through n=256; `\delta_s=n/4` ratio
`\le8.18e-4`; bands n=32 sharp `0.4127|0.4760|0.1113`, `\delta_s=2` `0.1960|0.6397|0.1643`; item-228
reproduction exact; `\delta_s=n/4` alphas `-0.240/-0.011/+0.134`; F4b `\delta_s=2` `+2.207` (16..128); d=2
`+1.816/+1.042/+1.344`; `\delta_s=2` norms `0.0463\to4.6668`; PC-G1..PC-G4 fire.

```
python -I proposals/318-a-smooth-boundary-cut-growth/build_318r2.py
```
Expected: ends `BUILD OK`. Invariant pins: `PRE sha256 679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c  1792406 B  CRLF=10772`; payload sha256
`f9f0795541c36cf62fa8422caa054a9860719d3f9cb0cde3ca6d7590ae08c5ad` (4995 B, CRLF=20); `custom guards: CLEAN`,
`custom positive controls: 22 fired, 0 dead`, `payload guards: CLEAN` + 22 `CTRL-*` fired; `anchor L3147, 111 B,
count 1`; S1-S7 PASS with controls FIRED; `POST sha256 5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a  1797401 B  delta +4995`;
`payload POST lines 3147-3166`; `anchor PRE line 3147, POST line 3167`; paragraph blocks `298 -> 299`.
(Re-running rewrites `payload_318r2.tex` byte-identically; the saved `build_318r2_output.txt` was captured via
tee and can be diffed against a re-run.)

```
python -I proposals/318-a-smooth-boundary-cut-growth/cert_318r2.py
```
Expected: ends `CERT_RESULT PASS`. Requires `pdflatex`, `bibtex`, `pdftotext` on PATH. Invariants: `build
recorded POST 5be30a00... 1797401 B -> MATCH`; `F1/F2/D2 correction checks: present and absent clauses all
verified`; `probes: 5, each present in POST and absent from PRE`; `sequence: pdflatex; bibtex; pdflatex;
pdflatex  rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply defined: 0`; `Overfull
hbox: total 0, > 2.0pt 0, max 0.000pt`; `Output written: 708 pages, 4919226 bytes`; each probe `: 1`; `git
diff --check rc=0, 0 lines`; `control (trailing space injected): git diff --check rc=2 -> FIRED`; `scratch
trees removed: True`; `CERT PASS`.

Probe selection note (for re-running the cert): the five probes - 'the complement profile leaves', 'Richardson
extrapolation', 'measured in lattice sites', 'data are conditional and numerical', 'dictionary consuming only
sharp regions' - were each verified absent from every chapter file before selection. Rejected candidates:
'sub-polynomial growth under refinement' (pdftotext hyphen-flattening would merge `sub-\npolynomial`),
'closes nothing in Problem A' (already occurs 6x in PRE - house style), 'grows without bound' (occurs 4x in
appH).

Shared-tooling lines (pasted from the saved outputs):

```
custom guards: CLEAN
custom positive controls: 22 fired, 0 dead
payload guards: CLEAN
CTRL bom FIRED ... CTRL orphan-name FIRED   (22 kit controls, all fired)
PRE   sha256 679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c  1792406 B  CRLF=10772
INS   sha1 e3f8abdf6fed93e728ec8cfa8040584accc87caf  4995 B  CRLF=20
POST  sha256 5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a  1797401 B  delta +4995
BUILD OK
build recorded POST 5be30a00... 1797401 B -> MATCH
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
CERT PASS
CERT_RESULT PASS
```

(`CTRL` lines are elided here for length; all 22 appear in `build_318r2_output.txt`. `payload_kit.py
selftest` is not re-run by this package; the kit was exercised through `build_318r2.py` and `cert_318r2.py`,
whose controls include the kit's own positive controls.)

## Decisions Taken

- **D1 (headline) - option (b), absolute-value-first.** The payload leads with the robust fact (`C_2` below
  the sharp value at every computed size through n=256, ratio rising but never reaching 1) and reports fitted
  exponents as secondary, with the review's own "consistent with, but does not establish" wording. Reason: the
  absolute-value fact is a measured bounded statement with 0 violations over the computed range, while the
  exponents are 4-to-7-point fits whose sign moves with b (F4); leading with the latter would repeat the r1
  error in a new place. This favours the infrared derivation: it keeps the sub-polynomial question alive
  (the ratio data is the quantitative content of "no growth obstruction found yet") without overclaiming
  convergence. Rejected: (a) exponent-only - still foregrounds the fragile object; (c) keep current headline +
  caveats - review-r1 notes (c) "reads as a discouraging result the data does not support".
- **D2 (mechanism) - replace with the corrected band fractions.** Reason: the review calls this "the most
  informative and costs one table"; the band fractions are measured (my run reproduces the gatekeeper's
  independent band computation and item-228's recorded statistic exactly), they correct the fixed-n causal
  clause (weight moves **away** from the divergent region at fixed n) and state the refinement clause (IR
  share grows with n but stays below sharp), and the causal link to the exponent is explicitly not
  established. Rejected: dropping the spectral content entirely (loses the package's only spectral
  information, and the band data is what avenue 1 will need); reclassifying the r1 narrative as conjecture
  (strictly weaker than the measured data, and its central causal clause is contradicted - carrying it even
  as conjecture risks future miscitation).
- **D3 (payload vs record-only) - ship the payload.** Reason: derivation-first priority. The
  Richardson-verified closed-form extension to smooth `\Xi` (rel `\le2.908e-09`) is a derivation-grade fact
  that every future smooth-cut construction consumes (the closed form's hypotheses are exactly the two the
  smooth construction satisfies), and review-r1's own "Scope of what is established" identifies it as "the one
  thing in this package that is derivation-grade". The review permits a payload in r2 "only after F1, F2 and
  F3 are corrected and only with a payload compile certificate": F1, F2, F3 are corrected above and the
  certificate passes (`CERT_RESULT PASS`, 0 margin breaches, 5/5 probes). The payload is scoped to the
  verified closed-form extension plus bounded CONDITIONAL/NUMERICAL ranges, with no conjectured mechanism and
  no closure language. Rejected: record-only (safe, but leaves the verified extension out of the manuscript
  record for no risk saved - the certificate is clean and the scope guards are enforced by the build).
- **D4 - r1 scripts untouched.** F6 is fixed by a new control in `r2_limit_318.py` (spectral-vs-trace
  comparison with a firing wrong-coefficient control), not by editing `smoothcut_318.py` L129-131 in place:
  the gatekeeper's r1 byte-identical reproduction of the r1 scripts must keep holding (pinned-file supersession
  discipline; audit trail).
- **D5 - F4b added as new code** in `r2_growth_318.py` (fixed-`\delta_s` alphas for `\delta_s=1,2,5`) so the
  payload's `+2.21 over 16\le n\le128` traces to a saved script output (rule 7); it matches the
  gatekeeper-verified r1 value `+2.207` exactly at b=0.1.
- **D6 - F4 convention discrepancy recorded, not resolved by citation.** The review's b\ne0.1 alphas do not
  reproduce under the separation convention saved in `r2_growth_318.py` (b=0.1 matches exactly in every
  family); a floor-m hypothesis was tested inline but not saved, so per rule 7 only the saved numbers are
  cited. The qualitative conclusions are convention-independent. Flagged for the gatekeeper (Special
  instructions) in case the review's convention should be pinned in a future script.
- **D7 - closer wording** "closes nothing in Problem~A." (house style: 6 prior uses in current appH; the kit's
  closer guard requires it exactly once at the payload end).
- **D8 - referent is topic-based** ("the paragraph on the closed form of the first-order mean number" -> the
  unique item-228 heading at L3124); no ordinal referents anywhere (316 B1 lesson: ordinals drift on
  integration).

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires from this package: Problem A remains OPEN / PROGRAMME CONDITIONAL;
the closed-form extension is a verified sub-fact within the item-228 identity family, not the target; no label,
scope, priority or core assumption changes; no structural change to the NAMCG core. Review-r1 returned
MILESTONE: none for r1, and r2 adds corrections plus a scoped, certified record of the same fact - progress on
a critical-path relaxation, first-progress class, not a milestone. The gatekeeper decides.

## Status-label recommendation

**None.** Derived from the current sources: the problem-ledger appendix (appH L16-17, quoted verbatim above)
and Chapter 17's stated scope require A, B, C, D1, E, F, G-derived and N; Problem A's label reads "Status:
OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." - unchanged by
this package, and this package proposes no change to any label, priority or completion classification. The
critical-path set is unaffected.

## Author decision needed

**None** from this package. The three RESEARCHER-DECISION questions are decided (D1-D3). The STRUCTURAL
full-scan mechanism issue (review-r1's last paragraph; ledger item 228) remains routed to the author; I do not
re-route or resolve it, and this package claims no full scan.

## Remaining open step

The original target - "a `C_2` that converges, or grows sub-polynomially, under refinement" for the smooth
cut, or a derivation that it does not - remains open. What would still be needed, ranked as review-r1 ranks
the relaxations (with what transfers from this package):

1. **Compactly supported smooth cutoff at fixed physical width** (rank 1): `\delta_s=c\,n` with a profile
   exactly 1 away from the boundary and exactly 0 beyond a thin collar. Removes the global-ramp 35.7% deficit
   (F1) by construction, keeps the physical-width scaling the data associates with `\alpha\approx0` (F4), and
   attacks the sharp-region tension head-on. A hypothesis the data points at, not a derivation. **Transfers
   from this package:** the closed-form extension applies verbatim to any real antisymmetric `\Xi=[T,\chi]`
   (hypotheses checked), so the new profile needs no new closed-form work - only the eps->0 Richardson check
   and the growth computation; the band machinery and the ratio-vs-n diagnostic carry over unchanged.
2. **Resolve which regions the dictionary actually consumes** (rank 2; appH L3509-3513, re-read this round):
   prerequisite - if smoothed regions are admissible, avenue 1 becomes decisive; if not, the cut-profile
   clause is closed off and avenues 3-4 dominate. **Transfers:** the F8 finding (the tension is conditional
   on this reading, and appH L3509-3513 states no exclusion) is exactly the evidence this avenue needs.
3. **The observable clause** (rank 3; the rank-2 frontier edge
   `A.omega-eps-dictionary-observable-cancellation`): independent object, untouched by this package.
4. **A different regulator `\Delta_\Pi`** (rank 4): the only avenue that could make the mechanism a theorem in
   either direction; highest cost. **Transfers:** the band fractions quantify where the closed-form weight
   sits relative to the spectrum, which is the input any regulator change would re-measure.
5. **Extending the no-go class** (rank 5, demoted in review-r2 L49): not pursued; this package does not
   revive it.

Also unresolved within the package's own scope: a bound (not a fit) on `C_2` growth under refinement for any
fixed-physical-width smooth family; the continuum limit of the sum; `b_2\ne0`; orders beyond first.

## Special instructions for the gatekeeper

- **Scope limits - what the payload must not be read as asserting:** no mechanism is claimed (the band data is
  descriptive; the causal link is explicitly "not established"); no bound, no convergence, no sub-polynomial
  growth is claimed ("consistent with, but does not establish"); the no-go class and its statement are
  unchanged and the construction lies outside it in two clauses; Problem A is not closed and no label is
  touched; spacetime and the metric remain emergent (the package touches neither); "derivation-grade" is not
  claimed for the package as a whole - only the closed-form extension carries that weight, as review-r1's own
  scope section grants.
- **What to re-check:** (i) the Richardson rel errors and the flat 35.7% deficit (re-run `r2_limit_318.py`;
  invariants in the reproduction pack); (ii) the reflection algebra `\Xi'=-R\Xi R` - the entry-wise check is
  in Research above (both off-diagonal cases; `R` commutes with the chain Laplacian by reversal-invariance of
  tridiagonal(2,-1)) and numerically in `r2_oddn_318.py` section E; (iii) the F4 b\ne0.1 convention
  discrepancy (D6) - my saved convention is in `r2_growth_318.py`'s docstring; the review's b\ne0.1 values may
  use a different rounding of m; b=0.1 matches exactly under both; (iv) the PRE/POST pins and every kit line
  (re-run `build_318r2.py` and `cert_318r2.py`; the cert needs pdflatex/bibtex/pdftotext and writes only
  outside the repo, then deletes the scratch); (v) the guard coverage: 9 FORBID + 13 REQUIRE guards with
  single-site-deletion controls, 22 custom + 22 kit controls fired, S1-S7 structural checks with mutating
  controls; (vi) the anchor is the **full** L3147 line, not the review's prefix quote.
- **Not applicable:** `citecheck.py` (no bib change, no citations); `label_index.py` (no new labels/refs);
  `payload_kit.py selftest` (the kit was exercised through the build and cert, whose controls include the
  kit's own positive controls).
- **The round-1 record stays as-is:** `proposal-r1.md`, `review-r1.md`, the r1 scripts and outputs are
  untouched; this file does not overwrite any earlier round.