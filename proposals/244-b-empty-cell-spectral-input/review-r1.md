VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 2/3

## Verdict

The mathematics reproduces exactly and I re-derived every load-bearing step independently (including a high-precision confirmation of the asserted `O(e^{-2x})` rate that the pack itself does not test), but the payload asserts three things its own proposal classifies as unestablished, and the reproduction pack carries a wrong byte delta plus a dead control; all five are text/tooling corrections requiring no new physics.

## Source reading

Digest + targeted reads. `make_digest.py --check` was **not** relied on (permanently dirty tree ⇒ vacuous); every pin was re-hashed live. No file was unreadable. Full scan (protocol 3(a)) is not due at ordinal 159 and this is not a `STRUCTURAL` package, so it was not performed and I do not claim it.

Read in full: `CLAUDE.md`, `.claude/agents/gatekeeper.md`, `MILESTONE.md`, `scripts/payload_kit.py` (517 L), and in the proposal folder `proposal-r1.md` (525 L), `JOURNAL.md` (181 L), `payload_src_r1.tex`, `verify244_r1.py` + `verify244_r1_output.txt`, `gen244_r1.py`, `cert244_r1.py`, `edit244_payload.py`.

Targeted live manuscript reads: `chapters/appH-microscopic-proofs.tex` L2196–2240 (`sec:status-B`), L2400–2545 (item-240 per-ray paragraph, item-241 obstruction incl. `eq:per-ray-bessel-sum` L2480, coefficient L2485, deficit sentence L2487; item-242 apex paragraph L2491–2502; item-243 payload L2503–2527; anchor L2528). Also `reports/ledger.md` block `## 243`, `reports/graph/frontier.yaml` L4420/L4423–4442, `proposals/243-b-zero-cell-occupation-generic/review-r2.md` L89–118.

## Claim under review

**Claim (C-verified content).** On the constant-`τ` vanishing-jump family (`σ_j=0`, `τ_j=e^η`, `η>0`) on the flat cone of angle `2πn`, the certified set of `tr M(μ)=2` is `cosh η cos(πμ) = cos(πk/n)`, `k=0..n`, with `u_k=π^{-1}arccos(cos(πk/n)sech η)∈(0,1)`; positive roots `u_k+2j`, `(2−u_k)+2j`, `j≥0`; multiplicity `w_k=2` elliptic (`0<k<n`, `M=I`), `w_k=1` parabolic (`k∈{0,n}`, non-trivial shear); pair-sum lemma `S(a,x)=½+O(e^{-2x})`; hence `D(x)=Σ_k w_k S(u_k,x)=n+O(e^{-2x})`, theta-mass certificate `Σ_k w_k/2=n`, and `C_ray` converges on the item-243 counterexample interval.

**Original target.** Edge `B.nonblock-h2-empty-cell-spectral-input` — "what spectral input replaces the missing channel on per-ray data where the cell is empty" (minted from `proposals/243-.../review-r2.md` ~L103 and `reports/ledger.md ## 243 Routing`).

**Status: OPEN. Priority: CRITICAL PATH.** Verbatim from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L2203: `Status: OPEN. Priority: CRITICAL PATH. Completion:` / L2204–2205 `PROGRAMME CONDITIONAL.` Unchanged by this package. Note the scope qualifier carried by the package's own §"Remaining open step" item 6: a derivation of B invoking `ass:dictionary` is DERIVED only after Problem A.

## Checks performed

**Reproduction pack, all re-run live under caps (no backgrounded runs).**

- `python -I scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
- `python -I proposals/244-b-empty-cell-spectral-input/verify244_r1.py` (twice, exit 0) → `SUMMARY checks 92/92 PASS controls 12/12 FIRED elapsed 85.4s/85.8s`. `diff` against the shipped `verify244_r1_output.txt`: **only** the elapsed-time line differs. Teeth confirmed present: V3 controls "single lattice, mirror dropped, must NOT give ½" (gives 0.277084) and "spacing-3 lattice must NOT give ½" (gives 0.199889); V9 all-weights-2 control gives `n+1=3`; uniform-lattice-minus-`μ=0` control diverges (`C(20)=-1.8979`, `C(400)=-8.1014`) while restoring the atom gives `C(400)=-0.125000`.
- `python -I proposals/244-b-empty-cell-spectral-input/gen244_r1.py` (exit 0) → `guards failed: 0`, `controls fired: 11`, `payload guards: CLEAN`, 22 kit `CTRL-FIRED`. PRE pin enforced live: `364b0faf9b23d14f388f11ed2260f54c6f015d30`, 1,384,625 B, 7,070 CRLF. Payload CRLF `3c0708b3a119b28af396fa87838db8f0a7fdfd4b`, 4,399 B. Spliced `2f9b80b717ad3da1bb734c137f5655c833ef93c0`, 1,389,024 B; `appH-spliced.tex` reproduced **byte-identically** (sha1 unchanged across the run). Generator prints `PRE 1384625 + 4399 = POST 1389024`.
- `python -I scripts/payload_kit.py cert "$TEMP/cert244-gk" chapters/appH-microscopic-proofs.tex=proposals/244-b-empty-cell-spectral-input/appH-spliced.tex --probe "..."` → **CERT PASS**: `rc=[0,0,0,0]`; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0; `Overfull hbox total 0, >2.0pt 0, max 0.000pt`; 587 pages; probe found 1; throwaway-repo `git diff --check rc=0`; trailing-space control `rc=2 → FIRED`; scratch trees removed. (Book was 585 pages pre-insertion.)
- `python -I proposals/244-b-empty-cell-spectral-input/cert244_r1.py --ctrl-only` → **CERT FAIL as required**: 1 overfull, `max 740.846pt`; `CERT-SUMMARY BOTH AS EXPECTED`. The zero-overfull scan has teeth (the item-243 r1 defect is fixed).

**Independent re-derivation (not taken from the researcher).** `tr A = 2cosh η cos(πμ)`, `det A=1`, `M=A^{2n}`; Chebyshev `tr(A^m)=2T_m(tr A/2)`; `T_{2n}(x)=1 ⇔ x=cos(πk/n)`, `k=0..n`; `cos(πμ)=c ⇔ μ=±arccos(c)/π+2ℤ` giving `u_k∈(0,1)`; no double counting (`{u_k}⊂(0,1)`, `{2−u_k}⊂(1,2)`, `2(n+1)` distinct mod 2); elliptic split (`|tr A|<2`, `A=SR(πk/n)S^{-1}`, `A^{2n}=I`, `d=2`); parabolic split (k=0: `A_{22}=e^{-2η}≠1` so `A≠I`, `(A−I)²=0`, `A^{2n}−I=2nN` rank 1, `d=1`; k=n symmetric) — so "however large its nilpotent part" is justified with no extra assumption; `Σ_k w_k/2 = 1 + (n−1) = n`; `D = 2·½+(n−1)·2·½ = n`; convergence (`D−n` integrable, `D(0)−n` finite) for every `η>0`, degenerating at `η=0`. `η*(n)=π/(2n)+π³/(48n³)` re-derived by hand from `cosh η*=sec(π/(2n))` (coefficients `c=1/6`, `d=1/24` at `ε⁴`,`ε⁶`), so **appH L2524 is correct** and the 1.73% gap at `n=2` is the stated `O(n^{-5})` remainder. Cross-check against accepted text: appH L2500's `(1/12)(1/n−n)` gives `−0.125` at `n=2` and `0` at `n=1`, matching V5's `η=0` values exactly.

**New check I ran (off-default parameters, high precision).** `S(a,x)−½` at `a=0.25`, 50-digit `mpmath`, `x=3..12`: the local rate `−d log|S−½|/dx` is 1.9421, 1.9613, 1.9718, 1.9784, 1.9827, 1.9869, 1.9905 — converging to **exactly 2**, with `|S−½| ≈ 0.28·e^{-2x}`. This confirms the payload's asserted error term, which the pack does *not* test (V3/V4 tolerances are `1.8e-04` at `x=5` and `1.0e-12` at `x≥20`, i.e. far above `e^{-40}`). The same run reproduces the coefficient's `a`-dependence as **not** proportional to `cos(πa)` (ratios 0.465, 0.371, 0.184, 0.676, 0.505 at `a=0.07,0.25,0.4,0.61,0.9`), independently corroborating JOURNAL step 20(a) that the endpoint-counting prediction was falsified.

**Naive-scanner control.** My own sign-change scan of `tr M−2` over `[0,2]` at `n=7, η=1.7` found only 4 roots instead of 16. Diagnosed: the elliptic roots are *tangential* (double) zeros, since `M=I` there — exactly the undercount the pack documents (`verify244_r1.py` L129–134: "A sign-change scan misses the double roots (M = I) ... takes local minima of |f| ... falls back to bisection on f′") and the proposal's "Do not run `explore244_a.py` as evidence: its root scanner undercounts". The pack's root finder handles it; my scan confirms the caveat is real. Not a proposal defect.

**Manuscript surface (payload).** Zero `\label`, zero `\ref`, zero `\cite`; three `\eqref{eq:per-ray-bessel-sum}` (L6, L38, L44) to a label defined exactly once (appH L2480, currently used three times at L2489/L2492/L2501); `PROGRAMME CONDITIONAL` appears once, only in the required scoped closer (L60); no `Status:`/`Priority:`/`Completion:` strings; no closure claim; no process language; the `cos(πa)` origin claim is truly absent; right margin clean (whole-book overfull total 0, max 0.000pt). Splice model verified: `post == pre[:i]+payload+pre[i:]`, anchor L2528 unique and preceded by a CRLF blank line, no deletions, so appH L2203–2205 is untouched.

**Not verified / not run.** `scripts/citecheck.py` not run (correctly: the package introduces no citation). `explore244_a.py` not run as evidence (per the proposal's own instruction). `scripts/label_index.py` not re-run; my grep is equivalent for the one label involved.

## Findings

**F1 — blocking — `proposal-r1.md` L247 and L350.** Both state `PRE 1384625 + 4446 = POST 1389024`. The live generator prints `+ 4399`, and `proposal-r1.md` L380 and `JOURNAL.md` L175 both state `1384625 + 4399 = 1389024` correctly. *Reason:* the reproduction pack is the operational contract; a reviewer comparing live output to the pack sees a mismatch, and the assignment classifies a pack mismatch as blocking. The `POST` value 1,389,024 B is correct and the spliced file reproduced byte-identically, so this is a documentation defect only. *Required action:* change `4446`→`4399` at L247 and L350.

**F2 — blocking — `gen244_r1.py` L139–141.** `control('ctrl: a payload already present in PRE must be rejected', pk.splice_before(pre + payload, ANCHOR, payload) is None if False else True)`. *Reason:* this parses as `(splice_before(...) is None) if False else True`, so the condition is `False`, the `is None` branch is never evaluated, and `splice_before` is **never called**. I demonstrated the construct: the guard prints `True` without invoking the function. A dead control is blocking under the standing rule, and the printed `controls fired: 11` overstates assurance. Mitigation: the same property is genuinely exercised at L142–147 (which does call `splice_before` and catches the `AssertionError`), and JOURNAL L139–140 discloses "two are tautological controls kept for the record", so no real assurance is lost. *Required action:* delete the vacuous line (and the tautological L60–61) or make them call the function.

**F3 — major — `payload_src_r1.tex` L33–36.** The payload states flatly "The mechanism is Poisson summation, the correction being attributed to the endpoint `\(\theta=\pi\)` of the Schl\"afli integral". *Reason:* (i) `proposal-r1.md` C10 classifies exactly this as "Conjecture / mechanism only — deliberately **NOT** asserted in the payload"; (ii) L41–43 says "I therefore **removed** the origin claim from the payload rather than assert it", but `edit244_payload.py` EDITS[0] shows it was *softened*, not removed — "The mechanism is Poisson summation" survives; (iii) the researcher's own endpoint-counting prediction (`∝cos πa`) was falsified by measurement, which I independently reproduced above; (iv) my measured rate is exactly 2, which the payload neither derives nor connects to a Schl\"afli endpoint. Nothing in `verify244_r1.py` computes a Schl\"afli integral (the word appears only in comments). This is a mechanism presented as established content in manuscript text. *Required action:* soften to a mechanism reading and record that no analytic proof and no coefficient are supplied (see corrected snippet).

**F4 — major — `payload_src_r1.tex` L47–50.** "the pair of split parabolic shears at `\(\pm u_0\)` and `\(\pm(1-u_0)\)`, each of weight one, whose pair sum is one half, **that is the same theta mass that the `\(\mu=0\)` channel carried** on the uniform cone, redistributed by the shear." *Reason, three ways:* (a) arithmetically ambiguous/wrong — the two parabolic offsets (`k=0` and `k=n`, `w=1` each) contribute `2·½ = 1` to `D(x)` and theta mass `½+½ = 1`, not one half; only a single `S(a,x)` tends to `½`; (b) the identification is false — I measured on the uniform cone that `2Σ_{m≥1}e^{-x}I_{m/n}(x)` alone gives 0.9102/1.9102/2.9102 at `x=20` for `n=1,2,3`, and adding the `μ=0` atom `e^{-x}I_0≈0.0898` gives exactly 1, 2, 3 = `n`: the **entire finite mass `n` comes from the bulk lattice**, while the `μ=0` atom contributes the non-integrable `(2πx)^{-1/2}→0`, which appH L2487 (already integrated) identifies as "exactly the deficit". The sentence therefore contradicts the paragraph 20 lines above it in the same file; (c) "redistributed by the shear" is not established — `w_0=w_n=1` here and `d=1` for the uniform cone's `μ=0` (appH L2482), so the multiplicities already match and what changes is root position and lattice spacing. The proposal itself labels this "a mechanism reading" (C6) and L502–504 says the load-bearing verified content is C7 (`Σ w_k/2 = n`) and C4 (convergence). *Required action:* delete the identification clause; state only the theta-mass identity and the reason convergence is restored (see corrected snippet).

**F5 — major — `payload_src_r1.tex` L26–33.** The pair-sum lemma is displayed as an identity and introduced with "The identity is what the computation establishes", with no proof-status qualifier anywhere; `not proved`, `numerically`, `checked` are all absent from the payload. *Reason:* the proposal classifies it C3 as "Numerically established identity; analytic proof **NOT** given; correction coefficient **NOT** determined", and the headline convergence (C4) is conditional on it. The manuscript convention for such objects is explicit — appH L2501: "the zero-cell criterion is checked on seven families and is not proved in general". The researcher pre-authorizes the fix at L499–501: "require the payload's lemma sentence be softened to a verified identity — not to accept it as a theorem and not to drop the paragraph". *Required action:* add the qualifier. (The asserted *rate* `e^{-2x}` is separately confirmed by my high-precision check; what is missing is the proof and the coefficient.)

**F6 — minor — `gen244_r1.py` L98, L60–61.** `bad = payload.replace(b'\\label{', b'\\label{')` is a no-op (the control fires only via the appended `payload + b'\n\\label{x}\n'`); the doubled-anchor control `not (b'x'+ANCHOR)[:4] == b'\r\n\r\n'` is tautological. *Action:* remove or make the mutation real.

**F7 — minor — `proposal-r1.md` Scripts table / L365 and `JOURNAL.md` L139.** "runs 13 local guards **each with** an injected positive control" is inaccurate: there are 13 guards and only 7 local controls. Five of the six guards lacking a local control are covered by firing kit controls (`non-ascii`, `double-blank`, `display-balance`, `closer`, `label`), but `no \cite` (kit cite guard skipped, `cite_keys=None`) and `no \ref` have **no** control at all. I verified independently that the payload contains neither, so no claim is false. *Action:* correct the wording.

**F8 — minor — `gen244_r1.py`.** PRE is pinned by sha1 and length but the payload source sha1 is only printed, not pinned; the docstring promises a "byte report" that is never written; no `gen244_r1_output.txt` or `cert244_r1_output.txt` is shipped (item 243 shipped a canonical CRLF payload file). *Action:* pin `f0c965df…`/4,336 B and drop or honour the byte-report claim.

**F9 — minor — `JOURNAL.md` L136–142 (step 17).** Stale numbers superseded by step 21: "LF, 4246 B", "POST 1388932 B = PRE + 4307". *Action:* mark step 17 superseded or correct it.

**F10 — minor — proposal folder.** `explore244_c_output.txt` is 0 bytes and `explore244_c.py` is absent from the proposal's Scripts table. *Action:* either populate or list it as a dead end alongside `explore244_a.py`.

**F11 — minor — `payload_src_r1.tex` L27/L33.** Comma splice across the display: L26–27 ends "up to an exponentially small correction," and L33 begins "The identity is what the computation establishes:". *Action:* resolve together with F3/F5.

## Scope of what is established

**DERIVED (proved by hand, re-derived here):** the Chebyshev reduction `tr M = 2T_{2n}(cosh η cos πμ)`; the closed-form certified set and its enumeration without double counting; the multiplicity split `w_k=2` elliptic / `w_k=1` parabolic, including `A≠±I` at `k∈{0,n}` so "however large its nilpotent part" needs no extra assumption; the theta-mass identity `Σ_k w_k/2 = n`; the algebraic step `D(x) = 2·½+(n−1)·2·½ = n`; `η*(n)=π/(2n)+π³/(48n³)+O(n^{-5})` (appH L2524 confirmed correct, not false).

**CONDITIONAL (numerically established, not proved):** the pair-sum lemma `S(a,x)=½+O(e^{-2x})`. The rate is now confirmed by my own 50-digit check (local rate → 2.000, coefficient ≈ 0.28 at `a=0.25`); the coefficient's `a`-dependence is *not* `∝cos πa`; no analytic proof exists. Everything downstream (`D(x)=n+O(e^{-2x})`, convergence of `C_ray` on the counterexample interval) inherits this conditionality.

**MECHANISM READING ONLY (must not be asserted):** Poisson summation as the origin of the correction; the Schl\"afli-endpoint attribution; the identification of the split parabolic pair with the uniform-cone `μ=0` channel's "theta mass". The last of these is not merely unproved but contradicts appH L2487.

**NOT ESTABLISHED, explicitly disclaimed by the payload (L54–59):** no clause of T1 (fixed-volume stationarity `δS_D=0`), no clause of T2 (area contribution against the emergent metric), no clause of T3 (map `g^{(0)}` → emergent metric), no area response, no extension to generic `σ_j`, non-constant `τ_j`, or monodromy that is not a single power of one transfer factor, and no `η=0` degeneracy. Spacetime and the metric remain emergent; nothing here makes them fundamental.

**Still OPEN.** Problem B: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` (appH L2203–2205), unchanged. Per the package's own item 6 and Chapter 17, a derivation of B invoking `ass:dictionary` is DERIVED only after **A**. The result is a bounded positive on a non-head edge: it supplies the spectral input the minted edge asks for, and it is *not* a `C_ray` statistic extension (contrast `frontier.yaml` L4420, which ranks "measuring `C_ray` on the counterexample family" as LOWER priority under RULE 1).

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (the package's own (a)–(e), L474–488; my ranking, weighted by the 2026-11-20 derivation-first directive and by what I verified):

1. **(a) Prove the pair-sum lemma analytically, with the correction coefficient determined.** Highest rank, and I concur: it is the single weakest link, it converts the package's only conditional ingredient into a derivation, and it consumes an object this package already isolates. My measurement that the rate is exactly 2 with coefficient ≈ 0.28 is a concrete target for such a proof.
2. **(c) Carry the theta-mass certificate to the recorded `τ=1, σ=0` and `(τ,σ)=(λ,0)` data sets** (appH L2296, L2349–2355, both `T=1`). Cheapest positive follow-up: the machinery applies at `η=0` and V5 already computes `η=0`. It would let the manuscript state the certificate on its own recorded data rather than only on the counterexample — directly useful, though bounded.
3. **(b) Extend the certified-set analysis to `σ_j≠0`.** Medium rank, correctly scoped (success criterion an explicit certified set, not a divergence). This is the relaxation that actually widens the data class the Ward identity needs, so its payoff for B is the largest of the three, but the Chebyshev reduction is special to constant `τ` and `M` ceases to be a single power.
4. **(d) The `η*(n)` asymptotic correction.** Secondary; a correction to a stated remainder only. I verified the existing expression is correct to its stated order, so this is cosmetic at `n≥3`.
5. **(e) Push the item-243 bounded no-go to a wider `σ_j` class.** Bottom of record; correctly not proposed while (a)–(c) are open, and deprioritized under RULE 1 as an extension of a no-go rather than a derivation.

**Hypotheses a within-core route could relax** (named, not originated here): constancy of `τ_j` (via (b)); `σ_j=0`; the requirement that the monodromy be a single power of one transfer factor; and `η>0` (at `η=0` the parabolic pair collides and the lemma's endpoints degenerate — the package states this at L497–498).

## Recommended disposition

**Revise, then integrate.** Do not integrate the payload as it stands: F3, F4 and F5 are manuscript-text defects and the integrator inserts exactly this text. F1 and F2 are proposal/tooling defects that must be fixed before the pack can be re-run as the contract, but neither affects the inserted bytes. After the five corrections below, the package is acceptable as a conditional, narrowly scoped bounded positive on `B.nonblock-h2-empty-cell-spectral-input`; it closes nothing and changes no label. No `AUTHOR-DECISION` and no `LABEL-CHANGE-PROPOSED` is required: no status, priority or completion classification is touched, and the scope limits are correctly stated by the package itself.

## Corrected snippet

No new physics and no new assumptions are introduced by any of these; each only records what the package's own claim classification already says. Line references are to `payload_src_r1.tex` unless stated.

**1. F5 + F3 + F11 — replace L26–36** (current L26–27 keeps its first clause; the display L28–32 is unchanged):

```latex
For \(a\) in \((0,1)\) the pair of lattices attached to one offset sums to one half up
to an exponentially small correction,
\begin{equation}
  S(a,x)\;=\;\sum_{j\ge0}\mathrm e^{-x}I_{a+2j}(x)
            \;+\;\sum_{j\ge0}\mathrm e^{-x}I_{(2-a)+2j}(x)
            \;=\;\tfrac12+O(\mathrm e^{-2x}),
\end{equation}
which the computation establishes and does not prove: the decay rate is what the
numerics resolve, while neither an analytic proof of \(S\) nor the coefficient of the
correction is supplied here. What is established is the density statement itself, that a
spacing-two lattice of Bessel orders reproduces the uniform density, one half per offset
pair. Attribution of the correction to Poisson summation is a mechanism reading, not a
derived statement.
```

**2. F4 — replace L47–50:**

```latex
empty. What replaces the missing uniform-cone
channel is therefore not a root inside the cell but the pair of split parabolic shears at
\(\pm u_0\) and \(\pm(1-u_0)\), each of weight one, which together carry theta mass one.
No part of the certified mass is inherited from the uniform-cone \(\mu=0\) channel: that
channel carries the non-integrable term identified in the obstruction above, and the finite
mass \(n\) on the uniform cone comes from the bulk lattice. What restores convergence on the
empty-cell data is that the certified set is a spacing-two lattice whose smallest offset
\(u_0=\pi^{-1}\arccos(\operatorname{sech}\eta)\) is strictly positive for every \(\eta>0\).
```

**3. F1 — `proposal-r1.md` L247 and L350:** `4446` → `4399` in both `PRE 1384625 + … = POST 1389024` lines (L380 and `JOURNAL.md` L175 are already correct).

**4. F2 (+F6) — `gen244_r1.py`:** delete L139–141 and L60–61; at L98 make the mutation real, e.g. `bad = payload + b'\n\\label{x}\n'`, so every counted control calls the code it claims to test.

**5. F7 + F9 — documentation:** in `proposal-r1.md` (Scripts table, ~L365) and `JOURNAL.md` L139, replace "13 local guards each with an injected positive control" with "13 local guards, 7 with an injected local control and the remainder covered by the kit's controls, except the `no \cite` and `no \ref` guards, which are guard-only"; correct or mark superseded the step-17 byte numbers (4246 B, POST 1388932, +4307).
