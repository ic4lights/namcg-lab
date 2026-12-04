# Proposal 165-b-nonblock-h2-nonconstant-bg, round 2

Round 2 addresses every finding of `review-r1.md` (verdict ACCEPT WITH REQUIRED REVISIONS,
FLAGS: RESEARCHER-DECISION). The headline mathematics and hypotheses are unchanged from r1:
the gatekeeper re-derived \(J_1=32Q(0)b^2F'(0)/F(0)^3\) independently and exactly, and r2
re-derives it in the rewritten bounded verifier. What changes is (i) the record: the r1
side finding "the fibre identity fails on radial nonconstant block backgrounds" is
retracted as false (finding 1); (ii) the payload: the "same for every Laplace sector"
sentence is replaced by the corrected connection-sector restriction plus a newly derived
scalar-sector clause (finding 2, RESEARCHER-DECISION resolved as option (a)); (iii) the
verification pack: rebuilt bounded, with the inverted checks fixed, an r1 latent bug in the
V5 coefficient pin fixed, complete stored outputs, and fired positive controls throughout
(finding 3); (iv) two disclosures of my own earlier errors: a wrong-index-slot `ricci`
helper (found and corrected this round, old bytes preserved) and a wrong trusted surrogate
for \(R[g_\rho]\) used in interim probes.

## Result

1. **Finding 1 (Blocking) — retraction and corrected record.** The r1 claim that the
   Presentation A fibre identity \(X=-\operatorname{tr}(\mathcal B_\sigma\mathcal B^\sigma)\)
   fails on radial nonconstant block backgrounds is **false and is retracted**. The identity
   holds exactly under the \(G\)-pairing used by the recorded identity: `fiber_165_r2.py` W1
   gives \(\operatorname{simplify}(X+\operatorname{tr}(\mathcal B_\sigma\mathcal B^\sigma))=0\)
   exactly for general undefined \(F(u),b(x^3,x^4)\) (1.3 s), W1n numerically
   \(\le 1.02\mathrm{e}{-15}\) at four asymmetric off-\(\Sigma\) points, and the gatekeeper
   adjudicated the same independently (exact symbolic plus numeric, pairing ratio
   \(-1.0000000\)). The r1 V2 nonvanishing "sign 0" observation compared the
   \(\delta\)-contraction, a different object (W0 records the \(\delta\)-vs-\(G\) pairing
   difference as nonzero, which is exactly why that probe could not decide the sign); the
   r1 V3 residual `Dv3 != 0` was an inverted assertion against a true identity passing
   vacuously on a sympy simplify failure. The r1 classification of that failed-identity
   observation changes from "established (measured residual)" to "not established by this
   pack"; the holding of the identity WITH its sign \(\operatorname{tr}(\mathcal
   B_\sigma\mathcal B^\sigma)=-X\) on these backgrounds is established in THIS r2 pack by
   its own exact symbolic check (W1, general undefined profiles) and numeric point checks
   (W1n/W3/W4), not imported from the review, and the payload never relied on the identity
   (final review, finding 1), which is why the rest of the payload text survives.
   Consequently the validity domain of the recorded
   Presentation A identities extends to the radial nonconstant block class: the scalar
   identity \(\sqrt{|G|}(\tfrac16R_G-E_s)=\tfrac16\rho R[g_\rho]\) holds numerically at
   \(\le 9.44\mathrm{e}{-16}\) (fiber W3, transcendental profiles, 4 points, raw 4D Ricci;
   cross-checked by `ricci_raw_165.py` T2 raw residuals \(\le1.74\mathrm{e}{-17}\)) and the
   full identity \(\sqrt{|G|}\operatorname{tr}(\tfrac16R_G-E)=\tfrac46\rho R[g_\rho]+\rho^2X\)
   at \(\le2.89\mathrm{e}{-15}\) (W4), with fired teeth (W3 \(1/6\to1/5\) leaves min
   residual \(2.53\mathrm{e}{-02}\); W4 dropping \(\rho^2X\) leaves min residual
   \(9.51\mathrm{e}{-01}\)). The conformal law
   \(R_G=\rho^{-1}(R_\rho-3\Box_\rho\ln\rho-\tfrac32|d\ln\rho|_\rho^2)\) holds at
   \(\le8.45\mathrm{e}{-17}\) (T4 raw). **There is no defect at appH L1186 or L3370–75 and
   no PRIOR-CLAIM-ERROR** (my independent checks agree with the gatekeeper's).
2. **Finding 2 (Blocking, RESEARCHER-DECISION) — option (a) taken, extended by one derived
   clause.** The r1 payload sentence was false as written (scalar-sector counterexample:
   coefficient \(-4F'(0)F(0)^{-3}\)). The r2 payload uses the review's "Corrected snippet"
   **verbatim** (final review text: "The coefficient \(-16F'(0)F(0)^{-3}\) of the
   area-density variation \(-2Qb^2\) depends on neither \(Q\) nor the background \(b\) for
   this connection-sector quantity, whereas the comparison weight \(2\kappa_X\)", the
   sentence then continuing unchanged) and adds one derived sentence recording the
   scalar-sector value; per the final review's RESEARCHER-DECISION that mismatch is
   recorded as its own measured statement in appH inside this payload paragraph, i.e.
   next to the anchor paragraph (manuscript record chosen; either choice preserves
   Problem B's OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL label). I
   re-derived the scalar-sector datum independently of the review, exactly on general
   profiles: \(\partial_t[\sqrt{G_\Sigma}E_s]|_0=8Q b^2F'(0)/F(0)^3\)
   (`sector_165_r2.py` S1, two zero-identities with mutability teeth; second independent
   exact path in `verify_165_r2.py` V7/scalar), coefficient pin
   \(J_1[E_s]=(-4F'(0)/F(0)^3)\,\partial_t\sqrt{G_\Sigma}|_0\) cross-multiplied, teeth
   rejecting \(-16\) at general profiles; consistency
   \(\partial_t[b_t^2X]|_\Sigma=0\) exactly (S2, V7/cons) reconciles \(32=4\cdot8\) through
   the exact split \(\operatorname{tr}E_v=4E_s+\operatorname{tr}(\mathcal B_\sigma
   \mathcal B^\sigma)\) (W2, exact general profiles). Profile-class instantiations are
   finite-difference (see the bounded-design note) with teeth.
3. **Verification pack (finding 3) rebuilt bounded and complete.** `verify_165_r2.py`
   fixes the V2 category error (the \(\delta\)-contraction is no longer presented as a test
   of the identity; W0/W1n in the fiber script decide the pairing question correctly),
   replaces the inverted `Dv3 != 0` by numeric point evaluation of \(D_{v3}=0\), and prints
   the complete transcript ending `VERIFY165 PASS  (PASS=49)` with `CONTROLS fired=26
   dead=0` (zero FAIL/DEAD lines, 465 s wall). Runtime is bounded
   by construction (RAW mode for second-derivative transcendental objects; central finite
   differences for the profile class). An r1 latent bug (V5 coefficient pin computed with
   the area variation not \(\Sigma\)-substituted, so the identity could never simplify to
   zero; the check never ran in r1 because the stored output truncates at line 207 before
   V5) is fixed with the substitution and documented in place.
4. **Finding 4 (Minor, final review) — anchor offset.** `pins165_r2.py` now prints the
   LIVE anchor byte offset from the current tree on every run (20 pins; observed: "live
   offset 274573 in live tree sha1 c43583c5 (line 1215)") and states that integration
   re-anchors on the unique text. Discrepancy record: the r1 proposal cited 274573 and
   the final review cited 273370 for the tree it read; on the live sha-pinned tree the
   offset is 274573 — the two values locate the same unique line-1215 text in tree
   states 1203 B apart (other chains integrate ahead of this package); the authoritative
   locator is the text, whose uniqueness and blank-line join the generator and pins
   both assert.
5. **Finding 5 (Minor, final review) — disclosure acknowledged.** The gatekeeper's
   non-completing confirmatory re-checks (direct-component \(\operatorname{tr}E\), probe
   re-runs, \(D_{v3}\) adjudication, quadratic robustness) are recorded as not completed;
   the r1 findings rest on completed exact checks, and r2 adds completed bounded checks
   for the same objects (R5).
6. **Wording notes from the provisional review (applied; not findings of the final
   review).** Record wording now reads: \(\rho_t=Fb(1-t^2Q^2)\) is even in \(t\), the
   first variation vanishes, and \(\partial_t^2\rho|_0=-2\rho_0Q^2\neq0\) (checked
   exactly in V6: `rho2nd + 2*F*B*Q**2` zero-identity; the final review lists
   \(\delta\rho=0\) to all orders with nonzero \(d^2\rho/dt^2|_0\) as established).
   The payload keeps "δρ=0 to all orders in \(t\)"; payload bytes untouched by this
   note. The N134 closed form is kept with an explicit Schouten-convention caveat (V9
   comment and check name); the sign remains unadjudicated by either review round.

**Nothing is closed.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Problem B, edge `B.nonblock-h2-nonconstant-bg` (chain 3): first-order \(\Sigma\)-data about
a nonconstant radial block background along the \(\delta\rho=0\) block-diagonal path.
Current status, from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex`
(Problem B, `\paragraph{Ledger label.}`, lines 655–658), verbatim: "Status: OPEN. Priority:
CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established,
but the stationarity condition for the tensor block is not derived." Chapter 17 (line 121
ff.): "CRITICAL PATH; OPEN... The fixed-algebra first-law identity is established, but not
the required stationarity... Closure requires fixed-volume variations of the tensor
(non-conformal) block from the microscopic action, a specified map \(g^{(0)}\mapsto g\),
and no use of an already-existing metric." DERIVED-vs-PROGRAMME-CONDITIONAL: this package
is a PROGRAMME-CONDITIONAL first-order datum feeding the missing stationarity step; it
supplies no part of \(\delta S_D=0\) and closes nothing. Dependencies unchanged: none of
the other critical-path problems (A, C, D1, E, F, G-derived, N) enter or are affected.
The r1 edge description (`TARGET.md`) is unchanged; the gatekeeper's r1 review confirms the
edge output (headline \(J_1\) and structural facts) is correct within its stated class.

## Source reading

digest + targeted reads. `scripts/make_digest.py --check`: DIGEST CURRENT at dispatch;
`dirty-chapters: yes` handled per CLAUDE.md 3(d) by reading all relied-on passages
directly. Read in full this round: `review-r1.md` (FINAL re-issue: all findings and the
Corrected snippet; the interim text is kept as `review-r1-provisional.md`),
`proposal-r1.md` (items 1–10, classification, F1–F4, payload), `TARGET.md`,
`payload_src_r2.tex`/`insert-r2.tex`, `insert-r1.tex`, `verify_165_r1.py` V5 region (for
the latent-bug record), `chapters/appH-microscopic-proofs.tex` Problem B ledger (655–658),
Presentation A (3318–3382: definitions 3324–3325, scalar identity 3332, full identity
3371), mechanism sentence near 1186, anchor region 1212–1215, and every definition/assumption
the payload cites; `chapters/ch17-agenda.tex` Problem B passage (121–138). `label_index.py`
was not needed (no new labels). Unreadable files: none. No full scan performed and none
due (this package changes no definition, assumption, scope statement or status passage in
the manuscript).

## Research and reasoning

### R1. Headline (unchanged; restated for the record)

Path \(f_t=F(1+tQ(r^2))\), \(b_t=b(1-tQ(r^2))\), \(\rho_t=Fb(1-t^2Q^2)\) exact,
\(\partial_t\sqrt{G_\Sigma}|_0=-2Qb^2\). Exact symbolic arithmetic on the general profiles
gives on \(\Sigma\)
\(\partial_t[\sqrt{G_\Sigma}\operatorname{tr}E]|_0=32Qb^2F'(0)F(0)^{-3}
=(-16F'(0)/F(0)^3)\,\partial_t\sqrt{G_\Sigma}|_0
=8Qb^2(\Box_G\ln\rho)_{(1,2)}|_\Sigma\),
\((\Box_G\ln\rho)_{(1,2)}|_\Sigma=4F'(0)/F(0)^3\). Re-verified r2: V5 headline pin and
coefficient pin (general profiles, mutability teeth fired), V8 box identity, V6 atom
absence, V9 Poisson status, V10 non-exact-invariance. The gatekeeper's r1 independent
derivation (including \(F(0)=F_0\neq1\) and the \(31/32\) tooth) is the external check.

### R2. Fibre identity: what went wrong in r1 and what holds now

The recorded fibre identity pairs each \(\mathcal B^\sigma\) with the metric \(G\): for one
antisymmetric block, \(\operatorname{tr}(J^2)=-2\). r1's V2 contracted with \(\delta\)
instead, and the residual of a wrong pairing is not evidence about the right one; W0
records the nonzero \(\delta\)-vs-\(G\) difference as the control that makes this explicit,
W1 decides the actual identity exactly (general functions), W1n numerically. W2
(\(\operatorname{tr}E_v=4E_s+\operatorname{tr}(\mathcal B_\sigma\mathcal B^\sigma)\), exact
general profiles, 8.6 s, tooth fired) then gives the reduction route of r1 item 8 with the
opposite conclusion: the connection-sector identity follows from the scalar identity plus
the fibre identity, and all three hold on the radial nonconstant class. The scalar identity
holds there numerically with raw 4D curvature at the 40-digit evaluation points (W3,
\(9.44\mathrm{e}{-16}\); T2 in `ricci_raw_165.py`, \(1.74\mathrm{e}{-17}\)); the full
identity and the bounded \(\rho^2X\) term likewise (W4, \(2.89\mathrm{e}{-15}\), drop-\(X\)
tooth \(9.51\mathrm{e}{-01}\)). The r1 observation (items 7(a)/8) is reclassified "not
established by this pack" (final review, finding 1); the corrected claim carries the sign:
\(\operatorname{tr}(\mathcal B_\sigma\mathcal B^\sigma)=-X\). Classification of the
corrected claim: established
(derivation W1/W2 exact; numeric W1n/W3/W4 and the gatekeeper's independent exact checks).
Manuscript impact: none required (the recorded identity is not restricted in the source;
its validity domain simply extends, which is what r1 should have recorded).

### R3. Ricci-helper bug (disclosure; corrected; bounded validator)

While rewriting V3 I cross-checked the scripts' `ric_scalar` against the trusted product
formula \(R_G=-2\Delta_2\ln f/f^2-2\Delta_4\ln b/b^2\) (valid because \(G\) is a true
Riemannian product) and found an \(O(1)\) discrepancy: the helper's `ricci` contraction
used the wrong index slots (\(R_{kj}=c[i][k][j]_{,i}-\dots\)); the validated body is
\(R_{kj}=\partial_ic[j][i][k]-\partial_jc[j][i][i]+c[j][i][k]c[l][l][i]-c[i][l][k]c[l][i][j]\)
with \(c[k][i][j]=\Gamma^i_{jk}\) (derivative slot last). `ricci_valid_165.py` reproduces
both: buggy-vs-trusted and corrected-vs-trusted residuals on the transcendental product
metric at the two asymmetric points (buggy \(4.886\mathrm{e}{-01}\)/\(1.347\mathrm{e}{+00}\)
vs corrected \(5.976\mathrm{e}{-17}\)/\(1.114\mathrm{e}{-16}\); buggy max
\(1.347\mathrm{e}{+00}>10^{-2}\), corrected max \(1.114\mathrm{e}{-16}<10^{-12}\),
40-digit evaluation), plus the two 2D controls (generic non-diagonal 2D block:
conformal surrogate genuinely wrong; conformally flat block: surrogate right). Scope of
invalidation: only r1 Ricci-bearing numeric checks (the V3 residual family and
`probe_165_v3.py`) are affected; the headline \(J_1\), the fibre identity W1/W2, the
Schouten checks V9, and all payload arithmetic use no `ricci` call and stand (the
gatekeeper's own independent Ricci gave the same 1e-16 agreement as the corrected helper).
Pre-fix bytes are preserved: `fiber_165_r2.py.pre-riccifx`, `sector_165_r2.py.pre-riccifx`,
`verify_165_r2.py.pre-riccifx`, sha1s in `riccifx_hashes.txt`
(93e24f4a, b778cd5f, a2c54781). Classification: established identity (corrected helper
validated two ways); disclosure record.

### R4. Trusted-surrogate self-correction (disclosure)

The interim probe that first "failed" the scalar identity used the trusted surrogate
\(R[g_\rho]=-(B/F)\Delta_2\ln f-(F/B)\Delta_4\ln b\), i.e. the Liouville form per block.
That is wrong: \(g_\rho=G/\rho=\mathrm{diag}(f/b,f/b,b/f,b/f)\) is a doubly-warped product,
not a product metric, and the warp cross terms are \(O(1)\) (measured,
\(1.0\)–\(5.9\) at the evaluation points; printed by `ricci_raw_165.py` as
`warp cross = Rraw - surrogate`). With the raw 4D \(R[g_\rho]\) the scalar identity and the
conformal law hold at \(\le1.7\mathrm{e}{-17}\)/\(\le8.5\mathrm{e}{-17}\) (T2/T4). This was
a probe-side error; no manuscript statement relied on it; the corrected probes are stored.

### R5. Bounded verification design (why the r2 numbers are what they are)

`probe_expand` established that `sp.expand` on the raw \(\Box_G\) of these transcendental
pairs (division by \(\sqrt{|G|}=\rho^2\)) does not terminate (>100 s, rc=124), and this
round established the same for `sp.simplify`/`sp.diff` combinations on trig-profile
second-derivative objects (two independent multi-minute stalls). Design: RAW (identity)
mode for every second-derivative transcendental object (curvature scalars, \(\mathcal X\),
\(E_s\), \(\operatorname{tr}E_v\) on explicit profiles), evaluated numerically
(mpmath, dps 30–40, thresholds \(<10^{-6}\) curvature / \(<10^{-12}\) first-order, teeth
\(>10^{-6}\)–\(10^{-2}\)); exact `simplify` only for first-derivative objects on general
undefined functions (W1 1.3 s, W2 8.6 s, S1, V5 general path ~53 s, V7/cons); the profile
class handled by central finite differences in \(t\) (\(h=10^{-5}\), truncation
\(O(h^2)\) with tolerance \(10^{-4}\), teeth \(10^{-2}\)) — V5/profile, V5/quad integrand
(FD replaces r1's never-completing `sp.integrate`; the \(\Sigma\)-integral is a fixed
\(48\times48\) Gauss--Legendre rule on \([0,2\pi]^2\) with target
\(8(2\pi)^2\cdot242/225\), relative tolerance \(10^{-6}\), tooth \(31/32\)), V7 profile
cross-check, S1p, S3. In every FD path the parameter value \(t=\pm h\) is substituted
NUMERICALLY before the functional is built and \(\Sigma\) after the coordinate
derivatives (a symbolic-\(t\) free-\((x^1,x^2)\) second-derivative tree stalls at
construction and in the lambdify printer; three independent confirmations), and the
trees are evaluated in float64 (mpmath-30 on the same RAW trees stalls; float64
central-FD roundoff \(\sim10^{-11}\) absolute). The Ricci validator (R3) likewise runs
RAW plus numeric point evaluation at 40 digits.
Dropped r1 calls, recorded in script headers: V5/jet exact and the S1 generic 2-jet
(the general-function exact pins carry the same content and terminate). Every hygiene or
zero-identity check ships an injected positive control that must fire
(`CONTROLS fired=N dead=0` lines; `zero_id` mutability teeth; `chk` teeth via rejection
counts). The r1 stored output's truncation (207 lines, no V5+) cannot recur: the r2
scripts terminate by construction and store complete transcripts.

### R6. Scalar sector (finding-2 derivation, second opinion against the review)

Independent of the review's computation: with \(E_s=-\tfrac12\Box_G\ln\rho+\tfrac14|d\ln
\rho|_G^2\) (appH 3324–3325) and \(\sqrt{G_\Sigma}=b_t^2\), the density
\(b_t^2E_s(t)\) on the same path gives, exactly for general \(F(u),B(x^3,x^4),Q(r^2)\),
\(J_1[E_s]=8Q(0)B^2F'(0)/F(0)^3\) and coefficient \(-4F'(0)/F(0)^3\neq-16F'(0)/F(0)^3\)
(S1 pair of zero-identities, both teeth fired; V7/scalar second exact path; S2/V7/cons
consistency; profile instantiations S1p/S3/V5profile-FD). Claim classification: established
(derivation). The payload sentence records exactly this and nothing more.

### R7. Comparison with the original target

Unchanged from r1: the edge asked for "a first-order expansion about a nonconstant
background with delta rho = 0 directions"; delivered: the first-order \(\Sigma\)-datum of
the connection-sector insertion (and now the scalar-sector coefficient) on the radial
nonconstant block class, with \(\delta\rho=0\) exact along the path, mixed components
vanishing, Poisson status measured. Not delivered (unchanged): \(\delta S_D=0\), mixed
\(\delta\rho=0\) directions, per-sector catalogue beyond the two computed, second order.

## Claim classification

- Headline \(J_1\), structural facts, box identity, vanishings, non-invariance:
  **established** (exact symbolic, gatekeeper-verified r1, re-verified r2 bounded suite).
- Fibre identity and the recorded Presentation A identities on the radial nonconstant
  block class (scalar pointwise, full, split): **established** (exact W1/W2 general
  functions; numeric W1n/W3/W4/T2 with raw curvature; gatekeeper independent exact check).
  Retraction of the r1 contrary claim: **established** (the r1 residuals were a category
  error and a vacuous inverted check).
- Scalar-sector datum \(8Qb^2F'/F^3\), coefficient \(-4F'/F^3\): **established** (exact,
  two paths).
- \(\partial_t[b_t^2X]|_\Sigma=0\): **established** (exact general profiles).
- Conformal law for \(R_G\) from \(g_\rho\): **established** (numeric \(\le8.5\mathrm{e}{-17}
  \), raw scalars).
- No-\(\kappa_X\)-weighted-supply statement: **conditional** (framework-bound as in r1;
  the r2 payload wording restricts it to the connection sector).
- Ricci helper validation: **established** (two-way numeric validator); r1 Ricci-bearing
  probe residuals: **invalidated** (superseded, bytes preserved).
- Payload scope statements (Poisson limit, Gaussian order, \(n_D=0\), first order,
  Euclidean, block-diagonal path, non-Poisson off \(t=0\) for \(Q'\neq0\)): as r1,
  **conditional** framework inputs; N134 sign: **conjecture with stated convention caveat**
  (unadjudicated).
- Physical bearing on Problem B stationarity: **unresolved** — input candidate, not step.

## Proposed changes

One file, one insertion, identical anchor to r1. `chapters/appH-microscopic-proofs.tex`:

- Anchor (insert BEFORE, unique, line 1215; preceded by CRLFCRLF; live byte offset
  274573 on the sha-pinned tree, informational — finding 4: integration re-anchors on
  the unique text):
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
- Boundary sentence immediately above (stays, untouched, line 1213):
  "These statements are for the Gaussian edge model of the cited paragraph in the Poisson
  limit at one loop and for Laplace-type \(\Sigma\)-supported ins..." (full line 1213 in
  the live source; pins verify the blank-line join).
- Payload: `insert-r2.tex` (3679 B, sha1 e92fd93f91fc0c01596c9b1c5dfa524960026ca5;
  inserted block 3664 B sha1 b3635cab; payload string 3668 B sha1 2f1e3f1e; source
  `payload_src_r2.tex` 3672 B sha1 8098780a, i.e. +272 B over the r1 source 3400 B
  b3fc049b). **Delta versus r1: exactly the finding-2 sentence** (generator byte-freeze
  guard: the source diff versus r1 is a single line-7 replacement) — the false
  universality sentence is deleted and replaced by the FINAL review's Corrected snippet
  verbatim plus the derived scalar-sector clause: "The same first-order computation on the scalar
  endomorphism of the paragraph on Presentation~A in the Poisson limit gives the
  coefficient \(-4F'(0)F(0)^{-3}\) of the same area-density variation, so the coefficient
  of the first-order datum is sector-dependent at a fixed background." Everything else in
  the paragraph is byte-identical to the r1 payload (regeneration is byte-deterministic:
  `make_payload_r2.py` reproduced sha1 e92fd93f/3a3f1773; controls log in
  `make_payload_r2_build.out`: `GEN PASS (kit controls fired; MCTRL 9, SCTRL 3, JCTRL 1,
  ECTRL 3, KCTRL 2, BCTRL 1, DCTRL 2, CECTRL 1, IVCTRL 4)`, `IDEMPOTENT PASS`,
  `PRE sha1 c43583c5... 1033328 B`, `POST sha1 3a3f1773 1036996 B`). Superseded interim
  bytes preserved: `payload_src_r2.tex.pre-snippetfinal` (3661 B, sha1 cd04dc3d — the
  pre-final wording "nor the \((3,4)\)-jet of the background", superseded by the final
  review's snippet), `make_payload_r2_build_pre-final.out` (67478981),
  `pins165_r2_pre-final.out` (b8ac0fee), `cert_r2_pre-final.out` (a062ac6f).
- Closer: "Problem~B remains open and PROGRAMME CONDITIONAL." — live count 9 → 10 (pins
  verified; all ledger invariant counts unchanged: 11 OPEN, 11 CRITICAL PATH, 1
  close-nothing).
- Compile certificate of the spliced file: `cert_r2.out` **CERT PASS** — 491 pages
  (3565823 B), rc=[0,0,0,0], 0 undefined/multiply references, Overfull \hbox total 0
  (max 0.000 pt, threshold 2 pt), trailing-space control FIRED; spliced sha1
  3a3f17734688035883fa2125921c15015cde1bbb (1036996 B).
- **No other manuscript passage changes.** r1 proposed no other edit and r2 changes none.
  Stale passages elsewhere: none — the false r1 observation existed only in the proposal
  record (this file supersedes it), not in the manuscript; the r1 artifacts
  (`payload_src_r1.tex`, `insert-r1.tex`, `appH-spliced-r1.tex` sha1 9d0a04d0,
  `cert_r1.out`, `verify_165_r1.out`/`.py`) remain in the folder unmodified as history and
  are NOT for integration.
- The r1 "Proposed changes" text otherwise applies unchanged (same insertion point, same
  paragraph body modulo the one sentence).

## Adversary named tests (F1-F4 of reports/adversary/adversary-P-20261129-1258.md)

- **F1 (is a \(\delta S_D=0\) stationarity smuggled in?)** No. \(J_1\) is the first
  variation along a chosen block-diagonal curve of the fixed background functional
  \(\int_\Sigma\sqrt{G_\Sigma}\operatorname{tr}E\); no stationarity of \(S_D\) (or of any
  entropy) is asserted, tested or implied; the payload states this in scope.
- **F2 (what level of truth is claimed?)** Poisson limit, Gaussian (one-loop
  Laplace-type) order, \(n_D=0\), Euclidean section, first order in \(t\), the radial
  block class; the wedge algebra is not used, the replica is not touched; no
  non-renormalization or all-order claim.
- **F3 (is the wedge redefined or classified?)** No redefinition; no classification; the
  163 paragraph's "no fixed weight equals \(2\kappa_X\)" input is used only as the
  recorded comparison.
- **F4 (is the first law used to prove its own input?)** No. All identities are
  background-functional heat-kernel algebra (definitions of \(\operatorname{tr}E\),
  \(X\), \(\sqrt G=\rho^2\)); the first law is never invoked.

F1–F4 are unchanged from r1 and the r2 payload (one sentence narrower in scope than r1's)
keeps all four answers valid a fortiori.

## Verification scripts

All run FROM THE REPO ROOT; all in this folder; complete stored transcripts included.

| script | role | stored output | expected final lines |
|---|---|---|---|
| `make_payload_r2.py` | guards + splice + byte contract (payload_kit) | `make_payload_r2_build.out` | `GEN PASS`, `IDEMPOTENT PASS` |
| `pins165_r2.py` | live-source anchor/status pins (prints LIVE anchor byte offset, finding 4) | `pins165_r2.out` | `PINS165 PASS` (20 pins) |
| `verify_165_r2.py` | V0–V10 bounded suite | `verify_165_r2.out` | `VERIFY165 PASS  (PASS=49)`, `CONTROLS fired=26 dead=0` (465 s wall, zero FAIL/DEAD lines) |
| `fiber_165_r2.py` | W0–W4 fibre/Presentation-A suite | `fiber_165_r2.out` | `FIBER165 PASS (PASS=7)`, `CONTROLS fired=5 dead=0` |
| `sector_165_r2.py` | S1–S3 scalar-sector suite | `sector_165_r2.out` | `SECTOR165 PASS (PASS=6)`, `CONTROLS fired=8 dead=0` (~221 s wall, S1p FD build dominates) |
| `ricci_valid_165.py` | Ricci-helper validator (bug disclosure) | `ricci_valid_165.out` | `RICCIPROBE OK (discriminating checks: (a)=True (b)=True)`, `RICCIPROBE DONE` |
| `ricci_raw_165.py` | raw-curvature identity probes | `ricci_raw_165.out` | `RRAW DONE`, T4 ≤8.45e-17, T2 ≤1.74e-17, warp cross 1.0–5.9 |

Transcript record (sector suite, runs 6/6b): the first r2 sector run failed exactly one
check, `S1p profile coefficient pin`; the failure was a transcription error in MY check
(it compared the finite-difference estimate against the bare area variation \(-2B_p^2\)
instead of coefficient \(\times\) area \=(-1)(-2B_p^2)\)); the datum was correct in that
same run (the value pin passed at 7.7e-10; both teeth fired); the check was fixed in
place with an explanatory comment and rerun — the stored `sector_165_r2.out` is the
fixed run (`SECTOR165 PASS (PASS=6)`; the superseded failed run-6 transcript is
preserved in this folder as `sector_165_r2_run6_FAILED.out`).

Reproduction pack (exact commands from repo root `C:\Users\redgi\Projects\namcg-lab@gpu`):

```
python -I scripts/payload_kit.py selftest        # expect: SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
python -I proposals/165-b-nonblock-h2-nonconstant-bg/make_payload_r2.py
    # expect: GEN PASS ... ; IDEMPOTENT PASS ; PRE sha1 c43583c5... 1033328 B ;
    # SRC2 sha1 8098780a 3672 B (source delta +272 B) ; payload 3668 B sha 2f1e3f1e ;
    # block 3664 B sha b3635cab ; POST sha1 3a3f1773... 1036996 B
python -I proposals/165-b-nonblock-h2-nonconstant-bg/pins165_r2.py
    # expect: PINS165 PASS (20 pins; one line prints the LIVE anchor byte offset, finding 4)
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r2.py
    # bounded (465 s observed; V5/quad dominates); expect last lines: CONTROLS fired=26 dead=0 ; VERIFY165 PASS  (PASS=49)
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/fiber_165_r2.py     # FIBER165 PASS (PASS=7) ; CONTROLS fired=5 dead=0
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/sector_165_r2.py    # SECTOR165 PASS (PASS=6) ; CONTROLS fired=8 dead=0
python -I proposals/165-b-nonblock-h2-nonconstant-bg/ricci_valid_165.py     # buggy max 1.347e+00 vs corrected max 1.114e-16 ; RICCIPROBE OK ; RICCIPROBE DONE
python -I proposals/165-b-nonblock-h2-nonconstant-bg/ricci_raw_165.py       # RRAW DONE (~21 s)
# compile certificate (out-of-repo scratch dir; ~10 min):
python -I scripts/payload_kit.py cert <scratch_dir_outside_repo> chapters/appH-microscopic-proofs.tex=proposals/165-b-nonblock-h2-nonconstant-bg/appH-spliced-r2.tex
    # expect: CERT PASS ... 491 pages ... Overfull >2pt: 0 ... control FIRED  (cf. cert_r2.out)
```

Invariants to reproduce mechanically: `GEN PASS`, `SELFTEST PASS (23 ...)`,
`PINS165 PASS` (20 pins), `VERIFY165 PASS  (PASS=49)` with `CONTROLS fired=26 dead=0`,
`FIBER165 PASS (PASS=7)` with `CONTROLS fired=5 dead=0`, `SECTOR165 PASS (PASS=6)` with
`CONTROLS fired=8 dead=0`, `RRAW DONE`, `RICCIPROBE OK (discriminating checks: (a)=True
(b)=True)`. Deterministic byte pins: PRE c43583c5 (1033328 B), SRC2 8098780a (3672 B),
block b3635cab (3664 B), insert e92fd93f (3679 B), POST 3a3f1773 (1036996 B); superseded
interim source cd04dc3d (3661 B, `.pre-snippetfinal`).

## Decisions Taken

1. **Finding 2 = option (a)** (review's recommendation; also the NAMCG-favourable one: it
   keeps a true, narrower payload and additionally records the derived sector-dependence
   fact, which is a positive datum for any future per-sector programme). Payload uses the
   FINAL review's Corrected snippet **verbatim** plus one derived clause (quoted in
   Proposed changes). The final review made the placement of the scalar-mismatch
   statement an explicit RESEARCHER-DECISION (manuscript record vs proposal-file-only;
   either preserves Problem B's label): **manuscript record taken** — the derived
   coefficient \(-4F'(0)F(0)^{-3}\) sentence sits inside this payload paragraph, i.e.
   next to the anchor paragraph exactly as the review prescribes. Rejected:
   proposal-file-only (the corrected sentence's neighbourhood would then carry the
   negative without the derived positive, inviting a future universality re-claim);
   option (b) (a full per-sector derivation is a different, larger edge; the two sectors
   computed already show sector-dependence, so universality is dead regardless); and
   bare deletion without the scalar clause. The interim pre-final payload wording ("nor
   the \((3,4)\)-jet of the background") is superseded by the gatekeeper's exact
   snippet; the (3,4)-jet independence of the coefficient remains established (no
   \(b\)-atoms in it, R1) but the payload now carries only the review's wording.
   Interim bytes preserved (`payload_src_r2.tex.pre-snippetfinal`, sha1 cd04dc3d).
2. **Bounded verification rebuilt rather than r1's unbounded calls.** RAW/FD design (R5).
   Rejected: keeping exact trig-profile pins (two independent non-terminating stalls
   observed; gatekeeper requirement 3(iii) demands bounded runtime); rejected dropping the
   profile class entirely (FD keeps teeth at 1e-2 on O(1) values).
3. **Ricci helper corrected, old bytes preserved** (`*.pre-riccifx` + hash record) rather
   than silently edited, so the gatekeeper can audit both versions; validator shipped.
4. **V5 coefficient-pin latent bug**: fixed by \(\Sigma\)-substituting the area variation
   (r1 never executed this check; documented in-place comment `# r2: AT Sigma (r1 latent
   bug)`); rejected leaving it (a dead control is the item-117 failure mode the review
   cites).
5. **Dropped exact pins** (V5/jet, S1 2-jet, exact S1p pin): each replaced by a
   terminating exact general-function pin plus an FD profile instantiation; recorded in
   script headers.
6. **Wording finding 4 (provisional review)**: proposal record corrected; the payload
   sentence "δρ=0 to all orders in \(t\)" left per the reviews (the final review lists
   the exactness facts, including \(d^2\rho/dt^2|_0\neq0\), as established).
7. **Finding 4 (final review, anchor offset)**: handled mechanically — pins print the
   live offset every run and assert nothing about historical values; no offset is treated
   as authoritative (the text anchor, its uniqueness and the blank-line join are
   asserted); the 1203 B discrepancy between the r1 number and the review number is
   recorded as tree drift between the two reads, not as a proposal error (each number
   matched the unique text at line 1215 of its own tree state).
8. **Final Corrected snippet adopted verbatim**, superseding the interim r2 wording; the
   byte chain was regenerated and re-certified (POST 3a3f1773; CERT PASS, 491 pp,
   Overfull >2pt 0).

## Milestone assessment

Routine. No milestone trigger: no critical-path problem is closed, no status/priority/
completion label changes, the payload change is one sentence narrowing (plus one derived
clause) to a previously accepted insertion candidate. The corrected fibre-identity record
is a genuine domain extension but is not a manuscript edit in this package.

## Status-label recommendation

None. Derived from the current agenda/ledger: critical-path set at the full-GR scope is
A, B, C, D1, E, F, G-derived, N, all remaining OPEN / CRITICAL PATH (their completion
classifications unchanged by this package). This package affects no label.

## Author decision needed

None. (Finding 2 was a RESEARCHER-DECISION and is resolved above; nothing here touches
labels, scope, or the core, and spacetime remains emergent throughout — no route proposed
here involves a fundamental metric.)

## Remaining open step

For the edge: unchanged from r1 — mixed-component \(\delta\rho=0\) directions, per-sector
endomorphism coefficients beyond the two computed (the r2 scalar clause makes clear these
can differ), and second-order-in-\(t\) data. For Problem B proper (the gating missing
step, program-level): derive \(\delta S_D=0\) at fixed volume as a Ward identity of the
microscopic action (or of the matrix theory after Problem A) without importing Jacobson's
hypothesis; the first-order \(\Sigma\)-datum supplied here is an input candidate to that
derivation, not a substitute, and by itself says nothing about stationarity of \(S_D\).

## Special instructions for the gatekeeper

- `review-r1.md` in this folder is the FINAL re-issue (interim kept as
  `review-r1-provisional.md`); findings are numbered 1–5 as in that file (4 = anchor
  offset, handled by the pins live-offset line; 5 = disclosure acknowledged). r2 scope:
  retraction/correction record (finding 1, with the r1 observation reclassified "not
  established by this pack" and sign \((-)\) established by r2's own W1/W1n/W3/W4),
  payload one-sentence fix to the FINAL Corrected snippet verbatim + derived scalar
  clause recorded in appH (finding 2 and its RESEARCHER-DECISION), rebuilt bounded
  verifier (finding 3), minor findings 4–5. Verify the payload diff versus r1 is exactly
  that sentence (compare `payload_src_r1.tex` 3400 B and `payload_src_r2.tex` 3672 B;
  the generator enforces a single line-7 replacement; the snippet in `insert-r2.tex`
  must match the final `review-r1.md` Corrected snippet verbatim, and the pins assert no
  stale universality phrase and the connection-sector restriction).
- r1 artifacts are history: `insert-r1.tex`, `appH-spliced-r1.tex` (9d0a04d0),
  `cert_r1.out`, `verify_165_r1.out`/`.py` and the three `.pre-riccifx`/`.pre-rework`
  files must be unmodified; r1 outputs are NOT for integration.
- Do not read more into the scalar clause than is written: two sectors computed,
  coefficients differ; no universality/no non-renormalization claim.
- Re-derive (recommended, cheap): W1 exact fibre identity (1.3 s), S1 exact scalar datum,
  V5 headline pin, and the two disclosures (`ricci_valid_165.py`, `ricci_raw_165.py`)
  before re-judging the fibre-identity retraction; the r1 review's own adjudication
  (identity holds; coefficient \(-4\) counterexample) is the reference my record agrees
  with — flag any residual disagreement explicitly.
- The N134 sign remains convention-dependent and unadjudicated (provisional-review
  item); the payload does not use it.
- Must NOT be asserted from this package: closure of anything; stationarity; cross-sector
  universality beyond the two coefficients; all-order or second-order statements; any
  emergent-metric claim.
