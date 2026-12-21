VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/3

## Verdict

The core mathematics is sound and I reproduced it independently — the endpoint identities are exact, the bilateral-divergence obstruction is rigorous within its stated class, and every quoted number regenerates — but the reproduction pack states an invariant (`reflection residual 0.0`) that the shipped script does not contain, and the manuscript draft asserts three numerically-classified facts unconditionally plus one incomplete multiplicity clause that contradicts its own display; six corrections are required before integration.

## Source reading

**Digest + targeted reads. No full scan claimed.** Protocol 3(a) was discharged at ordinal 158 and is next due at ordinal 163 — not due here. **Protocol 3(c) does NOT fire**: the package changes no definition, no assumption, no scope statement and no status passage in the manuscript; it proposes one new conditional paragraph and explicitly does not touch the pair-sum equation (appH L2553-2565), the `D(x)` display (L2568-2572) or any status line.

`scratch/digest.md` is compact: head `42afc5f3…`, tree-hash `1ee5099c44ec668b`, chapters-hash `96a24bd30e378407`, 30 files, `dirty-chapters: yes`, `chapters/appH-microscopic-proofs.tex (CHANGED, 7137 lines)`. `python scripts/make_digest.py --check` printed `DIGEST CURRENT`; per the standing memory note that is no evidence of freshness on this permanently-dirty tree, so I re-hashed the pins live instead. `dirty-chapters: yes` is expected under the 2026-10-14 author directive and does not by itself trigger a full scan.

Read in full: `CLAUDE.md`; `.claude/agents/gatekeeper.md`; `proposals/245-b-pair-sum-analytic-proof/proposal-r1.md` (348 lines, 22,448 B); `JOURNAL.md`; `explore245_a.py`, `explore245_b.py`, `explore245_d.py` (source); appH L2190-2369 (Problem B entry, ledger label, missing step, recorded data sets), L2470-2617 (item-243/244 payloads, pair-sum display, anchor region); `chapters/ch17-agenda.tex` L118-132 and L625-694; `reports/ledger.md` block `## 244`; `proposals/244-b-empty-cell-spectral-input/review-r1.md` (L30-40) and `review-r2.md`; `reports/graph/frontier.yaml` edge record `B.nonblock-h2-pair-sum-analytic-proof` (full `caveat_recorded`, `lead_for_researcher`, `chain_partition`, `routing_answer`, `scout_reroute_note`); `reports/sme-scout-20261220-2316.md` (**triage only, never used as evidence**). No file was unreadable.

**Live pins re-verified exactly:** `chapters/appH-microscopic-proofs.tex` sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 B, 7,137 CRLF (LF count also 7,137). Anchor `\paragraph{Which first law is established (conditional; not closure).}` occurs **exactly once**, at L2595, preceded by the item-244 payload's closer ending L2592-2593 and a blank line at L2594.

## Claim under review

**Claim.** (1) The endpoint identities `S(0,x)=1/2+e^{-2x}/2` and `S(1,x)=1/2-e^{-2x}/2` are proved exactly. (2) The signed bilateral/two-sided Bessel lattice sum `Σ_{j∈ℤ}e^{-x}I_{a+2j}(x)` diverges for non-integer `a`, so the two-sided order-lattice identities cannot be folded to NAMCG's one-sided `S(a,x)`. (3) Numerically: the local rate → 2, `C(a)=(S-1/2)e^{2x}` drifts with `x` like a `1/x` correction, and `C(a)≠(1/2)cos(πa)`. (4) The leading half is identified with the continuum density mechanism. (5) One-sided Abel–Plana on each spacing-2 progression is the ranked open positive route.

**Original target** (`S(a,x)=1/2+O(e^{-2x})` uniformly for `a∈(0,1)`, `x→∞`), quoted verbatim from the problem-ledger appendix at appH L2202-2205:

> `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived.`

The missing step, appH L2225-2234: derive `δS_D=0` for allowed fixed-volume variations, establish the area contribution and its relation to the *emergent* metric, and supply the map from `g^{(0)}_{μν}`. `Status: OPEN. Priority: CRITICAL PATH.` Ch17 L671-676 confirms the DERIVED-gating: "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is", and Problem A is author-parked. Ch17 L688: "Problems~H, I, and J are optional within their stated scopes."

The researcher correctly states the interior target is **not** met and claims no upgrade and no label change. I confirm all of that.

## Checks performed

**Directly verified (my own runs, hard-capped 300-410 s, `python -I -X utf8`, never backgrounded):**

- **Reproduction pack, all four scripts run clean.** `explore245_e.py` (dps=40): `cosh-sum err=1.84e-40`, `sinh-sum err=0.0`, `S0-(1/2+e^-2x/2)=1.15e-41`, `S1-…=-5.74e-42` at x=3, same pattern at x=6, 10. `explore245_b.py` (dps=70): reproduces **every** quoted number — a=0.25 rate 1.98693→1.99698 (below 2), C 0.28046368→0.31071309; a=0.5 rate 2.05303→2.02130 (above 2), C −0.068499729→−0.040305352; a=0.75 rate 2.00321→2.00084, C −0.37768546→−0.36778553; at x=16 `C(0.5)=-0.049122546` vs `(1/2)cos(π/2)=2.04e-72`. `explore245_d.py` (dps=40): `G-1/2` = −1.7045e-4 (x=3) → −1.1932e-19 (x=20), `(G-1/2)e^{2x}` bounded (−0.0688→−0.0281, so no algebraic tail), `√x(S_int-1/2)` = 0.2052/0.20166/0.20075 → 0.20. `explore245_a.py` (dps=60): `C(0)=0.5`, `C(1)=-0.5` constant at x=6,10,14; `T_a=-4.127792433051565e+1487` at x=8, a=0.1.
- **Off-default parameter coverage** (memory: verify-pack parameter coverage): endpoint identities re-checked at x = 0.3, 0.7, 1.0, 2.5, 7.5, 9.0, 17.3, 25 at dps=60 — residuals `1e-61`, `0.0`, `7.8e-62`, `1.6e-61`, `3.9e-62`, `2.3e-61` etc., i.e. exact at the precision floor, including at x well below the pack's x=6. The four parity sums `Σ I_n=e^x`, `Σ(-1)^n I_n=e^{-x}`, `Σ_{m∈ℤ}I_{2m}=cosh x`, `Σ_{m∈ℤ}I_{2m+1}=sinh x` verified separately at x=0.7 (−9.1e-41) and x=17.3 (−6.8e-13, truncation-limited as expected).
- **Independent analytic re-derivation of the endpoints** (not taken from the researcher). At `a=0`, `Λ_0={0,2,4,…}∪{2,4,6,…}` = order 0 once, positive evens twice, so `S(0,x)=e^{-x}[I_0+2Σ_{m≥1}I_{2m}]=e^{-x}cosh x` because `cosh x=Σ_{m∈ℤ}I_{2m}=I_0+2Σ_{m≥1}I_{2m}`. At `a=1`, both progressions coincide on `{1,3,5,…}` so each odd order appears **twice**, giving `S(1,x)=2e^{-x}Σ_{m≥0}I_{2m+1}=e^{-x}sinh x`. The generating function at θ=0,π plus the parity split is legitimate: `Σ_n I_n(x)=e^x<∞` converges absolutely, so the split is valid. `S(0,x)=e^{-x}(e^x+e^{-x})/2=1/2+e^{-2x}/2`, `S(1,x)=1/2-e^{-2x}/2`. ✓ **Established.**
- **Reflection formula** `I_{-ν}(z)=I_ν(z)+(2/π)sin(νπ)K_ν(z)` (DLMF 10.27.5) verified exact — residual `0.0` or at the dps floor — at off-default `(ν,x)` = (0.37, 3.3), (1.9, 21.7), (0.05, 0.4), (2.71, 60).
- **Folding identity derived by hand.** For `j=-m`, `m≥1`: `sin((2m-a)π)=-sin(aπ)` (verified constant in `m` at a=0.25, 0.5, 0.9 for m=1,2,3,7,50), and `{(2-a)+2j : j≥0}={2m-a : m≥1}` exactly, so `T_a = S-(2/π)sin(aπ)Ksum`, i.e. `S=T_a+(2/π)sin(aπ)Ksum`. Sign convention matches the script. **Algebraically correct.**
- **Divergence obstruction confirmed independently, three ways.** (i) `|e^{-x}I_{a-2m}(x)|` for a=0.25 grows without bound: x=4 → 3.546e+562 at m=160; x=8 → 3.482e+464; x=20 → 9.431e+331. (ii) `K_ν(x)` against `(1/2)Γ(ν)(2/x)^ν`: ratio → 1 as ν→∞ at fixed x (0.579→0.935 at x=8; 0.038→0.658 at x=20), and `log|e^{-x}K_ν(x)|` grows without bound (x=8: 20.4→92.4→277.8→732.1 for ν=30→240). (iii) Bilateral partial sums grow monotonically, not merely large: `|T_a(J)|` at x=8 = 2.06 (J=10) → 4.82e+17 (20) → 1.79e+64 (40) → 1.00e+1127 (320). Terms do not tend to zero ⇒ divergence. Meanwhile the one-sided `S` converges (partial sums stable from J=10: 0.5000000316 at x=8; 0.5 at x=20). **Established within its exact hypothesis class: two-sided (bilateral) order lattice, non-integer shift.** It does not obstruct the one-sided sum.
- **Integer-lattice tail is rigorous**, not merely numerical: `Σ_{n≥0}I_n=(e^x+I_0)/2` gives `e^{-x}Σ_{n≥0}I_n=(1+e^{-x}I_0)/2`, and `e^{-x}I_0(x)~(2πx)^{-1/2}`, so the tail is `~(2πx)^{-1/2}/2`; `√x(S_int-1/2)→1/(2√(2π))=0.1995`, matching the script's 0.205/0.202/0.201.
- **`1/x` fit reproduced by me:** from C(8) and C(24) at a=0.75 I get `c=-0.1188≈-0.12` and `C_∞=-0.3628≈-0.363`, matching proposal L118.
- **Rule 7 (no unsourced numbers).** `C(0.25)≈0.28` is sourced: `proposals/244-b-empty-cell-spectral-input/review-r1.md` L35, the prior gatekeeper's own 50-digit off-default check ("the local rate … converging to **exactly 2**, with `|S−½| ≈ 0.28·e^{-2x}`"). No number in the package is unsourced.
- **My own cross-check of S against G** (adds information; not in the pack): `S(0.25,x)-G(x)` = 3.65e-8 (x=8), 1.244e-11 (12), 4.21e-15 (16), 1.42e-18 (20), against `e^{-2x}` = 1.13e-7 / 3.78e-11 / 1.27e-14 / 4.25e-18 — a stable ratio 0.32-0.334. So the lattice-continuum difference is `O(e^{-2x})` with coefficient ≈ 0.33. This **supports** the draft's claim but is numerical only.
- **Shared tooling.** `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0. No `payload_kit.py cert` is applicable: the proposal correctly discloses that no payload was spliced and no certificate is produced this round. No generator exists for this package.
- **Citation.** arXiv:2409.14344 fetched: **"The discrete analogue of the Gaussian", Gautam Chinta, Jay Jorgenson, Anders Karlsson, Lejla Smajlović**, arXiv:2409.14344 [math-ph] (v1, 22 Sep 2024), DOI 10.48550/arXiv.2409.14344, 21 pp. The abstract explicitly identifies the kernel `K_Z(t,x)=e^{-2t}I_x(2t)`. **Existence and the kernel attribution: VERIFIED.** The specific lattice-sum identity (24) is **not independently verified** — the abstract page does not state it, and the proposal says exactly that (L182, L342-345). The package relies on it only as a lead, so this is not a defect. No new or changed BibTeX entry is introduced, so `citecheck.py` is not applicable. The HSS arXiv:2311.06489 reference appears only in the scout report, **not** in the proposal; I did not rely on it.
- **Anchors / labels.** The draft adds zero `\label`, zero `\ref`, zero `\cite`. The pair-sum equation at appH L2553-2565 carries no label, so the prose-only reference is safe. No duplicate label can arise.
- **Stale-passage check.** appH L2560-2565 already says "the decay rate is what the numerics resolve, while neither an analytic proof of `S` nor the coefficient of the correction is supplied here". The new paragraph is consistent with it and contradicts nothing. No other passage becomes stale.

**Not verified / not run:** the right-margin **compile** check (I have no write tool and am read-only; I cannot create a scratch `.tex`), so this obligation is assigned to the integrator's `build_check.py` run — see F9 for my static assessment. The content of CJKN-S identity (24). The reconciliation of item-244 r1's cos-ratios with item 245's at a=0.25 and a=0.4 (not load-bearing; explained by the `1/x` drift).

## Findings

**F1 — Severity: blocking. Location:** `proposal-r1.md` L242 and L255-257 (reproduction pack); `explore245_a.py`.
**Finding.** The pack states for `explore245_a.py`: "`C(0)=0.5`, `C(1)=-0.5` constant in `x`; **reflection residual `0.0`**; bilateral `T_a` magnitude `>1e+100`". The shipped script contains **no reflection check at all** — `grep` for `reflect|besselk|residual` returns only the `Ksum` builder at L50 and the docstring at L5-6; `mp.besselk` is used solely to form `Ksum`, never against the reflection formula. Separately, the script table (L242) lists "folding identity" as a check, but the column that would confirm it, `T+corr-S`, prints cancellation noise: `6.36e+1429`, `3.81e+1426`, `-2.73e+1429` (x=8), `1.59e+1287`, `-7.39e+1286` (x=12), `5.94e+1232`, `-2.84e+1232` (x=14) — not `0.0`. The truncations are mismatched (`T_bilateral` runs `range(-J,J+1)` with `J=400` unconditionally; `Ksum` breaks on its own `|v|<1e-55 and m>ceil(x)` criterion), so the identity cannot close numerically as written. `JOURNAL.md` L17 repeats the unsupportable claim ("Reflection … verified exact (residual 0.0)").
**Reason.** Review method step 3: a mismatch between the pack's stated invariant outputs and the script is a blocking finding. A downstream agent following the pack cannot verify the reflection claim, which is the load-bearing step of the obstruction argument.
**Required action.** Two-part, documentation-only. (a) Add a real reflection check to `explore245_a.py` (or a new `explore245_f.py`) printing `I_{-ν}-I_ν-(2/π)sin(νπ)K_ν` at several `(ν,x)`; I verified it is `0.0` or at the dps floor at (0.37, 3.3), (1.9, 21.7), (0.05, 0.4), (2.71, 60), so the invariant will hold once the check exists. (b) Correct the pack and the script table to record that the folding identity is **derived algebraically** (sign `sin((2m-a)π)=-sin(aπ)` verified) and that the bilateral sum is only computable up to cancellation at `dps=60`, not numerically confirmed. Correct `JOURNAL.md` L17 to cite the check that actually exists. **The mathematics is sound; only the pack is wrong.**

**F2 — Severity: major. Location:** draft L212-218 (proposal-r1.md).
**Finding.** Three numerically-classified facts are asserted unconditionally in manuscript prose, and one causal mechanism is asserted that the proposal itself classifies as unproved and that the same paragraph's own `a=0` result contradicts:
- L212 "the resolved rate `e^{-2x}` **is confirmed**" — the proposal's own table (L176) classes the rate as "numerical (high precision; **not proved**)".
- L215-216 "The leading half **is** the continuum density `∫_0^∞ e^{-x}I_ν(x)dν`" — the proposal's table (L178) classes `G=1/2+O(e^{-2x})` as "numerical (**not proved**)", and L333 instructs "Do not assert the continuum-density identity `G=1/2+O(e^{-2x})` … as proved".
- L217-218 "which the offset lattice `a>0` **lacks, so** it matches the continuum to exponentially small error" — a causal claim the proposal classifies as "conjecture/mechanism (not proved)" (L180) and L334 forbids asserting as proved. It is also contradicted by the paragraph's own first result: at `a=0` the lattice **does** contain the `ν=0` order, yet `S(0,x)=1/2+e^{-2x}/2` is purely exponential. The operative difference between `ℤ_{≥0}` and `Λ_0` is not the presence of `ν=0` but the parity structure.
**Reason.** Rule 6 and the gatekeeper tier-audit duty: new prose must not assert unconditionally what its own source record treats as conditional. The proposal's classification table and its "What must not be asserted" list are both stricter than its own draft.
**Required action.** Re-anchor each clause to its tier (corrected snippet below). The integer-lattice algebraic tail may stay unconditional — it is rigorous — but the continuum agreement and the rate must be marked as resolved by the numerics, and the causal clause must be dropped or hedged.

**F3 — Severity: major. Location:** draft L204 (proposal-r1.md).
**Finding.** "and at `a=1` the odd orders, so `S(1,x)=e^{-x}sinh x`". At `a=1` the two progressions `{1+2j}` and `{(2-1)+2j}` coincide, so **each odd order appears twice**. Read literally with multiplicity one, the prose gives `e^{-x}Σ_{m≥0}I_{2m+1}=e^{-x}sinh(x)/2=1/2-e^{-2x}/4`, which **contradicts the displayed equation two lines below**. The `a=0` clause states its multiplicity explicitly ("with the positive ones doubled"); the `a=1` clause states none, so the omission reads as an error rather than as shorthand.
**Reason.** The manuscript must be the smallest *accurate* record; here the prose supports a false intermediate step.
**Required action.** One clause: "and at `a=1` the odd orders, **each twice**, so …". (`explore245_a.py` L11 has the same terseness; correct it there too for consistency.)

**F4 — Severity: major. Location:** `proposal-r1.md` L42-43, L63, L278-280, L324, L328-331 (scope statement).
**Finding.** The scope statement carries three of the four required pathfinder-caution elements — no upgrade beyond the flat-cone scalar monodromy model (L42-43, L63, L324), discharges no clause of the Problem B missing step (L43, L330), converts nothing on Problem B's label (L278-280, L331) — but **never records the inherited conditionality**. The frontier's `caveat_recorded` for this exact edge states: "it is CONDITIONAL on the same two manuscript records appH L2296 and L2349-2355 as items 242 and 243", and its `why_not_the_alternates` (vi) records "The apex resolvent identification stays GATED on item 237 and is not minted." Neither appears anywhere in the proposal (grep for `2296`, `2349`, `237`, `resolvent` returns nothing).
**Reason.** Binding scope check (i) requires all four elements. The omission also matters because the item-244 payload immediately above (appH L2587-2592) scopes the model but does not itself cite the recorded data sets, so nothing in the insertion site restates the dependency.
**Required action.** Add one clause to the proposal's scope statement recording that any future success here remains conditional on the recorded transmission-data sets at appH L2296 and L2349-2355 and on the item-237 apex-resolvent identification. **This belongs in the proposal, not in the manuscript paragraph**: the paragraph's claims are about `S(a,x)` as a Bessel-lattice object and the model scope is already carried by the adjacent item-244 closer, so adding it to the LaTeX would not be the smallest accurate record.

**F5 — Severity: minor. Location:** draft L224 (proposal-r1.md) vs appH L2592-2593.
**Finding.** The draft closes "Problem~B remains open and PROGRAMME CONDITIONAL." — verbatim identical to the closing sentence of the item-244 payload at L2592-2593, which the new paragraph immediately follows. Two consecutive paragraphs end with the same status line. The draft's `\paragraph{…(conditional; not closure).}` also duplicates the title parenthetical of the anchor paragraph immediately after it (L2595).
**Reason.** Review method step 7 names repeated closing status lines on consecutive paragraphs as a defect; CLAUDE.md requires each new conditional paragraph to close with *one scoped* status sentence, which is better served by a non-duplicative closer.
**Required action.** Replace the closer with a scoped sentence that is not a verbatim repeat (corrected snippet below). The identical paragraph-title parenthetical is acceptable and may stay.

**F6 — Severity: minor. Location:** `explore245_d.py` L33-39; proposal L244 (script table).
**Finding.** The "representation check" prints `A-I_ν-(sin νπ/π)K_ν` with `A=(1/π)∫_0^π e^{x cos θ}cos(νθ)dθ` and returns **nonzero** residuals: −9.8591e-5 (ν=0.3, x=5), −7.4106e-6 (ν=0.7, x=8), −0.10335 (ν=0.25, x=0.25). I established this is a **mis-stated identity, not quadrature error**: splitting the panel into `[0, π/16, π/4, π/2, 3π/4, π-1e-6, π]` gives byte-identical values, and the correct Poisson-type representation is `I_ν(x)=(1/π)∫_0^π e^{x cos θ}cos(νθ)dθ − (sin νπ/π)∫_0^∞ e^{-x cosh t - νt}dt`, with the `∫_0^∞ e^{-x cosh t-νt}dt` term, **not** `K_ν(x)`. With that term my residuals are −6.7e-52 to 9.3e-51 at dps=50 — exact at the floor.
**Reason.** A listed check that prints a nonzero residual against a *false* identity invites a downstream reader to record a failure of a true one. Not load-bearing: the obstruction uses the reflection formula (DLMF 10.27.5), which I verified exactly, and the representation is not in the pack's stated invariants or in the claim table.
**Required action.** Either correct the printed identity to the `∫_0^∞ e^{-x cosh t-νt}dt` form or delete the check and its row in the script table.

**F7 — Severity: minor. Location:** `explore245_b_output.txt` L35-45; quoted at proposal L120.
**Finding.** The column header reads `C(a)/cos(pi a)` but the values are `C(a)/((1/2)cos(pi a))`: at a=0.1, C=0.44805199 and `cos(0.1π)=0.951057`, so `C/cos(πa)=0.4711`, yet the table prints 0.942219 = twice that. The proposal quotes the mislabelled column at L120 ("`C(a)/cos(πa)` is non-constant (0.94→1.01)"). The conclusion is unaffected — the ratio is non-constant under either convention — but the factor 2 is what reconciles these numbers with item-244 r1's ratios (0.465, 0.371, 0.184, 0.676, 0.505 at a=0.07, 0.25, 0.4, 0.61, 0.9): halving gives 0.471 / 0.426 / 0.318 / 0.621 / 0.503, which match r1 closely at a≈0.1 and a=0.9 and differ at a=0.25 and a=0.4 exactly as the `1/x` drift the package measures requires.
**Required action.** Fix the header to `C(a)/((1/2)cos(pi a))` and fix the quote at L120.

**F8 — Severity: minor. Location:** proposal L121 and L341.
**Finding.** L121: "This independently reproduces the item-244 **r2** refutation"; L341 instructs the gatekeeper to re-check "(iv) The refutation `C(1/2)≠0` against the item-244 **r2** record". The `(1/2)cos(πa)` refutation is in item-244 **review-r1.md L35**, the prior gatekeeper's own 50-digit off-default check. `review-r2.md` contains no such refutation: its L28 Observation says only that `C(a)` "is smooth at moderate x and can pass near zero for some a" and closes "**No required action**" — consistent with `C(1/2)≠0` being possible, but it does not refute the cosine form. Also, "reproduces" overstates: the *conclusion* (not proportional to `cos(πa)`) is reproduced, but the ratios differ from r1's at a=0.25 and a=0.4 (F7).
**Required action.** Correct the attribution to r1 and soften "reproduces" to "reproduces the conclusion; the ratios differ from r1's at moderate x, consistent with the `1/x` drift measured here".

**F9 — Severity: minor (verification gap, not a proposal defect). Location:** draft L197.
**Finding.** The proposal states "Long formulas are set as displays to respect right-margin discipline." I **could not run the compile check** — the gatekeeper has no write tool and is read-only, so I cannot create a scratch output directory. Static assessment: the widest candidate inline fragment is `\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\)` (symbol-count proxy 14) and `\(e^{x\cos\theta}=\sum_{n\in\mathbb{Z}}I_n(x)e^{in\theta}\)` (13), against 9,115 distinct inline fragments already in `appH` whose widest reach proxy 83 (`(x-y)(\partial_x h_p-\partial_y h_p)=(x-y)^2\sum…`) and compile under the 2pt threshold with `\emergencystretch=2em` (`namcg-book7.tex`). The draft's inline math is therefore very likely compliant, and the endpoint identity is correctly a display.
**Required action.** None on the proposal. The integrator must run `python scripts/build_check.py` and confirm zero Overfull `\hbox` above 2pt against the recorded baseline; that obligation is **not discharged by this review**. Note also, for the integrator, the standing splice accounting: the payload must end CRLF and the blank-line join at L2594 must be pinned and POST recomputed independently.

**No finding** against: the endpoint derivation; the divergence obstruction; the claim classification table; the route ranking; the "Routine" milestone assessment; the decision not to change any label; the disclosure that `explore245_c.py` is superseded (its output file is 0 bytes, correctly excluded from the pack); the absence of process language in the draft; the absence of new `\ref`/`\label`/`\cite`. Spacetime and the metric remain emergent throughout — no route or sentence introduces a fundamental metric (`EMERGENCE-RISK: none` in the scout, which I do not rely on).

## Scope of what is established

**DERIVED (rigorous, within stated hypotheses):**
- `S(0,x)=1/2+e^{-2x}/2` and `S(1,x)=1/2-e^{-2x}/2`, exactly, for all `x>0`. Derived from the Bessel generating function at θ=0,π plus the parity split; verified at the dps=60 floor at off-default x = 0.3, 0.7, 1.0, 2.5, 7.5, 9.0, 17.3, 25.
- The reflection formula and the folding identity `S=T_a+(2/π)sin(aπ)Ksum` as algebraic relations, with `sin((2m-a)π)=-sin(aπ)` constant in `m`.
- The signed bilateral order-lattice sum `Σ_{j∈ℤ}e^{-x}I_{a+2j}(x)` **diverges** for every non-integer `a`, because the reflected terms `e^{-x}I_{a-2m}(x)` do not tend to zero (they grow super-exponentially once `2m≫x`). **This is a bounded no-go and its hypothesis class must be stated exactly as: two-sided (bilateral) order lattice, non-integer shift.** It does **not** obstruct the one-sided `S`, which converges, and it does **not** obstruct integer-shift two-sided identities, where the reflected terms are ordinary `I`-Bessel and the published identities hold. Within the core, the hypothesis that a within-class route could relax is the *one-sidedness* of the lattice, not the non-integer shift: the divergence is driven by the `K`-growth of the `j→-∞` half, so any route must either regularize that half or never form it.
- The integer one-sided lattice tail `e^{-x}Σ_{n≥0}I_n(x)=(1+e^{-x}I_0(x))/2` with `e^{-x}I_0(x)~(2πx)^{-1/2}`.

**CONDITIONAL / numerically resolved only (not proved):** the rate → 2 for interior `a`; the `1/x` drift of `C(a,x)` and the fitted `c≈-0.12`, `C_∞(0.75)≈-0.363`; `C(a)≠(1/2)cos(πa)`; `G(x)=1/2+O(e^{-2x})` with no algebraic tail; the lattice-continuum agreement `S(a,x)-G(x)≈0.33\,e^{-2x}` (my own check, adds to the record but is numerical); the Abel–Plana boundary-cancellation mechanism (**conjecture/mechanism**).

**OPEN — the original target.** `S(a,x)=1/2+O(e^{-2x})` uniformly for `a∈(0,1)` remains **unproved**. The interior is exactly where the package proves nothing. Consequently:

- **Problem B: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL** (appH L2202-2205, quoted verbatim above). No label may change and none is proposed. The package discharges **no** clause of the missing step at appH L2225-2234 (`δS_D=0`; the area contribution and its relation to the *emergent* metric; the map from `g^{(0)}_{μν}`). Even a full proof of the pair-sum lemma would not discharge any of them: per ch17 L671-676 a DERIVED status for B remains gated by Problem A, which is author-parked, and per the frontier `caveat_recorded` a pair-sum proof would upgrade the conditional `D(x)` and `C_ray` convergence **inside the flat-cone scalar monodromy model only**, remaining conditional on appH L2296 and L2349-2355 and on the item-237 apex-resolvent identification.
- **The edge `B.nonblock-h2-pair-sum-analytic-proof` stays OPEN.** This package is a bounded advance on it, not its discharge.

**Open avenues this no-go leaves open, ranked** (per the 2026-10-15 directive; I record these as the sources state them, not as originating research):
1. **One-sided Abel–Plana on each spacing-2 progression** (the researcher's route 1, and my ranking agrees). It is the only route that respects the obstruction, since it never forms the divergent bilateral half. The open analytic step is an `O(e^{-2x})` bound, uniform in `a∈(0,1)`, for the Abel–Plana imaginary integral, i.e. an asymptotic bound for `I_{a±2it}(x)` at complex order shift in the relevant regime, plus proof of the endpoint/boundary algebraic cancellation. **Most promising.**
2. **Uniform Debye/Airy asymptotic plus lattice summation** (route 2). Genuinely new in its uniformity in `a∈(0,1)`; conditional sharpening of (1) rather than an independent route.
3. **Relax the one-sidedness hypothesis by regularization** (route 3, Kitajima-type regularized Poisson summation). This is the one hypothesis the no-go actually constrains — the divergence comes from the `j→-∞` half — so a regularization that tames it without changing the one-sided value would extend the method's reach. Requires new mathematics; lower rank because it widens machinery rather than deriving the target.
4. **Prove `G=1/2+O(e^{-2x})` and `S-G=O(e^{-2x})` directly** by a convergent one-sided summation (the researcher's remaining-open-step (2)), and derive or bound `C_∞(a)` consistently with the measured drift and with `C(0)=+1/2`, `C(1)=-1/2`, `C(1/2)≠0` (step (3)).
5. Downstream and not routed here: the ledger `## 244` relaxations (2) theta-mass certificate to the recorded data sets and (3) the `σ_j≠0` extension, the latter carrying no published route per the scout (triage only).

## Recommended disposition

**Revise, then integrate.** The proved content is worth integrating as new conditional text: the endpoint identities are a genuine (if small) derivation on a critical-path object, and the divergence obstruction is a reproducible bounded no-go that correctly redirects the route choice away from two-sided folding. It is the smallest accurate record of what was actually established, changes no label, and contradicts no existing passage.

**Do not integrate the draft as written.** F2 and F3 must be fixed first: F3 because the prose as written supports a value contradicted by its own display, F2 because it asserts unconditionally what the package's own classification table marks unproved. F1 must be fixed before any downstream agent relies on the pack. F4-F8 are proposal-side corrections. F9 is the integrator's compile obligation.

**Exact insertion.** `chapters/appH-microscopic-proofs.tex`, immediately before the unique anchor `\paragraph{Which first law is established (conditional; not closure).}` at L2595 (re-pinned this review: sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 B, 7,137 CRLF, anchor count 1), i.e. after the item-244 payload's closer at L2592-2593 and the blank line at L2594. Nothing else moves: the pair-sum equation (L2553-2565), the `D(x)` display (L2568-2572), the Problem B ledger label (L2202-2205) and the missing step (L2225-2234) are all untouched. Payload must end CRLF; pin the blank-line join and recompute POST independently.

**Flagged `RESEARCHER-DECISION`** — one open wording choice that does not change any status, priority, completion label, Chapter 17 scope, the critical-path set, a core assumption or merged text:

*Question.* How much of the continuum-density mechanism should the integrated paragraph record?
*Option A (my recommendation, used in the snippet below):* record only what is rigorous or explicitly tier-marked — the endpoint identities, the rigorous integer-lattice tail, the divergence obstruction, and the numerically-resolved rate/coefficient structure with the causal clause dropped. Smallest accurate record; no mechanism claim to maintain.
*Option B:* record the mechanism as an explicitly labelled conjecture ("the agreement is consistent with a boundary-cancellation mechanism that is not proved here"). Slightly more informative for a future Abel–Plana package, but it puts an unproved mechanism into manuscript prose that the ledger treats as open, and it invites a later reader to mistake it for a step.
*Option C:* omit the continuum-density sentence entirely and keep only the endpoint identities plus the obstruction. Most conservative, but it discards the rigorous integer-lattice tail fact, which is the one piece of the mechanism that is derived.

Option A is favored by the 2026-11-20 derivation-first directive: it keeps the rigorous content and leaves the mechanism for the package that can prove it.

## Corrected snippet

No new physics and no new assumption is introduced. Extra assumptions: **none**. Changes are (i) the `a=1` multiplicity clause (F3), (ii) tier markers on three clauses and removal of the unproved causal clause (F2), (iii) a non-duplicative scoped closer (F5), (iv) `a+2j, j→-∞` instead of `a+2ℤ→-∞` for clarity and shorter inline math.

```latex
\paragraph{Analytic structure of the pair-sum correction (conditional; not closure).}
The pair-sum \(S(a,x)\) is exactly evaluable at the two endpoints of the offset interval. At
\(a=0\) the offset lattice is the even orders with the positive ones doubled, so
\(S(0,x)=\mathrm e^{-x}\cosh x\), and at \(a=1\) the odd orders, each twice, so
\(S(1,x)=\mathrm e^{-x}\sinh x\); the Bessel generating function
\(e^{x\cos\theta}=\sum_{n\in\mathbb{Z}}I_n(x)e^{in\theta}\) at \(\theta=0,\pi\) yields
\begin{equation}
  S(0,x)=\tfrac12+\tfrac12\,\mathrm e^{-2x},
  \qquad
  S(1,x)=\tfrac12-\tfrac12\,\mathrm e^{-2x}.
\end{equation}
For interior \(a\in(0,1)\) the numerics resolve the same rate \(\mathrm e^{-2x}\), but the
measured coefficient \((S-\tfrac12)\mathrm e^{2x}\) drifts with \(x\), and it is not
\(\tfrac12\cos(\pi a)\), which vanishes at \(a=\tfrac12\) while the measured coefficient does
not. The leading half agrees with the continuum density
\(\int_0^\infty \mathrm e^{-x}I_\nu(x)\,d\nu\), which the numerics likewise resolve without an
algebraic tail, whereas the integer-order one-sided lattice does carry one,
\(\mathrm e^{-x}I_0(x)\sim(2\pi x)^{-1/2}\), from the order \(\nu=0\). A two-sided folding
route is not available: the reflected orders \(a+2j\), \(j\to-\infty\), bring in
\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\), which grows for large order, so the signed
two-sided Bessel sum diverges and the one-sided structure is essential. An analytic proof for
interior \(a\) remains open; this paragraph supplies no clause of the stationarity, the area
response or the map of the Problem~B missing step, and the pair-sum lemma remains a
numerically-resolved input there.
```

Note on the divergence sentence: it is stated for the **signed two-sided** sum with a **non-integer** shift. That exact hypothesis class should be carried in any future quotation of this paragraph; the sentence as written ("the signed two-sided Bessel sum diverges") is correct but a reader must not generalize it to integer shifts, where the published identities hold. If the researcher wants that boundary stated in the manuscript, one clause suffices — but it is not required, and adding it would not be the smallest accurate record.

Relevant files (absolute paths):
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\explore245_a.py` (F1)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\explore245_d.py` (F6)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\explore245_b_output.txt` (F7)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\JOURNAL.md` (F1)
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (insertion site L2594-2595; untouched L2202-2205, L2225-2234, L2553-2565, L2568-2572)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\244-b-empty-cell-spectral-input\review-r1.md` (L35, the actual cos refutation; F8)
- `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\frontier.yaml` (`caveat_recorded` for the edge; F4)

I have written nothing: no file was created, modified, staged or committed. The orchestrator should save this text as `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\review-r1.md`.
