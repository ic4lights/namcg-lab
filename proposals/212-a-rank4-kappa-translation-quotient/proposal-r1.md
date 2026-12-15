# Proposal 212-a-rank4-kappa-translation-quotient, round 1

## Result

Positive, derivation-grade within the item-210 setting (affinity (A), gauge covariance (G) or its reductions (G_sigma) / factorized sigma_I, kinetic action (S) with C = 0 and no matter term, finite-rank configurations Y = X + a + c with ranges in D_0, w not of split signature).

1. **The translation quotient is intrinsic, not chosen.** The matrices act on fluctuations through the derivations [X_k, .]; these annihilate constant shifts, and on the finite-rank parts [X_2, .] is already injective (kernel multiplier -l(zeta_1 - zeta_1'), appH L1335). So the joint kernel of the derivations on fluctuations a + c is exactly the constant shifts. The quotient "modulo constant shifts" is the quotient by this kernel, fixed by the background alone. It is not defined through T, kappa or any hypothesis.
2. **Group structure of T_c + kappa.** The data compose as (R,U,mu,M)(R',U',mu',M') = (RR', UU', mu R' + M mu', MM'). Equivalently (Tr a, c) transforms by the block matrix [[R,0],[mu,M]]. With M invertible the maps form a group. It is the semidirect product of the pure-shift normal subgroup {X+a+c -> X+a+mu Tr a+Mc}, which acts as the identity modulo constant shifts, and the class (mu = 0, M = R).
3. **Where the discontinuity lives.** Modulo constant shifts every map acts by a -> R U a U*, which is HS-bounded for every (mu, M). On the item-210 sequence Q_j/j the finite-rank image tends to 0 in HS norm and the constant part equals mu_k^l for every j. The discontinuity that removes mu in item 210 therefore lies entirely in the constant-shift component. Any condition stated on the quotient, continuity included, holds for T exactly when it holds for T_c.
4. **Consumer audit: every recorded use is kappa-insensitive.**
   - Delta S, S_2, S_3 and S_4 depend only on commutators.
   - j_P is the unique positive complex structure of a fixed-vector-free one-parameter orthogonal group on Hermitian HS fluctuations (L1364). A one-parameter group of the extended maps induces there the group of its image in the class, so the available groups are exactly the class's. Pure-shift groups induce the identity, which has every vector fixed, so they cannot compete.
   - Lifts of the flow with a nonzero shift exist: X + a + c -> X + h_P^{it} a h_P^{-it} + t nu Tr a + c, and the (e^{tm}, int_0^t e^{sm} ds nu) family. Each induces the flow. So j_P, h_fl and L_P are the same for the class and for the extended family, and the symmetry-input statement of L1374 has the same content for both.
   - Every map fixes X, since kappa(X) = 0. The coordinates, Theta-hat, h_P and k are background data. K_0 acts on fluctuations through the derivations and their joint functional calculus. The Fock data, L_fl and its modular group are built over h_fl.
   - Hence the H_quad specification, the lifting rule and the modular comparison are kappa-blind. Any flow-vs-H_D identification sees the flow only through its action on h_fl, which is the same for every lift.
5. **Uses that do see kappa** are statements about the constant shifts themselves:
   - the literal "of the recorded form" statement, which holds iff kappa = 0 (item 206);
   - functionals that do not vanish on constant shifts, e.g. Tr(Lambda (Y_k - X_k)) with Lambda trace class and Tr Lambda != 0, which differ at T(Y) and T_c(Y) by Tr(Lambda) kappa(Y)_k;
   - non-commutator action terms, such as a mass term.

   None of these is among the recorded uses.

**Consequence.** For every recorded use, kappa is harmless without (Tr) and without norm continuity. These uses consume the Lie-theoretic open step (L1808-1809) only modulo constant shifts, which is the form item 210 establishes under (A)+(G)+(S). (Tr) is needed only by the literal recorded-form statement.

**Honest residue.** kappa stays undetermined. No recorded use fixes (mu, M), and no covariance under conjugations can fix mu, because the trace is invariant under them.

This closes nothing in Problem A. It removes (Tr) from the list of inputs that the recorded downstream uses need. It does not derive (A), (Tr), the symmetry input, the j_P selection or the H_D identification.

## Target and status

- **Problem A**, appH `sec:status-A` (L12-21). Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. Labels are untouched.
- **Original target** (ch17 L700-702 and the Missing step, appH L2081-2088): derive Assumption `ass:dictionary`, or re-derive the other chains without it. The Missing step is an error-controlled identification of the K_0 / [X-hat, Phi] inclusion with H_D or U_ent.
- **Dependencies.** Per ch17 L671-676, A is not placed in the sequence, and B/F derivations that invoke `ass:dictionary` are DERIVED only after A.
- **Sub-chain.** The edge is `A.map.rank4-affinity-kappa-translation-quotient`, review-210-r2 avenue 1. It belongs to the symmetry-class sub-chain (items 202-210). That sub-chain feeds the j_P symmetry input (L1374, L1663) and the Lie-theoretic open step (L1808-1809). It is upstream of the Missing step and disjoint from it.
- **Classification:** PROGRAMME-CONDITIONAL. The result is conditional on (A)+(G)+(S) and on the recorded uses. It is not a DERIVED closure of anything.
- **No discrepancy** between the ledger label and ch17 at the passages read.
- **Closer count:** the full phrase "and close nothing in Problem~A." is live 28 -> 29, matching the dispatch. The looser string "close nothing in Problem~A." counts 29 -> 30. This is recorded so the integrator counts the right token.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, but dirty-chapters is yes, so it is vacuous. Pins were re-hashed live: appH e79fa4bb, 1,274,533 B.

Read in full:
- appH L12-21, L1255-1321, L1323-1394, L1396-1472, L1474-1656, L1658-1818, L1820-2089;
- ch03 eq:Smatrix (L139-160) and ch06 def:rhoD (L132-146);
- ch17 L640-735;
- review-210-r2 Open avenues and the 210 pack scripts (as templates);
- ledger ## 210;
- frontier post135 decision and edge (pointers only).

`label_index.py def:rhoD` was run (defined ch06:133; 19+ uses in appH, read at the relevant uses). No full scan was done: the package edits no definition, assumption, scope or status passage. Ordinal 136 is scan-exempt. The SME scout Route 1 was not read beyond the dispatch summary and was not used (see Decisions).

## Research and reasoning

**Setting** (item 210, appH L2050-2079). The objects are as follows.
- Configurations: Y = X + a + c, with a_k finite-rank Hermitian with range in D_0, and c_k real multiples of 1.
- Maps: T = T_c + kappa, with kappa(Y)_k = mu_k^l Tr a_l + (M - R)_k^l c_l.
- Linear part: L(a + c) = R U a U* + mu Tr a + M c.

**(a) Joint kernel.**
- If f = a + c has [X_k, f] = 0 for all k, then [X_2, a] = 0.
- By L1335, [X_2, .] acts on HS kernels as multiplication by -l(zeta_1 - zeta_1'). This multiplier is nonzero almost everywhere, so a = 0.
- Constants commute with everything, so the joint kernel is exactly the set of constants.
- Finite analogue: V6 shows nullity 1 for an irreducible pair, and nullity >= 2 for a reducible pair as the teeth.

**(b) Composition.**
- The finite-rank part of L'(a + c) is a' = R'U'aU'*.
- Tr a'_k = R'_k^l Tr a_l. Unitary or antiunitary conjugation preserves the spectrum of a finite-rank Hermitian operator.
- The constant part is c' = mu' Tr a + M'c.
- Then L(a' + c') = R U a' U* + mu Tr a' + M c' = RR' (UU') a (UU')* + (mu R' + M mu') Tr a + MM' c.
- Kernel K = {R = 1, U = unimodular constant}, acting by a + c -> a + mu Tr a + Mc. Section: (R, U) -> (R, U, 0, R).
- Decomposition: (R, U, mu, M) = (1, 1, mu R^{-1}, M R^{-1}) o (R, U, 0, R), uniquely, and K meets the class trivially, so the group is a semidirect product.
- Normality: the projection to (R, U) is a homomorphism. V1 checks the law with antiunitary U, the naive law mu + mu' as teeth, triviality of K modulo shifts, and normality.

**(c) Boundedness on the quotient.**
- On the quotient the map is a -> R U a U*, so its HS operator norm is at most ||R||.
- For Q_j/j in label l: the finite part of component k is R_kl U Q_j U*/j, with HS norm |R_kl| j^{-1/2}, while the constant part is mu_kl (V7).

**(d) j_P.**
- L1364 states the lemma: on the Hermitian HS operators with Re Tr, an orthogonal complex structure commuting with a fixed-vector-free one-parameter orthogonal group and making its generator positive is unique.
- The HS space contains no constants (L1335). The induced action of any map is the action of its class image.
- One-parameter groups: let g_t be a one-parameter group of the extended maps. Then p(g_t) is a one-parameter group of the class with the same induced orthogonal group.
- If p(g_t) is trivial, the induced group is the identity. Every vector is fixed, so the lemma's hypothesis fails and there is no competing structure.
- Lift witnesses:
  - mu_t = t nu, M_t = 1 satisfies mu_{t+s} = mu_t + M_t mu_s.
  - M_t = e^{tm}, mu_t = int_0^t e^{sm} ds nu satisfies the same cocycle (V5 sympy exact; the teeth case mu_t = t nu fails when m != 0).
  - h_P^{it} preserves D_0, being multiplication by the smooth unimodular |zeta|^{2it}(2pi)^{-2it}, so these are in the item-210 family with R = 1.
  - V4: J computed from the induced generator is identical for the lifts and the flow. The lift is a one-parameter group on configurations and differs from the flow there. Its scalar component on P_u is t nu_{k2}.

**(e) K_0 / H_quad / lifting / comparison / Fock.**
- kappa(X) = 0, since a = 0 and c = 0 at Y = X.
- K_0 on fluctuations is built by transfer (L1432-1441, L1538) from X_k (x) 1 (the transported derivations), [X_l (x) 1, .] and Theta-hat^{-1} (x) 1, the joint functional calculus of the transported X_2, X_3 (L1527-1537).
- The comparison (L1550-1566) is an identity of dGamma_F of one-particle operators on the Fock space over h_fl.
- None of these reads a configuration's constant part. V3 checks a K_0-type derivation-built functional and the kinetic term.
- Flow vs H_D: H_D (ch06 eq:HD-SD) is -ln rho_D of a diamond algebra. Any identification compares operators on the fluctuation Fock space. The flow enters through its induced group on h_fl, which is identical for every lift. So kappa can neither obstruct nor help this identification, which remains open.

**(f) Uses that see kappa.**
- The literal recorded form: item 206, L1924.
- Functionals nonzero on C: V3 teeth show F_Lambda changes by Tr Lambda * kappa, and a traceless Lambda is blind.
- Mass term: V3 teeth.
- The recorded regulated trace (L1621) is defined on HS fluctuations, so it is not among these. A regulator on C would be an imported datum in the sense of L1629-1631.

**Fork record (directive 2026-10-15/11-20).** The result depends on the following hypotheses. Each is listed with its relaxation and the outcome.
- **H1. (A) affinity.** Relaxation: derive (A) from scaling or smoothness. Not explored here. This is now the single supplied input that the recorded uses need from the sub-chain, which raises its leverage.
- **H2. (G)/(G_sigma) covariance class.** The multiplicity refinements of review-209 are untouched, and they are deprioritized by the review-209 routing note.
- **H3. Kinetic action only (C = 0, no matter).**
  - Cubic term: at finite N, Tr of any commutator vanishes, so the cubic term is shift-invariant there. At rank 4, Tr(c [X_nu, X_lambda]) is the trace of a non-trace-class operator, so it is not defined. Recorded as not treated.
  - Matter term: a matter term that is not a function of commutators would see kappa. That gives a positive-aimed route to constrain kappa from the action. This is the existing edge -matter-term-translation.
- **H4. The recorded-use list.** Any future use that reads constant shifts (a C-regulator, a matter or mass term) re-opens kappa. This is stated in the payload.
- **H5. The finite-rank configuration class.** Extension to HS-class configurations: on the HS completion Tr a is undefined, so mu Tr a is not even defined there. The quotient statement extends; the kappa family does not. Not added to the manuscript.

**Literature.**
- SME scout 20261213-1751 Route 1 (Miers 1971 / Bresar 1993, a central-term reading) was not fetched or verified and is not cited.
- A structural remark in the proposal only, not in the manuscript: kappa vanishes on commutators of finite-rank fluctuations, because Tr [a,b] = 0 and the scalar part of [a+c, b+c'] is 0. That is the shape "additive map plus a centre-valued term vanishing on commutators". This remark is self-contained and does not rely on the lead.

## Claim classification

| Claim | Class |
|---|---|
| Joint kernel of derivations on fluctuations = constant shifts | established (from L1335 injectivity) |
| Composition law [[R,0],[mu,M]], group, semidirect product, kernel trivial mod shifts | established (exact algebra; V1) |
| Quotient action HS-bounded for all (mu,M); Q_j/j discontinuity lies in C-component | established (V7) |
| Conditions on the quotient hold for T iff for T_c | established (induced maps equal) |
| Delta S, S_2-S_4 kappa-blind | established (commutator dependence; recorded) |
| j_P, h_fl, L_P same for class and extended family; symmetry-input statement same content | conditional on (A)+(G)+(S), established within it |
| Lifts of the flow with nonzero shift exist | established (explicit; V4, V5) |
| K_0, H_quad spec, lifting rule, comparison, Fock data kappa-blind | established (structure of recorded definitions) |
| Flow-vs-H_D identification sees the flow only through h_fl | established as a structural statement; the identification itself is unresolved |
| Uses seeing kappa: literal form, functionals nonzero on C, non-commutator terms | established (V3 teeth) |
| kappa harmless for recorded uses without (Tr) | conditional (on the recorded-use list and on (A)+(G)+(S)) |
| (mu, M) undetermined | established (no recorded use fixes them) |
| Derivation of (A), (Tr), j_P selection, H_D identification | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Insert-only. One new paragraph goes directly before the unique two-line anchor:

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

- This anchor is at PRE L2081-2082. The bare heading occurs 9 times; the two-line pair occurs once.
- The text before the anchor ends with the item-210 paragraph, `...derive the dictionary assumption, and close nothing in Problem~A.` followed by a blank line.
- No existing sentence is replaced, and everything is kept. There are no stale passages: the item-210 statements stay true and are not contradicted.
- Labels referenced: `def:rhoD`, which exists at ch06:133. No label is defined, no citation is added, and no status token is used.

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
The specification of \(H_{\mathrm{quad}}\), the lifting rule and the modular comparison \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) take only these data, so none of them depends on \(\kappa\), and an identification of the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, which would compare operators on the Fock space over \(\mathfrak h_{\mathrm{fl}}\), sees the flow only through its action on the fluctuations, which is the same for every lift.
The uses that do see \(\kappa\) are statements about the constant shifts themselves: the statement that a transformation is of the recorded form, which by the paragraph on affine gauge-covariant transformations holds exactly when \(\kappa=0\); a functional that does not vanish on the constant shifts, such as \(Y\mapsto\operatorname{Tr}(\Lambda(Y_k-X_k))\) with \(\Lambda\) of trace class and \(\operatorname{Tr}\Lambda\neq0\), whose values at \(T(Y)\) and \(T_{\mathrm c}(Y)\) differ by \(\operatorname{Tr}(\Lambda)\,\kappa(Y)_k\); and a term of the action that is not a function of the commutators, such as a mass term.
None of these is among the uses recorded above, and the regulated trace \(\mathsf a\mapsto\operatorname{Tr}(\Lambda\mathsf a)\) of the paragraph on the regulated trace is defined on the Hilbert--Schmidt fluctuations, which contain no constant shift.
For the recorded uses, therefore, \(\kappa\) is harmless without compatibility with finite-rank truncation and without norm continuity: they consume the open step of the paragraph on the Lie-theoretic structure of \(\mathcal A_{4,12}\) only modulo constant shifts, the form in which the preceding paragraph establishes it under the affinity and gauge-covariance properties and the kinetic action, and the recorded form itself is needed only by a use that reads the constant shifts.
The shift itself stays undetermined: no recorded use fixes \(\mu\) or \(M\), and no covariance under conjugations fixes \(\mu\), the trace being invariant under them.
These are an exact characterization of the constant shifts as the joint kernel of the derivations, an exact composition law and semidirect-product structure of the maps \(T_{\mathrm c}+\kappa\), an exact determination that each recorded use of the symmetry class reads the configurations only modulo constant shifts, explicit lifts of the flow with nonzero shift, and exact symbolic and finite-matrix computations.
They do not derive compatibility with finite-rank truncation, the affinity property or the symmetry input, determine \(\mu\) or \(M\), treat the coefficients and homomorphisms left open by the paragraphs on the gauge group, the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statements above, a matter term, the cubic term with \(C_{\mu\nu\lambda}\neq0\), a functional or regulated trace that reads the constant shifts, or an interacting action, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\), identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Bytes.**
- SRC (LF): sha1 838957804b9250266e3cb64136704be13ca72e82, 7,767 B, 29 lines.
- INS (CRLF + trailing blank CRLF): 42ac0975507ca4e70fd9c61e1763cf842095738c, 7,798 B, 30 CRLF.
- PRE: e79fa4bbed6fdabc0f58a9c15d5349bc021d5146, 1,274,533 B.
- POST: c7f47afc50fa33a51baa30b05946369be7ca055f, 1,282,331 B (PRE + 7,798 B).
- The anchor moves from PRE L2081 to POST L2111. The payload occupies POST L2081-2110.
- The closer "and close nothing in Problem~A." goes from 28 to 29.

**Right margin.** The out-of-repo cert reports 0 Overfull \hbox (max 0.000pt) and 0 undefined references, at 557 pp.

## Verification scripts

All scripts are in `proposals/212-a-rank4-kappa-translation-quotient/` and run from the repo root.

| Script | What it checks | Expected invariant |
|---|---|---|
| `python proposals/212-a-rank4-kappa-translation-quotient/verify212_r1.py [N n seed]` | V1 composition/semidirect/normality (antiunitary incl.), V2 T = T_c mod shifts, V3 commutator and K_0-type functionals blind vs teeth (Tr Lambda != 0, mass term), V4 lifted flows same J, pure-kappa identity, lift group law, V5 cocycle sympy-exact, V6 joint kernel nullity 1 (teeth 2), V7 HS norm -> 0 with scalar = mu | `VERIFY212 PASS` (default 14 5 212; off-default 30 7 5, 9 3 1, 60 10 77, 20 2 99, 45 12 2026: all PASS; outputs `verify212_r1-output.txt`, `verify212_r1-offdefault-output.txt`) |
| `python proposals/212-a-rank4-kappa-translation-quotient/make212_r1.py` | kit selftest, PRE pin, anchor uniqueness (heading 9x), SRC/INS pins, independent CRLF, escape survival + bare-token guards with controls, 20 content pins, 20 overclaim tokens + control, status/label controls, kit guards + 23 CTRL-FIRED, splice, insert-only, idempotence | `SELFTEST PASS (23 ...)`, `payload guards: CLEAN`, `POST sha1 c7f47afc50fa33a51baa30b05946369be7ca055f 1282331 B (PRE + 7798 B)` (`make212_r1-output.txt`, `splice-r1.txt`) |
| `python proposals/212-a-rank4-kappa-translation-quotient/test_pins_r1.py` | PRE/SRC/POST/INS pins, insert-only, closer 28 -> 29, position after item 210, mutation controls | `ALL PINS VERIFIED` |
| `python proposals/212-a-rank4-kappa-translation-quotient/cert212_r1.py` | out-of-repo pdflatex/bibtex cert of POST, probes, negative probes with controls | `CERT212-R1 PASS`, 557 pages, `Overfull hbox: total 0, > 2.0pt 0`, undefined 0, closer 29 in PDF |

Script sha1: verify e03931c6c7b7fa0701877fa769fb8d8be98018ef, make b5ad9a0d506da6f8e534d94fcfb54b31fc4d7f06, test_pins 43dc7327140bbdcbf1b62f40da2b2eb65f8913bb, cert 8e0a53b5f1fd3a136f360afa17f451ba737118ec.

Kit lines (from make212_r1-output.txt): `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`; `payload guards: CLEAN`; CTRL-FIRED for bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name; PRE/INS/POST lines as above; CERT PASS.

**Math caveat for the gatekeeper.** V4 reports "max dev 0.00e+00" because the quotient removes the scalar part exactly, so the induced matrices are bit-identical. Teeth that keep the check from being vacuous:
- "V4-teeth lift differs from the flow on configurations";
- "the lift shifts the scalar component of P_u by t nu_{k2}";
- V2-teeth, where the configuration-level deviation is 29.8.

## Decisions Taken

1. **Quotient choice.** The quotient is by the joint kernel of the derivations, not "by constants" stipulated. This answers the dispatch caution that the quotient must not exclude kappa by definition. The kernel is computed from the background, and kappa is not excluded: it is shown invisible to each recorded use, and the uses that see it are named.
2. **Positive framing.** "Harmless for the recorded uses" is chosen over "removed". kappa is not removed and stays undetermined; the payload says so. The rejected alternative was to fold this into a claim that the open step holds. Rejected because the literal form needs (Tr).
3. **SME Route 1 not used.** The Miers/Bresar lead is abstract-level, unverified and not in the bib. The package needs no citation. A self-contained structural remark is kept in the proposal only.
4. **Scope of the uses list.** The list is restricted to uses recorded in the Problem A section. Hypothetical future uses (a C-regulator, matter or mass terms) are named as the kappa-sensitive class rather than audited.
5. **Wording.** "uses" is used instead of "consumers", to match manuscript register.

## Milestone assessment

Routine. A sub-lemma clarifies which input the recorded downstream objects need. No critical-path step is derived, and the Missing step is untouched.

## Status-label recommendation

Critical-path set re-derived from ch17 L695-735: A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

- **For Problem A:** the Missing step is unchanged (L2081-2088), namely the error-controlled identification with H_D / U_ent.
- **Within the symmetry-class sub-chain**, ranked derivation-first:
  1. (A) affinity from a scaling or smoothness property. This is now the single sub-chain input that every recorded use needs, since (Tr) is no longer needed by them (edge -from-scaling-smoothness).
  2. The matter-term translation behaviour (edge -matter-term-translation). It is the one action ingredient that could see kappa, so it could positively constrain (mu, M) from the action rather than from a regularity input.
  3. Review-209 multiplicity avenues (non-factorized B_kl, non-sigma_I homomorphisms, antilinear I).
  4. (Tr) from a finite-N regularization. It is now needed only for the literal recorded form, so it is deprioritized.
  5. The X_2, X_3 columns of M. They are now irrelevant to every recorded use.
  6. A regulator on the constant shifts: an imported datum. Its expected outcome is the L1629-1631 no-go in a new class, so it is placed at the bottom.
- **Gating.** The j_P selection itself and the H_D identification are upstream of nothing here. They remain the symmetry input and the Missing step.

## Special instructions for the gatekeeper

- **Do not let this be read as:**
  - kappa = 0 derived;
  - the open step proved;
  - the symmetry class shown to be full;
  - the j_P selection derived;
  - any H_D identification.
- **Re-check these points:**
  1. The joint-kernel claim uses only [X_2, .] injectivity on HS (L1335). Finite-rank parts are HS.
  2. Composition law, including antiunitary U. The trace is preserved for Hermitian finite rank.
  3. The lift with M_t = e^{tm} uses mu_{t+s} = mu_t + M_t mu_s, because R = 1 along the flow.
  4. The statement that "K_0 acts through the derivations and their joint functional calculus" matches L1432-1441 and L1527-1538.
  5. The regulated trace of L1621 is defined only on HS fluctuations.
  6. The "open step" is the one named in the Lie-theoretic paragraph (L1808-1809). Item 210 establishes its modulo-shift form only under (A)+(G)+(S); the payload says exactly that.
- **Closer token:** count the full phrase "and close nothing in Problem~A.": 28 -> 29.
- **Off-default runs:** please run verify with your own (N, n, seed), e.g. `25 4 3`.
