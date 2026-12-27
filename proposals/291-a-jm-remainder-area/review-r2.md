VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 makes exactly the four changes required in review r1 (M1, m1, m2, m3), copied word for word, and fixes m4 in the proposal text and ledger wording. The INS and POST bytes and the compile certificate (no line runs past the right margin) all reproduce, and no earlier finding is reopened.

## Source reading
- **Method:** digest plus targeted reads, under revision-round protocol 5.
- **appH baseline:** I re-hashed the working-tree file myself: `087d64171191576c2d64d48c9d5598f74f38a753` / 1632156 B. This matches the dispatch pin and the r1 review, so the Problem A passages read in full for r1 have not changed.
- **Also read:** `payload_src_r2.tex` L44-72 in context, `proposal-r2.md` (Result, response table, the m4 occurrences, ledger wording), and the end of `reports/ledger.md` (last entry is 204, so ordinal 205 is free).
- **No full scan:** the payload changes no definition, assumption, scope statement or status passage, and this is not a 3(a) cadence item.
- No unreadable files.

## Claim under review
- **Claim:** unchanged from r1. At first order, the weights h enter the dressed Darboux-tuple cut only by rotating the state by e^{εN_χ}, where N_χ = i ad_χ − 𝓛_s.
  - Under (H-loc), this vanishes on flat edges.
  - In one computed class it does not vanish, grows per mode like θ²Λ³, and depends on how the cut is regularised.
- **Original target:** Problem A's Missing step.
- **Status, verbatim from the appH ledger (bytes unchanged since r1):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
1. **Diff of r1 against r2 (line endings normalised).** Exactly four regions changed:
   - L50: m3.
   - L57: m2.
   - L64 inserted: m1.
   - L67-68 replaced by L68-69: M1.

   Each matches my r1 snippet text verbatim. Nothing else changed. The generator independently proves the same: reversing r2 gives r1, and its stray-edit control fired. Pinned hashes `review-r1.md` f3c646d8… and `payload_src_r1.tex` eaa6e2af… both match.

2. **Fixes re-checked in context.**
   - **M1:** the per-mode growth and the |θ0|/ℓ² bound now come after "There," (the computations of (iii)) and carry "as an estimate". "Not a boundary term" and "does not remove the weights" sit under "In these computations". Together with the following grid-cutoff and no-mode-sum caveats, nothing reads as a general claim. Resolved.
   - **m1:** the kernel about X and the differentiability of F are now named as inputs. Resolved.
   - **m2:** the reason now includes the circle's constant curvature, so the first variation of its length vanishes. This is correct. Resolved.
   - **m3:** "θ = 1" is stated. The following sentence's "there" now correctly scopes the control values 4.5e-6 to 2e-4 to θ = 1. Resolved.
   - **m4:** the proposal Result, the H4 table, the claim table and the ledger wording all say "0.85 for one ellipse" and "0.85 to 1.05 across configurations". This matches my r1 off-default runs (0.849, 1.046, 0.982, 0.998, 0.935, 1.015). The payload sentence (L66) was already scoped to one ellipse at one parameter point. Resolved.

3. **Reproduction.**
   - `python proposals/291-a-jm-remainder-area/make_payload_r2.py`, run from the repository root: rc 0, output byte-identical to `make_payload_r2.out`. All guards CLEAN, every positive control fired.
     - A first run from inside the proposal folder failed with `ModuleNotFoundError`. This is expected: the docstring says to run it from the root.
   - `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
   - **My own POST**, computed independently of the generator:
     - Source: ASCII, no BOM, no CR. INS is the CRLF conversion plus a trailing blank line: `3a8debc2a465b217ff7899c52a8b6b17d46ce7c6` / 8997 B, 72 CRLF, 0 bare LF or CR.
     - Full anchor `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated` occurs once. The bare `\paragraph{Missing step.}` occurs 9 times, so the integrator must use the full anchor.
     - `replace(anchor, INS+anchor, 1)` gives `2c3008d8cf21ceca0baf18270c51a83dc8ae6e14` / 1641153 B, byte-equal to `appH-microscopic-proofs-spliced-r2.tex` and to the pack.
     - Joins are clean. The item-203 closer ("…close nothing in Problem~A.") is followed by a blank line, then the payload, then the Missing step after its blank line.
   - **Certificate** (scratchpad `cert291r2gk`), run on the spliced r2 file:
     - rc [0, 0, 0, 0]; 0 undefined references, 0 multiply defined; 0 bibtex warnings.
     - Right margin: Overfull \hbox total 0, max 0.000pt.
     - 662 pages; both probes found once.
     - `diff --check` control fired; CERT PASS.
4. **Not re-run this round:** the numerical scripts. The mathematics and numbers are unchanged from r1, where I verified them and ran my own off-default checks.

## Findings
None. M1 and m1-m4 are all resolved and nothing new was found.

## Scope of what is established
This is unchanged from r1.

**Exact (plane-wave identities):**
- the kernels of i ad_χ, 𝓛_s and N_χ;
- [N_χ, 𝓜_x] = (𝒥−𝓜)_s and [N_χ, ad_l] = ad_s − ad^{(1)}_s.

**Conditional:**
- The first-order reduction to e^{εN_χ}. Its inputs are the kernel about X and a differentiable F.
- Flat-edge vanishing, under (H-loc) with K_w ∝ 1.

**Numerical, in one class only** (χ(x², x³), one x⁰ mode, grid cutoff):
- nonzero at corners and on a smooth disc;
- per mode about θ²Λ³;
- depends on how the cut is regularised;
- the |θ0|/ℓ² suppression is an estimate.

**Classification:** PROGRAMME-CONDITIONAL. Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. No label change.

**Open avenues, ranked as in r1:**
1. **A1:** take the kernel's gauge term about Y_h. This could cancel e^{εN_χ} exactly.
2. **A2:** an exact-Moyal (Weyl-symmetric) dressing.
3. **R2:** a centre-resolved or gauge-invariant region algebra.
4. **A4:** the proper-time L_UV² coefficient with the mode sum.
5. **A3:** O(ε²).
6. General χ.

## Recommended disposition
Integrate as-is.

**Integrator instructions** (run alone):
1. Re-hash `chapters/appH-microscopic-proofs.tex`. It must be `087d64171191576c2d64d48c9d5598f74f38a753` / 1632156 B. If it is not, stop and re-anchor.
2. Use the full anchor, which occurs exactly once: `b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'` (Problem A "\paragraph{Missing step.}"). The bare `\paragraph{Missing step.}` occurs 9 times; do not anchor on it.
3. Insert `proposals/291-a-jm-remainder-area/payload_r2.crlf.tex` (sha1 `3a8debc2a465b217ff7899c52a8b6b17d46ce7c6`, 8997 B) with `replace(anchor, INS+anchor, 1)`.
4. Confirm POST is `2c3008d8cf21ceca0baf18270c51a83dc8ae6e14` / 1641153 B, byte-equal to `appH-microscopic-proofs-spliced-r2.tex`. Keep CRLF and no BOM.
5. Run `python scripts/build_check.py`. Expect PASS with 0 Overfull boxes above 2pt.
6. Touch no status, priority or completion line. Leave everything uncommitted for the author.

**Ledger wording:**

"205 | 291-a-jm-remainder-area | appH sec:status-A, new paragraph after item 203, before Problem A's Missing step: N_chi = i ad_chi - L_s (odd Moyal orders >= 3, kernel 2 sin(z/2) - z); exact [N,M_x] = (J-M)_s, [N,ad_l] = ad_s - ad^(1)_s; first-order reduction of the dressed-cut h-dependence to a rotation of the constant-block state by e^{eps N} (kernel about X and differentiable F as inputs); flat edges: zero under an edge-locality hypothesis (conditional); canonical class chi(x^2,x^3), one x^0 mode, grid cutoff (numerical): nonzero at corners and on a smooth disc where the relabelling term vanishes, ~theta^2 Lambda^3 per mode vs Lambda, cut-scheme dependent (J_f/M_f = 0.85 for one ellipse; 0.85 to 1.05 across configurations checked); relative factor at most ~|theta0|/l^2 at Lambda ~ L_UV (per-mode estimate); in this class the dressed cut does not remove h at first order. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change. appH PRE 087d64171191576c2d64d48c9d5598f74f38a753 / 1632156 B -> POST 2c3008d8cf21ceca0baf18270c51a83dc8ae6e14 / 1641153 B."

## Corrected snippet
None needed.

Files:
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/291-a-jm-remainder-area/proposal-r2.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/291-a-jm-remainder-area/payload_r2.crlf.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/291-a-jm-remainder-area/appH-microscopic-proofs-spliced-r2.tex`
- `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/cert291r2gk.log` (my certificate)
- `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/mp_r2_rerun.out` (generator re-run)
