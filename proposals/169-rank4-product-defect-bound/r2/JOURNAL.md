# Item 169 r2 journal (death-resistance log)

- [T+0] Dispatch read. review-r1.md (REJECT, artifact: (Theta^-1)_02 vs Theta_02 misidentification;
  obstruction WITHDRAWN, no M2, route not blocked), TARGET.md, proposal-r1.md, moy169.py read.
  appH L1-30/L140-224/L706-750/L844-851, ch17 L368-412, frontier edge record, ledger 166/167/168
  entries, SME scout routes read. Digest: DIGEST CURRENT; appH sha1 8aae9bd8a8320d2906c250e60242f121a6db621a
  / 1,049,262 B confirmed (matches item-168 POST).
- [T+5] SETTLED moyal(): the on-disk r2/moy169.py moyal() is BROKEN, not merely suspect.
  (a) It never executes: `sp.Permutation` does not exist (AttributeError; permutations live in
  sympy.combinatorics). The predecessor's "import check clean" was vacuous (function body never
  entered at import). (b) Its permutation semantics (sum over S_n pairing theta^{a,perm[a]} with
  d_{perm[a]}f and d_a g, first n indices of theta only) do NOT implement the Moyal series even if
  the import were fixed: at n=1 it yields 0 (theta^{00}=0), missing the Poisson term entirely.
  (c) The predecessor's proposed fix (sp.itertools.product) also would not run (itertools is stdlib).
  Decision: moy169.py stays BYTE-FROZEN as the record; corrected implementation goes in
  r2/moy169r2.py, verified against the integrated records (appH L156/L162/L176/L210-218) and
  cross-checked against scratch/gk169/indep_check169.py.
- [T+6] Target decided: "products of two general symbols" residual via chart-side pullback-product
  machinery. Headline plan: exact product identity Q(f)Q(g)=Q(f* g) with pullback star product,
  explicit order-Theta^2 correction B_2(f,g) for this chart (symmetric; reduces to S on linear
  test functions = appH L162 record), explicit leading commutator correction C_3 (vanishes on
  coordinate symbols = appH L210-218 per-order vanishing as special case). Pure derivation unless
  results warrant a conditional paragraph.
- [T+20] Machinery SETTLED and verified: r2/moy169r2.py (corrected moyal via nonzero-pair
  expansion; antisymmetric C; inverse chart map + pullback/pushforward/leaf_star helpers).
  verify169r2_machinery.py: MACH169 PASS=17 FAIL=0 TEETH_FIRED=7 (rc=0, 2.5s). Records
  reproduced on BOTH chart side and leaf side: x_k* x_l = x_k x_l + (i/2)Theta_kl + S_kl
  (all 16 pairs, appH L162), [x_k,x_l]_*/i = Theta_kl exactly (appH L156/L210-218),
  first-order MB = PB (six pairs, appH L156), Pf THETA_ABC = -1 (appH L176), leaf Poisson =
  structure function (NOT inverse -- the r1 artifact is caught by tooth-r1). Teeth: wrong S,
  r1 inverse-bivector artifact, scaled theta, broken predecessor moyal (AttributeError),
  cubic non-termination. Predecessor moy169.py kept BYTE-FROZEN as the record.
- [T+22] Derivation plan fixed: stated class = polynomial symbols of degree <= 2 in x
  (pullbacks degree <= 4 in (zeta,p)); chart product terminates at order 4, so the leaf
  product f*g = fg + (i/2){f,g}_Theta + B_2 + B_3 + B_4 is a FINITE exact identity;
  commutator [Q(f),Q(g)] = iQ({f,g}_Theta + C_3) EXACTLY with C_3 = -2i B_3 (odd chart
  orders antisymmetric, even symmetric under pushforward). Verify: B_2 symmetric + reduces
  to S on linear pairs (appH L162); C_3 vanishes on coordinate symbols (appH L210-218 as
  linear special case). Compute over the 14-symbol basis (4 linear + 10 quadratic monomials).
- [T+45] Derivation DONE and verified. derive169r2_products.py: PROD169 PASS=7 FAIL=0
  TEETH_FIRED=3 (rc=0, ~43s). Stated class = polynomial symbols of total degree <= 2 in x
  (14-symbol basis: 4 linear + 10 quadratic monomials; 196 ordered pairs). Results:
  (1) exact finite product f*g = fg + (i/2){f,g}_Theta + B_2 + B_3 + B_4 (chart series
  terminates at order 4); B_2 symmetric -> S on linear pairs (appH L162), B_3 antisym,
  B_4 sym; (2) exact commutator [Q(f),Q(g)] = iQ({f,g}_Theta + C_3), C_3 = -2i B_3, both
  leaf-side and chart-side verified; (3) C_3 vanishes on coordinate symbols (appH L210-218
  = linear special case) and is NONZERO on 12 unordered degree-2 pairs, all O(ell^3) linear
  in (x_2,x_3), e.g. C_3(x_0^2, x_0 x_2) = 3 ell^3 x_2 / 2; (4) Q_{alpha,n} = Q on this
  class (appH L170 reading) so C_3 is Weyl-pair-invariant. Representative exact product:
  x_0^2 * (x_0 x_2) = x_0^3 x_2 + i ell x_0^2 x_2 + 2 ell^2 x_0 x_2 + 3i ell^3 x_2 / 4.
  Cross-checked against the gatekeeper oracle scratch/gk169/indep_check169.py: 17/17 PASS.
  Bugs found+fixed during derivation (recorded for the gatekeeper): NQ=len(quad) should be
  len(lin) (teeth had checked a 4-symbol subset); commutator check needed simplify; the
  calib probe "chart commutator = Poisson" was a bad check (ignored the order-3 correction).
  Decision: PURE DERIVATION, no payload (sub-step; closes nothing; r1 history cautions
  against a sub-step payload). DRAFT conditional paragraph NOT included (no integration
  proposed this round).
- [T+60] proposal-r2.md WRITTEN (folder root). Pure derivation, no payload.
  Headline: exact finite product/commutator identities for the degree-<=2 class,
  C_3 = -2i B_3 nonzero on 12 unordered degree-2 pairs, vanishing on coordinate
  symbols (appH L210-218 = linear special case), Weyl-pair-invariant (appH L170).
  r1 obstruction WITHDRAWN, no M2 claimed, route not blocked. moyal() REPLACED
  (broken: sp.Permutation missing + wrong semantics + non-antisym C), settled with
  7 positive controls incl. tooth-r1 (catches the r1 inverse-bivector artifact).
- [T+62] Final confirmation re-runs: MACH169 PASS=17 FAIL=0 TEETH_FIRED=7 (rc=0,
  3.5s); PROD169 PASS=7 FAIL=0 TEETH_FIRED=3 (rc=0, 45.1s); oracle 17/17 PASS.
  Representative product x_0^2 * (x_0 x_2) = x_0^3 x_2 + i ell x_0^2 x_2 + 2 ell^2
  x_0 x_2 + 3i ell^3 x_2/4 verified term-by-term (B_4 = 0 for this pair).
- [T+64] Proposal refinements: (i) frontier citation fixed to "missing_inputs field
  and post93_note lead (ii)" (verified against frontier.yaml L370/L383); (ii) B_2
  conditional bullet expanded with the appH L140 explicit-formula note (L140 gives
  the matrix-selected B_2 for degree-<=2 pullback-class symbols; L162 states S is
  that correction on linear test functions; symbol-level match still not verified);
  (iii) stray "heron" typo fixed. Verified T.inv() appears ONLY in tooth-r1;
  Missing step confirmed at appH L844-851. DONE.
