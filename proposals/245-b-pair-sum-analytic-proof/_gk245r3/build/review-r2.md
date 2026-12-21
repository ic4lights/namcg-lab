VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict

The mathematics is sound, the reproduction pack is byte-reproducible, every round-1 finding is closed or correctly reassigned, and all three self-discovered discrepancies are confirmed as genuine errors in *my own* `review-r1.md`; but the payload's divergence sentence states the obstruction without its non-integer-shift hypothesis, which the binding scope directive requires to travel with it and which the same paragraph's own endpoint results contradict, so one two-word insertion is required before integration.

## Source reading

**Digest + targeted reads.** No full scan.

- `python scripts/make_digest.py --check` → `DIGEST CURRENT`, rc=0. Per the standing memory note this is vacuous on this permanently-dirty tree (`dirty-chapters: yes`), so I re-pinned live rather than relying on it. Digest head `42afc5f3908b5b6b9bc351e010399a9d1b0fa4c4`, tree-hash `1ee5099c44ec668b`, chapters-hash `96a24bd30e378407`, 30 files.
- **Protocol 3(a) is not due.** Full scan was discharged at ordinal 158 (item 243); next due 163. This is ordinal 160.
- **Protocol 3(c) does not fire.** The package inserts one new `\paragraph` before an existing anchor. It edits no existing line of `chapters/`, and changes no definition, assumption, scope statement or status passage. Verified by reading the payload in full and by confirming the anchor and its neighbours are untouched in the working tree.
- **`scripts/citecheck.py` is not applicable.** The payload contains zero `\cite`, zero `\ref`, zero `\label`, zero `\eqref` (machine-verified, below), and the package introduces no BibTeX entry. The DLMF references in the proposal are hand-verified web records, not bib entries.
- **`scripts/payload_kit.py selftest`** → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, rc=0. No generator exists for this package and no splice has been performed, so `payload_kit.py cert` is not applicable; the compile certificate is the integrator's F9 obligation.

**Live pins re-verified by direct hash and read** (all match the values recorded in the proposal and in `review-r1.md` L127):

| pin | value | status |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` sha1 | `a88867eebc603ea5aae7cb15f3d041946d1433a6` | ✓ |
| bytes / CRLF pairs | 1,389,496 B / 7,137 CRLF | ✓ |
| anchor occurrence count | **1** | ✓ |
| anchor byte offset / line | 369975 / **L2595** | ✓ |
| item-244 payload | L2528–2593, closer L2592–2593, blank L2594 | ✓ |

Anchor text, exactly once: `\paragraph{Which first law is established (conditional; not closure).}`

Files read in full for this review: `CLAUDE.md`; `.claude/agents/gatekeeper.md`; `proposals/245-b-pair-sum-analytic-proof/proposal-r2.md` (631 lines); `review-r1.md` (182 lines); `JOURNAL.md` (185 lines); `explore245_f.py`, `explore245_d.py`, `explore245_b.py`, `explore245_e.py`, `explore245_a.py`, `check245_margin.py` and their recorded outputs; `chapters/appH-microscopic-proofs.tex` L2199–2240, L2470–2600, L2840–2860, L3605–3625, L4755–4770; `chapters/ch17-agenda.tex` L118–140, L645–690; `proposals/244-b-empty-cell-spectral-input/review-r1.md` L20–50; `MILESTONE.md` L1–46; `reports/graph/frontier.yaml` L1–40.

**Not read / not verified:** `reports/ledger.md` blocks `## 244` and `## 245` (not needed; the proposal's claims do not depend on them and the status passages I quote come from the manuscript itself). No file was unreadable.

## Claim under review

**The claim (what would be integrated).** A 24-line paragraph, `\paragraph{Analytic structure of the pair-sum correction (conditional; not closure).}`, recording: (i) exact endpoint evaluations `S(0,x)=e^{-x}\cosh x` and `S(1,x)=e^{-x}\sinh x`, with the display `S(0,x)=\tfrac12+\tfrac12 e^{-2x}`, `S(1,x)=\tfrac12-\tfrac12 e^{-2x}`; (ii) for interior `a`, a numerically resolved rate `e^{-2x}` whose measured coefficient is *not* `\tfrac12\cos(\pi a)`; (iii) the leading half agreeing with the continuum density `\int_0^\infty e^{-x}I_\nu(x)\,d\nu` without an algebraic tail, whereas the integer-order one-sided lattice carries the tail `e^{-x}I_0(x)\sim(2\pi x)^{-1/2}` from `\nu=0`; (iv) a two-sided folding route unavailable because the reflected orders bring in `K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}`, which grows; (v) a scoped closer disclaiming any clause of the Problem B missing step.

**The original target.** Edge `B.nonblock-h2-pair-sum-analytic-proof`, chain 3, rank 10: an analytic proof of the pair-sum lemma `S(a,x)=\tfrac12+O(e^{-2x})` uniformly for `a\in(0,1)`, `x\to\infty`.

**Current status, quoted verbatim from the problem-ledger appendix** (`chapters/appH-microscopic-proofs.tex` L2202–2205, `\label{sec:status-B}`):

> `Status: OPEN. Priority: CRITICAL PATH. Completion:`
> `PROGRAMME CONDITIONAL. The first-law identity is established, but`
> `the stationarity condition for the tensor block is not derived.`

**Missing step** (appH L2225–2234):

> "Derive from the microscopic dynamics the entanglement-stationarity condition \(\delta S_D=0\) for the allowed fixed-volume variations, and establish the area contribution and its relation to the \emph{emergent} metric without presupposing that metric or the fluctuation split of Chapter~5. For variations of the auxiliary scaffold, the replica insertion computes a response to \(g^{(0)}_{\mu\nu}\); relating it to the emergent metric still requires a specified map between them. Problem~B therefore remains open, although the fixed-algebra first-law identity is established."

**Chapter 17** (`chapters/ch17-agenda.tex` L121–137) — `\emph{CRITICAL PATH; OPEN.}` … "Closure requires fixed-volume variations of the tensor (non-conformal) block from the microscopic action, a specified map \(g^{(0)}\mapsto g\), and no use of an already-existing metric. A conformal-only derivation is a sub-case and leaves B OPEN." Order of work L650–669 places B fifth (D1, C, F, N, B, G); L671–676: "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."

Status: OPEN. Priority: CRITICAL PATH.

## Checks performed

Everything below was run or read by me directly. "Directly verified" means I executed or read the evidence myself; nothing is taken from the researcher's characterisation.

**A. Payload integrity (duty 1) — confirmed.**
- `review-r1.md` L143–166 extracted: 1,688 B, 24 lines, sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`, CR count 0, no trailing LF.
- `proposal-r2.md` L372–395 (inside the ```latex fence at L371, closing fence at L396): **byte-equal** to the above, sha1 identical. The researcher integrated my corrected snippet without drift.
- Machine audit of the payload: `\label` 0, `\ref` 0, `\eqref` 0, `\cite` 0, `\begin{equation}` 1 / `\end{equation}` 1, `\[ \]` 0, balanced inline `\( \)` pairs 20, brace balance 0, no process language. `Problem~B` is plain text, matching the house style of the item-244 payload immediately above (appH L2592).
- The `(conditional; not closure)` title parenthetical is **house convention**, not duplication: I counted ~80 appH paragraph titles carrying it, including the anchor itself at L2595 and the item-244 payload at L2528. My round-1 F5 second clause was over-strict; see Finding N2.
- The closer is non-duplicative and scoped, satisfying F5's first clause.

**B. Reproduction pack (duty 6) — all six byte-identical.** Re-run under `python -I -X utf8`, foreground, hard-capped, into my own scratch directory `proposals/245-b-pair-sum-analytic-proof/_gk245/`:

| script | rc | stderr | wall | `diff` vs recorded output |
|---|---|---|---|---|
| `explore245_f.py` | 0 | 0 B | 3 s | empty |
| `check245_margin.py` | 0 | 0 B | 0 s | empty |
| `explore245_d.py` | 0 | 0 B | 1 s | empty |
| `explore245_b.py` | 0 | 0 B | 0 s | empty |
| `explore245_e.py` | 0 | 0 B | 0 s | empty |
| `explore245_a.py` | 0 | 0 B | 23 s | empty |

No DEAD control: every script printed its invariants. `explore245_a_output.txt` and `explore245_a_r2_output.txt` are byte-identical (sha1 `5f40c75e…` both).

**C. Independent re-derivation and off-default numerics (duty 2).** I wrote my own checks at parameter values appearing **nowhere** in the pack, at dps 50/60:

- **Endpoint identities and multiplicity.** At my own `x = 1.7, 4.4, 7.9, 13.0`: `S(0,x)−(1/2+e^{-2x}/2)` = 0.0, 0.0, 0.0, 7.779e-62; `S(1,x)−(1/2−e^{-2x}/2)` = 1.556e-61, 3.889e-62, 0.0, −3.889e-62. At `x=7`: `S(1,7) − 2·(one progression)` = −2.334e-61 (zero at floor) while `S(1,7) − 1·(one progression)` = 0.25 (nonzero). **Multiplicity two confirmed, multiplicity one refuted.** The multiplicity-one value is `1/4 − e^{-2x}/4` = 0.2499997921178202, *not* `1/2 − e^{-2x}/4` = 0.4999997921178202 — see Finding N1(c).
- **Derivation of the endpoints from the generating function**, done by hand and then checked: at `\theta=0`, `e^{x}=\sum_{n\in\mathbb Z}I_n(x)`; at `\theta=\pi`, `e^{-x}=\sum_n(-1)^nI_n(x)`. With `I_{-n}=I_n` for integer `n` (the limit of DLMF 10.27.2 as `\sin\nu\pi\to0`), the even part gives `\cosh x=\sum_{m\in\mathbb Z}I_{2m}` and the odd part gives `\sinh x=2\sum_{m\ge0}I_{2m+1}`. Hence `S(0,x)=e^{-x}[I_0+2\sum_{m\ge1}I_{2m}]=e^{-x}\cosh x` ("the positive ones doubled") and `S(1,x)=2e^{-x}\sum_{j\ge0}I_{1+2j}=e^{-x}\sinh x` ("the odd orders, each twice", the second progression `(2-a)+2j` coinciding with the first at `a=1`). Both display values follow. **Derived, not merely numerical.**
- **Reflection formula.** Independently fetched `https://dlmf.nist.gov/10.27`: §10.27 "Connection Formulas"; **10.27.2** is `I_{-\nu}(z)=I_\nu(z)+(2/\pi)\sin(\nu\pi)K_\nu(z)`; **10.27.5** is the integer-order `K_n` derivative limit. The researcher is right and `review-r1.md` L36 and L82 mis-cite it — Finding N1(a). Residual **0.0** at my own `(ν,x)` = (0.61, 4.7), (1.37, 9.1), (0.09, 0.9), (2.13, 33.0), (0.83, 2.2), none of them among the pack's six.
- **Corrected Neumann-type representation** `I_\nu = A − (\sin\nu\pi/\pi)B`, `B=\int_0^\infty e^{-x\cosh t-\nu t}dt`. Residual at the dps floor at my own `(0.44, 3.7, T=7)`, `(1.13, 12.0, T=4)`, `(0.17, 1.3, T=11)`, `(2.5, 25.0, T=3)`. The **residual 0.0 at dps=40 is real**, not a formatting artifact: at dps=50/60 the residual is exactly 0.0 while the round-1 `K_\nu`-form residual is **nonzero in all four** (−8.63e-4, 7.37e-8, −4.82e-3, −4.74e-13), independently confirming F6. Truncation audit sound: `B(T)−B(2T)` = 0.0 in all four; tail bound `e^{-x\cosh T-\nu T}/\nu` = 8.59e-883, 4.64e-145, 1.0e-16902, 1.09e-113, all far below the dps floor.
- **Two structural cross-checks I added** (not in the pack): (i) integer-order reduction `A − I_n` = 0.0 at `n=0,3,−2`, i.e. the classical Neumann representation is recovered when `\sin(n\pi)=0` kills `B`; (ii) `\nu\to-\nu` consistency `[A+(\sin\nu\pi/\pi)B_+] − [I_\nu+(2/\pi)\sin(\nu\pi)K_\nu]` = 0.0 at (0.44, 3.7) and (1.13, 12.0). This is exactly the consistency I derived by hand from DLMF 10.27.2, and it confirms the corrected representation is a genuine identity compatible with the reflection formula rather than a fit.
- **Folding identity — algebraically derived, not just observed.** `T(J)=P(J)+Q(J)−(2/\pi)\sin(a\pi)K(J)` and `S_J=P(J)+Q(J)+\mathrm{tail}` with `\mathrm{tail}=e^{-x}I_{2(J+1)-a}(x)`, hence `T+\mathrm{corr}−S_J+\mathrm{tail}\equiv0` for every finite `J`, and `resid2 ≡ resid1` identically (the differing printed values at J=2 and J=4 in S2c are dps-floor rounding of the same algebraic zero). Sign check `sin((2m-a)\pi) = -sin(a\pi)` verified. Truncation matched at the same `J` in `T(J)` and `K(J)` as the script's own docstring states. Residuals at my own `(a,x,J)` = (0.37, 5, 3): −4.369e-20; (0.61, 11, 5): −1.251e-24; (0.13, 3, 6): −6.971e-12; (0.88, 6.5, 2): −6.956e-22. The worst case is explained by my own diagnostic: at (0.13, 3, 6) the reflected terms reach `|e^{-x}I_{a-2m}| = 1211.44`, so 7e-12 absolute is ~6e-15 relative. This validates the researcher's "absolute residual scales with term magnitude" characterisation in S2d, which prints a *relative* residual (7.7065e-59) for exactly this reason.
- **Divergence mechanism cross-checked against an independent asymptotic.** Comparing the observed reflected terms with the large-order behaviour `K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}` at my own `(a,x,m)` = (0.37, 5, 40), (0.61, 11, 30), (0.1, 8, 256), (0.9, 2, 20): observed/leading ratios 0.588, 0.380, 0.617, 0.620 — consistent with a leading-order asymptotic at `\nu\gg x`. Terms **grow** with `m` at fixed `x`, so the divergence is rigorous within the stated class, not a numerical artifact. The partial-sum exhibit in S2e (`|T(J)|` = 0.464, 0.499, 0.497, 7.28e+9, 1.14e+44, 5.36e+131, 5.11e+345, 7.44e+850 at J=2…256) is a fresh, monotone blow-up.
- **Integer-order one-sided lattice tail — independently derived and checked.** `\sum_{n\ge0}e^{-x}I_n(x) = \tfrac12+\tfrac12 e^{-x}I_0(x)` exactly (from `\sum_{n\in\mathbb Z}I_n=e^x` and `I_{-n}=I_n`). Verified at my own `x=2,5,9`: lattice − 1/2 equals `e^{-x}I_0/2` to the dps floor (residuals −1.15e-41, 0.0, −5.74e-41), and `e^{-x}I_0 / (2\pi x)^{-1/2}` = 1.094, 1.029, 1.015 → 1. The payload's claim that the integer-order lattice carries an algebraic tail "from the order `\nu=0`", with size `e^{-x}I_0(x)\sim(2\pi x)^{-1/2}`, is **exact**, and correctly contrasted with the continuum density, which has no algebraic tail.
- **`C(a,x)` refutation reproduced independently.** At my own `x=5,9,16,20`: `C(0.5,x)` = −0.0852889, −0.0647793, −0.0491225, −0.0440653 — all nonzero and bounded away from zero, while `\cos(\pi/2)=0`. `C/\cos(\pi a)` non-constant (`a=0.07`: 0.463896→0.481589 over `x=5→20`; `a=0.25`: 0.370894→0.433736). My `x=5` and `x=16` columns match the pack's S4 grid digit-for-digit. **This is the convention-independent refutation and it is load-bearing.**
- **Local rate.** At my own `a=0.13, 0.61, 0.88` (secant-from-origin, `x=4..20`): 2.23384→2.0424, 2.35843→2.08005, 2.18708→2.03788 — converging to 2 from above with a `1/x`-type correction, consistent with "rate → 2".
- **Right margin (duty 7 of the review method), static assessment only.** `check245_margin.py` output reproduced byte-identically: 20 inline chunks, longest 55 source chars; longest space-free run 59 against a budget of 65. I added precedent evidence the pack does not have: appH already carries inline `\( \)` chunks up to **176, 172, 171, 171, 163, 158** characters in running text (L2852, L4765, L6034, L4566, L6313, L2701) and the book compiles with zero Overfull \hbox. The payload's longest chunk is therefore a third of existing precedent. **Risk to F9 is low.** The one construct with no precedent in `chapters/` is the inline `\sum_{n\in\mathbb{Z}}` in the generating function; `\sum_{...}` appears 146 times in appH, so the construct is routine, and the chunk is short.

**D. Earlier findings F1–F9 (duty 3).** All nine re-verified against the working tree and the pack. F1a/b/c, F2, F3, F4, F5, F6, F7, F8 are closed by the round-2 deliverable; **F9 (the 2pt Overfull compile scan) is the integrator's obligation and remains open by assignment**, not by defect — `proposal-r2.md` L368–369 records that an out-of-repo probe build was denied by the permission system and was not bypassed, which is the correct handling. No required revision was left unfixed.

**E. Self-discovered discrepancies (duty 5).** All three adjudicated; all three are **genuine errors in `review-r1.md`**, mine. See Findings N1.

**F. Literature.** DLMF 10.27 fetched and read directly (above). No other citation is used. Nothing is marked "not independently verified" except as stated in Finding M4, where the item-244 record's *provenance* is genuinely unavailable — that is an absence in the source record, not an unchecked citation.

## Findings

### N1 — `review-r1.md` contains three genuine errors. Owned plainly (CLAUDE rule 6 applies to the review too).

None of the three reached the manuscript. The payload has zero citations, the display equation it carries is correct, and the multiplicity claim it makes is correct. None is load-bearing. **MILESTONE trigger 3 does not fire**: no merged paragraph and no manuscript-bound accepted claim is wrong; these are defects in a gatekeeper review's prose and pointers. I record them so the record is honest and so the researcher is not left chasing them.

**(a) DLMF section number mis-cited — blocking for the record, not for the manuscript.**
- Location: `review-r1.md` L36 and L82.
- Finding: both cite **DLMF 10.27.5** for the reflection formula `I_{-\nu}(z)=I_\nu(z)+(2/\pi)\sin(\nu\pi)K_\nu(z)`. I fetched `dlmf.nist.gov/10.27` directly: §10.27 is "Connection Formulas", **10.27.2** is that reflection formula, and **10.27.5** is the integer-order limit `K_n(z)=(-1)^{n-1}\cdot\tfrac12(\partial I_\nu/\partial\nu|_{\nu=n}+\partial I_\nu/\partial\nu|_{\nu=-n})`. The researcher's correction at `proposal-r2.md` L141 is right.
- **Corrected text** (L36): "…`I_{-\nu}(z)=I_\nu(z)+(2/\pi)\sin(\nu\pi)K_\nu(z)` (**DLMF 10.27.2**) verified exact — residual `0.0` or at the dps floor — at off-default `(ν,x)` = (0.37, 3.3), (1.9, 21.7), (0.05, 0.4), (2.71, 60)." Same substitution at L82.
- Required action: none on the package. I will carry the correction forward.

**(b) Script line pointer mis-cited in F3's required action.**
- Location: `review-r1.md` L68.
- Finding: F3 directed "(`explore245_a.py` L11 has the same terseness; correct it there too for consistency.)" Round-1 `explore245_a.py` L11 was `mp.mp.dps = 60`; round 2 inserted a 10-line header, so round-2 L21 = round-1 L11. The terse `a=1` comment is at **`explore245_e.py` L11**. The researcher's diagnosis at `proposal-r2.md` L284–289 is right, and the round-2 expansion of `explore245_e.py` L11–17 is the correct place for the fix.
- **Corrected text** (L68): "…(`explore245_e.py` L11 has the same terseness; correct it there too for consistency.)"
- Required action: none on the package.

**(c) Arithmetic slip in F3.**
- Location: `review-r1.md` L66.
- Finding: F3 wrote that a multiplicity-one reading gives `e^{-x}\sum_{m\ge0}I_{2m+1}=e^{-x}\sinh(x)/2=1/2-e^{-2x}/4`. The first equality is right; the second is wrong. `e^{-x}\sinh x/2 = (1-e^{-2x})/4 = \mathbf{1/4-e^{-2x}/4}`. I re-derived and measured it: at `x=7` the multiplicity-one value is 0.2499997921178202 = `1/4−e^{-2x}/4` exactly, whereas `1/2−e^{-2x}/4` = 0.4999997921178202. The researcher's self-report is right.
- **Corrected text** (L66): "…Read literally with multiplicity one, the prose gives `e^{-x}\sum_{m\ge0}I_{2m+1}=e^{-x}\sinh(x)/2=1/4-e^{-2x}/4`, which **contradicts the displayed equation two lines below**."
- The *finding's substance is unaffected*: the contradiction with the display is exactly as stated, and the multiplicity is two.

**Also withdrawn, for the same reason (my error, not the researcher's):** F7's characterisation of the item-244 mismatch as "the `1/x` drift" and the `review-r1.md` L48 hedge "explained by the `1/x` drift" were inferences I had not computed. The S4 grid, which I reproduced independently, shows the record's ratios are consistent with the `C/\cos(\pi a)` convention near `x=5`. My prescribed F8 softening was therefore wrong in substance. See M4 for what replaces it.

**Also withdrawn (over-strict):** F5's second clause, that the `\paragraph{…(conditional; not closure).}` title "duplicates the title parenthetical of the anchor paragraph immediately after it". I counted ~80 appH paragraph titles carrying that parenthetical, including L2595 and L2528. It is house convention. The researcher correctly kept it.

### M1 — minor, REQUIRED. The divergence sentence omits its hypothesis class. *(manuscript payload)*

- Location: `proposal-r2.md` L389–392 (= payload lines 18–21).
- Finding: the payload states "…so the signed two-sided Bessel sum diverges and the one-sided structure is essential." Unqualified, this is false at the two points the *same paragraph* proves: at `a=0` the reflected orders `0+2j`, `j\to-\infty` are the even integers, `I_{-2m}=I_{2m}`, and the two-sided sum converges to `e^{-x}\cosh x = S(0,x)`; at `a=1` they are the odd integers and it converges to `e^{-x}\sinh x = S(1,x)`. The divergence is strictly a **non-integer-shift** phenomenon: `K_\nu` enters with coefficient `(2/\pi)\sin(\nu\pi)`, which vanishes at integer `\nu`. I confirmed the mechanism numerically at my own parameters and against `K_\nu\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}`.
- Reason it is required, not merely recommended: (i) the binding scope directive for this review names the hypothesis class explicitly — "two-sided order lattice, non-integer shift; does NOT obstruct the one-sided sum or integer shifts" — and must travel with the statement; (ii) I verified by scanning all of `chapters/appH-microscopic-proofs.tex` that **this is the first and only manuscript statement of the obstruction** — there is no surrounding text to supply the qualifier; (iii) CLAUDE.md requires "the smallest text that accurately records the result", and an unqualified divergence claim contradicts the paragraph's own endpoint results; (iv) the fix is one insertion of 21 characters with no new physics — the vanishing of `\sin(\nu\pi)` at integer `\nu` is DLMF 10.27.2, already carried by the package.
- Required action: apply the corrected snippet below. Re-run `check245_margin.py` on the new block and re-pin sha1/bytes; the right margin is unaffected (the new longest space-free run is 16 characters, and the new inline chunk is a single `a`).
- Optional enrichment, if the researcher prefers the class stated in full rather than by implication: append after "…is essential." the sentence "At \(a=0,1\) the reflection coefficient \(\sin(\nu\pi)\) vanishes and the two-sided sum converges to the endpoint value above." I do not require it.

### M2 — minor, required (proposal record). The S2a invariant range does not match the recorded output.

- Location: `proposal-r2.md` L479 (invariants table) vs `explore245_f_output.txt` L19–26.
- Finding: the table states the absolute residual range as "8.0e-66..5.2e-63". The recorded `resid1` values are 5.199e-63, 5.679e-63, 8.01e-64, −6.936e-65, −4.154e-66, 4.748e-66, 1.519e-64, 3.039e-63 — actual range **4.154e-66 … 5.679e-63**. The figure `8.0e-66` appears nowhere in the output (`8.01e-64` is the `m=3` value). The proposal's own prose at L164–165 says "8.0e-66 to 5.7e-63", so the package is also internally inconsistent. The relative bound `REL1 ≤ 5.3e-61` **is** correct (recorded max 5.268e-61).
- Required action: correct the two endpoints to `4.2e-66 … 5.7e-63` in both the table and the prose. A reproduction pack whose stated invariants do not match its own recorded output is the kind of defect that erodes the pack's value to later runs.

### M3 — minor, required (proposal record). The S2b bound quotes one row's maximum, not the overall maximum.

- Location: `proposal-r2.md` L166–167 vs `explore245_f_output.txt` L29–31.
- Finding: the prose states S2b as "(<= 1.2e-59)". The overall maximum absolute value in the recorded block is **2.13e-59** (`a=0.25`, `m=50`); the `a=0.9` row maxes at 1.22e-59 and the `a=0.5` row is exactly 0.0. The script's own printed invariant "<= 1e-58 absolute at dps=60" holds, and 2.13e-59 is consistent with argument-size precision loss in `\sin(99.5\pi)`.
- Required action: state the overall maximum (2.13e-59) or state per-row maxima explicitly. Do not leave a figure that reads as the overall bound but is not.

### M4 — minor, required (proposal + JOURNAL). A provenance inference is asserted as fact, contra the package's own hedge. `RESEARCHER-DECISION`.

- Location: `JOURNAL.md` L44–46; `proposal-r2.md` L253.
- Finding: `JOURNAL.md` L44–46 states as fact that "the item-244 r1 ratios **are** in the `C(a)/cos(pi a)` convention measured near `x=5`" and "The two packages therefore **AGREE**". `proposal-r2.md` L253 says "So the two packages AGREE once the convention and x are aligned." But `proposal-r2.md` L254–256 itself states correctly that "the record states neither its x nor its rounding" and that "inferring them would be inventing provenance". I read `proposals/244-b-empty-cell-spectral-input/review-r1.md` L35 in full to settle it: that record gives only the range `x=3..12`, and only for the `a=0.25` rate run; it names **no convention and no single `x`**. So the alignment is a well-supported *inference*, not a recorded fact. The proposal contradicts itself and the JOURNAL overstates.
- Weighing the substance, as the dispatch asked: 2 of 5 ratios match exactly (0.371, 0.184 at `x=5`), 2 more match to ≤0.3% (0.465, 0.505), the fifth (0.676) is 1.2% from the `x=5` value 0.684 and is unexplained, and the `a=0.61` offset has no stated source. That is *consistent with*, not *proof of*, a shared convention and `x`.
- **Why this is not blocking:** the manuscript payload contains **no** mention of item 244, no ratio, and no "reproduces" claim. The load-bearing refutation of the `\tfrac12\cos(\pi a)` ansatz is convention-independent — `C(1/2,x)\ne0` while `\cos(\pi/2)=0` — which I reproduced independently at four values of `x`. The integration is unaffected either way.
- **The question for the researcher** (wording on non-merged text; no status, scope, critical-path or core-assumption content): how should the reconciliation be phrased? Options, in order of my preference:
  1. *(favouring accuracy and the derivation-first directive)* Record it as an explicitly labelled inference and keep it non-load-bearing: "The item-244 r1 record states neither its convention nor its `x`. Its five ratios are consistent, at `x=5` in the `C/\cos(\pi a)` convention, with four values to within 0.24% and two to three digits; the `a=0.61` value is unexplained. This is an inference about an unrecorded provenance, not a reconciliation, and it is not load-bearing: the refutation of the `\cos(\pi a)` ansatz is convention-independent, since `C(1/2,x)` is bounded away from zero while `\cos(\pi/2)=0`." This is option 1 because it preserves the refutation while refusing to manufacture provenance, which is what rule 7 forbids.
  2. Drop the reconciliation entirely and keep only the convention-independent refutation. Smallest and safest; loses a genuine corroboration.
  3. Keep "AGREE" but mark it as a conjectured alignment. Not recommended: it reads as settled while the package's own L254–256 says it is not.
- My round-1 F8 prescribed softening is **withdrawn** (see N1); it was based on an inference I had not computed and the grid refutes it. The researcher was right not to adopt it. Required action: adopt option 1 or 2 in both `proposal-r2.md` L253 and `JOURNAL.md` L44–46, so the JOURNAL stops asserting what the proposal denies.

### M5 — minor, recommended (not required). `explore245_d.py` labels a finite-window integral as infinite.

- Location: `explore245_d.py`, the `G(x)` computation; `explore245_d_r2_output.txt`.
- Finding: `G(x)` is evaluated with `mp.quad` over the finite split `[0, 0.5, x, 2x+12]` while the printout reads `Int_0^inf`. The truncation is a posteriori negligible — `e^{-x}I_\nu(x)` decays super-exponentially in `\nu` for `\nu\gg x`, and `G(x)-1/2` is measured to fall to −1.19e-19 at `x=20` — but no tail bound is printed for `G`, unlike for `B`, where the pack does print one.
- Reason it is not required: the corresponding claim is tier-marked numerical in the proposal's classification, and the truncation is justified a posteriori by the measured decay.
- Required action (recommended, cheap): either relabel the printout with the actual window, or print a tail bound for `G` in the same style as the one printed for `B`.

### F9 — open by assignment, not by defect. The integrator's compile obligation.

The 2pt Overfull \hbox scan (`python scripts/build_check.py`) on the spliced file is the integrator's. My static assessment puts the risk low (section C above). The integrator must also run `python scripts/payload_kit.py cert` on the spliced file and compare sha1 and byte counts against the re-pinned POST values, since the M1 insertion changes the payload.

### Record-keeping observation, not a proposal defect (duty 5, second part).

The manuscript uses both names for the local-Lorentz problem: `chapters/ch17-agenda.tex` L653 says "Problem~D1" in the order of work, while `chapters/appH-microscopic-proofs.tex` L3612 says "Problems~B, C, D, F and~G remain open." and L3614 opens `\section{Problem D: local Lorentz}` with `\label{sec:status-D}`; ch17 L684 also says "Problems~D, F, G". This is a pre-existing naming drift inside the manuscript, confirmed by direct read. It is **not** a defect of this package, and this package must not touch it: status and label text is author-only. I surface it to the author as a record-keeping item.

## Scope of what is established

**Proved (established identity/derivation), within the stated hypotheses:**
- The endpoint evaluations `S(0,x)=e^{-x}\cosh x=\tfrac12+\tfrac12e^{-2x}` and `S(1,x)=e^{-x}\sinh x=\tfrac12-\tfrac12e^{-2x}`, derived from the Bessel generating function at `\theta=0,\pi` together with `I_{-n}=I_n`, with the multiplicities "the positive ones doubled" (`a=0`) and "the odd orders, each twice" (`a=1`) as stated. Verified numerically at four of my own `x` values.
- The reflection formula as **DLMF 10.27.2**, and the corrected representation `I_\nu=A-(\sin\nu\pi/\pi)B` with `B=\int_0^\infty e^{-x\cosh t-\nu t}dt`, with truncation audit. Verified at the dps floor at eight of my own `(ν,x,T)` points, plus the integer-order reduction and the `\nu\to-\nu` consistency cross-check.
- The folding identity `T(J)+\mathrm{corr}-S_J+\mathrm{tail}\equiv0` for every finite `J`, derived algebraically (not merely observed), with matched truncation at the same `J`.
- The exact identity `\sum_{n\ge0}e^{-x}I_n(x)=\tfrac12+\tfrac12e^{-x}I_0(x)` and the asymptotic `e^{-x}I_0(x)\sim(2\pi x)^{-1/2}`, hence the integer-order one-sided lattice's algebraic tail from `\nu=0`, in contrast to the continuum density `\int_0^\infty e^{-x}I_\nu(x)\,d\nu`, which carries none.
- The bounded obstruction: the **signed two-sided order-lattice sum diverges for non-integer shift `a`**, because the reflected orders bring in `K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}`, which grows with the order. Cross-checked against the large-order asymptotic at four of my own points. **Hypothesis class, stated explicitly: two-sided (bilateral) order lattice with non-integer shift. It does NOT obstruct the one-sided sum, and it does NOT obstruct integer shifts** — at `a=0,1` the two-sided sum converges to exactly the endpoint values the same paragraph proves. Any quotation of this obstruction must carry that class; the current payload does not, which is Finding M1.

**Numerically resolved, not proved (the payload's own tiering, which I confirm):**
- The interior-`a` rate `e^{-2x}`; the drift of the measured coefficient `(S-\tfrac12)e^{2x}` with `x`; the non-representation of that coefficient by `\tfrac12\cos(\pi a)` (the convention-independent part: `C(1/2,x)\ne0`); the agreement of the leading half with the continuum density; the local rate tending to 2.

**Conditional:** the paragraph as a whole is conditional in the sense that it supplies no derivation of anything the Problem B missing step requires. It is a structural description of the pair sum plus a bounded obstruction, tier-marked as such in its own title and closer.

**Open / not established:**
- An analytic proof of the pair-sum lemma `S(a,x)=\tfrac12+O(e^{-2x})` uniformly for `a\in(0,1)`. **This package discharges no clause of it.** The interior-`a` coefficient remains a numerically-resolved input.
- The entanglement-stationarity condition `\delta S_D=0` for allowed fixed-volume variations; the area contribution and its relation to the emergent metric; the specified map `g^{(0)}\mapsto g`. None is touched.

**Classification for the loop:** the package is **PROGRAMME-CONDITIONAL**, and Problem B remains **OPEN / CRITICAL PATH**. No label, status, priority or completion classification is changed or proposed. Spacetime and the metric remain emergent; the payload presupposes no metric and invokes nothing that would make either fundamental. Per ch17 L671–676, any future DERIVED status for B is additionally gated by Problem A.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; each correctly scoped, none originated by me):
1. **Analytic control of the interior-`a` coefficient.** The obstruction here is now sharp about *where* the difficulty sits: the endpoint lattices are exactly summable, the continuum density is exactly 1/2 at leading order, and the interior case differs from both by `O(e^{-2x})` with a coefficient that is neither `\tfrac12` nor `\tfrac12\cos(\pi a)` and that drifts with `x`. A derivation of that coefficient — or a proof that no closed form exists — is the direct upstream step for the pair-sum lemma. Most promising because the numerics now pin the object precisely.
2. **A convergent two-sided representation.** The divergence is entirely attributable to the `(2/\pi)\sin(\nu\pi)K_\nu` term. A summation method or regularisation under which the `K_\nu` part cancels or is absorbed would open the folding route that this package shows is unavailable naively. Scoped: it must not be allowed to smuggle in a non-emergent bilateral lattice.
3. **The `1/x`-type correction to the local rate.** The rate converges to 2 from above with a measurable `1/x` correction at three of my own `a` values. Identifying that correction analytically would constrain the interior coefficient without solving the whole lemma.
4. **Whether the drift is `x`-dependence or lattice-`a` dependence.** The measured coefficient drifts with `x`; separating the two dependences would say whether a uniform-in-`a` lemma is even the right target. Lowest priority: it risks reframing rather than deriving.

## Recommended disposition

**Revise, then integrate.** One insertion into the payload (M1); four record corrections in the proposal and JOURNAL (M2, M3, M4) and one recommended script relabel (M5). None of M2–M5 touches the manuscript, so once M1 is applied the paragraph is integrable.

**Exact insertion, for the integrator (to be re-pinned after M1):**

- Target: `chapters/appH-microscopic-proofs.tex`.
- Anchor, occurring exactly once, at line **2595**, byte offset **369975**:
  `\paragraph{Which first law is established (conditional; not closure).}`
- PRE pins (verified live this review): sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 bytes, 7,137 CRLF pairs.
- Payload as submitted: `proposal-r2.md` L372–395, 24 lines, 1,688 bytes, sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`, CR count 0, **no trailing LF**. **This sha1 and byte count will change when M1 is applied** — the integrator must take the pins from the round-3 block, not from this review.
- POST pin model: the stored block carries no terminator, so the integrator must supply the CRLF termination explicitly. Preserve exactly one blank line between the item-244 payload's last line (L2593, through its blank at L2594) and the new `\paragraph`, and exactly one blank line between the payload's last line and the anchor. Recompute POST **independently by slicing the spliced file**, not by adding payload bytes to PRE: the canonical `replace(anchor, payload+anchor)` join consumes the anchor's preceding blank line, and the byte arithmetic differs depending on where the blank-line join is pinned. Verify CRLF count increases by exactly the number of inserted lines, that the file is still UTF-8 without BOM, and that no line lost its CR.
- Then: `python scripts/build_check.py` (F9, the integrator's), and `python scripts/payload_kit.py cert` on the spliced file with sha1 and byte comparison against the recomputed POST.

**F9 is the integrator's compile obligation.** It was correctly not attempted by the researcher (the out-of-repo probe build was denied and not bypassed), and it is not a defect of this package.

**Milestone:** none. Checked against `MILESTONE.md` L8–22: trigger 1 does not fire (no clause of the Chapter 17 criterion or the ledger's missing step is derived); trigger 2 does not fire (the divergence obstruction does not rule out a class the manuscript currently keeps open — I verified no prior statement of it exists in `chapters/`); trigger 3 does not fire (the three errors are in a gatekeeper review's prose, not in a merged paragraph or a manuscript-bound accepted claim, and none is load-bearing); trigger 4 does not fire (no status, priority or classification change is proposed); trigger 5 does not fire (no structural or core change; the package keeps spacetime emergent). L24–25 classifies this item as a bounded conditional record with a sharper scope, which is exactly what it is.

## Corrected snippet

No new physics and no new assumption is introduced. The insertion "for non-integer \(a\)" is the hypothesis under which the package's own mechanism (`K_\nu` entering with coefficient `(2/\pi)\sin(\nu\pi)`, DLMF 10.27.2, already carried by the package) operates.

Replace payload lines 18–21 of `proposal-r2.md` L372–395 — currently

```latex
\(\mathrm e^{-x}I_0(x)\sim(2\pi x)^{-1/2}\), from the order \(\nu=0\). A two-sided folding
route is not available: the reflected orders \(a+2j\), \(j\to-\infty\), bring in
\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\), which grows for large order, so the signed
two-sided Bessel sum diverges and the one-sided structure is essential. An analytic proof for
```

with

```latex
\(\mathrm e^{-x}I_0(x)\sim(2\pi x)^{-1/2}\), from the order \(\nu=0\). A two-sided folding
route is not available: for non-integer \(a\) the reflected orders \(a+2j\), \(j\to-\infty\),
bring in \(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\), which grows for large order, so the
signed two-sided Bessel sum diverges and the one-sided structure is essential. An analytic proof for
```

That is the whole of the required manuscript change: a single 21-character insertion, "for non-integer \(a\) ", after "not available: ". Everything else in the paragraph is unchanged and byte-verified. The reflowed block must be re-hashed and re-passed through `check245_margin.py`; my estimate of the new longest space-free run is 16 characters against the pack's budget of 65, and the only new inline chunk is a single `a`, so the right margin is not at risk.

Optional, not required: appending "At \(a=0,1\) the reflection coefficient \(\sin(\nu\pi)\) vanishes and the two-sided sum converges to the endpoint value above." after "…is essential." would state the hypothesis class positively as well as by exclusion.

---

*Note to the orchestrator:* per `.claude/agents/gatekeeper.md` ("Return the full review as your final message; the orchestrator saves it as `review-rK.md`") and the harness rule against writing report files, I have not created `review-r2.md`. The text above is the review in full and should be saved verbatim as `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\review-r2.md`. My independent re-run outputs are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof\_gk245\` (`gk_f.txt`, `gk_margin.txt`, `gk_d.txt`, `gk_b.txt`, `gk_e.txt`, `gk_a.txt`, with matching `_err.txt` files, all zero-length); no file outside the proposal folder was written, and `chapters/` and `bib/` were not touched.
