# Proposal 346-state-of-gaussian-action-about-x, round 2

Gatekeeper verdict on round 1: **ACCEPT WITH REQUIRED REVISIONS** | MILESTONE: none | FLAGS:
RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1. The package core (R1–R5: exact reduction,
ε-polynomial structure, plane-wave data and state recursion, covariance mechanism,
gauge-variation identity) was found sound and independently verified twice (pack 194/194;
gatekeeper 62/62 on off-default witnesses). Round 1 failed only on one false payload clause
and two record-only items; the mathematics is carried forward unchanged.

Round 2 changes exactly three things and re-derives nothing:

| # | Finding | Where | Action taken in round 2 |
|---|---------|-------|-------------------------|
| F1 | **MAJOR (blocking for integration as-is; correction is text-only)** | `payload_src_346_r1.tex` L28–31: the clause "with the gauge directions in its kernel" attached to the \(P_X\) weighted-Laplacian reduction is FALSE for \(P_X\) (gauge directions lie in the kernel of the recorded \(S_2\) operator \(D_X\), appH L1365/L2358; on plane waves the middle term acts as \(-L\) there, so \(P_x(T_xu)=L(q)\,T_xu\ne0\)) | **Option (a) taken** (minimal deletion — the gatekeeper's recommended disposition; the RESEARCHER-DECISION is resolved in Decisions Taken 11): the clause is deleted; the true first clause (\(P_X\) = weighted Laplacian at a Darboux tuple) stays verbatim. The true kernel statement is not lost: it is recorded in the corpus (appH L1365/L2358) and, inside the payload, by the R5 gauge-variation identity ("it vanishes for a Darboux tuple"), which is untouched. The edit is performed by `apply_346_r2_payload_edit.py` (35 checks, every control fired; content equivalence proved by whitespace-normalized equality with the clause deleted, X2d). The payload is regenerated (`make_payload_346_r2.py`: guards CLEAN, all 22 kit controls plus a new `false-kernel-clause` control FIRED — the r1 payload's only guard failure is exactly the false clause), the compile certificate is re-run for the new POST (`CERT PASS`), and the refutation premise is independently confirmed by a new script (`verify_346_r2_kernel_clause.py`, 23/23 PASS, reproducing the review's concrete numbers exactly). The corrected sentence is quoted under Proposed changes. |
| F2 | MINOR (record-only) | `verify_346_r1.py` L179 comment "random rational profiles, degree <= 3" vs the code at L184 (`for deg in range(0, 3)`, i.e. degree ≤ 2); the proposal body (r1 L286–287) correctly says ≤ 2 | `verify_346_r2.py` is a byte-copy of `verify_346_r1.py` with exactly this one comment fixed (L179 is the only differing line; both hashes recorded under Verification scripts). The code is unchanged, so the mathematics is unchanged: the pack was re-run and passes in full — 194/194 PASS, exit 0 — and its output is byte-identical to `output_verify_346_r1.txt` (sha1 `a61a50fb…` on both sides), as a comment-only change requires. The r1 script is preserved untouched. The residual round-1 strings inside the copy (the L1 header, the L71 usage line, and the L687 banner that prints "verify_346_r1.py") are kept byte-identical per the round-2 dispatch spec ("ONLY the L179 comment fixed") and are recorded here so they are not read as drift; the file's identity is its sha1 and the single-line diff. |
| F3 | MINOR (record-only; verified correct as stated) | proposal-r1 L248 "INS 5,234 B" vs on-disk `payload_src_346_r1.tex` = 5,129 B | The one-line note is added where future byte audits will look (Proposed changes, byte accounting): INS is the CRLF-normalized insertion = on-disk LF source + one CR per LF + the 2-byte trailing blank line; for r1, 5,129 + 103 + 2 = 5,234 B, so the 105 B delta is normalization, not drift. The same note is recorded for the r2 INS: 5,088 + 103 + 2 = 5,193 B. |
| Scan ruling | (not a finding; escalation recorded) | protocol 3(a) full-scan debt pinned at ordinal 238 is UNDISCHARGED; this package would be the fifth integration since the pin | No researcher action is available: the scan-mechanism question is an open author/orchestrator question preserved by the 2026-12-31 rescission record (ledger L11190–11200). Acknowledged here so this package carries the same debt on the record with the same disclosure: **digest + targeted reads only; no full scan was performed in round 2.** |

Nothing else changes. The mathematics, the derivation, the formal caveats, the scope
paragraph, the closing sentences and the claim classification are carried forward from round 1
(whose core the verdict accepted). **Problem A stays `Status: OPEN. Priority: CRITICAL PATH
for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`** Nothing is closed; no
identification with \(H_D\) or \(U_{\mathrm{ent}}\) is made or implied; `ass:dictionary` is
not derived; spacetime remains emergent.

## Result

Round 1 established the following five exact results for the state data of the Gaussian
action about the dressed coordinates \(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\) —
its kernel \(Q_X\) — in the constant-\(\theta_0\) Darboux class (Euclidean section, constant
nondegenerate \(\theta_0\), diagonal weights \(w\), background gauge term about \(X\) with
weights \(w\) and \(\xi=1\), fluctuations as symbols in the Weyl calculus of the constant
block \(x\)), to second order in \(\epsilon\) together with an all-orders recursion. All five
are unchanged in round 2 (the correction is text-only; the mathematics was accepted and
re-verified):

- **(R1) Exact reduction.** The gauge-fixed Gaussian operator
  \(P_X=Q_X^{-1}\) about \(X\), obtained from the recorded \(S_2\) by removing the middle
  term with the background gauge term, has the exact form
  \(P_Xa_k=\sum_lw_l([X_l,[X_l,a_k]]-2[c^{lk},a_l])\) with
  \(c^{lk}=[X_l,X_k]-\mathrm i\theta_0^{lk}\mathbf 1\); the central part of
  \([X_l,X_k]\) drops from the commutator. For a Darboux tuple \(c^{lk}=0\) and \(P_X\) is
  the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\). (Round 2: this is now the exact
  content of the payload sentence — the false kernel gloss is deleted; the gauge directions
  lie in the kernel of the recorded \(S_2\) operator \(D_X\), appH L1365/L2358, not of
  \(P_X\).)
- **(R2) Exact \(\epsilon\)-polynomial structure.** Since \(X\) is linear in \(\epsilon\),
  \(P_X=P_0+\epsilon P_1+\epsilon^2P_2\) exactly (\(P_3{+}\equiv0\)), with the
  commutator-defect decomposition
  \(c^{lk}=\mathrm i\epsilon(z^{lk}-z^{kl})+\epsilon^2[a^l,a^k]_\star\),
  \(z^{lk}=(\theta_0\partial a^k)^l\), and the sandwich identity
  \(z^{lk}-z^{kl}=(\theta_0^{T}F\theta_0)^{lk}\), \(F=dA\). The first-order operator
  \(P_1\) is the Laplacian cross term plus a field-strength potential
  \(-2\mathrm i\sum_lw_l[(\theta_0^{T}F\theta_0)^{lk},\cdot]_\star\) built from the same
  \(K\)-sandwich as the recorded selection tensor \(K_w\); \(P_2\) is explicit.
- **(R3) Plane-wave data and state recursion.** \(\mathrm{ad}_{y^l}e^{\mathrm
  i k\cdot y}=p_l e^{\mathrm i k\cdot y}\), \(p=-\theta_0k\), so \(P_0\) acts as
  multiplication by \(L(k)=\sum_lp_l^2=k^{T}K_wk\); and
  \(Q_X=\sum_{n\ge0}\epsilon^nQ_n\) with \(Q_0=P_0^{-1}=L^{-1}\) on plane waves obeys
  \(Q_n=-Q_0(P_1Q_{n-1}+P_2Q_{n-2})\), \(Q_{<0}=0\), with explicit \(Q_1\), \(Q_2\);
  \(P_XQ_X=1\) holds through the computed order.
- **(R4) Exact covariance.** Each term of \(P_X\) intertwines \(\mathrm{Ad}_U\), so
  \(P_{UXU^*}\circ\mathrm{Ad}_U=\mathrm{Ad}_U\circ P_X\) and hence
  \(Q_{UXU^*}=\mathrm{Ad}_UQ_X\mathrm{Ad}_U^*\) — the recorded covariance, now with a
  term-by-term mechanism.
- **(R5) Exact gauge-variation / off-shell identity.** For the recorded \(S_2\) operator
  \(D_X\) and the gauge direction \((T_Xu)_l=[X_l,u]\),
  \((D_XT_Xu)_k=\sum_lw_l([X_l,[c^{lk},u]]-[c^{lk},[X_l,u]])\), a pure Jacobi identity
  with the central part dropped: it vanishes for a Darboux tuple and is \(O(\epsilon)\) for
  a dressed \(X\) with \(F\ne0\). (This sentence — untouched by the correction — is exactly
  the true kernel record: on a Darboux tuple \(D_X\) annihilates the gauge directions.)

Every statement is a **formal** power-series / operator identity on the polynomial symbol
class. No existence, convergence, positivity or self-adjointness of \(Q_X\) or \(P_X\) is
established; the overall kinetic sign is the recorded datum (appH L4185), not rederived.
This is derivation-grade formal data for the **state ingredient** of route-(b) sub-problem 1
of Problem A; it is **not** the state clause itself.

**Round-2 additions (text/record only, no new physics):**

- The corrected payload (option (a)): the false clause deleted, everything else
  content-identical to round 1 (whitespace-normalized equality proved by the edit script,
  X2d; backslash-command delta empty, X6a). New pins: INS 5,193 B sha1
  `37dff58c969233d5f9d9d4f6c212fd7da9351dbe`; POST 1,859,491 B sha1
  `c83805d5152d5c2c58ecc1c6548cef8b57923af5`; compile certificate CERT PASS for the new
  POST (0 Overfull above 2pt, both probes found, `git diff --check` clean).
- An independent confirmation of the Finding-1 premise, filling the test gap the review
  named ("the pack does not test this clause"): `verify_346_r2_kernel_clause.py`, 23/23
  PASS — on the review's own witness (2D, \(\theta_0^{01}=1\), Darboux tuple \(X=y\),
  \(u=(y^0)^4\), weights \(\delta\) and \((3,1)\)) it reproduces exactly
  \(T_yu=(0,-4\mathrm i(y^0)^3)\ne0\), \(D_y(T_yu)=0\) (the true record), and
  \(P_y(T_yu)=(0,24\mathrm i y^0)\ne0\) (the refutation), with the Darboux first clause
  (\(c^{lk}=0\), \(P_y\) = weighted Laplacian) confirmed and four teeth firing.

## Target and status

- **Problem.** The state of the Gaussian action about the dressed coordinates \(X\) — the
  kernel \(Q_X\) — the state clause of route-(b) sub-problem 1 of Problem A. Avenue 1 of
  the five ranked avenues in the 345 gatekeeper review (its own "most promising", and the
  gating upstream item for sub-problem 1); frontier edge
  `A.beyond-first-order-algebra-all-orders`, chain 4, `rank_post345` 1.
- **Current status (re-derived from the live sources, hard-rule-1 duty).** Problem A ledger
  label, `chapters/appH-microscopic-proofs.tex` L12–24 (the `Status: OPEN` line at L16):
  **OPEN**; **CRITICAL PATH** for the matrix-derived label; completion **PROGRAMME
  CONDITIONAL**. Chapter 17 (`chapters/ch17-agenda.tex` L688–693, L721–723,
  `sec:ch17-done`) does not place A and E in the sequenced list and requires all
  critical-path problems DERIVED for the "Completed infrared derivation (matrix-derived)"
  label. The current critical-path set at the full-GR / matrix-derived scope is A, B, C, D1,
  E, F, G-derived, N (CLAUDE.md hard rule 1; H, I, J optional in their stated scopes).
  **No discrepancy** between the designated target and the current sources was found; the
  target is genuinely open and gating.
- **Original target.** Missing-step block, appH L4152–4182; route-(b) sub-problem 1 at
  L4162–4164: "constructing that algebra on nonconstant backgrounds, with its slice,
  canonical momenta, **state** and centre". The state clause is one of four ingredients
  (slice, momenta, state, centre); the slice and momenta-type data were delivered by the
  340–345 chain, the electric centre and the Presentation-A algebra remain open, and the
  state was excluded from every first-order scope clause (L2296, L2333, L2930, L3627,
  L4144).
- **Dependencies.** Consumes the recorded \(S_2\) (L1359–1363), the gauge-term
  cancellation (L1366, L2341), the kernel record \(Q_X\) (L2451), the gauge term of the
  kernel and plane-wave data (L2577–2584), \(K_w\) (L2488), the first-order commutator
  record (L2259) and the Darboux-tuple definition (L2225). Gates: the error-controlled
  identification sub-problem (L4164–4169) and, through sub-problem 1, the route-(b)
  re-derivation of the other critical-path chains without `ass:dictionary`.
- **Classification.** PROGRAMME-CONDITIONAL. The package supplies formal data to a missing
  step; it derives no critical-path target and closes no missing step. The round-2
  correction changes no classification. It is **not** DERIVED.
- **Integration ordinal if accepted: 243** — re-confirmed live this round against
  `reports/ledger.md` (345 record: "Next free ledger ordinal 243"; the live by-slug series,
  not the superseded ordinal series above it).

## Source reading

**digest + targeted reads; no full scan** (consistent with the review's scan ruling; the
protocol-3(a) debt is acknowledged in the findings table). Digest compact, DIGEST CURRENT,
`dirty-chapters: yes` (the uncommitted 344 + 345 integrations awaiting the author commit —
working-tree files read directly). Read in full this round: `review-r1.md` (the verdict,
findings, scan ruling, corrected snippets, recommended disposition); `proposal-r1.md` (the
full round-1 package); `payload_src_346_r1.tex` (full, incl. the false clause at L28–31);
`make_payload_346_r1.py` (full); `verify_346_r1.py` (header, L160–204 around the L179
comment and the L184 code, tail); `output_payload_346_r1.txt`, `output_cert_346_r1.txt`
(full); `output_verify_346_r1.txt` (head/tail); live `chapters/appH-microscopic-proofs.tex`
L1350–1374 (S₂ record L1359–1363, gauge-direction record L1365, gauge-term cancellation
L1366), L2335–2414 (weights paragraph: cancellation L2341, Darboux kernel record L2358;
Faddeev–Popov paragraph: \(D_X\) L2386, positivity L2402, det′ L2404–2408, off-shell record
L2409–2410), L2573–2627 (plane-wave data L2580–2584 with \(\mathsf D_x=L\Pi\) L2582,
off-shell note L2619), L4130–4189 (345 paragraph tail incl. the boundedness sentence
L4141–4150, Missing-step block L4152–4182, supply verdicts and kinetic-sign datum
L4184–4185); `scripts/payload_kit.py` (full); the 344 round-2 precedent
(`apply_344_r2_payload_edit.py` full, `make_payload_344_r2.py` header, `proposal-r2.md`
header, r1→r2 payload diff); `reports/ledger.md` (345 record and Counters line);
`scratch/digest.md` status. Live pin re-verified before writing and again by the generator:
`chapters/appH-microscopic-proofs.tex` sha1 `3254a1a4e25bb9b0fe9a03922bc2403126744d1b`,
1,854,298 B, 11,468 CRLF, 0 bare LF, no BOM; the two-line anchor occurs exactly once
(line 4152, preceded by a CRLF blank line); the false clause occurs zero times in the live
tree (the r1 payload was never integrated). The foreign untrusted
`proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was **not** run.

## Research and reasoning

### The class and the calculus (carried from round 1)

The kernel record (L2451) defines \(Q_X\) as the kernel of the Gaussian action about \(X\)
with the background gauge term about \(X\), weights \(w\), \(\xi=1\), in the Weyl calculus
of the constant block \(x\). This package stays in that calculus (not in the calculus of
the selected tuple \(Y\) used by the 340–345 symbol chain — a different layer; the two are
not conflated). The dressed coordinates are \(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}
A_\alpha\), symbol \(\sigma^\mu=y^\mu+\epsilon a^\mu\) with
\(a^\mu=\theta_0^{\mu\alpha}A_\alpha\); \(X\) is linear in \(\epsilon\), so every operator
is an exact polynomial in \(\epsilon\), not merely a formal series.

### The reduction (R1) and its kernel gloss (round-2 correction)

The recorded \(S_2\) (L1359–1363) has the middle term
\(-\sum_lw_l[X_k,[X_l,a_l]]\); the recorded background gauge term
\(\tfrac1{2g^2}\|\sum_lw_l[X_l,a_l]\|^2_{\mathrm{HS}}\) removes it (L1366, L2341). The
remaining operator is \(P_Xa_k=\sum_lw_l([X_l,[X_l,a_k]]-2[[X_l,X_k],a_l])\); writing
\([X_l,X_k]=\mathrm i\theta_0^{lk}\mathbf 1+M_{c^{lk}}\), the central part drops from the
commutator, giving the \(c^{lk}\) form. The cancellation mechanism is the trace-cyclicity
identity \(\mathrm{Tr}([X_k,a_k][X_l,a_l])=-\mathrm{Tr}(a_k[X_k,[X_l,a_l]])\), verified on
random Hermitian matrices (T1b); the overall action sign is the record's convention and is
**not** rederived.

**Why the round-1 clause was false, and why the deletion is the accurate record.** The
kernel property belongs to the recorded \(S_2\) operator \(D\), not to the reduced operator
\(P\). On a Darboux tuple at a plane wave, the Laplacian part
\(\sum_lw_l\,\mathrm{ad}^2_{y^l}\) of \(D\) acts as \(+L(q)=q^{T}K_wq\) on gauge directions
(\(\mathrm{ad}_{y^l}e^{\mathrm i q\cdot y}=p_l e^{\mathrm i q\cdot y}\), \(p=-\theta_0q\),
L2580) while the middle term acts as \(-L(q)\) there, so
\(\mathsf D_x=L\Pi\) annihilates them (\(\Pi p=0\), L2582–2584; corpus records L1365,
L2358). The background gauge term removes exactly that middle term, so the reduced operator
\(P\) — the weighted Laplacian at a Darboux tuple — acts as \(+L(q)\ne0\) on the gauge
directions: it does **not** annihilate them. The kernel structure of the gauge-fixed
determinant is implemented elsewhere in the corpus: \(\mathsf D_x=L\Pi\) with det′ on the
complement of \(\operatorname{range}T_X\) (L2404–2408). The round-1 payload attached the
\(D\)-kernel property to \(P_X\); the round-2 record deletes the clause (option (a)). The
true statement is preserved twice over: in the corpus (L1365, L2358 — read and quoted in
the review) and, inside the payload itself, by the R5 identity, whose Darboux specialization
"it vanishes for a Darboux tuple" says exactly that \(D_X\) annihilates the gauge
directions. The independent confirmation script reproduces the instance exactly: on the
review's witness, \(D_y(T_yu)=0\) while \(P_y(T_yu)=(0,24\mathrm i y^0)\ne0\), for both
\(w=\delta\) and \(w=(3,1)\); the tooth M1 shows the middle term is precisely what makes the
kernel record true (dropping it turns \(D\) into the weighted Laplacian at Darboux, which
does not annihilate). The first clause — \(P_X=\sum_lw_l\,\mathrm{ad}^2_{X_l}\) at a
Darboux tuple — is true (review C1b; re-confirmed here as K4) and stays.

### The \(\epsilon\)-structure (R2), the state recursion (R3), covariance and off-shell identity (R4, R5) (carried from round 1)

Expanding \(\sigma^\mu=y^\mu+\epsilon a^\mu\): \([X_l,X_k]_\star=\mathrm i\theta_0^{lk}+
\epsilon([y^l,a^k]_\star+[a^l,y^k]_\star)+\epsilon^2[a^l,a^k]_\star\), and by the recorded
first-order identity \([y^\mu,f]_\star=\mathrm i(\theta_0\partial f)^\mu\) (L3713),
\([y^l,a^k]_\star=\mathrm i z^{lk}\) with \(z^{lk}=(\theta_0\partial a^k)^l\); hence
\(c^{lk}=\mathrm i\epsilon(z^{lk}-z^{kl})+\epsilon^2[a^l,a^k]_\star\). The sandwich identity
\(z^{lk}-z^{kl}=(\theta_0^{T}F\theta_0)^{lk}\) was derived by index chain and confirmed
numerically (T2), resolving the transpose/sign convention in favour of the corpus \(K_w\)
sandwich convention (L2488); the \(O(\epsilon)\) potential of \(P_1\) is therefore
\(-2\mathrm i\sum_lw_l[(\theta_0^{T}F\theta_0)^{lk},\cdot]_\star\), a field-strength
potential in the same \(K\)-sandwich tensor class as \(K_w\). \(Q_X=P_X^{-1}\) with
\(P_0\) invertible on plane waves (\(L(k)\ne0\) for \(k\ne0\)) gives the recursion
\(Q_n=-Q_0(P_1Q_{n-1}+P_2Q_{n-2})\), the \(\epsilon\)-collection of \(P_XQ_X=1\), verified
on concrete matrices through \(O(\epsilon^5)\) (T3b); convergence is **not** claimed (the
corpus takes \(Q_X\) as an input kernel, L2451/L2500). R4 and R5 are exact algebraic
identities verified on random Hermitian matrices with **no** Darboux assumption (T4, T5):
the covariance uses rational Givens rotations so \(UU^{T}=I\) holds in exact rational
arithmetic; the gauge-variation identity is pure Jacobi with the central part dropped, and
its \(c^{lk}\)-data is exactly the off-shell defect (vanishing for Darboux tuples,
\(O(\epsilon)\) for dressed \(X\) with \(F\ne0\)).

### Comparison with the original target (carried from round 1)

Sub-problem 1 asks for the algebra "with its slice, canonical momenta, state and centre".
This package delivers the **state** ingredient's formal kernel data (R1–R5). It does
**not** assemble the algebra, does **not** perform the identification, does **not**
construct the state prepared by the background dynamics (a distinct object), and does
**not** extend the electric centre. The 345 boundedness sentence (L4144) is **not**
contradicted: it scopes the 345 paragraph, and the payload's own scope sentence preserves
all five non-constructions.

### Literature

No external references are cited: the package is an internal corpus derivation. The SME
scout report (`reports/sme-scout-20261229-1113.md`) was weighed in round 1; none of its
routes targets \(Q_X\), so there is no duplication and no literature result is imported.
Round 2 adds no citations.

## Claim classification

- **R1 exact reduction** — established (corpus records L1359–1366, L2341 plus the
  central-part drop; machine-checked T1, T1b). Formal operator identity.
- **R1 kernel gloss (round 1)** — **FALSE, deleted** (review Finding 1; independently
  confirmed this round by `verify_346_r2_kernel_clause.py`: \(P_y\) does not annihilate the
  gauge direction on the witness). The true statements that replace it in the record —
  gauge directions in \(\ker D_X\) (L1365/L2358) and the plane-wave factorization
  \(\mathsf D_x=L\Pi\) (L2582–2584) — are **established corpus records**, re-derived at
  identity level by the gatekeeper (C6/C3mode) and, for the polynomial instance, by the
  round-2 script (K2, K3).
- **R1 first clause (stays)** — established (Darboux \(c^{lk}=0\) and \(P_X\) = weighted
  Laplacian; review C1b; round-2 script K4).
- **R2 \(\epsilon\)-polynomial structure, \(c\)-decomposition, sandwich identity, explicit
  \(P_1,P_2\)** — established (exact for \(X\) linear in \(\epsilon\); machine-checked T2;
  the sandwich sign confirmed numerically).
- **R3 plane-wave data** — established (corpus record L2580–2584 plus T3). **State
  recursion \(Q_n\)** — established as a formal operator recursion (machine-checked T3b);
  convergence **not** claimed (unresolved analytic step).
- **R4 covariance** — established (machine-checked T4, exact rational arithmetic, no
  Darboux assumption); the mechanism behind the recorded covariance L2451.
- **R5 gauge-variation / off-shell identity** — established (machine-checked T5, pure
  Jacobi, no Darboux assumption); quantifies the recorded off-shell character
  L2410/L2619; its Darboux specialization is the true kernel record (round-2 script K2).
- **Formal self-adjointness of \(P_1,P_2\)** — **not claimed in the payload** (dropped in
  round 1 to stay inside the "no self-adjointness" caveat; formal/unverified-by-this-package).
- **Existence / convergence / positivity of \(Q_X,P_X\)** — **not claimed** (unresolved;
  the 345 formal caveat carries over).
- **State prepared by the background dynamics** — **not constructed** (distinct object;
  distinct frontier edge).
- **The state clause / sub-problem 1 / Problem A** — **open**; this package is
  derivation-grade input, not a step of the clause. The round-2 correction closes nothing.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. One new paragraph, spliced **before** the
Problem-A "Missing step." paragraph (the same anchor the 345 payload used), i.e.
immediately after the 345 beyond-first-order paragraph and before the Missing-step block.
No existing sentence is removed or replaced. The payload is the round-2 corrected source
`payload_src_346_r2.tex`; the round-1 payload was never integrated, so the live tree is
unchanged and the PRE pin is the same as in round 1.

**Anchor (quoted exactly, verified to occur once in PRE at line 4152, re-verified live
this round):**

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

**The corrected sentence (Finding 1, option (a)).** The payload window that changes is the
three source lines r1 L30–L32. In `payload_src_346_r2.tex` the corrected block reads:

```latex
The central part of \([X_l,X_k]\) drops from the commutator, so \(c^{lk}\)
carries the noncommutative defect; for a Darboux tuple \(c^{lk}=0\) and \(P_X\)
reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\). Since
\(X\) is linear in \(\epsilon\), \(P_X\) is a polynomial of degree two in
\(\epsilon\), exactly:
```

The review's option-(a) snippet ends at "\(\sum_lw_l\,\mathrm{ad}^2_{X_l}\)."; the
following sentence is the unchanged round-1 continuation, re-wrapped across lines so that
every source line stays within the file's 80-character convention (TeX reflows; the change
is whitespace-only inside that sentence). This is **proved**, not asserted: the edit script
check X2d establishes that the round-2 source is whitespace-normalized-identical to the
round-1 source with the 41-byte clause ", with the gauge directions in its kernel" deleted
and nothing else (teeth X2e/X2f: the normalization distinguishes the two files, and a
clause-restored mutant reproduces the round-1 content exactly). The boundedness and scope
sentences, the R5 sentence, the displays and the closing status line are byte-identical to
round 1.

**What is kept.** The 345 paragraph above the anchor is unchanged; the Missing-step block
below is unchanged; the payload's scope sentence explicitly preserves the 345 boundedness
statement, so no stale passage needs replacement. No other text in the payload changed:
the edit script's backslash-command delta between the round-1 and round-2 sources is
empty (X6a), the generator's escape-survival guard (round-2 source → round-2 CRLF
payload) is clean, the splice arithmetic is exact
(PRE+INS=POST), and the certificate's `git diff --check` is clean.

**Byte accounting** (POST recomputed independently by slicing; PRE+INS=POST):

| quantity | sha1 | bytes | note |
|---|---|---|---|
| PRE  | `3254a1a4e25bb9b0fe9a03922bc2403126744d1b` | 1,854,298 | unchanged from round 1 (the r1 payload was not integrated); 11,468 CRLF; 0 bare LF; no BOM; re-verified live this round |
| INS  | `37dff58c969233d5f9d9d4f6c212fd7da9351dbe` | 5,193 | round-2 payload; 103 CRLF; ends `PROGRAMME CONDITIONAL.\r\n\r\n`. **Finding-3 note:** INS is the CRLF-normalized insertion = on-disk LF source (5,088 B, sha1 `95fdb6c7eca3b43b782b46b027ef0101da208094`) + 103 CR + 2 B trailing blank line (5,088 + 103 + 2 = 5,193); the same convention as round 1 (5,129 + 103 + 2 = 5,234), so an on-disk-vs-INS delta is normalization, not drift |
| POST | `c83805d5152d5c2c58ecc1c6548cef8b57923af5` | 1,859,491 | PRE+INS (1,854,298 + 5,193 = 1,859,491 ✓); recomputed by slicing; anchor moves L4152→L4255; payload at POST L4152–4254 |

Delta against the round-1 pins: INS 5,234 → 5,193 B (−41 B, exactly the deleted clause);
POST 1,859,532 → 1,859,491 B (−41 B). The round-1 certificate (valid only for the old POST
`7501a380…`) is superseded by `output_cert_346_r2.txt` for the new POST.

**No label, scope or status change.** The payload introduces no new label (the single
existing `\ref{ass:dictionary}` only, verified defined at `ch03-matrix-action.tex:362`);
the closing status line is unchanged; the appH label lines are untouched (PRE unchanged);
no scope statement, definition, assumption or completion classification is modified.
**Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME
CONDITIONAL.**

**Integration ordinal if accepted: 243** (re-confirmed against the live ledger Counters
line this round).

## Verification scripts

All under `proposals/346-state-of-gaussian-action-about-x/`. Round-1 artifacts are
preserved untouched (hashes below); round-2 artifacts coexist with them (the 344 r2
precedent).

Round-2 files (new; sha1 as they now stand):

- `apply_346_r2_payload_edit.py` — 10,753 B, sha1
  `5b7ba3e769e8a709a51d1a62f2bc9e92c4a17cb0`. The documented single edit r1 source → r2
  source: pins the r1 source (sha1 `4f2841b3…`, 5,129 B); 35 checks, **all PASS, exit 0**
  (`output_apply_payload_edit_346_r2.txt`, sha1
  `1264964526d00ce9952bfdf2b751d1714183e457`); every assertion ships a positive control
  (X0b/X1c/X2e/X2f/X3a/X3c/X6b); idempotent verify-only mode re-checks the artifact.
  Key checks: X1a OLD unique; X2a byte accounting 5,129 − 213 + 172 = 5,088; X2c slice
  recomputation; **X2d content equivalence** (whitespace-normalized r2 = r1 minus the
  clause); X3b false clause absent; X4f line count unchanged (101); X4g max line ≤ 80;
  X6a backslash-command delta {}.
- `payload_src_346_r2.tex` — 5,088 B, sha1
  `95fdb6c7eca3b43b782b46b027ef0101da208094`, LF (the r1 source's convention; the kit
  normalizes to CRLF at splice time), ASCII, no BOM, 101 LFs, max line 80.
- `make_payload_346_r2.py` — 5,876 B, sha1
  `017a403a76046579a5d903487860cf2337be70e2`. Same structure as the r1 generator plus the
  round-2 `false-kernel-clause` guard whose positive control FIRES on the r1 payload (the
  r1 payload's only guard failure under the round-2 config is exactly that clause; the r2
  payload is fully clean). Run output (`output_payload_346_r2.txt`, sha1
  `f7d9fe678457d15867fd07e425f5cbc61748e99e`): `GENERATE OK`; `payload guards: CLEAN`;
  `SELFTEST PASS` (23 controls); all 22 kit `CTRL-*` FIRED; `CTRL-FIRED
  false-kernel-clause`; PRE pin OK; escape-survival OK; INS 5,193 B CRLF=103; POST
  `c83805d5…` 1,859,491 B = PRE+INS.
- `appH-spliced-346-r2.tex` — 1,859,491 B, sha1
  `c83805d5152d5c2c58ecc1c6548cef8b57923af5` (the certificate target; stable across
  generator re-runs).
- `output_cert_346_r2.txt` — 726 B, sha1
  `149f5cb592d5657091880f78a82f0b287c8eb97e`. Out-of-repo compile certificate for the NEW
  POST: **CERT PASS**; replacement sha1 `c83805d5…` (1,859,491 B); rc=[0,0,0,0]; 0
  undefined citations/references/multiply-defined; 0 bibtex warnings; Overfull hbox total
  1 / **> 2.0pt: 0** / max 0.245pt (the pre-existing baseline box, unchanged); 726 pages;
  probes `field-strength potential` 1, `term-by-term mechanism` 1; `git diff --check`
  rc=0; trailing-space control FIRED; scratch trees removed.
- `verify_346_r2.py` — 31,350 B, sha1
  `4a1e4a77457c285c9307917e4b92a16487ec51f7`. Byte-copy of `verify_346_r1.py` with ONLY
  the L179 comment fixed ("degree <= 3" → "degree <= 2"); L179 is the only differing line
  (verified by line-wise comparison); code unchanged. Re-run: **194 total, 194 PASS, 0
  FAIL**, `ALL CHECKS PASS`, exit 0 (`output_verify_346_r2.txt`, 218 lines, sha1
  `a61a50fb1f6dd6acbe090e57b5247d837c14bd1e` — byte-identical to `output_verify_346_r1.txt`,
  as a comment-only change requires). The script's own banner prints "verify_346_r1.py"
  (kept per the dispatch spec; see the findings table, F2).
- `verify_346_r2_kernel_clause.py` — 9,824 B, sha1
  `7b97813edc2202ba76cdf5195b47aa32a8f289fe`. New round-2 confirmation of the Finding-1
  premise, filling the test gap the review named. 23 checks, **all PASS, exit 0**
  (`output_verify_346_r2_kernel_clause.txt`, sha1
  `18033579791c68a2e8aae485fee6a63000a87de2`): S0 star self-tests (corpus L3713
  convention, associativity); K1 \(T_yu=(0,-4\mathrm i(y^0)^3)\ne0\) (review value); K2
  \(D_y(T_yu)=0\) exactly for \(w=\delta\) and \(w=(3,1)\) (the true record); K3
  \(P_y(T_yu)=(0,24\mathrm i y^0)\ne0\) exactly (the refutation, review value); K4 Darboux
  \(c^{lk}=0\) and \(P_y\) = weighted Laplacian (the clause that stays); teeth K1c, M1
  (middle term essential), M2 (wrong sign distinguished), M3 (clause-restored reading
  contradicted). Exact Moyal star product, terminating series, no repo imports; ≈20 s.

Round-1 files (hash-pinned in `review-r1.md`; verified byte-unchanged this round):
`proposal-r1.md` (`1af0c907…`), `review-r1.md` (`26a665ed…`), `verify_346_r1.py`
(`f65875bb…`), `payload_src_346_r1.tex` (`4f2841b3…`), `make_payload_346_r1.py`
(`f08ee885…`), `output_verify_346_r1.txt` (`a61a50fb…`), `output_payload_346_r1.txt`
(`5ee173e2…`), `output_cert_346_r1.txt` (`b933a6c4…`), `appH-spliced-346-r1.tex`
(`7501a380…`).

**Reproduction pack** (re-run commands and expected invariant outputs; from the repository
root):

```
# 1. mathematical checks (~78 s; sympy 1.14) -- mathematics unchanged from round 1
python -u -I proposals/346-state-of-gaussian-action-about-x/verify_346_r2.py
#   expect: "checks: 194 total, 194 PASS, 0 FAIL"; "ALL CHECKS PASS"; exit 0;
#   output byte-identical to output_verify_346_r1.txt (sha1 a61a50fb... both sides)
#   invariants: T1 "D + gauge-Hessian = reduced P_X"; T2 "P_X = P_0+eps P_1+eps^2 P_2,
#   P_3+=0" and sandwich "z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk}"; T3 "P_0 e^{ik.y}
#   = L(k) e^{ik.y}"; T3b "P_X Q_X = 1 + O(eps^5)"; T4 covariance; T5 gauge-variation;
#   every [tooth] FIRES

# 1b. round-2 kernel-clause confirmation (~20 s) -- the Finding-1 premise
python -u -I proposals/346-state-of-gaussian-action-about-x/verify_346_r2_kernel_clause.py
#   expect: "checks: 23 total, 23 PASS, 0 FAIL"; "ALL CHECKS PASS"; exit 0
#   invariants: T_y u = (0,-4i y0^3); D_y(T_y u) = 0; P_y(T_y u) = (0,24i y0) != 0;
#   c^{lk} = 0; P_y = weighted Laplacian; teeth K1c/M1/M2/M3 hold

# 2. payload edit surgery (idempotent; verify-only mode re-checks the artifact on disk)
python -I proposals/346-state-of-gaussian-action-about-x/apply_346_r2_payload_edit.py
#   expect: "ALL CHECKS PASS (35 checks)"; "EXIT 0"
#   pins: r1 sha1 4f2841b3... 5129 B; r2 sha1 95fdb6c7... 5088 B; X2d content equivalence

# 3. payload build + guards (from the repository root)
python -I proposals/346-state-of-gaussian-action-about-x/make_payload_346_r2.py
#   expect: "GENERATE OK"; "payload guards: CLEAN"; all CTRL-* FIRED incl.
#   CTRL-FIRED false-kernel-clause; PRE sha1 3254a1a4... 1854298 B;
#   INS 5193 B CRLF=103 sha1 37dff58c...; POST = PRE+INS = 1859491 B sha1 c83805d5...

# 4. out-of-repo compile certificate (scratch OUTSIDE the repo; a few minutes)
python -I scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appH-microscopic-proofs.tex=proposals/346-state-of-gaussian-action-about-x/appH-spliced-346-r2.tex \
  --probe "field-strength potential" --probe "term-by-term mechanism"
#   expect: "CERT PASS"; Overfull > 2.0pt: 0; both probes >= 1; git diff --check rc=0
```

## Decisions Taken

1–10 are carried from round 1 unchanged (class; reduction sign not rederived; symbol
calculus of the constant block; sandwich convention; self-adjointness dropped; T5b relabelled;
random profiles capped at degree 2; Givens covariance unitary; integration ordinal 243; no
label/scope/core change). Round-2 decisions:

11. **Finding 1 — option (a) taken (minimal deletion; the RESEARCHER-DECISION).** The false
    clause is deleted and nothing replaces it. Reasons: (i) CLAUDE.md's minimal-change rule
    ("a change must be the smallest text that accurately records the result") — option (a)
    is a pure 41-byte deletion with no new text, no new claim and no new inline math, hence
    the smallest possible audit surface (a single-substring surgery whose content
    equivalence is machine-proved); (ii) the true kernel statement is already carried
    twice — in the corpus (appH L1365/L2358) and, inside the same paragraph three sentences
    later, by the payload's own R5 identity ("it vanishes for a Darboux tuple"), which says
    exactly that \(D_X\) annihilates the gauge directions — so option (b) would restate
    within one paragraph what the paragraph already records exactly; (iii) right-margin
    discipline: (a) strictly shortens the affected lines, while (b) would add inline math
    (\(S_2\), \(D_X\)) mid-sentence — safe but unnecessary; (iv) the gatekeeper's
    recommended disposition names (a) as the smallest accurate record. **Rejected
    alternative (b)** (re-anchor the clause to the true \(D_X\) record): mathematically
    accurate — a restatement of appH L2358 and of the payload's own R5 — and it would be
    the right choice if the paragraph had to carry the kernel statement standalone without
    the R5 sentence; it does not, and (b) adds text where deletion suffices. Both options
    keep the boundedness and scope sentences unchanged, introduce no new label, no new
    physics and no new assumption, as the review stated.
12. **Reflow policy for the edit window.** The deletion re-wraps the three source lines
    r1 L30–L32 so every source line stays within the file's 80-character convention (the
    un-reflowed merge would have produced a 115-character line). The rewrap is proved
    content-free by whitespace-normalized equality with the clause deleted (X2d) plus teeth
    (X2e/X2f); the backslash-command delta is empty (X6a) and the line count is unchanged
    (X4f). No inline math body is split (X4i/X5c).
13. **`verify_346_r2.py` follows the dispatch spec literally**: ONLY the L179 comment
    fixed. The residual round-1 strings (L1 header, L71 usage line, L687 banner) are kept
    byte-identical and documented (findings table F2), so the r1↔r2 diff is exactly one
    line. Rejected: also renaming the banner (would deviate from the spec's "ONLY" and
    enlarge the diff the gatekeeper must reconcile; the file's identity is its sha1 and
    the single-line diff, both recorded).
14. **Source EOL convention.** `payload_src_346_r2.tex` stays LF, exactly like the pinned
    round-1 source (review-r1 Finding 3 records the r1 source as LF without objection; the
    surgery chain reads r1 bytes and writes r2 bytes in the same convention). The CRLF
    requirement applies to the payload that enters the manuscript: `to_crlf_payload`
    produces it (INS CRLF=103, reported by the generator), and the certificate verifies the
    CRLF spliced file end-to-end.
15. **New `false-kernel-clause` guard with a live positive control.** The kit's control set
    does not mutate for `extra_forbidden`, so the generator adds its own control per the
    item-117 vacuous-guard lesson: the same config must flag the round-1 payload, whose
    only guard failure is then exactly the clause (`['false-kernel-clause']`), while the
    round-2 payload is fully clean. An earlier generator run that called `pk.guards` before
    `check_payload` initialized the label set printed a spurious `label:ass:dictionary`
    artifact in the control line; the generator was corrected to initialize
    `cfg.labels = pk.chapter_labels()` before the control call, and the final persisted
    output (`output_payload_346_r2.txt`) is from the corrected run (the splice bytes are
    identical across both runs, sha1 `c83805d5…`).
16. **New confirmation script.** `verify_346_r2_kernel_clause.py` fills the test gap the
    review named ("the pack does not test this clause") on the review's own witness, and
    re-confirms the clause that stays (K4). It is an independent script (no imports from
    the r1 pack), exact polynomial arithmetic, ≈20 s.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Round 2 changes one false clause (text-only,
blocking for integration as-is per the verdict) and two record-only items; it establishes no
new mathematical result beyond the confirmation script's reproduction of the review's own
refutation numbers. The package remains derivation-grade input (formal state-ingredient
data) to sub-problem 1 of route (b): it delivers no critical-path target, closes no missing
step, changes no core definition, and touches no status label. The gatekeeper decides.

## Status-label recommendation

**None.** Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, completion
PROGRAMME CONDITIONAL — exactly as the payload's closing line records, as the ledger label
(appH L16) states, and as Chapter 17 (`sec:ch17-done`) requires. The current critical-path
set re-derived from the agenda and ledger is A, B, C, D1, E, F, G-derived, N; no affected
label changes. No ledger or Chapter 17 entry is touched.

## Author decision needed

**None.** The package is entirely within the researcher role: the round-2 change deletes one
false clause from an unintegrated payload, adds no definition, assumption, scope statement or
status passage, and makes no critical-path dependency optional. (The protocol-3(a)
full-scan-mechanism question noted in the review's scan ruling is an existing author/
orchestrator question, preserved by the 2026-12-31 rescission record; this package raises
no new author decision and takes no position on it.)

## Remaining open step

To close the **state clause** of route-(b) sub-problem 1 (and ultimately Problem A), in
dependency order (unchanged from round 1; the correction closes none of them):

1. **Assemble the Presentation-A algebra** on nonconstant backgrounds (the algebra of which
   the state is one ingredient): the slice, momenta and centre data of the 340–345 chain
   together with the state data of this package.
2. **The error-controlled identification** (Missing-step L4164–4169): identify the algebraic
   inclusion generated by \(K_0\) (or \([\hat X,\Phi]\)) with \(H_D\) of a causal diamond or
   with \(U_{\mathrm{ent}}[I(A:B)]\), for the general (non-quadratic) matrix model before
   the composite metric is defined.
3. **The prepared-state identification** (distinct frontier edge
   `A.route-b.lifted-versus-prepared-state-identification`).
4. **Analytic completion of \(Q_X\)**: existence, convergence and positivity of the
   resolvent series (the formal caveat).
5. **`ass:dictionary` itself** (route (a)) — independent of this package; the kinetic-sign
   datum (L4185) remains a datum.

## Special instructions for the gatekeeper

- **Scope limits.** The round-2 change is text-only: one clause deleted from an unintegrated
  payload, one script comment fixed, one byte-accounting note added. The mathematics is the
  accepted round-1 core, unchanged (the re-run pack output is byte-identical to round 1).
  The payload still claims only formal operator identities on the polynomial symbol class:
  no existence, convergence, positivity or self-adjointness of \(Q_X\) or \(P_X\); no
  rederivation of the kinetic-sign datum (L4185); no Lorentzian section; no construction of
  the prepared state, the electric centre, the Presentation-A algebra, the bare cut, or the
  identification.
- **What must not be asserted.** That the state clause is "constructed" or that Problem A
  advances toward DERIVED; that the prepared state is identified; that \(Q_X\) exists as an
  operator; that the 345 boundedness sentence (L4144) is contradicted. Additionally, in
  round 2: the deleted clause must not reappear in any form (the generator guard + control
  enforce this mechanically); the rewrap inside the edited sentence must not be read as a
  content change (X2d proves whitespace-normalized equality with the clause deleted); the
  verify output's banner "verify_346_r1.py" must not be read as a wrong-file run (the r2
  script's sha1 and the single-line diff are recorded; the output is byte-identical to r1's
  by design).
- **What to re-check.**
  (i) The surgery: `apply_346_r2_payload_edit.py` X1a/X2a/X2c (unique target, exact byte
  accounting 5,129 − 213 + 172 = 5,088, slice recomputation) and above all X2d (content
  equivalence) with its teeth X2e/X2f.
  (ii) The false clause is absent from the r2 payload and the r2 spliced file (generator
  guard CLEAN + `false-kernel-clause` control fired on the r1 payload; a direct byte search
  of `payload_src_346_r2.tex` and `appH-spliced-346-r2.tex` for "gauge directions in its
  kernel" must return 0 hits).
  (iii) The byte arithmetic: PRE+INS=POST (1,854,298 + 5,193 = 1,859,491); POST recomputed
  by slicing; anchor unique at PRE L4152 → POST L4255; payload POST L4152–4254.
  (iv) The certificate is for the NEW POST sha1 `c83805d5…` (the r1 certificate `7501a380…`
  is superseded); 0 Overfull above 2pt; both probes; `git diff --check` clean.
  (v) The verify pack: 194/194, exit 0, output byte-identical to r1 (sha1 `a61a50fb…`);
  `verify_346_r2.py` differs from `verify_346_r1.py` in exactly one line (L179).
  (vi) The kernel-clause script reproduces the review's refutation numbers exactly
  (\(T_yu=(0,-4\mathrm i(y^0)^3)\), \(D_y(T_yu)=0\), \(P_y(T_yu)=(0,24\mathrm i y^0)\)) on
  two weight sets, with the middle-term-essentiality tooth M1.
  (vii) Round-1 artifact integrity: all nine r1 files byte-unchanged (hashes listed under
  Verification scripts; re-hashed at the end of this round).
- **Re-run.** The full reproduction pack above (items 1, 1b, 2, 3, 4), in any order except
  that 2 must precede 3 if the artifact is ever regenerated.
- **Not run.** The foreign untrusted
  `proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was not run (as in both
  prior rounds).