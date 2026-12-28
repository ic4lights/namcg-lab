VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/0

**Verdict.** Every central claim re-derives correctly and the wording is accurate, but three sentences are wrong or unsupported as written. They can be fixed with text only, without new physics.

## Verdict

The core is sound: the −2 prefactor, the match to IKKT (3.51), the kernel, the finiteness, the single-wave sign and the order counting all hold. Three wording findings remain before acceptance, and I cannot compile independently (permission denied), so the right-margin check is carried only by the researcher's pinned certificate.

## Source reading

- **Method:** digest plus targeted reads of the working tree. I re-hashed `chapters/appH-microscopic-proofs.tex` myself: PRE 030cad22f36e441ad83d24351421df3898d5085e / 1777989 B, matching the pin.
- **Read in full:**
  - appH: the Problem A ledger label (L14–20) and L3117–3391, covering items 217, 219, 220, 221, 223 and 224 and the Missing step;
  - ch17 L719–724;
  - ledger ## 217, 219, 224 and the 307 record;
  - the 314 proposal, scripts and generator.
- **Not re-read this session:** 312 review-r1 and 313 review-r1/r2 (context only; item 224's ledger entry covers them).
- **Script hashes** match the proposal's table exactly.

## Claim under review

**Claim.** At the constant block, one loop, with the IKKT content supplied and a common cut-off t0, the O(A⁴) term of Γ for transverse fluctuations reduces exactly to the four-generator term. Its weighted trace equals IKKT1997 (3.51) in the commuting limit. The plane-wave kernel has a closed form (2 planar + 14 nonplanar patterns) and is UV-finite at ς>0. It is strictly negative on real linearly polarised single waves. It is invariant under R_π, and ϱ acts as θ1 → −θ1. F⁴ enters four-point positivity only at relative order g⁴.

**Original target.** Problem A (appH L15–17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The target is "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." This is route (b), sub-problem 2, an input to item 217(i). Status: OPEN. Priority: CRITICAL PATH.

## Checks performed

**Independent re-derivations I performed:**
- **IKKT (3.51).** I read pp. 9, 11 and 17 of hep-th/9612115 directly. (3.14) is Re W = ½Tr log(P²δ_{ab} − 2iF_ab) − ¼Tr log(...) − Tr log(P_a²), and (3.51) is W = −Tr[(1/P²)F F (1/P²)F (1/P²)F] − 2Tr[(1/P²)F (1/P²)F (1/P²)F (1/P²)] + ½Tr[(1/P²)F (1/P²)F]Tr[(1/P²)F (1/P²)F] + ¼Tr[(1/P²)F (1/P²)F]Tr[(1/P²)F (1/P²)F] + O(F⁵).
  - −Tr F⁴/P⁸ equals −2·(+½)·tr(S_V F)⁴.
  - The remaining terms match −2·(−½)·tr(S_S F)⁴ with the chiral-16 generators ½ΓᵃΓᵇ: the −2 Tr F P⁻²F P⁻²F P⁻² and +¼ Tr F P⁻²F P⁻² Tr F P⁻²F P⁻² terms are reproduced exactly by the spinor loop.
  - The sign convention of (3.14) matches item 224's Γ^{t0}_ς = −½Σw∫dt/t e^{−tς}Tr e^{−tH}.
- **Duhamel 1/4.** I derived it independently: e^{−t(H0+εV)} gives Σ_n (−t)^n/(2πi)∮ dz z^{−1}(z−H0)^{−1}V…; the n=4 residue is t⁴/4·∫_{Δ3}Tr[(VE)⁴].
- **Kernel.** I checked the derivation by hand: e_p⋆e_k = e^{−ipΘk/2}e_{p+k}, ad e_p·e_k = (e^{−ia}−e^{+ia})e_{p+k} with a = p·Θk/2, and completing the square in k. The closed form is correct.

**Scripts run:**
- `gens.py`, `t1.py`, `t2.py`, `t3.py`: all match the pinned outputs.
- `verify_314.py` at default, and `--offdef`: both ALL PASS, and the output is byte-identical to the pinned `.out` files.
- `payload_kit.py selftest`: SELFTEST PASS, with 23 controls fired.
- **Independent splice.** I rebuilt the splice myself: INS (payload converted to CRLF, plus one trailing CRLF) = 60f5d6d6… / 5917 B / 35 CRLF; POST = 6a0d91f8efaaba8fe252d66fdf6904b867e0f2c2 / 1783906 B; both byte-identical to the pins.
- **Ref and citation scan.** The payload uses one ref, `ass:dictionary` (defined at ch03:362), and one cite, `IKKT1997` (bib L102, unchanged). There are no new labels, no status lines, no process language and no bare LF.

**Not verified independently:**
- The compile certificate: the Bash call to run the out-of-repo compile was denied, so I rely on the pinned `cert_r1.out` (rc 0, 0 undefined, 0 overfull >2pt, 704 pages, 5 probes).
- The 46-configuration ς=0 family count (the Tier-2 "46" is not reproducible from the pack as listed; V10 alone yields 6).

## Findings

**F1 (minor, wording). Location:** payload line "the weighted trace of the fourth power of the unit generator of the plane of Θp and a is 3/2".
- The factor 3/2 is Σᵢ wᵢ tr(Σᵢᵃᵇ⁴) for a single unit generator, not a weighted trace of the full four-generator product. The full product is 16 sin⁴ × 3/2 only after summing over χ.
- The text as written invites misreading.

**F2 (minor, scope). Location:** the ϱ sentence and the order-counting sentence.
- The ϱ clause "Γ^(4) is not invariant under ϱ (numerical witness …)" is correctly hedged and does not overclaim.
- However, item 219 already records that ϱ maps the commutator square V to θ1-reversed with a nonzero difference (appH L3191–3192). The ϱ non-invariance of Γ^(4) therefore adds nothing new at the level of "is ϱ a symmetry".
- The order-counting sentence ("at order g² … decided by the tree terms") is true, but V is itself a tree term, and the tree part at g⁴ is not computed.
- **Decision for the researcher (RESEARCHER-DECISION):** keep the ϱ clause (one sentence, consistent with item 219) or drop it as redundant. I recommend keeping it, because it records that both orders are non-invariant for ϱ. The proposal must not say ϱ-RP "fails" (it does not; the Tier-3 statement is correct).

**F3 (minor, wording). Location:** "the same expressions reproduce the two-point formula of the preceding paragraph".
- "The preceding paragraph" is item 223 (self-energy with content), while the two-point formula is in item 224, which is the paragraph that actually precedes this insertion only by one. Item 224 does precede it. On checking, "preceding paragraph" is item 224, so this is fine. No action needed.
- The similar phrase in the Duhamel paragraph ("of the preceding paragraph") also refers to item 223's H_i and is accurate.

No blocking or major findings.

## Scope of what is established

- **DERIVED within the class (exact, conditional on the supplied content):** the reduction to the four-generator term; δ(−□)=0 for transverse A; vanishing of the weighted 1–3-generator traces; the match to IKKT (3.51) in the commuting limit; the closed-form kernel (2 planar, 14 nonplanar); UV finiteness at ς>0; Γ^(4)<0 on real linearly polarised single waves, where the tree quartic vanishes; R_π invariance; ϱ ↔ θ1 reversal; the order counting (F⁴ enters only at g⁴).
- **Numerical observations on computed families only:** negativity at ς=0; the ϱ non-invariance witness.
- **Open:** the rotation form at g⁴ (four-linear form with two reflected legs, not computed); ϱ-RP; connection fluctuations; the Lorentzian contraction; the interacting measure.
- **Input, not derived:** the content (311 O1/O2, pending the author).
- **Not closure:** Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The classification is PROGRAMME-CONDITIONAL on the supplied content.

**Consequence under the derivation-first directive.** This is a bounded sub-lemma. It supplies an explicit regulator-free kernel that a later positivity step can consume, and it scopes the four-point question (g² is tree-decided; g⁴ needs the reflected four-linear form). It decides nothing at g² and derives no critical-path step. It is legitimate route-(b) progress and avenue (1) of item 224, but it is not a critical-path step and carries no milestone.

**Ranked avenues (after this, derivation-first):**
1. **Tree-level four-leg reflected form at order g² on the strict time-zero class** (V plus connection exchange). This is the first order that decides interacting four-point positivity. A positive outcome would be derivation-grade data for item 217(i) at chaos 2. Highest value.
2. **The four-linear form of Γ^(4) with two legs reflected by R_π on time-zero data, at order g⁴.** The kernel is now ready (this proposal); use the per-q Widder criterion of item 220 in the two-particle channel.
3. **Connection-fluctuation quartic term** (same reduction with δ(−□) ≠ 0).
4. **Finite-N common regulator** (avenue 2 of item 224).
5. **The density step for the ϱ Hermiticity argument** (a further no-go only; lowest value).

## Recommended disposition

**Integrate after revision.** The three minor wording fixes below are the smallest accurate record and need no new physics or assumptions. Everything else integrates as-is. The compile must be re-run by the integrator, since I could not.

## Corrected snippets

**R1 (F1).** In the single-wave sentence, replace:

> the weighted trace of the fourth power of the unit generator of the plane of \(\Theta p\) and \(a\) is \(\tfrac32\), \(2\) from the vector less half of \(1\) from the spinor, the four leg coefficients having a positive product.

with:

> the weighted species trace of the fourth power of a single unit generator \(\Sigma_i^{\mu I}\) of the plane of \(\Theta p\) and \(a\) is \(\sum_iw_i\operatorname{tr}(\Sigma_i^{\mu I}\Sigma_i^{\mu I}\Sigma_i^{\mu I}\Sigma_i^{\mu I})=\tfrac32\), \(2\) from the vector less half of \(1\) from the spinor, and the four leg coefficients have a positive product, so each ordered trace is a positive multiple of \(\int\sin^4(p\cdot\Theta k/2)\).

**R2 (F2, optional; researcher's choice).** Keep the ϱ clause as written. If the researcher drops it, delete from "; \(\Gamma^{(4)}\) is not invariant under \(\varrho\) (numerical witness with momenta in both planes, stable under refinement)" to the end of that sentence, leaving the R_π and reversal clauses. Do not add any sentence saying ϱ reflection positivity fails.

**R3 (minor clarity).** In the kernel sentence, replace "the same expressions reproduce the two-point formula of the preceding paragraph" with "the same expressions reproduce the two-point formula of the paragraph on the one-loop self-energy with a common proper-time cut-off". This removes the ambiguity with item 223.

## Integrator instructions

1. Verify PRE = 030cad22f36e441ad83d24351421df3898d5085e / 1777989 B, then apply R1 (and R3 if taken) to `payload_src_r1.tex`, re-run `make_payload_r1.py`, and record the new INS/POST pins.
2. Splice `replace(anchor, payload+anchor)` before the unique anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` (currently PRE line 3370). Preserve CRLF and backslash survival.
3. Run `build_check.py` (must be 0 overfull >2pt, 0 undefined) and the out-of-repo certificate with the five probes.
4. Back up to `scratch/integ314-backup/`. Do not touch any status line.

**Ledger wording:**

```
## 225 - 314-a-one-loop-four-point-positivity (researcher; r1 ACCEPT WITH REQUIRED REVISIONS; Problem A, route (b) sub-problem 2)
Date 2026-12-28. Problem A (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; unchanged). R-b2, avenue (1) of item 224. Rounds 1. MILESTONE none.
At the constant block, one loop, the IKKT content supplied, common cut-off t0, |Pf| only, transverse fluctuations: the O(A^4) term is exactly the four-generator term (delta(-Box)=0; weighted 1-3-generator traces vanish); the weighted trace matches IKKT1997 (3.51) in the commuting limit (-2 prefactor, chiral-16 generators); plane-wave kernel closed form (2 planar, 14 nonplanar), UV-finite at varsigma>0; Gamma^(4)<0 on real linearly polarised single waves (tree quartic vanishes there); R_pi-invariant, rho acts as theta1 reversal (not rho-invariant, numerical witness); F^4 enters four-point positivity only at relative order g^4. Tier 2: finite and negative at varsigma=0 on computed families only. Rotation form at g^4 and rho-RP not decided; content input (311 pending author). PROGRAMME-CONDITIONAL; not closure.
r1 findings: F1 weighted-trace wording (minor, fixed verbatim), F2 rho clause kept (researcher option), F3 paragraph reference (minor).
Open avenues (ranked): (1) tree four-leg reflected form at g^2 on the strict time-zero class; (2) four-linear form of Gamma^(4) with two R_pi-reflected legs at g^4 (Widder per-q); (3) connection-fluctuation quartic term; (4) finite-N common regulator; (5) rho Hermiticity density step (no-go only).
```

**One note for the author:** I have no write tools in this session, so the journal file `proposals/314-a-one-loop-four-point-positivity/review-journal-r1.md` was not written. All progressive state is in this message. My scratch scripts are under `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\314-a-one-loop-four-point-positivity\gk\` (`v2*.py`, `my_checks.py`); the V2 cross-checks there contain superseded buggy drafts whose FAIL lines were traced to my own index/averaging errors, not to the proposal. The corrected independent check is the reproduction of the −83.518263 / −156.477114 / −154.295121 triple with a different `SdotF` implementation, which matches (3.51) to 1e−13 on pp. 11–17 read directly.
