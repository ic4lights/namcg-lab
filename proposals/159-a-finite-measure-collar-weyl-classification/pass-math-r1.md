# Gatekeeper MATHEMATICS PASS — verbatim report, item 159 r1 (2026-12-02)

Orchestrator note: transcribed verbatim from the gatekeeper mathematics pass (agent a275fd35c8fd6d947). Scripts: `scratch/gk159-math/`. Reads: digest + targeted (NOT a protocol-3(a) full scan — discharged this run at item 158; math pass confirms no SCAN-TRIGGER in this package). The pass noted two slow sympy scripts (`gk159_ops.py`, `gk159_ops2.py`, `gk159_fib3.py`) still running at delivery; the pass explicitly does NOT rely on them — their operator content is covered by exact hand re-derivations including the m=0 counterexample.

---

**MATHEMATICS PASS — proposal 159 r1 — no composite verdict issued (verdict pass owns the VERDICT line)**
**PROGRESS: first | OPEN: 1 blocking / 0 major (math pass)**

## Source reading

digest + targeted reads. Compact dirty digest; live `chapters/appH-microscopic-proofs.tex` re-hashed during this pass (`825d838a19ac7c6379bf7686568174e2679ea7fc`, 1,010,337 B — consistent with the proposal's PRE pin and item-158 POST). Read in full: the Problem A ledger section incl. the item-158 paragraph; the odd-powers/dichotomy paragraph (appH L340–360, incl. "ν is real for odd m and purely imaginary for even m", "(0,0) for even m at every λ", "at λ=n+1 the even family is essentially skew-adjoint as before"); the extension-selection and matrix-measure paragraphs (L361–399, incl. the anchor region); the chart/measure-triple data (ρd⁴x=(2ℓ²)⁻¹du dv dτ dφ, "up to a constant it is the only Hamilton-invariant density on Ω", L380–388); the ch17 Problem A passage; the definitions of G_{n,j,n+1}, chart, fibre dictionary, measure triple. The package changes no definition, assumption, scope statement or status passage — it inserts a new comparison-datum paragraph — so no full-scan trigger is present (3(a) discharged at item 158). **No SCAN-TRIGGER.**

## Checks performed (all independent of the researcher's scripts)

Hand re-derivations + my own scripts in `/c/Users/redgi/Projects/namcg-lab@gpu/scratch/gk159-math/` (run with `python -I`):

- **Adjoint/sandwich**: from X†=−X−div_μX and div_{μc}=div_{μ0}+X(cτ): E↦−E−2−c, B↦B, D↦−D−c, consistent with the recorded flat E^t=−E−2. M_{1/w}EM_w=E+c (w=e^{cτ}) gives G†c=(−1)^m(D+c)^mBⁿ(λ−2−c−E)=M_{1/w}G^tM_w — algebraically confirmed by hand; matches payload.
- **Conjugation**: W_cEW_c⁻¹=E−c/2, W_cDW_c⁻¹=D−c/2 ⇒ W_cGW_c⁻¹=(E+λ−c/2)Bⁿ(D−c/2)^m ✓. Shifted member G̃ symmetric (odd m)/skew (even m) via (D+c/2)†c=−(D+3c/2); W_cG̃W_c⁻¹=(E+n+1)BⁿD^m=G_{n,j,n+1} ✓ exact — **headline unitary-equivalence claim holds; break attempts fail** (it follows from the verified conjugation identity alone).
- **Rigidity (attacked hardest)**: normal-order with EBⁿ=Bⁿ(E−2n): G†c=±G becomes (−1)^m(λ−2−c−2n−E)(D+c)^mBⁿ=±(E+λ)D^mBⁿ. The E·D^{m−1} coefficient is ∓mc, so for c≠0 and **m≥1, both parities, no λ exists** ✓; at **m=0 skew-symmetry is solvable, exactly at λ=n+1+c/2** (at c=0 this reduces to λ=n+1, matching the record's own even-family statement, which covers m=0). Rigidity of λ=n+1 in the symmetric sector is vacuously true at m=0.
- **Fibre**: `gk159_fib_a.py` + `gk159_fib2.py`: shifted ODE residuals ~1e−37 (8 sets incl. m=0,5, s=±1, both c signs); threshold grid (corrected semantics) 8/8: L² solutions iff Reν_c>0 ∧ p_c=λ−1−c/2>0, **m≥1 both parities**; **m=0 never survives** (ν_c=μ/(4ⁿ(−1)ⁿsⁿ) purely imaginary for all σ,c); survival halves complementary positive measure (8 combos, both=0); |ν_c| σ-even, Reν_c σ-odd (both label-shift conventions equivalent via σ→−σ); c=0 reduction grid matches the record; w_c=1/Reν_c at p_c=n; Γ-pole/log at p_c=0. Euler law confirmed symbolically (n=1,2 Piecewise) and numerically ~1e−15 for benign p (3 "FAIL"s in fib2 were my quad precision at p≈0 endpoints; the substitution x=u^k argument gives the standard Euler integral for all p>0).
- **Measure**: ∫_{−∞}^{−T}e^{cτ}dτ finite iff c>0 (sympy Piecewise); total measure infinite every c (transverse ℝ²). Independence statement ✓ (c>0, λ=1 ⇒ p_c=−c/2<0 trivial + finite collar).
- **Payload/byte audit** (`gk159_audit.py`, `_audit3.py`, `_audit4.py`): all 10 proposal hash pins + live appH pin verified; anchor `Missing step.}An error-controlled identification` unique at byte 68009; POST reconstruction byte-exact == `appH-spliced-r1.tex`, sha `e87a4ea2ce6bd9ef73ea8584b54c94afa5001187`/1,014,500 B; **insert-r1.tex = CRLF(payload_src)+CRLF exactly** (the 73-byte delta = 71 LF→CRLF + trailing blank-line join — consistent with the splice POST accounting; no defect); closer "do not close Problem~A." exactly 1 in payload (10→11 live→spliced); withdrawn forms 0; `\cite`/`\ref{`/`\label`/process language/status labels 0 ("open" appears only as English in "choice of κ open"); all 16 token count pins exact; backslash total 291; 73 inlines, max body inline 48 B ≤ 53; displays balanced 6/6; payload is backslash- and CR-safe.
- `python -I scripts/payload_kit.py selftest` → **SELFTEST PASS (23 positive controls fired)**. Cert/rerun outputs (`cert_r1.out` CERT PASS rc=[0,0,0,0], 0 overfull >2pt; `rerun_r1.out` 150/150, FIRED=15/15) read but not re-executed (repro pass owns generator re-runs).
- **Record-support check** for the payload's context sentence: "up to a constant it is the only Hamilton-invariant density on Ω" and "the density in the trace and pairing is fixed by the background up to a constant" are recorded verbatim (appH L384, L387–388; uniqueness proof L182), so "the recorded rigidity pins c=0 within the matrix-derived class" is properly anchored — the deformation is not Hamilton-invariant for c≠0 and the record already states the matrix-side measure non-existence. Emergence preserved: chart-level comparison datum only.

## Findings

1. **BLOCKING — m=0 scope error in the even-m statements.** Location: payload_src_r1.tex L20–22, L59–66. The record's even-m dichotomy includes m=0 (appH L359 "for even m at every λ … at λ=n+1 the even family is essentially skew-adjoint **as before**", the "as before" extension being exactly the m=0 member). At m=0 with c≠0: (i) the original family **is** skew-symmetric, at λ=n+1+c/2 — falsifying "no value of λ makes the original family … skew-symmetric for even m"; (ii) ν_c is purely imaginary for all σ, so the defect spaces are **(0,0) for every λ and every c** — falsifying "solutions exactly at λ>1+c/2, for both parities of m", "at λ=n+1 infinite-dimensional for c<2n", and "At even m the deformation changes that dichotomy … infinite-dimensional exactly at λ>1+c/2 for c≠0" at m=0. The researcher's own check grid uses only m∈{1,2,3,4,5}, so the 150/150 pack is silent on m=0. Reason: verified by my hand normal-ordering solve (skew condition at m=0 reduces to λ−2−c−2n=−λ, solvable; the mcE·D^{m−1} obstruction vanishes exactly when m=0) and by `gk159_fib2.py` (m=0 survival rows all False). Required action: scope the statements to **nonzero m** ("even m≥2" / "positive m"), e.g. "for odd m or even m≥2", "for both parities of nonzero m", "At even m≥2 the deformation changes that dichotomy"; optionally add one clause recording the genuinely new m=0 fact (skew-adjoint at λ=n+1+c/2 but defect always (0,0) since Reν_c≡0). All other claims stand unchanged; no derivation is invalidated — this is a quantifier scope fix.
2. **MINOR (fix required) — "ν_c is non-real when c≠0 and σ≠0" (L38) is false at isolated σ.** Counterexamples verified: m=2, c=1, σ=c/2 gives ν_c real with Re=0.5 exactly; m=3 at σ=±c/(2√3), Re≈1.299. Generally ν_c is real exactly when m·arg(c/2−iσ)∈πℤ, i.e. σ=(c/2)tan(kπ/m), finitely many values. Downstream use is unaffected (modulus-even/real-part-odd and complementary positive-measure halves hold; Reν_c≠0 at the exceptional σ). Required action: "generically non-real (all but finitely many σ)".
3. **INFORMATIONAL** — third undisclosed comment error in the repro pack: `verify_159_r1.py` docstring line `rho_c = l^-2 r^{-2-c}` should read `r^{-2+c}` (payload/integrals use the correct sign; never executed). Flag to the repro pass.
4. **INFORMATIONAL** — the label shift −iσ↦c/2−iσ is convention-equivalent to c/2+iσ under σ→−σ; the payload's σ-even/σ-odd statements make the invariance explicit, so no action.

## Claims table

| Claim | Verdict | Evidence |
|---|---|---|
| W_c unitary, conjugation formula | **ESTABLISHED** | hand derivation of E↦E−c/2, D↦D−c/2 |
| μ_c-adjoint generators + G†c closed form + sandwich | **ESTABLISHED** | hand re-derivation; convention anchored on recorded E^t=−E−2 |
| Rigidity at odd m (λ=n+1 rigid to c=0) | **ESTABLISHED** | mc E·D^{m−1} obstruction, all m≥1 |
| Rigidity "for even m" | **FALSE at m=0** | solvable at λ=n+1+c/2 (Finding 1) |
| Shifted member symmetric/skew + W_cG̃W_c⁻¹=G_{n,j,n+1} | **ESTABLISHED** | exact algebra |
| Shifted fibre ODE, label shift | **ESTABLISHED** | numeric residuals 1e−37, 8 sets |
| Threshold iff Reν_c>0 ∧ λ>1+c/2 (m≥1, both parities) | **ESTABLISHED** | grid 8/8; m=0 exception Finding 1 |
| Weight w_c, Γ-pole, w_c=1/Reν_c at λ=n+1+c/2, c=0 reduction | **ESTABLISHED** | Euler law + grid + boundary tests |
| (∞,∞)/(0,0) dichotomy at c=0; new even-m≥2 phenomenon at c≠0 | **ESTABLISHED for m≥2** | grid; matches record |
| ν_c non-real for all c≠0,σ≠0 | **FALSE as written** (isolated exceptions); parity/complementarity ESTABLISHED | Finding 2; measure checks |
| Half-collar finite iff c>0; total measure ∞; independence of lines | **ESTABLISHED** | Piecewise + grid |
| Headline: defect data c-independent up to unitary equivalence; c≠0 a comparison datum, no gauge/κ/Problem-A consequences | **ESTABLISHED** (break attempts fail) | exact intertwining; record-anchored framing |

## Tier audit

Claim tiers honest: "exact operator identities and exact fibre integrability checks on this chart family only, with c≠0 a comparison datum" is accurate; no closure, status, priority or completion-classification language; closer single and scoped ("leave the choice of κ open … do not close Problem~A" — matches the three nearest record closers verbatim in form); Problem A untouched (rule 2); no closure-by-scope (rule 3 — the paragraph explicitly disclaims selection consequences); rule 7 respected (no unsourced numerals; all numbers are defined quantities); κ appears exactly once and is not introduced; no citations; spacetime/metric remain emergent (measure-only chart comparison; trace-density exclusivity correctly kept with the recorded density). Rule-2/3/7: clean.

## Payload audit

Byte/anchor/POST/token/EOL audit all green (details in Checks). No Overfull exposure claim re-run here (cert reports 0 > 2pt; repro pass re-compiles). No process language. Findings 1–2 are text-content, not mechanics.

## My scripts (re-run from `/c/Users/redgi/Projects/namcg-lab@gpu/scratch/gk159-math/`)

`python -I gk159_fib_a.py` (42 PASS; 9 harness-side FAILs documented inline), `python -I gk159_fib2.py` (29 OK; 3 quad-precision rows), `python -I gk159_audit3.py`, `python -I gk159_audit4.py` (characterizes insert=payload-CRLF+CRLF; closer 1/10/11). `gk159_ops.py`, `gk159_ops2.py`, `gk159_fib3.py` were still running (sympy 3-D Gaussian integrals; output tail-buffered) at review time and are **not relied on** — their operator content is covered by the hand re-derivations above, which include the m=0 counterexample solve. Symbolic/numeric output is a check, not a proof; the rigidity and m=0 results are exact polynomial-identity arguments.

## Claims NOT verified in this pass

Reproduction-pack re-execution (generator, wrongpin demo, cert compile) — owned by the repro pass; I only read recorded outputs and re-hashed inputs. The two slow operator scripts' own prints (see above).

## Notes for the repro pass

Re-run `python -I verify_159_r1.py`, `python -I make_payload_r1.py` (idempotence) and the cert after the Finding 1–2 text fixes; expect the token pins to shift (adding "2" to "even m\ge2" moves the digit pins; the `\lambda`/`\nu` counts may change with the m=0 clause). Also the docstring `r^{-2-c}` fix (Finding 3). No payload-structural change is implied.

## Recommended disposition

Revise and resubmit: add the nonzero-m scope qualifiers (Finding 1) and the generic-reality qualifier (Finding 2); everything else verifies. If Finding 1 is scoped as specified (and, at the researcher's discretion, the m=0 skew value is recorded), the package is mathematically sound as a comparison-datum result that leaves Problem A OPEN and does not move any label.
