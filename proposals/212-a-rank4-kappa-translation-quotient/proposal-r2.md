# Proposal 212-a-rank4-kappa-translation-quotient, round 2

## Changes from r1

The gatekeeper's verdict on r1 was ACCEPT WITH REQUIRED REVISIONS: three minor required findings and one optional finding, with no blocking or major findings. r2 applies exactly the three clause edits from the review's Corrected snippet. Nothing else in the payload changes. The mathematics is unchanged. The r1 -> r2 payload diff is saved in `payload_r1_r2.diff`: 3 source lines change (L23, L24, L27), and every byte outside the three edited clauses is identical (checked by `edit212_r2.py`).

| Finding | Severity | Edit in r2 |
|---|---|---|
| 1. The src L23 tail claims the form of a future H_D identification | minor (required) | Snippet (a), verbatim. The r1 clause ", and an identification of the generator of the flow with \(H_D\) ..., which would compare operators on the Fock space over \(\mathfrak h_{\mathrm{fl}}\), sees the flow only through its action on the fluctuations, which is the same for every lift." is replaced by "; the generator \(\mathsf L_{\mathrm P}\) of the flow, whose identification with \(H_D\) of Definition~\ref{def:rhoD} is not treated here, is the generator of its action on the fluctuations, which is the same for every lift." The sentence now says only what is established: L_P is by definition the generator of the induced group on fluctuations, and that group is the same for every lift. The H_D identification remains disclaimed in the scope sentence (L29), which is unchanged. |
| 2. A mass term is not defined at the rank-4 point | minor (required) | Snippet (b), verbatim: "such as a mass term." becomes "such as a mass term, where it is defined." |
| 3. "no covariance under conjugations fixes mu" is too general | minor (required) | Snippet (c), verbatim. L27 becomes "The shift itself stays undetermined: no recorded use fixes \(\mu\) or \(M\), and, by the preceding paragraph, covariance under \(\mathcal U_0\) and under the \(U_{\alpha,n}\) leaves \(\mu\) free." See the note below this table on what "by the preceding paragraph" points to. New check V8 in `verify212_r2.py` tests the U_0 trace cancellation, with teeth. General conjugations are now open avenue 4 (see Remaining open step). They are not in the payload. |
| 4. Sentences 10-12 partly restate item 210 | minor (optional) | **Not applied.** The reasons are under Decisions Taken, item 6. |

**What "by the preceding paragraph" in snippet (c) points to.** I checked this against the live item-210 paragraph:
- PRE item-210 sentence "neither the kinetic action nor covariance under \(\mathcal U_0\) restricts them", about the 32 entries of mu and M - R;
- PRE item-210 sentence "this relation leaves \(\mu\) and the action on the shifts of \(X_2\) and \(X_3\) free", about covariance under the U_{alpha,n}.

So the clause cites recorded statements, and both statements were verified.

**Byte and backslash accounting** (`edit212_r2.py`, output in `edit212_r2-output.txt`). Every TeX backslash in the new text is written through a placeholder converted with `bytes([92])`.

| Edit | Backslashes | Command delta |
|---|---|---|
| (a) | 10 -> 10 | `\mathsf` +1, `\mathfrak` -1 |
| (b) | 0 -> 0 | none |
| (c) | 8 -> 14 | `\(` +2, `\)` +2, `\mathcal` +1, `\alpha` +1 |

- Total backslashes: 332 -> 338.
- 0 control bytes. ASCII only, LF only, 29 lines.
- The r1 wordings are gone and the r2 wordings each occur once.
- Positive controls fired: an injected CR is caught; a removed backslash changes the command multiset.

**Pins.**
- PRE: unchanged, e79fa4bbed6fdabc0f58a9c15d5349bc021d5146, 1,274,533 B. Re-hashed live before and after all runs.
- Anchor: same two-line anchor, PRE L2081.
- Closer: "and close nothing in Problem~A." goes 28 -> 29.
- No status tokens.

## Result

The result is positive and derivation-grade within the item-210 setting. That setting is:
- affinity (A);
- gauge covariance (G), or its reductions;
- the kinetic action (S), with C = 0 and no matter term;
- finite-rank configurations Y = X + a + c with ranges in D_0;
- w not of split signature.

1. **The translation quotient is intrinsic.** The joint kernel of the derivations [X_k, .] on fluctuations a + c is exactly the set of constant shifts. The reason is that [X_2, .] is injective on finite-rank parts (kernel multiplier -l(zeta_1 - zeta_1'), appH L1335). So the quotient is fixed by the background. It is not defined through T or kappa.
2. **Group structure.** The data compose as (R,U,mu,M)(R',U',mu',M') = (RR', UU', mu R' + M mu', MM'). Equivalently, (Tr a, c) transforms by the block matrix [[R,0],[mu,M]]. This is the semidirect product of the pure-shift normal subgroup and the class.
3. **Where the discontinuity sits.** Modulo constant shifts, every map acts by a -> R U a U*. This action is HS-bounded for all (mu, M). The item-210 discontinuity at Q_j/j lies in the constant-shift component alone.
4. **Every recorded use of the symmetry class is kappa-blind.** This covers:
   - Delta S and S_2 - S_4;
   - the j_P lemma and the selection statement;
   - h_fl and L_P;
   - the K_0 transfer and calculus;
   - the H_quad specification, the lifting rule and the modular comparison;
   - the Fock data;
   - the regulated trace.

   Lifts of the flow with a nonzero shift exist, and they induce the flow. The generator L_P of the flow is the generator of its action on fluctuations, which is the same for every lift. Its identification with H_D is not treated (r2, finding 1).
5. **Uses that do see kappa** are statements about the shifts themselves:
   - the literal recorded form, which holds iff kappa = 0;
   - functionals that do not vanish on constants;
   - a non-commutator term of the action such as a mass term, where it is defined (r2, finding 2).

**Consequence.** (Tr) and norm continuity are needed only by the literal recorded-form statement. Every recorded use needs the open step only modulo shifts, which is the form item 210 establishes.

**Residue.** kappa stays undetermined. No recorded use fixes (mu, M). Covariance under U_0 and under the U_{alpha,n} leaves mu free (r2, finding 3). General conjugations are not treated and are open avenue 4.

Nothing in Problem A is closed.

## Target and status

The target is unchanged from r1.
- **Problem A** (`sec:status-A`). Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.
- **Original target:** derive `ass:dictionary`, or re-derive the other chains without it. The Missing step is the error-controlled identification of the K_0 / [X-hat, Phi] inclusion with H_D or U_ent.
- **Critical-path set** (ch17 L695-735): A, B, C, D1, E, F, G-derived, N. No discrepancy with the ledger.
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma.

## Source reading

Digest + targeted reads, as in r1. For r2 I additionally:
- re-hashed the live appH: e79fa4bb, 1,274,533 B, unchanged;
- re-read the item-210 paragraph (PRE L2050-2079) to confirm the two sentences that clause (c) cites;
- checked across all `chapters/*.tex` that the new cert probes are unique (count 0 in the live sources).

No full scan: 3(c) does not apply, because the package is an insert-only conditional paragraph.

## Research and reasoning

The r1 derivations (a)-(f) stand. The gatekeeper re-derived all of them, so they are not repeated here. They are in proposal-r1.md, sections (a)-(f). The changes in r2 are these:

**Finding 1.** L_P is defined as the generator of Ad h_P^{it} on h_fl. That group is the induced group of every lift (V4), so the claim "L_P is the same for every lift" is exact. r1 also claimed that any future identification with H_D "would compare operators on the Fock space over h_fl". That is a claim about an open, unspecified step: ch06's H_D = -ln rho_D is a diamond modular Hamiltonian, and nothing recorded places it on the Fock space over h_fl. r2 drops that claim and states that the identification is not treated.

**Finding 2.** At rank 4, Tr(Y_k Y^k) on Y = X + a + c contains the parts c X and X^2, which are not trace class. So a mass term is not defined there. V3's teeth are finite-N only. "where it is defined" makes this explicit.

**Finding 3.** Covariance under V brings in VXV* - X. Its finite-rank part is mapped by mu into the scalar part.
- For V = 1 + A in U_0 (A of finite rank), the finite-rank part is AX + XA* + AXA*. Its trace is Tr(X(A + A* + A*A)) = 0, because A + A* + A*A = V*V - 1 = 0. Each term is traced separately, by cyclicity against the finite-rank A. The argument does not use Tr(VXV*) = Tr X, which is unavailable for unbounded X.
- For U_{alpha,n}, VXV* - X = s is constant (item 210), so there is no finite-rank part.

Hence mu cancels for both families. This agrees with item 210's recorded statements.

For a general unitary or antiunitary V that preserves the configuration class, VXV* - X may have a finite-rank part of nonzero trace. This is not shown either way. It is the one covariance route that could fix mu (avenue 4).

New check **V8** (finite-matrix model, A supported on the first n coordinates):
- each of the three terms is traced separately and the sum is about 1e-16;
- the identity A + A* + A*A = 0 holds;
- the mu-contribution vanishes for a random mu;
- teeth: a non-unitary V = 1 + 0.3 P gives trace 0.69 Tr(X P), which is nonzero.

**Fork record.** The fork record of r1 (H1-H5) is unchanged. The covariance hypothesis is now split out explicitly as avenue 4.

**Literature.** None is cited, as in r1.

## Claim classification

The r1 table stands, with these rows changed:

| Claim | Class |
|---|---|
| L_P (generator of the flow) is the generator of the induced group on fluctuations, the same for every lift | established (definition + V4) |
| Identification of L_P with H_D | unresolved, not treated (r2 wording) |
| A non-commutator term such as a mass term, where defined, sees kappa | established at finite N (V3 teeth); undefined at rank 4 |
| Covariance under U_0 and the U_{alpha,n} leaves mu free | established (item 210 + V8) |
| Covariance under general conjugations preserving the configuration class fixes or leaves mu free | unresolved (avenue 4) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. The change is insert-only and is placed directly before the unique two-line anchor:

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

- This anchor sits at PRE L2081-2082. The heading alone occurs 9 times; the two-line pair occurs once.
- The anchor is preceded by the item-210 paragraph, which ends `...derive the dictionary assumption, and close nothing in Problem~A.`, and a blank line.
- No existing text is replaced. There are no stale passages.
- The only `\ref` is `def:rhoD` (twice), defined at ch06:133.
- No `\label`, no `\cite`, no status tokens.

```latex
\paragraph{The constant shift \(\kappa\) and the uses of the symmetry class of the rank-\(4\) point.}
Keep the background with its signs \(w_k\), not of split signature, the domain \(\mathcal D_0\), the configurations \(Y=X+\mathsf a+c\), the difference \(\Delta S\), the maps \(T=T_{\mathrm c}+\kappa\) with the unitary or antiunitary \(U\) and the matrices \(R\), \(\mu\) and \(M\) of the preceding paragraph, and the one-particle space \(\mathfrak h_{\mathrm{fl}}\), the structure \(\mathsf j_{\mathrm P}\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) with generator \(\mathsf L_{\mathrm P}\), the charge \(K_0\), the specification of \(H_{\mathrm{quad}}\), the lifting rule and the modular comparison of the paragraphs above.
The classes of configurations modulo constant shifts on which the preceding paragraph finds \(T\) to agree with \(T_{\mathrm c}\) are fixed by the background alone.
The matrices act on the fluctuations through the derivations \([X_k,\cdot\,]\), which annihilate the constant shifts, and on the finite-rank parts \([X_2,\cdot\,]\) is injective by the kernel formula of the paragraph on quadratic fluctuations, so the joint kernel of the derivations on the fluctuations \(\mathsf a+c\) is exactly the set of constant shifts.
For two maps with data \((R,U,\mu,M)\) and \((R',U',\mu',M')\), the finite-rank part of the image of \(\mathsf a+c\) under the second is \(R'_k{}^lU'\mathsf a_lU'^*\), whose traces are \(R'_k{}^l\operatorname{Tr}\mathsf a_l\), so the composite has the data \((RR',UU',\mu R'+M\mu',MM')\), and the pair \((\operatorname{Tr}\mathsf a,c)\) transforms by
\[
\begin{pmatrix}R&0\\ \mu&M\end{pmatrix}.
\]
The maps with \(M\) invertible form a group, in which the class, the maps with \(\mu=0\) and \(M=R\), is a subgroup, and the maps \(X+\mathsf a+c\mapsto X+\mathsf a+\mu\operatorname{Tr}\mathsf a+Mc\) form a normal subgroup that acts as the identity on the classes modulo constant shifts; the group is the semidirect product of the two.
On the classes every map acts by \(\mathsf a_k\mapsto R_k{}^lU\mathsf a_lU^*\), the action of its image in the class, and this action is bounded for the Hilbert--Schmidt norm for every \(\mu\) and \(M\).
For the fluctuations \(Q_j/j\) of the preceding paragraph the finite-rank part of the image tends to \(0\) in that norm, while its constant part is \(\mu_k{}^l\) for every \(j\), so the discontinuity that removes \(\mu\) there lies in the constant shifts alone.
The induced maps therefore extend to the Hermitian Hilbert--Schmidt fluctuations, which contain no constant shift, as the maps of the class, and a condition stated on the classes, continuity included, holds for \(T\) exactly when it holds for \(T_{\mathrm c}\).
The recorded uses of the symmetry class read the configurations only through these classes.
The kinetic action, and with it \(S_2\), \(S_3\) and \(S_4\), depends on the matrices only through their commutators.
The structure \(\mathsf j_{\mathrm P}\) is the unique positive complex structure of a one-parameter orthogonal group of the Hermitian Hilbert--Schmidt fluctuations without fixed vectors, the flow; a one-parameter group of the maps above induces there the group of its image in the class, so the one-parameter groups available to that selection are those of the class, and a group with trivial image induces the identity, which has every vector fixed.
Lifts of the flow with a nonzero shift exist: for a real \(4\times4\) matrix \(\nu\) the maps
\[
X+\mathsf a+c\ \mapsto\ X+h_{\mathrm P}^{\mathrm it}\,\mathsf a\,h_{\mathrm P}^{-\mathrm it}+t\,\nu\operatorname{Tr}\mathsf a+c
\]
form a one-parameter group, as do those with \(c\mapsto e^{tm}c\) and \(t\,\nu\) replaced by \(\int_0^te^{sm}\,\mathrm ds\,\nu\) for a real \(4\times4\) matrix \(m\), and each induces the flow on the fluctuations.
So \(\mathsf j_{\mathrm P}\), \(\mathfrak h_{\mathrm{fl}}\) and the generator \(\mathsf L_{\mathrm P}\) are the same whether the symmetries are the class or all the maps above, and the statement that \(\mathsf j_{\mathrm P}\) is selected by requiring a symmetry of the action that fixes the background has the same content for both.
Every map above fixes \(X\), since \(\kappa\) vanishes there; the coordinates, the bivector \(\hat\Theta\), the density \(h_{\mathrm P}\) and the charge \(k\) are data of the background, the charge \(K_0\) acts on the fluctuations through the derivations and their joint functional calculus, and the Fock space, its vacuum, the Weyl operators, the standard subspace \(\mathcal L_{\mathrm{fl}}\) and its modular group are built over \(\mathfrak h_{\mathrm{fl}}\).
The specification of \(H_{\mathrm{quad}}\), the lifting rule and the modular comparison \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) take only these data, so none of them depends on \(\kappa\); the generator \(\mathsf L_{\mathrm P}\) of the flow, whose identification with \(H_D\) of Definition~\ref{def:rhoD} is not treated here, is the generator of its action on the fluctuations, which is the same for every lift.
The uses that do see \(\kappa\) are statements about the constant shifts themselves: the statement that a transformation is of the recorded form, which by the paragraph on affine gauge-covariant transformations holds exactly when \(\kappa=0\); a functional that does not vanish on the constant shifts, such as \(Y\mapsto\operatorname{Tr}(\Lambda(Y_k-X_k))\) with \(\Lambda\) of trace class and \(\operatorname{Tr}\Lambda\neq0\), whose values at \(T(Y)\) and \(T_{\mathrm c}(Y)\) differ by \(\operatorname{Tr}(\Lambda)\,\kappa(Y)_k\); and a term of the action that is not a function of the commutators, such as a mass term, where it is defined.
None of these is among the uses recorded above, and the regulated trace \(\mathsf a\mapsto\operatorname{Tr}(\Lambda\mathsf a)\) of the paragraph on the regulated trace is defined on the Hilbert--Schmidt fluctuations, which contain no constant shift.
For the recorded uses, therefore, \(\kappa\) is harmless without compatibility with finite-rank truncation and without norm continuity: they consume the open step of the paragraph on the Lie-theoretic structure of \(\mathcal A_{4,12}\) only modulo constant shifts, the form in which the preceding paragraph establishes it under the affinity and gauge-covariance properties and the kinetic action, and the recorded form itself is needed only by a use that reads the constant shifts.
The shift itself stays undetermined: no recorded use fixes \(\mu\) or \(M\), and, by the preceding paragraph, covariance under \(\mathcal U_0\) and under the \(U_{\alpha,n}\) leaves \(\mu\) free.
These are an exact characterization of the constant shifts as the joint kernel of the derivations, an exact composition law and semidirect-product structure of the maps \(T_{\mathrm c}+\kappa\), an exact determination that each recorded use of the symmetry class reads the configurations only modulo constant shifts, explicit lifts of the flow with nonzero shift, and exact symbolic and finite-matrix computations.
They do not derive compatibility with finite-rank truncation, the affinity property or the symmetry input, determine \(\mu\) or \(M\), treat the coefficients and homomorphisms left open by the paragraphs on the gauge group, the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statements above, a matter term, the cubic term with \(C_{\mu\nu\lambda}\neq0\), a functional or regulated trace that reads the constant shifts, or an interacting action, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\), identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Bytes (r2).**

| Item | Value |
|---|---|
| SRC (LF) | sha1 b3e3e0f81cf313dd370317fb7252ee6241ba1855, 7,769 B, 29 lines, 338 backslashes |
| INS (CRLF + trailing blank CRLF) | sha1 8d6c5feefce5084f111b88510d228b9826b3890a, 7,800 B, 30 CRLF |
| PRE | e79fa4bbed6fdabc0f58a9c15d5349bc021d5146, 1,274,533 B (unchanged) |
| POST | fb8ad0be812e1ab782558cd6ccf23f9e1a6cb355, 1,282,333 B (PRE + 7,800 B) |
| Anchor position | PRE L2081 -> POST L2111; payload at POST L2081-2110 |
| Closer | "and close nothing in Problem~A." 28 -> 29 |

**Right margin.** The out-of-repo cert of POST reports:
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
- undefined citations 0, undefined references 0, multiply defined 0;
- 557 pages.

## Verification scripts

All scripts are in `proposals/212-a-rank4-kappa-translation-quotient/` and are run from the repo root. The r1 files are untouched.

| Script | Checks | Expected invariant |
|---|---|---|
| `python proposals/212-a-rank4-kappa-translation-quotient/edit212_r2.py` | byte-level r1 -> r2 edit; per-clause backslash and command deltas; bytes outside the clauses identical; 0 control bytes; controls | `SRC r2 sha1 b3e3e0f81cf313dd370317fb7252ee6241ba1855  7769 B`; `backslashes src 332 -> r2 338` (`edit212_r2-output.txt`) |
| `python proposals/212-a-rank4-kappa-translation-quotient/verify212_r2.py [N n seed]` | V1-V7 as in r1, plus V8: U_0 trace cancellation of the mu-term, with teeth | `VERIFY212 PASS` at default 14 5 212 (`verify212_r2-output.txt`) and at 30 7 5, 9 3 1, 60 10 77, 20 2 99, 45 12 2026, 25 4 3 (`verify212_r2-offdefault-output.txt`) |
| `python proposals/212-a-rank4-kappa-translation-quotient/make212_r2.py` | kit selftest, PRE pin, anchor (heading 9x), SRC/INS pins, independent CRLF, escape survival + bare-token guards with controls, 20 r1 content pins, **6 replaced-r1-wording guards** (each control-checked present once in the r1 payload), **3 r2 clause pins**, CTRL that a reverted clause (b) fires the r1-gone guard, 22 overclaim tokens (r1 wordings added) + control, status/label controls, kit guards (22 CTRL-FIRED), splice, insert-only, idempotence | `SELFTEST PASS (23 ...)`, `payload guards: CLEAN`, `POST sha1 fb8ad0be812e1ab782558cd6ccf23f9e1a6cb355 1282333 B (PRE + 7800 B)` (`make212_r2-output.txt`, `splice-r2.txt`, `appH-spliced-r2.tex`) |
| `python proposals/212-a-rank4-kappa-translation-quotient/test_pins_r2.py` | PRE/SRC/POST/INS pins, insert-only, closer 28 -> 29, position after item 210, r1 wordings absent from SRC and POST with control | `ALL PINS VERIFIED` (`test_pins_r2-output.txt`) |
| `python proposals/212-a-rank4-kappa-translation-quotient/cert212_r2.py "557 pages"` | out-of-repo pdflatex/bibtex cert of POST; 14 probes, the 3 new r2 probes unique in the PDF; 10 negative probes (the 3 r1 wordings added), each with a control | `CERT212-R2 PASS`, rc [0,0,0,0], `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`, undefined 0, closer 29 in the PDF, scratch removed (`cert212_r2-output.txt`) |

Script sha1s:

| Script | sha1 |
|---|---|
| edit212_r2.py | 53810199881e3bb3eaa1382b6f8b3d723e5b5999 |
| verify212_r2.py | 6e7fa990f260b00fd18abe82f10f62ac2504a8a3 |
| make212_r2.py | 205057807b6f761129d1b85e544a77f1c75cfee9 |
| test_pins_r2.py | 063bd4b960ead87f6c3e49c2e9edbc0702f27773 |
| cert212_r2.py | 36de0a79320d04e537cc0f4656fabf8b10d55a8f |

Kit lines (`make212_r2-output.txt`):
- `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`;
- `payload guards: CLEAN`;
- CTRL-FIRED for bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name;
- `PRE e79fa4bb... 1274533 B`, `INS 8d6c5fee... 7800 B CRLF=30`, `POST fb8ad0be... 1282333 B`;
- CERT PASS.

## Decisions Taken

Decisions 1-5 of r1 stand. New in r2:

6. **Finding 4 (optional trim of sentences 10-12): not applied.** The three sentences carry content the gatekeeper lists as proved and new:
   - the HS-boundedness of the quotient action for every (mu, M) (sentence 10);
   - the location of the Q_j/j discontinuity in the shift component (sentence 11);
   - the extension of the induced maps to the Hermitian HS fluctuations, and the transfer of quotient conditions to T_c (sentence 12).

   Sentence 12 is consumed later in the paragraph:
   - sentence 15, where j_P lives on the Hermitian HS fluctuations;
   - sentence 26, the "without norm continuity" claim.

   The only restated item-210 content is the image formula, which these sentences need in order to be self-contained. Trimming would need new wording that points into item 210. That would be an unrequested payload change with its own risk of error, and the dispatch limits r2 to the three required clauses. Alternative rejected: replace sentences 10-11 by "as in the preceding paragraph". It loses the HS-bound for all (mu, M) and the discontinuity location, which are the paragraph's own contributions.
7. **Clause (c) is cited "by the preceding paragraph"**, as in the snippet. I verified it against the two item-210 sentences quoted under Changes from r1.
8. **Avenue 4 is recorded in the proposal, not in the payload**, as directed. The payload scope sentence already does not claim fullness of the symmetry class. The changed L27 now claims nothing about general conjugations.

## Milestone assessment

Routine.

## Status-label recommendation

Critical-path set: A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

- **Problem A:** the Missing step is unchanged. It is the error-controlled identification of the K_0 / [X-hat, Phi] inclusion with H_D or U_ent.
- **Symmetry-class sub-chain, ranked derivation-first** (from review-212-r1, with avenue 4 added):
  1. **(A) affinity** from a scaling or smoothness property of T on truncations. It is the only sub-chain input every recorded use needs.
  2. **Translation behaviour of a matter term** (edge -matter-term-translation). It is the one action ingredient that could see kappa and so constrain (mu, M) from the action itself.
  3. **Review-209 multiplicity avenues:** non-factorized B_kl for m >= 2, homomorphisms not of sigma_I form, antilinear I.
  4. **Conjugation covariances beyond U_0 and the U_{alpha,n}.**
     - The route: find unitaries or antiunitaries V that preserve the configuration class (D_0 and the finite-rank-plus-scalar structure) and for which the finite-rank part of VXV* - X has nonzero trace. Covariance under such a V would give mu Tr(...) = 0 and fix mu along that direction.
     - Test: decide whether the conjugations V with VXV* - X equal to a finite-rank operator plus a constant contain one outside the products (1 + finite rank) U_{alpha,n}. For those products the trace vanishes: V = (1 + A)U_{alpha,n} gives VXV* - X = (1 + A)X'(1 + A)* - X = s + AX' + X'A* + AX'A* with X' = X + s, so the trace is again Tr(X'(A + A* + A*A)) = 0. Candidates must therefore differ from these by a non-compact part, for example a rotation or dilation acting on X_2, X_3. Whether any exist is not known.
     - It is positive-aimed, since it could fix mu. It may turn out empty: for V = 1 + finite rank the trace vanishes identically, as V8 shows.
     - It does not touch M on the X_2, X_3 shifts unless VXV* - X has a constant part there.
  5. **(Tr) or norm continuity from a finite-N regularization** (needs s_N = o(1/N)). It is needed only for the literal form.
  6. **The X_2, X_3 columns of M.** Irrelevant to every recorded use.
  7. **A regulator on the constant shifts.** It is an imported datum, and the expected outcome is the L1629-1631 no-go, so it goes last.

## Special instructions for the gatekeeper

- **Diff round.** Only src L23, L24 and L27 changed (see `payload_r1_r2.diff`). Everything outside the three edited clauses is byte-identical; `edit212_r2.py` asserts this.
- **Re-check that clause (c) matches item 210:**
  - "neither the kinetic action nor covariance under \(\mathcal U_0\) restricts them";
  - "this relation leaves \(\mu\) and the action on the shifts of \(X_2\) and \(X_3\) free".
- **Re-check that clause (a) says nothing about how an H_D identification would proceed.**
- **V8:** please run it at off-default parameters.
- **Do not let this be read as:**
  - kappa = 0 derived;
  - the open step proved;
  - the symmetry class shown to be full;
  - the j_P selection derived;
  - the H_D identification addressed;
  - a statement about general conjugations.
- **Closer token:** count the full phrase "and close nothing in Problem~A.": 28 -> 29.
