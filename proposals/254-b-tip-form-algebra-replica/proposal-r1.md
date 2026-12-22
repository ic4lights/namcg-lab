# Proposal 254-b-tip-form-algebra-replica, round 1

## Result

The only cover of Tr rho_D^n with a matrix realisation recorded in the manuscript is the twisted coordinate
matrix w of the Renyi-trace paragraph, for the constant-Theta state and the scalar, ghost, a^3 and a^4
components. The integrated text records that the algebra replica is not that cover. For w this package
establishes the following.

1. **Exact identification (positive).** The cover is a displacement of the background of the cover:
   w = I_n (x) X + Delta_n, with Delta_n = (+)_r (X_{1+r/n} - X). Because every fluctuation operator is
   quadratic in the background, the following holds exactly:

       A(w) = I_{n^2} (x) A(X) + DA(I(x)X)[Delta_n] + 1/2 D^2A[Delta_n, Delta_n].

   - The equal-offset point I_n (x) X gives exactly the n^2-copy normalisation of item 252.
   - The partial trace of the tip over the sheets is n sum_r DA(X)[X_{1+r/n} - X], which has the transported
     form sheet by sheet. To this is added an X-independent quadratic term.
   - The displacement has strength r/n on sheet r. It is not small at any integer n >= 2.
2. **Exact tree-level classification (bounded no-go for the item-253 mechanism).**
   - The offset generator is u = 1/2 (N+1)^{-1} X. It satisfies u X^+ = theta I and [u, X^+] = theta |0><0|,
     a matrix Aharonov-Bohm flux at the tip.
   - Its tree Hessian image is H_S u = -2 theta sqrt(2 theta) |0><1|. This is nonzero and supported only at
     the tip, so u is not a tree zero mode. In particular it is not a translation, gauge or rotation mode.
   - Among real rotation-covariant displacements of the Heisenberg configuration, the only tree zero mode is
     the dilation. The dilation changes [X, X^+] uniformly and carries no tip. The imaginary rotation-covariant
     displacements are diagonal gauge directions.
   - So the item-253 mechanism (a tip carried by a non-symmetry tree zero mode) is unavailable for every
     rotation-covariant tip-carrying displacement about X. This includes the algebra-replica generator.
3. **Heat-trace obstruction (numerical at matrix level, with a continuum explanation).** The block with offsets
   (1, 1+a) carries the twist a.
   - The first-order heat-trace response to the transported part DA(X)[X_{1+a} - X] decays roughly as 1/t. It
     is below 0.004 at t = 320 for a = 1/4, 1/2, 3/4, so it carries **no area term**.
   - The first-order response to the whole block change is the heat-trace counterpart of the item-252 formula
     S_D = -Tr(G_1 P). It grows as -(a^2/4) ln K, where K is the Fock truncation: the infrared-log-divergent
     diamagnetic term theta^2 a^2 / r^2.
   - The exact difference converges in K.
   - Each realised component contributes 1/6 != 0 to c_A (integrated).
   - **Consequence.** S_D of the actual cover is given neither by the transported tip nor by the continued
     partial trace. The item-252 premise, that the continuation is regular term by term in 1/n - n, **fails for
     this cover**. The item-253 identities do not apply to its entropy through its tip.
3b. **One-loop stationarity of X (exact).** The Heisenberg configuration is stationary for every spectral
   function of A along all displacements of finite support, by the translation and rotation covariance of the
   Fock displacement operators together with irreducibility. So the transported tip with any finitely supported
   u gives S_D = 0 identically. Only non-normalisable, flux-type u (like the offset generator) give a nonzero
   finite-t response, and it decays.
4. **What it is instead.** The area term is carried by the **relative twist between sheets**, that is the
   off-diagonal (bifundamental) blocks with different left and right backgrounds. It enters beyond first order
   in the displacement:
   - The exact single-twist difference converges in K, so second and higher orders cancel the diamagnetic
     growth.
   - The large-t per-block constant -a(1-a)/2 is non-analytic at a = 0.
   - Its second a-derivative at a = 0 grows with t: -0.297, -0.701, -1.292 at t = 5, 20, 80.

**Classification.** Two parts are established derivations:
- (1) the exact identification;
- (2) the exact tree-level classification, which is a bounded no-go for the item-253 mechanism in its class.

The heat-trace obstruction (3) is a numerically verified bounded obstruction with a continuum explanation. It
also identifies where the entropy lives. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
Nothing is closed.

## Target and status

- **Problem:** B, the replica Ward identity (appH `sec:status-B`, L2199).
- **Ledger label (verbatim, appH L2203-2205):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
  CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is
  not derived."
- **Original target (Missing step, appH L2225-2234):** derive delta S_D = 0 from the microscopic dynamics for the
  allowed fixed-volume variations, together with the area contribution and its relation to the emergent metric,
  without presupposing that metric or the Chapter 5 split.
- **ch17 (L664-665, L707-710):** "derive the fixed-volume tensor-block stationarity from the microscopic action,
  not only for conformal variations". The completion criterion for B is: ass:EE no longer an assumption; the
  non-conformal tensor block is included; ass:dictionary is not invoked.
- **The two sources agree.** No discrepancy was found between ch17 and the appH ledger label.
- **Frontier edge:** `B.stationarity-tip-form-algebra-replica`
  (reports/graph/frontier.yaml `recommended_next_target_post253`). Its source is review-253-r3, ranked
  relaxation 1.
- **Dependencies.**
  - Problem A gates only the DERIVED label (ch17 L671-676).
  - Problem F gates only the area half.
  - The stationarity half is ungated.
- **Status of this package:** PROGRAMME-CONDITIONAL. It is an identification plus a bounded obstruction, not a
  derivation of the target.

## Source reading

**Mode:** digest + targeted reads. The digest was CURRENT, with dirty-chapters: yes. appH carries the
uncommitted item-252 and item-253 integrations, so I read the working-tree file directly. The live sha1 is
7aaf68cbafba727cf8f28688b60cfb18a9e159e7, equal to PRE.

**Read in full:**
- appH L2196-2520, all of the Problem B section through the item-253 paragraph:
  - Missing step;
  - the stationarity/counted-space and fixed-volume correction paragraphs;
  - the item-252 normalisation paragraph, L2372-2447;
  - the item-253 transported-tip paragraph, L2448-2518.
- Replica insertion identity, L2925-2965.
- Schwinger-Dyson insertion, L3225-3237.
- Measure Jacobians, L3238-3258.
- Replica built from the matrix algebra, L3259-3277.
- Dirac fields on that replica, L3278-3300.
- Renyi trace of the constant-Theta state and the coordinate matrix w, L3301-3327.
- Modular flow with nonconstant Theta^{12}, L3328-3356.
- Rotation-covariant delta-rho = 0 directions, L3357-3378.
- ch17 L650-712.
- ch03 eq:Smatrix, L139-170.
- ch06 ass:EE, L68-84.
- reports/ledger.md ## 252 and ## 253.
- proposals/253-b-trace-bgp-on-shell/review-r3.md and JOURNAL.md.
- The frontier key `recommended_next_target_post253`.
- Scout reports/sme-scout-20261221-1544.md, S2 and S5.

`python scripts/label_index.py ass:EE` was run (the only `\ref` in the payload). The use sites bearing on B, at
appH 2249 and 2313, were read.

No full scan was performed. No definition, assumption, scope or status passage is changed. Nothing was
unreadable.

## Research and reasoning

### 0. Which cover

Item 253 assumed a tip P = DA(X)[u] and asked whether the actual cover of Tr rho_D^n has it. The frontier names
the algebra replica as "the candidate". The integrated text answers that part already:
- The Renyi-trace paragraph (appH L3301-3327) states that the coefficient -N_tot/12 of the algebra replica "and
  the condition N_s+4n_D=14, are not those of Tr rho_D^n of this state".
- It also states that the algebra replica "solves [the equations of motion] nowhere for n != 1".
- The cover of Tr rho_D^n of the constant-Theta state is the fixed-state replica (Bisognano-Wichmann rotation).
- Its matrix realisation is the coordinate matrix w, with offsets c_r = c + r/n and w w^+ = 2 theta (J + c).
- "For the scalar, ghost, a^3 and a^4 components the n columns give ln Z_w - n^2 ln Z_1 = n(ln Z_n - n ln Z_1),
  so w realises (Tr rho_D^n)^n."
- For a^1 +- i a^2, w is not a realisation, because of a bound state.

I therefore analyse w as **the** recorded cover (Decision D1) and treat the algebra replica only where the same
lemma covers it (the tree-level classification).

**Notation.** Take c = 1. X_c is the weighted shift with X_c X_c^+ = 2 theta (N + c): X_c|p+1> = mu_p(c)|p>,
with mu_p(c)^2 = 2 theta (p + c). X = X_1 is the Heisenberg configuration at n = 1. Up to tip data and
labelling, w = (+)_{r=0}^{n-1} X_{1+r/n} on C^n (x) F. The fluctuation is phi = sum_{rs} E_rs (x) phi_rs. The
operators are those of the item-252/253 paragraphs: A(Y) = 1/2 (ad_Y ad_{Y^+} + ad_{Y^+} ad_Y), the commutator
operator carried by the scalar, ghost, a^3 and a^4 components.

### 1. Exact identification of the tip as a displacement of the cover (E1)

A(Y) is a quadratic form in Y. Write B(Y,Z) = 1/4 (ad_Y ad_{Z^+} + ad_Z ad_{Y^+} + ad_{Y^+} ad_Z +
ad_{Z^+} ad_Y). Then A(Y) = B(Y,Y), DA(Y)[Z] = 2B(Y,Z) and D^2A[Z,Z] = 2B(Z,Z), and

    A(Y+Z) = A(Y) + DA(Y)[Z] + 1/2 D^2A[Z,Z]    (exact).

Put Y = I_n (x) X and Z = Delta_n = (+)_r (X_{1+r/n} - X). This gives the display of the payload.

- **Block structure.** A(w) preserves each block (r,s), because w is block-diagonal and ad_w acts on E_rs (x)
  phi_rs as X_r phi_rs - phi_rs X_s.
- **Normalisation.** A(I_n (x) X) = I_{n^2} (x) A(X), so the n^2 copies of item 252's normalisation are exact
  at equal offsets.
- **Partial trace over the sheets.** On M_n, Tr(L_{E_rr}) = n and Tr(L_{E_rr} R_{E_ss}) = 1. Hence

      Tr_sh DA(I(x)X)[Delta_n] = n sum_r DA(X)[Delta_r],
      Tr_sh 1/2 D^2A[Delta,Delta] = n sum_r 1/2 (L+R)_{Delta_r Delta_r^+ + Delta_r^+ Delta_r}
                                    - (L_S R_{S^+} + L_{S^+} R_S),   S = sum_r Delta_r.

  The first line has the transported form DA(X)[.] sheet by sheet. The second line does not depend on X.
- **Strength.** Delta_r = X_{1+r/n} - X has offset r/n. It is O(1), not O(n-1).

Checks: verify254 A1-A5, at n = 2, 3 with dense superoperators and truncation 7. The cross-term sign control
fires.

**Bernoulli lemma (A6-A7, sympy).** This is used in section 3 to locate the O(n-1) content. With
S_j(n) = sum_{r=0}^{n-1} r^j:
- d/dn [n^{-i-j} S_i S_j]_{n=1} = 0 for i, j >= 1;
- d/dn [n^{1-j} S_j]_{n=1} = B_j(1), that is 1/2, 1/6, 0, -1/30.

So, for any offset dependence that is polynomial in (c_r, c_s), only the single-twist blocks (r = 0 or s = 0)
contribute at first order in n - 1. The column sum of the integrated text gives sum_k -(k/2n)(1-k/n) =
(1/n - n)/12 (A8). Its n-derivative at n = 1, which is -1/6, splits into a part linear in the twist (-1/4) and a
part quadratic in it (+1/12) (A9). So even the integrated per-sector value needs the quadratic part.

### 2. Tree level (E2): u is a tip-localised source, and the only tip-free zero mode is the dilation

The Yang-Mills term in the (x^1, x^2) factor is S = (1/8g^2) Tr([X,X^+]^2). Its equation of motion is
proportional to [X,[X,X^+]]. Since Sum_b [x^b,[x^b,X]] = -1/2 [X,[X,X^+]], the complex form encodes both real
equations. The (x^3, x^4) factor commutes and does not enter.

- **Offset family.** [X_c, X_c^+] = diag(mu_p^2 - mu_{p-1}^2) = 2 theta (I + (c-1)|0><0|). Using
  [X, |0><0|] = -mu_0 |0><1|, this gives [X_c,[X_c,X_c^+]] = -2 theta (c-1) mu_0(c) |0><1|. The configuration is
  on shell iff c = 1, and the violation sits at the tip only. This is the content behind the integrated phrase
  "violates the equations of motion at most on the first n states".
- **Generator.**
  - From u|p+1> = d_c mu_p |p> = (mu_p / (2(p+1)))|p> we get u = 1/2 (N+1)^{-1} X.
  - Since X X^+ = 2 theta (N+1), u X^+ = theta I exactly.
  - X^+ u = theta (I - |0><0|), so [u, X^+] = theta |0><0|. This is the matrix Aharonov-Bohm potential
    u = theta (X^+)^{-1} on the range, with unit flux density at the tip.
  - Linearising at c = 1: H_S u = [u,[X,X^+]] + [X,[u,X^+] + [X,u^+]] = 0 + [X, 2 theta |0><0|]
    = -2 theta mu_0 |0><1|, with mu_0 = sqrt(2 theta). This is nonzero.
- **Rotation-covariant class.** Take delta X = sum_p eps_p |p><p+1| (charge -1 under N).
  - delta(X X^+)_pp = 2 mu_p Re eps_p and delta(X^+ X)_pp = 2 mu_{p-1} Re eps_{p-1}.
  - Since [X,X^+] = 2 theta I, the first term of the linearisation vanishes, and
    H_S delta X = [X, diag d] = sum_p mu_p (d_{p+1} - d_p) |p><p+1|, with
    d_p = 2 mu_p Re eps_p - 2 mu_{p-1} Re eps_{p-1}.
  - It is zero iff d_p is constant. Then mu_p Re eps_p = (p+1) d/2, so Re eps_p ∝ mu_p: **the dilation**.
  - Imaginary eps_p give the diagonal gauge directions i[Phi, X], with phi_p - phi_{p+1} = eta_p (B8).
  - Exact nullity: 1 at K0 = 8 sites with symbolic theta (B6). B6 also checks that the offset generator u lies
    outside this null space.
- **The dilation carries no tip.** It multiplies [X,X^+] by a constant and maps the Heisenberg family to itself
  (theta -> (1+s)^2 theta).
- **Algebra replica.** Its generator d_n lambda_m^2 |_{n=1}, for lambda_m^2 = ((n+1)(m+1))^{2/(n+1)}, has
  nonconstant d_p at every site. The second differences are -1.3863, -0.5232, ... (B7), so it is not a zero
  mode either.

**Consequence.** The item-253 premise "u is a non-symmetry tree zero mode" cannot be met by any rotation-covariant
displacement that carries a tip about the Heisenberg configuration. Such a displacement must change [X,X^+]
nonuniformly, and that is exactly the condition for a nonzero tree image. Within the class this is exact.

### 2b. One-loop stationarity of the Heisenberg configuration (exact, N = infinity)

Let F(Y) = Tr f(A(Y)) be any spectral function of the commutator-coupled operator, for example the heat trace.
Three exact invariances hold:
- F(Y + alpha I) = F(Y), because ad_{Y+alpha} = ad_Y;
- F(U Y U^+) = F(Y), because A(UYU^+) is conjugate to A(Y) by the unitary phi -> U phi U^+ on Hilbert-Schmidt
  operators;
- F(e^{i beta} Y) = F(Y).

**Displacement operators.** With D_alpha the Fock displacement operators, D_alpha X D_alpha^+ = X + alpha
(up to normalisation). Hence F(X + s v) = F(X + s D_alpha v D_alpha^+). Write the first variation as
DF(X)[v] = 2 Re Tr(J v) for finitely supported v. It is then invariant under conjugation by every D_alpha, so
J commutes with all of them, and J = lambda I by irreducibility.

**Rotation.** e^{i beta N} X e^{-i beta N} = e^{-i beta} X, and the phase invariance gives
F(X + s v) = F(X + s e^{i beta} e^{i beta N} v e^{-i beta N}). So Re(lambda Tr v) = Re(e^{i beta} lambda Tr v)
for all beta and all v, which forces lambda = 0.

**Consequence.** The Heisenberg configuration is stationary for every such F along every displacement of finite
support: it lies on the one-loop shell with zero source in the interior. For any finitely supported u, the item-253
tip DA(X)[u] gives Tr(e^{-tA(X)} DA(X)[u]) = 0 at every t, so S_D = 0.

**Checks.**
- C6, on chains with a rotation-covariant finitely supported v: about 7e-16 at t = 5, 20, 80.
- C7, dense at K = 36 with a generic non-rotation-covariant v supported at the origin: 7.82e-06 at t = 1 and
  1.78e-09 at t = 2. The same v placed at the truncation edge gives |response| > 0.1 (control).

**Why the offset generator differs.** u = theta (X^+)^{-1} on the range is not of finite support: it decays like
p^{-1/2}, as an Aharonov-Bohm potential ~ 1/zbar. Its response is a tip-local flux term, coming from
[u, X^+] = theta |0><0|. That term decays as 1/t (C1) and leaves no constant.

**Lead for the joint-non-vacuity edge (frontier rank 11; not in the payload).**
- By the same symmetry every Heisenberg configuration X_theta has zero one-loop source in this sense.
- The dilation delta X = X therefore has delta J = 0 and is a tree zero mode, without an added tree mass.
- The caveat is that this direction is not of finite support, so the Hessian pairings of item 253 need a
  boundary-term analysis, which is not done here.

### 3. Heat traces (E3): the transported part carries no area term; the continued partial trace diverges

**Setting.** Units are 2 theta = 1. Take the single-twist block with left offset 1 and right offset 1+a. Its
fluctuation |p><q| has l = q - p, and the l-chain has:
- diagonal 1/2 (mu_p^2 + mu_{p-1}^2 + nu_q^2 + nu_{q-1}^2);
- off-diagonal -mu_p nu_q, with nu^2 = q + 1 + a.

This is the chain of the integrated paragraph. At l = 0 it is the Laguerre chain of index a, minus theta a at the
tip. I computed three quantities:
- (i) the exact difference D(t,a) = Tr e^{-tK(1,1+a)} - Tr e^{-tK(1,1)};
- (ii) the first-order Duhamel term D1(t,a) = -t Tr(e^{-tK_0}(K(1,1+a) - K_0)), which is the heat-trace
  counterpart of the item-252 formula S_D = -Tr(G_1 P) restricted to the single-twist block;
- (iii) the response to the transported part, -t Tr(e^{-tK_0} DA(X)[X_{1+a} - X]), taken both-sided as the
  partial trace dictates.

**Findings (verify254_output.txt):**

| quantity | a | values | trend |
|---|---|---|---|
| (iii) transported, t = 5, 20, 80, 320 | 0.25 | -0.0518 -0.0133 -0.0035 -0.0010 | ~1/t, -> 0 |
| | 0.50 | -0.1035 -0.0266 -0.0071 -0.0020 | |
| | 0.75 | -0.1553 -0.0399 -0.0106 -0.0030 | |
| (ii) D1, K = 400, 800, 1600, t = 5 | 0.25 | -0.1245 -0.1354 -0.1462 | slope/ln K -0.01570 (pred. -0.01562) |
| | 0.50 | -0.4356 -0.4799 -0.5240 | slope/ln K -0.06361 (pred. -0.06250) |
| (i) exact D, K = 400, 800, 1600, t = 5 | 0.25 | -0.0352 -0.0347 -0.0344 | converges |
| | 0.50 | -0.0854 -0.0841 -0.0833 | converges |
| d^2 D/da^2 at a = 0, t = 5, 20, 80 | - | -0.297 -0.701 -1.292 | grows in magnitude |

At t = 20 the D1 slopes are -0.01630 and -0.06558. They are approaching the prediction: 4.3 and 4.9 per cent
off, decreasing with K. The one-sided linear response is exactly half the both-sided one, by the transpose
symmetry K(0,a)^T ~ K(a,0) (C1). The X-independent one-sided quadratic part carries the whole growth (C3).

**Continuum explanation (analytic, Poisson limit).**
- In Weyl symbols, ad_X ~ 2 theta d_{zbar}. The right offset adds -phi Delta_a with Delta_a ≈ a theta / zbar.
- The block operator is therefore theta^2 (-(nabla - iA)^2), with an Aharonov-Bohm potential of flux a and
  |A| = a/r.
- The **paramagnetic** first-order term 2iA.nabla + i div A has zero diagonal trace against the rotation-invariant
  kernel. Equivalently, the l -> -l cancellation.
- The **diamagnetic** term theta^2 a^2 / r^2 gives -t theta^2 a^2 Int d^2x (4 pi theta^2 t)^{-1} r^{-2}
  = -(a^2/2) Int dr/r = -(a^2/2) ln(R/r_0). With R^2 ≈ 2 theta K this is **-(a^2/4) ln K**, matching the
  measured slopes to 0.5 per cent (a = 1/4) and 1.8 per cent (a = 1/2) at t = 5.
- The exact result is finite: the regular-branch constant -a(1-a)/2. So the second-order paramagnetic term
  cancels the log, the standard Born-series cancellation of the Aharonov-Bohm problem. The K-convergence of D
  shows this at the matrix level.
- **Why the transported part has no constant, exactly.** ad_Y(I) = 0 for every Y, so A(Y) I = 0 and
  DA(X)[v] I = 0 for every v. A both-sided displacement perturbs only the kinetic (derivative) structure. In the
  Poisson limit its first-order heat-trace response is -t Int (symbol vanishing at k = 0) e^{-t theta^2 k^2},
  which is O(1/t).
- The bifundamental block K(X, X_a) does not annihilate the identity: phi = I maps to X - X_a ≠ 0. That is the
  potential term. Hence the entropy-carrying structure is the **one-sided / relative** twist, which the
  transported (adjoint) part cannot see.

**Consequence for S_D.**
- **Integrated values.** The Renyi paragraph gives c_A = N_tot/6 for Tr rho_D^n of this state, which is 1/6 per
  realised component, from (1/12)(1/n - n). It also gives the per-twisted-sector constant -a(1-a)/2.
- **Transported tip.** P = DA(X)[u-bar] for any combination u-bar of the sheet displacements gives an
  area-term coefficient 0. By linearity, every a in (0,1) has a vanishing constant (C1).
- **Continued partial trace (item 252).** It gives an area term containing a nonzero multiple of ln K.
  - The coefficient of ln K is exactly polynomial (quadratic) in the offsets, so its continuation is
    unambiguous: by A6-A7 the O(n-1) coefficient is -2 * (1/4) * B_2 * ln K / ... ∝ (1/6) ln K, which is
    nonzero.
  - It is therefore not finite as K -> infinity.
- **Exact cover.** Finite, with 1/6 per component.
- So the item-252 formula S_D = -Tr(G_1 P) **fails** for this cover. Its premise "regular at n=1 term by term
  in 1/n-n" is violated: the second-order term in the tip contributes at O(n-1) and is needed for finiteness.
  The item-253 identity S_D = -2 D Gamma_1[u] is not the entropy of this cover for any u built from its tip.

**Limits of the numerics.**
- My full-block runs at t = 320-1280 approach -a(1-a)/2 only slowly, through t^{-a} tails, and at t = 1280,
  K = 3000 they are edge-contaminated. I therefore do **not** quote a matrix-level confirmation of -a(1-a)/2.
  That value is the integrated text's (appH L3301-3327, "Within these checks each twisted sector has the
  regular-branch constant") together with the continuum Aharonov-Bohm result.
- The non-commutation of "t -> infinity" with "Taylor-expand in a" is shown by the growth of d^2D/da^2. It
  is not proved as an asymptotic law; the payload says only "grows in magnitude".

### 4. Fork analysis (author directive 2026-10-15/2026-11-20)

**Hypotheses of the obstruction (section 3):**
- H1: the constant-Theta state, with w as the cover;
- H2: the Gaussian order, for the components carrying A(X);
- H3: heat-trace constants at proper times large compared with the tip cell, followed by the commutative-cone
  continuation (the integrated procedure);
- H4: expansion about the untwisted n^2-copy point to first order in the tip, which is the item-252/253
  framework.

**Hypotheses of the tree-level no-go (section 2):**
- H5: rotation-covariant real or imaginary displacements;
- H6: the Yang-Mills term, without a cubic term (as in the Renyi paragraph's "classical equation without
  sources");
- H7: the Heisenberg configuration at N = infinity.

**Explored within this package:**
- **Relax H4 by working in the cover's own configuration space at finite twist.** Positive.
  - The exact identity in E1 holds at integer n.
  - With Delta_n held fixed and delta X lifted diagonally, the fundamental theorem of calculus gives
    d_eps(ln Z_w - n^2 ln Z_1) = -Int_0^1 ds D^2 Gamma^cov(I(x)X + s Delta_n)[I(x)delta X, Delta_n], exactly.
  - So the item-253 Hessian structure survives in the cover's configuration space, but at the **twisted
    intermediate backgrounds**, not at X.
  - Recorded here, not in the payload. It is trivial given E1 and does not by itself give stationarity.
- **Relax H5/H6 by changing the vacuum or sector.**
  - The algebra replica is covered: its generator is not a zero mode (B7). It is also not Tr rho_D^n
    (integrated).
  - Non-rotation-covariant displacements: by the nonconstant-Theta paragraph (L3328-3356), at first order a
    nonradial deformation enters only through its radial average. The tip-relevant part is therefore
    rotation-covariant, and H5 is not a real restriction for the first-order response.
- **Identify the carrier.** The entropy lives in the relative (bifundamental) twist. The one-sided potential term
  is absent from every adjoint displacement (A(Y) I = 0). This is new, derivation-grade information about where
  the missing ingredient sits.

**Ranked open avenues** (positive-aimed first):
1. **B.stationarity-relative-twist-response (new, top, ungated).** Derive delta S_D of the actual cover from the
   responses of its off-diagonal, single-twist blocks, under the pull-back transport rule of the
   nonconstant-Theta paragraph. For radial deformations Phi, that rule is w w^+ = Phi(J).
   - Expected output: an exact formula delta S_D = (column/Bernoulli functional over the twist a in [0,1]) of
     the bifundamental one-loop currents j_a(X) paired with delta X.
   - Then test whether it vanishes on the fixed-volume (delta rho = 0) directions.
   - This consumes E1 and the carrier identification (section 3). It is where the entropy actually is.
2. **B.stationarity-cover-tree-tip-source (LM/Dong template, scout S2).**
   - The twisted cover's tree violation is exactly tip-localised (E2: [X_c,[X_c,X_c^+]] ∝ (c-1)|0><1|), like a
     cosmic-brane source.
   - A cover in which the tip source is part of the dynamics (Theta adjusting with n) is recorded as not derived
     (L3326-3327). The exact tip-localisation is the input such a construction would consume.
   - Medium-low feasibility.
3. **S5 edge-mode reading.** The off-diagonal blocks between sheets are the matrix analogue of the duplicated
   off-diagonal elements of Frenkel-Hartnoll (scout S5; lead only, not verified by me beyond the scout's
   abstract-level check). It could fix the algebra assignment of the bifundamental sector. Constraint-type.
4. *Record only (bottom).* Extending the tree-level no-go beyond rotation-covariant displacements, or to the
   cubic term. Its only plausible outcome is the same no-go in a further class, so it is not proposed as a next
   package.

**Upstream gating.** None for the stationarity half (ch17 L671-676; appH L2915). Avenue 1 transfers directly to
the B missing step.

### 5. Literature

**No new citation is added.** The Aharonov-Bohm Born-series cancellation is invoked only as a remark in this
proposal, not in the payload. The payload's statements rest on the integrated text and the scripts.

**Scout leads were used as templates only:**
- S2: Lewkowycz-Maldacena arXiv:1304.4926; Dong arXiv:1601.06788.
- S5: Mazenc-Ranard; Frenkel-Hartnoll arXiv:2111.05967.

**Not independently verified by me in this package:**
- the S2 and S5 abstracts beyond the scout's record;
- the continuum Aharonov-Bohm heat-trace constant -a(1-a)/2. It is a standard result and is also the integrated
  appH value; I re-derived its zeta-regularised sum (sum_l -(|l+a|-|l|)/2 = -a(1-a)/2 via Hurwitz zeta) but
  did not fetch a source.

## Claim classification

| # | claim | class |
|---|---|---|
| 1 | A(w) = I(x)A(X) + DA[Delta] + 1/2 D^2A[Delta,Delta]; block structure; exact n^2-copy normalisation; partial-trace formula | established identity (exact, any truncation) |
| 2 | displacement strength r/n, not O(n-1) | established (definition of w, integrated) |
| 3 | u = 1/2(N+1)^{-1}X, uX^+ = theta I, [u,X^+] = theta abs0><0abs, EOM(X_c) = -2theta(c-1)mu_0 abs0><1abs, H_S u = -2theta sqrt(2theta) abs0><1abs | established derivation (N = infinity, YM term) |
| 4 | real rotation-covariant tree zero modes = dilation; imaginary = diagonal gauge; algebra-replica generator not a zero mode | established derivation (exact; sympy nullity check) |
| 5 | Bernoulli/Faulhaber lemma; column-sum split -1/4 + 1/12 | established identity |
| 5b | Heisenberg configuration stationary for every spectral function along finitely supported displacements (one-loop source 0); hence S_D = 0 for every finitely supported transported tip | established derivation (N = infinity, symmetry + irreducibility), numerically confirmed (C6, C7) |
| 6 | transported-part heat-trace response -> 0 (no area term) | numerical (matrix level, a = 1/4, 1/2, 3/4, t <= 320) + analytic reason (A(Y)I = 0, Poisson-limit O(1/t)); conditional on H3 |
| 7 | first-order-in-T response grows -(a^2/4) ln K | numerical + continuum derivation (diamagnetic log) |
| 8 | exact single-twist difference converges in K; d^2D/da^2 grows with t | numerical |
| 9 | S_D(cover) != -Tr(G_1 P) for the transported part or the continued partial trace; item-252 regularity premise fails for w | conditional result (H1-H4; uses integrated c_A = N_tot/6) |
| 10 | the area term is carried by the relative twist (bifundamental blocks), beyond first order | conditional result / identification |
| 11 | Problem B stationarity | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. One insertion and no deletions. No other file changes. No bib
change.

**Anchor:** insert immediately before the unique line
`\paragraph{The interface-deformed cone operator (model classification; not closure).}`, which is at PRE L2519.
It is directly preceded by the item-253 paragraph (PRE L2448-2518); the generator asserts both the uniqueness
and the adjacency. All existing text is kept.

**Labels:**
- `\ref{ass:EE}` is the only reference. It is defined at ch06 L71 (label_index).
- No `\label` and no `\cite` are added.

**Paragraph references by name** (the appH house style), each verified to exist:
- "the paragraph on the R\'enyi trace of the constant-\(\Theta\) state" (L3301);
- "the replica built from the matrix algebra" (L3259);
- "the paragraph on the normalisation of the conical-contact class" (L2372);
- "the preceding paragraph" (item 253, L2448).

**Stale passages:** none. The item-253 scope sentence, "They do not show that the cover of Tr rho_D^n has a tip
of this form, do not identify u for that cover or show that it is a zero mode", remains true. The new paragraph
answers it for the recorded cover, negatively and in its class, without contradicting it.

Payload (LF source `payload_src_r1.tex`; CRLF payload `payload_r1_crlf.tex`, sha1
85cdb1e309260bf5d6a1081df4b9d73b8d0b2dd5, 6,860 B, 77 CRLF):

```latex
\paragraph{The cover of \(\operatorname{Tr}\rho_D^n\) of the constant-\(\Theta\) state as a displacement of the background (identification and bounded obstruction; not closure).}
The preceding paragraph assumes a tip carried by a displacement \(u\) of the background. The cover of
\(\operatorname{Tr}\rho_D^n\) with a matrix realisation in this appendix is the coordinate matrix \(w\) of the
paragraph on the R\'enyi trace of the constant-\(\Theta\) state, for the scalar, ghost, \(a^3\) and \(a^4\)
components; the coefficient of the replica built from the matrix algebra is recorded there as not that of
\(\operatorname{Tr}\rho_D^n\) of this state. Write \(X_c\) for the weighted shift with
\(X_cX_c^\dagger=2\theta(N+c)\), so that \(X=X_1\) is the configuration at \(n=1\) and, up to tip data,
\(w=\bigoplus_{r=0}^{n-1}X_{1+r/n}\) on \(n\) copies of the Fock space. Since the operators of the paragraph on
the normalisation of the conical-contact class are polynomials of degree two in the background,
\[
  A(w)=\mathbb I_{n^2}\otimes A(X)+DA(\mathbb I_n\otimes X)[\Delta_n]
  +\tfrac12\,D^2A[\Delta_n,\Delta_n],\qquad
  \Delta_n=\bigoplus_{r=0}^{n-1}\bigl(X_{1+r/n}-X\bigr),
\]
exactly, where \(A(w)\) preserves each block \((r,s)\) of the fluctuation and
\(A(\mathbb I_n\otimes X)=\mathbb I_{n^2}\otimes A(X)\) gives the \(n^2\) copies of the normalisation. The tip of
this cover is therefore carried by a displacement of the background of the cover itself, of strength \(r/n\) on
the sheet \(r\), which is not small at any integer \(n\ge2\). Its partial trace over the sheets is
\(n\sum_rDA(X)[X_{1+r/n}-X]\), of the transported form sheet by sheet, plus a term quadratic in the
displacements that does not depend on \(X\).

\emph{Tree level.} The generator of the offsets, \(u=\partial_cX_c|_{c=1}=\tfrac12(N+1)^{-1}X\), satisfies
\(uX^\dagger=\theta\,\mathbb I\) and \([u,X^\dagger]=\theta\,|0\rangle\langle0|\), a flux at the tip, and
\[
  [X_c,[X_c,X_c^\dagger]]=-2\theta(c-1)\sqrt{2\theta c}\;|0\rangle\langle1| .
\]
The linearised equation of motion of the Yang--Mills term along \(u\) is therefore
\(-2\theta\sqrt{2\theta}\,|0\rangle\langle1|\neq0\): \(u\) is not a zero mode of the tree-level Hessian, its
image is supported at the tip, and \(u\) is in particular not generated by translations, gauge transformations
or rotations, which are zero modes at \(X\). More generally, for a displacement
\(\delta X=\sum_p\epsilon_p|p\rangle\langle p+1|\) that commutes with the rotation up to its charge, write
\(\mu_p^2=2\theta(p+1)\) and \(d_p=2\mu_p\operatorname{Re}\epsilon_p-2\mu_{p-1}\operatorname{Re}\epsilon_{p-1}\)
\((\mu_{-1}=0)\); the linearised equation is
\[
  \sum_{p\ge0}\mu_p\,(d_{p+1}-d_p)\,|p\rangle\langle p+1| .
\]
The real zero modes of this class are thus the multiples of the dilation, which changes \([X,X^\dagger]\)
uniformly and carries no tip, and the imaginary ones are gauge directions. The offsets of \(w\) and the
generator of the replica built from the matrix algebra change \([X,X^\dagger]\) nonuniformly and are not zero
modes. A tip carried by a tree-level zero mode, the mechanism of the preceding paragraph, is therefore not
available for any displacement of this class that carries a tip about \(X\).

\emph{Heat traces.} Every function \(\operatorname{Tr}f(A(Y))\) of the spectrum is unchanged under
\(Y\mapsto Y+\alpha\mathbb I\), \(\alpha\in\mathbb C\), under \(Y\mapsto UYU^\dagger\) with \(U\) unitary and
under \(Y\mapsto e^{\mathrm i\beta}Y\). The displacement operators of the Fock space translate \(X\) and act
irreducibly, and the rotation multiplies \(X\) by a phase, so the first variation of such a function at \(X\)
vanishes along every displacement of finite support. For such \(u\) the tip \(DA(X)[u]\) of the preceding
paragraph gives \(\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[u]\bigr)=0\) for every \(t\). Take \(2\theta=1\) and a
block with left offset \(1\) and right offset \(1+a\), which carries the twist \(a\); its offset displacement is
not of finite support. The first-order response of its heat trace to the part linear in the displacement,
\(-t\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[X_{1+a}-X]\bigr)\), falls off roughly as \(1/t\) and, for
\(a=\tfrac14,\tfrac12,\tfrac34\), is below \(0.004\) in absolute value at \(t=320\): the transported part of the
tip contributes no constant at proper times large compared with the tip cell. The first-order response to the
whole change of the block operator, the heat-trace counterpart of \(-\operatorname{Tr}(G_1P)\), grows as
\(-\tfrac{a^2}4\ln K\) with the number \(K\) of Fock states kept, the logarithmic divergence at large distance of
the term \(\theta^2a^2/r^2\) of the Poisson limit; at \(t=5\) the slopes are \(-0.0157\) and \(-0.0636\) for
\(a=\tfrac14,\tfrac12\), against \(-0.0156\) and \(-0.0625\). The exact difference converges as \(K\) grows, so
the terms of second and higher order in the change of the block operator cancel that growth. Its constant is the
regular-branch value \(-a(1-a)/2\) recorded in the paragraph on the R\'enyi trace, whose part \(-|a|/2\) is not
analytic at \(a=0\), and its second derivative in \(a\) at \(a=0\) grows in magnitude with \(t\) (\(-0.297\),
\(-0.701\), \(-1.292\) at \(t=5,20,80\)). These values were obtained on the chains of the paragraph on the replica
built from the matrix algebra, with \(\lvert\ell\rvert\le200\) and \(K\le1600\).

Every component realised by \(w\) contributes \(\tfrac16\neq0\) to the coefficient \(c_A=N_{\mathrm{tot}}/6\) of
the paragraph on the R\'enyi trace. The entropy of this cover is therefore given neither by
\(-\operatorname{Tr}(G_1P)\) with \(P\) the transported part of its tip, which carries no area term, nor by
\(-\operatorname{Tr}(G_1P)\) with \(P\) the continued partial trace, whose area term is not finite as
\(K\to\infty\). The condition of the paragraph on the normalisation that the continuation be regular term by term
in \(\tfrac1n-n\) fails for this cover, and the identities of the preceding paragraph do not apply to its entropy
through its tip. The area term is carried by the twist between sheets, beyond first order in the displacement of
the background. These statements are for the constant-\(\Theta\) state, the cover \(w\) and the components it
realises, the Gaussian order, the Yang--Mills term for the tree-level statements, rotation-covariant displacements
about \(X\), heat traces at proper times large compared with the tip cell and the continuation used for the
commutative cone. They do not treat backgrounds with nonconstant \(\Theta\), the components
\(a^1\pm\mathrm ia^2\), covers in which \(\Theta\) adjusts with \(n\), the ghost weighting, the fixed-volume class or
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All scripts are in `proposals/254-b-tip-form-algebra-replica/` and are run from the repository root.

**Files:**
- `verify254.py` (sha1 1fe292af9b6e98db4ff6ed85b84dbf7f501c8f8e) -> `verify254_output.txt`
  (sha1 e63a21c9583a9cd10a4fe0f6a8b1eb0807d3fa98). About 160 s.
  - Part A: exact algebra, n = 2, 3; Bernoulli lemma; column split.
  - Part B: tree Hessian. theta = 0.37 numerically, symbolic theta for the classification. Controls: c != 1,
    generic displacement, anti-Hermitian commutator, u outside the null space.
  - Part C: l-chain heat traces, with a = 0.25, 0.5, 0.75 and K = 400-1600; C6-C7 check the one-loop
    stationarity of X under displacements of finite support (chains, and dense K = 36 with an edge control).
- `gen_payload_254.py` (kit-based) -> `gen_output_r1.txt`, `payload_r1_crlf.tex`, `appH-spliced-r1.tex`.
- `check_quoted_254.py` -> `check_quoted_254_output.txt`: matches every decimal in the payload to the actual
  output, pins the integer parameters, and has 4 controls.
- `cert_254_r1_output.txt`: the kit compile certificate.
- `JOURNAL.md`: checkpoints.

**Reproduction pack:**
```
python proposals/254-b-tip-form-algebra-replica/verify254.py
  -> "SUMMARY: 49 PASS, 0 FAIL, 10 controls fired" / "ALL 254 CHECKS PASSED", rc 0
     invariants: A1 max|diff| ~1e-15 (n=2,3); A6 zero for i,j>=1; A7 [1/2, 1/6, 0, -1/30];
     A8 -(n-1)(n+1)/(12n); A9 (-1/4, 1/12); B4 H_S u[0,1] = -0.636572 (= -2*0.37*sqrt(0.74));
     B6 nullity=1; C1 t=320: -0.0010/-0.0020/-0.0030; C2 slopes -0.01570/-0.06361 vs -0.01562/-0.06250;
     C4 exact D -0.0344 / -0.0833 at K=1600, t=5; C5 -0.297 -0.701 -1.292;
     C6 |response| ~7e-16 (t=5,20,80); C7 7.82e-06 (t=1), 1.78e-09 (t=2), edge controls FIRED
python proposals/254-b-tip-form-algebra-replica/gen_payload_254.py
  -> "payload guards: CLEAN", 22 kit CTRL-FIRED + 9 extra CTRL FIRED (backslash survival x2, label words,
     single PROGRAMME, no-label/cite, display balance (3), inline split, line length (117), scope-forbidden)
     PRE   sha1 7aaf68cbafba727cf8f28688b60cfb18a9e159e7  1415604 B
     INS   sha1 85cdb1e309260bf5d6a1081df4b9d73b8d0b2dd5  6860 B  CRLF=77
     POST  sha1 ac54feea789265920bf6e9b4b663c8174f3dfb75  1422464 B
     anchor PRE line 2519, POST line 2596; payload POST lines 2519-2595
python proposals/254-b-tip-form-algebra-replica/check_quoted_254.py
  -> "quotes checked: 8 bad: []", 4 CTRL FIRED, "QUOTE CHECK PASS"
python scripts/payload_kit.py cert <scratch-outside-repo> \
    chapters/appH-microscopic-proofs.tex=proposals/254-b-tip-form-algebra-replica/appH-spliced-r1.tex \
    --probe "as a displacement of the background" --probe "displacement operators of the Fock"
  -> rc=[0, 0, 0, 0]; undefined 0/0, multiply defined 0; Overfull total 0, > 2.0pt 0, max 0.000pt;
     595 pages; probes 1 / 1; diff --check rc=0, control FIRED; CERT PASS
```

**POST was recomputed independently in the generator**: pre[:i] + payload + pre[i:] == splice_before(...), and
len(POST) = len(PRE) + 6860.

**Parameter coverage and counterexample teeth:**
- Twist a in {0.25, 0.5, 0.75}, covering the interior of (0,1); a = ±0.01, ±0.02 around 0 for the derivatives.
- n in {2, 3}, the exact algebra.
- theta = 0.37 (not 1/2) and symbolic theta for the tree level; 2 theta = 1 for the chains. Heat traces depend
  only on t·theta, so a different theta is a rescaling of t.
- K in {400, 800, 1600}; t in {5, 20, 80, 320}.
- **Teeth:**
  - c = 1.3 and c = 0.6 are off shell, with the exact tip entry;
  - a generic finitely supported rotation-covariant displacement has H_S != 0;
  - the anti-Hermitian [Lam, X] is not a zero mode;
  - u lies outside the sympy null space;
  - the wrong cross-term sign fails A5;
  - the first-order-in-T change exceeds 5x the exact change per doubling of K.
- No positive-definiteness is forced. The chains are the actual operators (nonnegative by construction), and the
  tree statements are about the Hessian image, not about signs.

## Decisions Taken

- **D1: which cover.** The frontier calls the algebra replica "the candidate". The integrated Renyi-trace
  paragraph records that it is not the cover of Tr rho_D^n of the constant-Theta state, and that w is.
  - I analyse w as the actual cover (headline) and cover the algebra replica only through the tree-level
    classification (B7).
  - Rejected alternative: treat the algebra replica as the cover. Its entropy is recorded as not that of
    Tr rho_D^n, so any tip-form result there would not bear on the entropy.
- **D2: level of comparison.** I compare at the heat-trace-constant (Lambda_UV^2 / area) level with the
  integrated continuation (t -> infinity first, then the commutative-cone column sum).
  - This is the level at which the integrated c_A values live.
  - Rejected alternative: full ln det with a mass. It requires a non-polynomial continuation in the offsets
    (the Bernoulli series diverges for the square-root offsets), so it is ambiguous.
- **D3: do not quote a matrix-level confirmation of -a(1-a)/2.** My large-t full-block runs are slow
  (t^{-a} tails) and edge-contaminated at t = 1280. The payload attributes the value to the integrated paragraph.
- **D4: put the lifted finite-twist Hessian identity (section 4) in the proposal, not the payload.** Given E1
  it is a one-line consequence, and it is the seed of avenue 1. Smallest text wins.
- **D5: classification.** "identification and bounded obstruction; not closure". The positive content (E1, the
  carrier identification) and the negative content (tree-level no-go, failure of the regularity premise) share
  one derivation, so they form one package.

## Milestone assessment

- **Candidate trigger: MILESTONE 2 (new bounded no-go).**
  - The package shows that, for the only recorded matrix cover of Tr rho_D^n, the item-252 premise (continuation
    regular term by term in 1/n - n) fails, and that the item-253 mechanism (a tip carried by a non-symmetry
    tree zero mode) is unavailable for every rotation-covariant tip-carrying displacement about the Heisenberg
    configuration.
  - This rules out, within H1-H7, the route "apply the 253 identity to the entropy through the cover's tip". The
    manuscript currently keeps that route open: L2509-2518 says it is not shown.
  - It redirects the target to the relative-twist (bifundamental) response.
- **Not trigger 3.** No merged claim is wrong: items 252/253 are explicitly conditional on these premises, and
  their scope sentences say the tip form is not shown.
- **Not trigger 1.** No critical-path step is derived.
- **Suggested code: M2** (bounded no-go, redirecting). If the gatekeeper judges it a sharpened scope of
  conditional results, routine.

## Status-label recommendation

**Critical-path set.** The current set from ch17 L650-669 and L700-712, together with the appH ledger, is A, B,
C, D1, E, F, G-derived and N. H, I and J are optional.

**Affected labels:** none. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is
proposed.

## Author decision needed

None.

## Remaining open step

Problem B still requires delta S_D = 0 derived from the matrix dynamics for the allowed fixed-volume variations,
including the non-conformal tensor block, together with the area term and its relation to the emergent metric,
without ass:dictionary.

**After this package**, the next derivation-grade step for the stationarity half is avenue 1: the response of
the actual cover's entropy through its single-twist bifundamental blocks, under the pull-back transport rule,
and its evaluation on the delta-rho = 0 directions.

**Not supplied here:**
- nonconstant Theta;
- the a^1 ± i a^2 components;
- ghost weighting;
- the fixed-volume class in fluctuation space;
- a replica with Theta adjusting with n;
- ass:EE.

## Special instructions for the gatekeeper

**What must not be asserted.** The payload must not be read as showing that no cover of Tr rho_D^n can have a
transported tip. The class is the recorded cover w (constant Theta, components realised by w), at Gaussian
order, at the heat-trace-constant level, with the integrated continuation. The tree-level no-go is for
rotation-covariant displacements about the Heisenberg configuration and the Yang-Mills term.

**Please re-check:**
- (a) The partial-trace formula and the sign of the cross term (A5). The control fires on the wrong sign.
- (b) The tree formulas at off-default theta, and the nullity claim at a larger K0.
- (c) The -(a^2/4) ln K coefficient: the continuum derivation (R^2 ≈ 2 theta K), and an independent chain run
  at a third a (for example a = 0.75) and another t.
- (d) The one-loop stationarity lemma (section 2b): the displacement-operator and rotation argument, and a
  re-run of C7 with another random v and another t.
  - A bulk displacement such as the algebra-replica generator gives a large first-order response from the change
    of area (seen in exploration; not part of the verification pack and not quoted). It is not of finite
    support and changes [X,X^+] in the bulk.
  - So the payload's "no constant" claim is made only for the offset (tip) displacement of this cover and for
    displacements of finite support.
- (e) The use of integrated values: c_A = N_tot/6 and the regular-branch -a(1-a)/2, from L3301-3327.

**Wording to examine:**
- "falls off roughly as 1/t" (the observed ratios are 3.5-3.9 per factor 4 in t);
- "is not small at any integer n >= 2".

**Quoted numbers.** All eight are machine-checked against verify254_output.txt by check_quoted_254.py.
