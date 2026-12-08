# Proposal 182-a-rank4-fluct-onepart-intertwiner, round 2

## Changes from r1

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS (mathematics sound; revisions concern stated inputs and notation). Every finding is addressed below. No mathematics changed, so s182_sym.py / s182_num.py were not re-run (the renames do not touch them; their r1 outputs stand, sha1 092d5081 / 69add476).

| Finding | Action in r2 |
|---|---|
| 1 (major) | Both Corrected-snippet sentences inserted at the stated places, renamed per finding 2: snippet 1 directly after "...unitarily and with trivial kernel." (payload L51 of r2), snippet 2 directly after "...a spatial coordinate for the time index on \(E_2\) or \(E_3\)." (payload L70 of r2). One further rename inside snippet 1, beyond h: the unitary V of 𝔎 is written \(\mathsf V\), because \(V\) is already the derived plane \(\langle X_2,X_3\rangle\) of the rank-4 rotation-cut paragraphs of sec:status-A (appH L221, 8 uses). Otherwise verbatim. Proposal milestone section corrected (see below). |
| 2 | Renames, applied everywhere in the payload including the snippets: 𝔥_P -> \(\mathfrak h_{\mathrm{fl}}\) (12 sites); unit vectors and generic vectors of 𝔎, h -> \(\mathsf e\) (19 sites incl. \(\bar{\mathsf e}\)), h_υ -> \(\mathsf e_\upsilon\) (2 sites); 𝖪 -> \(\mathsf D\) (9 sites, incl. \(\mathsf D_{\mathcal H}\)), since \(\mathsf K\) is the kinetic tensor elsewhere in appH (21 uses outside sec:status-A); for consistency 𝓛_P -> \(\mathcal L_{\mathrm{fl}}\) (5 sites), since it lives in 𝔥_fl and \(\mathsf P\) has 25 uses in sec:status-A. Kept: \(h_{\mathrm P}\) (item-174 Plancherel density, 5 uses, same meaning) and \(\mathsf j_{\mathrm P}\) (the structure of that flow). Collision check: \(\mathsf D\), \(\mathsf e\), \(\mathsf V\), \(\mathrm{fl}\) have 0 uses in sec:status-A (items 170-179 included); \(\mathsf D\), \(\mathsf e\), \(\mathsf V\), \(\mathrm{fl}\) have 0 uses in the whole of appH. The scope sentence now reads "or select \(\mathsf e\), \(\mathsf e_\upsilon\) or \(\mathfrak K_{\mathbb R}\)" (it named only h before; h_υ is equally an unselected input, as the review's scope list says). |
| 3 | L31 rewritten: "Among the transformations \(X_k\mapsto R_k{}^lUX_lU^*+c_k\) of the matrices, with \(U\) unitary or antiunitary, \(R\) a constant matrix with \(R^{\mathsf T}\operatorname{diag}(w)R=\operatorname{diag}(w)\) and constants \(c_k\), those that preserve the action and fix the background act on the fluctuations by \(\mathsf a_k\mapsto R_k{}^lU\mathsf a_lU^*\)." The class is now parameterised by the map itself (fixing the background means \(X_k=R_k{}^lUX_lU^*+c_k\)); the action on fluctuations follows from \(X+\mathsf a\mapsto RU(X+\mathsf a)U^*+c=X+RU\mathsf aU^*\). The next sentence ("Then \(R\) is an automorphism ... up to sign") is unchanged and holds, since \(UX_lU^*=(R^{-1})_l{}^k(X_k-c_k)\) and \(R\) is an automorphism iff \(R^{-1}\) is. |
| 4 | L34 now first states: "If \(R\) is the identity, \(U\) is unitary, since an antiunitary \(U\) reverses the sign of the brackets, and the brackets force \(c_2=c_3=0\), because \(X_2\) and \(X_3\), which span the derived algebra, are combinations of commutators of the \(X_k\), which constant shifts leave unchanged." Then: "Then \(U\) commutes with \(X_2\) and \(X_3\), so it is multiplication ...". Derivation: with \(R=1\), \(UX_kU^*=X_k-c_k\); for unitary \(U\), \(U[X_0,X_2]U^*=[X_0,X_2]\), and \([X_0,X_2]=\mathrm i\ell X_2\) gives \(\mathrm i\ell(X_2-c_2)=\mathrm i\ell X_2\), so \(c_2=0\); likewise \([X_0,X_3]=\mathrm i\ell X_3\) gives \(c_3=0\). For antiunitary \(U\) the same bracket gives \(-\mathrm i\ell(X_2-c_2)=\mathrm i\ell X_2\), i.e. \(X_2=c_2/2\), impossible; hence the added clause "U is unitary" (the r1 text already restricted to "a unitary U" here without saying why). |
| 5 | L11: "which vanishes at this point because the point is stationary (\(w_0=w_1\))". |
| 6 | (a) PASS count corrected: s182_sym.out has 24 PASS lines + ALL PASS (r1 said 26). (b) Summary claim 8 scoped (see Result, N). (c) Added after the factorization sentence: "This refines, up to the multiplicity \(\mathfrak K\), the remarks of the preceding paragraphs that a fluctuation one-particle space would be built from operators on \(\mathcal H\) rather than from \(\mathcal H\) itself." No hard-coded line numbers; the generator checks that both remarks (item 176: "whose one-particle space would be built from operators on \(\mathcal H\) rather than from \(\mathcal H\) itself"; item 179: "...a fluctuation space built from operators on \(\mathcal H\), not from \(\mathcal H\) itself") exist in sec:status-A before the anchor. |
| Milestone | "supplies H_quad" and "dynamically selected" removed; S₂ is recorded as not H_quad and j_P as selected by the inherited-symmetry input. |

## Result

The package proves three positive results (P1-P3) and one bounded negative (N). The background throughout is the A_{4,12} stationary point (appH L146-150), with C=0 and no matter term; w_0=w_1 is its stationarity condition.

**P1. The fluctuation operator.**
- **Second variation.** For Hermitian Hilbert-Schmidt fluctuations X_k -> X_k + a_k, the second variation of eq:Smatrix is exact for every configuration:
  - S_2 = (1/2g^2) sum_k w_k Tr(a_k (D a)_k);
  - (D a)_k = sum_l w_l ( [X_l,[X_l,a_k]] - [X_k,[X_l,a_l]] - 2[[X_l,X_k],a_l] ).
- **Gauge directions.** Gauge directions are zero modes at this point because it is stationary.
- **Gauge fixing.** In background Feynman gauge the middle term drops out. The ghost operator is sum_l w_l ad_{X_l}^2.
- **Gauge map.** The gauge map is injective on HS.

**P2. Factorization.** Put q = zeta'/(zeta - zeta') and 𝔎 = L^2(C, d^2q).
- **The unitary.** Y(psi ⊗ e)(zeta,zeta') = psi(zeta - zeta') e(q)/|zeta - zeta'| is a unitary from H ⊗ 𝔎 onto HS(H).
- **Intertwining.** Y intertwines Ad pi(g) with pi(g) ⊗ 1, and ad X_k with X_k ⊗ 1. Hence D = Y(D_H ⊗ 1)Y*.
- **Effect on the earlier remarks.** This refines the "operators on H rather than H" remarks of items 176/179, up to the multiplicity 𝔎.
- **Controls.** The factorization fails for the constant-Theta class and for fuzzy factors.

**P3. One-particle space and intertwiners, given a stated input.**
- **The input.** Within the stated class of maps (X_k ↦ R U X U* + c, with U unitary or antiunitary and R ∈ O(diag w)) that preserve S and fix the background, the continuous symmetries acting on fluctuations are exactly the following:
  - for the time index on E_2 or E_3, the item-174 flow Ad h_P^{it};
  - for Euclidean w, the flow plus the E_1 rotations.

  No g ≠ e in G_- belongs to this class, even infinitesimally, allowing label compensation and rescaling.
- **The complex structure.** The flow acts on 𝔎 only. Its unique positive complex structure j_P gives 𝔥_fl = Y(H ⊗ 𝔎_>).
- **What selects j_P (stated in the payload in r2).** The commutation properties of j_P with D, the gauge map, the ghost operator and π are shared by every Y(1⊗V)Y* with V commuting with the adjoint map, for example e^{is Im q}. So j_P is selected only by the input "symmetry of the action that fixes the background". The Weyl symplectic form is Im⟨·,·⟩ of 𝔥_fl, fixed by the trace form and j_P, not by S_2. S_2 is not H_quad.
- **Intertwiners.**
  - The G_pi intertwiners are psi ↦ Y(psi ⊗ e) (Schur).
  - The G_- intertwining isometries H_- -> 𝔥_fl are exactly psi ↦ Y(psi e_υ).
  - For real e, the image of L lies in the standard, regular subspace L_fl = Y(L_H ⊗ 𝔎_R), with L_fl ∩ Y(H_- ⊗ e) = Y(L ⊗ e).
  - MN Thm 3.1 applies on 𝔥_fl for G_pi and G_-.
- **The vacuum.** The item-176 Fock vacuum is the restriction of the quasi-free ground state of the flow. This is functorial once the isometry is chosen.

**N. Bounded negative.**
- **Translations.** On 𝔥_fl the translation generator is -X_2/ell ⊗ 1, with spectrum R. Its positive part is isomorphic to H_- ⊗ 𝔎_>, not to H_-.
- **No common positive structure.** No complex structure makes both the flow and the translations positive.
- **Vector dichotomy (scoped as in the payload).** For the two natural G_- actions on the four-component fluctuations, there are two cases:
  - conjugation by π(g) is unitary but does not preserve the gauge directions;
  - conjugation together with the compensating label matrix preserves them, but that matrix is unitary for no inner product on C^4.

  No claim is made about other actions or about the gauge-invariant quotient. The 𝔥_fl statements therefore concern one Hermitian field, such as X^I with I ≥ 4 at X^I = 0.

**Not established.**
- The vacuum is not derived from the matrix integral, and interactions are not treated.
- The domains are those of the Schwartz space only, and the trace is not regulated.
- Nothing selects e, e_υ or 𝔎_R.
- K_0 is not computed, and H_quad is not supplied.
- There is no H_D or U_ent identification and no dictionary derivation. Nothing is closed.

## Target and status

- **Problem A** (appH L15-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L377 gives the same. This is unchanged.
- **Original target:** the Missing step (appH L1323-1330), an error-controlled identification of the K_0 inclusion with H_D or U_ent.
- **This package's target:** part of the requirement at appH L1317: a G_- intertwining isometry from H_- into a fluctuation one-particle space carrying L to a standard subspace, given the stated inputs. It does not supply H_quad or the restriction of K_0.
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma.

## Source reading

Digest + targeted reads; not a full scan.
- **Pins.** PRE pins were re-hashed in r2: appH 933c6dcb66bcb2906917f98bc5a52d4cb315f2b0 (1,110,647 B), bib 998b517f4569af2a6923c067ed5ec48f603ab4f3 (42,597 B), HEAD d61f8db. All match.
- **Read in r2:**
  - review-r1.md in full;
  - appH L146-150 (brackets, stationarity);
  - appH L220-298 (V = derived plane, the collision check for the snippet's V);
  - appH L1240-1250 and L1305-1323 (the item-176/179 remarks referenced by the new pointer, and H_quad);
  - the r1 payload and generator.
- **r1 reading list.** Unchanged (see proposal-r1.md).
- **Unreadable files:** none.

## Research and reasoning

There is no new mathematics. The added sentences record inputs already present in r1's proposal (inherited-symmetry selection, trace form) and verified by the gatekeeper (gk scripts, V_s = e^{is Im q} example).

The two short derivations added for findings 3 and 4 are given in the table above. Both use only [X_0,X_2] = iℓX_2 and [X_0,X_3] = iℓX_3, which come from [E_0,E_2] = E_2 and X_k = iℓE_k: [iℓE_0, iℓE_2] = -ℓ²E_2 = iℓ(iℓE_2).

Literature: unchanged (MorinelliNeeb2023Euler only, already in the bib, citecheck VERIFIED in item 179).

## Claim classification

- **Established (exact):**
  - S_2 and D;
  - the gauge identity, the Feynman form, and injectivity of the gauge map;
  - Y unitary and intertwining, and the adjoint map;
  - the flow acting on 𝔎 only;
  - uniqueness of j_P for the flow;
  - the commutation properties (shared by the Y(1⊗V)Y* family, now stated);
  - the G_pi and G_- intertwiner classification;
  - L_fl standard, with the intersection property;
  - the symmetric translation spectrum on 𝔥_fl;
  - the incompatibility N;
  - the vector dichotomy for the two natural actions and inner products on C^4;
  - the infinitesimal non-symmetry of g_-.
- **Established within the stated class:** the stabilizer classification. Its R = id step now spells out c_2 = c_3 = 0 and why U is unitary.
- **Conditional (on MN Thm 3.1):** the Euler classification on 𝔥_fl.
- **Input:**
  - (a) the restriction to the inherited-symmetry class as the selector of j_P (now stated in the payload);
  - (b) the trace form as the real inner product, and the symplectic form built from it and j_P (now stated);
  - (c) e, e_υ and 𝔎_R;
  - (d) "positive" relative to a spatial x_0 translation;
  - (e) the scalar-field reading.
- **By construction:** L_fl ⊇ Y(L⊗e), and the vacuum being a restriction.
- **Unresolved:**
  - H_quad, as a Hamiltonian;
  - K_0 at noncentral Theta;
  - the vacuum from the matrix integral;
  - H_D and U_ent;
  - the dictionary assumption.

## Proposed changes

**File:** chapters/appH-microscopic-proofs.tex.
- **Placement.** One new paragraph, "\paragraph{Quadratic fluctuations of the rank-\(4\) point and their one-particle space.}", spliced directly after the item-179 paragraph and immediately before the unique two-line anchor.
- **Anchor:**
  ```
  \paragraph{Missing step.}<CRLF>
  An error-controlled identification of the algebraic inclusion generated
  ```
  It is at PRE line 1323 and is unique; the single-line form has 9 hits.
- **Preceding text.** The anchor is preceded by "...do not derive the dictionary assumption, and close nothing in Problem~A." followed by a blank line.
- **What is replaced.** Nothing; there are no stale passages.
- **Source of the text.** The text is payload_src_r2.tex (LF), in CRLF form in payload-r2.bin. The r1→r2 diff is in payload-r1-r2.diff.
- **Refs and cites.** Refs: eq:Smatrix, def:matrix-coords-ext, def:rhoD, def:Uent (all defined). Cite: MorinelliNeeb2023Euler (present). No new label.
- **Closer.** The paragraph closes once: "...do not derive the dictionary assumption, and close nothing in Problem~A."

**bib:** no change. **Do not integrate r1** (INS 946d5387, POST 505960e4).

## Verification scripts

Reproduction pack (run from the repo root):

1. **`python proposals/182-a-rank4-fluct-onepart-intertwiner/edit182_r2.py`**
   - Expected final line: `EDIT182 R2 DONE` (edit182-r2.out).
   - Pins the r1 source (sha1 5ba11d49..., 12,520 B; read only).
   - The renames run with pinned counts 9/12/5/14/1/1/1/1/1/1/1. The six sentence edits F5, F3, F4, F6 and snippets 1 and 2 are each applied once.
   - The bare-h check is clean, and its control fires.
   - 8 stale r1 strings are absent, and each new block occurs once.
   - Backslash accounting: 862 -> 954, which matches the per-edit deltas.
   - Output: payload_src_r2.tex, sha1 63101acaddc4d3a089b9a189844267dd0057dcec, 14,018 B, 73 lines.
2. **`python proposals/182-a-rank4-fluct-onepart-intertwiner/make182_r2.py`**
   - Expected final line: `MAKE182 R2 DONE` (make182-r2.out).
   - `payload guards: CLEAN`, with all 23 kit `CTRL-FIRED` lines.
   - 18 extra forbidden guards, each `CTRL-FIRED`. New in r2: S2-is-Hquad, dyn-selected, stale \mathsf K, stale \mathfrak h_{\mathrm P}, stale \mathcal L_{\mathrm P}, and bare V. 5 negative controls stay silent.
   - Hygiene: `escape-survival: CLEAN`; backslash count `source 954 = payload 954`; 8 escape-survival controls fired; 0 control bytes (control fired); ASCII; no bare CR or LF.
   - `required-tokens (46): CLEAN`, including both snippet sentences pinned at their stated places (each preceded by its anchor sentence plus CRLF). 15 required-token controls fired.
   - Refs and cites: 4 refs defined; 1 cite; no new label.
   - `notation-collision (14 new symbols vs sec:status-A of PRE): CLEAN`, with 10 collision controls fired.
   - Rename checks:
     - \mathsf K appears 21 times outside sec:status-A and 0 times in the payload.
     - \(V\) appears 8 times in sec:status-A as the derived plane, and there is no bare V in the payload.
     - The letter h appears only in h_{\mathrm P} and \mathfrak h (control fired).
   - 18 reused definitions and back-referenced remarks are present before the anchor; the reused-symbol control fired.
   - Hashes:
     ```
     PRE   sha1 933c6dcb66bcb2906917f98bc5a52d4cb315f2b0  1110647 B
     INS   sha1 b93dccf25c72d07639bbc61cf2dd8dfa1ef46be7  14091 B  CRLF=73
     POST  sha1 d2f8e11c5bde3947db6eb7f5df677ac6d6f67834  1124738 B
     anchor PRE line 1323, POST line 1396; payload POST lines 1323-1395
     POST recomputed by slicing and by replace(anchor, INS+anchor): OK
     BIB POST = PRE 998b517f4569af2a6923c067ed5ec48f603ab4f3 42597 B
     ```
3. **`python scripts/payload_kit.py selftest`**
   - Expected: `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
4. **Certificate** (cert182-r2.out), run over the CURRENT tree:
   - Command: `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/182-a-rank4-fluct-onepart-intertwiner/appH-spliced-r2.tex bib/namcg.bib=bib/namcg.bib --probe "Quadratic fluctuations of the rank" --probe "The symplectic form of the Weyl operators"`
   - Expected output:
     ```
     sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
     undefined citations: 0, undefined references: 0, multiply defined: 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
     Output written: 515 pages
     probe 'Quadratic fluctuations of the rank': 1
     probe 'The symplectic form of the Weyl operators': 1
     git diff --check rc=0; control FIRED; scratch removed
     CERT PASS
     ```
5. **Unchanged from r1, not re-run** (the renames do not touch them):
   - `s182_sym.py` gives **24 PASS lines + ALL PASS** (s182_sym.out, sha1 092d5081bb637a29d4310ba01bd049838bb10591).
   - `s182_num.py` gives ALL PASS (s182_num.out, sha1 69add476dd1bd1a50c591540b48f93c4e9c2f17a).
6. **Generator history.** make182_r2.py was patched twice before its first successful run, by fix_make182_r2a.py and fix_make182_r2b.py; each edit was applied once. The patches fixed the bare-V regex, the back-reference window, and the line-wrapped derived-plane anchor.
   - Hashes: 3a44042f (initial), 3eaa1fb0 (after a), 1d856780 (final, the one that produced the outputs). The pre-fix bytes are kept in the session scratchpad.
   - All backslash text was written with the Write tool as raw literals.
   - make182_r2.py contains no control bytes.
   - The r1 files and fix_*_r1.py were neither edited nor run.

## Decisions Taken

- **Rename set.**
  - 𝖪 -> 𝖣: 0 uses anywhere in appH. The alternatives were rejected: 𝖰 sits next to 𝗊, 𝖬 next to 𝓜_0, 𝖧 next to H_quad, 𝖤 next to E_k, 𝖮 next to 𝓞 in the same paragraph, and 𝖶 next to w_k.
  - h -> 𝖾 (the review's example): 0 uses in appH; it is distinct from the group identity e by font.
  - 𝔥_P -> 𝔥_fl.
  - 𝓛_P -> 𝓛_fl, for consistency, so that "P" in this paragraph means only the Plancherel flow (h_P, j_P).
- **The snippet's V -> 𝖵.** In sec:status-A, \(V\) is the derived plane of the same rank-4 background. Inserting a second meaning one section later is the kind of collision finding 2 targets. This is the only departure from "verbatim" beyond the h/𝔥_P renames the review licensed.
- **Wording of finding 4.** I added "U is unitary, since an antiunitary U reverses the sign of the brackets". This makes the restriction to unitary U, already implicit in r1 ("a unitary U"), a derived step rather than a silent one.

## Milestone assessment

Routine (no MILESTONE trigger).
- **What it is.** A conditional, input-dependent part of the L1317 requirement. It gives the G_- intertwiner into a fluctuation one-particle space that is selected by the stated inherited-symmetry input and the trace form.
- **What it does not supply.** It does not supply H_quad, the restriction of K_0, or the Missing step.
- **What it shows.** The item-176 vacuum is functorially the restriction of the flow's ground state, once the isometry is chosen.
- **r1 overstatements withdrawn.** r1's "supplies H_quad" and "dynamically selected" are withdrawn.

## Status-label recommendation

- **Current critical-path set** (ch17 and the problem-ledger appendix): A, B, C, D1, E, F, G-derived and N.
- **Label changes:** none.
- **Problem A** remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

Ranked derivation-first; these are the open avenues of review-r1:
1. **The one-particle operator of K_0 on Y(H_- ⊗ e).** This needs K_0 at operator-valued Theta.
2. **A matrix-integral weight about this point that selects j_P** (or another j_V). This would replace input (a) and supply the Hamiltonian that S_2 is not.
3. **A gauge-invariant vector sector carrying a unitary G_- action.** This relaxes the two-action scope of the dichotomy.
4. **Matrix data selecting e_υ and 𝔎_R.**
5. **Bottom: the Euclidean D_H spectrum.** Its only plausible outcome is a stability statement.

## Special instructions for the gatekeeper

- **Check the text.**
  - Verify that the two snippet sentences match the review text apart from the renames h -> \mathsf e, 𝔥_P -> \mathfrak h_{\mathrm{fl}}, and V -> \mathsf V. The V rename is beyond the review's list; it is justified by the derived-plane collision at appH L221.
  - Check the F4 derivation (c_2 = c_3 = 0, and U unitary) and the F3 reparameterisation (the R vs R^{-1} direction).
- **Must not be asserted:**
  - that S_2 is H_quad;
  - that j_P is selected by S_2 alone;
  - that G_- is a symmetry of S_2;
  - that the vacuum is derived;
  - that the vector dichotomy covers actions other than the two natural ones;
  - any H_D, U_ent or dictionary claim.
- **Re-check:**
  - INS b93dccf2..., POST d2f8e11c... from PRE 933c6dcb...;
  - the certificate on the current tree.
