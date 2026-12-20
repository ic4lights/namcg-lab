# JOURNAL - item 241-b-per-ray-area-response, round r1

Work log, session of 2026-12-19. All paths relative to
`proposals/241-b-per-ray-area-response/`. Repository root
`C:/Users/redgi/Projects/namcg-lab@gpu`. Branch `local/gpu` (no git write
command run; read-only git only).

## Pins of record

| artifact | bytes | sha1 |
|---|---|---|
| `diag241_case1.py` | 2779 | `d325bc0dcdb9b3cf76bbccdcca40d2e9f9158689` |
| `diag241_dichotomy.py` | 3137 | `dba4c2f5f2d9a5c13d570f25c5f95921e27ebd46` |
| `diag241_disc.py` | 2751 | `8d64968bcfc3332ee78e27b2b2cc6b8e207d4789` |
| `diag241_n1.py` | 2871 | `31f3b87b42f6d7f2d041444d2896d22e4ed1be32` |
| `diag241_twist.py` | 1351 | `f9995dd51c21e38f30183e8588db610c831c90be` |
| `explore241.py` | 6127 | `e75b4dc99813ae8ccfef36ed062a5986d44f33a6` |
| `explore241b.py` | 6078 | `a46585d039b3647eca2aab48a427b55829aba9b7` |
| `explore241c.py` | 5736 | `31d2caf8cff774a1764c5a2e4e2b4829b757ac74` |
| `explore241d.py` | 3573 | `03148fd0073141b14414b79d876cd5cb490f80ca` |
| `explore241e.py` | 4617 | `a0d9bc829cb004ae1e86674c2a131aac22f97ff4` |
| `explore241f.py` | 5614 | `7e30d725497f92a269951ddb2411483ff4b6fa7e` |
| `explore241g.py` | 2335 | `bf51631d73f540ee0ad976072d4b7f04550298c7` |
| `explore241h.py` | 5854 | `3f4cd6c9748796b21fb9a0646e720ccbea1c22bc` |
| `payload_241_r1.tex` | 3505 | `a93ff9aea7a4571136fa7a010e98f87ac7e6a99f` |
| `proposal-r1.md` | 31506 | `a783a03ef4b9d00110a965b913d002b07060797e` |
| `verify241_r1.py` | 15263 | `ca7d8ae6cd34f2936b7cade5e8b292163f78d6e0` |
| `verify241_r1_output.txt` | 4722 | `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12` |

External pins read (not written):

| file | bytes | sha1 | CRLF |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | 1372301 | `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8` | 7017 |

Predicted POST after the splice (computed in memory; no repo file written):
size 1375806, sha1 `377ed4de7340fb34b9faa9a0d00c71356f1fadb0`, CRLF 7033.

## Log

1. **source reading.** Read appH L2200-2217, L2255-2284, L2305-2329, L2373-2474, L2528-2577, L2694-2733 in full; re-read the item-240 C4 n=2 closed form at L2434-2442. Verified the PRE pin and the anchor (count 1, period outside the closing paren). Extracted the full frontier record for B.nonblock-h2-per-ray-area-response.
2. **mechanism study (explore241e-h).** Lattice-guided root finding; vectorized tr M (fixed an einsum broadcast bug by matmul); integrand-tail diagnostic showing the per-ray Bessel sum approaches n with a 1/sqrt(x) tail; first regularization attempt with an I_0 reference (later REJECTED).
3. **s2 re-run.** Re-ran proposals/038-lambda2-frame-entropy/s2_twisted_cone_constant.py: all twelve (n,a) pairs reproduce C(n,a)=B_2(a)/(2n)-n/12 to <=1.4e-11. Established that the twisted lattice sum has a vanishing tail while the per-ray root sum does not.
4. **diag241_n1.** n=1 sharp test. Plane identity sum_m ive(|m|,x)=1 to 1e-16 at six x. Per-ray tail ratio (1-sum)/ive(0,x) -> 0.9998 for tau=(1.1,0.9), sigma=(0.1,-0.1); -> 0.002 for tau=(1.05,0.95), sigma=(0.0,0.2), which carries a sub-unit root at 0.1698. First sighting of the dichotomy.
5. **diag241_twist.** Twisted lattice (n=1, a=0.3): sum -> 1 with the tail vanishing by x=20 (1.5e-14); int_0^X (sum-1) dx = -0.20999901 stable from X=20 to 900, giving C=-0.105. Confirms the Bessel-sum machinery is exact on the twisted uniform cone, so the per-ray failure is not in the machinery.
6. **diag241_dichotomy.** Four data sets. Three with mu_min ~ 0.98-1.0 diverge like -sqrt(X/2pi) (C(400)=-7.97 against the predicted -7.9789). One with mu_min=0.1698 behaves differently. Uniform n=1 control C=7.9e-15.
7. **diag241_case1.** The sub-unit-root case: dC/dlogX constant (-0.00796 over X=150..6400); integrand tail -1.246e-6 at x=6400 = -0.00797/x exactly. Established the LOG regime and its 1/x tail.
8. **diag241_disc.** sigma=0 dilation family tau=(1+d,1-d): mu_min ~ 0.032 d -> 0, C(100)=C(400)=C(1600) exactly, C ~ -0.0807 d^2. A CONVERGENT subclass, and the continuity argument that the obstruction is a representation defect.
9. **verify241_r1 (first run).** 12 checks + 11 controls. 8/12 passed, 5/11 fired. Three defects found: (a) C2 used a sign-change scan on uniform data, where tr M - 2 = -4 sin^2 is tangential and never changes sign -> rewrote C2 analytically; (b) ker_dim used matrix_rank, precision-limited at a simple root -> switched to the ||M-I||_F dichotomy; (c) the C2 and second C7 controls had inverted polarity.
10. **verify241_r1 (packaged run).** 12/12 checks passed, 11/11 controls fired. Output saved to verify241_r1_output.txt. Root-range policy fixed: |mu| <= 2.2 X + 20 (e^{-x}I_nu is ~5e-5 of its nu=0 value at nu = x/2).
11. **payload_241_r1.tex.** Written with exact byte control: CRLF-only, UTF-8 no BOM, trailing blank line embedded. 3505 B, sha1 a93ff9aea7a4571136fa7a010e98f87ac7e6a99f, 16 CRLF. Backslash-survival guards (11 tokens) and the CRLF/BOM/trailing-blank assertions all passed.
12. **splice prediction.** Anchor byte-copied, count verified 1. POST computed in memory: 1375806 B, sha1 377ed4de7340fb34b9faa9a0d00c71356f1fadb0, 7033 CRLF. No repo file written.
13. **margin scan.** Minimal document at C:\Users\redgi\AppData\Local\Temp\margin241r1\margin241.tex (book preamble from namcg-book7.tex). Two pdflatex passes: 0 Overfull \hbox, 0 Underfull \hbox, 0 undefined control sequences, PDF produced. Threshold 2 pt: PASS. Temp dir left in place for author cleanup.
14. **proposal-r1.md.** Written. Headline: bounded obstruction to the Bessel-sum substitution, with the exact mechanism, both divergence regimes, the validated uniform reductions, the convergent subclass, and the ranked open avenues. No label, scope, definition or status change proposed.

## Rejected during the session

- The `I_0` counterterm regularization (`explore241h.py`): residual drift ~1e-3 per 150 in X, and it over-corrects the convergent subclass. Not canonical; rejected (Decisions Taken, item 2).
- Reporting the `sigma = 0` value `-0.0796 d^2` as the headline: a fit on one family at the trivial cone; rejected (Decisions Taken, item 1).
- Asserting the physical constant is finite: only conditional on the continuity argument; downgraded to a conditional claim.

_Log written 2026-12-19 11:29._
