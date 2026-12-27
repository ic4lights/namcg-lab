VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All four r1 findings are closed: snippets 1–6 are applied verbatim, and the researcher's snippets 7–8 are correct and needed. The F1 precision note is right. Every script and both payload hashes reproduce, and the cert passes with 0 Overfull boxes.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan, and none is due: the next 3(a) scan is at 217, and the payload changes no definition, assumption, scope or status passage.
- **Tree:** dirty only from integrations 209–214, as expected. I re-hashed appH PRE myself: `a217fd3e3768aa8c92cfea892fd32d8f7759d426` / 1716987, which matches the pin.
- **Read this round:**
  - `review-r1.md` in full;
  - `proposal-r2.md` (the response, Result, Remaining open step, gatekeeper instructions and reproduction pack);
  - my own `diff` of `payload_src_appH_r1.tex` against `payload_src_appH_r2.tex`;
  - `diff proposal-r1.md proposal-r2.md`;
  - A's ledger label at appH L13–21;
  - the 200 bytes before the anchor.
- **Carried from r1:** items 209–214 and B's paragraphs L6222–6257. The PRE hash is unchanged, so their text is unchanged.
- No files were unreadable.

## Claim under review
- **Claim.** This is the r1 claim set, with the scoping r1 required:
  - exact: `D_ε=(1+ε𝒴)∂` and the factorisation, at first order in ε;
  - at the order of `𝒴_0` only (smooth test functions): B's variable `Ã`, the flat centre, the relabelled normal, and "state + cut, no third term";
  - the 214 (iii) obstruction persists in `Ã` through `𝒴−𝒴_0` at scale |b|;
  - in `A`, the third term is a reference Jacobian, and the lattice α is tier 3;
  - the edge sector at `∂R_ε` holds under B's inputs.
- **Target.** Problem A, route (b), first sub-problem. The ledger reads, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
**1. Snippets 1–6 applied verbatim.** My own source diff shows exactly 8 changed sentences:
- snippet 1 replaces the two-sentence block in (ii);
- snippet 2+4 replaces the closer;
- snippet 3 is in (v);
- snippet 5 is in (iv);
- snippet 6 is in (iii).

Each matches the r1 text byte for byte. Nothing else in the payload changed.

**2. Snippets 7 and 8.**
- **Snippet 7** adds "for smooth λ" in (ii). It is necessary: without it, the sentence "δÃ=∂λ up to O(ε|b|³)" would directly contradict snippet 1 two sentences later.
- **Snippet 8** adds "on smooth functions" in (v). It matches the scope already stated in (i) and r1 Claim 4.
- Both read correctly in the same asymptotic sense as (i): λ is fixed, |b|→0, and the constant depends on the derivatives of λ.
- They introduce no new physics.

**3. F1 precision note.** The researcher is right that ∂λ vanishes on all of B−b only when diam B < |b|. For |b| < diam < 2|b|, it vanishes on (B−b)∖B. The point c−b is at distance |b| > ρ from c, so that set still contains a neighbourhood of c−b. Also c−2b is at distance 2|b| > ρ, so `𝒴∂λ(c−b) = s a_S λ(c)`. My r1 sentence was imprecise but its conclusion holds, and snippet 1 asserts only the weaker statement. No change is needed.

**4. Scripts.**
- `verify_301_F1.py`, default and `--offdef`: ALL PASS, byte-identical to the packaged `.out` files.
- **Teeth are adequate:**
  - the segment integral is done by quadrature, not by the fundamental theorem of calculus;
  - the R2 overlap line is checked;
  - a diameter above 2|b| makes `Y_0∂λ` nonzero;
  - a smooth large-scale λ gives the relative ratio 4.000, the expected |b|² scaling.
- **My own off-default check** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk301r2.py`):
  - new θ₀, q, a, c;
  - |b| scales ×2.0 and ×0.013;
  - ρ/|b| ∈ {0.1, 0.6, 0.99, 1.01, 1.5}.
- **Results of that check:**
  - `𝒴_0∂λ = 0` exactly for every ratio below 1, and nonzero at 1.01 (2.0e-3) and 1.5 (0.73);
  - `|𝒴∂λ|/|s a| = 1.000000` throughout, independent of scale.
- `verify_301.py`, default and `--offdef`: ALL PASS, byte-identical to the packaged outputs.

**5. Payload generator and kit.**
- `make_payload_r2.py` writes only inside the proposal folder. It asserts each of the 8 replacements exactly once, against the pinned r1 source `0c438b40…`. Its output is byte-identical to `make_payload_r2.out`, and all CTRL lines fired.
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- Pinned hashes match: `verify_301_F1.py` `14826a10…`, `make_payload_r2.py` `77f793cf…`, r2 source `08b8edcc…`.

**6. Independent splice.**
- The full anchor occurs exactly once.
- My LF→CRLF conversion of the source equals the shipped payload.
- INS `9a8d1f26fff806152f2b58a7c380aa22e94bf2c5` / 6559: ASCII, no BOM, no bare LF, no tabs, ends CRLF CRLF.
- POST `e23308cfbee821b4166329eeada55eaffda6d512` / 1723546, equal to the shipped spliced file. The blank-line join is preserved.

**7. Cert.** CERT PASS:
- pdflatex/bibtex rc all 0;
- 0 undefined or multiply defined references;
- Overfull total 0 (max 0.000pt);
- 686 pages;
- probe "is not of order" found once;
- `git diff --check` is clean, and its control fired.

**8. Headline.** In `proposal-r2.md`, "not an additional area term" now appears only as withdrawn (L9, L52, L139, L360). The adopted ledger wording leaves it out.

**9. Earlier findings re-verified.**
- **F1 closed** by snippets 1, 2+4, 7 and 8.
- **F2 closed:** the closer and (v) are now conditional on B's inputs.
- **F3 closed** by snippet 5.
- **F4 closed** by snippet 6.
- **Tiering and closer:** the tiers now read exact (i); order of `𝒴_0` (ii, iii); lattice (iv); conditional (v). The closer ends "close nothing in Problem~A". There is no label change and no process language.

## Findings
None.

Observation only, no action required: "smooth" carries its asymptotic meaning (λ fixed, |b|→0), the same convention as (i). Snippet 1's short-scale λ is consistent with it.

## Scope of what is established
**Exact:**
- `D_ε=(1+ε𝒴)∂`, at first order in ε and all orders in |b|;
- the split into the `𝒴` part and the `−Ξ_h` cut part;
- `𝒴=𝒴_0+O(|b|³)` on smooth functions;
- `β_ε` is symplectic and commutes with every `1_R(J)`.

**At the order of `𝒴_0`:**
- `Ã` is B's variable built with `Θ_X`;
- the flat centre and the relabelled normal `ñ`;
- state + cut with no third term, assuming differentiability.

**Exact obstruction:**
- for λ at scale below 2|b|, `δÃ−∂λ = ε(𝒴−𝒴_0)∂λ` is O(ε);
- 214 (iii) therefore persists in `Ã`;
- 214 is not in error.

**Tier 3 (lattice):** α ≈ 0.0073 / 0.0084 per spacing². **Conditional:** the edge sector at `∂R_ε`, under B's inputs.

**Classification:** PROGRAMME-CONDITIONAL. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

**Open avenues, ranked as in r1:**
1. `ω_ε` in `Ã` at Poisson order.
2. The size of `[𝒴−𝒴_0, 1_R(J)]` in B's proper-time scheme with |b|Λ≪1. This is now the load-bearing question for whether the third term in `Ã` is absent at area order.
3. `b_2≠0`.
4. The reference of the classical term from the matrix theory. This is gated on the author's double-counting flag.

This is not a breakthrough.

## Recommended disposition
Integrate as-is, as ordinal 215.

**Integrator instructions:**
1. Re-hash PRE `chapters/appH-microscopic-proofs.tex`: `a217fd3e3768aa8c92cfea892fd32d8f7759d426` / 1716987. If it differs, stop and re-verify the anchor.
2. Do the canonical splice: replace the unique full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` with the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\301-a-third-term-order\payload_appH_r2.crlf.tex` (INS `9a8d1f26…` / 6559) followed by the anchor.
3. Verify POST `e23308cfbee821b4166329eeada55eaffda6d512` / 1723546.
4. Run `python scripts/build_check.py`. It requires 0 Overfull boxes above 2pt and no undefined references.
5. Edit nothing else.

**Ledger wording:**
> 215 - 301-a-third-term-order. Problem A (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; unchanged). Exact D_eps=(1+eps Y)d (b_2=0); Y=Y_0+O(|b|^3) on smooth functions. At the order of Y_0 the 214 tilt is the change from omega_0 to B's variable built with Theta_X (Y_0=2s a_S b^T, commutes with 1_R); in that variable the first-order change is state + cut at that order; 214 (iii)'s exact obstruction persists there through Y-Y_0 at scale |b| (S8). In 214's variable the third term = dressed-state change minus Gram Jacobian (identity at order Y_0), area density alpha eps (trY-3 nYn), alpha~0.0073/0.0084 per spacing^2 (tier-3 lattice). Edge sector at dR_eps conditional on B's inputs. Double-counting flag not decided. PROGRAMME-CONDITIONAL; no label change.

## Corrected snippet
None needed.
