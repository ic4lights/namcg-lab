# JOURNAL - item 244, round 1

Edge `B.nonblock-h2-empty-cell-spectral-input` (rank 10, minted post-243, chain-3 head).
Researcher, 2026-12-20. Round 1.

**No status/priority/completion label was added, removed or changed.**

## Order of work

1. **Source reading (digest + targeted reads).** Read `CLAUDE.md`, `.claude/agents/researcher.md`,
   `proposals/243-b-zero-cell-occupation-generic/review-r2.md` in full, the live
   `chapters/appH-microscopic-proofs.tex` Problem B region (L2180-2540, post-243 numbering),
   `chapters/ch17-agenda.tex` L630-700 (`sec:ch17-order`, the gate passage), `reports/ledger.md`
   blocks `## 241`/`## 242`/`## 243`, and `reports/graph/frontier.yaml` edge record
   `B.nonblock-h2-empty-cell-spectral-input` (targeted reads, never full). `make_digest --check`
   prints `DIGEST CURRENT` but the tree is dirty (`chapters/appH-...tex` carries the uncommitted
   item-243 payload), so the digest was used for navigation only and every cited line was read
   live. No file was unreadable.

2. **Verified line pointers (rule 1).** Post-243 repin checked against the live file:
   Problem B status L2202-2205; Problem B missing step L2225-2234; item-235 classification
   L2236-2286; doubling-gluing record L2288-2307 (`tau=1, sigma=0` at L2296); connection-sector
   record L2330-2371 (`(tau,sigma)=(lambda,0)`, `2n` even, L2349-2355); Friedrichs paragraph
   L2309-2328; stationarity assembly L2373-2401; per-ray paragraph L2402-2446; equivariance
   classes L2447-2474; item-241 obstruction L2475-2490; item-242 apex paragraph L2491-2502;
   item-243 payload L2503-2527; anchor `Which first law is established` L2528. All match the
   dispatch and the frontier's `post243_missing_step_repin_CORRECTION`.

3. **Reading of the target.** The edge asks for the spectral input that replaces the uniform-cone
   `mu = 0` channel on per-ray data whose open zero cell is empty. Item 243 proved that on every
   *recorded* datum (`T = 1`) the cell is empty and the channel is nevertheless present; the
   deliverable is therefore the object on data where the cell is empty AND `tr M(0) != 2`.

4. **First structural computation.** The Bessel sum `D(x) = sum_k d_k e^{-x} I_{mu_k}(x)` and the
   uniform reference `sum_{m in Z} e^{-x} I_{|m|/n}(x)` were computed at several `x`. The uniform
   sum is `x`-independent to machine precision at every `n` checked, and the deficit on the
   item-243 counterexample family is a clean power of `x`. This is the mechanism the item-241
   obstruction names; it is now quantified exactly.

5. **CORRECTION to step 4.** Two statements in step 4 came from the exploratory script
   `explore244_a.py`, whose root scanner `certified()` used a local-minimum threshold
   `a[1:-1] < 1e-3` that is too tight on its 2e-4 grid and silently dropped simple roots
   (40 roots found where ~120 are expected at `n=2, eta=0.3`). The diagnostic
   `diag244_a.py` exposed this. Step 4's "uniform sum is x-independent to machine precision at
   every n checked" is FALSE at small x: the uniform integrand is `n + O(e^{-2x})`, measured at
   `1.999992256` for `n=2, x=5` (V7). It is machine-precision only for `x >= 20`. Step 4's
   "clean power of x" for the deficit was an artifact of the undercounted root set. Both
   statements are superseded by the closed-form analysis below.

6. **Dead end: numerical root finding abandoned for a closed form.** Rather than repair the
   scanner I derived the certified set analytically. With `A(mu) = P(mu) J`, `J = diag(e^eta,
   e^{-eta})`, one has `det A = 1`, `tr A = 2 cosh(eta) cos(pi mu)` and `M = A^{2n}`, so
   `tr M = 2 T_{2n}(cosh eta cos pi mu)` (Chebyshev). The certified roots solve
   `cosh eta cos(pi mu) = cos(pi k/n)`, `k = 0..n`, i.e. `mu = +-u_k (mod 2)` with
   `u_k = arccos(cos(pi k/n) sech eta)/pi in (0,1)`. `explore244_b.py` verified this against a
   brute-force tangential-robust scan, 18/18 families.

7. **Mathematical error caught by my own check (B1).** I first asserted `d = 2` at every
   certified root for `eta != 0`. Wrong: I had conflated the root equation
   `cosh eta cos(pi mu) = cos(pi k/n) sech eta` with `tr A = 2 cosh eta cos(pi mu)`. At a root
   `tr A = 2 cos(pi k/n)`, so `k = 0, n` are PARABOLIC (`d = 1`, `M` a non-trivial shear) and
   `0 < k < n` are ELLIPTIC (`A^{2n}` conjugate to `I`, so `M = I`, `d = 2`). The `||M - I||`
   values printed by B1 confirm this exactly. The parabolic deficit is what removes one unit of
   theta mass.

8. **Second mathematical error caught before publishing.** I predicted `D -> n+1` and a linear
   divergence `C_ray ~ X/2`. Wrong, because `D` must be weighted by the multiplicities, not by 2
   everywhere. With the correct weights the parabolic deficit removes exactly one unit and
   `D -> n`, so `C_ray` CONVERGES. Confirmed: `D(300) - n` is at machine precision for
   `n = 1..5`, `eta = 0.1..2.0` (V4).

9. **Tooling defect found and fixed: `scipy.special.ive` with a negative order.** `ive(v, z)`
   is `iv(v,z) exp(-|z|)`, and for `v < 0` non-integer it is the divergent second solution, not
   `I_{|v|}`. My first lattice test fed it the signed lattice and returned `-3.3e20`. The spectral
   representation `eq:per-ray-bessel-sum` runs over `mu_k >= 0` only, so no negative order ever
   occurs; the corrected tests use non-negative orders exclusively. A second instance of the same
   bug was in the V6 yardstick, where I had written `ive(xg, 0.0)` (order `x`, argument `0`)
   instead of `ive(0.0, xg)`.

10. **Multiplicity test made scale-aware.** The first SVD test used a fixed threshold
    `sv[0] < 1e-8` and misclassified 6 of 30 elliptic roots at `n=4, eta=0.7`: the round-off in
    the product `A^{2n}` grows with `mu` (measured `1.6e-8` at `mu = 7.7`, against a parabolic
    nilpotent part of size `7.6e1` at the same `mu`). `diag244_v2.py` localised this. The test is
    now relative to `||M||_F`; 96 roots over five families then agree with the rule with zero
    mismatches (V2).

11. **The pair-sum lemma, derived and verified.** For `a in (0,1)`,
    `S(a,x) = sum_{j>=0} e^{-x} I_{a+2j}(x) + sum_{j>=0} e^{-x} I_{(2-a)+2j}(x) = 1/2 + O(e^{-2x})`.
    Probed directly at `a = 0.07, 0.25, 0.4, 0.61, 0.9`: `S = 0.500020554, 0.500011907,
    0.500002581, 0.499989477, 0.499978173` at `x=5`, and `1/2` to `1e-9` for `x >= 20`. The
    endpoints `a = 0` and `a = 1` are degenerate (the two lattices coincide) and are excluded;
    this is exactly why `eta > 0` matters, since it moves `u_0` and `1 - u_0` strictly inside
    `(0,1)`. Mechanism: Poisson summation on a spacing-two lattice of Bessel orders, the
    correction coming from the endpoint `theta = pi` of the Schläfli integral.

12. **The mechanism, assembled (V9).** `D(x) = sum_k w_k S(u_k, x)` with `w_k = 1` on the
    parabolic sector `k in {0,n}` and `w_k = 2` on the elliptic sector `0 < k < n`, so
    `D = 2*(1/2) + (n-1)*2*(1/2) = n`. Verified against the direct Bessel sum to `1e-9` at
    `x = 40` for `n = 2,3,4,5`. The positive control (all weights 2) gives `n+1`, which is
    precisely the failure mode of step 8.

13. **Answer to the frontier question.** On per-ray data whose zero cell is empty, the spectral
    input replacing the missing uniform-cone channel is the pair of split parabolic shears at
    `+-u_0` and `+-(1-u_0)`, each of weight one, whose pair sum is `1/2` - the same theta mass
    the `mu = 0` channel carried, redistributed by the shear. The certificate is the certified
    theta mass `sum_k w_k / 2 = n`, NOT the inequality `tr M(0) > 2`. `C_ray` converges on the
    whole constant-`tau` family including the item-243 counterexample interval: drift from
    `X=100` to `X=400` is at most `2.9e-5` (quadrature level), against `-6.2` over the same
    range for the item-241 divergent data set (V5, V8).

14. **Reproduction against a repository number (V6).** The machinery reproduces the item-241
    recorded coefficient `-1/sqrt(2 pi)` of `C_ray(X) = -(1/sqrt(2pi)) sqrt X + O(1)`
    (appH L2485). At `n=1` every order is an integer, the plane identity of V7 holds exactly and
    `C_ray(X) = -(1/2) int_0^X e^{-x} I_0(x) dx` exactly; the machinery matches that yardstick
    to `2.5e-7` at `pts = 16000`, with second-order convergence measured (`-3.9e-6, -9.8e-7,
    -2.4e-7, -6.1e-8` for `pts = 2000..16000`). At `n=2` the machinery and the yardstick differ
    by the CONSTANT `-0.12500x`, which is the uniform `C_ray` - constant in `X` to `1e-5`.
    Restoring the `mu = 0` atom makes `C_ray` converge (`C(100) = -0.125001`,
    `C(400) = -0.125004`) where removing it diverges (`C(400) = -8.101`). This isolates the
    item-241 mechanism as the missing ATOM, not the emptiness of the cell.

15. **Discrepancy found (rule 1), reported not resolved.** appH L2524 states
    `eta*(n) = pi/(2n) + pi^3/(48n^3) + O(n^{-5})`. The threshold solved numerically from the
    exact condition `cosh(eta*) cos(pi/(2n)) = 1` agrees with that expression to 1.7% at `n=2`,
    0.32% at `n=3`, 0.10% at `n=4`, 0.041% at `n=5`, 0.0025% at `n=10`. The `O(n^{-5})`
    remainder is simply not small at `n=2`. I did NOT attempt a corrected asymptotic: the
    expression is stated with a remainder and is not false. The cell-boundary identity
    `mu_1(eta*) = 1/(2n)` is exact and verified to `1e-12` for `n = 2,3,4,5,10`.

16. **Quadrature precision, measured not assumed.** The V6a agreement is limited by trapezoid
    error, not by the mathematics: the deviation falls by 4x per doubling of `pts`. `pts=16000`
    is used with a tolerance of `1e-5`. The V5 convergence drifts (`5.6e-6` to `2.9e-5` from
    `X=100` to `X=400`) are the same second-order effect and are two to five orders of magnitude
    below the `-6.2` drift of the divergent control.

17. **Payload, guards and certificate.** [SUPERSEDED in part by step 21 and by
    `proposal-r2.md`: the shipped authored file is 4336 B LF / 4399 B CRLF and the
    POST quoted below is superseded by 1389024 B = PRE + 4399.  The numbers in this
    step are kept verbatim as the r1 record.]
    `payload_src_r1.tex` (LF, 4246 B, ASCII) carries no
    new `\label` and one verified `\eqref{eq:per-ray-bessel-sum}` (defined once at appH:2480,
    used three times - checked with `scripts/label_index.py`). `gen244_r1.py` pins PRE by sha1
    and length, runs 13 local guards, 7 with an injected local control (11 fired) and the
    remainder covered by the kit's controls, except the `no \cite` and `no \ref` guards, which
    are guard-only, plus the 22 kit controls, and splices before the
    unique anchor. PRE sha1 `364b0faf9b23d14f388f11ed2260f54c6f015d30`, 1384625 B; POST
    1388932 B = PRE + 4307 (the payload) [SUPERSEDED: 1389024 B = PRE + 4399,
    step 21 and `gen244_r2.py`], recomputed independently by slicing. `cert244_r1.py`
    builds out-of-repo copies and runs the kit certificate: the REAL payload gives
    **CERT PASS** with 0 undefined references, 0 undefined citations, 0 multiply-defined,
    **0 Overfull hbox above 2pt (max 0.000pt)**, the paragraph probe found, `git diff --check`
    clean, 587 pages. The `--ctrl` variant splices a 200-character unbreakable `\texttt` word
    and gives **CERT FAIL with 1 Overfull hbox of 740.846pt**, so the zero-overfull claim is
    not vacuous. Both scratch trees were removed.

18. **Final verification run.** `verify244_r1.py`: **92/92 checks PASS, 12/12 positive controls
    FIRED, exit 0**, 85.5 s, inside the 240 s internal budget and the 290 s wall-clock cap.

19. **No status/priority/completion label was added, removed or changed.** Problem B is left
    OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The payload closer states the scoped boundary
    and that Problem B remains open and PROGRAMME CONDITIONAL. No file outside
    `proposals/244-b-empty-cell-spectral-input/` was written; no git write command was run.

20. **Two self-initiated payload corrections before the pack was closed** (applied by
   `edit244_payload.py`, which is idempotent and asserts a single anchor per edit).
   (a) The clause "which is the Poisson-summation statement ... the correction coming from the
   endpoint theta=pi" asserted an origin for the correction that I had NOT derived: my endpoint
   counting predicted a correction proportional to cos(pi a), which the measurements at
   a = 0.25, 0.4 did NOT reproduce. Replaced by an explicit statement that the coefficient of
   the correction is not determined here. (b) "the per-ray heat-trace constant converges: the
   linear coefficient lim[D(x)-n] vanishes" used "linear coefficient" for something that is not
   one. Replaced by "the integral defining the per-ray heat-trace constant converges", which is
   what V5 and V8 measure. Both edits were followed by a full regeneration (11 local controls +
   22 kit controls, guards failed 0) and a full certificate re-run.

21. **Final pins, recomputed live (not from memory).** PRE appH sha1
   `364b0faf9b23d14f388f11ed2260f54c6f015d30`, 1384625 B, 7070 CRLF, and re-checked after all
   work to be unchanged. Authored payload (LF) sha1
   `f0c965df31cc7147f01dba428e5087a34db2609f`, 4336 B. Payload CRLF sha1
   `3c0708b3a119b28af396fa87838db8f0a7fdfd4b`, 4399 B. Spliced appH sha1
   `2f9b80b717ad3da1bb734c137f5655c833ef93c0`, 1389024 B = 1384625 + 4399. Certificate:
   real payload CERT PASS with 0 undefined references, 0 undefined citations, 0 multiply
   defined, 0 Overfull hbox above 2pt (max 0.000pt), probe found once, `git diff --check`
   clean, 587 pages; control variant CERT FAIL with one Overfull hbox of 740.846pt. Both
   out-of-repo scratch trees removed. `verify244_r1.py` still 92/92 PASS, 12/12 controls fired.

<!-- more steps appended below -->
<!-- ============================================================ ROUND 2 ====
Item 244, round K=2, 2026-12-20.  Dispatch: PURE REVISION of review-r1.md
(sha1 cf5576244a6f50aebb2facac12731a1b9aed3941, 23479 B), verdict "ACCEPT WITH
REQUIRED REVISIONS ... Revise, then integrate ... After the five corrections
below, the package is acceptable as a conditional, narrowly scoped bounded
positive".  No new physics, no new claims, no scope expansion.  Every r2 artifact
uses a new filename; no r1 artifact is replaced (the two r1 documents named by
corrections 3 and 5 receive only the gatekeeper's own minimal text corrections,
step 33).  All runs under hard timeout caps; no backgrounded runs.
========================================================================== -->

22. **Round-2 inputs re-hashed live (the F1 discipline).** `review-r1.md` re-hashed
    and read in full.  Its two corrected ```latex``` blocks were extracted from the
    file programmatically and compared byte-for-byte with the literals I inserted
    (guard E10 of `edit244_payload_r2.py`, which reads the pinned review and re-derives
    both blocks), so the transcription is machine-checked rather than trusted.  PRE
    `chapters/appH-microscopic-proofs.tex` re-hashed:
    `364b0faf9b23d14f388f11ed2260f54c6f015d30`, 1384625 B, 7070 CRLF; the anchor
    `\paragraph{Which first law is established (conditional; not closure).}` occurs once,
    at byte 365104 / line 2528, preceded by a CRLF blank line.  `payload_kit.py selftest`:
    `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.

23. **Correction 1 (F5 + F3 + F11) applied.**  The review's 13-line snippet replaces
    r1 payload L26-36 verbatim.  Effects, all text-only: the pair-sum lemma is no longer
    introduced as "The identity is what the computation establishes" but as something
    "which the computation establishes and does not prove", with the decay rate attributed
    to the numerics and an explicit statement that neither an analytic proof of `S` nor the
    coefficient of the correction is supplied; the Poisson-summation origin claim is
    downgraded to "a mechanism reading, not a derived statement"; the Schlafli-endpoint
    attribution is gone; and the comma splice across the display (F11) is resolved.  The
    display itself is untouched: check H4 proves the equation environment containing
    `S(a,x)` is byte-identical between the r1 and r2 canonical payloads.

24. **Correction 2 (F4) applied.**  The review's 8-line snippet replaces r1 payload
    L47-50 verbatim.  The false identification clause ("that is the same theta mass that
    the mu=0 channel carried on the uniform cone, redistributed by the shear") is deleted
    and replaced by four statements: the split parabolic pair carries theta mass one; no
    part of the certified mass is inherited from the uniform-cone mu=0 channel; that
    channel carries the non-integrable term identified in the obstruction above; and the
    finite mass n on the uniform cone comes from the bulk lattice.  The convergence
    statement now rests on `u_0 = pi^{-1} arccos(sech eta)` being strictly positive for
    every `eta > 0`.

25. **Audit that the deleted sentences carry no load.**  Correction 2 removes text that
    other scripts might have keyed on.  Seven phrases from the deleted and rewritten
    sentences were tested against the r2 payload, `verify244_r1.py`, `gen244_r1.py` and
    `cert244_r1.py`: none occurs in any of them (check H7, with an injected control that
    fires).  No check anywhere in the pack depends on the deleted identification sentence.

26. **What must survive survives.**  H3: the scoped closer is byte-identical to the r1
    payload's, `PROGRAMME CONDITIONAL` occurs exactly once, and the payload ends with it.
    H4: the pair-sum display is byte-identical to r1.  H5: three `\eqref` to
    `eq:per-ray-bessel-sum`, no new `\label`, `\ref` or `\cite`, and that label defined
    exactly once in `chapters/`.  H6: no closure claim and no `Status:` / `Priority:` /
    `Completion:` string anywhere in the payload.  H1: right-margin hygiene on the 21 new
    snippet lines (longest 92 B against a 100 B limit) and payload-wide on the two
    quantities that can actually produce an Overfull hbox - the longest unbreakable word
    (54 B) and the longest inline-math body (57 B against the kit's 90).  The longest
    source line (115 B) is unchanged from r1 and is informational only: LaTeX breaks prose
    at spaces, and the whole-book certificate reports 0 Overfull hbox.

27. **Correction 4 (F2 + F6) applied in a new generator.**  `gen244_r2.py` deletes the
    dead control (r1 generator L139-141, whose `is None if False else True` construct
    never called `splice_before`) and the tautological control (r1 L60-61), and makes the
    label mutation real (`payload + b'\n\label{x}\n'` instead of the no-op replace).  Every
    counted control now calls the predicate it claims to test.  Live: 10 local guards,
    19 injected positive controls all firing, 22 kit positive controls, `guards failed: 0`,
    exit 0.  The two r1 guard-only residues (`no \ref`, `no \cite`) are now controlled as
    well, so the F7 wording problem does not recur in r2.

28. **A self-inflicted near-miss of exactly the r1 defect class.**  My first G4 control,
    "a removed r1 command is caught", was SILENT: the r2 payload no longer contains
    `\theta`, so `canon.replace(b'\theta', b'theta')` was a no-op and the control tested
    nothing - the same vacuous-mutation defect as r1's F6, in my own r2 code.  Replaced by
    a real command substitution (`\operatorname{sech}` to `\mathrm{sech}`), which fires.
    Recorded here because a silent control is invisible unless the count is checked.

29. **Canonical CRLF payload shipped (F8, item-243 convention).**
    `payload_244_r2_canonical.tex`: sha1 `a9d39b03dbeb4df0433290a2e347fb8b83c9f72f`,
    4871 B, 67 CRLF, ending CRLF CRLF, pure ASCII, no BOM.  It is cross-checked
    byte-for-byte against `kit.to_crlf_payload(payload_src_r2.tex)` inside both the
    generator and the certificate, so the canonical file cannot drift from its authored
    source.  The generator's r1 docstring promised a "byte report" it never wrote; r2
    honours the claim and writes `gen244_r2_byte_report.txt`.

30. **Verification pack.**  `verify244_r2.py` = PART A (the r1 numeric pack re-run in
    full, its budget clock reset so the two parts do not share one deadline) + PART B
    (7 text-surface checks H1-H7) + PART C (28 numeric checks N1-N4 for the two corrected
    sentences).  Live: **127/127 checks PASS, 36/36 positive controls FIRED, exit 0**,
    85.4 s, inside the 240 s internal budget.  Every PART C control applies the SAME
    predicate to a mutated input and requires it to return False; none is a standalone
    arithmetic assertion of its own.

31. **PART C numbers, all measured this round (none copied from r1).**  N1: the parabolic
    pair carries theta mass 1.000000000000 and the whole certified set carries n, for
    n = 1, 2, 3, 5 at eta = 0.3, 0.8, with `|u_n - (1-u_0)| <= 1.1e-16`.  N2 at x = 20:
    bulk lattice + mu=0 atom = 1 / 2 / 3 to within 4.7e-14, the bulk lattice ALONE
    deviating by 0.0898, and the atom within 0.64% of `(2 pi x)^{-1/2}` = 0.089206206.
    N2b: `I(400)/I(100) = 2.094400` against the sqrt-law `19/9 = 2.111111` (0.79%), so the
    atom's tail integral diverges and cannot be part of a finite theta mass.  N3:
    `u_0 > 0`, `u_k` strictly increasing and `u_n = 1 - u_0` for n = 1..4 at
    eta = 0.05, 0.3, 1.0; `u_0/(eta/pi) -> 1` with deviation 1.67e-05 at eta = 0.01 and
    4.16e-04 at eta = 0.05 (the leading law is `u_0 = (eta/pi)(1 + O(eta^2))`); at
    eta = 0, `u_0 = 0` exactly, where the parabolic pair collides.  N4 at a = 0.25:
    `S - 1/2 = 5.9339e-10` at x = 10 and `2.0228e-13` at x = 14, nine times above the
    2.2e-14 double-precision floor, giving a resolved rate 1.995984 with `|rate - 2| =
    0.0040`.  Controls: a parabolic weight of 2, a dropped parabolic pair, the bulk lattice
    alone, the atom alone, an integrable kernel, eta = 0, a broken mirror, a reversed
    offset order, x = 18 (below the floor) and a wrong denominator - all ten fire.

32. **Certificate.**  `cert244_r2.py`, out-of-repo, on the splice of the canonical
    payload into a COPY of appH.  REAL run **CERT PASS**: `rc=[0,0,0,0]` for
    pdflatex; bibtex; pdflatex; pdflatex; 0 undefined citations, 0 undefined references,
    0 multiply-defined, 0 bibtex warnings; `Overfull hbox: total 0, > 2.0pt 0, max
    0.000pt`; **587 pages**, 4163329 bytes; the paragraph probe found once; throwaway-repo
    `git diff --check rc=0` with the injected trailing-space control firing (`rc=2`);
    both scratch trees removed.  CONTROL run **CERT FAIL as required**: one Overfull hbox
    of **1469.141pt** from a 300-character unbreakable inline-math run, so the
    zero-overfull claim is not vacuous (item 117, item 243 r1).  The spliced POST is
    sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1389496 B = PRE 1384625 + payload
    4871, identical to the generator's independent prediction - the two scripts pin each
    other.  POST is held in memory and not written into the repository.

33. **Documentation corrections applied to the r1 documents (corrections 3 and 5).**
    `proposal-r1.md` L247 and L350 both read `PRE 1384625 + 4446 = POST 1389024`; the
    string occurs twice identically and both are corrected to `4399` (1384625 + 4399 =
    1389024).  Its Scripts-table claim "13 local guards each with an injected positive
    control" is replaced by the review's wording.  `JOURNAL.md` step 17 receives the same
    wording correction and its stale numbers (4246 B, POST 1388932 = PRE + 4307) are
    marked SUPERSEDED in place, the r1 text kept verbatim (F9).  Decision: the r1
    documents are corrected in place rather than superseded by a new file, because
    corrections 3 and 5 name them explicitly and a blocking finding left unaddressed in
    the reviewed record is worse than a two-token edit; no r1 mathematics, claim, verdict
    or status was altered.  `proposal-r1.md` is now sha1
    `4cf16d190f0989fbc489cb8bff1b6e1072a0803c`, 35480 B.

34. **Dead ends recorded (F10).**  `explore244_c.py` is a dead end: its output file is
    0 bytes, it was never run to completion, and what it was to compute (the true per-ray
    Bessel integrand `D(x)`) is computed by `verify244_r1.py`'s `D_of` under V4/V5 with a
    far stronger tolerance.  It is listed in the r2 Scripts table alongside
    `explore244_a.py`, which is superseded because its root scanner undercounts tangential
    double roots - a caveat the gatekeeper confirmed real with its own naive scan.  I did
    NOT populate `explore244_c_output.txt`: running it would add no evidence this pack
    does not already carry, and a pure revision round adds no new computation.

35. **Two imprecisions found IN the corrected snippets themselves (reported, not fixed).**
    (i) Snippet 2 ends with "the certified set is a spacing-two lattice"; strictly, the
    certified set is a union of `2(n+1)` spacing-two lattices, offset by `u_k` and by
    `2 - u_k`, and "spacing-two lattice" describes the root spacing within one offset's
    pair.  (ii) In the surviving r1 line "Summing this over the `n+1` offsets ...", the
    antecedent of "this" shifts slightly once correction 1 replaces the sentence that
    introduced the pair sum.  Neither contradicts the text, the review's snippets are
    authoritative for a pure revision round, and both snippets are inserted byte-exactly;
    the observations are recorded for the gatekeeper rather than silently "improved".

36. **No status/priority/completion label was added, removed or changed.**  Problem B is
    left `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
    (appH L2203-2205, untouched: the splice inserts before L2528 and deletes nothing).
    No file outside `proposals/244-b-empty-cell-spectral-input/` was written; no git write
    command was run; no branch operation was performed.  Spacetime and the metric remain
    emergent; nothing in this round makes them fundamental.

37. **Final pins, recomputed live (never from memory).**

| Artifact | sha1 | bytes |
|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `364b0faf9b23d14f388f11ed2260f54c6f015d30` | 1384625 (7070 CRLF) |
| `review-r1.md` (pinned input) | `cf5576244a6f50aebb2facac12731a1b9aed3941` | 23479 |
| `payload_src_r1.tex` (superseded) | `f0c965df31cc7147f01dba428e5087a34db2609f` | 4336 |
| r1 canonical, recomputed live | `3c0708b3a119b28af396fa87838db8f0a7fdfd4b` | 4399 (61 CRLF) |
| `payload_src_r2.tex` (authored, LF) | `3a676771a39865fdbbea49fe300d106c1d4417ca` | 4802 (65 LF) |
| `payload_244_r2_canonical.tex` | `a9d39b03dbeb4df0433290a2e347fb8b83c9f72f` | 4871 (67 CRLF) |
| appH POST (in memory, not written) | `a88867eebc603ea5aae7cb15f3d041946d1433a6` | 1389496 |
| `edit244_payload_r2.py` | `0328cc1b5d556c3a7d661f1bda0222ab1424d256` | 19813 |
| `gen244_r2.py` | `d79681b818e421a3bf7b9398b8897e213067a021` | 17431 |
| `verify244_r2.py` | `271119523976f3c28d3d60f82270aa0446279add` | 20994 |
| `cert244_r2.py` | `9ed3b4978080a184916d6a3ac5741236c37dda89` | 5506 |
| `proposal-r1.md` (after corrections 3, 5) | `4cf16d190f0989fbc489cb8bff1b6e1072a0803c` | 35480 |

Byte deltas r1 -> r2: authored payload +466 B (4336 -> 4802) and +6 lines (60 -> 66); canonical
payload +472 B (4399 -> 4871) and +6 CRLF.  POST - PRE = +4871 B = exactly the payload,
the canonical `splice_before` accounting.
## Orchestrator disposition (2026-12-20)

Round-2 verdict ACCEPT (review-r2.md, extracted verbatim from the gatekeeper
transcript, 9,792 B): "VERDICT: ACCEPT | MILESTONE: none | FLAGS: none |
PROGRESS: improving | OPEN: 0/0". All r1 findings F1-F11 closed; the two
imprecisions the researcher reported in the review's own corrected snippets
(spacing-two-lattice looseness; shifted "this" antecedent) adjudicated
non-blocking by the r2 gatekeeper - recorded as caveats, not fixed. Step-(e)
sanity check: zero \label/\ref/\cite/status strings in the payload; exactly three
\eqref{eq:per-ray-bessel-sum} (label defined once upstream at appH L2480);
PROGRAMME CONDITIONAL exactly once in the closer; no DERIVED claim. INTEGRATED at
global ordinal 159 (integrator, alone): pure insertion post = pre[:i] + payload +
pre[i:] at appH L2528-2594, anchor "Which first law is established (conditional;
not closure)." displaced L2528 -> L2595; PRE
364b0faf9b23d14f388f11ed2260f54c6f015d30/1,384,625 B/7,070 CRLF -> POST
a88867eebc603ea5aae7cb15f3d041946d1433a6/1,389,496 B/7,137 CRLF, integrator-
verified EXACT match to the prediction; build_check PASS 587 pages, 0 overfull
(max 0.00pt), 0 undefined refs/cites, 0 multiply-defined, git diff --check clean;
backup at scratch/integ/integrator-backup/244-b-empty-cell-spectral-input/, splice
script scratch/integ-splice-244.py. Left UNCOMMITTED for the author. Ledger block
## 244 appended (reports/ledger.md, ASCII, LF). Counters: accepted 16 -> 17
(ordinals 143-159), stall 0. Integrator flagged its precondition-3 deviation
(reports/ledger.md + frontier.yaml modified outside chapters//bib/ - the standing
uncommitted state; the dispatch listed both as expected): accepted, recorded in the
ledger block. Next dispatches this turn: pathfinder post-integration diff-update,
then the SME scout (due ~ordinal 160), then the next target choice; 3(a) full scan
not due (next: ordinal 163).
