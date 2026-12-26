# Proposal 281-fund-gating-assumptions, round 4  [STRUCTURAL - author only]

Complete integrable payload for decisions D1 + D2 + D3 (author answers recorded verbatim in
`reports/ledger.md` "## 281-note", each conditional on a gatekeeper ACCEPT for exactly this text, with the
mandatory 3(c) full scan). One integration: 24 replacements in four files (ch06, ch07, ch17, appH). D4 and
D5 carry no text. Spacetime and the metric stay emergent. No status, priority or completion label is changed.
r1-r3 are superseded as to text; their derivations (T1-T9) are kept and re-run, and T10-T11 are added.

## Changes from r3

r4 is r3 plus the findings of the literal full scan for ordinal 195 (five passes,
`scratch/gk281/scan-attestation-{1..5}-of-5.md`, sha1 7451959a..., 869993d8..., 2c2cee5a..., 95264145...,
24ff1a68...; full hashes are pinned in `make_payload_r4.py`), read in full together with `review-r2.md`
(f6bde62949002034ea954d8563e7e5e495293191).

Required:
- **P2-F1 (MAJOR) -> new edit E18.** appH L3680: "Under Assumption~\ref{ass:EE}, stationarity" becomes
  "Under Assumption~\ref{ass:EE}, if these directions are allowed in the sense of
  Definition~\ref{def:allowed}, which is not shown here, stationarity" (pass-2 text verbatim; asserted
  against the pinned attestation by `make_payload_r4.py`). L3759 ("the term required by the preceding
  paragraph") and L3839-3840 ("The further contribution of the state required by the paragraph on the
  defect") refer back to that requirement, so they inherit the condition and need no edit. I re-read
  L3606-3760 and L3820-3856 in full and grepped appH for every other back-reference to the defect paragraph
  ("paragraph on the defect", "required by the preceding paragraph", "further contribution of the state");
  those two are the only ones.
- **Sweep row #065 corrected.** The r3 justification ("#065's directions ... are realised at Gaussian order
  by state families, so they remain allowed") was asserted without derivation, and appH L3632-3634 partly
  contradicts it. It is withdrawn (see the sweep table and `register-281.md` r4 delta, row 16).

Recommended, all applied:
- **P5-F1 (E03).** "... is equivalent to its restriction to the allowed variations together with the
  normalisation~\eqref{eq:Top-norm}."
- **P3-F1 / P4-F4 (E16).** A clause saying why G_T = G_A still matters. I first checked that it is an
  identity (verify T11). From eq:EH-lin, (1/2) int T E[T] equals the linearised Einstein-Hilbert action of
  h = cT iff G_T = c^2/(32 pi), the value the remark after thm:mT uses. Then eq:Top-norm with lambda = -2/c
  and G_eff = G_A holds iff G_T = G_A, and with lambda = +2/c it holds iff G_T = -G_A, which matches the
  existing appH sentence. The clause therefore states the identity, and it relates G_T = G_A to the E13
  proviso "in the form of" rather than claiming the coefficients are literally identical: E13 names the
  replica-entropy coefficient of the def:rhoD algebra, while G_A is the first-law area coefficient of the
  paragraph's hypothesis. P3-F2's wording ("which for such a block solve its field equation") is applied in
  the same sentence.
- **P4-F1 -> new edit E20.** "nor a factorization of the trace over a region of \(M\)" (pass-4 text).
- **P4-F3 -> new edit E19.** appH L7769 is scoped to the allowed deformations (pass-4 text).
- **P4-F2 / P5-F7.**
  - E17: "the half-spectrum of a single Jordan operator".
  - New edit E21: the free benchmark at appH L8352 gets the same wording. The benchmark is a field lattice
    over transverse Fourier modes, so its cut is a half-line in the Weyl chart, i.e. that of J_1.
  - E01: "do not all commute". On the rank-4 background [X_2, X_3] = 0, but the slice coordinates do not all
    commute.
  - E04: comma after "On allowed variations".

Researcher decisions (see Decisions Taken): R4-D1 adopts option (a) for P2-F3/P5-F2 (E03 clause, E07
clause, new edit E22 for ch06 exercise 4). R4-D2 defers F2/P2-F2/P3-F3 and P3-F4/P2-F4 to the batched
correction package.

Optional:
- P5-F4 applied (E12: "Which conditions ... fail").
- P5-F3 not applied. The remark is not false, and prop:mT-onshell follows it immediately. The suggested
  "Hypothesis~6 is not needed" would also be inaccurate, because prop:mT-onshell still assumes
  eq:deltaA-G, which is half of Hypothesis 6. Only eq:Top-norm is dropped.
- P5-F8 not applied. The sentence concerns integrating the action by parts and is correct as it stands.

**Routed (not edited in this package):**
- m4 (for the author): the electric centre and the modular identification are not named as Problem-A
  sub-problems in the A ledger (pass-1 F4 extends this).
- m5 / pass-1 F1: appH L2249-2250 should read "lies in".
- P3-F5: repeated closing status lines (appH L5164-5250; also L8103-8169, L8207-8284, L8427-8493).
- P5-F9: appG L6, L46-48 should read delta S_D = 0.
- P5-F10: hard-coded numbers ch16 L215, L276; appE L227, L292. Also appH L8297, L8616 (pass 4).
- P5-F11: typography (ch05 L173-181, ch01 L339-340, ch09 L397-398).
- R7 qualifiers: H (appH L8503 vs ch17 L521) and G placement. These are author only.
- Informational: P2-F5 (fermionic Jordan cut not stated; read "gap 4 - n_D" with that caveat), P4-F5,
  P5-F5, P5-F6.
- Deferred by R4-D2: F2, P2-F2, P3-F3 (sufficiency scoping) and P3-F4/P2-F4 (replica-source wording). Sites
  are listed under R4-D2.

## Result / negative result (what is established; no overclaiming)

1. **Payload (mechanics).**
   - 24 edits. Each OLD occurs exactly once in its live PRE, and the live PREs equal
     `scratch/gk281/manifest-sha1.txt` (all 31 entries).
   - All kit guards are clean, and every positive control fires, including the HTML-entity and
     backslash-survival controls.
   - The gatekeeper's verbatim strings are asserted against the pinned attestations.
   - The independent POST recomputation passes by two paths (169 checks).
   - Out-of-repo compile certificate: PASS. 0 undefined citations/references, 0 multiply defined,
     0 Overfull \hbox (total 0; > 2pt: 0), 645 pages, 20 PDF probes each found once.
2. **Family dependence of delta S_D (P2-F3/P5-F2), re-derived (verify T10).** Condition 4 fixes
   delta<Phi> only. The cases, on two coupled oscillators with region = site 1:
   - **Squeezing direction.** For a Gaussian rho = |0><0| with zero mean, take the family
     |0> + s v, with v the two-particle part of (Phi_D)^2|0>. The state is even, so <Phi> = 0 for all s and
     delta<Phi> = 0. The first law of entanglement at first order gives
     delta S_D = Tr(delta rho_D H_D) = 2 s Re<0|H_D|v>. Since H_D is quadratic and even, this is generically
     nonzero (T10b/c: dS/ds = 0.17404 and agrees with the first-law value to 1e-8).
   - **Coherent (Weyl) shift.** delta<Phi> != 0, connected two-point functions unchanged, S_D unchanged
     (T10f/g).
   - **One-particle superposition |0> + s u.** At first order it is the coherent family:
     delta<Phi> != 0 and delta S_D = 0 by parity (T10d/e).
   - **Mixture toward a one-particle state.** delta<Phi> = 0 and delta S_D != 0 (T10h).

   So "delta S_D = 0 for every allowed delta Phi" is not well defined from delta Phi alone. R4-D1 fixes it
   with ass:EE's own clause.
3. **E16 identity (verify T11).** G_T = G_A is exactly eq:Top-norm with lambda = -2/c and G_eff = G_A. With
   the eq:T-def sign it is G_T = -G_A.
4. **Algebra re-run.** verify_281.py: 41/41 PASS at seeds 281, 7 and 90210 (T1-T9 unchanged; T10-T11 new).
5. **Not established here:**
   - closure or conditional closure of A, B, D1, F or G;
   - c_ent = c_T;
   - the first law with O(l^6) remainder for the non-conformal tensor block;
   - the algebra on nonconstant backgrounds, its centre and gauge invariance;
   - a ground state for m_T^2 < 0;
   - that the H4 directions are allowed;
   - which covariance-changing families preserve the local vacuum character of rho;
   - a definition of "local vacuum character" beyond ch06 L326-329.

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

Statuses were re-read from the five attestations, which quote them verbatim against the live manifest. They
are unchanged:
- A: appH L15-20 / ch17 L378.
- B: appH L2203-2205 "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The
  first-law identity is established, but the stationarity condition for the tensor block is not derived." /
  ch17 L123.
- C: appH L5457-5460 / ch17 L140.
- D: appH L5693-5696 / ch17 L330.
- E: appH L6741-6744 / ch17 L395.
- F: appH L6994-6997 / ch17 L404.
- G: appH L8292-8295 and L8303-8307 / ch17 L475.
- N: appH L8938-8939 / ch17 L498.

The ch17 completion criterion (L693-752) requires A, B, C, D1, E, F, G-derived and N, with H, I and J
optional. This matches CLAUDE.md rule 1. The only discrepancies found are the carried R7 H/G qualifiers
(author only).

Original targets and dependency gates are as in r1:
- B's DERIVED label requires A (ch17 L674-676).
- B's area clause and the map g^(0) -> g are localised to A and F (appH L4425-4449).

## Source reading (what was read in full vs skimmed; digest status)

This is **targeted reads plus the gatekeeper's literal full scan, not my own full scan.** I relied on the
five attestations as the scan record. I did not re-read every chapter file myself.

Read in full this round:
- review-r2.md;
- scan-attestation-1..5-of-5.md;
- proposal-r3.md;
- ledger "## 281-note";
- appH L3606-3760 (small balls, entropy, defect paragraph, three candidates, configuration-dependent
  coefficients) and L3820-3856 (Adler-Zee split, Identification);
- spliced-r3 appH L4766-4769 (normalisation paragraph and successor), L8309-8356 (G replica obstruction and
  free benchmark) and L2918-2952 (Jordan cut);
- appH L7760-7769 (Poisson-limit linear response, last sentence);
- ch07 L64-100 (eq:FP, eq:FP-eom), L168-262 (eq:Top-improved, eq:deltaA-G, eq:Top-norm), L340-360
  (thm:mT, eq:EH-lin) and spliced-r3 L380-420 (thm:mT proof, remark, prop:mT-onshell head);
- ch02 L170-182 (eq:T-def);
- spliced-r3 ch06 L28-50, L60-91 (ass:EE), L120-170 (E01, def:rhoD), L286-365 (eq:first-law-zero,
  def:allowed, E03) and L492-525 (exercises);
- the r3 payload sources that r4 modifies.

Mechanical checks:
- `make_payload_r4.py` checks every manifest entry against the live tree. 31/31 match.
- `git status --short chapters/ bib/` is empty.

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

As in r3, plus the following (`register-281.md`, section "r4 delta"; prior bytes kept as `register-281-r1.md`):
- **def:allowed Condition 4 and delta S_D** (row 2a).
  - The family on which delta S_D is evaluated is now named in E03.
  - Dependents: thm:mT (through lem:arbitrary's witness family, E07) and ch06 exercise 4 (E22).
  - ass:EE's statement is unchanged.
- **H4 directions** (row 16; appH L3613-3683).
  - Their allowedness is now an explicit open premise (E18).
  - Dependents: L3759 and L3839-3840 (inherit by reference).
- **G_T = G_A** (row 17).
  - Identified with eq:Top-norm at lambda = -2/c and G_eff = G_A (E16).
  - Dependents: the c_A-vs-c_T sequences appH L4769-5452 and L8097-8205. They are unchanged and now
    motivated.
- **Unchanged and re-checked:** ass:EE (statement), prop:ward, lem:point, thm:mT (statement, remark),
  eq:Top-norm, eq:first-law, ass:dictionary, ass:emergent-op, ass:lorentzian.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

### 1. Chain unchanged from r3
T1-T9 as in r3 (off-shell <=> on-shell and eq:Top-norm; the witness; TT decoupling; tachyonic caveat;
normalisation re-scoping), re-run.

### 2. P2-F1: why the H4 directions are not shown to be allowed
The gatekeeper's reasons hold on my re-reading:
- (a) The background and the direction solve the equation only near p (appH L3613, L3624).
- (b) "That every such two-jet ... is the two-jet at p of a solution near p ... is not shown here"
  (L3632-3634).
- (c) The setting is the Euclidean section (L3650), and the Lorentzian reading is not treated (L3660,
  L3679-3680).
- (d) Nothing addresses whether a family of background vacua is sourceless at one loop.

A Condition-4 family needs a global differentiable family of states with the action unchanged, decaying at
infinity (Condition 2). None of (a)-(d) supplies one. E18 makes the premise explicit. The bounded
obstructions of L3685-3760 (three candidates, configuration-dependent coefficients) and L3820-3856 stay
true as statements about the term that would be required.

### 3. P2-F3 / P5-F2: family dependence and option (a)
- **Squeezing re-derivation.** See Result 2. In addition:
  - At first order, |0> + s v is the Gaussian squeezed-vacuum family through rho. It changes the covariance
    at fixed mean.
  - The coherent shift changes the mean at fixed covariance (appH L3691-3692: for Gaussian states S_D
    depends on the covariance alone).
  - The same delta Phi (= 0 for the squeeze) is therefore realised with delta S_D != 0, and the same
    delta Phi != 0 is realised with delta S_D = 0 (coherent) or != 0 (coherent plus squeeze).
- **What option (a) does and does not say.** It takes delta S_D along every Condition-4 family that
  preserves the local vacuum character of rho. It adds no definition of that phrase beyond ass:EE's
  wording and ch06 L326-329 ("they do not inject an arbitrary excited-state entropy into D").
  - It does not exclude covariance-changing families as such. Which of them qualify, in particular the
    background-vacuum families of appH L3685-3689 whose covariance changes with the background, remains the
    operative open step for B (appH L3696: "a balancing contribution requires a change of the covariance").
  - This is the strongest test compatible with ass:EE's statement, and the one most favourable to the IR /
    full-GR derivation. Options (b) and (c) are worse: (b) restricts to fixed-covariance families, which
    removes exactly the covariance-changing contribution B needs; (c) leaves delta S_D undefined on allowed
    delta Phi.
- **E07 witness coherence.**
  - The witness family W(sT) rho W(sT)^* changes only the mean. Its connected correlation functions are
    exactly those of rho, because W^* Phi W = Phi + sT is a c-number shift (T10g).
  - For Gaussian rho (eq:FP quantisation) the entropy of every region is therefore unchanged. It injects no
    excited-state entropy and preserves the local vacuum character in the sense of ch06 L326-329. E07 says
    so, which keeps thm:mT's application of ass:EE to T^0 within option (a).
  - Consequence (pre-existing, now visible; not asserted as new in the text): along this family
    delta S_D = 0 identically at Gaussian order. The content of eq:first-law-zero along it is therefore
    carried by the posited first law with O(l^6) remainder for the tensor block, which ch06 L295-299 already
    records as part of what ass:EE in the form of prop:ward posits. The thm:mT chain is unchanged in
    logical status.
- **Exercise 4 coherence.**
  - Under Condition 4, the r3 wording "a delta Phi that changes the particle content" is loose: the
    one-particle number-state family (mixture toward |1>) has delta Phi = 0.
  - The first-order superposition |0> + s|1> coincides with the coherent family (T10d), which does preserve
    the vacuum character.
  - E22 asks for "a family of states through rho that changes the particle content of D (a one-particle
    excitation)". The intended answer (mixture or number state: delta<Phi> = 0, delta S_D != 0, not
    vacuum-character preserving, so ass:EE is silent) now follows from E03.

### 4. E16 identity
See Changes and verify T11. The clause relies on the remark's identification of the Newton constant of the
block's linearised Einstein form as c^2/(32 pi). That identification follows from eq:EH-lin and
G^(1)[h] = -(1/2) E[h] on traceless h (ch07 L200-205).

### 5. Consistency sweep (every use; numbers are those of `sweep-r2.txt`)

| Uses | Stays true unchanged because | Edited |
|---|---|---|
| ass:EE: appH closers "do not derive / establish ..." #037 #039-#042 #044 #047 #049 #059 #062 #064 #066-#072 #074-#092 | R1/R2 derive nothing | - |
| ass:EE: appH diamond identification via ass:emergent-op / slice via ass:lorentzian #043 #045 #048 #050 #052 #057 #061 #063 | R1-a (E01) states the same dependency | - |
| ass:EE: appH "do not identify this replica entropy / vacuum with that of ass:EE" #046 #051 #053-#056 #058 #060 | R1 fixes the algebra, identifies nothing | - |
| ass:EE #034 (L2249, codimension-one allowed class) | its delta rho are finite-N state variations, consistent with Condition 4; "is" vs "lies in" is pre-existing (m5, routed) | - |
| ass:EE #038, #073, #093-#097 | conditional or F-class statements | - |
| ass:EE #065 (L3680) | **r4 correction:** the H4 directions are NOT shown to be Condition-4 state families (equation near p only; jet extension not shown, L3632-3634; Euclidean; non-decaying curved directions; one-loop sourcelessness not addressed). The r3 justification is withdrawn. The consequence is made conditional; L3759 and L3839-3840 inherit it | E18 |
| ass:EE L7769 (pass 4) | attribution on unrestricted plane-wave deformations | E19 |
| ass:EE appB #001 #002; ch01 #098 #099; ch04 #100; ch12 #144; ch16 #145 #146; ch17 #147 #148 | statement level; thm:mT and ass:EE statements unchanged; ch17 L707-710 text unchanged | E13 is next to #147 |
| ass:EE ch06 #101 #103-#106 #108 #110 #113; ch07 #116 #123 #129 #141 | unchanged chain (first law, fixed volume, prop:ward, remark, scoping) | ch06 exercise 4: E22 |
| def:rhoD appH #003-#033 | "do not identify ... with H_D of def:rhoD" / A's missing step; still true with the new clause | E14, E17, E20, E21 (no label use) |
| def:rhoD ch06 #102 #109 | first-law chain unchanged | - |
| def:allowed #035 (appH L2288) | Condition 3 unchanged; the counted space is not asserted to satisfy Condition 4 (sufficiency drift routed, R4-D2) | - |
| def:allowed #107 #111 (ch06) | Collecting / restricting to one block: unchanged | - |
| def:allowed #122 (ch07 L274), #139 (L475) | inside E07, E11 (E11b fixes the antecedent of the next clause) | yes |
| lem:arbitrary #036 (appH L2300) | the fixed-volume sentence is kept in the new proof | - |
| lem:arbitrary #135 (L451), #138 (L471) | #135 inside E09; #138: the gauge-fixing sentence is kept | E09 |
| prop:mT-onshell #118 (L52), #140 (L475) | #118 inside E06; #140 follows E11 unchanged (its clause is E11b) | E06, E11b |
| eq:ward #112 #114 #119 #120 #125 #131-#134 #137 #142 | statement/algebra independent of the class; #137's "a transverse traceless variation" is met by T^0 at m_T = 0 | - |
| eq:Top-norm #115 (inside E04) #117 (inside E06) #121 #124 #126-#128 #130 #136 #143 | Hyp 6 and its remark unchanged; redundant for m_T on allowed variations, kept | E04, E06; E16 cites it |
| "compactly supported" ch06 L504, ch07 L10, L48, L272, L598 | - | E04 E05 E06 E07 E12 |
| "compactly supported" ch07 L362 (thm:mT proof) | about integrating the action by parts, not about allowed variations | - |
| "spectral projection(s)" / "single coordinate operator" appH L2927-2935, L8322, L8352 | L2927-2933 established and kept | E14, E17, E17b, E21 |

Literature: none newly used; r1's verified records stand.

## Claim classification (established / conditional / input / conjecture / unresolved)

- **Established (exact algebra, elementary, or finite-dimensional numerics):**
  - T1-T11;
  - that def:rhoD's old clause is ill-posed (appH L2927-2928);
  - the TT decoupling;
  - the witness's properties;
  - that delta S_D is not a function of delta<Phi> alone (T10);
  - the E16 identity (T11).
- **Conditional:**
  - lem:arbitrary, on the block being quantised with eq:FP (Hyp 5);
  - the state-family reading at Gaussian order (E03);
  - the vacuum-character reading of the witness family, which rests on ch06 L326-329's gloss and on a
    Gaussian rho (E07);
  - "B's stationarity <=> c_ent = c_T" (F-gated, not asserted in text).
- **Interpretive specification (author decision needed):** E03's family clause (R4-D1).
- **Scope statement (author decision D3):** E13.
- **Unresolved:**
  - c_ent = c_T;
  - the algebra on nonconstant backgrounds, its centre and gauge invariance;
  - the non-conformal O(l^6) first law;
  - whether the H4 directions are allowed;
  - which covariance-changing families preserve the local vacuum character of rho.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

| Commitment (source) | Effect of r4 |
|---|---|
| K1 emergent composite metric; g-diamonds (ch01 L52-56, ch06 L90-95) | Preserved by derivation. E01 defines the algebra from the matrices alone, and the diamond identification goes through ass:emergent-op. No metric enters any r4 text. E18-E21 only scope or rename |
| K2 ch17 criterion L693-752 (B item L707-710; A item L704-706) | Text unchanged. A is not met. B: R4-D1 does not weaken B's target. ass:EE's statement is unchanged; the clause uses its own wording and takes delta S_D along *every* vacuum-character-preserving family. E18 removes an overstatement and adds no assumption |
| K3 low-energy Lorentzian GR (thm:mT, ch07 L343-357) | Preserved. The thm:mT statement is unchanged. The witness family is now shown to lie in R4-D1's class (E07). m_T = 0 without eq:Top-norm on allowed variations (prop:mT-onshell) |
| K4 Presentation A prior (ch17 L333-336) | Strengthened (E01, E17, E21 name the Jordan operators) |
| K5 ass:lorentzian retained (ch17 L394-399) | Made explicit in E01; E18 keeps the Euclidean/Lorentzian caveat |
| K6 no closure by scope (ch17 L66-77) | No label change. E13 adds conditions only; E16 states an identity and a motivation, no closure |

Downstream: no \label is added or removed, and all \ref targets resolve (post_check_r4). "Condition~3" at ch06
L349 (POST) keeps its meaning. Ledger entries affected in reading only: ## 265, 266, 269, 270, 271, 272, F9.

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

The authoritative bytes are `payload_src_r4/E*.old.tex` and `E*.new.tex`. They are LF; the integrator's
splice is `make_payload_r4.py`, which converts to CRLF. The blocks below are generated from those files by
`build_proposal_r4.py`.

Apply in the order listed. Each OLD occurs exactly once in the pinned PRE and immediately before its own
splice. E15 and E16 are disjoint substrings of the same appH line (L4767). E22 is spliced before E04 in the
file but is listed after it; the two anchors are disjoint.

PRE -> POST (sha1, bytes):

| File | PRE | POST |
|---|---|---|
| chapters/ch06-entanglement-equilibrium.tex | d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d, 23022 | 57ec752020f5bde1850c6d49cc81eeec11dd7458, 25292 |
| chapters/ch07-massless-tensor.tex | df37ddd3e8ac00ebef812486a60dbd63407bda7b, 28725 | 2cb278563390ee1b80d4188b259c6f7db731bd8c, 31241 |
| chapters/ch17-agenda.tex | 76e2d8bfbb938631eae3295fa3caef30097e6e34, 39763 | 3773d61aa0e509f03af413799ed68bb1f9f2ba26, 40396 (= r3) |
| chapters/appH-microscopic-proofs.tex | b498394c6f3d68a5495500220b8ecb01421519dd, 1578367 | 0466aa29afde5b2609222458723229d7d1b9bd2a, 1579262 |

Spliced copies: `*-spliced-r4.tex` in this folder.

**E01** (R1-a def:rhoD Presentation-A clause (r4: "do not all commute", P5-F7)), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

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
backgrounds the \(J_\mu\) do not all commute and the algebra is not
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

**E03** (R2-b paragraph after Condition 3 remark (r4: referent P5-F1; family clause, decision R4-D1)), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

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
the allowed variations together with the
normalisation~\eqref{eq:Top-norm}. Since \(\delta S_D\) depends on
the family of Condition~4 and not only on \(\delta\Phi\), in
Assumption~\ref{ass:EE} it is taken along every such family that
preserves the local vacuum character of \(\rho\).
```

**E04** (R2-i ch06 bridge (r4: comma, P5-F7)), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once):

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
allowed variations, compatibility of the two forces \(m_T=0\) without
the normalisation~\eqref{eq:Top-norm} posited in
Theorem~\ref{thm:mT} (Proposition~\ref{prop:mT-onshell}),
```

**E22** (r4 ch06 exercise 4 reads a family of states (decision R4-D1, Q8)), `chapters/ch06-entanglement-equilibrium.tex`. OLD (occurs once) (source ends with a newline):

```latex
    Give one example of a \(\delta\Phi\) that changes the particle
    content of \(D\) (a one-particle excitation) and explain why
```

NEW (source ends with a newline):

```latex
    Give one example of a family of states through \(\rho\) that
    changes the particle content of \(D\) (a one-particle
    excitation) and explain why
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

**E07** (R2-c lem:arbitrary statement and proof (r3: m3; r4: fixed-covariance clause, R4-D1)), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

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
  Condition~4. Along the family only the mean of the field changes,
  not its connected correlation functions, so for a Gaussian \(\rho\)
  the entropy of every region is unchanged along it: the family
  injects no excited-state entropy and preserves the local vacuum
  character of \(\rho\) (Section~\ref{sec:ch6-allowed}). Conditions~1
  and~2 hold by smoothness and decay. The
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

**E12** (ch07 exercise on decay (r4: "conditions ... fail", P5-F4)), `chapters/ch07-massless-tensor.tex`. OLD (occurs once):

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
    spatial infinity. Which conditions of Definition~\ref{def:allowed}
    fail, and how do the wave packets of the proof of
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

**E18** (r4 P2-F1 (MAJOR): H4 directions allowed only conditionally (pass-2 text)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
Under Assumption~\ref{ass:EE}, stationarity
```

NEW:

```latex
Under Assumption~\ref{ass:EE}, if these directions are allowed in the sense of Definition~\ref{def:allowed}, which is not shown here, stationarity
```

**E15** (R2-j appH normalisation paragraph, hypothesis), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
and the fixed-volume variations of the tensor block, with the geometry of Equation~\eqref{eq:deltaA-G}
```

NEW:

```latex
and the fixed-volume deformations of the tensor block not restricted by Condition~4 of Definition~\ref{def:allowed}, with the geometry of Equation~\eqref{eq:deltaA-G}
```

**E16** (R2-j appH normalisation paragraph, on-shell sentence (r4: P3-F2 wording, P3-F1/P4-F4 clause)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term.
```

NEW:

```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term. On the allowed variations, which for such a block solve its field equation, only \(m_T=0\) is required (Section~\ref{sec:ch7-theorem}). With the sign \(\lambda=-2/c\) of the next sentence and \(G_{\mathrm{eff}}=G_A\), the condition \(G_T=G_A\) is the normalisation~\eqref{eq:Top-norm}, which the deformations of the first sentence add to \(m_T=0\), and it has the form of the equality of coefficients in the induced-action reading of Problem~B in Chapter~\ref{ch:agenda}.
```

**E19** (r4 P4-F3: L7769 attribution scoped to allowed deformations (pass-4 text)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
Whether the algebraic term is cancelled is the content of Assumption~\ref{ass:EE} and is not decided here.
```

NEW:

```latex
Whether the algebraic term is cancelled is the content of Assumption~\ref{ass:EE} on those of these deformations that are allowed in the sense of Definition~\ref{def:allowed}, and is not decided here.
```

**E20** (r4 P4-F1: "region of M" in the G replica opening sentence (pass-4 text)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
nor a branched cover, nor a factorization of the trace over a region.
```

NEW:

```latex
nor a branched cover, nor a factorization of the trace over a region of \(M\).
```

**E17** (R1-c appH G replica exit (i) (r4: "single Jordan operator", P4-F2)), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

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
Jordan operator as their non-geometric variant, define a one-particle cut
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

**E21** (r4 P4-F2: benchmark cut is the half-spectrum of a single Jordan operator), `chapters/appH-microscopic-proofs.tex`. OLD (occurs once):

```latex
in the sense of exit (i), is the half-spectrum of a single coordinate operator.
```

NEW:

```latex
in the sense of exit (i), is the half-spectrum of a single Jordan operator.
```


**Kept:** ass:EE (statement), prop:ward, lem:point, thm:mT (statement, Hyp 6 and remark), eq:Top-norm, the
ch17 B closure sentence and completion item, and the bounded obstructions of appH L3685-3856.

**Retired:**
- the def:rhoD phrase "spectral projections of \hat X^mu whose eigenvalues lie in D, after the dictionary";
- the off-shell reading of def:allowed;
- lem:arbitrary's "compactly supported ... chosen independently in each small diamond";
- the witness chi T^0;
- the unconditional application of ass:EE to the H4 directions;
- "single coordinate operator" in the G exit (i) and its benchmark.

## Verification scripts (paths and what each checked)

All are in `proposals/281-fund-gating-assumptions/`.

- **`verify_281.py`** (r4 sha1 078c6e7059d98623ce13485b8c46c7db7079fb47).
  - The r3 bytes are preserved as `verify_281_r3.py` (33af142f671ec2be17cb52e94cb675a778672a62). The only
    change is one appended exec line.
  - It executes `verify_281_r2_ext.py` (b4835221ebc96296c0d3b1bfc7082ab37d93e20a) and
    `verify_281_r4_ext.py` (e378de7967c2c0c69213d55aa37352d1ab11e202).
  - `python verify_281.py [seed]`: 41/41 PASS at seeds 281, 7 and 90210.
  - T10 is the squeezing / coherent / one-particle / mixture families on two coupled oscillators: Fock
    truncation 26 per site, w = 1, g = 0.45, region = site 1, with a truncation-convergence check and
    teeth.
  - T11 is the G_T = G_A identity, with teeth.
- **`make_payload_r4.py`** (cb7d82efe2f8e1dd1452b200bc1853dd119e6787). It pins:
  - review-r2.md;
  - the five attestations (full sha1);
  - manifest-sha1.txt (0d644f7352ef8020aa447a423d332d01349c4480), checking all 31 live entries and aborting
    on mismatch;
  - the 38 r3 sources.

  It builds `payload_src_r4/` (48 files):
  - 7 modified r3 NEW texts, each by a literal substring replacement whose old part must occur once;
  - 5 new edits E18-E22.

  It asserts:
  - the gatekeeper's verbatim strings (E18 OLD/NEW, the P5-F1 phrase, E19, E20) occur in the pinned
    attestations and in the r4 texts;
  - every modified r3 NEW and every new OLD occurs once in the pinned r3 POST, and every new NEW is absent
    there.

  Drift controls, all FIRED: attestation pin, manifest live drift, attestation string, change set,
  OLD-once duplicated, OLD-once absent.

  It then runs every r2/r3 guard: pinned PREs, OLD-once in PRE and before splice, NEW absent from PRE, label
  carry-over, kit guards with all positive controls, HTML-entity and backslash-survival controls. It
  splices and writes the spliced copies. Result: MAKE PAYLOAD R4 PASS.
- **`post_check_r4.py`** (2acfb261e911d6f5320c1c65b9f1249e1f1dcd02). It is independent of the kit and of
  make_payload_r4.
  - It checks the manifest against the live tree and confirms the PREs are unchanged against HEAD.
  - It computes POST by two paths: (1) the live PRE plus 24 edits by str.split; (2) the pinned r3 POST
    plus the whole-NEW replacement of each changed edit plus E18-E22, read from the payload files.
  - Both paths must equal each other, the spliced copies and the pins.
  - It also checks byte deltas, EOL/BOM, NEW once / OLD absent, that no new label is added, and that every
    ref resolves once in the POST tree.
  - Result: POST CHECK R4 PASS (169 checks).
- **Compile certificate** (`cert-r4.log`, sha1 a65e340bba9be532e8dd3d71956853d99aaf102a).
  - Command: `python scripts/payload_kit.py cert <scratchpad>/cert281r4 <4 replacements> --probe ...`.
  - rc 0/0/0/0; 0 undefined citations, 0 undefined references, 0 multiply defined; Overfull \hbox
    total 0 (> 2pt: 0, max 0.000pt); 645 pages.
  - 20 probes each found once: the 7 r3 probes, plus E18 (two), E19, E20, E21, E22, E03, E07, E16 (two),
    E01, E12 and E04.
  - Throwaway-repo git diff --check rc 0, with its trailing-space control FIRED. CERT PASS.
- **`build_proposal_r4.py`**: writes this file from `proposal-r4.template.md` and `payload_src_r4/`.
- **Other files.** r1-r3 artefacts are kept unchanged. `register-281.md` has an r4 delta appended; its
  prior bytes are kept as `register-281-r1.md`.

## Decisions Taken (routine choices only; core decisions are never taken by you)

The two RESEARCHER-DECISION items below are the ones the orchestrator assigned to me. R4-D1 touches the
reading of ass:EE and is flagged for the author under "Author decision needed".

- **R4-D1 (P2-F3 / P5-F2; option (a)).** E03 gains: "Since \(\delta S_D\) depends on the family of
  Condition~4 and not only on \(\delta\Phi\), in Assumption~\ref{ass:EE} it is taken along every such
  family that preserves the local vacuum character of \(\rho\)."
  - E07 gains the fixed-covariance clause for the witness family. E22 rewords exercise 4.
  - Reasons: it is the strongest test that ass:EE's own statement allows, and it keeps the E07 witness. It
    leaves the covariance-changing families (appH L3685-3696) as B's operative open step, and makes
    exercise 4 self-answering.
  - The squeezing example is re-derived (Result 2, T10).
  - **Flag:** this goes slightly beyond the literal D2 approval, which concerned restricting def:allowed to
    variations of the state. It adds a sentence that fixes how delta S_D in ass:EE is evaluated, and it
    makes E07 assert that a fixed-covariance shift preserves the local vacuum character of rho. Both use
    only ass:EE's wording and ch06 L326-329's gloss, and neither changes ass:EE's statement. Still, it is
    the author's call (see below).
- **R4-D2 (F2 / P2-F2 / P3-F3 and P3-F4 / P2-F4): deferred to the batched correction package.**
  - Reasons:
    - No sentence at these sites is false. Each quantifies over deformations it never calls allowed, and the
      replica paragraph is read consistently as a Euclidean preparation of the state.
    - E15-style scoping at every site is at least six appH insertions:
      - L2236-2237 / L2259-2297 (exact criterion, counted family);
      - L2362-2363, L2397-2416, L2442-2444, L2474 (all-B solution set, shape fork);
      - L4992-5016 (conical-contact family and change of variables);
      - L5095 head (Theta-background directions through L5452);
      - L4427-4430 and L4724-4732 (replica source).
    - A single global sentence would sit next to the B ledger status block, which is a status-adjacent edit
      better made in the batched package.
    - E16's new clause already states, at the one place where the drift motivated a whole sequence, why
      G_T = G_A matters.
  - The smallest accurate text now is therefore none. The batched package should use the attestations'
    candidate wordings (pass-1 F2, P2-F2, P3-F3, P3-F4).
- **Routine:** P5-F4 applied; P5-F3 and P5-F8 not applied (reasons in Changes). E21 extends P4-F2 to the
  benchmark so that the two uses of "single ... operator" agree.

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

- **M5 applies.** The package makes a structural change to def:rhoD, def:allowed, lem:arbitrary, a ch17
  scope sentence, and the reading of delta S_D in ass:EE, under author decisions D1-D3 plus R4-D1.
- **M3** (gatekeeper's PRIOR-CLAIM-ERROR) stands for the old def:rhoD clause. The r3 sweep row #065 was a
  proposal-internal overstatement, not manuscript text.
- M1, M2, M4: no.

## Status-label recommendation (expected: none; report only)

None.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

D1-D3 are answered YES in the ledger "## 281-note", conditional on ACCEPT for exactly this text.

**New in r4, please decide:**
1. **R4-D1: how delta S_D in ass:EE is evaluated.** Options:
   - (a) Along every Condition-4 family that preserves the local vacuum character of rho. Applied. It
     keeps the witness, and the covariance-changing families remain B's open step.
   - (b) Restrict Condition 4 to fixed-covariance (coherent) families. Then ass:EE's tensor-block content
     at Gaussian order is carried by the first-law posit alone.
   - (c) Leave as r3 and add a remark.

   **Recommendation: (a).** Please confirm that (a), together with E07's sentence that the fixed-covariance
   witness family "injects no excited-state entropy and preserves the local vacuum character of \(\rho\)",
   is within D2. If not, the fallback is to drop the E03 family sentence and the E07 clause, keep E22, and
   take option (c).
2. **For awareness (no text change).** Under (a), delta S_D = 0 identically at Gaussian order along the
   witness family. thm:mT's conclusion along it is therefore carried by the posited first law with
   O(l^6) remainder for the tensor block (already recorded at ch06 L295-299). This is not a new weakness,
   but it makes explicit that B's non-trivial entropy content must come from covariance-changing families
   (appH L3696).
3. **The r3 departures 1-7** (E13 sufficiency wording; E01 scope; E17 and E17b; E02 wording; E03 narrowing;
   E07 narrowing; E16) stand as in r3, with the r4 wording changes listed under Changes. Recommendation:
   yes for each.

## Remaining open step (what the original target still requires, under old or new core)

- **B:**
  - (i) F: the induced field equation, c_T, and the map g^(0) -> g (ass:emergent-op);
  - (ii) c_ent = c_T for the def:rhoD algebra with its centre. The current gap is 4 - n_D before edge and
    contact terms; the n_D part also needs the fermionic Jordan cut, which is not stated (P2-F5);
  - (iii) the O(l^6) first law for the non-conformal tensor block;
  - (iv) no dictionary in the derivation;
  - (v) new emphasis: a derivation of delta S_D along covariance-changing vacuum-character-preserving
    families (appH L3685-3696), and whether the H4 directions are realised as such families. One possible
    route, not established: a Lorentzian reading with finite propagation and a well-posed constraint
    structure of the tree-level equations.
- **A:**
  - (A-i) the algebra on nonconstant backgrounds;
  - (A-ii) the modular identification with error control;
  - (A-iii) the centre and gauge invariance.
- **G:** (i) through (A-i), plus the cut/boundary identification.
- **D1, F:** unchanged.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c):** the literal full scan for ordinal 195 is on record (attestations 1-5). The r4 delta touches
  ch06 (E01, E03, E04, E22), ch07 (E07, E12) and appH (E16, E17, E18-E21).
  - Please confirm that the scan conclusions carry over to the r4 texts, or re-scan the affected ranges:
    - appH L3606-3860 (E18 and its two inheriting back-references);
    - L4766-4771 (E16);
    - L7760-7769 (E19);
    - L8309-8356 (E17, E20, E21);
    - ch06 L120-170, L323-365, L492-525;
    - ch07 L270-310, L625-640.
  - The live tree must equal `scratch/gk281/manifest-sha1.txt`. Both r4 scripts abort otherwise.
- **Re-run:**
  - `python verify_281.py <seed>` at an off-default seed;
  - T10 with other couplings or truncations (edit `_n`, `_g` in `verify_281_r4_ext.py`);
  - `make_payload_r4.py`, `post_check_r4.py` and the certificate.
- **Test:**
  - rule 3 on E16's new clause: an identity plus a motivation, with no closure and no weakening;
  - rule 3 on R4-D1: it must not narrow B's target. ass:EE is unchanged, and "every such family" is a
    strengthening relative to a single chosen family;
  - E07's vacuum-character sentence: grounded in ch06 L326-329 and a Gaussian rho, not in a new
    definition.
- **Must not be asserted:**
  - closure or conditional closure of A, B, D1, F or G;
  - c_ent = c_T;
  - that the H4 directions are allowed;
  - that coherent families suffice for B's entropy content;
  - a definition of "local vacuum character" beyond ch06 L326-329;
  - existence of the algebra off constant Theta, its centre or gauge invariance;
  - a ground state of the block for m_T^2 < 0;
  - that edge modes close the 4 - n_D gap.
