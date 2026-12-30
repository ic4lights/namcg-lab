VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/4

## Verdict

The core result — the exact lattice reduction of `C_2`, the reflection identity, the two-fold Abel envelope, the corrected `Psi_q` tail and the factor-2 sharpening — is sound and I re-derived every link of it independently with my own code; but four corrections are required before the payload text ships, one of which (an invalid inequality in the displayed proof chain, with a concrete counterexample inside the stated hypothesis class) needs a researcher choice on how to repair it.

## Source reading

**Digest + targeted reads. No full scan was performed and none is claimed.** Protocol-3(a) (every 5th integrated item) and 3(c) (a proposal that changes a definition, assumption, scope statement or status passage) are both engaged; the established substitute was used at the author's direction this round, and the structural question of who discharges the full scan remains an **open author question**, not discharged by me.

Digest status: `python scripts/make_digest.py --check` was run in the pack; on this permanently-dirty tree `DIGEST CURRENT` carries no freshness evidence (memory: `make-digest-check-vacuous`), so I re-pinned every load-bearing file from live bytes myself.

Live pins I re-established this session:

| file | bytes | sha256 | EOL |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | 1,804,399 | `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` | CRLF 10,795 / bare LF 0 / no BOM |
| `proposals/321-a-c2-spectral-bound/payload_src_r2.tex` (LF source) | 6,076 | `50604627cd72211a…` | LF only, no BOM |
| `payload_src_r2.tex` canonical CRLF form | 6,119 | `b45114efc2eb9d856f1a775db359d7125bf4ba346ab851f4b5f7b874a781d598` | CRLF 41, sha1 `294c0b875821be1e0d09597a02d547a7c193c647` |
| `proposal-r2.md` | 59,293 | `091de3e9…` | — |
| `review-r1.md` | 36,100 | `94f3de3b…` | — |

Targeted reads performed in full: `proposal-r2.md` (all of it); `payload_src_r2.tex` (all 40 lines); `review-r1.md`; `chapters/appH-microscopic-proofs.tex` L10–24 (`sec:status-A`), L3112–3170 (item-228 closed form, item-229 smooth-profile paragraph, the insertion anchor at L3167), L3508–3547 (Problem A *Missing step*); `chapters/ch17-agenda.tex` L388 and L691–693; `reports/graph/frontier.yaml`; `MILESTONE.md`; all four verification scripts and `make_payload_r2.py`; `reports/ledger.md` entries for 321. All seven r1 files are byte-identical to the pins recorded in r1.

## Claim under review

**Claim (R-1 / U-T).** For a box lattice of `n` sites, a region cut `chi[y] in [0,1]` of compact support with a `C^2` step `S` on `[0,1]`, collar width `delta_s = cn` (`c in (0,1)` fixed) and collar strictly inside the box, the first-order mean number of the region cut satisfies

`C_2(n) <= A^2 (Psi_p + Psi_q)` for every `n >= 3`,

with `A = K/(2c)`, `K = 8M_1 + 4M_2`, `Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`, all independent of `n`.

**Claim (R-2).** The round-1 premise that avenue 1's premise is false was wrong; on the corrected compact profile the family is *bounded*, so avenue 1's premise is supported and avenue 1 is OPEN.

**Claim (R-3 / U-N1).** One integration by parts is insufficient for this argument; the second-order Abel step and the vanishing of the lattice-end data are both needed.

**Original target.** Problem A (infrared dictionary, `ass:dictionary`). Its gating sub-problem, per live `sec:status-A` (appH L12–22) and `ch17-agenda.tex` L691–693, is the general matrix-to-modular map.

`Status: OPEN. Priority: CRITICAL PATH.` — quoted verbatim from the problem-ledger appendix / `sec:status-A`: `OPEN; CRITICAL PATH for the matrix-derived label.` Completion classification `PROGRAMME CONDITIONAL`. The proposal proposes **no** label change ("Affected labels: none. No change is proposed."), which is consistent with the live label and with CLAUDE.md rule 2.

## Checks performed

### A. Pack re-run (defaults and off-default; every control fired)

`python scripts/payload_kit.py selftest` → **SELFTEST PASS, 23 positive controls fired**, matching the pack's expected output.

All four r2 scripts run with `python -I` from inside the proposal folder and exit 0. Every captured invariant output reproduced byte-for-byte in both modes (defaults and off-default). Confirmed live:

- `explore_321r2.py` section (0): the **B1 fix is present and effective** — `chi[y > y1] = 0.0` at both builders. The r1 originals are retained byte-identically so the control can fire on them, and C0 asserts the control **in both directions** (fires on r1 builders, passes on r2 builders). **22 CTRL-FIRED** across the run; no dead control.
- `investigate_321r2.py`: the **M4 fix is present** — `tot = 0.5 * float(vals.sum())` (L51–61), with the three-way invariant asserted at 12 settings.
- `bound_321r2.py`: `Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`, `K = 38.094011` (quintic step) reproduced exactly.

Off-default settings I chose myself and ran (not the pack's defaults): `n in {33, 64, 128, 129, 257, 512, 1024}`, `b in {0.03, 0.05, 0.07, 0.10, 0.15, 0.20}`, `c in {0.20, 0.25, 0.30, 0.35, 0.45, 0.55}`. At all 8 assembled settings the final bound `C_2 <= A^2 Psi` holds with `C_2/bound` between `4.3e-09` and `5.0e-07`, H1 true, lattice-end data exactly `0.0`, and U-L1 `C_2 <= B(n)` true. Hypothesis-level controls PC-6a (collar pushed to the lattice end breaks H1 and the exact vanishing of the end data) and PC-6b (the sharp family has no `n`-independent envelope constant) both genuinely fire.

### B. Independent re-derivation of U (my own code, importing nothing from the pack)

I wrote and ran my own scripts (`gk_setup.py`, `gk_reduction.py`, `gk_chain.py`, `gk_weights.py`, `gk_fast.py`, `gk_growth2.py`, outside the repository). Coverage and results:

1. **Eigensystem grounded independently.** Tridiagonal(2,−1) Dirichlet Laplacian: residual `||Dv − lambda v||_inf <= 5.83e-15`, orthogonality `<= 7.78e-15`, at `n in {16,…,257}`. Confirms `lambda_k = 4 sin^2(k theta/2)`, `theta = pi/(n+1)`, `v_k(y) = sqrt(2/(n+1)) sin(k theta (y+1))`.
2. **The closed-form chain, all four forms.** Trace form `½[Tr(Xi^2) − Tr(D^{1/2} Xi D^{-1/2} Xi)]`, eigenbasis expansion, spectral sum `½ sum_{i<k} W(lambda_i/lambda_k)|Xi_ik|^2`, and the manuscript's weight form `W(r) = (1−sqrt r)^2/sqrt r = sqrt r + 1/sqrt r − 2` agree to `<= 4.37e-15` at `n in {16,17,25,33,53,64,128,257}`. This is the load-bearing identity of the whole package and it is exact.
3. **The payload's `Xi_ik` formula.** I hand-derived the opposite overall sign from the Wronskian route and got it wrong; my numerical test then showed the **payload's sign is correct** (residual ~2e-16). Recorded as my error, not the package's. E2 verified against the built matrix via `vi @ Xi @ vk`, not a reconstruction.
4. **Reflection identity.** `G(2(n+1) − q) = (−1)^{m+1} G(q)` exact, residual `<= 6.86e-13`, no smoothness input. Confirmed.
5. **H1 and the discrete identity.** H1 (vanishing of `g` and `Dg` at both lattice ends) true, with lattice-end data **exactly 0.0** at `n = 32..512`. `D^2(h^2)[y] = (Dh[y])^2 + (Dh[y+1])^2 + 2h[y+1] D^2 h[y]` exact to `0 … 8.73e-17`.
6. **Weight estimates.** U-L2 `S_p <= pi p H_p`: worst ratio `0.3153`. U-L3 `T_q <= (2pi^2/3)q + (8pi^2/3)q(1+ln(q/2))`: worst ratio `0.0237`. I also derived U-L3 by hand (`W <= pi^2 (k−i)^2/(4ik)` gives `T_q <= (pi^2/2) q (1 + ln(q/2))`), which is a *sharper* constant than the payload's — noted, not required.
7. **Envelope.** `||D^2 g||_1 · delta_s <= K` with ratios `0.046–0.17` at `n = 12..1024`; `|G(q)| <= A n/q^2` holds with worst ratio `0.0913` even at `n = 3`; `(n+1)^2/(4n) <= n/2` for `n >= 3` — this is exactly where the stated threshold `n >= 3` comes from, and it is correct.
8. **Reflected weight, re-derived by hand.** `T_{2(n+1)−r} <= r^5 theta^4/32` for `3 <= r <= (n+1)/2`. Derived independently and verified: true `/32` ratios `0.0903, 0.0953, 0.0979, 0.0992` at `n = 64, 128, 256, 512`. See finding m-d.
9. **The flagged `Psi_q` gap — re-derived myself, as instructed.** The payload's `Psi_q` contains two tail constants (`pi^2/256` and `8pi^2(5+4log3)/16`) whose origin was flagged in r1. I re-derived both from scratch:
   - For `r > (n+1)/2`: `sum_r T_{2(n+1)−r}/r^4 <= (n/2) · U_L3(3(n+1)/2) · 16/(n+1)^4 = 8pi^2 f(n+1)` with `f(x) = (5 + 4 ln(3x/4))/x^2`. Then `f'(x) = (−6 − 8 ln(3x/4))/x^3 < 0` for `x >= 4`, hence `f <= f(4) = (5 + 4 ln 3)/16`, giving the constant `8pi^2(5+4log3)/16`. **Confirmed.**
   - For `r <= (n+1)/2`: `sum_r r theta^4/32 <= pi^4/(256 (n+1)^2) <= pi^2/256` for `n >= 3`. **Confirmed.**
   Both constants are therefore justified, and `Psi_q = 50.461741` reproduces from my own series evaluation.
10. **Factor-2 sharpening — confirmed.** The `½` in `B(n)` cancels the `2` from `(a+b)^2 <= 2(a^2+b^2)` exactly, so the assembly is `A^2 Psi`, not `2A^2 Psi`. Measured: `B(n) = 8.451728e-02`, `S_1 + S_2 = 1.029123e-01`, ratio `0.8213 <= 1`. The sharpening is real and correctly applied.
11. **R-2 (premise reversal) — confirmed with my own step.** Using my own quintic `C^2` step `S(t) = 6t^5 − 15t^4 + 10t^3` on the corrected compact profile, the family is **bounded**: fitted exponent `alpha(32..1024) = −0.107 / +0.091 / +0.028`, max/min ratio `<= 3.36`. The round-1 divergence claim was indeed an artifact of the B1 pulse bug. I also reproduced this with an independent `C^inf` step, so the reversal does not depend on the quintic.
12. **Tanh end data reproduce exactly.** `g[0] = 4.688e-4 / 4.436e-4 / 4.436e-4` and `g[L−1] = 4.973e-4 / 4.569e-4 / 4.502e-4` at the three recorded settings; tanh `C_2 ~ 1e-4`, non-monotone. This grounds R-2's mechanism sentence and the demoted dichotomy.
13. **M6 reconciliation against merged text.** appH L3158 scopes the exponent claim to `n <= 128` at `b = 0.1`, `delta_s = n/4`, and states "it is not a bound, not a proof of convergence, the sequence is not monotone, and its sign moves with the separation rule". The proposal's corrected range matches the integrated text; no manuscript change is needed and none is proposed.

### C. Payload verification (full certificate chain)

Reproduced end to end from `make_payload_r2.py`:

- **Guards:** CLEAN. `max_inline = 90` respected; no inline formula that cannot fit a line.
- **Positive controls:** 22 fired, including the escape-survival control.
- **Escape-survival guard:** byte-identical before and after the CRLF conversion; no backslash eaten (the item-144 failure mode). Verified independently by locating each load-bearing macro in the CRLF form.
- **Splice accounting:** `PRE` sha1 `7f8eb7e16ceaa95ea97631bae9e01908091c1a23`, `PRE_LEN = 1,804,399` — matches my live re-pin of `chapters/appH-microscopic-proofs.tex` exactly. Anchor verified **unique**, at line 3167, preceded by a blank line, and it moves to 3208 after insertion. `POST = PRE + 6,119 B`, i.e. exactly the canonical CRLF payload length, with the anchor's blank line consumed as the join — consistent with the recorded POST accounting rule.
- **Out-of-repo compile certificate:** **CERT PASS.** `rc = [0,0,0,0]`, 0 undefined references, 0 multiply-defined references, Overfull total 1 / above 2pt **0** / max `0.245pt`, 712 pages, both probe strings found, trailing-space control FIRED. Right-margin discipline is satisfied against the recorded baseline.
- **Census:** Status / Priority / Completion counts `11/11/11` before and after — **unchanged**. 0 new labels (so no duplicate is possible); 0 new `\cite`; 3 new `\ref`, all to defined labels (`def:rhoD`, `ass:dictionary`, `sec:status-A`).
- **Content restrictions, checked clause by clause as instructed:** the payload contains **no** compact-profile number, **no** A1, **no** citation of arXiv:2609.10840, R's dichotomy is demoted to a guide ("That observation is a guide to which families the estimate applies to; it is not asserted here as a theorem about any family, and no claim is made that the estimate fails outside the compactly supported family"), and it says **bound**, not limit ("a bound on `C_2` uniform in the refinement, not a proof of convergence of `C_2(n)` to a continuum value, and it does not identify the limit"). All five restrictions hold.
- **Closer:** one scoped status sentence, `nothing here closes Problem~A. PROGRAMME CONDITIONAL.` — correct spelling, not repeated on a consecutive paragraph.
- **No process language**, no "as proposed", no "the researcher".

### D. Citations

No new or changed BibTeX entry ships; the payload adds 0 `\cite`. `citecheck.py` was therefore not applicable, and I make no claim of having checked any literature record this round. arXiv:2609.10840 is explicitly **not** cited in the payload and is deferred to its own item.

### E. Milestone assessment (triggers 1–5, assessed fresh against `MILESTONE.md`)

- **Trigger 1 — derives an important remaining step for a Chapter-17 critical-path problem.** This is the closest call and I weighed both sides. *For:* U-T is a genuinely new, derivation-grade result on a quantity that appears in Problem A's dictionary, obtained from a reduction I verified to 4e-15, with all hypotheses checked and two hypothesis-level counterexamples firing; it is the first time this package supplies derivation-grade content for U. *Against:* (i) U-T is a **bound**, not the matrix-to-dictionary map, which is the recorded gating step of A per live `sec:status-A` and `ch17-agenda.tex` L691–693; (ii) the bound holds on a **restricted family** (compact support, fixed physical width, collar strictly interior) that `reports/graph/frontier.yaml` records as an *open avenue* (`A.omega-eps-compact-support-profile-fixed-width`, `next_2`), not as A's gating sub-problem; (iii) the bound is loose by ~7 orders of magnitude (`C_2/bound ~ 1e-8` to `1e-7`), so it constrains rather than determines; (iv) the continuum question A actually asks is untouched, as the payload itself states. **Trigger 1 does not fire.** The proposal's own reasoning ("it is not U closed … Whether this satisfies trigger 1 is for the gatekeeper to decide; I do not inflate it") is correct, and I agree with its conclusion for the reasons above rather than merely adopting it.
- **Trigger 2 — new no-go ruling out a class of routes the manuscript keeps open.** Does not fire. U-N1 rules out one route *within this argument* ("insufficient for this argument"), scoped to the envelope method; it is not a no-go about a class of routes, and the tanh observation is explicitly bounded ("no claim is made that the estimate fails outside the compactly supported family").
- **Trigger 3 — an already merged or accepted claim is wrong.** Does not fire, and I checked this specifically because trigger 3 stops the loop immediately. A1 was never integrated: no `chapters/` file contains "avenue", and `reports/graph/frontier.yaml` carries no record that avenue 1 is dead — it carries two sibling edges explicitly marked "Never merged and never dispatched as one". The B1 bug is confined to `proposals/321-a-c2-spectral-bound/explore_321.py`; no integrated passage depends on it. appH L3158 reproduces on the corrected recomputation. All r1 findings concern the *proposal*, not merged text.
- **Trigger 4 — status/priority/completion-classification change.** Does not fire. The proposal states "Affected labels: none. No change is proposed." The payload changes no label; the census is `11/11/11` unchanged. **No `LABEL-CHANGE-PROPOSED` flag.**
- **Trigger 5 — structural core change or scope change making a critical-path dependency optional.** Does not fire. `ass:dictionary`, `def:rhoD` and the matrix-to-modular map are untouched; the payload adds one paragraph and declares its scope explicitly.

**MILESTONE: none.** The loop does not stop for the author on milestone grounds.

## Findings

### Major

**M-A — the reflection sentence is false as written.** *Location:* `payload_src_r2.tex` L35, byte offset 4290 (unique, count 1): "valid for \(q\le n+1\) and, by the reflection identity, for every \(q\in[1,2n-1]\) with \(n\) replaced by \(r(q)\)." *Finding:* the reflected estimate is obtained by folding the *argument*, not the box size: `|G(q)| = |G(r(q))|` with `r(q) = min(q, 2(n+1)−q)`, and the envelope is then applied at `r(q)` with `n` unchanged. *Reason:* read literally, "with `n` replaced by `r(q)`" substitutes `r(q)` into every occurrence of `n`, including the `(n+1)^2` numerator and the `A = K/(2c)` constant. I tested the literal reading at `n = 64`: it fails by a factor **184.9**. The intended reading (replace `q` by `r(q)`) gives ratio `0.0240`, i.e. it holds with a large margin. The sentence as shipped therefore asserts something false and, worse, misdescribes the mechanism. *Required action:* change `n` to `q` in that clause. No new physics.

**M-B — "physical collar width" contradicts the integrated text on the scaling that the theorem is about.** *Location:* `payload_src_r2.tex` L27, byte offset 3064 (unique): "Let the physical collar width be \(\delta_s=cn\) with \(c\in(0,1)\) fixed". *Finding:* `delta_s` is a width in **lattice sites**; the physical width is `delta_s/n = c`. *Reason:* appH L3149, integrated and load-bearing, states verbatim: "The width \(\delta_s\) is measured in lattice sites, so a fixed \(\delta_s\) has physical width \(\delta_s/n\to0\) under refinement, and \(\delta_s\) proportional to \(n\) is the fixed-physical-width family." The payload's own hypothesis block is coherent only on the lattice-sites reading (`delta_s = cn` with `c` fixed *is* the fixed-physical-width family), so the label "physical" is simply wrong and it inverts the meaning of the central scaling hypothesis in the sentence that introduces it. *Required action:* relabel as the lattice-sites width and state the physical width explicitly. No new physics.

**M-C — the fourth bound in the displayed chain is false for a member of the stated hypothesis class.** *Location:* `payload_src_r2.tex` L31: "…and with the four bounds below this is \(\|D^2g\|_1\le(8M_1+4M_2)/\delta_s=:K/\delta_s\), using \(\|h\|_\infty\le1\), \(\|Dh\|_1\le2\,\mathrm{TV}(\chi)=2\), \(\|Dh\|_\infty\le2M_1/\delta_s\) and \(\|D^2h\|_1\le2M_2/\delta_s\)." *Finding:* the hypothesis is "a step \(S\) that is twice continuously differentiable on the closed interval \([0,1]\)". Take `S(t) = t`, which is `C^inf` on `[0,1]`, so `M_1 = 1`, `M_2 = 0`, `K = 8`. Measured on my own construction of that cut:

```
  step    n    c     M1   M2    K=8M1+4M2   ||D2g||_1*ds   <=K?   ||D2h||_1 vs 2M2/ds
  linear  32  0.25  1.00 0.000  8.0000        2.5000       OK      0.5000 vs 0.0000  FAIL
  linear  64  0.25  1.00 0.000  8.0000        2.7500       OK      0.2500 vs 0.0000  FAIL
  linear 128  0.25  1.00 0.000  8.0000        3.1250       OK      0.1250 vs 0.0000  FAIL
  linear 256  0.25  1.00 0.000  8.0000        3.1875       OK      0.0625 vs 0.0000  FAIL
  linear  32  0.50  1.00 0.000  8.0000        1.2500       OK      0.2500 vs 0.0000  FAIL
  quintic 32  0.25  1.88 5.774 38.0940        5.0709       OK      0.8350 vs 1.4434  OK
  quintic256  0.25  1.88 5.774 38.0940        6.5671       OK      0.1117 vs 0.1804  OK
```

`||D^2 h||_1` is exactly `4/delta_s` for the linear ramp while the stated bound is `0`. *Reason:* `M_2` controls the *bulk* of the second difference, `sum |D^2 chi| ~ TV(S')/delta_s`. The linear ramp has `S'' identically 0`, so its entire second difference is the pair of collar-end jumps of `D chi`, of size `||D chi||_inf = M_1/delta_s` each, appearing twice through `h = chi − chi[·+m]`. Those boundary contributions are invisible to `M_2`. The three steps the pack actually computes (the 400-point table, the exact mollifier, the `3t^2 − 2t^3` variant) all have `M_2` large enough that the bulk dominates and the bound holds with a 1.7–3x margin at `n = 12..256`; the defect bites only when `S''` is small where `S'` is not. *Scope of the damage:* the **conclusion** `||D^2 g||_1 <= K/delta_s` is *not* falsified — it holds at every tested setting including this one (`1.25–3.19 <= 8`). What fails is the displayed chain: for this family member the chain does not establish its own conclusion. *Required action (a researcher choice — see FLAGS):* either (i) carry the collar-end boundary term in the fourth bound, or (ii) add a hypothesis on `S` that excludes steps whose `D chi` has uncontrolled collar-end jumps. I am not supplying the replacement inequality; the fix is local and changes no shipped number for the families actually computed, but the text must not ship a false inequality inside a theorem.

**M-D — the supersession record's pin for `verify_321r2.py` does not match the live file.** *Location:* `proposal-r2.md`, Supersession record table. *Finding:* the table records `a735f6ad…` / `21,950 B`; the live file is `ff7e968f21735268…` / `22,027 B` (444 lines, LF, no BOM). *Reason:* a reproducibility pin that does not match the artifact it pins is worse than no pin — it tells the integrator and the author that the recorded capture belongs to a file that is not in the folder. Mitigating: the live file **does** reproduce both captured outputs byte-for-byte, which I verified, so the content is sound and only the record is stale (consistent with an edit made after the pin was written). *Required action:* re-pin the row from live bytes, or state which version the capture was taken from. Record-only; no manuscript consequence.

### Minor

**m-a — the stated separation rule does not match the pack.** `payload_src_r2.tex` L2, byte offset 528: "at separation \(m=\max(1,\lfloor bn\rfloor)\)". The pack uses `m_of(n,b) = max(1, int(round(b*n)))` (`explore_321r2.py` L131–132), and the m13 disposition prints `m = [1,1,2,2,3,5,6,10,13]` for `b = 0.05`, which is the *round* sequence (at `n = 32`: `floor = 1`, `round = 2`). Fix: state `round`, or state the rule abstractly as a separation `m = m(n)` with `m/n -> b`.

**m-b — `\|Dh\|_1\le2\,\mathrm{TV}(\chi)=2` presumes `TV(chi) = 1`.** The equality is not among H1–H3. A cut with `chi in [0,1]` has `TV(chi) <= 1`, so the displayed value `2` needs that bound stated, or the inequality should read `<= 2\,\mathrm{TV}(\chi) \le 2`.

**m-c — the U-N1 paragraph is compressed to the point of being ambiguous.** "it produces the envelope \(|G(q)|\lesssim1/q\), and \(\sum_p\pi H_p/p^3\) converges while the corresponding \(1/q^2\)-weighted sum over the reflected range does not absorb the \(T_q\) growth". Three things are elided: the `1/q` envelope carries an `n` (the first Abel term is `O(n/q)`, as the next sentence correctly says); `\sum \pi H_p/p^3` is the *second*-order `Psi_p`, not the object produced by one integration by parts; and the divergent object is `sum T_q/q^2 ~ sum (1+log q)/q`, which is never named. A reader cannot reconstruct the comparison. Recommend one sentence naming the divergent sum.

**m-d — the reflected-weight diagnostic in `bound_321r2.py` is mislabelled, and the proposal quotes the wrong column.** L412 computes `Tq[qq] / (r**5 * th**4 / 64.0)`; L413 prints `"/ (r^5 theta^4/32)"`. The proposal quotes "max `T_{2(n+1)-r} / (r^5 theta^4/32) = 0.1805, 0.1907, 0.1959, 0.1985`". Those are the **`/64`** ratios. The true `/32` ratios are `0.0903, 0.0953, 0.0979, 0.0992` — which is what my independent hand derivation of `T_{2(n+1)-r} <= r^5 theta^4/32` confirms. The inequality in the payload is correct and has ~10x margin; only the diagnostic label and the quoted numbers are wrong. Fix the print string (or the divisor) and the proposal's quotation.

**m-e — no clause separating the bounded family from the tanh profile of the immediately preceding paragraph.** The payload is inserted directly after appH L3165, whose paragraph closes at L3145 with "None of this controls the growth, derives a bound or a cancellation mechanism…". The payload then derives a bound. The two are about *different* families and the payload's demoted dichotomy sentence implies this, but a reader meeting "None of this … derives a bound" immediately followed by "and a uniform bound under refinement" will read a contradiction. One clause ("the bound is for the compactly supported family; the smooth profile of the preceding paragraph is not covered by it") removes the tension.

### Round-1 findings: re-verification of every one

All 15 r1 findings and all 3 SME dispositions are correctly dispositioned. I re-checked the load-bearing ones myself rather than accepting the table:

| r1 | disposition claimed | my verification |
|---|---|---|
| **B1** profiles never zeroed right of the collar | CORRECTED | **Confirmed.** `chi[y > y1] = 0.0` present at both builders. I first reproduced the bug myself (my own `1 − step` construction gave the pulse `1,1,1,1,1,1,0,0.104,0.5,0.896,1,0,…`) and then reproduced the fix (`1,1,1,1,1,1,1,0.896,0.5,0.104,0,0,…`). |
| **B2** dead positive control | CORRECTED | **Confirmed.** C0 fires in both directions; 22 CTRL-FIRED, no dead control; PC-6a/PC-6b fire. |
| **M1** A1 false; avenue 1 wrongly recorded dead | WITHDRAWN, premise REVERSED | **Confirmed, independently.** My own quintic and `C^inf` steps both give a bounded compact family. `frontier.yaml` carries no "dead" record; A1 was never integrated. |
| **M2** N3(compact)/N4 void | RECOMPUTED, mechanism left unresolved | **Confirmed.** The direction persists on corrected profiles; the mechanism is explicitly recorded as unresolved, not explained. Correct claim-type hygiene. |
| **M3** fit range misstated; `+0.992` a degenerate-point artifact | CORRECTED | **Confirmed.** Every exponent now carries its range; the `n=16, c=0.10` degeneracy is confirmed and excluding it moves `+0.905 -> +0.659`, `+0.221 -> +0.156`, `+0.175 -> +0.107`. |
| **M4** band-section `C_2` is 2x | CORRECTED | **Confirmed.** `tot = 0.5 * float(vals.sum())`; three-way invariant asserted at 12 settings. |
| **M5** R "established" but half is not | CORRECTED, R split | **Confirmed.** Exact reduction established (I verified it to 4e-15); the decay-of-`G` criterion is now a tested heuristic (R-T positive, U-N1 negative), not an established claim. |
| **M6** "alpha within +0.1 of zero" unscoped | CORRECTED and RECONCILED | **Confirmed against merged text.** appH L3158 scopes to `n <= 128`, `b = 0.1`, `delta_s = n/4`, and already says it is not a bound and not a proof of convergence. No manuscript change needed. |
| **m7** "convergent" overstates N1 | CORRECTED | **Confirmed.** Both scatter factors (6.25, 3.43) stated with ranges; tanh `C_2` non-monotone at ~1e-4, which I reproduced. |
| **m8** A2' unstated factor | CORRECTED | **Confirmed.** All three SME residues stated; `W` never presented as a per-mode mean-number weight; A2' kept at mechanism level; not in the payload. |
| **m9** E2 test bypasses the built matrix | CORRECTED | **Confirmed.** Asserted against `b["Xi"]` via `vi @ Xi @ vk` with a scale-aware tolerance plus a relative check. I verified E2 independently and found the payload's sign correct. |
| **m10** "C^inf" is up to a 400-point table | CORRECTED | **Confirmed.** Table error measured at `1.4440e-05`; the exact mollifier is carried as a *different* `C^inf` step, differing by `5.753e-02`. Honest. |
| **m11** anchor internally contradictory | RESOLVED | **Confirmed.** Insertion is after the item-229 paragraph ending at L3165; the anchor at L3167 is unique, preceded by a blank line, and moves to 3208. |
| **m12** paraphrase in quotation marks | CORRECTED | **Confirmed.** Verbatim source wording recorded; the phrase does not appear in the payload. |
| **m13** separation clamping at `b=0.05`, small `n` | CORRECTED | **Confirmed**, and it exposes m-a: the printed sequence `[1,1,2,2,3,5,6,10,13]` is the `round` sequence, while the payload states `floor`. |
| **SME A2** | RESUBMITTED AS STATED | Consistent. Weakening rejected, sharpened to the threefold mismatch, record-only, not in the payload, no citation shipped. |
| **SME A2'** | KEPT at mechanism level | Consistent. Three residues stated; not in the payload. |
| **SME R1** | CLOSED as a literature import | Consistent. Routed to the frontier record by the orchestrator; changes nothing in this package. |

No r1 finding was reopened, and no r1 file was modified (all seven byte-identical).

## Scope of what is established

**Established (verified identities, my own re-derivation):**
- The closed form `C_2 = ½[Tr(Xi^2) − Tr(D^{1/2} Xi D^{-1/2} Xi)] = ½ sum_{i<k} W(lambda_i/lambda_k)|Xi_ik|^2` is an **identity** under real antisymmetry of `Xi` and positive definiteness of `D`, not an approximation. All four of its forms agree to `4.37e-15`. The payload's `Xi_ik` formula and its sign are correct.
- The reflection identity `G(2(n+1)−q) = (−1)^{m+1} G(q)` holds with no smoothness input.
- The discrete identity `D^2(h^2)[y] = (Dh[y])^2 + (Dh[y+1])^2 + 2h[y+1]D^2h[y]` is exact.
- U-L1, U-L2, U-L3 and the reflected-weight bound `T_{2(n+1)−r} <= r^5 theta^4/32` all hold with margin; I re-derived U-L3 and the reflected bound by hand.
- The two `Psi_q` tail constants are justified; I re-derived `f'(x) < 0` for `x >= 4` and the `pi^2/256` bound for `n >= 3`.
- The factor-2 sharpening is exact: the assembly is `A^2 Psi`, not `2A^2 Psi` (ratio `0.8213`).
- On the corrected compact profile the family is **bounded** (R-2), reproduced with two independent steps.

**Conditional (holds only under the stated hypotheses, and the hypotheses are checked, not assumed):**
- `C_2(n) <= A^2 Psi` for the compact-support, `C^2`-step, `delta_s = cn`, strictly-interior-collar family at `n >= 3`. **But** the displayed chain establishing it contains one inequality (M-C) that is false for a member of the stated class; the conclusion survives at every tested setting, the proof does not cover the whole class as written.
- The envelope `|G(q)| <= A n/q^2` and the whole assembly depend on the **exact vanishing** of the lattice-end data, which is a property of the compact family (PC-6a shows it fails when the collar reaches the lattice end).

**Open / not established:**
- Convergence of `C_2(n)` to a continuum value, and identification of the limit. The mode-cutoff observation (`1.0911e-01 -> 1.0985e-01` over `K = 200..1600` against lattice `1.0878e-01` at `n = 1024`) is **fit-grade**, not a derivation.
- Any statement about the tanh / smooth-profile family. tanh `C_2` is empirically bounded at ~1e-4, so the non-vanishing end data is *not* a no-go for it; whether a cancellation route (rather than an envelope route) controls that family is **open**.
- The mechanism behind the `C^inf`-vs-`C^1` direction. Recorded as unresolved, correctly.
- The matrix-to-modular map, which is Problem A's recorded gating step. Nothing in this package touches it, and the proposal says so plainly.

**DERIVED, PROGRAMME CONDITIONAL, still OPEN.** Problem A remains `OPEN; CRITICAL PATH for the matrix-derived label.` / `PROGRAMME CONDITIONAL`. The payload's closer is consistent with that and changes nothing.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive, since this is a bounded result rather than a no-go):

1. **A cancellation route for the tanh family** (proposal's remaining-work item 2). Most promising: it targets the family the integrated text already discusses, it is positive-aimed, and the obstruction is precisely identified (non-vanishing end data of size independent of `n`, giving a surviving `O(n/q)` first Abel term). Success would give a uniform bound where the envelope method provably cannot go.
2. **The continuum question for the compact family** (item 3). Second: boundedness is now established, so convergence plus identification of the limit is the next step that would actually feed `ass:dictionary`. Currently fit-grade only.
3. **Tightening the bound** (item 1). Real but lowest-value per unit effort: the slack is concentrated in U-L3 (loose 40–140x) and in the un-optimized `K = 55.364`. This is a calculation, and a tighter constant does not change the claim's scope.
4. **Avenue 1 itself** (item 5), the rank-1 relaxation for the infrared derivation. OPEN, and R-1 is exactly the input it needs. Its premise is now supported.
5. **The `C^inf`-vs-`C^1` mechanism** (item 4). Recorded unresolved; valuable for understanding but least likely to move A directly.

None of these transfers to the gating matrix-to-modular map. That should be stated plainly for the orchestrator: R-1 is not progress on A's gating step.

## Recommended disposition

**Revise, then integrate.** The mathematics is sound and the package is honest about what it does and does not do; the defects are in the shipped wording and in one inequality inside the theorem, not in the result.

- **Do not integrate as-is.** M-A ships a false sentence, M-B ships a mislabelled scaling hypothesis that contradicts appH L3149, and M-C ships a false inequality inside a displayed proof chain. All three are in the payload text that would enter `chapters/`.
- **M-D** is a proposal-record correction; the orchestrator should fix the supersession pin. It blocks nothing in the manuscript.
- The four corrections M-A, M-B, m-a, m-b, m-d, m-e need **no new physics and no new assumption**; corrected LaTeX is below. M-C needs a researcher choice between two repairs and I am not supplying either.
- **The text I would accept is exactly the revised payload**, and after revision the integrator must re-run the generator so that the canonical CRLF form, the splice accounting (`POST = PRE + payload bytes`) and the compile certificate are all recomputed against the corrected bytes. The payload hash I verified this round, for reference only (it is *not* an acceptance of the current bytes), is canonical CRLF sha256 `b45114efc2eb9d856f1a775db359d7125bf4ba346ab851f4b5f7b874a781d598`, 6,119 B, sha1 `294c0b875821be1e0d09597a02d547a7c193c647`, spliced into `chapters/appH-microscopic-proofs.tex` at sha256 `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` / 1,804,399 B.
- **FLAGS: RESEARCHER-DECISION.** Only M-C involves a choice; the rest are mechanical. The question and the options:

  *M-C.* The inequality `||D^2 h||_1 <= 2M_2/delta_s` is false for `S(t) = t` (a `C^inf` member of the stated class, `M_2 = 0`, measured `||D^2 h||_1 = 4/delta_s`), because `M_2` sees only the bulk of the second difference and not the collar-end jumps of `D chi`. Two repairs are available, and the choice is the researcher's:
  - **(a) Carry the boundary term.** Keep H2 as stated and replace the fourth bound with one that includes the collar-end contribution of `D chi` (which scales as `M_1/delta_s`, twice, through `h = chi − chi[·+m]`). This widens the theorem to the whole stated class at the cost of a larger `K` and hence a larger `A`. It requires re-deriving `K` and re-running every asserted inequality and the assembled bound at defaults and off-default.
  - **(b) Tighten H2.** Keep `K = 8M_1 + 4M_2` and add a hypothesis on `S` that controls the collar-end jumps of `D chi` (for example, `S'` of bounded variation with the endpoint behaviour such that the jumps are absorbed by `M_2`, or `S''` non-vanishing at the collar ends). This keeps every shipped number unchanged but narrows the class, and the narrowing must then be stated in the payload and reflected in the hypothesis-level counterexample controls.

  Option (a) is the stronger theorem and is favourable to the infrared derivation (it covers more families, including the near-linear ramps that avenue 1 would use); option (b) is the smaller edit and preserves the published constants. Either is acceptable to me provided the payload's hypothesis block and the control set are updated consistently, and provided no inequality is shipped that a member of the stated class violates. I am not choosing between them and I am not writing the replacement inequality.

## Corrected snippet

No new physics and no new assumption is needed for the following. Each is the smallest edit that makes the shipped text accurate; byte offsets are into the LF source `payload_src_r2.tex` and each target string occurs exactly once.

**1. M-A (byte 4290) — fold the argument, not the box size.**

```tex
valid for \(q\le n+1\) and, by the reflection identity, for every \(q\in[1,2n-1]\) with \(q\) replaced by \(r(q)\).
```

**2. M-B (byte 3064) — `delta_s` is a width in lattice sites; the physical width is `delta_s/n`.**

```tex
Let the collar width in lattice sites be \(\delta_s=cn\) with \(c\in(0,1)\) fixed, so that the physical width \(\delta_s/n=c\) is fixed under refinement, and let the cut have compact support with a step \(S\) that is twice continuously differentiable on the closed interval \([0,1]\), …
```

**3. m-a (byte 528) — match the pack's separation rule.**

```tex
For a region cut \(\chi[y]\in[0,1]\) at separation \(m=\max(1,\operatorname{round}(bn))\), …
```

(or, if the rule is not meant to be part of the statement, `at separation \(m=m(n)\) with \(m/n\to b\)`.)

**4. m-b — state the total-variation bound that the equality uses.**

```tex
using \(\|h\|_\infty\le1\), \(\|Dh\|_1\le2\,\mathrm{TV}(\chi)\le2\) for a cut with \(\chi[y]\in[0,1]\), \(\|Dh\|_\infty\le2M_1/\delta_s\) and \(\|D^2h\|_1\le2M_2/\delta_s\).
```

**5. M-C — do not ship this line unchanged.** The clause `\(\|D^2h\|_1\le2M_2/\delta_s\)` and the constant `\(8M_1+4M_2\)` must be revised per the researcher's choice above. I am deliberately not writing the replacement.

**6. m-d — `bound_321r2.py` L413.** The divisor printed must match the divisor computed at L412. Either change L412 to `/ 32.0` (making the printed `0.1805…` become `0.0903…`, matching my hand derivation and the payload's inequality with ~10x margin) or change the L413 string to `"/ (r^5 theta^4/64)"`. The proposal's quotation in §Research must then be updated to whichever is kept.

**7. m-e — one clause removing the apparent tension with appH L3145.** Insert after the closing sentence of the hypothesis block, or immediately before the final scope sentence:

```tex
The bound is a statement about the compactly supported family defined above; it does not apply to the smooth profile of the preceding paragraph, whose ramp attains its endpoint values only in the limit.
```

**8. m-c — name the divergent sum.** Replace the U-N1 clause with, at most:

```tex
One integration by parts is provably insufficient for this argument: the first Abel term survives as \(O(n/q)\), and the resulting \(1/q^2\)-weighted sum over the reflected range, \(\sum_q T_q/q^2\), diverges logarithmically against the \(T_q\) growth, so the second-order Abel step and the vanishing of the lattice-end data are both needed.
```

**9. M-D — `proposal-r2.md`, Supersession record.** Re-pin the `verify_321r2.py` row from live bytes (`ff7e968f21735268…`, 22,027 B) or state which version the capture was taken from. The live file reproduces both captured outputs byte-for-byte, so only the record needs fixing.