# Proposal 194-a-rank4-selection-candidate-set, round 1

**Insert-only package.** This package adds one new paragraph to the
problem-ledger appendix next to Problem A's ledger section, immediately before
the Missing step. It does **not** change any existing definition, assumption,
scope statement or status passage; no existing sentence is edited or removed.
(No first-line full-scan declaration is therefore triggered by this package;
the change is a single insert-only block anchored to text that already exists.
Protocol 3(a) is due at this item's gatekeeper review — ordinal 118 — and the
package is built to be robust to it: every claim is exact and every passage
relied on below was read in full.)

## Result

A bounded sub-lemma package that **exactly characterizes the candidate
one-particle spaces** of the rank-\(4\) family, **determines the flow's
generator from the matrix data**, and **locates the selection principle
precisely** on the characterized candidate set.

Let \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\),
\(\mathsf q=\zeta'/(\zeta-\zeta')\), and let the candidate family be
\(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) for unitaries \(\mathsf V\) of
\(\mathfrak K\) commuting with the involution \(\mathsf e\mapsto
\bar{\mathsf e}(-1-\cdot)\) (appH L1374). Then:

1. **(odd-generator characterization, iff)** A one-parameter subgroup of the
   family that acts on \(\mathfrak K\) by multiplication is the multiplication
   \(\mathsf V_s\) by \(e^{\mathrm is\mathsf L}\) with \(\mathsf L\) a real
   function of \(\mathsf q\); it obeys the family condition
   \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) for every \(s\)
   **exactly when** \(\mathsf L(\mathsf q)=-\mathsf L(-1-\mathsf q)\). The
   candidate generators of multiplication subgroups are therefore exactly the
   odd real functions of \(\mathsf q\).
2. **(candidate spaces)** Via the recorded complex-structure mechanism
   (appH L1364: the \(\mathrm i\)-eigenspace lies in the positive spectral
   subspace of the generator), the candidate one-particle spaces of such
   subgroups are \(\mathfrak h_{\mathsf L}=\mathcal Y(\mathcal H\otimes
   L^2(\{\mathsf L>0\}))\). The flow is the case
   \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\), whose positive
   set \(\{\mathsf L_{\mathrm P}>0\}=\{\operatorname{Re}\mathsf q>-\tfrac12\}\)
   is exactly the set defining \(\mathfrak K_>\) (appH L1369), recovering
   \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\).
3. **(matrix determination)** \(\mathsf L_{\mathrm P}\) is matrix data: the
   flow is \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) (appH L1359), its
   kernel multiplier is \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}
   =e^{\mathrm it\mathsf L_{\mathrm P}}\) (appH L1363), \(h_{\mathrm P}\) is
   the Plancherel density (appH L1145), and the symmetry-class classification
   records the flow as the **unique** continuous symmetry of the action in the
   class that acts on the fluctuations for the time index on \(E_2\) or
   \(E_3\) (appH L1359). Among the odd generators, \(\mathsf L_{\mathrm P}\)
   is the one the matrix integral determines.
4. **(bounded non-derivability, exact hypothesis class)** The recorded
   functionals of \(S_2\) are blind to the family by the tensor-factor
   separation (item 191, appH L1605--1617), and the symmetry-class
   conjugations act on the kernels by the lifted multipliers (item 193 C7,
   appH L1654), hence commute with every candidate generator: the class action
   distinguishes no candidate. The selection of \(\mathsf j_{\mathrm P}\) —
   the assertion that the singled-out symmetry selects the physical
   one-particle space — is therefore **not determined by the recorded data on
   the characterized candidate set**; it remains the stated symmetry input (a)
   (appH L1374).

**What is NOT established.** The selection of \(\mathsf j_{\mathrm P}\) is
**not** derived; input (a) is **not** elevated to a derivation. The candidate-set
characterization is scoped to the family's **multiplication** one-parameter
subgroups (the odd-\(\mathsf L\) spaces); the full family of unitaries
\(\mathsf V\) commuting with the involution gives a larger candidate set that
this package does not characterize. The package does not prove the stated
symmetry class is the full symmetry group of the action, does not resolve the
reading of a background fixed when the flow shifts \(X_0\) by \(2\ell t\) (it
flags the tension without resolving it), and closes nothing in Problem~A.

## Gating check (hard rule 1)

**Question.** Is the selection principle (input (a), appH L1374) gated
**upstream** by the transport-relation/transfer-identity gap (the unrouted
lead), as it would have to be before this target can be attacked?

**Finding: NO.** The selection principle is not gated upstream by the
transport/transfer gap; the head edge stands and no pivot is required. I
re-derived this from the current sources:

1. **The Missing step does not mention the selection data.** The Missing step
   (appH L1658--1665) demands an error-controlled identification of the
   algebraic inclusion generated by \(K_0\) (or of \([\hat X,\Phi]\)) with
   \(H_D\) of a causal diamond or with \(U_{\mathrm{ent}}[I(A:B)]\), for the
   **general (non-quadratic)** matrix model before the composite metric is
   defined. It does not mention \(\mathsf j_{\mathrm P}\),
   \(\mathfrak h_{\mathrm{fl}}\), the candidate family, or the selection datum.
   The selection principle is a premise of the rank-4 **quadratic**
   fluctuation paragraph (appH L1374), one hop below, consumed by the head
   edge's own target.
2. **The recorded gating relation runs the other way and stops at the Missing
   step.** The ledger records the transport/transfer derivation as gating the
   **Missing step** ("(3) transport-relation / transfer-identity derivation
   (the Missing step is gated upstream on it) - unrouted lead",
   `reports/ledger.md` L4385--4386), and review-193-r1 ranks it as avenue (5),
   "Upstream: the transport/transfer-relation derivation gating the Missing
   step ... this package does not transfer to it"
   (`proposals/193-a-rank4-family-lifting/review-r1.md` L70). The **selection
   principle** is ranked separately as avenue (2), "the top open avenue"
   (`reports/ledger.md` L4455--4459). The frontier's post-117 decision
   re-derived rule 1 from the Missing step and found "no new gating relation
   ... this pass" (`reports/graph/frontier.yaml` L7); the head edge keeps the
   first dispatch slot.
3. **Structural independence (tensor factors).** The selection data lives on
   the \(\mathfrak K\) factor: the candidate family acts on \(\mathfrak K\)
   alone, while every recorded operator (coordinates, Hessian, charge) acts on
   the \(\mathcal H\) factor alone, so they commute (item 191's tensor-factor
   separation, appH L1610--1611). The transport/transfer gap is a
   dictionary-side derivation on the \(\mathcal H\) side — adopting the
   factorwise joint functional calculus on \(\mathcal H\otimes\mathfrak K\)
   "extends the transport rather than following from it" (appH L1496--1497) —
   and is a **different derivation** from the selection datum (frontier
   post112/post113 notes on edge `A.map.rank4-k0-transport-vn-extension`,
   L912--913).
4. **The frontier keeps the two edges apart.** The transport edge
   `A.map.rank4-k0-transport-vn-extension` is rank 8 and DEPRIORITIZED
   (`reports/graph/frontier.yaml` L904--906; motivation changed by item 187);
   the transfer-form edge `A.map.rank4-k0-hquad-class-in-transfer-form` is
   attempted-integrated (L986--987). The head edge
   `A.map.rank4-stabilizer-symmetry-derivation` is attempted-open, rank 3,
   with `closable_now_post117` = "yes ... derive the selection principle
   (input (a), appH L1374) from the matrix integral, or state precisely why it
   cannot be derived from anything the matrix theory determines, on the
   narrowed candidate set the item-193 lifting theorem supplies" (L1951--1958).

**Consequence for this package.** The head edge is attackable now; this
package attacks it. As with item 193, this package's findings do **not**
transfer to the transport/transfer gating problem (a different derivation on a
different tensor factor).

## Target and status

- **Chosen target:** the chain-4 head frontier edge
  `A.map.rank4-stabilizer-symmetry-derivation` (`reports/graph/frontier.yaml`
  L1932--1958; state `attempted-open`, rank 3). Its `requires_symbols`: "a
  symmetry of the action that FIXES THE BACKGROUND, derived from the matrix
  integral rather than assumed — the datum that currently selects
  \(\mathsf j_{\mathrm P}\) at appH L1374 (input (a))". Its
  `closable_now_post117` (L1958) scopes this package exactly: derive the
  selection principle from the matrix integral, **or state precisely why it
  cannot be derived** from anything the matrix theory determines, on the
  narrowed candidate set.
- **Parent problem:** Problem A (matrix-to-modular map),
  `chapters/appH-microscopic-proofs.tex` L15--20 — ledger label
  **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL.** Chapter 17
  (`chapters/ch17-agenda.tex` L377--392) requires a derivation specifying the
  Hilbert space, Weyl map, continuum limit and error at each order in
  \(\Theta\); the completion criterion (ch17 L696--706, item 1) requires
  Assumption~\ref{ass:dictionary} derived, or the other chains re-derived
  without it. This package is **PROGRAMME-CONDITIONAL** in scope: it is a
  bounded sub-result inside Problem A and changes no label.
- **Dependencies (all read in full):** appH L1323--1394 (the fluctuation and
  selection paragraph: symmetry class L1354--1358, flow uniqueness and
  \(X_0\)-shift L1359, flow multiplier L1363, complex-structure mechanism
  L1364, \(\mathsf j_{\mathrm P}\) and \(\mathfrak h_{\mathrm{fl}}\)
  L1365--1371, family and input (a) L1374); appH L1122--1124 and L1145
  (Plancherel weight, the flow as \(\operatorname{Ad}h_{\mathrm P}^{\mathrm
  it}\) in the family \(U_{\alpha,n}\) with \(n=0\), \(h_{\mathrm P}\) the
  Plancherel density); appH L1605--1617 (item 191, tensor-factor blindness);
  appH L1619--1634 (item 192, regulated trace); appH L1636--1656 (item 193,
  lifting theorem and C7); appH L1658--1665 (Missing step, the anchor);
  ch17 L377--392 and L696--706; the head edge and the transport/transfer
  edges (`reports/graph/frontier.yaml`); review-193-r1 L70 and
  `reports/ledger.md` L4383--4389, L4455--4462.

### Route choice and justification

The dispatch named the head edge's live remainder: derive input (a) from the
matrix integral, **or** give a precise non-derivability statement on the
candidate set item 193 narrowed. A positive derivation outranks everything
(derivation-first directive 2026-11-20), so I first searched for one. The
recorded data supplies the symmetry class, its unique continuous symmetry, and
that symmetry's generator \(\mathsf L_{\mathrm P}\) — but items 191 and 192
established that **no recorded-data functional selects a family member** (the
functionals are blind by tensor separation; a regulated trace breaks the
degeneracy only by importing multiplicity data, appH L1631 "the route trades
the symmetry input for a regulator input"). A positive derivation would
require a selection mechanism outside the recorded quadratic data (interacting
action, a regulated trace outside the trace class, state/defect data, or a
symmetry principle beyond the stated class — appH L1615), none of which is
recorded. The honest positive-aimed outcome available now is therefore the
**second** disjunct: a precise non-derivability statement on the candidate
set, and this package makes it a **real theorem about the recorded data** —
the candidate set is exactly characterized (odd-multiplication-generator
spaces), the matrix-determined datum is exactly identified
(\(\mathsf L_{\mathrm P}\)), and both recorded selection routes (recorded
functionals; recorded class action) are exactly shown insufficient on that
set. This is the bounded sub-result the edge's `closable_now_post117` names.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` is current (`DIGEST CURRENT`
re-verified live before anchoring). The appH PRE pin was re-hashed live:
sha1 `a2ec45688de816adb1aaa92f9cdd20f8b9a4dd0b`, 1,175,140 B, 5997 lines,
HEAD `1c00ed2`. Read in full: the Problem A ledger entry (appH L15--20) and
the fluctuation/selection paragraph (appH L1323--1394); the Plancherel-weight
and flow-family records (appH L1104--1145, in particular L1122--1124 and
L1145); the transport-relation/transfer-identity passage (appH
L1480--1519); the item-191 paragraph (appH L1605--1617), item-192 paragraph
(appH L1619--1634), item-193 paragraph (appH L1636--1656) and the Missing step
(appH L1658--1665); the Problem A criterion and completion criterion (ch17
L377--392, L696--706); the head edge and the transport/transfer/fullness/
fixes-background edges (`reports/graph/frontier.yaml` L893--913,
L966--993, L1932--1990, L7); review-193-r1 L70 and the ledger entries
(`reports/ledger.md` L4383--4389, L4450--4462); and the item-193 proposal as
template. No file was unreadable. This is **not** a full scan; the package
changes no definition, assumption, scope statement or status passage, so a
full scan is not triggered by it (CLAUDE.md source-reading protocol 3).
Protocol 3(a) is due at this item's gatekeeper review (ordinal 118).

## Research and reasoning

**The family condition and the odd generators (C1).** A family member
\(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) with \(\mathsf V\) commuting
with the involution \(\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\) is recorded
at appH L1374/L1607. For a multiplication \(\mathsf V=\mathcal M_\varphi\) on
\(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\), the involution acts as
\(\mathsf J(\mathsf e)(\mathsf q)=\overline{\mathsf e(-1-\mathsf q)}\)
(antilinear conjugation composed with the substitution \(\mathsf q\mapsto
-1-\mathsf q\)). Then \(\mathsf V\mathsf J=\mathsf J\mathsf V\) pointwise iff
\(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) — the family condition.
A strongly continuous one-parameter subgroup of multiplication unitaries is
\(\mathsf V_s=\mathcal M_{e^{\mathrm is\mathsf L}}\) with \(\mathsf L\) real;
the family condition for **every** \(s\) reads \(e^{\mathrm
is(\mathsf L(\mathsf q)+\mathsf L(-1-\mathsf q))}=1\) for all \(s\), which
holds iff \(\mathsf L(\mathsf q)+\mathsf L(-1-\mathsf q)=0\), i.e. \(\mathsf
L\) odd under \(\mathsf q\mapsto-1-\mathsf q\). The substitution
\(\mathsf q\mapsto-1-\mathsf q\) is a point reflection of \(\mathbb C\cong
\mathbb R^2\), hence preserves \(\mathrm d^2\mathsf q\), so
\(L^2(\{\mathsf L>0\})\) and \(L^2(\{\mathsf L<0\})\) are the paired
spectral spaces. All steps are established algebra/measure; the iff is
verified numerically with teeth (E.1--E.4: constant and \(\operatorname{Re}
\mathsf q\) generators fail, residuals \(O(1)\) against a \(10^{-9}\)
tolerance).

**The candidate spaces (C2).** appH L1364 records the mechanism: on the
Hermitian Hilbert--Schmidt operators with the real inner product
\(\operatorname{Re}\operatorname{Tr}(\mathsf a\mathsf b)\), a complex
structure that is orthogonal, commutes with a one-parameter orthogonal group
without fixed vectors and makes its generator positive is unique, and its
\(\mathrm i\)-eigenspace lies in the positive spectral subspace of the
generator. Applying this recorded mechanism to each multiplication candidate
subgroup \(\mathsf V_s=\mathcal M_{e^{\mathrm is\mathsf L}}\) (generator the
multiplication by \(\mathsf L\)) places the corresponding positive complex
structure's \(\mathrm i\)-eigenspace in \(L^2(\{\mathsf L>0\})\subset
\mathfrak K\), so the candidate one-particle space is
\(\mathfrak h_{\mathsf L}=\mathcal Y(\mathcal H\otimes L^2(\{\mathsf L>0\}))\).
For the flow, appH L1363--1371 records exactly this with
\(\mathsf L=\mathsf L_{\mathrm P}\): \(\mathfrak h_{\mathrm{fl}}=\mathcal
Y(\mathcal H\otimes\mathfrak K_>)\), \(\mathfrak K_>=L^2(\{\operatorname{Re}
\mathsf q>-\tfrac12\})\). The identity
\(\{\mathsf L_{\mathrm P}>0\}=\{\operatorname{Re}\mathsf q>-\tfrac12\}\) is
exact: \(|1+\mathsf q|^2-|\mathsf q|^2=1+2\operatorname{Re}\mathsf q\)
(symbolic, C.2; grid set-agreement on 200k points, C.1). *Scope note:* the
recorded uniqueness mechanism's "no fixed vectors" hypothesis holds for the
flow (appH L1363, the generator has no kernel) and for generic odd
\(\mathsf L\); for a degenerate odd \(\mathsf L\) vanishing on a positive
measure set, \(\mathfrak h_{\mathsf L}\) is still defined as the positive
spectral subspace, but uniqueness of the complex structure is not claimed.

**The flow's generator is matrix data (C3, C4).** The flow is
\(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) (appH L1359); its action on
the kernels is \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}\) (appH L1363),
i.e. \(e^{\mathrm it\mathsf L_{\mathrm P}}\) with
\(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\) (verified at
several \(t\), D.1, residual \(<10^{-14}\)). \(h_{\mathrm P}\) is the
Plancherel density (appH L1145: the Plancherel modular Hamiltonian is
\(-\ln h_{\mathrm P}\)), and appH L1359 records the flow as the **unique**
continuous symmetry of the action in the class for the time index on \(E_2\)
or \(E_3\). Hence among the odd generators, \(\mathsf L_{\mathrm P}\) is the
one the matrix integral (through the class classification of the matrix
action) determines; the other odd generators are not singled out by any
recorded datum.

**The class action is trivial on the candidate set (C5).** By item 193 C7
(appH L1654) the symmetry-class conjugations are the lifted family members,
which act on the kernels by multiplication by the lifted multipliers
\(\varphi_{\alpha,\beta}(\mathsf q)\); every candidate generator acts on the
kernels by multiplication by \(\mathrm i\mathsf L(\mathsf q)\). Multiplication
operators on the kernels commute, so every class conjugation commutes with
every candidate generator and therefore preserves every candidate spectral
subspace \(\{\mathsf L>0\}\): the class action maps each candidate space
\(\mathfrak h_{\mathsf L}\) to itself and **distinguishes no candidate**
(verified F.1--F.2, commutator \(<10^{-14}\); tooth F.3: a non-multiplication
action does not commute).

**The recorded functionals are blind (C6, recorded via item 191).** appH
L1605--1617 establishes that every functional of \(S_2\) built from the
recorded matrix data is unchanged by the family (the recorded operators act on
the \(\mathcal H\) factor, the family on the \(\mathfrak K\) factor, they
commute). This package cites it, not re-derives it.

**The bounded non-derivability statement.** Combining C5 and C6: the two
recorded selection routes — the recorded functionals of the matrix integral
and the recorded symmetry class — are exactly insufficient on the candidate
set characterized in C1--C2. The matrix integral does single out
\(\mathsf L_{\mathrm P}\) (C4), but the step "the singled-out symmetry
selects the physical one-particle space" is not among the recorded data: it is
input (a). This is a theorem about the recorded data (an exact insufficiency
result on an exactly characterized candidate set), not a restatement of
"not enough was assumed".

**Comparison with the original target.** The edge asks for the selection datum
derived from the matrix integral, or a proof it cannot be derived. This
package **narrows the non-derivability precisely**: it does not prove the
datum cannot be derived (that would require excluding mechanisms outside the
recorded quadratic data — interacting action, regulated trace, state/defect
data, a larger symmetry class), but it proves that on the characterized
candidate set, neither recorded route reaches the selection, and it identifies
exactly what the matrix data does supply (the class, its unique continuous
symmetry, and the generator \(\mathsf L_{\mathrm P}\)). It is a partial,
honest advance, not a closure.

## Claim classification

Tagged per rule 6 (established / conditional / input / conjecture / unresolved).

- **C1 (established).** Multiplication one-parameter subgroups of the family
  are \(\mathcal M_{e^{\mathrm is\mathsf L}}\) with \(\mathsf L\) real, and
  obey the family condition for every \(s\) exactly when \(\mathsf L\) is odd
  under \(\mathsf q\mapsto-1-\mathsf q\). *(Derived from the family condition
  and one-parameter-group structure; iff; verified E.1--E.4 with teeth.)*
- **C2 (established; scoped to multiplication subgroups).** The candidate
  one-particle spaces of such subgroups are
  \(\mathfrak h_{\mathsf L}=\mathcal Y(\mathcal H\otimes
  L^2(\{\mathsf L>0\}))\), via the recorded complex-structure mechanism
  (appH L1364). *(Application of a recorded result; uniqueness not claimed
  for degenerate \(\mathsf L\) — see scope note.)*
- **C3 (established; recorded + verified).** The flow is the case
  \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\);
  \(\{\mathsf L_{\mathrm P}>0\}=\{\operatorname{Re}\mathsf q>-\tfrac12\}
  =\mathfrak K_>\); the kernel multiplier is
  \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}=e^{\mathrm it\mathsf L_{\mathrm
  P}}\); \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak
  K_>)\). *(appH L1363--1371; symbolic and grid verification A/C/D.)*
- **C4 (established; recorded).** \(\mathsf L_{\mathrm P}\) is the
  matrix-determined odd generator: the flow is \(\operatorname{Ad}
  h_{\mathrm P}^{\mathrm it}\), \(h_{\mathrm P}\) is the Plancherel density,
  and the flow is the unique continuous symmetry of the class for the time
  index on \(E_2\) or \(E_3\). *(appH L1359, L1145, L1122--1124.)*
- **C5 (established).** The symmetry-class conjugations commute with every
  candidate generator (both act on the kernels by multiplication by functions
  of \(\mathsf q\) alone); the class action distinguishes no candidate.
  *(Derived from item 193 C7 + pointwise commutation; verified F.1--F.3.)*
- **C6 (established; recorded via item 191).** Every functional of \(S_2\)
  built from the recorded matrix data is blind to the family (tensor-factor
  separation). *(appH L1605--1617; cited, not re-derived.)*
- **I1 (input).** The selection principle (input (a), appH L1374):
  "\(\mathsf j_{\mathrm P}\) is selected only by requiring a symmetry of the
  action that fixes the background". *Stated input; not derived by this
  package.*
- **I2 (input).** The symmetry class of appH L1354--1358 is a stated
  restriction; this package does not derive it as the full symmetry group of
  the action (rank-4 edge `A.map.rank4-symmetry-class-fullness` is open).

Counts: **established 6** (C1--C6), **input 2** (I1--I2), **conditional 0**
(separate), **conjecture 0**, **unresolved 0**. The "fixes the background"
tension is a scope limitation recorded under *Remaining open step* and flagged
in the payload without resolution, not a claim.

## Proposed changes

**One file: `chapters/appH-microscopic-proofs.tex`.** Insert-only.

- **Anchor (unique two-line form, occurs exactly once; re-hashed live):**
  `\paragraph{Missing step.}` followed by the line beginning
  `An error-controlled identification of the algebraic inclusion generated`
  (appH PRE L1658--1659). The single-line heading `\paragraph{Missing step.}`
  occurs 9 times and is **never** the anchor.
- **Insertion point:** immediately **before** the anchor, i.e. after the
  item-193 paragraph (appH PRE L1636--1656, which ends
  `... and close nothing in Problem~A.`) and before the Missing step. The
  anchor is preceded by a CRLF blank line (verified).
- **What is kept:** everything. The item-191 paragraph (L1605--1617), the
  item-192 paragraph (L1619--1634), the item-193 paragraph (L1636--1656), the
  fluctuation/selection paragraph (L1323--1394), the Plancherel-weight
  paragraph (L1104--1164) and the Missing step (L1658--1665) are unchanged.
  No equation is removed or replaced.
- **Payload source:** `proposals/194-a-rank4-selection-candidate-set/
  payload_src_r1.tex` (LF, sha1 `6af38b478d2718dbcdc74ffe9b11203bba9f9a13`,
  3883 B, 10 lines). The CRLF-normalised insertion is sha1
  `ec671af6439213dc842c8cf72021a2e3daaa9021`, 3896 B (CRLF=11). Splice is
  insert-only: PRE sha1 `a2ec45688de816adb1aaa92f9cdd20f8b9a4dd0b`,
  1,175,140 B; POST sha1 `6690092183a92c72912270d6294d78f529c66cae`,
  1,179,036 B = PRE + 3896 B; POST minus the INS slice equals PRE
  byte-exact. Anchor PRE line 1658 -> POST line 1669; payload occupies POST
  lines 1658--1668.
- **Stale passages elsewhere:** none (insert-only; no existing text becomes
  stale).

The inserted block (fenced `latex`; the integrator normalises EOL to CRLF):

```latex
\paragraph{The candidate one-particle spaces of the rank-\(4\) family and the matrix determination of the flow's generator.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the subspace \(\mathfrak K_>\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the Hessian \(\mathsf D\) and the quadratic form \(S_2\) of the paragraph on quadratic fluctuations of the rank-\(4\) point, the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) and the symmetry class of that paragraph, and the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\).
A one-parameter subgroup of the family that acts on \(\mathfrak K\) by multiplication is the multiplication \(\mathsf V_s\) by \(e^{\mathrm is\mathsf L}\) with \(\mathsf L\) a real function of \(\mathsf q\); it obeys the family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) for every \(s\) exactly when \(\mathsf L(\mathsf q)=-\mathsf L(-1-\mathsf q)\), so its generator is an odd real function of \(\mathsf q\).
The positive complex structure of such a subgroup places its \(\mathrm i\)-eigenspace in the positive spectral subspace of its generator, so the candidate one-particle spaces are \(\mathfrak h_{\mathsf L}=\mathcal Y(\mathcal H\otimes L^2(\{\mathsf L>0\}))\); the flow is the case \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\), whose positive set \(\{\mathsf L_{\mathrm P}>0\}=\{\operatorname{Re}\mathsf q>-\tfrac12\}\) is \(\mathfrak K_>\).
The generator \(\mathsf L_{\mathrm P}\) is matrix data: the flow is \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\), its multiplier on the kernels is \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}=e^{\mathrm it\mathsf L_{\mathrm P}}\), \(h_{\mathrm P}\) is the Plancherel density, and the symmetry-class classification records the flow as the unique continuous symmetry of the action in the class that acts on the fluctuations for the time index on \(E_2\) or \(E_3\).
The recorded data therefore fix the symmetry class, its unique continuous symmetry, and that symmetry's generator \(\mathsf L_{\mathrm P}\); among the odd generators, \(\mathsf L_{\mathrm P}\) is the one the matrix integral determines, while the assertion that this symmetry selects the physical one-particle space is not among the recorded data and remains the stated symmetry input.
The recorded functionals are blind to the family by the tensor-factor separation, and the symmetry-class conjugations act on the kernels by the lifted multipliers, so they commute with every candidate generator and the class action distinguishes no candidate.
The class is defined by transformations that fix the background through compensating shifts, while the flow shifts \(X_0\) by \(2\ell t\); the reading of a background fixed when the flow shifts it is not resolved here.
These are an exact characterization of the candidate one-particle spaces as the positive spectral subspaces of the odd multiplication generators, an exact determination of the flow's generator as the matrix-fixed odd generator, and exact symbolic and grid computations.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), elevate the symmetry input to a derivation from the matrix integral, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\) by \(2\ell t\), treat a regulated trace, interactions or symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

The payload carries **zero** `Status` / `CRITICAL PATH` / `PROGRAMME
CONDITIONAL` tokens (enforced by the generator's status-token guard and its
positive control), no `\label`, no `\cite`, and closes with the scoped sentence
"and close nothing in Problem~A." The two `\ref`s used (`def:rhoD`,
`def:Uent`) are existing labels (verified against `pk.chapter_labels()`, 598
labels; the same two the item-191/192/193 closers use). Right-margin
discipline: the out-of-repo certificate reports **0 Overfull \hbox above 2pt**
(max 0.000pt) across the whole book.

## Verification scripts

All under `proposals/194-a-rank4-selection-candidate-set/`. Run from the
repository root. All three were re-run fresh before submission and reproduce
the pinned bytes.

1. **`verify_selection_r1.py`** — the mathematics. Checks, symbolically
   (sympy) and on random grids (numpy): the \(q\)-substitution identities (A);
   the oddness of the flow generator, the recorded examples and the failure of
   non-odd generators (B); the exact positive-set identity
   \(\{\mathsf L_{\mathrm P}>0\}=\{\operatorname{Re}\mathsf q>-\tfrac12\}\)
   and the symbolic \(|1+\mathsf q|^2-|\mathsf q|^2=1+2\operatorname{Re}
   \mathsf q\) (C); the flow multiplier \(e^{\mathrm it\mathsf L_{\mathrm P}}\)
   at several \(t\) and the support-split projection (D); the family condition
   for the odd generators with teeth (E); the commutation of the class
   conjugations with the candidate generators, with a non-commuting tooth
   (F); and a finite tensor-model check of the \(\mathcal Y\)-map support
   structure (G). Includes an injected positive control proving the check
   machinery fires.
   - Re-run: `python -I proposals/194-a-rank4-selection-candidate-set/
     verify_selection_r1.py`
   - Expected invariant output: every line `[OK ]` except the single deliberate
     control line `[FAIL] CTRL positive control (must report FAIL) (control)`,
     followed by `[OK ] CTRL positive control fired and was removed`; final
     line `ALL CHECKS PASS`; exit code 0. **26 real checks, 0 genuine
     failures.** Saved output: `verify_selection_r1_output.txt`.
2. **`make194_r1.py`** — the payload generator. Pins PRE (sha1 + length), runs
   the kit self-test, the SRC/INS pins, an independent CRLF re-derivation, the
   escape-survival guard, nine content pins each with a mutation control plus
   an explicit closer-removal control, negative pins (no closure language, no
   labels, no cites, no status tokens), the kit payload guards and
   `check_payload` (all kit positive controls), a label control and a
   status-token control, the canonical insert-only splice with POST byte
   accounting, and anchor-uniqueness / wrong-anchor / blank-line-join /
   idempotence controls. Writes `appH-spliced-r1.tex` and `splice-r1.txt`.
   - Re-run: `python proposals/194-a-rank4-selection-candidate-set/
     make194_r1.py`
   - Expected: `SELFTEST PASS (23 positive controls fired ...)`, all `GUARD`/
     `CTRL` lines, 22 `CTRL-FIRED` kit controls, `POST sha1 66900921...
     1179036 B (PRE + 3896 B)`. Saved output: `make194_r1-out.txt`; report:
     `splice-r1.txt`.
3. **`cert194_r1.py`** — the out-of-repo compile certificate. Copies the
   sources to a scratch tree outside the repository, replaces appH with the
   spliced POST bytes, runs `pdflatex; bibtex; pdflatex; pdflatex`, scans the
   log, probes the PDF text and runs `git diff --check` in a throwaway
   repository.
   - Re-run: `python -X utf8 proposals/194-a-rank4-selection-candidate-set/
     cert194_r1.py`
   - Expected: `CERT PASS`; `rc=[0,0,0,0]`; 0 undefined citations/references,
     0 multiply defined; **0 Overfull \hbox > 2.0pt (max 0.000pt)**; 529
     pages; all four probes present (`the one the matrix integral determines`
     1, `distinguishes no candidate` 1, `is not resolved here` 2 — the second
     is the pre-existing appH L3544 text, `and close nothing in Problem A.`
     14); `git diff --check rc=0`; the trailing-space control fires; scratch
     trees removed. Saved output: `cert194_r1-out.txt`.

**Reproduction pack (mechanical, before re-deriving).**
```
cd <repo-root>
python -I proposals/194-a-rank4-selection-candidate-set/verify_selection_r1.py   # -> ALL CHECKS PASS, exit 0
python proposals/194-a-rank4-selection-candidate-set/make194_r1.py             # -> POST sha1 66900921..., 1179036 B
python -X utf8 proposals/194-a-rank4-selection-candidate-set/cert194_r1.py     # -> CERT PASS, 0 overfull >2pt
```
Expected invariants: oddness residual \(<10^{-8}\) on the grid (measured
\(2.3\times10^{-14}\)); positive-set agreement exact (1.000000 on 200k
points); flow-multiplier residual \(<10^{-14}\); family-condition teeth
residuals \(O(1)\) (separated from the \(10^{-9}\) tolerance by 9 orders of
magnitude); commutator residual \(<10^{-14}\); splice byte delta = 3896 =
len(INS); compile 0 overfull > 2pt.

## Decisions Taken

- **Bounded non-derivability over a forced positive derivation.** After
  searching for a positive derivation of input (a) and finding none in the
  recorded data (items 191/192 establish that no recorded-data functional
  selects a member; a regulated trace only imports a regulator), I took the
  second disjunct the edge's `closable_now_post117` names, and made it a real
  theorem about the recorded data (exact characterization + exact
  insufficiency of both recorded routes), not a restatement of "not enough was
  assumed". Rejected alternative: presenting the matrix determination of
  \(\mathsf L_{\mathrm P}\) as a derivation of the selection, which the C5/C6
  insufficiency results forbid.
- **Candidate-set characterization scoped to multiplication subgroups.** The
  odd-\(\mathsf L\) characterization is exact for the family's multiplication
  one-parameter subgroups; the full family of unitaries \(\mathsf V\)
  commuting with the involution gives a larger candidate set
  \(\{\mathcal Y(\mathcal H\otimes\{\mathsf G>0\}) : \mathsf G\) self-adjoint,
  \(\mathsf G\mathsf J=-\mathsf J\mathsf G\}\) that this package does not
  characterize. Reason: the manuscript's recorded example (appH L1374,
  \(e^{\mathrm is\operatorname{Im}\mathsf q}\)) and the item-193 lifting
  theorem both concern multiplication members, and the characterization is
  exact and derivable there now. Rejected alternative: claiming exhaustiveness
  over the full family, which the recorded data does not support.
- **Uniqueness not claimed for degenerate generators.** The recorded
  complex-structure mechanism (appH L1364) has a "no fixed vectors"
  hypothesis; it holds for the flow and generic odd \(\mathsf L\), but not for
  an odd \(\mathsf L\) vanishing on a positive-measure set. The payload claims
  only the placement/characterization of the candidate spaces, not uniqueness
  in the degenerate case. Rejected alternative: asserting uniqueness for all
  odd \(\mathsf L\).
- **C7 as inclusion, not equality.** Following the SME scout note and the
  item-193 record, the payload says the symmetry-class conjugations "act on
  the kernels by the lifted multipliers" (the class conjugations are among the
  lifted family members), not that they are set-theoretically equal to all of
  them. Rejected alternative: the stronger equality, which the sources do not
  record.
- **Flag, do not resolve, the fixes-background tension.** The class is defined
  by transformations fixing the background through compensating shifts, while
  the flow shifts \(X_0\) by \(2\ell t\) (appH L1359). This is a pre-existing
  tension (rank-5 edge `A.map.rank4-fixes-background-reading`); the payload
  flags it ("...is not resolved here") without resolving it. Rejected
  alternative: asserting a reading, which no source records.
- **Gating: attack the head edge, no pivot.** The gating check (above) found
  the selection principle is not gated upstream by the transport/transfer
  gap; the head edge stands. Rejected alternative: pivoting to the
  transport/transfer derivation, which is a different derivation on a
  different tensor factor, rank 8 and deprioritized.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. The package is a bounded
derivation-grade sub-lemma (an exact characterization of the candidate
one-particle spaces and an exact insufficiency result for the two recorded
selection routes) inside Problem A; it does not derive the selection datum,
does not close a critical-path step, and changes no label. It is **not** a
candidate breakthrough: the live remainder (the selection mechanism) is
located precisely but remains open.

## Status-label recommendation

**None.** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL as printed (appH L15--20; ch17 L378). No status,
priority or completion label is changed or implied by this package. The current
critical-path set at the full-GR / matrix-derived scope (A, B, C, D1, E, F,
G-derived, N) is unaffected.

## Author decision needed

**None.** The package stays within the recorded core and the edge's binding
constraints; it introduces no new object, no core change and no scope change.
The remaining open step (below) is a research question, not an author
decision.

## Remaining open step

To close the original target (the symmetry datum that selects
\(\mathsf j_{\mathrm P}\) derived from the matrix integral, or a proof it
cannot be derived from anything the matrix theory determines), one still needs
**one** of:

1. **A derivation of the selection principle (input (a), appH L1374).** This
   package shows neither recorded route reaches it (recorded functionals
   blind, C6; class action trivial on the candidate set, C5) and that the
   matrix data supply the class, its unique continuous symmetry and the
   generator \(\mathsf L_{\mathrm P}\) (C4). A derivation would require a
   mechanism the matrix integral supplies beyond the recorded quadratic data —
   the candidates appH L1615 names are a regulated trace outside the trace
   class, state or defect data the background does not carry, or the
   interacting action — reduced to NAMCG's objects.
2. **A derivation that the symmetry class (appH L1354) is the full symmetry
   group** (or an explicit larger class), so the "unique continuous symmetry"
   conclusion (appH L1359) is not class-relative. (Rank-4 edge
   `A.map.rank4-symmetry-class-fullness`, untried.)
3. **A resolution of the "fixes the background" reading.** The flow shifts
   \(X_0\) by \(2\ell t\) (appH L1359), so it does not fix the background
   pointwise; this package flags the tension without resolving it. (Rank-5
   edge `A.map.rank4-fixes-background-reading`, untried.)
4. **An extension of the candidate characterization to the full family** of
   unitaries \(\mathsf V\) commuting with the involution (the larger
   candidate set noted in *Decisions Taken*), if a selection statement is to
   be made about the full family rather than the multiplication subgroups.

**Upstream gating note.** The Missing step (appH L1658--1665) is gated
upstream on the transport-relation/transfer-identity derivation (the unrouted
lead, `reports/ledger.md` L4385--4386; review-193-r1 avenue (5)). The gating
check (above) finds the **selection principle is not gated upstream by that
gap**; the two are independent premises. As with item 193, this package's
findings do **not** transfer to the transport/transfer gating problem (a
different derivation on the \(\mathcal H\) tensor factor).

## Special instructions for the gatekeeper

- **Scope limits.** The payload claims only C1--C6. It does **not** claim: a
  derivation of the selection; that input (a) is removed; that the candidate
  characterization is exhaustive over the **full** family (it is exact only
  for the multiplication one-parameter subgroups); uniqueness of the complex
  structure for degenerate odd generators; that the symmetry class is the full
  symmetry group; any step of the Missing step; any closure of Problem A. Do
  not read "the candidate one-particle spaces are \(\mathfrak h_{\mathsf
  L}\)" as exhausting the full family — the payload scopes it to "such a
  subgroup" (multiplication subgroups) in the same sentence.
- **A pre-existing manuscript subtlety to re-check, not created here.** appH
  L1374 states the family members "are not of the class above" (the symmetry
  class L1354--1361), while appH L1359 and L1124 record the flow — which *is*
  a family member (L1363) — as a symmetry-class conjugation. The consistent
  reading (recorded in the item-193 proposal) is that L1374's "not of the
  class / give other one-particle spaces" applies to the family members whose
  positive complex structures give spaces **other than** \(\mathfrak
  h_{\mathrm{fl}}\) (e.g. \(e^{\mathrm is\operatorname{Im}\mathsf q}\)),
  excluding the flow (whose positive complex structure is \(\mathsf j_{\mathrm
  P}\), giving \(\mathfrak h_{\mathrm{fl}}\)). This package is consistent with
  that reading (the flow is the \(\mathsf L_{\mathrm P}\) case giving
  \(\mathfrak h_{\mathrm{fl}}\); the other odd generators give other spaces)
  and does **not** alter L1374; please verify the payload does not contradict
  L1374 under the intended reading, and flag if you read a real conflict.
- **Re-derive, do not trust, C1 and C5.** The central new steps are the iff
  in C1 (family condition \(\Leftrightarrow\) oddness, including the "for
  every \(s\)" quantifier — for a single \(s\neq0\) the condition only forces
  \(\mathsf L(\mathsf q)+\mathsf L(-1-\mathsf q)\in\tfrac{2\pi}{s}\mathbb Z\))
  and the commutation in C5. Please re-derive both independently of the
  script; the script checks the identities and the teeth, not the quantifier
  argument.
- **Parameter coverage.** `verify_selection_r1.py` tests the family condition
  at \(s=0.7,-1.3,2.0\) (including negative), the flow multiplier at
  \(t=0.3,-1.1,2.0,0.77\), and two non-odd teeth (constant and
  \(\operatorname{Re}\mathsf q\)) whose residuals are \(O(1)\), separated from
  the \(10^{-9}\) tolerance by 9 orders of magnitude; the positive-set identity
  is checked as exact set agreement on 200k grid points plus a symbolic proof.
  Off-default values are covered.
- **The cert probe `is not resolved here` has count 2**, not 1: the second
  occurrence is the pre-existing appH L3544 text ("the difference is not
  resolved here"), unrelated to this payload. The cert only requires count
  \(>0\); this is recorded so the gatekeeper does not read the count as a
  payload duplication.
- **What must not be asserted.** That the selection is derived; that input (a)
  is removed; that the candidate characterization covers the full family; that
  Problem A is closer to closed than a bounded sub-lemma; that the
  transport/transfer gating problem is addressed; that the fixes-background
  tension is resolved.