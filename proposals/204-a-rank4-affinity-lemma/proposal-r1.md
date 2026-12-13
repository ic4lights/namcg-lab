# Proposal 204-a-rank4-affinity-lemma, round 1

## Result

The open step recorded at appH L1788-1819 (item 202) has its hypotheses fixed at appH L1838 (item 203): T(X) = X, the
full kinetic action preserved, and the bracket condition (the A_{4,12} bracket relations carried to themselves up to
an overall sign). The step asks that every such T be of the recorded form X_k -> R_k^l U X_l U^* + c_k. This package
gives two results.

1. **Bounded negative (exact, explicit).** As stated, the open step is false. Two explicit one-parameter groups of
   smooth bijections of the configuration space satisfy all three conditions and are not of the recorded form:
   - T_s, configuration-dependent conjugations Y -> e^{is phi(Y) P_u} Y e^{-is phi(Y) P_u};
   - T'_s, configuration-dependent shifts of X_0 and X_1, Y_k -> Y_k + s phi(Y) delta_k with delta_2 = delta_3 = 0.

   The negative's hypothesis class is the three conditions as stated, which place no condition linking the values of
   T at different configurations. It holds for every smooth phi of the stated type. It persists on every
   neighbourhood of X, for one-parameter groups, and, by choosing g, for maps whose differential at X is the identity.

   The conclusion is that the open step can hold at most modulo these maps. The missing hypothesis is an equivariance
   or gauge-quotient condition on T.
2. **Positive sub-lemma (exact derivation, DERIVED within its class).** Take transformations of the *conjugation form*
   T(Y)_k = R_k^l U Y_l U^* + C_k with:
   - R constant, with R^T diag(w) R = diag(w);
   - U unitary or antiunitary, with U D_0 = D_0 for D_0 = C_c^inf(R^2 \ {0});
   - operator-valued C_k on D_0 that do not depend on Y.

   For these, T(X) = X together with kinetic-action invariance forces every C_k to be a real multiple of the
   identity. T is then of the recorded form and, by item 203, lies in the class. The bracket condition is not used.
   The **third-order term** is what does it. The point reflection X + a -> X - a (R = -1, U = 1, C = 2X) preserves
   S_2 and S_4 and is excluded only through S_3. This is the "cubic-term invariance" step of the review-203-r2
   route, carried out.

Nothing in Problem A closes. The open step stays open in its corrected form, modulo configuration-dependent
conjugations and shifts. So does fullness.

## Target and status

- Problem A (problem-ledger appendix `sec:status-A`, appH L15-20, read live): "Status: OPEN. Priority: CRITICAL PATH
  for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L377-378: "OPEN; CRITICAL PATH for the
  matrix-derived label". No discrepancy. The ch17 completion criterion (L703-706) for A is "Assumption
  ass:dictionary is derived, or the chains of the other items are re-derived without invoking it". ch17 L671-676:
  A and E are unsequenced, and B or F invoking ass:dictionary is DERIVED only after A.
- Frontier edge: `A.map.rank4-affinity-lemma` (chain 4, rank 4, state untried). It sits one hop below the Problem A
  Missing step (appH L1844-1851) via the item-202 fullness program.
- Original target of the edge: every transformation with T(X) = X, full kinetic action preserved and the bracket
  condition off X is of the recorded form (appH L1354, L1788-1819, L1838).
- Dependencies used: the realization and irreducibility (appH L146-168), the class and its derivation for the
  recorded form (L1354-1361, not re-derived), the third-order term (L1669-1674), the item-202 Lie facts (L1788-1819)
  and the item-203 reading T(X) = X (L1820-1842).
- Classification of this package's results: (1) DERIVED bounded negative within the stated hypothesis class;
  (2) DERIVED sub-lemma within the conjugation-form class. The original target is not met. The edge is
  PROGRAMME-CONDITIONAL / open.

## Source reading

Digest + targeted reads. The digest is `dirty-chapters: yes` from accepted uncommitted integrations, so the
working-tree files were read directly. PRE was re-hashed live: appH sha1 aa4428581812aa9a9b6e1890add03480397f93f7,
1,217,165 B (dispatch pin confirmed).

Read in full:
- appH L15-20, L146-168 (stationary point, realization, irreducibility proof in the Weyl-pair paragraph), L1340-1376,
  L1669-1680, L1786-1851;
- ch17 L377-392, L668-677, L703-706;
- frontier.yaml entries `A.map.rank4-affinity-lemma` (L9-22 recommended block; L2155-2175 edge) and post-127 notes;
- review-203-r2 L104-136;
- the 203 r2 script pack (template).

Also read: review-202-r2 L100-112 (scope and ranked avenues) and the head of ledger `## 203`. No unreadable files.

## Research and reasoning

### Setting

- Background X_k = i ell E_k on H = L^2(R^2), with signs w_k (appH L146-150).
- D_0 := C_c^inf(R^2 \ {0}).
  - Each X_k maps D_0 into D_0, since it is a first-order operator with polynomial coefficients.
  - Each U_{alpha,n} (multiplication by |zeta|^{i alpha} e^{i n theta}, smooth on R^2 \ {0}) maps D_0 onto D_0.
  - So does h_P^{it} = (2 pi)^{-2it} U_{2t,0} (appH L1830).
- Configurations: Y = X + a + c.
  - Each a_k is Hermitian of finite rank with range in D_0.
  - c_k is in R.1.
  - The R = 1 class elements (1, lambda U_{alpha,n}, ell(-alpha,n,0,0)) (item 203) map this set to itself:
    X + a + c -> X + U a U^* + c.
- Delta S(Y) := S(Y) - S(X), with S the kinetic term (C = 0, no matter). Expanding Z = X + a:
  - the commutator is [Z_mu, Z_nu] = F + k^(1) + k^(2), with F = [X_mu, X_nu], k^(1) = [X_mu, a_nu] + [a_mu, X_nu]
    and k^(2) = [a_mu, a_nu];
  - each term of Delta S other than Tr(FF) contains a finite-rank factor with range in D_0, so Delta S = S_1 + S_2 +
    S_3 + S_4 is a finite sum of finite-rank traces;
  - S_1 = 0 by stationarity on the Schwartz space (L150), which contains D_0;
  - S_3 is the appH L1671-1674 formula;
  - commutators are shift-blind, so Delta S does not depend on c.

### (1) Bounded negative: the three conditions do not force the recorded form

Fix a unit vector u in D_0, its projection P_u = |u><u|, a smooth real g with g(0) = 0, and delta = (delta_0,
delta_1, 0, 0). Put phi(Y) = g(<u,(Y_2 - X_2)u>), and define

    T_s(Y) = e^{i s phi(Y) P_u} Y e^{-i s phi(Y) P_u},    T'_s(Y)_k = Y_k + s phi(Y) delta_k .

The checks:

- **Well-defined on configurations.**
  - V := e^{i theta P_u} = 1 + (e^{i theta} - 1) P_u. So V X_k V^* - X_k is finite-rank and Hermitian, with range
    in span{u, X_k u}, which lies in D_0.
  - V a V^* has range in D_0, and V c V^* = c.
  - T' adds real scalars only.
- **Group law and bijectivity.**
  - phi(V Y V^*) = phi(Y) for V = e^{i r P_u}, because <u, V Y_2 V^* u> = <u, Y_2 u> (V^* u = e^{-ir} u). Hence
    T_s o T_t = T_{s+t}, and T_{-s} is the inverse.
  - phi is unchanged by shifts of Y_0 and Y_1, which are the only components T' moves. Hence T'_s o T'_t = T'_{s+t}.
- **T(X) = X.** phi(X) = g(0) = 0.
- **Action.**
  - For T': every term of S is built from commutators, which are blind to scalar shifts.
  - For T: write F(Y) = sum w w [Y,Y][Y,Y] and V = 1 + K, where K is finite-rank with range in D_0. Then
    Delta S(V Y V^*) - Delta S(Y) = Tr(V F(Y) V^* - F(Y)) = Tr(K F V^* + F K^*). By cyclicity for finite-rank
    operators with range in D_0 this is Tr(F (V^* K + K^*)) = Tr(F (V^*(V - 1) + V^* - 1)) = 0.
- **Bracket condition.**
  - Let Res_{kl}(Y) = [Y_k, Y_l] - i ell eps c_{kl}^m Y_m. Then Res(V Y V^*) = V Res(Y) V^*, so solutions with
    sign eps go to solutions with the same eps.
  - Res(Y + f delta) = Res(Y) - i ell eps f c_{kl}^m delta_m = Res(Y), because c_{kl}^m = 0 for m in {0,1}: every
    bracket of A_{4,12} lies in span(E_2, E_3).
  - With delta = e_2 the residual changes. This is the control in the script.
- **Not of the recorded form.**
  - A class element that fixes X maps X + t a to X + t R U a U^*, which is linear in t.
  - T_1 with g = x^2 and a = (0, 0, P_u, 0): phi(X + t a) = t^2 and a commutes with P_u, so
    T_1(X + t a) - X - t a = e^{i t^2 P_u} X e^{-i t^2 P_u} - X. This vanishes at t^2 = 2 pi. It is nonzero at t = 1:
    applying (e^{i} - 1) P X_2 + (e^{-i} - 1) X_2 P + |e^{i} - 1|^2 P X_2 P = 0 to u would force X_2 u to be a
    multiple of u, but X_2 = -ell zeta_1 is a multiplication operator without eigenvectors. A function that is
    linear in t, vanishes at 0 and at sqrt(2 pi), and is nonzero at 1 does not exist.
  - T'_1(X + a) - X = a + phi delta 1. If this equalled R U a U^*, a finite-rank operator, then phi delta 1 would be
    finite-rank, which is impossible in infinite dimension for phi delta nonzero.
- **Linearisation.** For g(x) = x, d T_1|_X (a) = a + i <u, a_2 u> [P_u, X], and i[chi, X] with chi = <u,a_2 u> P_u
  is a gauge direction. For g(x) = x^2, d T_1|_X = 1. In both cases the maps act on the fluctuations, to linear
  order, only by gauge directions (T) or constant shifts (T').

**Hypothesis class of the negative:** maps T on the configurations with T(X) = X, Delta S o T = Delta S, and the
bracket relations carried to themselves up to sign, with no condition linking the values of T at different
configurations. It holds within smooth maps, one-parameter groups and neighbourhoods of X. It also holds for any
action invariant under conjugation (T_s) or built from commutators (T'_s), not only the kinetic term.

**What it does not say:** nothing about the open step modulo configuration-dependent conjugations and shifts.

### (2) Positive sub-lemma: cubic-term invariance forces the recorded form within the conjugation class

**Class P.** T(Y)_k = R_k^l U Y_l U^* + C_k, where:
- R is constant with R^T diag(w) R = diag(w);
- U is unitary or antiunitary with U D_0 = D_0;
- C_k are symmetric operators on D_0, independent of Y.

**Claim.** If T(X) = X and Delta S(T(X + a)) = Delta S(X + a) for every finite-rank Hermitian a with range in D_0,
then C_k = R_k^l d_l with d_l real. So T is of the recorded form, and by item 203 (appH L1835-1836) it is in the class.

**Proof.**
1. **Reduction to the background X + D.**
   - T(X) = X gives C = X - R U X U^*, so T(X + a) = X + R U a U^*.
   - The kinetic term is invariant under label maps preserving diag(w), since the contraction sum w_mu w_nu
     [.,.][.,.] is O(w)-invariant.
   - It is also invariant under conjugation by U. For antiunitary U, Tr(U M U^*) is the complex conjugate of Tr M,
     and S is real.
   - Hence Delta S_X(R U a U^*) = Delta S_{X'}(a) with X' = R^{-1} U^* X U = X + D. The difference is taken in the
     same finite-rank sense, because U D_0 = D_0, and D_k is symmetric on D_0.
2. **Degree-three term.** Scaling a -> t a separates the degrees. The degree-3 parts are linear in the background
   (k^(1) is linear in X). So the condition gives S_3(a; D) = 0 for all a.
3. **Two-component split.** Put a_j = A and a_k = s B (j != k), with the other components zero. Then
   k^(2)_{jk} = s[A,B] = -k^(2)_{kj}, and k^(1)_{jk} = [D_j, sB] + [A, D_k] = -k^(1)_{kj}. So

       S_3(a; D) = -(w_j w_k / g^2) ( s^2 Tr([D_j,B][A,B]) - s Tr([D_k,A][A,B]) ),

   and Tr([D_k,A][A,B]) = Tr(D_k [A,[A,B]]) by finite-rank cyclicity. Both coefficients of the polynomial in s
   vanish, so Tr(D_k [A,[A,B]]) = 0 for all finite-rank Hermitian A, B with range in D_0, and for every k.
4. **Witness.** Let u, v in D_0 be orthonormal, A = P_u, B = |u><v| + |v><u| and B' = i(|u><v| - |v><u|).
   - [P_u, B] = |u><v| - |v><u| and [P_u, [P_u, B]] = B. Likewise [P_u, [P_u, B']] = B'.
   - Tr(D B) = 2 Re <v, D u> and Tr(D B') = -2 Im <v, D u>. Hence <v, D_k u> = 0.
   - Replacing (u, v) by ((u+v)/sqrt2, (u-v)/sqrt2) gives (<u,D_k u> - <v,D_k v>)/2 = 0.
   - For non-orthogonal unit vectors u, v, compare both with a unit vector of D_0 orthogonal to both (D_0 is
     infinite-dimensional). So <u, D_k u> = d_k for every unit u in D_0, with d_k real by symmetry.
   - Then D_k u - d_k u is orthogonal to u. It is also orthogonal to every v in D_0 orthogonal to u, and these
     v = v' - <u,v'>u are dense in u^perp. So D_k = d_k on D_0.
5. **Conclusion.**
   - From D = d: U^* X U = R(X + d), so X = R U X U^* + R d, using U d U^* = d for real scalars. Then
     C = X - R U X U^* = R d.
   - Equality of the degree-2 and degree-4 terms is then automatic: scalars drop out of every commutator.

**The cubic term is necessary.** Take the point reflection X + a -> X - a (R = -1 in O(w), U = 1, C = 2X).
- S_2 and S_4 are even and S_1 = 0, so it preserves Delta S if and only if S_3 vanishes identically.
- Here D = -2X is not scalar, since X_2 is not a multiple of the identity. By steps 1-5 the reflection does not
  preserve Delta S, so S_3 does not vanish identically.

S_2 alone, or S_2 + S_4 alone, therefore does not force the recorded form even inside class P. This sharpens the
item-203 sentence "the recorded data that distinguish among them come from the third-order term".

**The bracket condition is not used in (2).** Once T is in the class, the bracket condition gives c_2 = c_3 = 0
(already recorded at L1357 and L1827; not re-derived).

### Relation to the review-named route and instrument

- **Route (review-203-r2 avenue 1): "cubic-term invariance, then Der = ad and Aut^0 inner".**
  - Step (2) carries out the cubic-term step, but only once the conjugation form with configuration-independent
    parameters is available.
  - The Der = ad / Aut^0 inner step then acts on R exactly as at L1355-1356 and is not repeated.
- **Instrument (review-202-r2 L109): "Mackey/Stone-von Neumann uniqueness together with Der = ad".**
  - Uniqueness of an irreducible representation up to unitary equivalence would at best say that T maps each
    bracket solution Y to U(Y) Y U(Y)^* plus shifts, with U(Y) depending on Y.
  - The negative (1) shows that such configuration-dependent conjugations satisfy all three conditions. So the
    instrument cannot by itself produce configuration-independent parameters.
  - Status: conjecture/lead, not derived here. No representation-uniqueness theorem for A_{4,12} was proved or cited.

### Literature

- No literature is used for any derivation in this package.
- The classical linear-preserver results on maps preserving commutativity (Watkins; Omladic; Bresar-Miers; Semrl)
  bear on avenue B below. They are not in bib/namcg.bib, were not fetched, and are **not independently verified**.
  They are not cited in the payload.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | T_s and T'_s are one-parameter groups of bijections of the configurations, fix X, preserve Delta S, and carry bracket solutions with sign eps to solutions with sign eps | established derivation (finite-rank traces on D_0; numerically checked in finite dimension) |
| C2 | Neither T_1 (g = x^2) nor T'_1 (phi delta != 0) is of the recorded form | established derivation |
| C3 | The open step as stated (appH L1788-1819, hypotheses L1838) is false; it can hold at most modulo configuration-dependent conjugations and shifts of X_0, X_1 | established bounded negative; hypothesis class as in (1) |
| C4 | d T_1 at X differs from 1 by a gauge direction (g = x) or equals 1 (g = x^2) | established derivation |
| C5 | Class P with T(X) = X and Delta S preserved implies C_k = R_k^l d_l, so T is of the recorded form and in the class | established derivation within class P (hypotheses: R in O(w), U unitary/antiunitary with U D_0 = D_0, C independent of Y) |
| C6 | Point reflection preserves S_2 and S_4, reverses S_3, and S_3 does not vanish identically | established (corollary of C5) |
| C7 | A Mackey/SvN-type uniqueness can at best give configuration-dependent U(Y) | conjecture/lead (not derived) |
| C8 | The open step modulo configuration-dependent conjugations/shifts; fullness; the Y-map residual | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Insert-only. The new paragraph goes immediately before the unique
two-line anchor at PRE L1844-1845:

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

That anchor is preceded by a blank line, after the item-203 paragraph closer "...derive the dictionary assumption,
and close nothing in Problem~A." (PRE L1842). The single-line heading occurs 9 times and is never used as the anchor.
No existing sentence is replaced, amended or removed. No label, status, scope, assumption or definition is touched.
The payload has no `\label`, no `\cite`, and no status tokens.

`\ref`/`\eqref` used: `eq:Smatrix` (ch03-matrix-action.tex L143) and `def:rhoD`. Both are verified by the kit label
guard against `pk.chapter_labels()`. `eq:Smatrix` was also checked with `python scripts/label_index.py eq:Smatrix`.
Both are already used by the item-203 paragraph.

The payload is reproduced verbatim from `payload_src_r1.tex` (LF source; the splice uses its CRLF form):

```latex
\paragraph{Configuration-dependent symmetries of the rank-\(4\) point and the recorded form.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitaries \(U_{\alpha,n}\), the kinetic term of Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\) and no matter term, its third-order term \(S_3\) of the paragraph on that term, and the symmetry class \(X_k\mapsto R_k{}^lUX_lU^*+c_k\) with the reading \(T(X)=X\) of the preceding paragraph.
Let \(\mathcal D_0=C_c^\infty(\mathbb R^2\setminus\{0\})\), which every \(X_k\) maps into itself and every \(U_{\alpha,n}\) maps onto itself.
Take as configurations the \(Y=X+\mathsf a+c\), with each \(\mathsf a_k\) Hermitian of finite rank with range in \(\mathcal D_0\) and each \(c_k\) a real multiple of the identity; the elements of the class with \(R\) the identity map this set to itself.
Write \(\Delta S(Y)\) for the kinetic term of \(Y\) minus that of \(X\); it is a polynomial of degree four in \(\mathsf a\), given by finite-rank traces, and it does not depend on \(c\).
The three conditions of the open step recorded above, \(T(X)=X\), \(\Delta S(T(Y))=\Delta S(Y)\) and the \(\mathcal A_{4,12}\) bracket relations carried to themselves up to an overall sign, do not force the recorded form, because they do not tie together the values of \(T\) at different configurations.
Fix a unit vector \(u\in\mathcal D_0\) with projection \(P_u\), a smooth real function \(g\) with \(g(0)=0\), and real \(\delta_0,\delta_1\), and put \(\delta_2=\delta_3=0\),
\[
\phi(Y)=g\bigl(\langle u,(Y_2-X_2)u\rangle\bigr),\qquad
T_s(Y)=e^{\mathrm is\phi(Y)P_u}\,Y\,e^{-\mathrm is\phi(Y)P_u},
\]
\[
T'_s(Y)_k=Y_k+s\,\phi(Y)\,\delta_k\qquad(s\in\mathbb R).
\]
Since \(\phi\) is unchanged by conjugation with \(e^{\mathrm irP_u}\) and by shifts of \(Y_0\) and \(Y_1\), each family is a one-parameter group of bijections of the configurations, and each fixes \(X\).
The map \(T_s\) preserves \(\Delta S\), because \(e^{\mathrm is\phi P_u}-1\) has finite rank and range in \(\mathcal D_0\), so that the trace is unchanged by the conjugation; it carries every configuration that satisfies the bracket relations with either sign to one that satisfies them with the same sign.
The map \(T'_s\) preserves \(\Delta S\) because the kinetic term depends on the matrices only through their commutators, and it carries solutions of the bracket relations to solutions because the brackets of \(\mathcal A_{4,12}\) take values in the span of \(E_2\) and \(E_3\).
Neither is of the recorded form.
An element of the class that fixes \(X\) maps \(X+t\mathsf a\) to \(X+tR_k{}^lU\mathsf a_lU^*\), linearly in \(t\).
For \(g(x)=x^2\) and \(\mathsf a=(0,0,P_u,0)\), the difference \(T_1(X+t\mathsf a)-X-t\mathsf a\) is \(e^{\mathrm it^2P_u}Xe^{-\mathrm it^2P_u}-X\), which vanishes at \(t^2=2\pi\) but not at \(t=1\), since \(u\) is not an eigenvector of \(X_2\), so it is not linear in \(t\).
Also \(T'_1(X+\mathsf a)-X\) differs from the finite-rank \(\mathsf a\) by a nonzero multiple of the identity whenever \(\phi\) and \(\delta\) are nonzero, whereas for an element of the class that fixes \(X\) it is the finite-rank \(R_k{}^lU\mathsf a_lU^*\).
For \(g(x)=x\) the differential of \(T_1\) at \(X\) is \(\mathsf a\mapsto\mathsf a+\mathrm i\langle u,\mathsf a_2u\rangle[P_u,X]\), which differs from the identity by a gauge direction.
So the conditions admit configuration-dependent conjugations and configuration-dependent shifts of \(X_0\) and \(X_1\), and the open step can hold at most modulo these.
Within transformations of the conjugation form \(T(Y)_k=R_k{}^lUY_lU^*+C_k\), with \(R\) a constant matrix as in the class, \(U\) unitary or antiunitary mapping \(\mathcal D_0\) onto itself and operators \(C_k\) on \(\mathcal D_0\) that do not depend on \(Y\), the kinetic action alone forces the recorded form, without the bracket condition.
Indeed \(T(X)=X\) gives \(C_k=X_k-R_k{}^lUX_lU^*\), so \(T(X+\mathsf a)=X+R_k{}^lU\mathsf a_lU^*\); since the kinetic term is invariant under the label rotations that preserve \(\operatorname{diag}(w)\) and under conjugation, \(\Delta S\) is preserved if and only if its expansion about \(X\) agrees, for every \(\mathsf a\), with the expansion about \(X+D\), where
\[
D_k=(R^{-1})_k{}^l\,U^*X_lU-X_k .
\]
The third-order term is linear in the background, so its agreement means \(S_3(\mathsf a;D)=0\) for every \(\mathsf a\), with \(S_3(\mathsf a;D)\) the formula of the paragraph on that term with \(X\) replaced by \(D\).
For \(\mathsf a_j=A\), \(\mathsf a_k=sB\) with \(j\neq k\) and the other components zero, this is a polynomial in \(s\) whose linear coefficient is a nonzero multiple of \(\operatorname{Tr}(D_k[A,[A,B]])\).
For orthonormal \(u,v\in\mathcal D_0\), \(A=P_u\) and \(B\) equal to \(|u\rangle\langle v|+|v\rangle\langle u|\) or to \(\mathrm i(|u\rangle\langle v|-|v\rangle\langle u|)\), one has \([A,[A,B]]=B\), so \(\langle v,D_ku\rangle=0\); with \((u\pm v)/\sqrt2\) in place of \(u\) and \(v\), also \(\langle u,D_ku\rangle=\langle v,D_kv\rangle\).
Hence each \(D_k\), a symmetric operator on \(\mathcal D_0\), is a real multiple \(d_k\) of the identity on \(\mathcal D_0\), so \(C_k=R_k{}^ld_l\) is a constant, \(T\) is of the recorded form, and by the preceding paragraph it lies in the class.
The third-order term is needed here: the point reflection \(X+\mathsf a\mapsto X-\mathsf a\), of the conjugation form with \(R=-1\), \(U=1\) and \(C=2X\), preserves the terms of second and fourth order and reverses \(S_3\), which therefore does not vanish identically, since \(2X\) is not a multiple of the identity.
These are explicit configuration-dependent transformations that satisfy the three conditions of the open step without being of the recorded form, and an exact derivation from the third-order term that a transformation of the conjugation form with parameters independent of the configuration is of the recorded form.
They do not prove the open step modulo configuration-dependent conjugations and shifts, treat other configuration-dependent transformations, real-linear maps of the fluctuations that are not conjugations, including the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\), or an interacting action, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\), identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

Stale passages elsewhere: the item-202 sentence "the open step is to show that every such transformation is of the
recorded form" (L1808-1809) records the program's open step as it was then stated. The new paragraph sits in the
same section, two paragraphs later. It records that the step as stated fails and gives the form in which it can
still hold. No amendment is proposed here, because the dispatch is insert-only and amending existing wording is
outside its scope. Whether a one-clause forward qualifier at L1808-1809 is wanted is flagged for the gatekeeper
(Special instructions, item 5).

## Verification scripts

All are in `proposals/204-a-rank4-affinity-lemma/`. Run from the repository root.

| Script (sha1) | Checks | Expected invariant output |
|---|---|---|
| `verify204_r1.py` (715accaf...) | N1/N2 counterexamples, linearisation, A_{4,12} structure constants, covariance, S_3 formula, two-component split, witness, lemma (both directions), point reflection. Swept over N in {3,4,5,7}, w in {(+,+,+,+), (-,+,+,+), (+,+,-,+), (+,+,+,-)}, 3 seeds, unitary and antiunitary U, two choices of g, three choices of delta. | `counts: {'N1': 96, 'N1ctl': 96, 'N2': 144, 'N2ctl': 48, 'lin': 12, 'struct': 1, 'cov': 96, 's3': 48, 'split': 192, 'witness': 48, 'lemma': 96, 'refl': 48}`, `harness control fires: True`, last line `VERIFY204-R1 PASS` |
| `make204_r1.py` (4cfe022b...) | PRE pin, kit selftest, CRLF payload, escape survival, 15 content pins, overclaim/status/label guards with injected controls, anchor uniqueness / wrong-anchor / blank-line / idempotence controls, splice, insert-only by slicing | `SELFTEST PASS (23 positive controls fired; ...)`, `PRE sha1 aa442858... 1217165 B`, `POST sha1 7f9ff623... 1223755 B (PRE + 6590 B)`, `GUARD POST minus payload == PRE byte-exact` |
| `test_pins_r1.py` (96d441cb...) | independent re-hash of PRE/SRC/INS/POST, CRLF-only INS, insert-only, with mutation controls | `ALL PINS VERIFIED` |
| `cert204_r1.py` (b83454a6...) | out-of-repo pdflatex/bibtex x3 compile of the spliced appH, overfull scan, probes in PDF text, negative probes with controls, scratch removed | `CERT204-R1 PASS` |

Wrong-data controls in `verify204_r1.py`. Each must fire, and does:
- a non-scalar additive map in place of the conjugation changes S (N1ctl);
- delta = e_2 breaks the bracket residual (N2ctl);
- the identity in place of the linearisation fails;
- a scalar D_k gives a zero witness;
- a non-scalar D (asserted non-scalar) breaks S_3 in the lemma;
- a deliberately false check is recorded by the harness.

Reproduction pack:

```
python proposals/204-a-rank4-affinity-lemma/verify204_r1.py      # -> VERIFY204-R1 PASS   (~1-2 min)
python proposals/204-a-rank4-affinity-lemma/make204_r1.py        # -> report -> splice-r1.txt; POST 7f9ff623...
python proposals/204-a-rank4-affinity-lemma/test_pins_r1.py      # -> ALL PINS VERIFIED
python proposals/204-a-rank4-affinity-lemma/cert204_r1.py        # -> CERT204-R1 PASS     (~5-8 min)
```

Pins:

| Object | sha1 | Size | Notes |
|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | aa4428581812aa9a9b6e1890add03480397f93f7 | 1,217,165 B | |
| SRC `payload_src_r1.tex` (LF) | 9e6e4714fd09188a368dede77eae3a2039a1972c | 6,553 B | 35 lines |
| INS (CRLF) | ac58f9d19cd2749d50dedbc89e715e73c40d84cf | 6,590 B | CRLF 36 |
| POST (`appH-spliced-r1.tex`) | 7f9ff6234d297841c615d237ec3649600ca6b8b4 | 1,223,755 B | = PRE + 6,590 |

The anchor is at PRE L1844 / POST L1880, and the payload occupies POST L1844-1879.

Kit and cert lines (pasted from the outputs):
- `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`
- `GUARD escape survival: identical command multiset` / `CTRL escape-survival guard fires on a removed backslash`
- `GUARD content pins present exactly once (15)`; `CTRL scope pin fires ...`; `CTRL overclaim guard fires ...`;
  `CTRL status-token guard fires ...`; `CTRL label guard fires on an undefined reference`; anchor-uniqueness,
  wrong-anchor, blank-line-join and idempotence CTRLs fire
- CERT: `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]`; undefined citations/references 0,
  multiply defined 0; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `Output written: 541 pages`; git diff
  --check rc=0 with its control FIRED; every probe = 1; closer `and close nothing in Problem A.` = 24 (PDF) / 24
  (source), up from 23; negative probes all 0 with their controls fired; scratch removed.

Page count: the baseline is 539 (dispatch; item-203 cert). This 36-line insert measures **541 (+2)**. The cert's
first run had the template's 539/540 window and failed on that alone. The window was then set to the measured 541;
nothing else changed. The gatekeeper should confirm that +2 pages is plausible for 6.6 KB of appendix text with
three displays.

Housekeeping: a `__pycache__/` directory was created inside the proposal folder by a debug import of
`verify204_r1.py`. Removing it was denied by the permission system, and it is not part of the package.

## Decisions Taken

- **D1. What the open step's hypotheses mean.**
  - Decision: read "transformation" as an arbitrary map of configurations satisfying the three conditions, as the
    frontier edge requires ("Do not treat a statement for the recorded affine form as the lemma").
  - Reason: this reading makes the negative meaningful and locates the missing hypothesis exactly.
  - Rejected: silently restricting to configuration-independent parameters. That would turn the lemma into a
    statement about the recorded form, which is the excluded move.
- **D2. Which positive sub-class to prove.**
  - Decision: the conjugation form with operator-valued, configuration-independent shifts (class P).
  - Reason: it is the largest class in which the review-named cubic-term step goes through completely with
    derivation-grade control, and it consumes only recorded objects (S_3 at L1671-1674, the item-203 reading).
  - Rejected: (a) the label-blind real-linear class X + a -> X + R Phi(a). From S_4 it reduces to a
    commutator-norm preserver problem. Proving the needed preserver theorem in infinite dimensions was beyond this
    package's evidence boundary, and the literature is not in bib (not verified). Recorded as avenue B.
    (b) Proving the lemma modulo the gauge group. No equivariance hypothesis is recorded, and choosing one is the
    next package (avenue A).
- **D3. Configuration space.**
  - Decision: finite-rank Hermitian fluctuations with range in D_0 = C_c^inf(R^2 \ {0}), plus real scalar shifts.
  - Reason: D_0 is preserved by every X_k and by every U_{alpha,n}, and the manuscript already uses compact support
    in zeta != 0 (appH L170). All traces are then finite-rank, and the class with R = 1 maps the set to itself.
  - Rejected: Hilbert-Schmidt fluctuations without a domain condition. Traces against the unbounded D_k would then
    need extra domain hypotheses.
- **D4. Insert-only.** No amendment of the item-202 open-step sentence. The scope flag stays clean: no
  ass:*/scope/status touched, so the package is not STRUCTURAL.
- **D5. Cert page window** set to the measured 541 (see Verification).

## Milestone assessment

Routine. No critical-path step is derived from the matrix theory, and no missing link closes.

The package corrects the statement of an open sub-step: the item-202 open step as stated is false. It also derives
one sub-lemma (C5) of the corrected step. This could be read as a "reproducible obstruction that changes the
research direction" inside chain 4. It is not a milestone trigger.

## Status-label recommendation

Current critical-path set, from ch17 L703-706 and the ledger: A, B, C, D1, E, F, G-derived, N. Affected label:
Problem A only. Recommendation: **unchanged**, i.e. OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL. No label edit is in the payload.

## Author decision needed

None.

## Remaining open step

To meet the edge's target in its corrected form, three things are still needed.

1. **An equivariance or gauge-quotient hypothesis** that excludes T_s and T'_s, together with the lemma under it.
   Candidates:
   - (i) T commutes with the gauge action up to an automorphism of the unitary group,
     T(V Y V^*) = sigma(V) T(Y) sigma(V)^*;
   - (ii) T preserves a gauge slice (for example sum_k w_k [X_k, a_k] = 0) and the scalar-shift sector;
   - (iii) the statement is made on gauge orbits.
2. **A reduction from the hypothesis class to class P**, i.e. configuration-independent (R, U) and operator shifts.
   Then C5 finishes, and L1355-1356 handles R.
3. **The Y-map question** (L1374; separate edge). It is part of 2: the maps X + a -> X + Y(1 (x) V)Y^* a are
   configuration-independent and real-linear, but not of class P.

Fullness (review-203-r2 avenue 3) stays gated on 1-2.

### Hypotheses the obstruction depends on, and their relaxations (fork list)

The negative depends on:
- (h1) no condition linking T at different configurations;
- (h2) a conjugation-invariant action;
- (h3) brackets valued in span(E_2, E_3), which is what makes the e_0/e_1 shifts invisible;
- (h4) the configuration space admitting finite-rank conjugations and scalar shifts.

Explored here: (h1) restricted to configuration-independent parameters in conjugation form. This gave positive C5.

Avenues, ranked derivation-first:

- **A. Gauge-equivariant affinity lemma** (relaxes h1; positive-aimed, consumes C5).
  - Assume T is equivariant under the gauge group, as in candidate (i) above.
  - Derive configuration independence of (R, U) on the gauge orbit of X, then apply C5.
  - Candidate tools: irreducibility of X (L168) for sigma, and the review's Mackey/SvN instrument at the level of
    orbits.
  - This is the direct next package.
- **B. Real-linear class X + a -> X + L a** (relaxes the conjugation form).
  - S_4 invariance gives ||[L A, L B]||_2 = ||[A, B]||_2 componentwise for a label-blind L. It is a
    commutator-norm, hence commutativity, preserver.
  - Wanted: L = +-Ad U, with no scalar term in the finite-rank setting, via a preserver theorem proved in-package.
    The literature has not been verified.
  - Then C5 applies. This also settles the Y-map residual at L1374 inside the linear class.
- **C. Gauge-slice version** (relaxes h4). Restrict T to a background-gauge slice plus the scalar sector, and redo
  (1)-(2) there. T'_s survives unless the scalar sector is quotiented.
- **D. Interacting action / fermions** (relaxes h2). A fermionic term Tr(Psi-bar Gamma [Y, Psi]) is still
  conjugation-invariant, so T_s extends with Psi -> V Psi V^*. Expected to give the same negative. **Bottom of the
  list.** Not proposed as a next package while A-C are open.

Transfer: C5 and the negative transfer unchanged to `A.map.rank4-symmetry-class-fullness`. That parent's
"bracket-preserving, background-fixing class" must be read modulo configuration-dependent conjugations and shifts,
or with an equivariance hypothesis.

## Special instructions for the gatekeeper

1. **Must not be asserted:**
   - that the affinity lemma, fullness or j_P selection is proved;
   - that the negative closes the direction. It is bounded by h1-h4, and avenue A is open;
   - that C5 holds without U D_0 = D_0, or for configuration-dependent (R, U).
2. **Re-check the action invariance of T_s at the operator level:** finite-rank cyclicity with the unbounded
   F(Y) on D_0, and S_1 = 0 on D_0 (stationarity holds on the Schwartz space, L150).
3. **Re-check the s-split** coefficient -(w_j w_k / g^2)(s^2 Tr([D_j,B][A,B]) - s Tr(D_k[A,[A,B]])) against the
   L1671-1674 normalisation. The script's 'split' check uses g = 1.
4. **Off-default runs suggested for verify204_r1.py:** edit NS to include 2 and 9; edit ELL. Antiunitary U is
   already covered.
5. **Optional:** decide whether the item-202 open-step sentence (L1808-1809) warrants a forward qualifier, which
   would be a separate wording change. The insert stands on its own as written.
6. **Full-scan (3(a), ordinal 128)** is due on this review. The package is insert-only and touches no
   definition/assumption/scope/status, so 3(c) does not apply.
