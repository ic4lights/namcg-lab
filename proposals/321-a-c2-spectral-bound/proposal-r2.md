# Proposal 321-a-c2-spectral-bound, round 2

Round 2 of the package rejected at round 1 (`review-r1.md`, verdict REJECT). This round
(a) fixes the two blocking construction/control findings, (b) withdraws A1 because its
premise is reversed, (c) recomputes every compact-profile number that r1 reported as
void, (d) applies every major and minor wording/number correction exactly, (e) records
the three SME dispositions, and (f) ATTEMPTS the open step U.

**The package closes nothing in Problem A.** No status, priority or completion label is
changed anywhere. Spacetime and the metric remain emergent throughout.

---

## Result

Three results, in decreasing order of weight.

**R-1 (new, derivation-grade). U closes for the compact-support cut family at fixed
physical width, as a uniform bound -- not as a convergence theorem.** For the family
explicitly stated in H1-H3 below, the first-order mean number `C_2(n)` of the region cut
is bounded uniformly in the refinement:

```
C_2(n) <= A^2 * Psi        for every n >= 3,
A = K/(2c),   K = 8 M_1 + 4 M_2,   Psi = Psi_p + Psi_q < infinity,
```

with `A` and `Psi` independent of `n`. Every hypothesis is checked, none assumed; every
inequality is asserted in `bound_321r2.py` at each legal setting and re-asserted in
`verify_321r2.py` at defaults AND off-default. Two hypothesis-level counterexamples fire
(PC-6a: collar pushed to the lattice end breaks H1 and the exact vanishing of the
lattice-end data; PC-6b: the sharp family has no n-independent envelope constant, `A_n`
growing by a factor 20.8 from n=64 to n=1024), so the theorem is not vacuous.

This is a BOUND. It is not a proof that `C_2(n)` converges, and it does not identify a
limit. The bound is very loose (measured `C_2/bound` is 2.65e-08 to 7.50e-08 at the
tested settings); tightness is not claimed and not needed for the statement.

**R-2 (correction). A1 is WITHDRAWN because its premise is reversed.** r1 asserted that
avenue 1's premise -- that a compact-support step profile at fixed physical width makes
`C_2` diverge under refinement -- is "false", and recorded this "so that no later package
re-walks avenue 1". That was never tested: r1's `compact_chi` never set `chi = 0` to the
right of the collar (finding B1), so r1 tested a pulse, not a step. With the construction
corrected, the compact-support profile at fixed physical width is **bounded**, not
divergent (measured in C8 and section (3) below). Avenue 1's premise is therefore
**SUPPORTED**, not falsified, and avenue 1 is OPEN and attractive -- it is the rank-1
relaxation for the infrared derivation (318 review-r2 rank 1; problem-ledger appendix).
The record that r1 would have written is exactly backwards. This is the single most
consequential correction in the round.

**R-3 (the pre-cleared payload). The exact lattice reduction, now shipped with the uniform
bound.** The factorization E1-E3 plus the item-228 closed form, verified to 1.15e-15
against the built matrix, is the input U consumes. Round 2 ships it as a
PROGRAMME-CONDITIONAL sub-result together with R-1, because R-1 is the derivation-grade
content and would otherwise be stranded in a proposal folder. The payload carries NO
compact-profile number and NO A1, and R's dichotomy is demoted per M5.

Also delivered: B1 fixed, B2 replaced by a control that fires in both directions, M2/N3/N4
recomputed, M3-M6 and m7-m13 applied exactly, and all three SME dispositions recorded.

---

## Target and status

Re-derived from the live tree this session (not quoted from the dispatch).

`chapters/appH-microscopic-proofs.tex` sha256 `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4`,
1,804,399 B -- byte-identical to the round-1 pin, so `chapters/` is unchanged.
`chapters/ch17-agenda.tex` sha256 `d21372c7cf796f05a6e8a86c01789332a26bbff1d603347e4444a07fe31f1ab6`.
`python scripts/make_digest.py --check` printed `DIGEST CURRENT`.

Live `sec:status-A` (appH L12-22, read this session):

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
> PROGRAMME CONDITIONAL. The target is the Problem A item of Section ref{sec:ch17-done}:
> Assumption ref{ass:dictionary} derived, or the chains of the other critical-path
> problems re-derived without invoking it. Neither is achieved; the general matrix-to-
> modular map, a sub-problem of the second for the chains that use the algebra of
> Definition ref{def:rhoD}, remains unproved.

- Problem: **A** (the infrared dictionary / first-order mean-number coefficient `C_2`).
- Status: **OPEN**. Priority: **CRITICAL PATH for the matrix-derived label**.
  Completion: **PROGRAMME CONDITIONAL**.
- Original target: `ass:dictionary` derived, or the chains of the other critical-path
  problems re-derived without invoking it.
- Dependencies: the general matrix-to-modular map (a sub-problem of the second route for
  the chains using `def:rhoD`).
- Classification of this package's contribution: **PROGRAMME-CONDITIONAL**. It is a
  lattice-level sub-result inside the matrix model. It does not touch `ass:dictionary`,
  does not derive the matrix-to-modular map, and closes nothing in Problem A.

No label is proposed for change (see "Status-label recommendation").

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` printed
`DIGEST CURRENT` at the start of this session. Read in full this session:

- `proposals/321-a-c2-spectral-bound/review-r1.md` (226 lines) -- every finding, the SME
  dispositions, the recommended disposition, the milestone assessment, the confirmed
  round-2 order, and the corrected-snippet list.
- `proposal-r1.md`, `review-r1-provisional.md`, `sme-consult-r1.md` (hashes in the
  supersession record below).
- `chapters/appH-microscopic-proofs.tex` L3150-3172 (the item-229 smooth-profile
  paragraph, its closing sentence at L3165, and the anchor paragraph at L3167) and
  L12-22 (`sec:status-A`).
- `chapters/ch17-agenda.tex` (Problem A entry).
- `proposals/318-a-smooth-boundary-cut-growth/r2_limit_318.py` (the shared builders
  `lap1`, `build_profile`, `sharp_chi`, `tanh_chi`, `c2_trace`, `c2_spec`).
- `scripts/payload_kit.py` (GuardConfig, guards, positive_controls, splice_before,
  compile_cert) and the round-2 generator contract.
- `proposals/315-a-tree-four-leg-reflected-form/payload_src_r2.tex` as the payload style
  template.

Labels verified with `python scripts/label_index.py` (all three defined, no duplicates):
`def:rhoD` at `chapters/ch06-entanglement-equilibrium.tex:176`; `ass:dictionary` at
`chapters/ch03-matrix-action.tex:362`; `sec:status-A` at
`chapters/appH-microscopic-proofs.tex:13`.

No file was unreadable. No full scan is claimed.

---

## Research and reasoning

### 0. The B1 fix and what it reverses (B1, B2, M1, M2)

r1's `explore_321.py` built the compact-support profile as: 1 to the left of the collar,
the smooth step `S` inside, and **nothing to the right** -- i.e. identically 1 beyond the
collar. The missing line is `chi[y > y1] = 0.0`. Consequence: r1's "compact" profile was
a rectangular **pulse** of height 1 supported on the collar, not a step. Its `g` had
`max g = 1.000000` and `sum g` growing linearly in `n` (9.257 at n=64, 19.901 at n=128,
39.553 at n=256, section (1) below), whereas the corrected step has `max g` 0.656-0.721
and `sum g` 3.522-16.004 -- comparable to the sharp cut's `sum g = m`, as a step must be.

B2: r1's control asserted `out_right.min() == 0` on a profile that was identically 1
there, so it could never fail. The r2 control is asserted in **both directions** (C0):
it must FIRE on the r1 builders and PASS on the r2 builders. It does, at all 6 default
and 6 off-default settings, and at all 9 settings of `explore_321r2.py` section (0)
including the C^1 variant:

```
r1 broken:  chi[-1] = +1.000000,  tail.max = +1.000000   -> control FIRES
r2 fixed:   chi[-1] = +0.0,       tail.max = +0.0        -> passes
```

M1/A1: **withdrawn**, premise reversed. Corrected compact-support numbers at
`c = 0.25` (physical width fixed as `n` grows), from C8:

| b | C_2(16) | C_2(256) | C_2(1024) | alpha(16..1024) | alpha(32..1024) |
|---|---------|----------|-----------|-----------------|-----------------|
| 0.05 | 1.1295e-02 | 1.5032e-02 | 1.2796e-02 | +0.108 | +0.028 |
| 0.10 | 1.2413e-01 | 1.0585e-01 | 1.0878e-01 | +0.056 | +0.046 |
| 0.20 | 1.5973e-01 | 1.8969e-01 | 1.9186e-01 | +0.036 | +0.022 |

All three separations give fitted exponents within 0.11 of zero over `n = 16..1024`, and
within 0.05 over `n = 32..1024`. The sequence is not monotone and no convergence is
claimed; the point is that it is **bounded**, so the r1 "divergence" that would have
killed avenue 1 does not exist.

M2/N3(compact) and N4: recomputed on the corrected profiles.

- N3(compact), `c = 0.25`, `b = 0.1`, table step: `C_2` = 1.241e-01 (n=16), 8.409e-02
  (32), 9.079e-02 (64), 1.102e-01 (128), 1.118e-01 (256), 1.084e-01 (512), 1.088e-01
  (1024); fitted `+0.090` over 16..256, `+0.104` over 32..256, `+0.103` over n<=128.
- N4, the smoothness-class control, now compares **corrected** profiles at `b = 0.1`:

| n | table C^inf | exact C^inf | C^1 | rel (C^1 / table) |
|---|-------------|-------------|-----|-------------------|
| 32 | 8.408725e-02 | 4.701925e-02 | 1.415331e-02 | 0.832 |
| 64 | 9.078563e-02 | 5.028498e-02 | 1.497648e-02 | 0.835 |
| 128 | 1.102434e-01 | 6.505671e-02 | 2.071749e-02 | 0.812 |

The direction the review flagged (raising smoothness **increased** `C_2`) persists on the
corrected profiles and is now a genuine smoothness-class statement about the named
profiles, because B1 no longer contaminates either side. The spread is larger than r1's
~30%: the C^1 profile is 5.3x smaller than the table C^inf and 3.1x smaller than the
exact C^inf at n=128. **The mechanism is not established** and is recorded as an
unresolved explanatory step, not explained away. Two distinct C^inf steps are carried
(table 400-point, and an exact mollifier) and they are **different profiles**, not
refinements of one another: they differ by 5.753e-02 in `chi` at n=128 (m10). Any
smoothness-class claim must name which C^inf step.

### 1. M3: the fit range and the degenerate point

r1 said "a log-log fit over n = 32..256" while its `seq` was
`(16,24,32,48,64,96,128,192,256)`, i.e. n = 16..256. Corrected: every exponent in this
round is reported with its range attached. On the range r1 stated (32..256), corrected
profiles:

| family | b=0.05 | b=0.10 | b=0.20 |
|--------|--------|--------|--------|
| sharp | +0.439 | +0.408 | +0.401 |
| compact c=0.10 | +0.114 | +0.082 | +0.065 |
| compact c=0.25 | +0.018 | +0.104 | +0.038 |
| compact c=0.50 | -0.026 | +0.133 | +0.047 |
| tanh c=0.25 | -0.030 | +0.147 | +0.055 |

The degenerate point is confirmed on the corrected profiles. At `c = 0.10`, `n = 16` has
`delta_s = 1.6`, spanning a **single** lattice site, so the profile there is the sharp cut
with one half-valued site. Excluding `n = 16`:

| b | a(16..256) | a(24..256) |
|---|------------|------------|
| 0.05 | +0.905 | +0.659 |
| 0.10 | +0.221 | +0.156 |
| 0.20 | +0.175 | +0.107 |

So the top of r1's quoted "+0.3 to +1.0" range **is** an artifact of the `n = 16` point,
exactly as the review found; the magnitudes change because the profile changed, the
structure does not.

### 2. M4: the band-decomposition factor of 2

`band_fracs` in r1's `investigate_321.py` returned `tot = sum_{i<k} W |Xi_ik|^2`, while
`C_2 = (1/2) sum_{i<k} W |Xi_ik|^2`. Fixed to return `0.5 * tot`. The invariant is now
asserted three ways at n = 16, 24, 32, 20 across sharp/compact/tanh:

```
band_fracs tot == c2_trace == c2_spec(b, 0.25),  ratios exactly 1.000000,  sum(fr) = 1.000000
```

Corrected values (r1's were 2x these): n=16 sharp 2.929624e-01, compact 1.241315e-01,
tanh 2.395562e-04; n=24 3.215321e-01 / 1.531290e-02 / 1.156659e-06; n=32 4.129319e-01 /
9.933794e-02 / 1.394385e-03; n=20 3.315344e-01 / 1.161897e-01 / 5.484886e-04. At
n=128, b=0.1: sharp 7.937246e-01, compact(table) 1.102434e-01, compact(exact)
6.505671e-02, tanh 1.085905e-04. At n=256: sharp 1.012575e+00, compact 1.117914e-01,
tanh 1.097486e-04. The review's own corrections for sharp (1.5874 -> 0.7937, 2.03 ->
1.013) and tanh (2.17e-4 -> 1.086e-4, 2.20e-4 -> 1.097e-4) are reproduced exactly. Its
compact corrections (1.1461 -> 0.5731, 1.38 -> 0.692) were computed on the B1-broken
profile and are superseded by the corrected compact values above. Band **fractions** --
the content of N2 -- are unaffected by the factor, as the review said.

### 3. M5: splitting R, and consuming the M5(i) caution

R is split as the review directs:

- **Exact reduction through `G` -- established.** E1 (Wronskian factorization), E2 (the
  `Xi_ik` formula through the discrete sine transform `G`), E3 (the exact spectral
  weight) and the item-228 closed form. Verified: E1 worst error 8.22e-16 over 10 pairs
  including n = 17, 25, 33, 53 and the extreme pairs (1,n-1), (2,n-3); E2 worst
  `|Xi_built - formula| / max|Xi| = 1.15e-15` and worst **relative** error over
  non-degenerate pairs (`|Xi_ik| > 1e-4 max`) 7.72e-13, with largest `max|Xi| =
  4.3849e-01`; E3 exact; `Xi` antisymmetry exactly 0.0; `max|Xi[y,y+m] - g/2|` =
  7.59e-19, 5.15e-19, 5.55e-17.
- **Decay-of-`G` criterion -- was a guiding heuristic, untested. Now partially tested.**
  This is U's content, and round 2 supplies a positive test for one family (R-1) and a
  negative test for the envelope route on another (U-N1 below).

The M5(i) caution -- that for low-r bands the amplitude is the combination
`sin((k-1)m theta/2) G(k+1) - sin((k+1)m theta/2) G(k-1)`, not `|G|` alone -- is
**consumed by construction**, not avoided. The triangle bound U-L1 is

```
C_2 <= B(n) := (1/2) sum_{i<k} W(lam_i/lam_k) (|G(k-i)| + |G(k+i)|)^2 / (n+1)^2,
```

which carries both terms. Positive control PC-5 asserts that dropping **either**
`|G(k-i)|` or `|G(k+i)|` alone breaks the bound; it fires at every one of the 6 default
and 6 off-default settings. Measured `C_2/B(n)` lies in **[0.210, 0.570]** over 60
settings (3 separations x 5 families x n = 32..512), so the bound is tight to within a
factor of about 5 and is n-uniform for the tanh and compact families over n = 32..512
while growing for the sharp family.

### 4. The attempt at U

**U-R (reflection identity), rigorous.** `G(2(n+1)-q) = (-1)^(m+1) G(q)` exactly.
Proof: `(2(n+1)-q) u_t(y) = 2 pi (y+1) + pi m - q u_t(y)` and `sin(pi m - x) =
(-1)^(m+1) sin x`. No smoothness input. Max residual over n = 32..256: 1.37e-12 (sharp),
8.54e-13 (compact table), 7.57e-13 (compact exact), 1.28e-13 (tanh). Consequence:
`|G(q)| = |G(r(q))|` with `r(q) = min(q, 2(n+1)-q) <= n+1`, so the envelope need only be
proved on the folded range. This is what makes the high-q half of the `T_q` sum
controllable.

**U-L2, rigorous.** `S_p <= pi p H_p` uniformly in `n`. Proof: concavity of `sin` on
`[0,pi]` gives `a_j >= j theta/pi` for `a_j = sin(j theta/2)`; `|a_{i+p} - a_i| <= p theta`;
`W <= pi^2 p^2 / (i(i+p))` entrywise; `sum_i 1/(i(i+p)) = H_p/p`. Measured worst ratio
`S_p / bound` = 0.306 (n=64), 0.315 (n=256), 0.318 (n=1024) -- the bound holds and is
loose by about 3x.

**U-L3, rigorous.** `T_q <= (2pi^2/3) q + (8pi^2/3) q (1 + ln(q/2))`. Loose by 40-140x
on the tested q (ratios 0.007-0.025); used only to make `Psi` an explicit constant, not
for tightness.

**U-N1: one integration by parts is provably insufficient.** The first Abel step gives
`|G(q)| <= (|g[0]| + |g[L-1]| + ||Dg||_1) / (2 |sin(q theta/2)|)`, i.e. an envelope
`phi = 1/q`. Then `sum_p pi p H_p (C/p)^2 = pi C^2 sum_p H_p/p`, whose partial sums are
42.5630, 88.3099, 150.7725, 229.9005, 256.9824 at N = 100, 1e3, 1e4, 1e5, 2e5 -- growing
like `(log N)^2 / 2`, divergent. The `phi = 1/q^2` envelope converges (2.8013 -> 2.8022).
So the second-order Abel step is not a convenience; it is necessary.

**U-D2 (two-fold Abel), rigorous.** The exact discrete identity

```
D^2(h^2)[y] = (Dh[y])^2 + (Dh[y+1])^2 + 2 h[y+1] D^2 h[y]
```

(verified entrywise, max residual < 1e-12 at every setting) gives
`||D^2 g||_1 <= 2 ||Dh||_inf ||Dh||_1 + 2 ||h||_inf ||D^2 h||_1`, and with
`||h||_inf <= 1`, `||Dh||_1 <= 2 TV(chi) = 2`, `||Dh||_inf <= 2 M_1/delta_s`,
`||D^2 h||_1 <= 2 M_2/delta_s`,

```
||D^2 g||_1 <= (8 M_1 + 4 M_2)/delta_s =: K/delta_s .
```

Measured `||D^2 g||_1 * delta_s` is n-bounded: 11.387-12.465 (compact table),
7.730-8.701 (compact exact), 2.607-3.026 (compact c=0.50 exact), 0.151-0.177 (tanh).
All are <= the asserted `K = 55.364`.

**U-T (the theorem).** Hypotheses, all checked and none assumed:

- **H1** the collar lies strictly inside the box: `m + 1 < y_0` and `n - m - 2 > y_1`, so
  that `g` and `Dg` vanish at both lattice ends and the two boundary Abel terms are
  **exactly** zero (asserted as exact equality with 0.0, not a tolerance).
- **H2** the step `S` is `C^2` on the closed interval `[0,1]` with
  `M_1 = sup|S'|`, `M_2 = sup|S''| < infinity` (finite by compactness -- smoothness is
  not an extra hypothesis, it is automatic once the step is `C^2` on a closed interval).
- **H3** `delta_s = c n` with `c` fixed, i.e. the physical width is fixed as `n -> infinity`.

Chain: H1 kills the boundary terms; two-fold Abel plus
`2|sin(q theta/2)| >= 2q/(n+1)` for `q <= n+1` (from `sin x >= 2x/pi` on `[0,pi/2]`)
gives `|G(q)| <= ||D^2 g||_1 (n+1)^2/(4 q^2) <= A n/q^2` with `A = K/(2c)`, uniform in
`n >= 3`; U-R extends it to all `q in [1, 2n-1]`; U-L2/U-L3 plus the reflected-weight
bound `T_{2(n+1)-r} <= r^5 theta^4/32` for `3 <= r <= (n+1)/2` give an n-independent
`Psi`. Verified at n = 64, 128, 256, 512 x c = 0.25, 0.50, b = 0.1: H1 True,
ends-exact-zero True, `||D^2 g||_1 delta_s <= K`, env-ratio 0.013-0.048, and
`C_2 <= A^2 Psi_inf` with `Psi_inf = 54.712015` (`Psi_p = 4.250273`,
`Psi_q = 50.461741`).

**The dichotomy is the vanishing of the lattice-end boundary data, NOT the smoothness
class.** For the tanh global ramp, `g[0]` and `g[L-1]` are n-independent and NONZERO
(4.69e-04 and 4.97e-04 at n=256; 4.44e-04 and 4.50e-04 at n=1024), because the ramp never
attains 0 or 1 exactly. The first Abel term then survives as `O(n/q)` and U-N1 shows the
resulting `1/q` envelope makes `Psi` diverge. **Caveat, recorded in the script and here:
this is NOT a no-go for tanh.** tanh `C_2` is empirically bounded at ~1e-4 (m7 below);
only the *envelope route* through U-P1 fails there. A bounded no-go is bounded by its
hypotheses, and the hypothesis that fails is H1, not H2.

**PC-6 teeth.** PC-6a pushes the collar to the lattice end (c = 0.95): H1 becomes False
and the end data no longer vanishes exactly, so the control fires. PC-6b measures the
envelope constant `A_n = max_q |G(q)| q^2 / n` for the sharp family: 48.325, 130.01,
238.72, 514.00, 1006.2 at n = 64..1024, a growth of **x20.8**, while the compact family
stays at 2.407, 2.704, 2.702, 2.633, 2.629 (ratio 1.09). The sharp family therefore has
no n-independent envelope constant, and the theorem's hypothesis genuinely fails outside
the compact family. Both controls are hypothesis-level counterexamples, which are stronger
than the constant-level counterexample r1's PC-6 was.

**U-F (folded weight).** `sum_r (T_r + T_{2(n+1)-r})/r^4` = 3.0388e-02, 3.0858e-02,
3.1028e-02, 3.1086e-02 at n = 64..512 -- n-bounded, confirming that the reflection
identity really does make the high-q half harmless. The reflected bound is verified:
`max T_{2(n+1)-r} / (r^5 theta^4/32)` = 0.1805, 0.1907, 0.1959, 0.1985 over n = 64..512,
all <= 1.

**U-N4 (numerical, not used in the theorem).** Measured log-log slope of `|G(q)|/n` over
q = 16..300 at n = 256/512/1024: compact table -4.42/-4.24/-4.25, compact exact
-7.12/-7.00/-6.92, tanh -0.91/-0.96/-0.99, sharp -0.03/-0.01/-0.23. The compact and
tanh envelopes decay past the `q^-2` the theorem needs; the sharp one does not decay.
Sharp `|G(q)|/n` is 1.0e-01 at q=1 and ~1e-17 for every other q < 40 -- exact symmetry
cancellation, not decay.

### 5. M6 and the reconciliation with the integrated text

appH L3158 records, for the tanh family over `n <= 128`, the exponents `-0.24`, `-0.01`,
`+0.13` at `b = 0.05, 0.1, 0.2`. Recomputed on 318's `seq7` range: `-0.240`, `-0.011`,
`+0.134`. **The integrated text is correct and reproduces exactly.** r1's proposal
dropped the scope and the range, which is the discrepancy M6 found. On the wider range
n = 16..256 the same family gives `-0.021`, `+0.023`, `+0.073`. The corrected M6 wording
is therefore: at `b = 0.1` the fitted exponent is within 0.1 of zero on both computed
ranges (`+0.023` over n = 16..256, `-0.011` over n <= 128, the latter matching the value
recorded in the problem-ledger appendix); at `b = 0.05, 0.2` the n <= 128 values are
`-0.240` and `+0.134`. No manuscript passage changes: appH L3158 already scopes
correctly.

### 6. m7: the tanh scatter, reconciled exactly

The review's "factor 6.3 (3.8e-5 to 2.4e-4)" and my `investigate_321r2.py`'s "factor
3.43" are **both correct, on different `seq` sets**, and both must be stated with their
range:

- explore `seq = (16,24,32,48,64,96,128,192,256)`, tanh c=0.25 b=0.1: min 3.835e-05
  (n=24), max 2.396e-04 (n=16) -> factor **6.25**, i.e. the review's 6.3.
- investigate `seq = (16,32,64,128,256)`, same family: min 6.984e-05 (n=32), max
  2.396e-04 (n=16) -> factor **3.43**.

n=16 is the outlier high in both. Over n = 64..512: min 7.335448e-05, max 1.097486e-04,
max/min = 1.496, non-monotone True. The continuum value from the mode-cutoff computation
is 1.030974e-04 at K=600, so "~1e-4, consistent with 1.03e-4" is right and "convergent"
is not. Corrected wording per the review: "gives a `C_2` bounded at ~1e-4 over the
computed range and consistent with the continuum value 1.03e-4; the sequence is not
monotone".

### 7. m8-m13

- **m8 (A2'):** kept at mechanism level with the SME's three explicit residues stated:
  (i) `W = 4 sinh^2(t/2) = 2 x` the per-pair mean `= 4 x` the per-mode mean under
  `nu_p <-> t/2`; (ii) the half-rapidity identification is **posited, not derived**;
  (iii) the matrix-element factor `|Xi_ik|^2` multiplying `W` in `C_2` has **no
  counterpart** in the paper's one-parameter-per-pair structure. `W` is never presented
  as a per-mode mean-number weight. A2' does not enter the manuscript payload.
- **m9:** the E2 test now asserts against the **built matrix** `b["Xi"]` via
  `vi @ Xi @ vk`, not only against the `g`-reconstruction. Worst scale-aware error
  1.15e-15, worst relative over non-degenerate pairs 7.72e-13. The scale-aware tolerance
  is necessary because for extreme pairs `Xi_ik ~ 1e-8` and a purely relative error is
  meaningless; the two checks are reported separately.
- **m10:** "C^inf up to a 400-point table, accurate to ~1e-5 in chi". Measured:
  `max|S_400 - S_200000|` over 200001 points = 1.4440e-05; at the 33 lattice collar sites
  of n=128, c=0.25: `max|dS| = 1.3182e-05`. The exact mollifier step is a **different**
  C^inf step, differing by 5.753e-02, and both are carried.
- **m11:** anchor resolved. The natural insertion is immediately after the item-229
  paragraph, which ends at appH L3165 ("None of this controls the growth, derives a bound
  or a cancellation mechanism, or takes the continuum limit of the sum; it treats
  `b_2=0` and first order only, and closes nothing in Problem~A."), followed at L3167 by
  the unrelated `\paragraph{Overall sign of the tree-level transfer of the quartic term on
  a constant background (not closure).}`. Re-verified against the live tree this session:
  L3165 is that sentence, L3166 blank, L3167 that paragraph. The anchor string occurs
  **exactly once** (byte 469775, line 3167) and is preceded by a CRLF blank line. r1's
  "immediately before the Missing step at L3516" is withdrawn as incorrect.
- **m12:** the verbatim source wording is "keeps the physical-width scaling the data
  associates with alpha approx 0" (318 review-r2 L121; problem-ledger appendix L9888).
  r1's paraphrase in quotation marks is withdrawn. The phrase does not appear in the r2
  payload.
- **m13:** separation clamping confirmed. `m_of = max(1, round(bn))` gives
  `m = [1, 1, 2, 2, 3, 5, 6, 10, 13]` for `n = (16,24,32,48,64,96,128,192,256)` at
  `b = 0.05`, so `m` is clamped to 1 at n = 16 and n = 24. The first two points of the
  `b = 0.05` family are therefore **not** a fixed-physical-separation family. Scope note
  recorded wherever `b = 0.05` numbers appear. The analogous d=2 case was flagged as 318
  review-r2 F5.

### 8. SME dispositions (all three, exactly as the review directs)

- **A2 -- resubmitted AS STATED. The weakening is NOT adopted.** The review is explicit
  that "does not apply in the given site basis" mislocates the obstruction and would
  invite a future package to try another basis; it is rejected. The sharpening to the
  threefold mismatch (state class / observable / hypothesis structure) is adopted, since
  the review favours it as more precise and it forecloses that misreading, and the SME's
  honest refinement (a fragment of the geometric machinery IS basis-invariant for the law
  of `N = dGamma(1)` for vacuum-squeezed states) is recorded as noted -- with the point
  that `omega_eps` is not vacuum-squeezed and the fragment still does not apply.
  **A2 does not enter the manuscript payload**, per the review: it belongs in the
  ledger/frontier record unless the author wants it cited, and citing arXiv:2609.10840
  would require a new BibTeX entry and a `citecheck.py` run. No citation is shipped.
- **A2' -- stays mechanism-level**, with the three residues of m8 stated. Not in the
  payload.
- **R1 -- closed as a literature import; routed to the frontier record by the
  orchestrator, not to this package.** Changes nothing here. The revival route the SME
  flagged (a NAMCG-internal derivation of an effective site-paired representation of
  `omega_eps`'s mean-number data) is recorded as a direction question for
  pathfinder/frontier, with no source, and is not pursued in this package.

No citation is shipped in this round, so no `citecheck.py` run is required and no BibTeX
entry is proposed. The two arXiv identifiers above are carried over from `review-r1.md`
and `sme-consult-r1.md` and are **not independently verified** by me this session.

### 9. Comparison with the original target

The original target is `ass:dictionary` derived, or the other critical-path chains
re-derived without invoking it. This package does neither. R-1 is a statement about
`C_2(n)` on a lattice box for one explicitly stated cut family; it says nothing about the
matrix-to-modular map, nothing about the continuum limit, and nothing about whether
`ass:dictionary` holds. Under the derivation-first dispatch priority it is reported
because it supplies derivation-grade data for the named missing step U, not because it
advances the dictionary.

---

## Claim classification

| id | claim | class |
|----|-------|-------|
| R-exact | E1, E2, E3 and the item-228 closed form; `Xi` antisymmetric, supported on `+-m`, `Xi[y,y+m] = g/2` | **established identity / derivation** (verified to 1.15e-15 against the built matrix) |
| R-refl | `G(2(n+1)-q) = (-1)^(m+1) G(q)` | **established identity** (exact on the lattice; residual <= 1.37e-12) |
| R-L1 | `C_2 <= B(n)` with the two-term combination | **established derivation** (asserted at 60 settings) |
| R-L2 | `S_p <= pi p H_p` uniformly in `n` | **established derivation** |
| R-L3 | `T_q <= (2pi^2/3)q + (8pi^2/3)q(1+ln(q/2))` | **established derivation** (loose by 40-140x) |
| R-D2 | `D^2(h^2)[y] = (Dh[y])^2 + (Dh[y+1])^2 + 2h[y+1]D^2h[y]`; `||D^2g||_1 <= K/delta_s` | **established derivation** (identity verified entrywise < 1e-12) |
| R-N1 | one integration by parts is insufficient (`phi = 1/q` makes `Psi` diverge) | **established derivation** (divergence shown by explicit partial sums) |
| **R-T** | `C_2(n) <= A^2 Psi` for every `n >= 3`, compact family, H1-H3 | **established derivation, conditional on H1-H3** -- all three hypotheses are *checked*, not assumed; the conclusion is a **bound**, not a limit |
| R-dich | the dichotomy is the vanishing of the lattice-end data, not the smoothness class | **conditional**: proved for the two families computed; **not** a theorem about all families, and **not** a no-go for tanh |
| R-A1w | A1 (compact profile diverges) is false; avenue 1's premise is supported | **established** on the corrected construction, over n = 16..1024 at three separations |
| R-num | the corrected compact/tanh/sharp `C_2` values, band fractions and fitted exponents | **numerical measurement**, range-scoped; fits are not derivations |
| R-cont | the compact `C_2` tends to a continuum value | **unresolved** -- the mode-cutoff computation is consistent with it (1.0911e-01 -> 1.0985e-01 over K=200..1600 against lattice 1.0878e-01 at n=1024) but no convergence is proved |
| A2 | arXiv:2609.10840 does not cover `omega_eps`'s mean-number data | **literature verdict** (gatekeeper + SME); not independently verified by me this session; ledger/frontier record only |
| A2' | `W(r) = 4 sinh^2(t/2)` matches the paper's functional form | **conjecture / mechanism-level corroboration only**, with the three m8 residues; not a derivation |
| R1 | no CLT covers one-body or general non-site-diagonal Bogoliubov generators | **literature verdict**, routed to the frontier record; changes nothing here |

Nothing above is a phenomenological input or a fit presented as a derivation. No empirical
fit is offered as a microscopic derivation, and no assumed target is inserted into any
calculation.

---

## Proposed changes

One manuscript change: the payload. No existing equation is removed or replaced, and no
existing sentence is rewritten. The payload is inserted **before** a unique anchor.

### File: `chapters/appH-microscopic-proofs.tex`

**Anchor** (occurs exactly once, verified this session at byte 469775, line 3167;
preceded by a CRLF blank line at L3166):

```
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

**Boundary.** The payload is spliced immediately before that anchor, i.e. immediately
after the item-229 paragraph, whose last sentence (appH L3165, kept verbatim and
unchanged) is:

```
None of this controls the growth, derives a bound or a cancellation mechanism, or takes the continuum limit of the sum; it treats \(b_2=0\) and first order only, and closes nothing in Problem~A.
```

**What is kept.** Everything. L3145-3165 (the item-229 smooth-profile paragraph) is
untouched; L3167 onward (the tree-level transfer paragraph and everything after) is
untouched. `sec:status-A` at L12-22 is untouched. No label is added, so no duplicate is
possible; the three `\ref` targets used (`def:rhoD`, `ass:dictionary`, `sec:status-A`)
are all pre-existing and verified defined.

**Payload source:** `proposals/321-a-c2-spectral-bound/payload_src_r2.tex`,
sha256 `50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5`, 6076 B (LF).
As a CRLF payload ending in the closer: sha256
`b45114efc2eb9d856f1a775db359d7125bf4ba346ab851f4b5f7b874a781d598`, 6119 B, 41 CRLF (the kit reports sha1 `294c0b875821be1e0d09597a02d547a7c193c647` for
the same bytes; the splice report prints sha1, this record prints sha256).

```latex
\paragraph{First-order mean number of the region cut: an exact lattice reduction and a uniform bound under refinement (not closure).}
```

The full text is the file above; the load-bearing statements are:

- the closed form `C_2 = (1/2)Tr(Xi^2) - (1/2)Tr(D^{1/2} Xi D^{-1/2} Xi)
  = (1/2) sum_{i<k} W(lam_i/lam_k)|Xi_ik|^2`, stated as an identity whose hypotheses are
  real antisymmetry of `Xi` and positive definiteness of `D`;
- the factorization through `G(q) = sum_y g[y] sin(q u_t(y))` and the exact weight
  `W(lam_i/lam_k) = (sin(i theta/2) - sin(k theta/2))^2 / (sin(i theta/2) sin(k theta/2))`;
- the triangle bound `B(n)` carrying **both** `G(k-i)` and `G(k+i)`, with the explicit
  note that it consumes the combination rather than `|G|` alone (M5(i));
- the reflection identity and its consequence `|G(q)| = |G(r(q))|`;
- the three weight estimates and the uniform bound `C_2(n) <= A^2 Psi` for every `n >= 3`;
- an explicit statement that one integration by parts is provably insufficient;
- the demoted dichotomy: "That observation is a guide to which families the estimate
  applies to; it is not asserted here as a theorem about any family, and no claim is made
  that the estimate fails outside the compactly supported family.";
- the scope closer: "The result above is a bound on `C_2` uniform in the refinement, not a
  proof of convergence of `C_2(n)` to a continuum value, and it does not identify the
  limit. It is a lattice-level statement about the matrix model of
  Definition~\ref{def:rhoD}; the passage to the dictionary of Assumption~\ref{ass:dictionary}
  and the status of the target in Section~\ref{sec:status-A} are untouched by it, and
  nothing here closes Problem~A. PROGRAMME CONDITIONAL."

**Carried per the pre-clearance:** NO compact-profile number, NO A1, R's dichotomy
demoted, separated from the numerical/record layer, one scoped closing status sentence,
no chat/process language.

**Added beyond the pre-cleared scope (flagged for the gatekeeper):** the uniform bound
`C_2(n) <= A^2 Psi` with its hypotheses H1-H3 and the "one integration by parts is
insufficient" statement. The dispatch permitted carrying "the convergence theorem" if U
closes; U closed as a **bound**, so the payload says *bound* and nowhere says *limit* or
*convergence*. This is new relative to the pre-cleared scope and is called out again in
"Special instructions for the gatekeeper".

**A2 and A2' are NOT in the payload.** No `\cite` appears, so no BibTeX entry and no
`citecheck.py` run are needed.

### Stale passages elsewhere

**None identified.** The B1 bug is confined to
`proposals/321-a-c2-spectral-bound/explore_321.py`; nothing in `chapters/` depends on it
(316/317/318 used their own builders, confirmed by the round-1 gatekeeper's milestone
check, which I re-read and concur with). appH L3158 reproduces exactly on the corrected
recomputation (section 5 above), so no integrated passage needs correction. The M6
discrepancy was in the *proposal*, not in the manuscript.

---

## Verification scripts

All under `proposals/321-a-c2-spectral-bound/`. The r1 originals are byte-identical
(see the supersession record). Run from the repository root.

### Reproduction pack

```
# 1. digest freshness (expect: DIGEST CURRENT)
python scripts/make_digest.py --check

# 2. kit self-test (expect: SELFTEST PASS, 23 positive controls fired)
python scripts/payload_kit.py selftest

# 3. the four r2 scripts (each exits 0; outputs are the captured .txt files)
python -I proposals/321-a-c2-spectral-bound/explore_321r2.py
python -I proposals/321-a-c2-spectral-bound/investigate_321r2.py
python -I proposals/321-a-c2-spectral-bound/bound_321r2.py
python -I proposals/321-a-c2-spectral-bound/verify_321r2.py
python -I proposals/321-a-c2-spectral-bound/verify_321r2.py --off-default

# 4. payload guards + positive controls + canonical splice + out-of-repo cert
python -I proposals/321-a-c2-spectral-bound/make_payload_r2.py
```

`-I` is required: the scripts import `scale_316` and `r2_limit_318` by path insertion,
and the environment note requires untrusted-directory isolation.

### Expected invariant outputs

| check | invariant | expected |
|-------|-----------|----------|
| C0 / B2 | control fires on r1 builders, passes on r2 | `r1: last=+1.000 tail.max=+1.000 FIRES` and `r2: last=+0.0 tail.max=+0.0 passes` at all 6 default and all 6 off-default settings |
| C1 / E1 | Wronskian formula vs numeric | worst `8.22e-16`; PC-1 fires |
| C2 / E2, m9 | built-matrix assertion | worst `\|Xi_built - formula\|/max\|Xi\| = 1.15e-15`; worst relative over non-degenerate pairs `7.72e-13`; largest `max\|Xi\| = 4.3849e-01`; antisymmetry `0.0e+00`; PC-2 fires |
| C3 / E3 | weight identity | exact at n=16,32,64; PC-3 fires |
| C4 / M4 | `band_fracs tot == c2_trace == c2_spec(0.25)` | ratios exactly `1.000000`, `sum(fr)=1.000000` at n=16,24,32,20 x 3 families |
| C5 / PC-4' | B1 is load-bearing | r1/r2 `C_2` ratio `6.191` at b=0.1 and `4.527` at b=0.2 (n=256); off-default n=257: `6.063`, `4.540` |
| C6 / U-L1 | `C_2 <= B(n)` | holds at all settings; `C_2/B` in `[0.210, 0.570]`; PC-5 fires everywhere |
| C7 / U-T | `C_2 <= A^2 Psi_inf` | holds at n=32,64,128 (verify) and n=64,128,256,512 (bound); `Psi_inf = 54.712015`; PC-6a and PC-6b fire |
| C8 | corrected compact growth | bounded; `alpha(32..1024)` = +0.028, +0.046, +0.022 at b=0.05,0.10,0.20 |
| payload | guards + controls | `payload guards: CLEAN`; 22 `CTRL-FIRED` lines, no `DEAD` |
| payload | splice accounting | `POST = PRE + 6119 B` exactly; anchor PRE line 3167 -> POST line 3208 |
| payload | escape survival | identical backslash-command multiset (item-144 guard) |
| cert | out-of-repo compile | `CERT PASS`; rc=[0,0,0,0]; 0 undefined citations, 0 undefined references, 0 multiply defined; Overfull hbox total 1, >2.0pt **0**, max **0.245pt**; 712 pages; both PDF probes found 1; `git diff --check` rc=0; injected trailing-space control **FIRED** |

### Both modes reported

`verify_321r2.py` was run at **defaults** and at **--off-default**; both printed
`ALL CHECKS PASS`. Settings:

- defaults: (16, 0.10, 0.25), (24, 0.05, 0.15), (32, 0.20, 0.40), (20, 0.15, 0.30),
  (64, 0.10, 0.25), (128, 0.10, 0.25) as (n, b, c).
- off-default: (17, 0.05, 0.25), (25, 0.20, 0.15), (33, 0.10, 0.35), (41, 0.05, 0.45),
  (19, 0.15, 0.20), (53, 0.02, 0.30) -- including three odd/prime `n` and two `b` values
  outside the r1 grid.

Every positive control fires in both modes: C0 (both directions), PC-1, PC-2, PC-3,
PC-4', PC-5, PC-6a, PC-6b. The off-default run exists because the item-117 lesson is that
a green pack at default settings can still miss a failure outside them; here it caught
nothing new, but the E1/E2 checks at n = 17, 25, 33, 53 exercise the extreme pairs
`(1, n-1)` and `(2, n-3)` that the default grid does not.

### Errors found and fixed during this round (recorded, not hidden)

1. Off-by-one in the mode-difference index (`p = k0 - i0 + 1` instead of `k0 - i0`) at
   three sites; symptom was the "bound" falling *below* `C_2`, which is impossible. Fixed;
   U-L1 then held at all 60 settings.
2. `measured_bound` double-counted (summed over pairs while `S_p` is already a sum over
   pairs), inflating the bound 150-350x. Diagnosed by decomposing the pair-sum against
   the diagonal-sum; fixed and cross-checked with `mv <= 2*bt` assertions.
3. `abel2_bound` combined both Abel terms over `4 sin^2`, invalid when `|sin| > 1/2`
   because then `1/|w-1| > 1/|w-1|^2`. Rewritten to keep the two terms separate.
4. The reflected-weight constant was first taken as 64; the correct derivation from
   `W <= r^2 p^2 theta^4/32` and `sum_{p<=r} p^2 <= r^3` gives 32. Verified: max ratio
   0.18-0.20 <= 1.
5. **`Psi_q` was missing the reflected weight for `r > (n+1)/2`.** Found while drafting
   the payload. Fixed by adding the analytic bound `8 pi^2 (5 + 4 ln 3)/16`, obtained from
   `T_{2(n+1)-r} <= U_L3(3(n+1)/2) = pi^2 (n+1)[1 + 4(1 + ln(3(n+1)/4))]`,
   `rmax^4 ~ (n+1)^4/16`, and the monotonicity of
   `f(x) = (5 + 4 ln(3x/4))/x^2` on `x >= 4` (`f'(x) = (-6 - 8 ln(3x/4))/x^3 < 0`), so
   `f <= f(4)`. `Psi_q` rose from 4.15 to 50.46 and `Psi_inf` to 54.712015; all
   assertions still hold.
6. The bound constant was first carried as `2 A^2 Psi`; the derivation gives `A^2 Psi`
   sharply (the `(a+b)^2 <= 2(a^2+b^2)` relaxation exactly cancels the `1/2` in `B(n)`).
   Sharpened in both `bound_321r2.py` and `verify_321r2.py` and re-asserted.
7. A hardcoded tightness range was printed while the computed range differed; replaced
   with `min`/`max` over the loop (an unsourced-number violation).
8. PC-6 as first written had no teeth (halving `A` still left the bound ~1e4 above
   `C_2`). Replaced by the two hypothesis-level controls PC-6a and PC-6b.

---

## Supersession record

r1 originals are byte-identical; every r1 hash below was re-verified this session against
the dispatch pins.

| file | sha256 | bytes | status |
|------|--------|-------|--------|
| `proposal-r1.md` | `e2efcd533fbc87a3d01c8de55b65d9b412e54ac6e3bb25eb493cc96f2e26392b` | 31061 | r1, unchanged |
| `review-r1.md` | `94f3de3b5236d5be4606725454c09b5a2433acb1ba81bb4fbc4e67ad1f9c4b76` | 36100 | r1, unchanged |
| `review-r1-provisional.md` | `a734b20662bc930529efc21f5b20002e7b64827a01b657ed0442524f43b1a1de` | 30464 | r1, unchanged |
| `sme-consult-r1.md` | `ccdc19bf6bb2115714abd53ca9f150554dccbe84bb74228330adbdc91e275e58` | 26728 | r1, unchanged |
| `explore_321.py` | `cca2f1c072a0fc2c28abbc7f652778e7b00fd2473ca0f356ae58abb07228b264` | 7190 | r1, unchanged (B1 bug preserved as the control target) |
| `investigate_321.py` | `592f4acdb40003050cc649cb0c8e3d99ea1c664d6b3f45062938b0e5f5bbd6bb` | 5617 | r1, unchanged (M4 bug preserved) |
| `verify_321.py` | `52dc0d98d1e24f97cea290fcc61f69e60b0edcd810db8bcbb1e49e19b6a6e89b` | 12050 | r1, unchanged |
| `explore_321r2.py` | `3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c` | 14976 | r2, new |
| `investigate_321r2.py` | `ff636171c9f5a343301d34bbfc5da2d52996996910eef534c5bd418dc6c6bd33` | 8940 | r2, new |
| `bound_321r2.py` | `ede6bf3c73d4fd41709afe13cffe95752d72fdd75bbbacb697a3a15eca9d1672` | 29826 | r2, new (rewritten twice: Psi_q gap, then constant sharpening) |
| `verify_321r2.py` | `a735f6ade3ae97f416f0c754c7f761c4b99350d963c6c070c45091c7ed696bb3` | 21950 | r2, new |
| `payload_src_r2.tex` | `50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5` | 6076 | r2, new (LF source) |
| `make_payload_r2.py` | `73cc7f33d09940802cc06afefe35fa3e42af80ef4695e49bc25909338ab1b0b4` | 3041 | r2, new |
| `appH-spliced-r2.tex` | `c7ccd143142fb61518a92744aeb4463e247f6a9e0e4fbac182a43673289d3367` | 1810518 | r2, candidate only -- NOT the manuscript |

Output captures: `out-explore-r2.txt`, `out-investigate-r2.txt`, `out-bound-r2.txt`,
`out-verify-r2.txt`, `out-verify-r2-offdefault.txt`.

`verify_321r2.py` was edited once this session (the constant sharpening, item 6 above),
so its hash above is the post-edit one; the pre-edit hash is not recoverable and the edit
is recorded in full in "Errors found and fixed". `bound_321r2.py` was edited twice.

---

## Disposition of every round-1 finding

| finding | disposition |
|---------|-------------|
| **B1** `compact_chi` / `smooth_step_c1_chi` never set chi=0 right of the collar | **CORRECTED.** `chi[y > y1] = 0.0` added in `explore_321r2.py` for both builders. r1 originals left byte-identical so the control can fire on them. |
| **B2** the pack's positive control for the profile is dead | **CORRECTED.** C0 asserts the control in **both** directions: it fires on the r1 builders and passes on the r2 builders, at 6 default + 6 off-default settings and at 9 settings in `explore_321r2.py` section (0). |
| **M1** A1 false as stated; avenue 1 wrongly recorded dead | **WITHDRAWN, and the premise REVERSED.** The corrected compact profile is bounded, not divergent, so avenue 1's premise is **supported**. Recorded as R-2. Avenue 1 is OPEN. |
| **M2** N3(compact) and N4 void | **RECOMPUTED** on the corrected profiles (section 0). The C^inf-vs-C^1 direction persists and is now a genuine smoothness-class statement; its mechanism is recorded as **unresolved**, not explained. |
| **M3** fit range misstated; `+0.992` a degenerate-point artifact | **CORRECTED.** Every exponent now carries its range; the 32..256 refit is tabulated; the `n=16`, `c=0.10` degeneracy is confirmed on the corrected profiles (excluding it moves +0.905 -> +0.659, +0.221 -> +0.156, +0.175 -> +0.107). |
| **M4** every band-section `C_2` is 2x the true value | **CORRECTED.** `band_fracs` returns `0.5*tot`; the three-way invariant is asserted at 12 settings; the review's sharp and tanh corrections are reproduced exactly; its compact corrections are superseded (they were computed on the broken profile). |
| **M5** R classified "established" but half is not | **CORRECTED.** R is split: exact reduction **established**; decay-of-`G` criterion **was** a guiding heuristic and is now positively tested for the compact family (R-T) and negatively tested for the envelope route on tanh (U-N1). The M5(i) combination caution is consumed by U-L1's construction and enforced by PC-5. |
| **M6** "alpha within +0.1 of zero" unscoped, contradicts the manuscript | **CORRECTED and RECONCILED.** appH L3158's `-0.24, -0.01, +0.13` reproduce exactly as `-0.240, -0.011, +0.134` on 318's `seq7`; the proposal's scope is restored. No manuscript change. |
| **m7** "convergent" overstates N1 | **CORRECTED.** Wording applied verbatim; both scatter factors (6.25 on the explore `seq`, 3.43 on the investigate `seq`) stated with their ranges. |
| **m8** A2' carries an unstated factor and identification | **CORRECTED.** All three SME residues stated; mechanism-level classification kept; `W` never presented as a per-mode mean-number weight; A2' not in the payload. |
| **m9** the E2 test bypasses the built matrix | **CORRECTED.** Asserted against `b["Xi"]` via `vi @ Xi @ vk`, with a scale-aware tolerance plus a separate relative check on non-degenerate pairs. |
| **m10** "C^inf" is up to a 400-point table | **CORRECTED.** Wording applied; table error measured at 1.4440e-05 (1.3182e-05 at the n=128 collar sites); the exact mollifier step is carried as a **different** C^inf step, differing by 5.753e-02. |
| **m11** the proposed anchor is internally contradictory | **RESOLVED.** Insertion is immediately after the item-229 paragraph ending at appH L3165; the anchor at L3167 is verified unique and preceded by a blank line. r1's "before the Missing step at L3516" is withdrawn. |
| **m12** a paraphrase is presented in quotation marks | **CORRECTED.** Verbatim source wording recorded; the phrase does not appear in the payload. |
| **m13** separation clamping at b=0.05, small n | **CORRECTED.** Scope note recorded; `m = [1,1,2,2,3,5,6,10,13]` printed for `b=0.05`, clamped at n=16,24. |
| **SME A2** | **RESUBMITTED AS STATED.** The weakening is rejected, not adopted. Sharpened to the threefold mismatch. Ledger/frontier record only; **not** in the payload; no citation shipped. |
| **SME A2'** | **KEPT at mechanism level** with the three residues. Not in the payload. |
| **SME R1** | **CLOSED as a literature import**, routed to the frontier record by the orchestrator. Changes nothing in this package. |

---

## Decisions Taken

Routine choices that change no status, priority, completion label, Chapter 17 scope,
critical-path set or core assumption. All favour the infrared / full-GR derivation.

1. **A1 withdrawn, not restated.** The review offered "withdraw A1, or re-establish it on
   a corrected construction". The corrected construction does not re-establish A1; it
   reverses it. Restating A1 in weaker form would preserve a claim whose premise is
   supported, which is worse than withdrawing it. Rejected alternative: restate as
   "untested" -- that would understate a positive finding.
2. **The payload carries the uniform bound, not only the factorization.** The
   pre-cleared scope was the factorization; the dispatch also permitted carrying "the
   convergence theorem" if U closes. U closed as a bound, and under the derivation-first
   dispatch priority a derivation-grade result for the named missing step outranks a
   pre-cleared narrower scope. Rejected alternative: ship the factorization alone and
   strand R-1 in the proposal folder -- that would hide the round's only positive result
   from the manuscript. Flagged for the gatekeeper as new.
3. **The payload says "bound", never "limit" or "convergence".** `C_2(n)` boundedness is
   proved; convergence is not. Overstating this would be closure by scope.
4. **The dichotomy is demoted, per M5, to a guide rather than a theorem.** The evidence
   supports "the lattice-end boundary data is what H1 kills"; it does not support a claim
   about all families, and it is explicitly **not** a no-go for tanh (whose `C_2` is
   empirically bounded). Rejected alternative: state the dichotomy as a theorem for the
   two computed families -- the tanh side would then read as a no-go that the data
   contradicts.
5. **The bound constant is sharpened from `2A^2 Psi` to `A^2 Psi`.** The relaxation is
   exact, so the factor 2 was spare. Rejected alternative: keep the spare factor for
   safety -- it would put a number in the manuscript that the derivation does not need.
6. **Two C^inf steps are carried, not one.** The table step and the exact mollifier give
   `C_2` differing by 5.753e-02 in `chi` and by a factor ~1.7 in `C_2`; collapsing them
   would misrepresent a smoothness-class comparison.
7. **The r1 scripts are preserved byte-identical, bugs included.** They are the control
   targets for C0. Rejected alternative: fix them in place -- that would destroy the
   evidence that B1 was real and that the control now fires.
8. **`A` and `Psi` are not optimized.** The bound is loose by ~7 orders of magnitude
   (`C_2/bound` 2.65e-08 to 7.50e-08). Tightening it is a separate calculation with no
   bearing on the statement "bounded uniformly in n", and the dispatch's priority is the
   existence of the bound. Recorded as remaining work, not done.
9. **The compile certificate is built in the system temp directory, outside the
   repository, and removed.** CLAUDE.md forbids builds inside the repository and forbids
   `scratch/`; `payload_kit.compile_cert` asserts the scratch directory is outside the
   repository. `make_payload_r2.py` removes it in a `finally` block.
10. **No citation is shipped.** A2's literature verdict belongs in the ledger/frontier
    record; citing arXiv:2609.10840 would require a new BibTeX entry and a `citecheck.py`
    run, which the review said should be its own item if the author wants it.

---

## Milestone assessment

Assessed fresh against `MILESTONE.md`, independently of round 1's "Routine" note.

1. *Derives an important remaining step* -- **partially, and this is new since round 1.**
   U is the named open step. Round 2 derives a uniform bound on `C_2` under refinement for
   one explicitly stated family, from the verified reduction, with all hypotheses checked
   and two hypothesis-level counterexamples firing. That is derivation-grade data for U.
   It is **not** U closed: U as stated in the ledger asks for the bound *and* the
   continuum question is untouched, and the bound here is loose by ~7 orders of magnitude
   and covers only the compact-support family with a strictly interior collar. Whether
   this satisfies trigger 1 is for the gatekeeper to decide; I do not inflate it.
2. *New no-go ruling out a class of routes the manuscript keeps open* -- **no.** Nothing
   here rules out a class. The tanh observation is explicitly bounded and is not a no-go.
3. *An already merged or accepted claim is wrong* -- **no, and this was checked
   specifically because trigger 3 stops the loop.** The B1 bug is confined to
   `proposals/321-a-c2-spectral-bound/explore_321.py`; no `chapters/` passage depends on
   it, and appH L3158 reproduces exactly on the corrected recomputation. No integrated
   passage is affected. **A1 was never integrated**, so its withdrawal corrects a proposal
   record, not the manuscript.
4. *Status/priority/completion change* -- **no.** No LaTeX ships except the payload, which
   adds a PROGRAMME-CONDITIONAL sub-result and changes no label.
5. *Structural core change or scope change making a critical-path dependency optional*
   -- **no.** `ass:dictionary` and the matrix-to-modular map are untouched.

**Candidate breakthrough:** R-1 / U-T, on the ground that it is a critical-path missing
step (U) supplied with derivation-grade content for the first time in this package,
without a new unsupported input. **The gatekeeper decides.** I note against it: the bound
is very loose, it covers one family, and it does not answer the continuum question that
Problem A actually asks.

**MILESTONE: none asserted by me.** Routine on triggers 2-5; trigger 1 is arguable and is
left to the gatekeeper.

---

## Status-label recommendation

Critical-path list re-derived from the live sources this session: Chapter 17 at the
full-GR / matrix-derived scope requires **A, B, C, D1, E, F, G-derived and N**; H, I and
J remain optional within their stated scopes. `sec:status-A` (appH L12-22, read verbatim
above) gives Problem A as OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL.

**Affected labels: none. No change is proposed.** Problem A remains OPEN, CRITICAL PATH
for the matrix-derived label, PROGRAMME CONDITIONAL. The payload's own closing sentence
says "nothing here closes Problem~A. PROGRAMME CONDITIONAL.", which is consistent with
the live label and does not alter it.

The one record-level correction is outside the manuscript: the round-1 proposal's claim
that avenue 1's premise is false was wrong and must not be carried into the ledger or
frontier record. If a frontier entry exists for it, the orchestrator should correct it to
"premise supported; avenue 1 OPEN and rank-1 for the infrared derivation".

---

## Author decision needed

**None.** No question in this round changes a label, a scope statement, a Chapter 17
criterion or a core assumption. The one item that could be escalated -- whether to cite
arXiv:2609.10840 for A2 in the manuscript -- is explicitly deferred by the round-1
review to "its own item, not inside the factorization payload", and I have not shipped it.
If the author wants A2 cited, that is a separate package requiring a BibTeX entry and a
`citecheck.py` run.

---

## Remaining open step

U is **not** closed. What remains, in the order that would most advance Problem A:

1. **Tighten the bound.** `C_2/bound` is 2.65e-08 to 7.50e-08. The slack is concentrated
   in U-L3 (loose by 40-140x on `T_q`) and in the envelope constant `A = K/(2c)` with
   `K = 55.364` instantiated from the mollifier's `M_1, M_2` rather than optimized. A
   sharp `T_q` and a sharp `M_1, M_2` for the actual step would compress this by orders of
   magnitude. This is a calculation, not a new idea.
2. **Extend the envelope route beyond the compact family, or prove it cannot be extended.**
   The obstruction is H1: for the tanh ramp the lattice-end data `g[0]`, `g[L-1]` are
   n-independent and nonzero, so the first Abel term survives as `O(n/q)` and `Psi`
   diverges. **This is not a no-go for tanh** -- tanh `C_2` is empirically bounded at
   ~1e-4. The open question is whether a *different* route (a cancellation in the sum over
   `q`, rather than an envelope on each term) controls the tanh family. That is the
   natural next package, and it is positive-aimed: success would give a uniform bound for
   the family the integrated text already discusses.
3. **The continuum question.** Boundedness does not give convergence, and convergence does
   not give a limit. The mode-cutoff computation (1.0911e-01 -> 1.0985e-01 over K=200..1600
   against lattice 1.0878e-01 at n=1024) is consistent with a limit near 1.09e-01 for the
   table-step compact family at b=0.1, c=0.25, but that is a fit-grade observation, not a
   derivation. Identifying the limit and proving convergence is the step that would feed
   `ass:dictionary`.
4. **The mechanism behind the C^inf-vs-C^1 direction** (section 0). Recorded as unresolved.
5. **Avenue 1 itself.** Now that its premise is supported, the rank-1 relaxation for the
   infrared derivation -- a compact-support step profile at fixed physical width -- is
   OPEN and is the natural target for the next package. The uniform bound R-1 is exactly
   the input it needs.

Upstream gating: Problem A's completion depends on the general matrix-to-modular map (a
sub-problem of the second route for the chains using `def:rhoD`), per the live
`sec:status-A`. None of findings 1-5 above transfers to that gating problem; they are all
inside the lattice-level mean-number computation. That should be stated plainly so the
orchestrator does not read R-1 as progress on the gating step.

---

## Special instructions for the gatekeeper

1. **Scope limit on R-1.** The theorem is `C_2(n) <= A^2 Psi` for every `n >= 3`, for the
   compact-support family at fixed physical width `delta_s = c n` with a `C^2` step whose
   collar is strictly interior. It is a **bound**. It is not convergence, not a limit, and
   not a statement about the sharp or tanh families. Do not accept any payload wording
   that reads as convergence.
2. **New relative to the pre-cleared scope.** The pre-cleared payload was the factorization
   E1-E3 plus the exact reduction. The uniform bound (U-T), its hypotheses H1-H3, and the
   "one integration by parts is insufficient" statement (U-N1) are **added this round**
   under Decisions Taken item 2. Please review them as new content, not as pre-cleared.
3. **Re-check the `Psi_q` decomposition.** I found a real gap here myself (the reflected
   weight for `r > (n+1)/2` was missing) and fixed it with the analytic bound
   `8 pi^2 (5 + 4 ln 3)/16`. The monotonicity argument for
   `f(x) = (5 + 4 ln(3x/4))/x^2` on `x >= 4` is mine and is the load-bearing step; please
   re-derive it independently.
4. **The factor-2 sharpening.** The derivation gives `A^2 Psi`, not `2 A^2 Psi`, because
   `(a+b)^2 <= 2(a^2+b^2)` exactly cancels the `1/2` in `B(n)`. Both `bound_321r2.py` and
   `verify_321r2.py` were edited and re-asserted. Please confirm the cancellation.
5. **The dichotomy must not be read as a no-go for tanh.** tanh `C_2` is empirically
   bounded at ~1e-4 (m7). Only the *envelope route* fails there, because H1 fails. Any
   manuscript or ledger wording that presents this as a no-go for smooth cuts is wrong.
6. **A1 must not be re-used.** Its premise is reversed. If any downstream record repeats
   "avenue 1 is dead", that is now false.
7. **The payload anchor.** Verify against the live tree that
   `\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant
   background (not closure).}` occurs exactly once and is preceded by a CRLF blank line.
   It did at the time of writing (byte 469775, line 3167), but another chain may have
   integrated in between; the integrator re-verifies anchors regardless.
8. **The compile certificate passed** (`CERT PASS`, 0 undefined references, max Overfull
   0.245pt against a 2pt threshold, both PDF probes found, trailing-space control fired).
   Per the item-108 lesson this is a compile certificate, not a proof of the mathematics;
   the mathematics is in sections 3-4 and in `bound_321r2.py`.
9. **What must not be asserted:** that Problem A is advanced toward `ass:dictionary`;
   that the matrix-to-modular map is touched; that `C_2` converges; that the bound is
   tight; that the sharp or tanh families are bounded by the same argument; that A2 or A2'
   is a derivation; that any citation was shipped (none was).
10. **Re-run the pack at both modes.** The off-default settings include three odd/prime
    `n` and two `b` values outside the r1 grid; the extreme pairs `(1, n-1)` and
    `(2, n-3)` are exercised there and not at defaults.