```

The block above is byte-identical to `payload_src_appH_r1.tex` (LF). The CRLF payload is `payload_appH_r1.crlf.tex`.

**Stale passages elsewhere.**
- None need replacement.
- Item 220's paragraph says "a consistent regularisation of \(c\) and \(C_v\) is not given". It stays true of that paragraph, and the new paragraph follows it directly.
- The 308 lattice sentence ("with the bonds across the line opposite to the edge removed") concerns a different Gaussian construction. It is untouched.

## Verification scripts

| File | sha1 | Purpose |
|---|---|---|
| `verify_309.py` | `3d4aa83e03ea6cc44277b787ed28c161300a95a0` | Sections A–H (with E2: the q = 0 failures); `--offdef` for off-default sets |
| `mpcheck.py` | `ba0b2079178d3e606817d03249ea95cb8c0d07ca` | mpmath time-zero Hankel at finite N; reduced cos-transform; usage `python -u mpcheck.py N lam k12 k34 [dps] [cshift]` |
| `make_payload_r1.py` | `c3f9cdb077d223e8813107abc519fc859612acbb` | Generator (payload_kit) |
| `scanq0.py`, `scanall.py`, `scansmallq.py` | – | q = 0 and full-q scans with mpcheck (usage: `python -u scanall.py N g2N2 k34 dps`) |
| `payload_src_appH_r1.tex` | `0b11ae007f0fdacc0b79c4077bcb566f3ffdbab9` | Source (LF) |
| `explore.py`, `explore2.py`, `explore3.py` | – | Exploratory, double precision; not part of the pack |

### Reproduction pack

Run from the proposal folder, each under 5 min.

```
cd proposals/309-a-massless-finite-n-positivity
python -u verify_309.py            > verify_309.out          # expect: SUMMARY ALL PASS 46/46; CTRL 8/8 fired
python -u verify_309.py --offdef   > verify_309_offdef.out   # expect: SUMMARY ALL PASS 38/38; CTRL 6/6 fired
```

**Expected invariants (default run):**
- **A1–A5:**
  - err ≤ 1e-13 for e_k e_p e_{−k} = ω^σ e_p, e_{−k} = e_k^†, and P e_k P⁻¹ = e_{−k};
  - E[ad_v²] multiplier, err ~ 1e-14.
- **B1:** Σ = (N⁴ − 1)/2 exactly (3280 at N = 9; 7320 at N = 11 with κ = (1, 0.4)).
- **B2:** G(0) − G(e₁) = 820 at N = 9.
- **C1/C2:** min M > 0, M(0) = 0, D ≥ Λ.
- **D1:** dps 50, min rel eig > 0: 5.88429e-9 (N = 11), 3.73478e-8 (N = 13).
- **E:** the table in Tier 3, with dps 40 and 70 agreeing.
- **E2:** q = 0 negative (−1.11085e-9 at N = 19; −4.89867e-10 at N = 25). dps 50 and 80 agree at every q. Every q ≠ 0 is PSD.
- **E2 off-default:** N = 21: −1.04353e-9; N = 23: −4.50408e-10; N = 27 (κ₃₄ = 0.6): −1.40039e-9.
- **Controls:**
  - F1: −2.792e-2.
  - F2: D_ren(e₁) = −0.248; worst −1.0 at q = (0,1); PSD on |q|² ≥ 8.
  - F3: −2.04e-2.
  - F4: −1.16e-3.
  - G3: x₊ pole.
- **G1/G2:** poles ≤ 0, interlacing, residues > 0 (12 + 3 cases, including |q|² = 1e-8).
- **G4:** nonreal zeros z* = −3.9325874 + 5.2336199i and −1.0780117 + 3.5037734i, with D > 0 on [0, 50].
- **H:** [G(0) − G(e₁)]·8/(N⁴ − 1) = 1.000000000000 at every N. G_N(0)/N⁴ increasing, 0.15378 → 0.15485.

**Off-default run:**
- N = 7 matrix checks;
- κ = (0.7, 1.9), (1.3, 1.3);
- E-families N = 11, 15, 19, 23;
- F at N = 13 with κ = (0.7, 1.9) (F3 also negative in (1,0,0) and (0,1,0));
- G with other θ, ε, a;
- H at N = 13 … 45.

**Teeth summary:**
- Gaussian-shaped J fails (so the positive result is not vacuous in M ≥ 0).
- The counterterm kernel fails at small q only (the finite-c analogue).
- Full-RP fails at p_⊥ = 0 (so the time-zero restriction matters).
- The cross kernel fails (so the FILS route is dead).
- The 308 finite-c pole is present.
- The heat-kernel cut-off has nonreal zeros.

**Generator.** `python proposals/309-a-massless-finite-n-positivity/make_payload_r1.py` (from the repo root). Expected output (`make_payload_r1.out`):
- `PRE re-hash: OK (bbe1824ddc10b4cbc24a05b9b845af2fa997821b / 1754872)`;
- `full anchor occurrences in PRE: 1`;
- anchor is the first paragraph after item 220;
- BIB re-hash `6a035774a5b604ba35f4a6c2404a026abdbab0d7 / 46513` (unchanged);
- `payload guards: CLEAN`;
- 47 `CTRL-FIRED`, 0 `CTRL-DEAD`;
- `escape-survival: CLEAN`, with 4 escape controls fired;
- no-label-wording, scope-content (19 required, 14 forbidden, all controls fired), no-decimal-numbers and no-cite all clean, with controls fired;
- refs `['ass:dictionary']`;
- token pins {\Lambda 10, \kappa 14, \theta_1 4, \epsilon 3, \omega 2, \sigma 3, G_N 9}, with ±1 controls fired.

**Pins:**
```
PRE   sha1 bbe1824ddc10b4cbc24a05b9b845af2fa997821b  1754872 B
INS   sha1 a30dafd6bc2e5d39f18748b18ff659209323e1f9  8406 B  CRLF=41
POST  sha1 41eef76f4e9408abff81ffec12f71431342f57fe  1763278 B
anchor PRE line 3246, POST line 3287; payload POST lines 3246-3286
POST recomputed by slicing: equal=True
BIB   unchanged 6a035774a5b604ba35f4a6c2404a026abdbab0d7 / 46513
```

**Compile certificate** (`cert-r1.log`; `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/309-a-massless-finite-n-positivity/appH-microscopic-proofs-spliced-r1.tex`):
```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 698 pages
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```
After the cert, appH and the bib re-hash to PRE. Nothing was written in the repository outside this folder. (A `__pycache__` folder from importing `mpcheck` sits inside the proposal folder.)

**Literature.**
- **Checked (arXiv abstract pages):**
  - Minwalla, Van Raamsdonk, Seiberg, hep-th/9912072, JHEP 0002:020: UV/IR mixing.
  - Ambjørn, Makeenko, Nishimura, Szabo, hep-th/0004147, JHEP 0005 (2000) 023: lattice / twisted reduced-model regularisation of NC gauge theory.
  - Both are used in the proposal only, not in the payload.
- **Not independently verified:**
  - the theorem numbering in Schilling–Song–Vondraček (CBF ↔ Stieltjes);
  - supersymmetric cancellation of the one-loop self-energy in IKKT-type models;
  - Fröhlich–Israel–Lieb–Simon 1978 on RP for long-range couplings (the FILS-type criterion here is derived directly: e^{ΣK φθφ} with K PSD is RP).
- The payload cites nothing new. Hadamard's factorisation theorem is named, as a textbook result.

## Decisions Taken

- **Regulator.** The odd-N clock-and-shift regularisation of the Gaussian part, as the dispatch asked and as items 220 and 307 already use.
  - Rotation, transpose and reflection are exact there, and the trace mode is excluded (traceless observables).
  - Rejected: fuzzy-disc / Landau-level truncation. It keeps rotation exactly but loses translation invariance, so the self-energy becomes nondiagonal.
- **Finite-N criterion.** Hankel PSD on the half lattice, the truncated-moment form of Widder's criterion. I also report the sufficient positive-exponential form and the Stieltjes / transfer version, but I did not use them as the test.
- **No claim of finite-N positivity for g > 0.** Two natural proof routes fail, so the payload states it on the computed families only. This follows the 307 lesson: there is no class-wide envelope.
  - The payload states: one or two couplings and weights per odd N from 9 to 27; PSD at every q ≠ 0; at q = 0, positive for N ≤ 17 and negative on some families with N ≥ 19, naming g²N² = 10 at N = 19 … 27.
  - The q = 0 failure was found by my own off-family check at N = 25 after the first draft. I kept it as a finding rather than narrowing the family list, because it answers the dispatch's "including q → 0" directly.
- **Continuum lemma restricted to finite Stieltjes sums,** with an elementary proof, to avoid an unverified theorem citation.
- **Heat-kernel counterexample included** to show that "consistent c" is not sufficient. The lattice Gaussian-J tooth is its finite-N analogue.
- **Limit statement phrased with g²N² fixed,** which is the normalisation at which item 220's nonplanar coefficient is recovered. The counterterm is described as a term that the quadratic part of S_E does not contain: the matrix action has no u mass term.
- **No new bib entries.** MVS and AMNS stay in the proposal only.

## Milestone assessment

Routine.
- No critical-path step is derived.
- The exact results (finite-N UV/IR identity; regulator-class lemma and counterexample) narrow item 220's obstruction and locate the missing ingredient in the planar part, that is, in field content or a self-consistency mechanism.
- Finite-N positivity for g > 0 is numerical only.

## Status-label recommendation

Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL, unchanged. The critical-path set, re-derived, is A, B, C, D1, E, F, G-derived and N. No label is affected.

## Author decision needed

None.

## Remaining open step

To move item 217's input (i) beyond the Gaussian order:
- **(i)** a proof (not numerics) of time-zero positivity of the resummed two-point function at finite N, or a regulator from the matrix model with the Stieltjes property;
- **(ii)** control of the planar part so that a nontrivial limit at fixed θ₁ exists without the counterterm. The candidate is the S_matter fermions plus the connection and ghost sector at one loop on the same torus (avenue 1);
- **(iii)** chaos ≥ 2, the four-leg term, the time-zero momenta and the cubic bubble;
- **(iv)** positivity of the interacting measure and an interacting state space.

The time-zero/wedge equality and BW beyond the Gaussian order remain inputs. R-b1 (nonconstant backgrounds) is untouched.

## Special instructions for the gatekeeper

- **Do not let the payload or ledger assert:**
  - finite-N positivity for g > 0 beyond the computed families;
  - that positivity survives the limit in any nontrivial sense;
  - that the Stieltjes-class regulators are matrix-derived;
  - any fermion cancellation.
- **Re-check these by hand:**
  - the relabelling y(k) and Λ(y) = Λ(k), which needs equal weights within each pair;
  - the normalisation (2g²/N²) from ‖e_p‖² = N²;
  - the interlacing argument (signs of D near the poles; D(0) > 0 needs q ≠ 0);
  - the heat-kernel argument (order one; linear independence of e^{−aw}, e^{bw} and polynomials; Rolle bound with g‴ ≠ 0; zeros of g at w ≠ 0 are zeros of D);
  - the scaling claims (|p|² ∝ N at fixed θ₁ and k; g²N² fixed).
- **Run at off-default values.** Recommended: `python -u scanall.py 31 4 0.9 50`, which is not computed by me (≲ 60 s).
  - Expected from the pattern on the families computed: every q ≠ 0 positive, and q = 0 possibly negative. This is not a prediction of a theorem.
  - A negative q ≠ 0 value would refute the q ≠ 0 statement beyond the families. The payload's per-family wording would stay true, but the narrative would change, so report it.
- Check that the payload does not read "q = 0 included" as a positivity claim: that sentence is about the absence of the pole only (D_N ≥ Λ). The later sentences state the q = 0 failure of the form.
- The payload has no decimal numbers and cites nothing new. Its only `\ref` is ass:dictionary.
