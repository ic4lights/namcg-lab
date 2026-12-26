# Proposal 281-fund-gating-assumptions, round 3  [STRUCTURAL - author only]

Complete integrable payload for decisions D1 + D2 + D3 (author answers recorded verbatim in
`reports/ledger.md` "## 281-note", each conditional on a gatekeeper ACCEPT for exactly this text, with the
mandatory 3(c) full scan). One integration: 19 replacements in four files (ch06, ch07, ch17, appH). D4 and
D5 carry no text. Spacetime and the metric stay emergent. No status, priority or completion label is changed.
r1 and r2 (`proposal-r1.md`, `proposal-r2.md`) are superseded as to text; their derivations (T1-T9) are
kept and re-run.

## Changes from r2

r3 is text-only. It applies the gatekeeper's provisional math-pass review (`review-r2.md`, sha1
f6bde62949002034ea954d8563e7e5e495293191) verbatim; derivations, verify scripts and all other payloads are
unchanged.

- **E17b (new edit, required, finding M1).** appH, the sentence E17 edits: "not a cover path integral and" is
  replaced by "equal at constant \(\Theta^{\mu\nu}\) to a cover path integral only through the Weyl map
  (Section~\ref{sec:status-B}),", removing the contradiction with appH L2948-2951. Review fence bytes.
- **E11b (new edit, required, finding m1).** ch07, the clause after E11: "applies to such variations" becomes
  "applies to variations of the state". Review fence bytes.
- **E09 (recommended, finding m2).** The witness ball is "of radius less than \(q\)", so its support avoids
  k = 0 and the negative z-axis (the ball about (0,0,q) of radius below q lies in z > 0). Review fence bytes.
- **E07 (recommended, finding m3).** "decoupled from the other components in the action."
- Mechanics: 19 edits (E11b after E11, E17b after E17); `make_payload_r3.py` extracts the fences from the
  pinned review and builds `payload_src_r3/`; new POST pins for ch07 and appH (ch06 and ch17 POST unchanged
  from r2); `post_check_r3.py`; certificate with three added probes (`cert-r3.log`).

**Routed (not edited in this package):**
- m4 (for the author): the 281-note says the electric centre and the modular identification become named
  Problem-A sub-problems; neither r1, r2 nor r3 text names them so in the A ledger (E01 names only the
  nonconstant-background construction as part of Problem A). Candidate for a later wording package.
- m5: appH L2249-2250 "the allowed class is then a codimension-one subspace" should read "lies in"; a
  pre-existing tier issue not caused by this package. Routed to the batched correction package.

## Result / negative result (what is established; no overclaiming)

1. **Payload (mechanics).** 19 edits, each OLD exactly once in its live PRE, all kit guards clean with every
   positive control firing (plus HTML-entity and backslash-survival controls), independent POST recomputation
   PASS, out-of-repo compile certificate PASS: 0 undefined citations/references, 0 multiply defined,
   0 Overfull \hbox (total 0), 643 pages, 7 PDF probes found.
2. **Witness for m_T^2 < 0: settled as a state variation, with one honest caveat.** The r1 witness
   chi T^0 was not on-shell where chi varies, and is not allowed under Condition 4. r2 replaces it by a wave
   packet over spatial wave vectors in a ball about (0,0,q) of radius below q, q^2 + m_T^2 > 0, with polarisation eps(k) = rotation of
   eps0 (eps0_12 = eps0_21 = 1) taking z to k. It is spatial, transverse, traceless, an exact solution of
   box T = m_T^2 T for every real m_T^2 (for m_T^2 < 0 all its wave numbers exceed |m_T|, so omega is real),
   rapidly decreasing on every slice, and T^0_12(0) > 0 (verify T6). It is a first-order state variation:
   on the spatial TT part of the block the traceless projection of eq:FP-eom is (box - m_T^2) T_ij = 0,
   decoupled from all other components (verify T7, exact), so the Weyl operator built from the TT data of
   T^0 shifts the field by T^0 at every event and s -> W(sT^0) rho W(sT^0)^* is a source-free family with
   derivative T^0, from every state rho in which the field has an expectation value. Caveat (recorded in
   the lemma's proof, not hidden): for m_T^2 < 0 the TT modes with |k| < |m_T| grow exponentially, so the
   block has no ground state and rho cannot be one. The proposition's statement "Such a variation exists
   for every real value of m_T^2" therefore stays true and is kept; no passage asserts a vacuum variation
   for m_T^2 < 0.
3. **Consistency sweep: all 148 uses checked** (84 ass:EE, 33 def:rhoD, 5 def:allowed, 3 lem:arbitrary,
   2 prop:mT-onshell, 11 eq:ward, 10 eq:Top-norm; `sweep_281.py` lists each with context). Every use either
   stays true unchanged (reason per group below) or lies in an edited passage. Grep beyond labels:
   "compactly supported" (6 tensor-block hits; 5 edited, 1 kept with reason), "spectral projection(s)"
   (2 relevant hits, both edited), "Arbitrary tensor", "chi T^0", "does not impose this restriction".
4. **Algebra re-run.** verify_281.py: 27/27 PASS at the default seed (281) and at seeds 7 and 90210 (r1's T1-T4 plus
   new T5-T9).
5. **Not established here:** closure or conditional closure of A, B, D1, F or G; c_ent = c_T; the first law
   with O(l^6) remainder for the non-conformal tensor block; the algebra on nonconstant backgrounds; its
   centre and gauge invariance; that any state of the block is a ground state for m_T^2 < 0; that point
   values of allowed tensor variations can be chosen freely (not needed; see Decisions Taken).

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

Statuses re-read live (unchanged): A appH L15-19 and ch17 L378; B appH L2202-2205 ("Status: OPEN. Priority:
CRITICAL PATH. Completion: PROGRAMME CONDITIONAL") and ch17 L122; D, F, G as in r1. The ch17 completion
criterion (L693-735) requires A, B, C, D1, E, F, G-derived and N, matching CLAUDE.md rule 1; no
discrepancy found. Original targets and dependency gates as in r1 (B's DERIVED label requires A, ch17
L674-676; B's area clause and the map g^(0) -> g localised to A and F, appH L4425-4449).

## Source reading (what was read in full vs skimmed; digest status)

Digest: `make_digest.py --check` printed DIGEST CURRENT (head bbb14e0; chapters clean against HEAD, checked
by `git diff --quiet HEAD` in post_check_r2.py). This is **digest + targeted reads + a complete label
sweep, not a full scan**; the 3(c) full scan stays the gatekeeper's.

Read in full this round: ch06 (all 512 lines); ch07 (all 626 lines); ch17 L120-140, L370-400, L640-680,
L700-735; appH L2200-2320 (B ledger block, exact criterion, counted family, fixed-volume paragraphs),
L2910-3015 (Jordan cut, whole paragraph), L3664-3685 (defect as first-law term), L4425-4450 (stationarity
assembly), L4692-4735 (replica insertion identity), L4740-4772 (replica cone coefficient, normalisation
paragraph and its successor), L8306-8346 (G replica obstruction); ledger "## 281-note"; proposal-r1.md;
register-281.md; scripts/payload_kit.py. Round 3: review-r2.md in full; ch07 L468-482 and appH
L8318-8336 (the E11b and E17b anchors and their sentences).

Read as context windows (about 520 characters around each use, every use): all 148 label uses listed in
`sweep-r2.txt`. Grep with context: "compactly supported", "allowed", "spectral projection", "source
deformation", "variations of the state", "off-shell/on-shell", lem:point and thm:mT uses outside ch07.

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

- **def:rhoD Presentation-A clause** (ch06 L127-130): replaced (E01). Dependents: appH L2934-2935 (E14),
  appH L8322-8331 (E17, E17b); the 31 appH "H_D of def:rhoD" closers stay true (they deny an identification).
- **def:allowed** (ch06 L313-325): Condition 2 reworded, Condition 4 added (E02); paragraph after the
  Condition-3 remark (E03). Dependents edited: lem:arbitrary (E07), thm:mT proof (E08), prop:mT-onshell
  witness (E09), paragraph after it (E10, E11, E11b), ch07 strategy (E06), learning outcome (E05), exercise (E12),
  ch06 bridge (E04), appH normalisation paragraph (E15, E16), ch17 B paragraph (E13).
- **lem:arbitrary** (ch07 L270-286): statement and proof replaced; label kept; title "Arbitrary tensor
  sources" -> "Allowed tensor variations" (no text cites the title). The two sentences other passages rely
  on are kept in the new proof: gauge fixing removes psi- and omega-mixing (cited at ch07 L470-471) and fixed
  volume constrains only the trace sector (cited at appH L2300).
- **Unchanged and re-checked:** ass:EE (statement), prop:ward, lem:point, thm:mT (statement), eq:Top-norm,
  ass:dictionary, ass:emergent-op, ass:lorentzian, eq:first-law.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

### 1. R2 chain, unchanged from r1 and re-verified
T4 (exact, ch07 class): off-shell eq:ward <=> (eq:Top-norm and m_T^2 = 0); on-shell eq:ward <=> m_T^2 = 0.
New T5 supplies the independence premise used in E11: on traceless T the jet map to E[T](p) has rank 10
(onto all symmetric tensors, trace included) and contains no undifferentiated T(p). T3 (Prop E algebra on
the induced shell) underlies E13 (decision D3).

### 2. The witness (E09) and the lemma (E07)
- Polarisation: eps(k) = R(k) eps0 R(k)^T with R the rotation taking e_z to k-hat in their plane (smooth
  off the negative z-axis). Spatial, symmetric, traceless; k^i eps_ij = |k| (e_z^T eps0 R^T)_j = 0 because
  the z-row of eps0 vanishes. T6a checks this exactly at random rational k.
- Each mode eps cos(k.x - omega t), omega^2 = |k|^2 + m_T^2, has d^mu T_{mu nu} = 0, so E[T] = box T =
  m_T^2 T (T6b, symbolic m_T^2; teeth T6c with the wrong frequency). Superposition with a smooth,
  compactly supported a(k) >= 0 is Schwartz on every slice; T^0_12(0) = int a eps_12 > 0 once
  eps_12 > 1/2 on the support (T6e: min 0.954 on the ball of radius 0.3 q).
- Decoupling (T7, exact): with Lambda the spatial TT projector at k, Lambda[E[T] - m^2 T - f eta] =
  (omega^2 - |k|^2 - m^2) Lambda[T] for a generic traceless symmetric T; the unprojected block couples to
  T_{0i} (teeth T7b). Hence the TT part of the Heisenberg field obeys the free equation whatever the
  constraint structure of the rest of the block (which ch07 L126-131 records as not established); the lemma
  is therefore stated for spatial TT solutions only.
- State family: for linear dynamics the Weyl operator built from the TT Cauchy data of T shifts the
  Heisenberg field by the classical solution with those data, at every event; rho_s = W(sT) rho W(sT)^* is
  a family of states of the unchanged dynamics with d<T>/ds = T (Condition 4), from any rho in which the
  field has an expectation value.
- m_T^2 < 0 (T8): TT modes with |k| < |m_T| have omega^2 < 0 (exponential growth; Hamiltonian unbounded
  below in that sector), so no ground state exists; the witness avoids those modes (support |k| > |m_T|).

### 3. Condition 4 wording (E02)
"with the action unchanged along the family" replaces r1's "with no source added": appH L4727-4729 already
says the replica representation of a tensor-block variation needs "a specified source or background
deformation ... in the replica action"; that is a Euclidean preparation of the state, not a change of the
dynamics, and the r2 wording avoids a verbal conflict with it.

### 4. Normalisation paragraph (E15, E16)
Its derivation of "m_T = 0 and G_T = G_A" quantifies over all fixed-volume tensor-block variations; under
Condition 4 that class is the off-shell one, so E15 says so. On allowed variations (on-shell), the residual
is a multiple of eta for every lam and k at m_T^2 = 0 (T9, T4c), so only m_T = 0 is required (E16).

### 5. Consistency sweep (every use; numbers are those of `sweep-r2.txt`)

| Uses | Stays true unchanged because | Edited |
|---|---|---|
| ass:EE: appH closers "do not derive / establish ..." #037 #039-#042 #044 #047 #049 #059 #062 #064 #066-#072 #074-#092 | R1/R2 derive nothing | - |
| ass:EE: appH diamond identification via ass:emergent-op / slice via ass:lorentzian #043 #045 #048 #050 #052 #057 #061 #063 | R1-a (E01) states the same dependency | - |
| ass:EE: appH "do not identify this replica entropy / vacuum with that of ass:EE" #046 #051 #053-#056 #058 #060 | R1 fixes the algebra, identifies nothing | - |
| ass:EE #034 (L2249, codimension-one allowed class) | its delta rho are state variations, consistent with Condition 4; its "is" (rather than "lies in") predates this package and is untouched by it | - |
| ass:EE #038, #065 (L3680), #073, #093-#097 | conditional or F-class statements; #065's directions solve the linearised tree-level equation and are realised at Gaussian order by state families, so they remain allowed | - |
| ass:EE appB #001 #002; ch01 #098 #099; ch04 #100; ch12 #144; ch16 #145 #146; ch17 #147 #148 | statement level; thm:mT and ass:EE statements unchanged; ch17 L707-710 text unchanged | E13 is next to #147 |
| ass:EE ch06 #101 #103-#106 #108 #110 #113; ch07 #116 #123 #129 #141 | unchanged chain (first law, fixed volume, prop:ward, remark, scoping) | - |
| def:rhoD appH #003-#033 | "do not identify ... with H_D of def:rhoD" / A's missing step; still true with the new clause | E14, E17 (no label use) |
| def:rhoD ch06 #102 #109 | first-law chain unchanged | - |
| def:allowed #035 (appH L2288) | "transversality, which the gauge fixing of def:allowed permits": Condition 3 unchanged; the counted space is not asserted to satisfy Condition 4 | - |
| def:allowed #107 #111 (ch06) | Collecting / restricting to one block: unchanged | - |
| def:allowed #122 (ch07 L274), #139 (L475) | inside E07, E11 (E11b fixes the antecedent of the next clause) | yes |
| lem:arbitrary #036 (appH L2300) | the fixed-volume sentence is kept in the new proof | - |
| lem:arbitrary #135 (L451), #138 (L471) | #135 inside E09; #138: the gauge-fixing sentence is kept | E09 |
| prop:mT-onshell #118 (L52), #140 (L475) | #118 inside E06; #140 follows E11 unchanged (its clause is E11b) | E06, E11b |
| eq:ward #112 #114 #119 #120 #125 #131-#134 #137 #142 | statement/algebra independent of the class; #137's "a transverse traceless variation" is met by T^0 at m_T = 0 | - |
| eq:Top-norm #115 (inside E04) #117 (inside E06) #121 #124 #126-#128 #130 #136 #143 | Hyp 6 and its remark unchanged; redundant for m_T on allowed variations, kept | E04, E06 |
| "compactly supported" ch06 L504, ch07 L10, L48, L272, L598 | - | E04 E05 E06 E07 E12 |
| "compactly supported" ch07 L362 (thm:mT proof) | about integrating the action by parts, not about allowed variations | - |
| "spectral projection(s)" appH L2927-2935, L8322 | L2927-2933 established and kept | E14, E17, E17b |

Additional dependent passages found by grep and edited: the thm:mT proof's existence sentence (E08: "if
they exist" is replaced by lem:arbitrary), the exercise "Why compact support" (E12), the name chi T^0 in
the paragraph after the proposition (E10).

Literature: none newly used; r1's verified records stand.

## Claim classification (established / conditional / input / conjecture / unresolved)

- **Established (exact algebra or elementary):** T1-T9; that def:rhoD's old clause is ill-posed (appH
  L2927-2928); the TT decoupling; the witness's properties.
- **Conditional:** lem:arbitrary (on the block being quantised with eq:FP, Hyp 5); the state-family
  reading at Gaussian order (E03); "B's stationarity <=> c_ent = c_T" (F-gated, not asserted in text).
- **Scope statement (author decision D3):** E13.
- **Unresolved:** c_ent = c_T; the algebra on nonconstant backgrounds, its centre and gauge invariance; the
  non-conformal O(l^6) first law; whether point values of allowed tensor variations can be chosen freely.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

| Commitment (source) | Effect of r2 |
|---|---|
| K1 emergent composite metric; g-diamonds (ch01 L52-56, ch06 L90-95) | Preserved by derivation: E01 defines the algebra from the matrices alone, the diamond identification goes through ass:emergent-op; no metric enters E02-E17b |
| K2 ch17 criterion L693-735 (B item L707-710; A item L704-706) | Text unchanged. A: not met (the dependency on ass:emergent-op is stated, not renamed). B: at risk only if the state class is judged a narrowing; it is the class of ass:EE's own wording and of Claim 2 (ch06 L42-46); the off-shell surplus is exactly eq:Top-norm (T4), a separate posit (Hyp 6) |
| K3 low-energy Lorentzian GR (thm:mT, ch07 L343-357) | Preserved: thm:mT statement unchanged; existence of nonzero allowed T now by lem:arbitrary for every real m_T^2; m_T = 0 also without eq:Top-norm (prop:mT-onshell) |
| K4 Presentation A prior (ch17 L333-336) | Strengthened (E01) |
| K5 ass:lorentzian retained (ch17 L394-399) | Made explicit in E01 (slice as time slice) |
| K6 no closure by scope (ch17 L66-77) | No label change; E13 adds conditions, the closure sentence of the B paragraph is unchanged |

Downstream: no \label added or removed; \ref targets all resolve (post_check). "Condition~3" at ch06 L327
keeps its meaning (Condition 4 appended). Ledger entries affected in reading only: ## 266, 269, 270, 271,
272, F9 (as listed in r1).

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

The authoritative bytes are `payload_src_r3/E*.old.tex` and `E*.new.tex` (LF; the integrator's splice is
`make_payload_r3.py`, which converts to CRLF). The blocks below are generated from those files by
`build_proposal_r3.py`. Apply in the order listed; E15 and E16 are disjoint substrings of the same appH line
(L4767). Each OLD occurs exactly once in the pinned PRE and immediately before its own splice.

PRE -> POST (sha1, bytes):

| File | PRE | POST |
|---|---|---|
| chapters/ch06-entanglement-equilibrium.tex | d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d, 23022 | b6ce6744a47f4d05aca3404c9f04f8b1b3073706, 25033 |
| chapters/ch07-massless-tensor.tex | df37ddd3e8ac00ebef812486a60dbd63407bda7b, 28725 | 29c7e4cccddd867fde7362f9345d4ddba4c6136f, 30924 |
| chapters/ch17-agenda.tex | 76e2d8bfbb938631eae3295fa3caef30097e6e34, 39763 | 3773d61aa0e509f03af413799ed68bb1f9f2ba26, 40396 |
| chapters/appH-microscopic-proofs.tex | b498394c6f3d68a5495500220b8ecb01421519dd, 1578367 | b55cca05df0c1b7143df7976fef5479ca604ca71, 1578724 |

Spliced copies: `*-spliced-r3.tex` in this folder.

**E01** (R1-a def:rhoD Presentation-A clause), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

```latex
In Presentation~A they
are the operators generated by the spectral projections of
\(\hat X^\mu\) whose eigenvalues lie in \(D\), after the dictionary
of Assumption~\ref{ass:dictionary}.
```

NEW:

```latex
In Presentation~A the coordinate matrices have no joint spectral
projections where \([\hat X^\mu,\hat X^\nu]\neq0\), so \(D\) is not a
set of their joint eigenvalues. There the algebra is fixed by the
coordinate matrices alone, before and independently of the entropy
it is used to compute. At constant \(\Theta^{\mu\nu}\) the operators
\[
  J_\mu=\tfrac12\bigl(L_{\hat X^\mu}+R_{\hat X^\mu}\bigr),
\]
with \(L\) and \(R\) left and right multiplication on the
fluctuations, commute. At Gaussian order about the constant block of
Section~\ref{sec:status-B}, \(\mathcal{A}_D\) is generated by the
bosonic fluctuations and their momenta on a slice, restricted to the
range of the joint spectral projection of the \(J_\mu\) of the slice
coordinates onto a region of that slice. A centre of that algebra,
such as the electric centre of the connection sector, is part of the
definition; it is not constructed there, nor is the invariance of the
algebra under the matrix gauge transformations. On nonconstant
backgrounds the \(J_\mu\) do not commute and the algebra is not
constructed; constructing it is part of Problem~A. Identifying the
region with the maximal slice of \(D\) uses
Assumption~\ref{ass:emergent-op}, and reading the slice as a time
slice uses Assumption~\ref{ass:lorentzian}.
```

**E02** (R2-a def:allowed Conditions 2-4), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

```latex
    \item it preserves the polar vacuum to zeroth order outside a
          compact region, so that \(\rho\) remains a condensed-phase
          vacuum at infinity;
    \item its restriction to each algebraic block of
          Chapter~5 may be chosen independently, after gauge fixing
          of diffeomorphisms and local Lorentz transformations.
  \end{enumerate}
```

NEW:

```latex
    \item it decays at spatial infinity, so that \(\rho\) remains a
          condensed-phase vacuum at infinity;
    \item its restriction to each algebraic block of
          Chapter~5 may be chosen independently, after gauge fixing
          of diffeomorphisms and local Lorentz transformations;
    \item it is the first-order change of the expectation value of
          \(\Phi\) along a differentiable family of states through
          \(\rho\) of the microscopic dynamics, with the action
          unchanged along the family, so that the expectation value
          of its Euler--Lagrange expression vanishes along the family.
  \end{enumerate}
```

**E03** (R2-b paragraph after Condition 3 remark), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

```latex
\(m_T=0\), that is a constraint on the tensor block alone.
```

NEW:

```latex
\(m_T=0\), that is a constraint on the tensor block alone.

Condition~4 makes the allowed variations variations of the state
\(\rho\), of which stationarity is a property
(Section~\ref{sec:ch6-role}). Where the dynamics of a block is
quadratic they solve its linearised field equation; a deformation
that does not is the change of an expectation value only if a source
is added to the action. For the tensor block, in the setting of
Proposition~\ref{prop:mT-onshell}, \eqref{eq:ward} for deformations
not restricted by Condition~4 is equivalent to its restriction to
them together with the normalisation~\eqref{eq:Top-norm}.
```

**E04** (R2-i ch06 bridge), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

```latex
Chapter~7 substitutes a compactly supported tensor variation into
that identity. The area term tracks the Einstein operator. The
stress-tensor term tracks \(m_T^2 T_{\mu\nu}\), together with an
Einstein-operator term. If the Einstein-operator terms of the two
sides cancel, which is the normalisation~\eqref{eq:Top-norm} posited
in Theorem~\ref{thm:mT}, compatibility of the two forces \(m_T=0\),
```

NEW:

```latex
Chapter~7 substitutes an allowed tensor variation, a first-order
change of the state, into that identity. The area term tracks the
Einstein operator. The stress-tensor term tracks
\(m_T^2 T_{\mu\nu}\), together with an Einstein-operator term. On
allowed variations compatibility of the two forces \(m_T=0\) without
the normalisation~\eqref{eq:Top-norm} posited in
Theorem~\ref{thm:mT} (Proposition~\ref{prop:mT-onshell}),
```

**E05** (R2-h ch07 learning outcome), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
  \item substitute a compactly supported tensor variation into the
        entanglement Ward identity and see where \(m_T^2\) appears;
```

NEW:

```latex
  \item substitute an allowed tensor variation, a first-order change
        of the state, into the entanglement Ward identity and see
        where \(m_T^2\) appears;
```

**E06** (R2-g ch07 strategy), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
Einstein-operator terms of the two sides cancel, compatibility for
arbitrary compactly supported \(T_{\mu\nu}\) forces \(m_T^2=0\). For
the metric stress they do not cancel; the cancellation is the
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
For variations that solve~\eqref{eq:FP-eom} near the diamond no
normalisation is needed (Proposition~\ref{prop:mT-onshell}).
```

NEW:

```latex
Einstein-operator terms of the two sides cancel, compatibility for
every allowed \(T_{\mu\nu}\) forces \(m_T^2=0\). For the metric
stress they do not cancel; the cancellation is the
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
The allowed variations are first-order changes of the state
(Definition~\ref{def:allowed}). Where the dynamics of the block
is~\eqref{eq:FP} they solve the traceless projection
of~\eqref{eq:FP-eom}, and for them no normalisation is needed
(Proposition~\ref{prop:mT-onshell}).
```

**E07** (R2-c lem:arbitrary statement and proof (r3: m3 wording)), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
\begin{lemma}[Arbitrary tensor sources]
  \label{lem:arbitrary}
  Compactly supported, smooth, traceless, symmetric variations
  \(T_{\mu\nu}\) are allowed in the sense of
  Definition~\ref{def:allowed}. In particular they may be chosen
  independently in each small diamond, up to the fixed-volume
  constraint already used.
\end{lemma}

\begin{proof}
  The tensor block was split off algebraically in Chapter~5. Gauge
  fixing of diffeomorphisms and local Lorentz transformations
  removes \(\psi\)-mixing and \(\omega\)-mixing at this order but
  does not constrain the nine components of \(T_{\mu\nu}\) beyond
  smoothness and compact support. Fixed volume constrains the
  trace sector, which has already been projected out.
\end{proof}
```

NEW:

```latex
\begin{lemma}[Allowed tensor variations]
  \label{lem:arbitrary}
  Let the tensor block be quantised with the quadratic
  action~\eqref{eq:FP}. A smooth symmetric \(T_{\mu\nu}\) with
  \(T_{0\mu}=0\), \(\partial^iT_{ij}=0\), \(T^i{}_i=0\) and
  \(\square T_{\mu\nu}=m_T^2T_{\mu\nu}\), whose data on each slice of
  constant \(t\) decrease faster than any power at spatial infinity, is
  allowed in the sense of Definition~\ref{def:allowed}.
\end{lemma}

\begin{proof}
  Such a tensor has \(\partial^\mu T_{\mu\nu}=0\) and vanishing trace,
  so \(\mathcal{E}_{\mu\nu}[T]=\square T_{\mu\nu}\) and it
  solves~\eqref{eq:FP-eom} and its traceless projection. On the
  spatial transverse traceless part of the block, the traceless
  projection of~\eqref{eq:FP-eom} is \((\square-m_T^2)T_{ij}=0\),
  decoupled from the other components in the action. The Weyl operator \(W(T)\) of
  the block built from the data of \(T_{ij}\) at \(t=0\) therefore
  shifts the field operator \(\hat T_{\mu\nu}\) by \(T_{\mu\nu}\) at
  every event. For every state \(\rho\) of the block in which the field
  has an expectation value, \(\rho_s=W(sT)\rho\,W(sT)^*\) is a
  differentiable family of states of the same dynamics along which
  that expectation value changes by \(sT_{\mu\nu}\); this is
  Condition~4. Conditions~1 and~2 hold by smoothness and decay. The
  tensor block was split off algebraically in Chapter~5. Gauge fixing
  of diffeomorphisms and local Lorentz transformations removes
  \(\psi\)-mixing and \(\omega\)-mixing at this order, and fixed
  volume constrains the trace sector, which has already been
  projected out; this is Condition~3. For \(m_T^2<0\) the modes with
  spatial wave number below \(|m_T|\) grow exponentially, so the block
  then has no ground state and \(\rho\) is not one; the family exists
  nonetheless.
\end{proof}
```

**E08** (thm:mT proof, existence of a nonzero allowed T), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
  The tensor block is not the zero field: linearized gravitational
  waves, if they exist, are particular solutions for \(T_{\mu\nu}\).
  Hence \(m_T^2=0\).
```

NEW:

```latex
  By Lemma~\ref{lem:arbitrary} there are allowed \(T_{\mu\nu}\) that
  are nonzero at an event, such as the variation \(T^0_{\mu\nu}\) in
  the proof of Proposition~\ref{prop:mT-onshell}. Hence \(m_T^2=0\).
```

**E09** (R2-d prop:mT-onshell existence witness (r3: m2 ball radius)), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
  For existence, take a nonzero real \(k^\mu\) with
  \(k_\mu k^\mu=-m_T^2\) and a nonzero real constant symmetric
  \(\epsilon_{\mu\nu}\) with \(\epsilon^\mu{}_\mu=0\) and
  \(k^\mu\epsilon_{\mu\nu}=0\); after a rotation \(k^\mu\) lies in the
  \((t,z)\)-plane, and \(\epsilon_{12}=\epsilon_{21}=1\), all other
  components zero, is such a tensor. Then
  \(T^0_{\mu\nu}=\epsilon_{\mu\nu}\cos(k\cdot x)\) has
  \(\partial^\mu T^0_{\mu\nu}=0\) and
  \(\mathcal{E}_{\mu\nu}[T^0]=\square T^0_{\mu\nu}\), which equals
  \(m_T^2T^0_{\mu\nu}\),
  so it solves~\eqref{eq:FP-eom} and its traceless projection, and
  \(T^0_{\mu\nu}(0)=\epsilon_{\mu\nu}\). Let \(\chi\) be smooth with
  compact support and equal to one on a neighbourhood of \(p=0\). Then
  \(\chi T^0_{\mu\nu}\) is allowed by Lemma~\ref{lem:arbitrary} and has
  the stated properties.
```

NEW:

```latex
  For existence, let \(\epsilon^0_{12}=\epsilon^0_{21}=1\), all other
  components zero, and for a spatial wave vector \(\mathbf k\) off the
  negative \(z\)-axis let \(\epsilon(\mathbf k)\) be the image of
  \(\epsilon^0\) under the rotation that takes the \(z\)-axis to
  \(\mathbf k\) in the plane of the two. It is spatial, symmetric and
  traceless, with \(k^i\epsilon_{ij}(\mathbf k)=0\). Take \(q>0\) with
  \(q^2+m_T^2>0\), and a smooth real \(a\ge0\), not identically zero,
  supported in a ball about \((0,0,q)\) of radius less than \(q\), on which
  \(\omega^2=|\mathbf k|^2+m_T^2\) is positive and
  \(\epsilon_{12}(\mathbf k)>\tfrac12\). Then, with \(\omega>0\),
  \[
    T^0_{\mu\nu}(x)
    =\int\mathrm{d}^3k\,a(\mathbf k)\,\epsilon_{\mu\nu}(\mathbf k)
     \cos\bigl(\mathbf k\cdot\mathbf x-\omega t\bigr)
  \]
  has \(T^0_{0\mu}=0\), \(\partial^iT^0_{ij}=0\), vanishing trace and
  \(\square T^0_{\mu\nu}=m_T^2T^0_{\mu\nu}\), so it
  solves~\eqref{eq:FP-eom} and its traceless projection, and
  \(T^0_{12}(0)>0\). Its data on each slice decrease faster than any
  power at spatial infinity, since \(a\) is smooth with compact
  support. By Lemma~\ref{lem:arbitrary}, \(T^0_{\mu\nu}\) is allowed,
  and it has the stated properties with \(p=0\).
```

**E10** (paragraph after prop:mT-onshell, witness name), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
\(\chi T^0_{\mu\nu}\) of the proof has
```

NEW:

```latex
\(T^0_{\mu\nu}\) of the proof has
```

**E11** (R2-e paragraph after prop:mT-onshell, off-shell equivalence), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
variations of the state give variations of the kind used here;
Definition~\ref{def:allowed} does not impose this restriction.
```

NEW:

```latex
variations of the state give variations of the kind used here,
and Condition~4 of Definition~\ref{def:allowed} restricts the allowed
variations to them. In the setting of
Proposition~\ref{prop:mT-onshell}, \eqref{eq:ward} for every
deformation not restricted by that condition holds if and only
if~\eqref{eq:Top-norm} holds and \(m_T^2=0\): such deformations make
\(\mathcal{E}_{\mu\nu}[T](p)\) and \(T_{\mu\nu}(p)\) independent, so
\(\lambda+c/(16\pi\Geff)\) and \(\lambda m_T^2\) must vanish.
```

**E11b** (r3 m1: antecedent of "applies to" (review-r2 fence)), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
does not derive that Assumption~\ref{ass:EE} applies to such
variations, or the first law
```

NEW:

```latex
does not derive that Assumption~\ref{ass:EE} applies to variations
of the state, or the first law
```

**E12** (ch07 exercise on decay), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

```latex
  \item \textbf{Why compact support.}
    Suppose \(T_{\mu\nu}\) is a plane wave, not compactly supported.
    Where does the proof of Lemma~\ref{lem:point} fail, and how
    does one repair it by using wave packets?
```

NEW:

```latex
  \item \textbf{Why wave packets.}
    Suppose \(T_{\mu\nu}\) is a plane wave, which does not decay at
    spatial infinity. Which condition of Definition~\ref{def:allowed}
    fails, and how do the wave packets of the proof of
    Proposition~\ref{prop:mT-onshell} repair it?
```

**E13** (R2-f ch17 Problem B scope sentence), `chapters/ch17-agenda.tex`. OLD (occurs once):

```latex
hypothesis from a theory that already has a metric. A replica
```

NEW:

```latex
hypothesis from a theory that already has a metric. The
variations are first-order changes of the state of the microscopic
dynamics (Definition~\ref{def:allowed}). A derivation in which the
stationarity follows from the field equation of the induced action,
obtained through the Schwinger--Dyson identities of the microscopic
action, counts as such a Ward identity provided that the first
law~\eqref{eq:first-law} with its \(O(\ell^6)\) remainder for the
tensor block, the area coefficient of the replica entropy of the
algebra of Definition~\ref{def:rhoD} and the coefficient of the
induced Einstein--Hilbert term are derived and the two coefficients
are shown to be equal. A replica
```

**E14** (R1-b appH Jordan-cut echo), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
Its projections are those of the commuting \(J_\mu\), not of the
\(X^\mu\) named in Section~\ref{sec:ch6-modular};
```

NEW:

```latex
Its projections are those of the commuting \(J_\mu\) named in
Section~\ref{sec:ch6-modular}, not of the \(X^\mu\);
```

**E15** (R2-j appH normalisation paragraph, hypothesis), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
and the fixed-volume variations of the tensor block, with the geometry of Equation~\eqref{eq:deltaA-G}
```

NEW:

```latex
and the fixed-volume deformations of the tensor block not restricted by Condition~4 of Definition~\ref{def:allowed}, with the geometry of Equation~\eqref{eq:deltaA-G}
```

**E16** (R2-j appH normalisation paragraph, on-shell sentence), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term.
```

NEW:

```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term. On the allowed variations, which solve the field equation of the block, only \(m_T=0\) is required (Section~\ref{sec:ch7-theorem}).
```

**E17** (R1-c appH G replica exit (i)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
spectral projections of the coordinate operators (Section~\ref{sec:ch6-modular}),
with the cut by the half-spectrum of a single coordinate operator as their
non-geometric variant, define a one-particle cut (the algebra of these
projections is itself stated in that section only after the dictionary of
Assumption~\ref{ass:dictionary}), and for quadratic fluctuations
```

NEW:

```latex
joint spectral projections of the Jordan operators of the coordinate matrices
(Section~\ref{sec:ch6-modular}), with the cut by the half-spectrum of a single
coordinate operator as their non-geometric variant, define a one-particle cut
(at constant \(\Theta^{\mu\nu}\) that section defines the algebra through them
without Assumption~\ref{ass:dictionary}; on nonconstant backgrounds it is not
constructed), and for quadratic fluctuations
```

**E17b** (r3 M1: cover path integral clause (review-r2 fence)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
projector, not a cover path integral and not a diffeomorphism scalar, and
```

NEW:

```latex
projector, equal at constant \(\Theta^{\mu\nu}\) to a cover path integral only
through the Weyl map (Section~\ref{sec:status-B}), not a diffeomorphism scalar, and
```


**Kept:** ass:EE, prop:ward, lem:point, thm:mT (statement and Hyp 6), eq:Top-norm, the ch17 B closure
sentence and completion item.
**Retired:** the def:rhoD phrase "spectral projections of \hat X^mu whose eigenvalues lie in D, after the
dictionary"; the off-shell reading of def:allowed; lem:arbitrary's "compactly supported ... chosen
independently in each small diamond"; the witness chi T^0.

## Verification scripts (paths and what each checked)

All in `proposals/281-fund-gating-assumptions/`:
- `verify_281.py` (+ `verify_281_r2_ext.py`, executed inside it), sha1 33af142f... / b4835221...;
  r1 bytes preserved as `verify_281_r1.py` (6b853b09cc922994814088a08a006ce19e363597). `python
  verify_281.py [seed]`: 27/27 PASS at seeds 281, 7 and 90210 (re-run in r3). Algebra only.
- `sweep_281.py` -> `sweep-r2.txt`: every \ref/\eqref use of the seven labels with context (148).
- `extract_old_r2.py`: OLD texts from the pinned PREs by line range and markers.
- `make_payload_r3.py` (sha1 8b8dfb1d0a4827cb184b81d67cbb1da95cd3f6d3): pins review-r2.md and the 34 r2
  payload sources; extracts the six review fences (count and lead-ins asserted); builds `payload_src_r3/`
  (E09 fence OLD once in r2 E09.new, NEW once in r3; m3 likewise in E07.new; E11b/E17b OLD once and NEW
  absent in the r2 POST, OLD absent and NEW once in the r3 POST); drift controls (review sha1, fence count,
  fence lead-in, r3-vs-r2 change set, OLD-once duplicated/absent) all FIRED; then every r2 guard: pinned
  PREs, OLD-once, kit guards with all positive controls, HTML-entity and backslash-survival controls, label
  carry-over (E07 keeps lem:arbitrary), splice, spliced copies. MAKE PAYLOAD R3 PASS.
- `post_check_r3.py` (sha1 a2a4d02e121b31bba887352436e7768812841445; independent of the kit and of
  make_payload_r3): two paths, (1) live PRE (unchanged against HEAD) + 19 edits by text split and (2) the
  pinned r2 POST + the four r3 changes from an independent line-based parse of the review fences; both
  equal to each other, to the spliced copies and to the pins; byte deltas, EOL/BOM, NEW once / OLD absent,
  all refs resolve once in the POST tree, no duplicate label. POST CHECK R3 PASS (101 checks).
- Compile certificate: `python scripts/payload_kit.py cert <scratch outside repo> <4 replacements>
  --probe ...` (log in `cert-r3.log`): rc 0/0/0/0, 0 undefined citations, 0 undefined references, 0
  multiply defined, Overfull \hbox total 0 (> 2pt: 0), 643 pages, probes "Allowed tensor variations",
  "Why wave packets", "Jordan operators of the coordinate matrices", "counts as such a Ward identity",
  "to a cover path integral only through the Weyl map" (E17b), "applies to variations of the state" (E11b),
  "decoupled from the other components in the action" (E07) each found once, throwaway-repo git diff
  --check rc 0 with its trailing-space control FIRED. CERT PASS.
- `build_proposal_r3.py`: writes this file from the r2 template plus the r3 changes and the payload sources.
- r2 artefacts (`make_payload_r2.py`, `post_check_r2.py`, `payload_src_r2/`, `*-spliced-r2.tex`,
  `cert-r2.log`) are kept unchanged for the audit trail.

## Decisions Taken (routine choices only; core decisions are never taken by you)

- lem:arbitrary is stated for spatial transverse traceless solutions only, the class whose dynamics is
  established independently of the unestablished constraint structure; downstream needs only one nonzero
  allowed T, which this class supplies.
- The witness keeps the statement "every real value of m_T^2"; the m_T^2 < 0 caveat sits in the lemma's
  proof.
- Edits E08, E10, E12 (found by grep) are included as dependent passages.
- The ch06 bridge and strategy cite prop:mT-onshell for m_T = 0 without eq:Top-norm instead of repeating
  the off-shell argument.

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

M5 applies (structural change to def:rhoD, def:allowed, lem:arbitrary and a ch17 scope sentence, under
author decisions D1-D3). M3 candidate for the gatekeeper: the old def:rhoD clause is contradicted by appH
L2927-2928. M1, M2, M4: no.

## Status-label recommendation (expected: none; report only)

None.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

D1-D3 are answered YES (ledger "## 281-note"), conditional on ACCEPT for exactly this text. The author
must confirm that the following departures from the r1 text are within those answers (recommendation:
yes for each):
1. **E13 (D3) says "counts as such a Ward identity provided that ...".** This follows the recorded answer
   ("counts ... provided"), and replaces r1's "meets this requirement only if". It is a sufficiency
   statement; the B paragraph's closure sentence (map g^(0) -> g, no existing metric) is unchanged and
   still applies. Gatekeeper rule-3 test requested.
2. **E01 (D1)** scopes the construction to "Gaussian order about the constant block of
   Section~\ref{sec:status-B}", names the J_mu of the slice coordinates, and adds that gauge invariance of
   the algebra is not constructed; "belongs to" became "is part of" the definition.
3. **E17 (D1)** also replaces "spectral projections of the coordinate operators" (stale after E01), not only
   r1's parenthetical. r3 adds E17b (gatekeeper text) so that the same sentence no longer denies
   the cover path integral that appH L2948-2951 establishes at constant Theta.
4. **E02 (D2):** Condition 2 is "decays at spatial infinity"; Condition 4 says "through rho" and "with the
   action unchanged along the family" (r1: "no source added").
5. **E03 (D2)** drops r1's claim about the one-loop effective action (not derivable at Gaussian order) and
   says only that, where a block's dynamics is quadratic, state variations solve its linearised equation.
6. **E07 (D2):** lem:arbitrary is narrowed to spatial TT solutions and renamed; r1's plan to prove free
   choice of point values is not carried out (not needed).
7. **E16 (D2)** does not assert r1's reading "G_T = G_A becomes the matter-sourced matching c_ent = c_T";
   it records only that on allowed variations m_T = 0 is the sole requirement.

## Remaining open step (what the original target still requires, under old or new core)

- B: (i) F: induced field equation, c_T, the map g^(0) -> g (ass:emergent-op); (ii) c_ent = c_T for the
  def:rhoD algebra with its centre (current gap 4 - n_D before edge and contact terms); (iii) the O(l^6)
  first law for the non-conformal tensor block; (iv) no dictionary in the derivation.
- A: (A-i) the algebra on nonconstant backgrounds; (A-ii) the modular identification with error control;
  (A-iii) the centre and gauge invariance.
- G: (i) through (A-i) plus the cut/boundary identification. D1, F: unchanged.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c) is triggered: a full scan of every current `chapters/**/*.tex` file is mandatory** for the
  verdict. The sweep in `sweep-r2.txt` covers the seven labels only; scan for other dependence on the
  off-shell class or on the X^mu-projection clause.
- Re-run with off-default values: `python verify_281.py <seed>`; check T6e's ball radius and T7 at
  different k; re-run `make_payload_r3.py`, `post_check_r3.py` and the certificate (rebuild PREs if any
  integration has moved the anchors: all four pins must match).
- Test rule 3 on E13 (sufficiency wording) and on E02 (state class vs B's original target).
- Check the Weyl-shift step of lem:arbitrary's proof (linear Heisenberg dynamics; TT decoupling of T7) and
  the m_T^2 < 0 sentence.
- **Must not be asserted:** closure or conditional closure of A, B, D1, F, G; c_ent = c_T; existence of the
  algebra off constant Theta, its centre or gauge invariance; a ground state of the block for m_T^2 < 0;
  free choice of point values of allowed tensor variations; that edge modes close the 4 - n_D gap.
