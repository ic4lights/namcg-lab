# Proposal 193-a-rank4-family-lifting, round 1

**Insert-only package.** This package adds one new paragraph to the problem-ledger
appendix next to Problem A's ledger section. It does **not** change any existing
definition, assumption, scope statement or status passage; no existing sentence is
edited or removed. (No first-lines full-scan declaration is therefore triggered;
the change is a single insert-only block anchored to text that already exists.)

## Result

A precise, verifiable **lifting theorem** for the candidate one-particle-space
family of the rank-\(4\) point.

Let \(\mathsf V=\mathcal M_\varphi\) be the multiplication by a unimodular
\(\varphi(\mathsf q)\) on \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\)
obeying the family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\),
so that \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) acts on the
Hilbert--Schmidt kernels by multiplication by \(\varphi(\mathsf q)\). Then:

1. **(forward, constructive)** \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) is
   induced by conjugation with a Weyl-pair unitary \(U_{\alpha,n}\) (which on
   kernels multiplies by \(u(\zeta)=|\zeta|^{\mathrm i\alpha}e^{\mathrm in\vartheta}\))
   **iff** \(u(\zeta)\overline{u(\zeta')}=\varphi(\zeta'/(\zeta-\zeta'))\).
2. **(reduction)** Putting \(\zeta'=t\zeta\) turns this into the homomorphism
   equation \(\Phi(t\zeta)=\Phi(t)\Phi(\zeta)\) for
   \(\Phi(t)=\varphi(t/(1-t))\), i.e. a continuous homomorphism
   \(\mathbb C^\times\to S^1\).
3. **(classification)** The continuous (equivalently measurable) characters of
   \(\mathbb C^\times\cong\mathbb R_{>0}\times S^1\) are
   \(\Phi(\zeta)=|\zeta|^{\mathrm is}e^{\mathrm in\arg\zeta}\), \(s\in\mathbb R\),
   \(n\in\mathbb Z\). Hence the **lifted family members are exactly**
   \[\varphi(\mathsf q)=\bigl(|1+\mathsf q|/|\mathsf q|\bigr)^{\mathrm i\alpha}
     e^{\mathrm in\arg((1+\mathsf q)/\mathsf q)},\qquad\alpha\in\mathbb R,\ n\in\mathbb Z,\]
   the two-parameter Weyl-pair group transported by \(\mathcal Y\).
4. **(the recorded flow and the recorded counterexample)** The selecting flow
   \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) is the case \(\alpha=2t\),
   \(n=0\), exactly as appH L1123--1124 and L1363 already record; the family
   member of appH L1374 given by \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\)
   **violates** the homomorphism equation and does **not** lift.
5. **(bridge)** The symmetry class of appH L1354--1358 forces its \(U\) to be a
   unimodular constant times \(|\zeta|^{\mathrm i\alpha}e^{\mathrm i\beta\vartheta}\),
   \(\beta\in\mathbb Z\) — exactly the \(U_{\alpha,\beta}\) — so the
   symmetry-class conjugations are precisely the lifted family members, and the
   recorded classification (appH L1359) singles out the flow as the unique
   continuous symmetry of the action in this class for the time index on
   \(E_2\) or \(E_3\).

**What is NOT established.** The selection of \(\mathsf j_{\mathrm P}\) is
**not** derived. The principle that selects it — appH L1374, "so
\(\mathsf j_{\mathrm P}\) is selected only by requiring a symmetry of the action
that fixes the background" — remains the stated input (a). The lifting theorem
characterises the *action–family symmetry structure* (which candidate family
members are Weyl-pair conjugations); it does not elevate input (a) to a
derivation, does not prove the stated symmetry class is the full symmetry group
of the action, and closes nothing in Problem~A. The regularity hypothesis
(continuous/measurable \(u\)) is stated with the theorem; non-measurable
characters exist but are not physically relevant and are excluded.

## Target and status

- **Chosen target:** the chain-4 head frontier edge
  `A.map.rank4-stabilizer-symmetry-derivation` (`reports/graph/frontier.yaml`
  L1923--1941; state `untried`, rank 3). Its `requires_symbols`: "a symmetry of
  the action that FIXES THE BACKGROUND, derived from the matrix integral rather
  than assumed — the datum that currently selects \(\mathsf j_{\mathrm P}\) at
  appH L1374 (input (a))". Its `missing_inputs`: "no source derives any symmetry
  datum that fixes the background from the matrix integral ... Deriving it, or
  proving it cannot be derived from anything the matrix theory determines, is the
  package".
- **Parent problem:** Problem A (matrix-to-modular map), `chapters/appH-microscopic-proofs.tex`
  L15--20 — **OPEN**, **CRITICAL PATH** for the matrix-derived label, completion
  **PROGRAMME CONDITIONAL**. Chapter 17 (`chapters/ch17-agenda.tex` L377--392)
  requires a derivation specifying the Hilbert space, Weyl map, continuum limit
  and error at each order in \(\Theta\). This package is **PROGRAMME-CONDITIONAL**
  in scope: it is a bounded sub-result inside Problem A and changes no label.
- **Dependencies:** appH L1323--1394 (the fluctuation/selection paragraph:
  \(S_2\), \(\mathsf D\), \(\mathsf j_{\mathrm P}\), \(\mathfrak h_{\mathrm{fl}}\),
  the family and the stated selection input at L1374); appH L1096--1164 (the
  Plancherel weight and the modular flow, L1123--1124); appH L164--174 (the
  Weyl-pair unitaries \(U_{\alpha,n}\)); ch03 L143 `eq:Smatrix`; the item-192
  paragraph appH L1619--1634 and its review's binding constraints.

### Route choice and justification (from current sources)

The dispatch offered two live routes. I chose route (i), the chain-4 head edge,
over route (ii), the ch17-named continuum-limit component, for three source-grounded
reasons:

1. **Feed quality (literature).** The scout report `reports/sme-scout-20261211-1156.md`
   records a one-sided structural asymmetry: the stabilizer-symmetry route has a
   "thin but real published counterpart class" (Hanada–Holden–Knaggs et al.
   arXiv:2112.11398; the polarized-IKKT line; Ciceri–Proust–Samtleben broken-symmetry
   Ward identities) usable as *mechanism-shape templates*, while the continuum-limit
   component has "no published mechanism AND no published obstruction" under any
   phrasing tried (scout L19--20, L65). Choosing the continuum limit now would be
   "the more researcher-origination-heavy package" (scout L21).
2. **Derivation-first dispatch priority (2026-11-20).** The head edge is the
   frontier's named derivation-grade direction ("elevate input (a) to a derivation
   from the matrix integral", `frontier.yaml` L1924, L1938); the continuum component
   is an unminted blocked gap (`A.identification-and-continuum`, `lead_post116b`)
   that "only a researcher-originated sub-problem with its own src unblocks".
3. **Binding constraints are stated for route (i).** The edge carries the
   item-192 review's can/cannot-consume list (`review-r1.md` L80), which this
   package respects (see *Decisions Taken* and *Special instructions*).

The scout's expected sub-lemma form for route N1 was "a derived symmetry of the
matrix action ... that is **not** a member of the appH L1374 family". This package
takes a different, verifiable angle: it characterises the *overlap* of the family
with the recorded symmetry class (which family members **are** Weyl-pair
conjugations). This is the derivable content inside the recorded symmetry class;
a genuinely non-family symmetry lies outside the class the manuscript records
(see *Remaining open step*).

## Source reading

**Digest + targeted reads.** `scratch/digest.md` is current (head `72b3d43`,
`dirty-chapters: no`; appH 5975 lines). Read in full: the Problem A ledger entry
and fluctuation/selection paragraph (appH L1323--1394), the Plancherel-weight /
modular-flow paragraph (appH L1096--1164), the Weyl-pair paragraph (appH
L164--174), the item-191/192 paragraphs and Missing step (appH L1600--1644), the
Problem A criterion and completion criterion (ch17 L370--419, L660--759),
`eq:Smatrix` (ch03 L139--169), the head edge and the consumed edge
(`frontier.yaml` L1899--1941), the item-192 review can/cannot-consume list
(`proposals/192-.../review-r1.md` L64--80), and the scout report
(`reports/sme-scout-20261211-1156.md`). No file was unreadable. This is **not** a
full scan; the package changes no definition, assumption, scope statement or
status passage, so a full scan is not triggered (CLAUDE.md source-reading protocol
3). The appH PRE pin was re-hashed live before anchoring:
sha1 `26d74cf07a5a7fdd987a2acdf846d7d3cfe1c985`, 1,171,481 B.

## Research and reasoning

**The family and the conjugation condition.** A family member
\(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) with \(\mathsf V=\mathcal M_\varphi\)
acts on kernels by \(\mathsf a(\zeta,\zeta')\mapsto\varphi(\mathsf q)\,
\mathsf a(\zeta,\zeta')\), \(\mathsf q=\zeta'/(\zeta-\zeta')\). Conjugation by a
Weyl-pair unitary \(U_{\alpha,n}=\mathcal M_u\), \(u(\zeta)=|\zeta|^{\mathrm i\alpha}
e^{\mathrm in\vartheta}\), acts on kernels by
\(\mathsf a(\zeta,\zeta')\mapsto u(\zeta)\,\mathsf a(\zeta,\zeta')\,
\overline{u(\zeta')}\). The two agree for every Hilbert--Schmidt \(\mathsf a\)
iff \(u(\zeta)\overline{u(\zeta')}=\varphi(\zeta'/(\zeta-\zeta'))\) on the open
set \(\zeta\zeta'(\zeta-\zeta')\neq0\). This is an established pointwise identity
(the kernels determine the operator).

**Reduction to a character equation.** Setting \(\zeta'=t\zeta\) (\(t\in
\mathbb C\setminus\{0,1\}\)) makes the right-hand side
\(\varphi(t/(1-t))=:\Phi(t)\) independent of \(\zeta\), so
\(u(\zeta)/u(t\zeta)=\Phi(t)\) for all \(\zeta\). Evaluating at \(\zeta=1\) and
substituting back gives \(\Phi(t\zeta)=\Phi(t)\Phi(\zeta)\): \(\Phi\) is a
homomorphism \(\mathbb C^\times\to S^1\). This is an established algebraic
reduction (verified symbolically and on random grids).

**Classification of the characters.** \(\mathbb C^\times\cong\mathbb
R_{>0}\times S^1\) as a Lie group. A continuous homomorphism to \(S^1\) restricts
to \(r\mapsto r^{\mathrm is}\) on \(\mathbb R_{>0}\) (since
\(\mathbb R_{>0}\cong\mathbb R\) via \(\log\) and the continuous characters of
\(\mathbb R\) are \(t\mapsto e^{\mathrm ist}\)) and to \(z\mapsto z^n\),
\(n\in\mathbb Z\), on \(S^1\) (the compact case forces an integer winding). Hence
\(\Phi(\zeta)=|\zeta|^{\mathrm is}e^{\mathrm in\arg\zeta}\). Measurable
homomorphisms are continuous (a standard fact), so the measurable case gives the
same set. This is an established Lie-theoretic classification.

**The lifted family.** Undoing \(\Phi(t)=\varphi(t/(1-t))\) with
\(t=\mathsf q/(1+\mathsf q)\) and using the two recorded identities
\(|\zeta|/|\zeta'|=|1+\mathsf q|/|\mathsf q|\) and
\(\arg\zeta-\arg\zeta'=\arg((1+\mathsf q)/\mathsf q)\) (appH L1363) gives
\(\varphi(\mathsf q)=(|1+\mathsf q|/|\mathsf q|)^{\mathrm i\alpha}
e^{\mathrm in\arg((1+\mathsf q)/\mathsf q)}\). The lifted \(\varphi\)
automatically satisfy the family condition \(\varphi(\mathsf q)=
\overline{\varphi(-1-\mathsf q)}\) (oddness of the logarithm under
\(\mathsf q\mapsto-1-\mathsf q\)), and the family condition is *necessary* for the
lifting equation to be consistent under \(\zeta\leftrightarrow\zeta'\). Both are
verified.

**The flow and the counterexample.** The flow's \(\mathsf q\)-multiplier is
\((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}\) (appH L1363), i.e. \(\alpha=2t\),
\(n=0\) — in the lifted set, matching appH L1124 ("the flow lies in the family
\(U_{\alpha,n}\), on its one-parameter subgroup \(n=0\)"). The example
\(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) (appH L1374) gives
\(\Phi(t)=e^{\mathrm is\operatorname{Im}(t/(1-t))}\), which is **not**
multiplicative; equivalently the cocycle condition
\(F(\zeta,\zeta')F(\zeta',\zeta'')=F(\zeta,\zeta'')\) fails (verified numerically,
min residual \(10^{-2}\)). A non-linear family member \(\varphi=e^{\mathrm is(\operatorname{Im}\mathsf q)^3}\),
which *does* satisfy the family condition, also fails the cocycle condition
(verified). So the lifted sub-family is a proper, strictly smaller subset of the
candidate family.

**The bridge to the symmetry class.** appH L1358 forces the symmetry-class \(U\)
to be a unimodular constant times \(|\zeta|^{\mathrm i\alpha}e^{\mathrm i\beta\varphi}\),
\(\beta\in\mathbb Z\) — exactly the \(U_{\alpha,\beta}\). So the symmetry-class
conjugations (their \(U\)-part) are precisely the lifted family members, and
appH L1359 records the flow as the unique continuous symmetry of the action in
this class for the time index on \(E_2\) or \(E_3\). This is a combination of
recorded results with the lifting theorem; the lifting theorem's new content is
the *general* iff characterisation and the *converse* (only the lifted \(\varphi\)
lift), which appH does not state.

**Genuinely from the matrix integral, not a restatement of the flow.** The
dispatch's test for this edge. The lifting theorem is a statement about the
conjugation structure of the matrix action (which family members are induced by
the recorded Weyl-pair conjugations); it is derived from the kernel action and the
character classification, not from the flow's known form. The flow case is recorded
(appH L1124), so the theorem is *not* a restatement of it; the new content is the
full characterisation plus the converse, which excludes the recorded counterexample
\(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\).

**Comparison with the original target.** The edge asks for the symmetry datum
"derived from the matrix integral rather than assumed", or a proof it cannot be
derived. This package derives the *action–family symmetry structure* (a bounded
sub-lemma) and leaves the *selection principle* (input (a)) as an input. It is
therefore a partial, honest advance, not a closure.

## Claim classification

Tagged per rule 6 (established / conditional / input / conjecture / unresolved).

- **C1 (established).** The conjugation condition
  \(u(\zeta)\overline{u(\zeta')}=\varphi(\zeta'/(\zeta-\zeta'))\) is necessary and
  sufficient for \(\mathcal Y(1\otimes\mathcal M_\varphi)\mathcal Y^*\) to be
  induced by conjugation with the multiplication operator \(\mathcal M_u\).
  *(Pointwise kernel identity; derived.)*
- **C2 (established).** The substitution \(\zeta'=t\zeta\) reduces C1 to the
  homomorphism equation \(\Phi(t\zeta)=\Phi(t)\Phi(\zeta)\). *(Algebraic; derived
  and verified.)*
- **C3 (established).** The continuous/measurable characters of
  \(\mathbb C^\times\) are \(\Phi(\zeta)=|\zeta|^{\mathrm is}e^{\mathrm in\arg\zeta}\),
  \(s\in\mathbb R\), \(n\in\mathbb Z\). *(Standard Lie theory; measurable
  homomorphisms are continuous.)*
- **C4 (established, hypothesis: continuous/measurable \(u\)).** The lifted family
  members are exactly
  \(\varphi(\mathsf q)=(|1+\mathsf q|/|\mathsf q|)^{\mathrm i\alpha}
  e^{\mathrm in\arg((1+\mathsf q)/\mathsf q)}\). *(From C1--C3; the converse is
  conditional on the regularity hypothesis, stated with the theorem.)*
- **C5 (established; recorded).** The flow is the case \(\alpha=2t\), \(n=0\).
  *(appH L1123--1124, L1363; re-derived here.)*
- **C6 (established).** \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) and
  \(\varphi=e^{\mathrm is(\operatorname{Im}\mathsf q)^3}\) satisfy the family
  condition but violate the homomorphism/cocycle equation, so do not lift.
  *(Derived and verified numerically.)*
- **C7 (established).** The symmetry-class \(U\) (appH L1358) are exactly the
  \(U_{\alpha,\beta}\), so the symmetry-class conjugations are the lifted family
  members. *(From appH L1358 + C4.)*
- **C8 (established; recorded).** The flow is the unique continuous symmetry of
  the action in the class for the time index on \(E_2\) or \(E_3\).
  *(appH L1359; cited, not re-derived.)*
- **C9 (established).** The family condition
  \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) is necessary for lifting
  and is satisfied by every lifted \(\varphi\). *(appH L1374; derived here.)*
- **I1 (input).** The selection principle (input (a), appH L1374): "\(\mathsf j_{\mathrm P}\)
  is selected only by requiring a symmetry of the action that fixes the
  background". *Stated input; not derived by this package.*
- **I2 (input).** The symmetry class of appH L1354 (transformations
  \(X_k\mapsto R_k{}^lUX_lU^*+c_k\) preserving the action and fixing the
  background) is a stated restriction; this package does not derive it as the full
  symmetry group of the action.

Counts: **established 9** (C1--C9), **input 2** (I1--I2), **conditional 0**
(separate), **conjecture 0**, **unresolved 0** (the regularity hypothesis is
stated with C4; the "fixes the background" reading is a scope limitation recorded
under *Remaining open step*, not a claim).

## Proposed changes

**One file: `chapters/appH-microscopic-proofs.tex`.** Insert-only.

- **Anchor (unique two-line form, occurs exactly once; re-hashed live):**
  `\paragraph{Missing step.}` followed by the line beginning
  `An error-controlled identification of the algebraic inclusion generated`
  (appH PRE L1636--1637). The single-line heading `\paragraph{Missing step.}`
  occurs 9 times and is **never** the anchor.
- **Insertion point:** immediately **before** the anchor, i.e. after the
  item-192 paragraph (appH PRE L1619--1634, which ends
  `... and close nothing in Problem~A.`) and before the Missing step. The anchor
  is preceded by a CRLF blank line (verified).
- **What is kept:** everything. The item-191 paragraph (L1605--1617), the
  item-192 paragraph (L1619--1634), the fluctuation/selection paragraph
  (L1323--1394), the Plancherel-weight paragraph (L1096--1164), the Weyl-pair
  paragraph (L164--174) and the Missing step (L1636--1643) are unchanged. No
  equation is removed or replaced.
- **Payload source:** `proposals/193-a-rank4-family-lifting/payload_src_r1.tex`
  (LF, sha1 `59a73e6a1ef573949710cc5f6dfd22817ceda522`, 3635 B, 21 lines). The
  CRLF-normalised insertion is sha1 `b47ec995b71c17a0b5b71bd218ffc8dde10365ce`,
  3659 B. Splice is insert-only: POST sha1
  `a2ec45688de816adb1aaa92f9cdd20f8b9a4dd0b`, 1,175,140 B = PRE + 3659 B; POST
  minus the INS slice equals PRE byte-exact.
- **Stale passages elsewhere:** none (insert-only; no existing text becomes stale).

The inserted block (fenced `latex`; the integrator normalises EOL to CRLF):

```latex
\paragraph{The candidate family members induced by the recorded Weyl-pair conjugations are exactly the \(U_{\alpha,n}\) subgroup.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the Weyl-pair unitaries \(U_{\alpha,n}\) of the paragraph on Weyl pairs, the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) and the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) of the paragraph on quadratic fluctuations of the rank-\(4\) point.
Let \(\mathsf V\) be the multiplication by a unimodular \(\varphi(\mathsf q)\) obeying the family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\); the family member \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) acts on the Hilbert--Schmidt kernels by \(\mathsf a(\zeta,\zeta')\mapsto\varphi(\mathsf q)\,\mathsf a(\zeta,\zeta')\).
It coincides with conjugation by a Weyl-pair unitary \(U_{\alpha,n}\), which on kernels multiplies by \(u(\zeta)=|\zeta|^{\mathrm i\alpha}e^{\mathrm in\vartheta}\) with \(\vartheta\) the argument of \(\zeta\), exactly when
\[
u(\zeta)\,\overline{u(\zeta')}=\varphi\bigl(\zeta'/(\zeta-\zeta')\bigr)
\]
for all \(\zeta,\zeta'\) with \(\zeta\zeta'(\zeta-\zeta')\neq0\).
Putting \(\zeta'=t\zeta\) makes the right-hand side independent of \(\zeta\), so \(\Phi(t)=\varphi(t/(1-t))\) obeys the homomorphism equation
\[
\Phi(t\zeta)=\Phi(t)\,\Phi(\zeta),
\]
a continuous homomorphism \(\mathbb C^\times\to S^1\); the characters of \(\mathbb C^\times\cong\mathbb R_{>0}\times S^1\) are \(\Phi(\zeta)=|\zeta|^{\mathrm is}e^{\mathrm in\arg\zeta}\) with \(s\) real and \(n\) an integer, and measurable homomorphisms are continuous.
Hence the lifted members are exactly
\[
\varphi(\mathsf q)=\bigl(|1+\mathsf q|/|\mathsf q|\bigr)^{\mathrm i\alpha}e^{\mathrm in\arg((1+\mathsf q)/\mathsf q)},\qquad\alpha\in\mathbb R,\ n\in\mathbb Z,
\]
by \(|\zeta|/|\zeta'|=|1+\mathsf q|/|\mathsf q|\) and \(\arg\zeta-\arg\zeta'=\arg((1+\mathsf q)/\mathsf q)\); the flow is the case \(\alpha=2t\), \(n=0\), which the paragraph on the Duflo--Moore operator records, and the example \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) of the family paragraph violates the homomorphism equation and does not lift.
The symmetry class of the paragraph on quadratic fluctuations forces its \(U\) to be a unimodular constant times \(|\zeta|^{\mathrm i\alpha}e^{\mathrm i\beta\vartheta}\), \(\beta\in\mathbb Z\), which are exactly the \(U_{\alpha,\beta}\), so the symmetry-class conjugations are the lifted family members, and the recorded classification singles out the flow as the unique continuous symmetry of the action in this class for the time index on \(E_2\) or \(E_3\).
These are an exact functional-equation characterization of the lifted sub-family, an exact identification of the symmetry-class conjugations with it, and exact symbolic and finite-grid computations.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), elevate the symmetry input to a derivation from the matrix integral, prove that the stated symmetry class is the full symmetry group of the action, address the reading of a background fixed when the flow shifts \(X_0\) by \(2\ell t\), treat a regulated trace, interactions or symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

The payload carries **zero** `Status` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`
tokens (enforced by the generator's status-token guard and its positive control),
no `\label`, no `\cite`, and closes with the scoped sentence "and close nothing in
Problem~A." The two `\ref`s used (`def:rhoD`, `def:Uent`) are existing labels
(verified against `pk.chapter_labels()`, 598 labels; the same two the item-191/192
closers use).

## Verification scripts

All under `proposals/193-a-rank4-family-lifting/`. Run from the repository root.

1. **`verify_lifting_r1.py`** — the mathematics. Checks, symbolically (sympy) and
   on random grids (numpy): the \(q\)-substitution identities (A); the lifting
   equation for the lifted \(u,\varphi\) including the flow subgroup (B); the family
   condition for the lifted \(\varphi\) (C); the homomorphism equation and the
   multiplicative structure (D); the non-lifting of \(e^{\mathrm is\operatorname{Im}\mathsf q}\)
   and of the non-linear \((\operatorname{Im}\mathsf q)^3\) family member via the
   cocycle condition (E, G); and a finite tensor-model check that the conjugation
   kernel equals the family kernel exactly when the lifting equation holds (F).
   Includes an injected positive control proving the check machinery fires.
   - Re-run: `python -I proposals/193-a-rank4-family-lifting/verify_lifting_r1.py`
   - Expected invariant output: every line `[OK ]` except the single deliberate
     control line `[FAIL] CTRL positive control (must report FAIL) (control)`,
     followed by `[OK ] CTRL positive control fired and was removed`; final line
     `ALL CHECKS PASS`; exit code 0. **29 real checks, 0 genuine failures.**
     Saved output: `verify_lifting_r1_output.txt`.
2. **`make193_r1.py`** — the payload generator. Pins PRE (sha1 + length), runs the
   kit self-test, the SRC/INS pins, an independent CRLF re-derivation, the
   escape-survival guard, ten content pins each with a mutation control, negative
   pins (no closure language, no labels, no cites, no status tokens), the kit
   payload guards and `check_payload` (all 23 kit positive controls), the canonical
   insert-only splice with POST byte accounting, and anchor/uniqueness/
   blank-line/idempotence controls. Writes `appH-spliced-r1.tex` and `splice-r1.txt`.
   - Re-run: `python proposals/193-a-rank4-family-lifting/make193_r1.py`
   - Expected: `SELFTEST PASS (23 positive controls fired ...)`, all `GUARD`/`CTRL`
     lines, `POST sha1 a2ec4568... 1175140 B (PRE + 3659 B)`. Saved output:
     `make193_r1-out.txt`; report: `splice-r1.txt`.
3. **`cert193_r1.py`** — the out-of-repo compile certificate. Copies the sources
   to a scratch tree outside the repository, replaces appH with the spliced POST
   bytes, runs `pdflatex; bibtex; pdflatex; pdflatex`, scans the log, probes the
   PDF text and runs `git diff --check` in a throwaway repository.
   - Re-run: `python -X utf8 proposals/193-a-rank4-family-lifting/cert193_r1.py`
   - Expected: `CERT PASS`; `rc=[0,0,0,0]`; 0 undefined citations/references,
     0 multiply defined; **0 Overfull \hbox > 2.0pt (max 0.000pt)**; 529 pages;
     all four probes present; `git diff --check rc=0`; the trailing-space control
     fires. Saved output: `cert193_r1-out.txt`.

**Reproduction pack (mechanical, before re-deriving).**
```
cd <repo-root>
python -I proposals/193-a-rank4-family-lifting/verify_lifting_r1.py   # -> ALL CHECKS PASS, exit 0
python proposals/193-a-rank4-family-lifting/make193_r1.py             # -> POST sha1 a2ec4568..., 1175140 B
python -X utf8 proposals/193-a-rank4-family-lifting/cert193_r1.py     # -> CERT PASS, 0 overfull >2pt
```
Expected invariants: lifting-equation residual < \(10^{-8}\) on the grid;
cocycle residual for \(e^{\mathrm is\operatorname{Im}\mathsf q}\) > \(10^{-3}\)
(min \(1.0\times10^{-2}\)); splice byte delta = 3659 = len(INS); compile 0
overfull > 2pt.

## Decisions Taken

- **Route (i) over route (ii).** Chose the chain-4 head edge
  `A.map.rank4-stabilizer-symmetry-derivation` over the continuum-limit component.
  Reason: the scout's one-sided feed-quality asymmetry (stabilizer side has
  template-level published feeds; continuum side has neither a published mechanism
  nor obstruction) and the derivation-first directive (the head edge is the named
  derivation-grade direction; the continuum component is an unminted blocked gap
  needing a researcher-originated sub-problem). Rejected alternative: originating
  the continuum sub-problem now, which the sources name as the only unblocking
  route but for which no published feed exists.
- **Angle: the family–symmetry-class overlap, not a non-family symmetry.** The
  scout's expected N1 sub-lemma was a derived symmetry *not* in the appH L1374
  family. I took the verifiable angle inside the recorded symmetry class: which
  family members *are* Weyl-pair conjugations. Reason: a genuinely non-family
  symmetry lies outside the class the manuscript records (the class restricts \(U\)
  to multiplication operators, appH L1358), so it is not derivable from the
  recorded data without a new src; the overlap characterisation is derivable now.
  Rejected alternative: attempting to derive a non-family symmetry, which would
  require importing structure the manuscript does not record.
- **Respect constraint (ii) by not claiming trace-level selection.** The
  item-192 review's constraint (ii) (`review-r1.md` L80) says a symmetry that
  *selects* \(\mathsf j_{\mathrm P}\) must not be a family member, at the
  trace-functional level (C1). This package makes **no** trace-level selection
  claim: it characterises the *action-level* symmetry structure and leaves the
  selection principle (input (a)) as an input. The flow is treated as the recorded
  selecting symmetry (appH L1359/L1374), not as a newly derived selector.
- **Honest bound over closure.** The package reports the lifting theorem and
  explicitly does **not** claim to derive the selection or to close Problem A.
  Reason: the selection principle is not determined by the recorded quadratic data
  (items 191/192), and the symmetry class is a stated restriction. Rejected
  alternative: presenting the lifting theorem as a derivation of the datum.
- **Regularity hypothesis stated, not hidden.** The converse (only lifted
  \(\varphi\) lift) is conditional on \(u\) continuous/measurable; this is stated
  with the theorem rather than suppressed. Non-measurable characters are excluded
  as not physically relevant.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. The package is a bounded
derivation-grade sub-lemma (a characterisation of the action–family symmetry
structure) inside Problem A; it does not derive the selection datum, does not
close a critical-path step, and changes no label. It is not a candidate
breakthrough.

## Status-label recommendation

**None.** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL as printed (appH L16; ch17 L378). No status, priority or
completion label is changed or implied by this package. The current critical-path
set at the full-GR / matrix-derived scope (A, B, C, D1, E, F, G-derived, N) is
unaffected.

## Author decision needed

**None.** The package stays within the recorded core and the edge's binding
constraints; it introduces no new object, no core change and no scope change. The
remaining open step (below) is a research question, not an author decision.

## Remaining open step

To close the original target (the symmetry datum that selects \(\mathsf j_{\mathrm P}\)
derived from the matrix integral, or a proof it cannot be derived), one still
needs **one** of:

1. **A derivation of the selection principle (input (a), appH L1374).** The
   lifting theorem narrows the candidate set (the action symmetries within the
   family are the \(U_{\alpha,n}\) subgroup; the flow is the unique continuous one
   for the time index case), but the principle "a symmetry of the action that
   fixes the background selects \(\mathsf j_{\mathrm P}\)" is not determined by the
   recorded data. Deriving it would require a mechanism the matrix integral supplies
   (the scout's N1 template: an order parameter / stabilizer-of-the-vacuum derived
   from the dynamics), reduced to NAMCG's objects.
2. **A derivation that the symmetry class (appH L1354) is the full symmetry group
   of the action** (or an explicit statement of the larger class), so that the
   "unique continuous symmetry" conclusion (appH L1359) is not class-relative.
3. **A resolution of the "fixes the background" reading.** The flow shifts \(X_0\)
   by \(2\ell t\) (appH L1359), so it does not fix the background pointwise; the
   manuscript's "fixes the background" is the recorded reading (preserving the
   background's commutator structure along the \(X_0\) flow direction). This
   package does not address it.

**Upstream gating note.** The Missing step (appH L1636--1643, the
algebraic-inclusion / modular-Hamiltonian identification) is gated upstream on the
transport/transfer-relation derivation (item-192 review avenue (3), `frontier.yaml`
blocked gap `A.identification-and-continuum`). The lifting theorem here does **not**
transfer to that gating problem; it is a separate, downstream-in-scope characterisation
of the selection premise one hop below the Missing step.

## Special instructions for the gatekeeper

- **Scope limits.** The payload claims only the lifting theorem (C1--C9) and the
  bridge (C7). It does **not** claim: a derivation of the selection; that the flow
  "selects" at the trace-functional level; that the symmetry class is the full
  symmetry group; any step of the Missing step; any closure of Problem A. Do not
  read the bridge sentence as asserting that *all* family members are symmetry-class
  conjugations — it asserts the symmetry-class conjugations are exactly the lifted
  sub-family (a proper subset).
- **A pre-existing manuscript subtlety to re-check, not created here.** appH L1374
  states the family members "are not of the class above" (the symmetry class
  L1354--1361), while appH L1359 and L1123--1124 record the flow — which *is* a
  family member (L1363) — as a symmetry-class conjugation. The consistent reading
  is that L1374's "not of the class / give other one-particle spaces" applies to the
  family members whose positive complex structures give spaces **other than**
  \(\mathfrak h_{\mathrm{fl}}\) (e.g. \(e^{\mathrm is\operatorname{Im}\mathsf q}\)),
  excluding the flow (whose positive complex structure is \(\mathsf j_{\mathrm P}\),
  giving \(\mathfrak h_{\mathrm{fl}}\)). This package is consistent with
  L1358--1359/L1123--1124 and does **not** alter L1374; please verify the payload
  does not contradict L1374 under the intended reading, and flag if you read a real
  conflict.
- **Re-derive, do not trust, the classification.** The central step is C3 (the
  character classification of \(\mathbb C^\times\)) and its use in C4. Please
  re-derive the reduction C1→C2 and the converse C4 independently of the script; the
  script checks identities and the counterexamples, not the Lie-theoretic
  classification.
- **Parameter coverage.** `verify_lifting_r1.py` tests the lifting equation at
  several \((\alpha,n)\) including \(n\neq0\) and negative \(s\), and tests two
  non-lifting family members (linear and non-linear). Off-default values are
  covered; the cocycle teeth (E.1, G.2) have min residuals \(>10^{-3}\), well above
  the \(10^{-8}\) lifting tolerance, so the positive and negative results are
  separated by orders of magnitude.
- **What must not be asserted.** That the selection is derived; that input (a) is
  removed; that Problem A is closer to closed than a bounded sub-lemma; that the
  continuum-limit component is addressed.