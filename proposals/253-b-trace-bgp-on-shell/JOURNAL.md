# Item 253 journal (researcher, round 1)

## Checkpoint 1 - source reading done
- appH live sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443 (= PRE pin). DIGEST CURRENT (dirty tree caveat).
- Read: appH L2196-2450 (B entry, item-252 paragraph L2372-2447), L2832-2960 (first law, insertion identity,
  cone coefficient, G_T vs G_A normalisation, gauge, fermions, spin), L3154-3330 (SD insertion, Jacobians,
  algebra replica, Dirac on algebra replica, Renyi constant-Theta, delta-rho=0 directions), ch17 L650-710,
  ledger ## 246/247/251/252, review-252-r3 scope + ranked relaxations, frontier recommended_next_target_post252,
  scout 20261221-1544 (S1-S10).
- Route chosen: exact finite-N identity. Transported tip P(X)=DA(X)[u] => dS_D/de = Tr(GBGP) - Tr(G D2A[dX,u])
  = -2 Hess_X Gamma_1[dX,u]. On one-loop shell: = 2 D2S_tree[dX,u] - 2<dJ,u>. Fixed P=L(w) (H2): Fisher form,
  xi-space kernel trivial for positive weights. Matrix-model operators are degree<=2 in X (affine in (X, X(x)X)).
- Not repeated: G_A vs G_T Poisson-limit coefficient comparisons (items in appH L2928-3000, L3188-3230).

## Checkpoint 2 - computation + payload done
- verify253.py: 97 PASS, 27 CTRL-FIRED, rc=0 (output sha1 fcbf5fd6...). Fixes during development: PD regulator
  (ensure_pd, constant m2), translation zero modes projected in T5 (first run gave vacuous ~0 values), ghost-indefinite
  claim DROPPED (40/40 samples positive; informational only).
- payload_src_r1.tex aacb7808... -> CRLF 91c0f269... 4230 B 58 CRLF; POST 9bf2fa44.../1,414,420 B; anchor PRE L2448.
- cert PASS: rc [0,0,0,0], 0 undefined, 0 overfull >2pt, 593 pp, probes fired, diff --check control FIRED.
- Next: write proposal-r1.md.
- proposal-r1.md written; rank figure corrected to 12/136 from the output. DONE r1. (__pycache__ left from an importlib probe; harmless)

## Round 2 (researcher)
- PRE re-verified 0dc6d437... / 1,410,190 B. review-r1 F1-F6 addressed; snippets (a)-(c) applied verbatim except
  two consistency edits ("bosonic action" -> "sum of these terms"/"Yang--Mills and cubic terms") and one added
  sentence (commuting-configuration non-symmetry zero modes, S_D != 0; verified in verify253_r2 R2).
- verify253_r2.py: first run used 20 random samples -> N=3 Euclidean and Lorentzian teeth SILENT (sampling miss;
  Lorentzian background not indefinite). Replaced sampling by exact eigenvalues of the quadratic form w.M.w on
  (ker DA)^perp, scaled X^0 by 2.5 for Lorentzian. Final: ALL R2 CHECKS PASSED (42 checks, 12 controls fired).
- gen r2: INS eae61b05.../5292 B/70 CRLF; POST 0b176964.../1,415,482 B; cert PASS (0 undefined, 0 overfull).
- Scope-sentence clarification ("do not identify u for that cover"): regenerated. FINAL INS 4466852a.../5307 B/70 CRLF;
  POST 314995f2b53bc1e14aeeba43e18fe0a885b23a5f / 1,415,497 B; cert re-run PASS. Next: proposal-r2.md.

## Round 3 (researcher)
- PRE re-verified 0dc6d437.... verify253_r2.py re-run: rc 0, stdout == stored output (mod EOL).
- N1: R2 invariants corrected from actual output; check_quoted_r3.py (30 quotes, 2 bounds, 10 stale tokens, 12 hashes,
  5 controls FIRED). N2 adopted verbatim; verify253_r3.py 21 checks / 12 controls PASS (N=2,3,4).
- gen r3: INS 6125e7ca.../5414 B/71 CRLF; POST 7aaf68cbafba727cf8f28688b60cfb18a9e159e7 / 1,415,604 B; cert PASS
  (0 undefined, 0 overfull). proposal-r3.md written. DONE r3.
