# Gatekeeper MATHEMATICS PASS — verbatim report, item 158 r1 (2026-12-02)

Orchestrator note: transcribed verbatim from the gatekeeper math pass reply. Scripts: `scratch/gk158-math/gk158_math_a.py`, `scratch/gk158-math/gk158_text.py`. Reads: digest + targeted (appH L339-378, L425-444, L3900-3925, L148-152, payload, proposal, scripts, generator) — NOT a full protocol-3(a) scan (that was executed separately, S1-S4).

---

All verification is now green. My scripts: `scratch\gk158-math\gk158_math_a.py` (25 checks, GK158-MATH-A ALL OK) and `scratch\gk158-math\gk158_text.py`. Baseline before compaction: `fibre_158.py` -> FIBRE-158 ALL OK; `verify_158_r1.py` -> FIRED=40/40 ALL OK. Reads: digest + targeted (appH L339-378, L425-444, L3900-3925, L148-152, payload, proposal, scripts, generator) — NOT a full protocol-3(a) scan.

# MATHEMATICS PASS findings — for the composite verdict (proposal 158 r1)

## BLOCKING

**B1. The proposal's D1 scope note rests on a false "established counterexample" (proposal-r1.md L66-71, L126).** The claim "on the full Dom(S*) the t->-inf limit can fail — C(t)=ln|t| near -inf gives psi in Dom(S*)" is false, and the correct statement is stronger: **C(-inf)=0 holds for EVERY element of Dom(S*), a.e. label**.
- Counterexample refuted numerically (my T2(b)): with C=ln(-t) the psi-norm integral diverges superlinearly (7.57->2.48e1->6.41e1 at T=6,10,16; ~T*ln^2 T) while the h=S*psi part converges (1.60e-3->1.60e-3). The proposal checked only its h-part ("|h|^2 e^{2t}=e^{2nt}|C'|^2 is integrable") and missed psi not in L2. So the log example is in NEITHER Dom(S*) nor Dom(Sbar).
- My theorem (verified by T2(a),(c)): write x=e^{-2t}; psi in Dom(S*) forces I1=int x^{n-1}|C|^2 dx < inf and I2=int x^{1-n}|dC/dx|^2 dx < inf; Cauchy-Schwarz with the conjugate weights (product 1) forces |C|^2 to have a limit L at x->inf, and L>0 contradicts I1, so L=0. Teeth: unit-height spikes need I2(T=40)=8.9e+04 (divergent) with I1=0.27 finite — no Dom(S*) escape; an admissible oscillatory Dom(S*) element with C->0 exists (I1 0.19, I2 0.21 stable under X 3e3->3e5, C(3e5)=4.8e-10).
- Consequence: tier row "Dom(S*) tails can fail C(-inf) (log example) | established counterexample" is a materially false tier-1 label, and the "Decisions taken" bullet (L133-136) records a wrong correction. **The payload itself is safe**: its subject is "a state in the domain of an extension" (payload_src_r1.tex L3) and its t->-inf clause is then true a fortiori. Fix required: proposal text only (r2 wording), no manuscript change.

## MAJOR

**M1. The supplied scripts never actually test "C(-inf)=0 forced".** `verify_158_r1.py:130` computes `worst[2]=max|C(t<-10)|` and only PRINTS it (`'c(-inf) %.1e'`) — the assertion is `max(worst[:2])==0.0`, the two L2 finiteness flags. `fibre_158.py:122` does assert `bracket_test(...)[3]<1e-12` but only for the compactly-supported Gaussian source, where C is identically 0 below its support by construction — vacuous against the word "forced". The D1 claim's numeric support exists only via my T1 (c0 <= 1.8e-47 on the full grid n=1..4 x j=0..2 x s=+-1 x sigma in +-{0.05,0.7,2,50,1e4}, chi-tail matches the exact B(nu/2n)e^{-2nTp}, psi,chi in L2 zero failures) plus the theorem above. FIRED=40/40 covers hygiene, not this claim.

**M2. "Surjectivity ... numeric check on full grid" (tier table L123) is not backed by the shipped scripts.** `verify_158_r1.py:132-140` is one point (n=1,j=0,s=1,sigma=1) and the computation Brec=(G*ph)[-1]/ph[-1] is an identity; `fibre_158.py` section 5 likewise (grid of Brec=G tautologies). The real content — the two-sided patch psi=phi_+ B 1_{C_+} + phi_- B 1_{C_-} recovering B on every surviving fibre — I verified myself: error 2.3e-16 across the grid incl. off-critical lambda; the record closed form n^{-1}(n/nu)^{(lambda-1)/n} Gamma((lambda-1)/n) reduces to 1/nu at lambda=n+1 with relerr 6.4e-10; teeth: nu<0 norm -> inf, lambda=1 +inf-end norm 1.3e3 (log divergence), even-m mutation gives purely imaginary nu with undamped |integrand| (norm ratio >=2 between X=12.5 and 25 -> no L2 defect vector, (0,0) per record). Substance true; sourcing label overstated.

## MINOR

**m1. "Chart-regular" (payload_src_r1.tex L16) is a new coinage — 0x elsewhere in appH.** Under the natural reading (Schwartz in the chart/momentum variable) the payload clause "decay faster than every exponential in t and carry B_psi=0" is TRUE (Schwartz => |f|<=C_N e^{-Nt} along the fibre xi~e^{t+y}: my T6, e^{-|xi|^{1/2}}-type log-tail -1.1e13 at t=60; Gaussian e^{-c e^{2t}} type -1.3e52). It is FALSE for merely polynomially decaying smooth symbols (B=0 still, 8.8e-27, but e^{(lambda+2)t} psi grows to 1.1e26): so the word must mean Schwartz. Acceptable under the smallest-text rule if the gatekeeper reads it so; a one-word clarification is optional.

**m2.** `fibre_158.py:127-128` supercritical check is weak-but-not-dead (`max<1e9` undiscriminating; the endpoint value carries it). `verify_158_r1.py:187-191` "teeth" are arithmetic identities (|1/2-1/2|) not object tests. `fibre_158.py:118` has a dead `*0` scaling term.

## INFORMATIONAL

- The equivariance clause ("coset ... moving equivariantly with the defect multipliers") is inherited from the accepted 157 record; I re-derived the ceiling (500/500 agreement of membership decisions for phases equal on C_-; 250/250 discriminating trials when the phase differs on C_-) but not the equivariance itself.
- Sigma subset C_- chain verified end-to-end: nu real & odd (grid incl sigma=50, zero violations), flip(C_+)=C_-, Sigma intersect C_+ empty for every random state (viol 0), so the 157 covering hypothesis is unrealizable (T4).
- J-ratio: conj r(k,sigma) r(-k,sigma)=1 is an identity under B(k,sigma)=conj B(-k,-sigma) (err 4.6e-16); parity automatic exactly when |r|=1 (5.7e-16); tooth: without |r|=1 parity gap 39.70; real => +-1. No eta in {0,pi} dichotomy — honest withdrawal.

## appH L435-440 accuracy answer (no edit; rule 2)

The integrated 157 sentence ("a supplied consistent family ... selects a unique orbit member") is a material conditional whose hypothesis 158 proves unrealizable by states on this background — vacuously true as written; the unrealizability was in fact already derivable from recorded facts (g_+ subset C_+, U0= sigma-flip, nu odd). 158 splices its non-realizability statement at byte 66,016, immediately after that paragraph (PRE line 443), so the pair reads jointly accurate under the "supplied = abstract data" reading of 157. Recommend: prior-record accuracy question only; no change to L430-441.

## TIER AUDIT

D1 row (restricted form): honest tier 1. Surjectivity row: honest, mis-sourced (M2). Sigma subset C_- / coset, J-ratio rows: honest tier 1. "log example" row: FALSE (B1). Gaussian -> B=0: honestly conditional (matches the chart/fibre-dictionary tier). "matrix integral supplies no state": verbatim at appH L3912 ("it supplies no state on that space") — honest record reading. D4 bounded-negative: honest — named stopping point (y-localising matrix-side datum) is precise; no Friedrichs/Krein or ground-state/heat-kernel input exists at L361-374; (rho,star,Tr) state-blind per post80. My one candidate attempt (rank-one X1-eigenstate projector symbol): chart-Schwartz fibre transform => faster than every exponential => B=0 — supplies no defect data, consistent with D4.

## PAYLOAD TEXT AUDIT (all PASS)

Max inline body 42 B (claim 42; <=53 limit), 28 bodies all single-line, longest `e^{(\lambda-\mathrm i\sigma)t}\widehat\psi`; closer 1 in src/insert, PRE 9 -> POST 10; \cite/\ref/\eqref/\label = 0 in payload; withdrawn forms 0; status/priority/completion words 0; process/chat words 0; src ASCII+LF, insert 24 CRLF 0 bare LF; all four artifact sha1/sizes match the proposal pins; `post == pre[:66016]+ins+pre[66016:]` TRUE; live appH still b0758af7.../1,008,344 B. All payload digits are indices/constants (nu+-, L2, 1/|nu|, U0, g+-, 0, +-1) — rule 7 clean, no unsourced numbers. No kappa; spacetime stays emergent (L21-23 explicit).

## Claims NOT verified

Chart/fibre dictionary read-off (Gaussian/Schwartz states' fibre tails) — conditional, as the proposal itself tiers; D4 negative beyond recorded data (bounded claim only); equivariance clause (inherited 157, not re-derived); full-manuscript scan not performed.

## For repro pass

- `python -I proposals/158-a-defect-components-matrix-natural-state/verify_158_r1.py` (expect FIRED=40/40; note M1/M2 label caveats)
- `python -I proposals/158-a-defect-components-matrix-natural-state/fibre_158.py` (expect FIBRE-158 ALL OK)
- `python -I proposals/158-a-defect-components-matrix-natural-state/make_payload_r1.py` (byte-exact regeneration; verify B1 already confirms)
- Certificate: `python -I scripts/payload_kit.py cert <out-of-repo-dir> chapters/appH-microscopic-proofs.tex=proposals/158-a-defect-components-matrix-natural-state/appH-spliced-r1.tex`
- Mine (independent, re-runnable): `python -I scratch/gk158-math/gk158_math_a.py`, `python -I scratch/gk158-math/gk158_text.py`

**Math-pass position:** payload mathematics sound and integrable as written (all payload claims re-derived true); B1 is a proposal-document falsity that must be corrected in the r2 write-up before the composite verdict accepts the package's self-description; M1/M2 mean the shipped verification record understates two of its own labels and my scripts should be cited as the actual evidence for "C(-inf)=0" and full-grid surjectivity.
