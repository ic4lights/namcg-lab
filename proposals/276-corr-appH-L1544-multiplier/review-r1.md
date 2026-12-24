VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
I accept this correction. The multiplier printed at L1544 is wrong whenever \(\mathsf q_2u_1u_2\neq0\). I re-derived the corrected value by hand and checked it with exact arithmetic. The sentence's conclusions (\(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\), "not \(g(u)\)", and the \(X_2,X_3\) clause) still hold. The splice, hashes and compile certificate all reproduce.

## Source reading
Digest + targeted reads. This is not a full scan and none is owed:
- **3(a):** the next one falls at ordinal 192.
- **3(c):** does not apply (reason below).
- **3(d):** the tree is dirty only from the accepted integrations 266–275, and I read the affected passage directly.

Live appH re-hashed: SHA-1 `70babee6fd28fcf71c0a9a5c120b25894546cc88`, 1,557,940 B, which matches the pin. The erroneous text is also in committed `HEAD` (1 match), so this is a merged claim. No files were unreadable.

**Why 3(c) does not apply.** The new clause "with \(u=\zeta-\zeta'=u_1+\mathrm iu_2\) and \(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\)" changes no existing definition, assumption, scope or status passage:
- It gives local notation for a symbol, \(u\), that the paragraph already used without defining.
- It spells out component conventions that already follow from L1097 ("read \(\zeta=\zeta_1+\mathrm i\zeta_2\) as a complex number") and L1337 (\(\mathsf q\) "read as a complex number").
- \(\mathsf q\) itself is still defined at L1337 and is not redefined.

Passages read:
- appH L10–18 (Problem A ledger label);
- L1097;
- L1325–1345 (\(S_2\), \(\mathsf D\), \(\mathfrak K\), \(\mathsf q\), \(\mathcal Y\));
- L1520–1548, the full paragraph containing L1544;
- ch17 L378 and L395;
- review-273-r3 L66–69 and L142;
- `scratch/gk273/scan-attestation-1-of-5.md` F4;
- `MILESTONE.md` triggers.

## Claim under review
**Claim.** At appH L1544, \(g((1+\mathsf q)u)-g(\mathsf qu)\) with \(g(\zeta)=\zeta_1^2\) equals \(u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\), not the printed \(u_1^2(1+2\mathsf q_1)\). The conclusions of the sentence are unchanged.

**Target.** The edit corrects a supporting computation inside a bounded negative in the Problem A ledger. Problem A is quoted verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." (appH L15–16; ch17 L378: "OPEN; CRITICAL PATH for the matrix-derived label."). The edit leaves this status untouched.

## Checks performed

**Hand re-derivation.**
- From L1337, \(\mathsf q=\zeta'/(\zeta-\zeta')\). With \(u=\zeta-\zeta'\) this gives \(\zeta'=\mathsf qu\) and \(\zeta=(1+\mathsf q)u\).
- \(g(\zeta)=\zeta_1^2\) is defined in the sentence itself.
- Under \(\zeta=\zeta_1+\mathrm i\zeta_2\): \((\mathsf qu)_1=\mathsf q_1u_1-\mathsf q_2u_2\) and \(((1+\mathsf q)u)_1=u_1+(\mathsf q_1u_1-\mathsf q_2u_2)\).
- So \(m=(a+b)^2-b^2=a^2+2ab=u_1^2+2u_1(\mathsf q_1u_1-\mathsf q_2u_2)=u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\). The sign is confirmed.
- The kernel of \([M_g,A]\) is \((g(\zeta)-g(\zeta'))A(\zeta,\zeta')\). Pulled back through \(\mathcal Y\), this multiplies \(\psi(u)\mathsf e(\mathsf q)\) by \(m\), so the left side at L1544 is correct.

**Conclusions of the sentence.**
- \(\partial_{\mathsf q_1}m=2u_1^2\not\equiv0\). So \(m\) is not a function of \(u\) alone, which gives \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\).
- \(m-u_1^2=2u_1\operatorname{Re}(\mathsf qu)\not\equiv0\), so the "not \(g(u)\)" clause holds.
- For linear \(g\) (\(\zeta_1\) or \(\zeta_2\)), \(g((1+\mathsf q)u)-g(\mathsf qu)=g(u)\) by linearity of Re and Im. So the \(X_2,X_3\) clause (L1526: \(X_2=-\ell\zeta_1\), \(X_3=-\ell\zeta_2\)) holds.

**My own exact check** (rational complex arithmetic, off-default points, script in the scratchpad):
| Point \((u_1,u_2,\mathsf q_1,\mathsf q_2)\) | Direct \(=\) NEW | OLD |
|---|---|---|
| \((-3/7,\,5/2,\,-2/3,\,-9/4)\) | \(-957/196\) | \(-3/49\) |
| \((2,\,-1/5,\,7,\,3/11)\) | \(3312/55\) | \(60\) |
| \((0,\,1,\,1,\,1)\) | \(0\) | \(0\) (degenerate case) |
| \((1,\,0,\,-5,\,2)\) | \(-9\) | \(-9\) (degenerate case) |

**Reproduction pack**, all re-run:
- `verify_multiplier.py`: ALL CHECKS PASS.
- `make_payload_r1.py`:
  - OLD count 1, at L1544; changed lines [1544].
  - Guards CLEAN; 23 CTRL-FIRED, 0 DEAD.
  - PRE `70babee6…`/1,557,940 B; OLD 44 B; NEW 156 B.
  - POST `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086` / 1,558,052 B (+112 B).
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- **Independent POST:** I rebuilt POST with my own byte literals for OLD and NEW using a plain `replace`. It gives the same SHA-1 and length, and is byte-identical to `appH-spliced-r1.tex`.
- **My out-of-repo cert** (scratchpad `cert276`):
  - rc=[0,0,0,0]; 0 undefined and 0 multiply defined references.
  - Overfull hbox total 0, >2pt 0, max 0.000pt, so the line fits the margin.
  - 635 pages; diff-check control FIRED; CERT PASS.

**Notation conflicts** (grep over appH):
- `u_1`/`u_2` also appear at L2063, 2131, 2180 (basis vectors), L7827 (Duhamel variables) and L8208–8210 (fractions). Each is in a separate paragraph with its own local definition, so there is no conflict.
- \(\mathsf u\) at L1331 is sans-serif and distinct.
- \(\mathsf q_1,\mathsf q_2,\mathsf q_3\) at L1686–1707 denote different complex ratios. This overloading already exists and is paragraph-local. The new clause makes the L1544 meaning explicit, which reduces ambiguity.
- \(g\in G_\pi\) at L1341 is an existing overload of \(g\); the L1544 sentence defines its own \(g\).

**Literature, labels and refs:** none involved.

## Findings
1. **Severity minor (documentation only); location: proposal reproduction pack.** The pack says "CTRL-FIRED x 22". The generator and the recorded `make_payload_r1_out.txt` both print 23 (`html-entity`, `escape-survival` and `old-exactly-once` on top of the kit's 20). This needs no change to the payload. The ledger entry should record 23.

No blocking or major findings.

## Scope of what is established
- **DERIVED (elementary identity):** \(m(u,\mathsf q)=u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\), with the component conventions fixed by L1097.
- **Previously merged claim found false in general:** the printed L1544 equality is exact only on the null set \(\mathsf q_2u_1u_2=0\).
- **Unchanged and still established:** the conclusions of the sentence, and the bounded negative "the calculus does not follow from the transport as a homomorphism" within its class.
- **Problem A:** stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. There is no label change.
- **Milestone:** M3 because a merged paragraph contained an error. It is a record-level correction of a supporting computation, not a load-bearing one.
- **Not addressed here:** the other routed scan findings (F1 Sym^n defect, an AUTHOR-DECISION; F2, F3, F5, F6).

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
1. Re-pin the live `chapters/appH-microscopic-proofs.tex` to SHA-1 `70babee6fd28fcf71c0a9a5c120b25894546cc88`, 1,557,940 B. If it differs, re-verify that OLD still occurs exactly once before splicing.
2. Replace the 44-byte OLD span exactly once (it is at L1544):
   `=u_1^2(1+2\mathsf q_1)\), not \(g(u)=u_1^2\)`
   with the 156-byte NEW span:
   `=u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\), with \(u=\zeta-\zeta'=u_1+\mathrm iu_2\) and \(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\), not \(g(u)=u_1^2\)`
   The simplest safe route is to copy `proposals/276-corr-appH-L1544-multiplier/appH-spliced-r1.tex` over the live file, provided the PRE pin matches.
3. Confirm POST SHA-1 `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086` / 1,558,052 B. CRLF must be preserved and only L1544 may change.
4. Run `python scripts/build_check.py`. It must report 0 undefined and 0 multiply defined references and 0 Overfull \hbox above 2pt.
5. Make no other edits. Do not change labels or status.

## Corrected snippet
None needed. The NEW span above is approved verbatim.

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\276-corr-appH-L1544-multiplier\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\276-corr-appH-L1544-multiplier\appH-spliced-r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex (L1544)
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk276.py (my independent POST and exact check)
