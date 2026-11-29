ACCEPT WITH REQUIRED REVISIONS | none | none
VERDICT (provisional, math only): ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

# Gatekeeper journal: item 139 (B.ncone-trrho-replica), round 1, pass 1 of 3 (math)

## Source reading
- Method: digest plus targeted reads. No full scan, because none is due (last at 63, next at 68). The package changes no definition, assumption, scope or status passage.
- Pins checked live:
  - appH 90412cc2ab5863e3d59267b835f9e3d24930c237, 922920 B.
  - bib 144d0d9b36aa1737a0dd84af5510c4c3ce602294.
  - insert-r1.tex 1cb3ce9f1b3734e8a4d93e21f97b0429c911ffbe, 8296 B. It equals payload_src_r1.tex after CR stripping, apart from one extra final blank line.
- appH passages read in full:
  - Problem B ledger (L158-190);
  - L256-269 (replica cone coefficient);
  - L286 ("which geometry carries the cone");
  - L291 (c_A = N_tot/6);
  - L307-312 (fermion replica gluing, 4 - n_D, vector index unrotated);
  - L318 and L357;
  - L421 and L483 (time is x^1 in the (x^1,x^2) plane);
  - the 136 paragraph (L548-565) and the 137 paragraph (L567-588);
  - the anchor heading at L590, which occurs once.
- Other sources: ch17 L121-137; 137 review-r1 F5 and review-r2 (open avenue 1).

## Problem B status
Quoted verbatim from appH L158-161: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." This matches ch17 ("CRITICAL PATH; OPEN"). The package proposes no label change.

## Central chain re-derived (task 1)
1. Operators at constant Theta: [x^a,x^b] is central, so the connection coupling 2[[x^a,x^b],.] vanishes. The endomorphisms of the scalar operator O_s also vanish, because rho is constant. Every sector is therefore Box per component. Correct.
2. Weyl map.
   - Hilbert-Schmidt operators on F (x) F are the Hilbert-Schmidt operators on L^2(R^2). The Weyl-Wigner map sends them unitarily onto L^2(R^4), so "Hilbert-Schmidt to L^2(R^4)" is right.
   - [x^mu, f] = i Theta^{mu nu} d_nu f holds exactly, because x is linear. Hence sum_a [x^a,[x^a,f]] = -(Theta^12)^2(d1^2+d2^2) f - (Theta^34)^2(d3^2+d4^2) f. Sign and factor checked.
   - With X = sqrt(2 theta) a, X X^dag = 2 theta (N+1), so c = 1.
   - N = (x1^2+x2^2)/(2 theta) - 1/2 is quadratic, so its Moyal bracket equals the Poisson bracket and ad N is exactly the rotation. Correct.
3. Gaussian measure: it is the Euclidean free massless field for the anisotropic Laplacian, which becomes isotropic after a coordinate rescaling; rotations in the 12-plane are preserved. With reflection positivity, OS reconstruction gives the free Wightman field, and the BW theorem applies to it. The Lorentzian continuation puts time in the (x^1,x^2) plane (L483), consistent with the Gomis-Mehen remark.
4. Casini-Huerta: at integer n the trace factorises into twists k/n. The vector index is unrotated, as in L310. Correct.

Judgement on task 1: this is a valid conditional derivation within its class. Its content is the standard fact that, at quadratic order on a constant-Theta Moyal background, the fluctuation theory is the commutative free field (the star product drops out). The only NAMCG-specific input is the choice of subsystem, the Weyl-symbol wedge. The BW step is therefore L286's "replica of the same state" working assumption made precise for f = 1. It is not a new derivation of a critical-path step from the matrix theory.

## Selection lemma (task 2)
1. (i) [J,w] = -w means w lowers m by n. The phases can be removed recursively within each residue class, so w = X^n h(N) for the standard X: a direct sum of residue-class weighted shifts. Correct.
2. (ii) Far field: delta_m = mu_m^2 - mu_{m-n}^2 = 2 theta far out, which gives mu^2_{np+r} = 2 theta (p + c_r) up to finitely many weights. Correct.
3. (iii) Block action on |np+r><n(p+l)+s|, computed by me:
   - diagonal (1/2)(mu^2_{m-n} + mu^2_m + mu^2_{m'-n} + mu^2_{m'}) = 2 theta (2P + L - 1);
   - off-diagonal -2 theta sqrt(P(P+L)), with P = p + c_r and L = l + c_s - c_r.
   This is the n = 1 sector chain with l -> L, exactly. The ad J charge is (m - m')/n = -L; the sign is a convention (N1). For fixed s, L = l + (s-r)/n covers (1/n)Z exactly once. Correct.
4. (iv) The iff holds in both directions.
   - Necessity: the diagonal r = s gives n zero differences, so no off-diagonal difference may vanish and the c_r are distinct mod 1. All differences lie in (1/n)Z mod 1, so the c_r are n distinct points of c_0 + (1/n)Z mod 1, a full coset.
   - Sufficiency: (s-r)/n mod 1 hits each k/n exactly n times.
5. Excluded cases:
   - Equal offsets give L = l, which is n^2 copies of the untwisted n = 1 configuration. Correct.
   - X^n giving n' = 1/n is the accepted F5 record.
   - The 136 X X^dag = ((n+1)(N+c))^{2/(n+1)} is not affine in N for n != 1. Correct.
6. The criterion matches (Tr rho_D^n)^n, not Tr rho_D^n.
   - The CH product has each twist once per field. The realisation w has n columns, and the payload itself states ln Z_w - n^2 ln Z_1 = n(ln Z_n - n ln Z_1).
   - So w realises (Tr rho_D^n)^n, one copy per column. The Renyi function is multiplied by n; the entropy agrees only because W_1 = 0 (B8 checks this).
   - The payload's lemma sentence instead attributes the multiplicity n to Tr rho_D^n itself. See M1.

## Tip, Krein, column sum (task 3)
1. Rank-one identity: for c_r = 1, c_s = 1 + a, l = 0, the bottom-of-chain term w^dag w |s> = 0 replaces 2 theta a. The site-0 diagonal is therefore theta(2+a) instead of theta(2+2a), so the chain is 2 theta (J^Lag_a - (a/2) e0 e0^T). My numerics: maximum error 1.1e-13 (n=3, a=1/3, theta=0.7).
2. Bound states: m0(0) = Gamma(a)/Gamma(a+1) = 1/a (sympy: 5/2 at a=2/5). With v = -a/2, 1 + v m0 decreases on (-inf, 0) from 1 to 1/2. So there is no bound state and no resonance.
   - Independent chain check (K=20000) for v/a = -1/2, -1, -3/2, +1/2 at a = 0.25, 0.5, 0.75: v/a = -3/2 has a negative minimum eigenvalue (a=0.5: -0.05872); the others have a positive minimum.
3. Tail: xi ~ -a lambda^a / Gamma(a+1), so D(t) = int xi f' dlambda ~ a t^{-a}.
   - Chain check at a=0.5: D = 0.10724, 0.04727, 0.01572 at t=10, 100, 1000, identical for K=20000 and K=40000.
   - This matches the reproduction invariant and approaches a t^{-a} = 0.0158.
   - The proposal prose writes -int xi d(e^{-t lambda}), a sign slip in the proposal only (N2).
4. Sums: I re-derived the Hurwitz sum. Per twisted field the constant is B_2(a)/2, so the relative constant is -a(1-a)/2. Summing over k gives exactly (1-n^2)/(12n), with no (n-1)/(4n) term.
5. The other tip data rest on numerics with a factor-2 tail criterion; the payload's "therefore" overstates them (m1).
6. Consequences:
   - c_A = N_tot/6 is the L291/L421 fixed-state value.
   - c_A - c_T = 4 kappa_X + n_D = 4 - n_D matches L310.
   - The Dirac part needs BW for a free Dirac field. That holds at constant Theta, because the spin term vanishes, but it still inherits L308's conditions (extension, continuation). The scope sentence does not say so (m2).
7. Effect on integrated text: no integrated sentence becomes false, and no in-line correction is needed.
   - The 136/137 paragraphs ("They do not show that Tr rho_D^n ... is this replica") remain true.
   - L318 and L357 ("not derived here") remain true and consistent. L318's fixed-state value c_A = 2 is the one now supported in class.
8. Orbifold: sum_{k=1}^{N-1} csc^2(pi k/N) = (N^2-1)/3, so the orbifold value is (N^2-1)/(12N), which equals (1/12)(1/n - n) at n = 1/N. Correct, though it is in effect a commutative identity via the Weyl map.
   - The comparison with 136's R(n) does not hold. R(n) is stated only up to O((n-1)^2) and was sampled only for 0.8 <= n <= 1.5, yet B10 evaluates the truncated formula at n = 1/N. See M2.

## Bounded negatives (task 4)
1. Doublet:
   - At p = 0, delta_r = 2 theta c_r and delta_s = 2 theta c_s, so the coupling gives +-(delta_m - delta_{m'}) = -+ 2 theta a at the tip.
   - In units of 2 theta J^Lag, the total tip term is -a/2 -+ a, i.e. -3a/2 or +a/2. One sign has a bound state, confirmed by the numerics above.
   - This uses the L550 coupling normalisation, which I take as integrated. Correct.
2. Dynamical replica:
   - [w, D]|m+n> = (delta_{m+n} - delta_m) mu_m |m>, so the EOM holds iff delta is n-periodic. Since delta_r = mu_r^2, this gives mu^2_{np+r} = (p+1) mu_r^2, and the far field 2 theta then forces equal offsets.
   - The 4D EOM for a = 1, 2 reduces to (1/2)[w,[w^dag,w]] = 0, because the (x3,x4) factor commutes. Correct.
   - The selected w is off shell at m < n. When c + r_0/n = 1 one of those states is on shell, so "except on the first n states" is an upper bound (N3).
   - For the 136 X, delta_m is strictly monotone, so the EOM fails everywhere for n != 1. Correct.
   - The hypothesis "classical, sourceless equation" is omitted (m3).
3. Gomis-Mehen: I fetched arXiv hep-th/0005129.
   - The title, authors, Nucl. Phys. B591 (2000) 265-276 and DOI 10.1016/S0550-3213(00)00525-3 all match, so the bib fields are accurate.
   - The abstract supports "space-time NC field theories have no unitary S-matrix".
   - The inference "so the BW step is not available by the same argument" is adequately hedged. The result is perturbative and for scalar theories (N4, optional).

## Findings
- M1 (MAJOR), payload L4 (Selected coordinate matrix).
  - Problem: "Over the n^2 blocks the twisted spectrum of Tr rho_D^n carries each twist k/n with multiplicity n" is false as written. The CH spectrum of Tr rho_D^n has each twist once per field. Multiplicity n is what w needs to give one copy per column, i.e. (Tr rho_D^n)^n, as payload L14 itself shows.
  - Smallest fix: "For \(w\) to carry one copy of the twisted spectrum of \(\operatorname{Tr}\rho_D^n\) in each of its \(n\) columns, the \(n^2\) blocks must carry each twist \(k/n\) with multiplicity \(n\)".
  - Also, at L14 after the ln Z_w identity, add "so \(w\) realises \((\operatorname{Tr}\rho_D^n)^n\), with the same entropy". Fix the same wording in proposal item 2 and the classification table.
- M2 (MAJOR), payload L20.
  - Problem: "Continued to n=1/N, the function R(n) ... differs from it by (1-N)/4". The integrated R(n) includes +O((n-1)^2) and was tested only for 0.8 <= n <= 1.5, so its value at n = 1/N is not determined. Only the tip term (n-1)/(4n), derived in closed form in 136 (L555), continues.
  - Smallest fix: "The tip term \((n-1)/(4n)\) of the paragraph on the replica built from the matrix algebra is \((1-N)/4\) at \(n=1/N\) and is absent from this value". Relabel B10 accordingly.
- m1 (MINOR), payload L14.
  - Problem: "Each twisted sector therefore has the regular-branch constant" overstates the checks. It is exact only for c_r = 1, l = 0, and numerical (factor-2 tail test) elsewhere. "decay with the tails t^{-a} and t^{-(1-a)}" likewise overstates the test.
  - Fix: use "decay at rates consistent with" and "Within these checks each twisted sector has ...".
- m2 (MINOR), payload L22 (scope). The 4 - n_D statement rests on the Dirac conditions of the paragraph on fermion replica gluing. Add "and, for the Dirac fields, the conditions of the paragraph on fermion replica gluing".
- m3 (MINOR), payload L20. The no-go hypothesis class is stated only partly. Before "In this class no twisted replica is on shell", state "the classical equation \([w,[w,w^\dagger]]=0\) without sources" and "for one complex coordinate with the far field \(\theta\) in every class".
- N1 (NIT), L8. "L is the charge" should read "\(-L\) is the charge" or "\(|L|\) is the modulus of the charge".
- N2 (NIT, proposal only), L122. The Krein formula sign should read Tr(...) = int xi d(e^{-t lambda}).
- N3 (NIT), L20. "except on the first \(n\) states" should read "at most on the first \(n\) states".
- N4 (NIT, optional), L22. "have no unitary S-matrix" could read "have no perturbatively unitary S-matrix".
- Labels and process (task 5):
  - No status, priority or completion label is changed. The closing sentence "Problem~B remains open and PROGRAMME CONDITIONAL." is scoped and matches 136/137.
  - No process language and no new labels. ass:EE is referenced.
  - Long inline expressions (the Weyl-map Laplacian, the ln Z_w identity) have top-level binary or relation break points. The margin is left to the pass-2 certificate.
- Emergence: preserved. The Weyl map and wedge are built from the coordinate matrices, and the metric G is the effective one.

## BREAKTHROUGH judgement: routine, no flag
- The BW step is the known quadratic-order equivalence of Moyal and commutative free fields, plus a chosen subsystem (the Weyl-symbol wedge). It makes L286's working assumption precise at f = 1. It does not derive a critical-path missing step: neither delta S_D = 0, nor ass:EE, nor the map g^(0) -> g.
- The F5 lemma is elementary combinatorics, and its criterion is imported from the BW identification, so it is not an independent selection.
- The net effect is negative and constraining. In this class the 136/137 condition N_s + 4 n_D = 14 is not that of Tr rho_D^n, and the gap 4 - n_D stands.

This is a consequential redirect, because it tells chain 3 to look for -4 kappa_X against the fixed-state gap. It is not a breakthrough, and no label change follows.

## Scope (for the final review)
- Conditional (PROGRAMME-CONDITIONAL):
  - the fixed-state identification for constant Theta, Gaussian order, the Weyl-symbol wedge, integer n and the componentwise gauge sector;
  - the selection of w (up to the n-fold power, M1);
  - the consequences c_A = N_tot/6 and 4 - n_D.
- Bounded negatives:
  - the doublet in the realisation w;
  - no on-shell twisted replica for the classical sourceless EOM with a single complex coordinate.
- B stays OPEN.
- Ranked relaxations:
  1. non-constant f, via a perturbative modular Hamiltonian or Hislop-Longo;
  2. a relational or spectral-projector wedge, which removes the Weyl-symbol choice;
  3. a tip source or transverse coupling for the dynamical replica;
  4. a doublet gauge function.

## Items for pass 2 (repro and certificate)
1. Run verify_139.py (default) and check the invariants: B4, B14 [1/2, 0, -1/2], C3 (the a=1/2 values, already reproduced independently here) and T3 -0.0587.
2. Check that C3 Krein and chain agree to 2e-4, check C4's factor-2 tail criterion, and confirm the payload wording after the m1 fix.
3. Run at least one off-default value within the time budget, e.g. --alist 0.2,0.6 --tipc 0.4,1.6, with longer times for a=0.2.
4. Re-pin insert-r1.tex, the bib payload (c846bfb5...) and POST (ea22f86a... / f2d38e2a...). Check that the anchor at L590 is unique, the CRLF count is 27, the payload ends CRLF CRLF, and the blank-line joins.
5. Compile certificate: no Overfull \hbox above 2pt (baseline 1.215pt), no undefined citations or references (GomisMehen2000 resolves), git diff --check clean.
6. A revised payload (for M1, M2, m1-m3) needs new pins and a new certificate. B10's label and output change with M2.

Paths: proposals/139-b-trrho-replica/proposal-r1.md and insert-r1.tex; my scratch checks are gk139.py and gk139b.py in the gatekeeper's session scratchpad.

(Recorded as the round-1 review: split-review pass 1 returned required revisions, so passes 2-3 (repro+cert, verdict) are deferred to round 2 on the revised payload.)
