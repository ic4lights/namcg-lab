# Proposal 245-b-pair-sum-analytic-proof, round 1

Target: edge `B.nonblock-h2-pair-sum-analytic-proof` (Problem B), chain 3, rank 10 — an
analytic proof of the pair-sum lemma
`S(a,x)=Σ_{j≥0}e^{-x}I_{a+2j}(x)+Σ_{j≥0}e^{-x}I_{(2-a)+2j}(x)=1/2+O(e^{-2x})`, `a∈(0,1)`,
`x→∞`.

## Result

**The interior analytic proof is NOT completed. The target remains OPEN.** This is a
derivation-first dispatch; the positive derivation was attempted first and is reported
honestly below. What is established:

1. **PROVED (exact, rigorous): the endpoint identities.** At `a=0`, `S(0,x)=e^{-x}cosh
   x=1/2+e^{-2x}/2`; at `a=1`, `S(1,x)=e^{-x}sinh x=1/2-e^{-2x}/2`. These follow from the
   Bessel generating function `e^{x cos θ}=Σ_{n∈ℤ}I_n(x)e^{inθ}` at `θ=0,π`, giving
   `cosh x=Σ_{m∈ℤ}I_{2m}(x)` and `sinh x=Σ_{m∈ℤ}I_{2m+1}(x)`. Verified to the `dps=40`
   rounding floor (`explore245_e.py`). These are the boundary cases of the offset interval;
   they do **not** prove the open-interval target `a∈(0,1)`.

2. **PROVED (rigorous obstruction): the two-sided/folding route diverges.** The signed
   bilateral sum `Σ_{j∈ℤ}e^{-x}I_{a+2j}(x)` diverges for non-integer `a`: reflecting the
   orders `a+2j→-∞` gives `I_{-μ}=I_μ+(2/π)sin(μπ)K_μ` with `K_μ(x)∼(1/2)Γ(μ)(2/x)^μ`
   growing super-exponentially for `μ≫x`. Numerically the bilateral partial sums reach
   `~10^{1487}` at `x=8` (`explore245_a.py`). So the standard Poisson/folding proofs for
   order-lattice Bessel sums (which are two-sided) do **not** apply; the one-sided structure
   is essential. This is the precise hypothesis class of the obstruction (see §Research).

3. **ESTABLISHED numerically (high precision, reproducible), NOT proved:**
   - the correction rate is `→2` (approached from below at `a=0.25`, from above at
     `a=0.5,0.75`), confirming the `e^{-2x}` order;
   - the coefficient `C(a)=(S-1/2)e^{2x}` is **not** a constant: it drifts with `x` at fixed
     `a`, consistent with an algebraic `1/x` correction to the leading exponential;
   - `C(a)≠(1/2)cos(πa)`: at `a=1/2`, `cos(πa)=0` but the measured `C≈-0.05≠0`, and
     `C(a)/cos(πa)` is non-constant. This **refutes** the item-244 candidate coefficient, in
     agreement with the item-244 r2 gatekeeper;
   - the leading `1/2` is the **continuum density** `G(x)=∫_0^∞e^{-x}I_ν(x)dν=1/2+O(e^{-2x})`
     with **no algebraic tail**, whereas the integer-order one-sided lattice carries an
     algebraic tail `~(2√(2πx))^{-1}` from the `ν=0` order. The offset lattice `a>0` has no
     `ν=0` order and matches the continuum to exponentially small error.

4. **No upgrade.** Because the interior pair-sum is not proved, this package does **not**
   upgrade `D(x)=n+O(e^{-2x})` or the `C_ray` convergence, and discharges **no** clause of the
   Problem B missing step (stationarity / area response / map `g^{(0)}→` emergent metric).

## Target and status

- **Problem:** B (replica Ward identity), ledger section `\label{sec:status-B}`
  (`chapters/appH-microscopic-proofs.tex`, `\section{Problem B: replica Ward identity}`).
- **Exact current status (re-read at L2203–2205):** "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived."
- **Original target of the missing step (L2225–2234):** derive `δS_D=0` for the allowed
  fixed-volume variations from the microscopic dynamics, establish the area contribution and
  its relation to the *emergent* metric, and supply the map from `g^{(0)}_{μν}` to the
  emergent metric.
- **Where the pair-sum lemma sits:** it is a sub-lemma inside the item-244 payload paragraph
  "The spectral input on per-ray data with an empty zero cell (conditional; not closure)"
  (L2528–2593). The pair-sum itself is stated at L2553–2565 and feeds the heat-trace display
  `D(x)=Σ_k w_k S(u_k,x)=n+O(e^{-2x})` (L2568–2572) and `eq:per-ray-bessel-sum`. The offsets
  `u_k∈(0,1)` are the certified roots of `cosh η cos(πμ)=cos(πk/n)`.
- **Classification of the pair-sum lemma as it stands:** PROGRAMME-CONDITIONAL sub-input to a
  conditional result inside the flat-cone scalar monodromy model. It is **not** itself a
  critical-path closure, and proving it would not discharge any clause of the Problem B
  missing step.
- **This package does not change any status, priority or completion label.**

## Source reading

Digest + targeted reads. `scratch/digest.md` was read; it reports `appH` CHANGED (7137 lines)
and `dirty-chapters: yes`, so `make_digest --check` freshness is not relied on as evidence.
Read in full / targeted: the Problem B ledger section and missing step (L2199–2234); the
item-244 payload paragraph and the pair-sum lemma + `D(x)` display (L2520–2604); the
corresponding Chapter 17 passages on the order of work and the `ass:dictionary` gating
(`chapters/ch17-agenda.tex`, L121–124, L630–689); `reports/sme-scout-20261220-2316.md`;
`proposals/244-b-empty-cell-spectral-input/review-r2.md` and `proposal-r2.md`. No file was
unreadable. Anchors for the proposed change were confirmed to occur exactly once by search
(§Proposed changes).

## Research and reasoning

### The sum and its lattice

Write `f(ν)=e^{-x}I_ν(x)`. The offset lattice is
`Λ_a=(a+2ℕ_0)∪((2-a)+2ℕ_0)`, `a∈(0,1)`; equivalently the positive part of
`(a+2ℤ)∪(-a+2ℤ)`. Its density is one point per unit length (two points near each even
integer, at `2m±a`), the same density as `ℤ`. `S(a,x)=Σ_{ν∈Λ_a}f(ν)` converges absolutely:
every order is `≥a>0` and `f(ν)>0` decays super-exponentially for `ν≫x`.

### Why the leading term is 1/2 (continuum density) — established numerically

The heuristic density argument predicts `S≈∫_0^∞f(ν)dν`. The computation `explore245_d.py`
gives `G(x)=∫_0^∞e^{-x}I_ν(x)dν`:

| x | `G(x)-1/2` |
|---|---|
| 3 | `-1.70e-4` |
| 5 | `-2.48e-6` |
| 8 | `-4.92e-9` |
| 12 | `-1.36e-12` |
| 16 | `-3.97e-16` |
| 20 | `-1.19e-19` |

so `G(x)=1/2+O(e^{-2x})` with **no** algebraic part. By contrast the one-sided **integer**
lattice sum is exactly `(1+e^{-x}I_0(x))/2`, whose correction is `~1/(2√(2πx))` (algebraic;
`√x(S_int-1/2)→0.20`). The difference is the `ν=0` order, present for `ℤ_{≥0}` and absent for
`Λ_a` (`a>0`). This is the structural reason `S(a,x)-1/2` is purely exponential while the
integer lattice sum is not. **Classification: numerical evidence for the density
identification; the identity `G=1/2+O(e^{-2x})` is not proved here.**

### The correction coefficient — refutation of `(1/2)cos(πa)` and the `1/x` drift

`explore245_b.py` extracts `C(a,x)=(S-1/2)e^{2x}` at `x=8,…,24`, `dps=70`:

- rate `→2` (a=0.25: 1.987→1.997 from below; a=0.75: 2.003→2.0008 from above);
- `C(a,x)` drifts with `x` (a=0.25: 0.280→0.311; a=0.5: −0.068→−0.040; a=0.75:
  −0.378→−0.368), so `S-1/2` is **not** `C(a)e^{-2x}` with constant `C(a)`; a `1/x` model
  fits (`C_∞(0.75)≈-0.363`, `c≈-0.12`);
- `C(0)=+1/2`, `C(1)=-1/2` exactly (endpoints);
- `C(1/2)≈-0.05≠0` while `cos(π/2)=0`, and `C(a)/cos(πa)` is non-constant (0.94→1.01) — so
  `C(a)≠(1/2)cos(πa)`. This independently reproduces the item-244 r2 refutation.

The recorded item-244 value `C(0.25)≈0.28` is the value at moderate `x` (`x=8` here gives
`0.2805`); the `x→∞` limit is larger and is **not** cleanly extractable because the `1/x`
drift is slow. **Classification: numerical measurement; `C(a)` is NOT derived.**

### The obstruction — two-sided divergence (rigorous)

The published order-lattice Poisson/theta identities (e.g. the CJKN-S kernel
`K_ℤ(t,x)=e^{-2t}I_x(2t)`, arXiv:2409.14344, verified to exist) are **two-sided**. Adapting
them requires the bilateral sum `Σ_{j∈ℤ}e^{-x}I_{a+2j}(x)` or a folding
`S=T_a+(2/π)sin(aπ)Ksum`. For non-integer `a` this diverges: for `j→-∞` the order
`a+2j=-μ`, `μ→+∞`, and by reflection `I_{-μ}(x)=I_μ(x)+(2/π)sin(μπ)K_μ(x)` with
`sin((2|j|-a)π)=-sin(aπ)` (constant sign) and `K_μ(x)∼(1/2)Γ(μ)(2/x)^μ` growing for `μ≫x`.
The terms do not tend to zero; `explore245_a.py` measures bilateral partial sums `~10^{1487}`
at `x=8`. The folding identity is therefore a formal relation between two divergent series and
is not a proof route. **Classification: established obstruction.** Its exact hypothesis class
is: *two-sided (bilateral) order lattice, non-integer shift.* It does **not** obstruct the
one-sided sum, which converges.

### Open convergent routes (ranked, derivation-first)

1. **One-sided Abel–Plana / Poisson on each arithmetic progression.** `Λ_a` is the union of
   two spacing-2 progressions `{a+2j}` and `{(2-a)+2j}`. Abel–Plana on each is convergent
   (one-sided, decaying terms). The continuum part gives `G(x)`; the endpoint terms
   `e^{-x}I_a(x)/2+e^{-x}I_{2-a}(x)/2` together with the boundary integrals `∫_0^a f`,
   `∫_0^{2-a}f` are expected to **cancel the algebraic tail** (matching the numerics), leaving
   the Abel–Plana imaginary integral as the `O(e^{-2x})` correction. The cancellation mechanism
   is identified but **not proved**; bounding the imaginary integral (Bessel at complex order
   shift) is the open analytic step. *This is the most promising positive route.*
2. **Uniform asymptotic (Debye/Airy) + lattice summation.** Route R2 of the scout. Would give
   an asymptotic series for `S`; uniformity in `a∈(0,1)` is genuinely new (scout gap (ii)).
3. **Regularized Poisson summation** (Kitajima-type). Would have to supply the regularization
   that tames the bilateral divergence; the one-sided structure must be preserved.

Per the author directive of 2026-11-20, route 1 is ranked first because success yields positive
derivation-grade data for the named missing step (the `O(e^{-2x})` bound and the coefficient),
while routes 2–3, if they only reproduce the same bounded obstruction in a wider class, would
be recorded but not proposed next.

### Comparison with the original target

The original target is the open-interval identity `S(a,x)=1/2+O(e^{-2x})` for `a∈(0,1)`. This
package proves it only at the endpoints `a=0,1` and supplies a rigorous obstruction to the
two-sided routes plus a refined numerical structure. The interior target is **not** met. The
package does not, and must not, be read as closing the pair-sum lemma or upgrading `D(x)`.

## Claim classification

| Claim | Class |
|---|---|
| `cosh x=Σ_{m∈ℤ}I_{2m}(x)`, `sinh x=Σ_{m∈ℤ}I_{2m+1}(x)` | established (standard, from generating function) |
| `S(0,x)=1/2+e^{-2x}/2`, `S(1,x)=1/2-e^{-2x}/2` | established (derived; verified to dps floor) |
| reflection `I_{-ν}=I_ν+(2/π)sin(νπ)K_ν` | established (verified exact) |
| bilateral order-lattice sum diverges for non-integer `a` | established (rigorous asymptotic + numerics) |
| correction rate `→2` | numerical (high precision; not proved) |
| `C(a,x)` has a `1/x` drift; `C(a)≠(1/2)cos(πa)` | numerical (refutes a candidate; not a proof) |
| `G(x)=∫_0^∞e^{-x}I_ν(x)dν=1/2+O(e^{-2x})`, no algebraic tail | numerical (not proved) |
| integer lattice has algebraic tail `(2√(2πx))^{-1}` | established (from `(1+e^{-x}I_0)/2`) + numerical |
| Abel–Plana boundary cancellation mechanism | conjecture/mechanism (not proved) |
| `S(a,x)=1/2+O(e^{-2x})` for interior `a∈(0,1)` | **OPEN (the target)** |
| CJKN-S arXiv:2409.14344 exists; kernel `e^{-2t}I_x(2t)` | verified to exist; the specific lattice-sum identity is **not independently verified** (abstract page only) |

## Proposed changes

One conditional paragraph, inserted in `chapters/appH-microscopic-proofs.tex` immediately
**before** the unique anchor

```
\paragraph{Which first law is established (conditional; not closure).}
```

(occurs once, at L2595; confirmed by search). The insertion goes after the item-244 payload
paragraph ends ("...Problem~B remains open and PROGRAMME CONDITIONAL.", L2592–2593) and does
not touch the pair-sum equation, the `D(x)` display, or any status line. It records the
endpoint identities, the obstruction and the resolved structure, and explicitly discharges no
clause of the missing step. Long formulas are set as displays to respect right-margin
discipline. DRAFT (not for integration until a gatekeeper ACCEPT):

```latex
\paragraph{Analytic structure of the pair-sum correction (conditional; not closure).}
The pair-sum \(S(a,x)\) is exactly evaluable at the two endpoints of the offset interval. At
\(a=0\) the offset lattice is the even orders with the positive ones doubled, so
\(S(0,x)=\mathrm e^{-x}\cosh x\), and at \(a=1\) the odd orders, so
\(S(1,x)=\mathrm e^{-x}\sinh x\); the Bessel generating function
\(e^{x\cos\theta}=\sum_{n\in\mathbb{Z}}I_n(x)e^{in\theta}\) at \(\theta=0,\pi\) yields
\begin{equation}
  S(0,x)=\tfrac12+\tfrac12\,\mathrm e^{-2x},
  \qquad
  S(1,x)=\tfrac12-\tfrac12\,\mathrm e^{-2x}.
\end{equation}
For interior \(a\in(0,1)\) the resolved rate \(\mathrm e^{-2x}\) is confirmed, but the
coefficient \((S-\tfrac12)\mathrm e^{2x}\) drifts with \(x\), consistent with an algebraic
\(1/x\) correction to the leading exponential, and it is not \(\tfrac12\cos(\pi a)\), which
vanishes at \(a=\tfrac12\) while the measured coefficient does not. The leading half is the
continuum density \(\int_0^\infty \mathrm e^{-x}I_\nu(x)\,d\nu\): the integer-order one-sided
lattice carries an algebraic tail from the order \(\nu=0\), which the offset lattice \(a>0\)
lacks, so it matches the continuum to exponentially small error. A two-sided folding route is
not available: the reflected orders \(a+2\mathbb{Z}\to-\infty\) bring in
\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\), which grows for large order, so the signed
two-sided Bessel sum diverges and the one-sided structure is essential. An analytic proof for
interior \(a\) remains open; this paragraph records the endpoint identities, the obstruction
and the resolved structure, and supplies no clause of the stationarity, the area response or
the map of the Problem~B missing step. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere:** none. The existing pair-sum sentence (L2560–2565) already says
"neither an analytic proof of \(S\) nor the coefficient of the correction is supplied here";
the new paragraph is consistent with it and adds the endpoint/obstruction/structure facts
without replacing any existing equation. No `\ref` is added (the pair-sum equation carries no
label; the new paragraph refers to it in prose only), so no label-existence check is required
beyond confirming the inserted text introduces no new `\ref`.

## Verification scripts

All under `proposals/245-b-pair-sum-analytic-proof/`. Re-run with `python -I -X utf8 <script>`
(`-I` isolates from any planted `sitecustomize`/`json` in the directory). Each writes/prints
to stdout; outputs are saved beside each script.

| script | checks | recorded output |
|---|---|---|
| `explore245_a.py` | endpoints `C(0)=+1/2,C(1)=-1/2`; folding identity; **bilateral divergence** `T_a~1e1487`; reflection exact; `C(a)` table | `explore245_a_output.txt` |
| `explore245_b.py` | high-`x` rate `→2`; `C(a,x)` drift; hypothesis tests (`(1/2)cos(πa)` refuted) | `explore245_b_output.txt` |
| `explore245_d.py` | continuum `G(x)=1/2+O(e^{-2x})` no algebraic tail; integer-lattice algebraic tail; representation check | `explore245_d_output.txt` |
| `explore245_e.py` | endpoint generating-function identities to dps floor | `explore245_e_endpoint_proof_output.txt` |

`explore245_c.py` is **superseded** by `explore245_d.py` (its infinite-limit quadratures were
too slow and its buffered output was lost on the wall-clock cap); it is retained only for the
record and is not part of the reproduction pack.

**Reproduction pack (invariant outputs):**
- `python -I -X utf8 explore245_e.py` → each `cosh-sum err`, `sinh-sum err`,
  `S0-(1/2+e^-2x/2)`, `S1-(1/2-e^-2x/2)` is `~1e-40` or `0.0` (dps=40 floor). *Invariant:
  endpoint identities exact to the precision floor.*
- `python -I -X utf8 explore245_a.py` → `C(0)=0.5`, `C(1)=-0.5` constant in `x`; reflection
  residual `0.0`; bilateral `T_a` magnitude `>1e+100` (divergent). *Invariant: endpoints exact;
  bilateral diverges.*
- `python -I -X utf8 explore245_b.py` → local rate bracketing `2` (below at a=0.25, above at
  a=0.5/0.75); `C(0.5)≠0`. *Invariant: rate `→2`; `C(a)≠(1/2)cos(πa)`.*
- `python -I -X utf8 explore245_d.py` → `G(x)-1/2→0` faster than any power (exponential);
  `√x(S_int-1/2)→0.20` (algebraic tail for `ℤ`). *Invariant: continuum has no algebraic tail;
  integer lattice does.*

No manuscript payload was spliced and no `scripts/payload_kit.py` certificate is produced in
this round (the change is a proposal; the integrator builds the splice and runs
`payload_kit.py cert` + `build_check.py` at integration). The proposed paragraph uses displays
for the two endpoint identities to keep every inline formula line-fittable; the integrator must
confirm no Overfull `\hbox` above 2pt is added.

## Decisions Taken

1. **Attempt the positive derivation first; report the bounded obstruction honestly.** The
   interior proof is out of reach in this package (the convergent Abel–Plana route is identified
   but its imaginary-integral bound is open). Per the derivation-first directive I pursued the
   convergent one-sided routes before settling; the result is the endpoint proof + rigorous
   obstruction + refined structure, with the interior target left visibly OPEN. Rejected
   alternative: presenting the numerical structure as if it were a proof.
2. **Do not upgrade `D(x)`/`C_ray` or any label.** The interior pair-sum is not proved, so no
   conditional result is upgraded and no status/priority/completion label is touched. Rejected
   alternative: a scope-limited "upgrade" claim, which would be closure by scope.
3. **Refute `(1/2)cos(πa)` rather than hedge.** The numerics decisively exclude it
   (`C(1/2)≠0`); reporting it as "consistent" would contradict the item-244 r2 gatekeeper.
4. **Rank the Abel–Plana one-sided route first** among open routes (positive-aimed), per the
   2026-11-20 directive; routes that could only reproduce the bounded obstruction in a wider
   class are recorded at the bottom and not proposed as the next package.
5. **Keep the manuscript change to a single conditional paragraph** before the unique anchor at
   L2595, rather than editing the pair-sum sentence or the `D(x)` display (minimal insertion,
   no existing equation replaced).

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires: no critical-path step is derived from the matrix
theory, no missing link is closed without new unsupported inputs, and no status label changes.
The endpoint identities are exact but are boundary cases of the offset interval, not the
open-interval target; the interior pair-sum remains open. This is incremental structural
progress on a critical-path sub-input, not a milestone.

## Status-label recommendation

Critical-path list re-derived from the current sources: Chapter 17 (L630–689) requires A, B,
C, D1, E, F, G-derived, N; the problem-ledger appendix records B as OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL (L2203–2205). **No label is affected by this package and none is
recommended to change.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None. All choices above are routine (route selection, scope of the manuscript insertion,
recording of a refutation) and favour the NAMCG infrared / full-GR derivation without changing
any label, scope or core assumption.

## Remaining open step

To close the original target `S(a,x)=1/2+O(e^{-2x})` for interior `a∈(0,1)`:

1. **Bound the Abel–Plana imaginary integral** (route 1) as `O(e^{-2x})` uniformly in
   `a∈(0,1)`, after proving the endpoint/boundary algebraic cancellation. This requires an
   asymptotic bound for `I_{a±2it}(x)` (Bessel at complex order shift) in the relevant regime.
2. Alternatively, prove `G(x)=∫_0^∞e^{-x}I_ν(x)dν=1/2+O(e^{-2x})` and the lattice-vs-continuum
   correction `S(a,x)-G(x)=O(e^{-2x})` by a convergent one-sided summation.
3. Derive (or bound) the limiting coefficient `C_∞(a)=lim_{x→∞}(S-1/2)e^{2x}` consistently
   with the measured `1/x` drift, and with `C(0)=+1/2`, `C(1)=-1/2`, `C(1/2)≠0`.

Until (1)–(3) are done, the pair-sum lemma stays a numerically-resolved input, and `D(x)` and
the `C_ray` convergence stay PROGRAMME-CONDITIONAL inside the flat-cone scalar monodromy model.

## Special instructions for the gatekeeper

- **Scope limits.** This package proves the pair-sum only at the endpoints `a=0,1`. It must not
  be read as proving the interior identity, as upgrading `D(x)=n+O(e^{-2x})` or the `C_ray`
  convergence, or as discharging any clause of the Problem B missing step. Do not assert a
  status/label change.
- **What must not be asserted.** Do not assert `C(a)=(1/2)cos(πa)` (refuted). Do not assert the
  continuum-density identity `G=1/2+O(e^{-2x})` or the `1/x` drift as proved (they are
  numerical). Do not assert the Abel–Plana cancellation as proved (it is a mechanism).
- **What to re-check first (Disposition).** (i) The endpoint derivation: `cosh
  x=Σ_{m∈ℤ}I_{2m}(x)`, `sinh x=Σ_{m∈ℤ}I_{2m+1}(x)` and hence `S(0,x)`, `S(1,x)` — this is the
  only rigorous positive claim and should be re-derived independently. (ii) The bilateral
  divergence obstruction: `K_μ(x)∼(1/2)Γ(μ)(2/x)^μ` growth for `μ≫x` and the resulting
  term-wise divergence of `Σ_{j∈ℤ}e^{-x}I_{a+2j}(x)`. (iii) Reproduce `explore245_e.py`,
  `explore245_a.py`, `explore245_b.py`, `explore245_d.py` and check the invariants in the
  reproduction pack. (iv) The refutation `C(1/2)≠0` against the item-244 r2 record.
- **Literature.** arXiv:2409.14344 (CJKN-S, "The discrete analogue of the Gaussian") was
  verified to exist with kernel `K_ℤ(t,x)=e^{-2t}I_x(2t)`; the specific two-sided lattice-sum
  identity attributed to it by the scout report is **not independently verified** (abstract page
  only) and is a lead, not a result. No other citation is relied on.
- **Anchors.** The single insertion anchor `\paragraph{Which first law is established
  (conditional; not closure).}` occurs exactly once (L2595); confirm before splicing.
```