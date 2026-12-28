> **VOID IN PART - orchestrator banner added 2026-12-28, not part of the verbatim review.**
> Round-1 **Finding 1** (the blocking claim that `⟨V⟩_G = 0`, so the subtraction removes nothing,
> so the vertex self-contraction class survives) and the **corrected snippets for L06-L08, L15 and
> L16** are RETRACTED. The round-2 gatekeeper retracted them in `review-r2.md`, Finding 1
> (RETRACTED): the formula is linear in the covariance while `⟨V⟩_G` is the expectation of a
> quartic monomial and must be quadratic in propagators. The r1 measurement labelled "the extra
> class that does not cancel" *was* `⟨V⟩_G⟨O⟩_G`, the very product the subtraction removes.
> Nothing from r1 was merged. **No later round may cite, re-derive from, or re-integrate
> Finding 1 or those snippets.** Findings 2, 3, 4, 5, 6, 7 and 8 stand and were all fixed in r2.
> The body below is the verbatim round-1 review, preserved unedited for the record.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/2

## Verdict

The central reduction is real and I re-derived it independently: the *connected* first-order four-point response of the commutator-squared vertex in the single-component channel is exactly a sum of two-propagator products with the `v` loop closed at the vertex. But the payload as written defines `D` as `⟨VO⟩_G−⟨V⟩_G⟨O⟩_G`, calls that "the connected first-order response", and asserts that the vertex-self-contraction class "contributes ⟨V⟩_G⟨O⟩_G, which cancels" — all three are wrong together: `⟨V⟩_G = 0` by the payload's own component diagonality, so that subtraction removes nothing, the self-contraction class is a genuine disconnected term that survives, and the display therefore does not equal the object it is defined to be. Two further statements ("three complementary pairings"; "every surviving term") are false as written. None of this needs new physics; all of it must be fixed before integration.

## Source reading

**Digest + targeted reads.** No full scan performed, and I do not claim one.

- `scratch/digest.md` was reported compact/CURRENT, but per the standing note `--check` is vacuous on this tree. I re-hashed the target myself: `chapters/appH-microscopic-proofs.tex` = `de01b9aa30a04c9910d97ea5278af3b7749d3a50` / 1784406 B / 10681 CRLF lines — matches the PRE pin exactly, and `reports/ledger.md` L9831 confirms item 225's POST is that same hash, so the working tree is the pin.
- Read in full: `chapters/appH-microscopic-proofs.tex` L1-40 (Problem A ledger entry), L3140-3444 (items 219, 220, 221, 223, 224, 225 and the Missing-step paragraph); `chapters/ch17-agenda.tex` L700-754 (`sec:ch17-done`); `reports/ledger.md` L9740-9837 and all "Open avenues" lines; `MILESTONE.md`; the whole proposal, `payload_src_r1.tex`, `verify_315.py`, `make_payload_r1.py`, and the relevant parts of `scripts/payload_kit.py`.
- Not read: the rest of `chapters/`. The payload changes no definition, assumption, scope statement or status passage of existing text and adds no label, so trigger 3(c) does not fire; I verified that claim mechanically rather than by full scan.

## Claim under review

**Claim (C1-C10, headline).** At the constant block, with two real scalar components `u,v` outside the connection sector, component-diagonal Gaussian covariance, and `V = A Σ_x W(x)²`, `W(x) = Σ_{y,z} B_x(y,z) u(y) v(z)`: (i) for `O = u(f_1)u(f_2)u(f_3)u(f_4)`, `D = 2A Σ_x Σ_{\{i,j\}|\{k,l\}} (C_uf_i)ᵀ K_x (C_uf_j) C_u(f_k,f_l)` with `K_x = B_x C_v B_xᵀ`; (ii) for the mixed channel `O = u(f_1)u(f_2)v(g_1)v(g_2)`, `D` equals the four displayed terms; hence (iii) the first-order correction to the four-point function of `u` alone carries no irreducible four-leg term, and `V`'s genuine four-leg content sits in the mixed sector.

**Original target.** Problem A, `sec:status-A`. Verbatim from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L15-17:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL.

`sec:ch17-done`, Problem A item 1: "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it."

`Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`

The proposal attacks item 225's ranked avenue (1), "tree four-leg reflected form at g^2 on the strict time-zero class" (`reports/ledger.md` L9837).

## Checks performed

Everything below I ran myself; nothing is taken from the pack's own report.

**Pins, tooling, splice.** `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired)`. `verify_315.py` → `ALL PASS (22/22)`; `verify_315.py --offdef` → `ALL PASS (22/22)` (F2 worst rel err 1.723e-15 / 1.933e-15; B2 fitted coefficient 2.00000000000000 / 2.00000000000002). `make_payload_r1.py` → `GENERATOR OK`: PRE `de01b9aa…`/1784406 B, INS `13de99cd…`/3472 B/CRLF=31, POST `f098374f…`/1787878 B, anchor PRE L3405 → POST L3436, payload POST L3405-3435, all guards True, 14 CTRL-FIRED lines, 17 status lines byte-identical, refs `['ass:dictionary']`, cites `[]`.

I then re-implemented the CRLF normalisation and splice independently rather than through `payload_kit`: `(src.replace(b'\r\n',b'\n').rstrip(b'\n')+b'\n\n').replace(b'\n',b'\r\n')` reproduces INS `13de99cd…`/3472/CRLF=31 and POST `f098374f…`/1787878 exactly. Slice identity, byte accounting, the 17 Status/Priority/Completion lines byte-identical PRE→POST, 0 new labels, 0 `\cite`, CRLF clean, payload not already present in PRE — all confirmed.

**Out-of-repo compile certificate.** I built my own tree at `%TEMP%\namcg315-gk-cert` (71 files, `appH` replaced by my independently spliced bytes, sha1 `f098374f…`). `pdflatex; bibtex; pdflatex; pdflatex` all rc=0. **0 undefined references, 0 undefined citations, 0 multiply defined, 0 bibtex warnings, Overfull \hbox: 0 total, 0 above 2pt, max 0.000pt** (192 Underfull, harmless). `Output written on namcg-book7.pdf (704 pages, 4903106 bytes)` — identical to the recorded certificate. `pdftotext` probes for the paragraph's key sentences all hit. I removed both scratch trees afterwards and re-hashed `chapters/appH-microscopic-proofs.tex`: still `de01b9aa…`/1784406 B, so I wrote nothing to the manuscript.

**Independent re-derivation of the Wick reduction (the load-bearing check).** I wrote a from-scratch engine: tagged slots, explicit perfect-matchings enumeration over all 105 pairings of the eight fields, a per-slot four-way classification (vertex-u, vertex-v, external-u, external-v), propagators built from the concrete site indices, and `C_uv = 0` enforced. Two systems, `nu=nv=3`, two and three `x` values, random well-conditioned `C_u, C_v` and non-symmetric `B_x`. Results:

- **u channel.** Decomposing the nonzero classes: the class in which both vertex `u` legs reach external legs and the `v` legs close (1944 matching-instances) gives `D_A`, and `2A·S6 = −6.001212749398e+03` against `D_A = −6.001212749398e+03`, rel err **4.5e-16**. So the payload's display is exactly right — as the *connected* part.
- **The extra class.** The class in which the two `u` legs of the vertex contract with each other and the two `v` legs with each other (486 matching-instances) gives `D_B = −7.819316639970e+02`, and `A·(Σ_x tr(C_u K_x))·⟨O⟩_G = −7.819316639970e+02`, rel err **0.0**. It is **11.5% of `⟨VO⟩_G`** and it does **not** cancel: `⟨V⟩_G = A Σ_x Σ_{y,z} B_x(y,z) C_uv(y,z) = 0`.
- **Three pairings vs six.** `2A·S3` (one attachment per partition) is off by 50% here and by 0.93-1.58 relative in the earlier `nu=5, nv=4, nx=3` run (seed 777, four independent leg sets); `S6 ≠ 2·S3` in general (I measured `S6/S3 = −0.536`), because the `K_x` insertion and the `C_u` pair swap roles between the two attachments of a partition. The sum must run over the **six** two-subsets.
- **Mixed channel.** With the connectedness test corrected, the connected class is `−7.221786736715e+03` and the payload's four-term display is `−7.221786736715e+03`, rel err **1.8e-14**. The display is correct as the connected part.
- **Teeth.** Fitting the coefficient independently returns 2.0 to 14 digits and coefficients 1 or 3 fail by 50% in both channels. Turning `C_uv` on breaks the identity (rel err 4.0e-3, above noise) — C3 is a genuine witness. Scaling `C_v → 1e-6` drives the `V`-only response to 2.3e-02 while a planted `u⁴` contact term stays at 4.7e+04 (ratio 2.0e6), confirming the reduction is driven by `v`-loop closure and that a true four-leg contact term would survive the `C_v → 0` limit. The commutator-squared vertex carries exactly two `u` and two `v` legs, so it has none.
- **Hand derivation.** 12 connected Wick classes = 6 choices of the attached pair × 2 orderings; `K_x` is symmetric (`K_xᵀ = B_x C_vᵀ B_xᵀ = K_x`), which is why the two orderings of the two `W²` factors give the factor 2. This matches the engine.

**Notation and collision scan.** `B_x`, `K_x`, `P_x`, `W(x)`: zero uses anywhere in `chapters/**/*.tex` (Decision 4 accurate). `C_u`, `C_v` are the manuscript's own notation from item 220 (consistent). `A`: no use as a symbol in appH L3151-3440. `D`: **heavily used** — see Finding 4.

**Not done, stated plainly.** `scripts/citecheck.py` was not run: no `.bib` file is touched and the payload contains no `\cite` (the generator asserts `cites: []`). `scripts/build_check.py` was not run because it writes to the repository; I used my own out-of-repo certificate instead, whose numbers I report above. No literature was consulted — the payload cites nothing. I have no Write tool, so I could **not** keep `proposals/315-a-tree-four-leg-reflected-form/review-journal-r1.md`.

## Findings

**1. Severity: blocking. Location: `payload_src_r1.tex` L06, L08, L15, L16 (and the parallel caveat for L17-26).**
*Finding.* The payload defines `D := ⟨V O⟩_G − ⟨V⟩_G⟨O⟩_G` (L08) and calls it "the connected first-order response" (L06), then says at L15 that "the contraction class in which the two `u` legs of the vertex contract with each other is the class contributing `⟨V⟩_G⟨O⟩_G`, which cancels".
*Reason.* By the payload's own C1 (component diagonality, which I verified follows from the explicit form of `S_2` at appH L3157), `⟨V⟩_G = 0`, so the subtracted product is identically zero and cancels nothing. The self-contraction class is instead a genuine disconnected contribution `A(Σ_x tr C_u K_x)⟨O⟩_G`, which I measured at exactly that value (rel err 0.0) and at 11.5% of `⟨VO⟩_G`. The display at L12 equals only the connected part (rel err 4.5e-16 against it, 18% against `⟨VO⟩_G`). Consequently L16's "every surviving term is a product of exactly two propagators of `u` with a `v` loop closed at the vertex" is also false: the disconnected term contains no `u` propagator at all. The mixed-channel display has the same status — verified correct as the *connected* part (1.8e-14), with the analogous self-contraction class present.
*Required action.* Define `D` as the connected response and record, in one clause, why the naive subtraction is insufficient. The headline conclusion survives: the disconnected term is a constant times the free four-point form, i.e. a first-order renormalisation of the Gaussian four-point coupling, not an irreducible four-leg structure — but that must be said rather than asserted away.

**2. Severity: major. Location: `payload_src_r1.tex` L14.**
*Finding.* "the inner sum over the three complementary pairings of the four legs".
*Reason.* The sum runs over the six choices of the pair attached to `K_x`. `2A·S3` fails by 50% in my clean run and by 0.93-1.58 relative across four leg sets in the larger run; `S6 ≠ 2 S3` because the two attachments of a partition are not equal (the `K_x` insertion and the `C_u` pair interchange).
*Required action.* One-clause correction; see the snippet.

**3. Severity: major. Location: `proposal-r1.md` L42 and L323-325 (record, not payload).**
*Finding.* The redirect names "the connection exchange" as "avenue (3) of item 225".
*Reason.* `reports/ledger.md` L9837 avenue (3) is "connection-fluctuation quartic term (delta(-Box) != 0)" — the one-loop quartic term with the covariant d'Alembertian variation switched on, a different object at a different order. The connection exchange (the cubic scalar-connection coupling) is what items 220 and 221 name as *not treated* (appH L3248, L3289); it is not on item 225's ranked list at all. The payload is unaffected, but if this pointer reaches the ledger it misdirects the next dispatch. The sentence "which this package locates but does not compute" is also inaccurate: the package computes neither.
*Required action.* Correct the pointer in the ledger wording; do not carry "(avenue (3) of item 225)" forward.

**4. Severity: minor. Location: `payload_src_r1.tex` L08, symbol `D`.**
*Finding.* `D` is already used three ways in the same section: as the resummed propagator denominator, defined at appH L3219 (`D=θ_1²P²+θ_2²|q|²+μ²−2εφ(P²+|q|²)`) and used at L3234, L3238, L3242; as `D_N` at L3264, L3273-3274; and as the spacetime dimension at L3294, L3309, L3314, L3356. The payload opens by saying it keeps "the setting of the paragraph on the rotation positivity of the one-loop two-point function" — the very paragraph that defines the first `D`.
*Reason.* The payload defines `D` locally with `D:=`, so there is no ambiguity inside the paragraph, and the manuscript already tolerates two meanings. But a fourth meaning for a *response functional*, introduced one sentence after invoking that paragraph, is a real reading hazard. The generator's symbol guard checks `M_x`, `N_x` and misses this.
*Required action.* RESEARCHER-DECISION (see below).

**5. Severity: minor. Location: `payload_src_r1.tex` L04.**
*Finding.* "`A` the coupling, so that `V=AΣ_xW(x)²` (exact)".
*Reason.* `A` is nowhere related to `g_YM²` or to the Hilbert-Schmidt normalisation of `‖[u,v]‖²`. With the manuscript's Moyal phase `[e_p,e_k] = −2i sin((p∧k)/2) e_{p+k}` the kernel `B_x` is imaginary, so `A` is not simply `1/(2g_YM²) > 0`. The identities are unaffected (`A` is a constant that factors out), but "(exact)" invites the naive reading.
*Required action.* One clause fixing the normalisation convention, or drop "(exact)" from that sentence.

**6. Severity: minor. Location: `proposal-r1.md` L41-43 vs L320-322.**
*Finding.* The "Redirection" paragraph names the next objects as the mixed-channel sign and the connection exchange, while "Remaining open step" item 2 also names the `u`-channel sign bound. Internal inconsistency in the framing; the payload makes neither claim.
*Required action.* Align the two when the ledger entry is written.

**7. Severity: minor. Location: `proposal-r1.md` Decision 4.**
*Finding.* "`M_x` and `N_x` … are already taken at appH L1990-1995 and L2659-2661". `N_x` is taken there; at L2659-2661 the symbol is `\mathcal M_x`, not `M_x`. Immaterial — the payload uses neither.

**8. Severity: minor. Location: `verify_315.py`, `_k2`.**
*Finding.* Dead code: `return np.einsum(...) if False else B[x] @ G.C[G.nu:, G.nu:] @ B[x].T`. Harmless but it obscures which branch is live.

## Scope of what is established

**Proved (DERIVED, within its exact hypotheses).** For the constant block, two real scalar components outside the connection sector, a component-diagonal Gaussian (`C_uv = 0`), and first order in `V = A Σ_x W(x)²` with `W` bilinear in `u,v`:

- The **connected** first-order four-point response of `V` to four `u` legs is exactly `2A Σ_x Σ_{six two-subsets} (C_uf_i)ᵀK_x(C_uf_j) C_u(f_k,f_l)`, `K_x = B_xC_vB_xᵀ`. Verified to 4.5e-16 by two independent engines and a hand class count.
- The **mixed-channel** connected response equals the four displayed terms exactly. Verified to 1.8e-14.
- Consequently: at this order the connected response in the single-component channel contains no irreducible four-leg term from `V`; its four-leg content is in the mixed sector.
- `⟨V⟩_G = 0`, and the disconnected self-contraction class contributes `A(Σ_x tr C_uK_x)⟨O⟩_G` (verified to 0.0 in the `u` channel; in the mixed channel I state only the analytic form — my engine allowed spurious external `u`-`v` pairings there, so I did **not** verify its mixed-channel closed form numerically).

**Conditional.** Applicability to the physical transverse-scalar form is PROGRAMME-CONDITIONAL on package 311 (C10), which the ledger records as `AWAITING AUTHOR`. The payload itself imports no conditionality from 311 and cites nothing — that split is correct.

**Open.** Problem A is not advanced. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` stands, unchanged; the payload changes no status line (17 byte-identical).

**Is the redirect warranted?** Partly. Avenue (1) of item 225 **survives, re-scoped** — the payload voids only the sub-attack "compute the four-leg term of `V`" in the `u` channel and relocates `V`'s four-leg content to the mixed sector. It does not eliminate the avenue: the `u`-channel sign bound, the mixed channel and the connection exchange all remain. The proposal says this honestly in "Comparison with the original target" and "Remaining open step", but its headline names only two of the three.

**Relaxations that could still favour the derivation, ranked** (this is a bounded reduction, not a closure):

1. **The connection exchange** — the cubic scalar-connection coupling, named as not treated at appH L3248 and L3289. On the proposal's own argument this is now the *only* tree-level source at order `g²` that can produce an irreducible four-leg term in the single-component channel. Most promising for the target. (Not ledger avenue (3).)
2. **The mixed-channel sign** — compare `C_u(f_1,f_2)C_v(g_1,g_2)` against the four displayed terms. This is where `V`'s genuine four-leg content lives.
3. **Restrict the four legs to the strict time-zero class of `R_a`** — both identities are stated for unrestricted legs; on that class the `u`-channel correction becomes a quartic form in reflected and unreflected two-point kernels. Needed to close avenue (1) as originally stated.
4. **Decide the `u`-channel sign** — a bound of the two-propagator sum by the Gaussian four-point form, of the type as item 220's "h2 proper".
5. **The disconnected term as a coupling renormalisation** — whether `A(Σ_x tr C_uK_x)⟨O⟩_G` is absorbed into a renormalised `C_u` affects how the reflected form is compared at this order.
6. **Higher order in `V`, higher chaoses, interacting measure** — outside this package's scope by construction.

Upstream, route (b) sub-problem 2 itself (appH L3418-3422) remains the gating problem: the identification must hold "for the general (non-quadratic) matrix model before the composite metric is defined". What transfers here is structural — which sector to test first — not the identification.

## Recommended disposition

**Revise, then integrate.** Do not integrate the payload as it stands: Finding 1 puts a false cancellation claim and a display/definition mismatch into the manuscript. Findings 2 and 5 are one-clause fixes in the same paragraph. Findings 3 and 6 are record-level and must be corrected in the ledger wording, not the payload.

**RESEARCHER-DECISION (Finding 4).** Whether to rename the response functional. Options: (a) keep `D` and add a disambiguating clause, since the paragraph defines it locally and the manuscript already uses `D` for two other things in this section; (b) rename to `R` or `\mathcal{D}` or `D^{(1)}_c` to avoid a fourth meaning next to appH L3219. Option (b) is mildly safer for a reader arriving from item 220; option (a) is the smaller diff. This changes no status, priority or completion label.

### Integrator instructions (after the revisions below are accepted)

1. Re-run `make_payload_r1.py` from the repository root and confirm the PRE pin is still `de01b9aa…`/1784406 B. If item 314's integration has moved the tree, re-anchor: the anchor is the two-line Missing-step opener at PRE L3405, and the payload splices **before** it.
2. Splice with `payload_kit.splice_before` (it asserts the anchor is preceded by a blank line and the payload ends CRLF-CRLF). Expected POST hash will change because the payload text changes; record the new INS/POST pins in the ledger.
3. Re-run the out-of-repo compile certificate and confirm 0 Overfull \hbox above 2pt and 0 undefined references before merge. The corrected L15 clause is longer than the original; check the right margin specifically.
4. Confirm the 17 Status/Priority/Completion lines are byte-identical PRE→POST and that no new label is introduced.

### Ledger wording (corrected for Finding 3)

> Item 226, package 315. Problem A, avenue (1) of item 225 (`reports/ledger.md` L9837). Established (DERIVED, constant block, two scalar components outside the connection sector, component-diagonal Gaussian, first order in V): the **connected** first-order four-point response of the commutator-squared vertex is, in the single-component channel, exactly a sum of two-propagator products with the `v` loop closed at the vertex, and its genuine four-leg content sits in the mixed channel. Because `⟨V⟩_G = 0`, the object `⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` retains the disconnected class in which all four legs of the vertex contract among themselves; it contributes `A(Σ_x tr C_u K_x)⟨O⟩_G` and is removed by passing to the connected part. No sign, no positivity, no restriction to the strict time-zero class, no connection exchange. Applicability to the physical transverse-scalar form is PROGRAMME-CONDITIONAL on package 311. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no label changed.
> Open avenues after this item (ranked): (1) tree four-leg reflected form at `g²` — the connection exchange (cubic scalar-connection coupling, appH L3248/L3289), now the only tree-level source at this order that can give an irreducible four-leg term in the single-component channel; (2) the sign of the mixed-channel form; (3) restriction of both identities to the strict time-zero class of `R_a`; (4) the `u`-channel sign bound against the Gaussian four-point form; (5) four-linear form of `Γ^(4)` with two `R_π`-reflected legs at `g⁴` (Widder per-`q`); (6) connection-fluctuation quartic term (`δ(−Box) ≠ 0`) — item 225's avenue (3), distinct from (1); (7) finite-`N` common regulator; (8) `ϱ` Hermiticity density step (no-go only).

## Corrected snippet

No new physics and no new assumption is needed for Findings 1, 2 and 5. The only judgement call is whether to record the disconnected term's closed form (verified numerically in the `u` channel) or to state only that it is removed by passing to the connected part; I give the smaller version as the recommendation.

**L06-L08** — define `D` as the connected response:

```latex
With \(C_u\) the covariance of \(u\), the \(v\) loop closed at the vertex and \(D\) the connected first-order response,
\[
K_x=B_x\,C_v\,B_x^{\mathsf T},\qquad D:=\langle V\,O\rangle_{G,\mathrm c} ,
\]
```

**L14** — six, not three:

```latex
the inner sum over the six choices of the pair \(\{i,j\}\) attached to \(K_x\), its complement being \(\{k,l\}\); this is an identity and not an approximation (exact).
```

**L15** — replace the false cancellation claim. Recommended (smaller) version:

```latex
The factor \(2\) is the two orderings of the two factors of \(W^2\). Since the covariance between \(u\) and \(v\) vanishes, \(\langle V\rangle_G=0\), so subtracting \(\langle V\rangle_G\langle O\rangle_G\) removes nothing: \(\langle V\,O\rangle_G\) contains in addition the single disconnected class in which all four legs of the vertex contract among themselves, and \(D\) is the connected part, that class removed.
```

Version recording the closed form, if the researcher prefers it (the formula is verified to machine precision in the `u` channel; in the mixed channel only the analytic form is stated here):

```latex
The factor \(2\) is the two orderings of the two factors of \(W^2\). Since the covariance between \(u\) and \(v\) vanishes, \(\langle V\rangle_G=0\), so subtracting \(\langle V\rangle_G\langle O\rangle_G\) removes nothing; \(\langle V\,O\rangle_G\) contains in addition the single disconnected class in which all four legs of the vertex contract among themselves, contributing \(A\bigl(\sum_x\operatorname{tr}C_uK_x\bigr)\langle O\rangle_G\), and \(D\) is the connected part.
```

**L16** — scope to the connected part:

```latex
Every connected surviving term is a product of exactly two propagators of \(u\) with a \(v\) loop closed at the vertex, and \(D\) is linear in \(C_v\), so the connected first-order correction to the four-point function of \(u\) alone carries no irreducible four-leg term.
```

**L04** — fix the coupling convention (Finding 5), one clause:

```latex
The Moyal product is bilinear, so \(W(x)\) is bilinear in \(u\) and \(v\); write \(W(x)=\sum_{y,z}B_x(y,z)\,u(y)v(z)\) for the vertex slice at \(x\), and let \(A\) be the constant relating \(V\) to \(\sum_xW(x)^2\), so that \(V=A\sum_xW(x)^2\).
```

If Finding 4 resolves in favour of a rename, apply it consistently at L06, L08, L12 and L21; the identities are unchanged.