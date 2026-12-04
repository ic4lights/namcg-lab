# Proposal 165-b-nonblock-h2-nonconstant-bg, round 1

## Result

Positive derivation-grade data for the recorded Problem B missing step on
NON-CONSTANT backgrounds. For the block class
\(\Theta^{12}=1/f(x^1,x^2)\), \(\Theta^{34}=1/b(x^3,x^4)\), \(\rho=fb\), about a radial
nonconstant background \(f=F(r^2)\) with nonconstant \(b(x^3,x^4)\), along the
block-diagonal path \(f_t=F(1+tQ(r^2))\), \(b_t=b(1-tQ(r^2))\) (for which
\(\rho_t=Fb(1-t^2Q^2)\) EXACTLY, so \(\delta\rho=0\) to all orders), the first-order
\(\Sigma\)-density of the connection-sector insertion is, exactly and symbolically for
general profiles (sympy, general \(F,b,Q\)), on \(\Sigma=\{x^1=x^2=0\}\),

\[
\partial_t\bigl[\sqrt{G_\Sigma}\,\operatorname{tr}E\bigr]\big|_{t=0}
\;=\;32\,Q(0)\,b^2\,F'(0)\,F(0)^{-3}
\;=\;\bigl(-16F'(0)F(0)^{-3}\bigr)\cdot\partial_t\sqrt{G_\Sigma}\big|_{t=0},
\]

with \(\partial_t\sqrt{G_\Sigma}|_{t=0}=-2Qb^2\), and it equals \(8Qb^2\) times the
\((1,2)\)-block part of \(\Box_G\ln\rho|_\Sigma=4F'(0)/F(0)^3\). The coefficient of the
area-density variation depends on neither \(Q\), nor \(b\), nor any derivative of \(b\),
nor the matter content, and no \(b\)-derivative survives at \(\Sigma\) (exact atom
cancellation); the datum is carried by the radial jet \(F'(0)\) alone. Consequences: (i)
at constant \(\bar\Theta\) the density vanishes, recovering the recorded first-order
vanishing; (ii) at radially critical backgrounds (\(F'(0)=0\)) the first-order datum
vanishes; (iii) because the ratio is content-independent while the comparison weight
\(2\kappa_X\) varies with \(n_D\), NO single background of this class supplies a
\(\kappa_X\)-weighted first-order \(\Sigma\) insertion, and within this class the
first-order endomorphism datum is exactly proportional to the area-density variation.
Tier: the computation is an established identity-level derivation of the first variation
of the fixed functional \(\operatorname{tr}E\) (Poisson limit, Gaussian order, \(n_D=0\),
first order in \(t\), block-diagonal direction with \(\delta\omega_{i\beta}=0\)); the
physical reading is conditional on those hypotheses. Nothing is closed for Problem B.

Hypothesis-class corrections found by probing my own claims before submission (recorded,
and reflected in the payload wording): the path is block-diagonal and is Poisson at the
background and for constant \(Q\) (verified for all \(t\)), but for nonconstant \(Q\) its
Schouten component is \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF)\,t+O(t^2)\neq0\) (verified),
so \(\Theta(t)\) leaves the Poisson locus at \(t\neq0\) and \(J_1\) is the first variation
in the block-diagonal direction at the Poisson point \(t=0\) (chain-rule derivative of the
fixed functional; consistent with item 144's statement that nonconstant \(\delta\rho=0\)
directions lie outside the block class); and at constant \(F\) the density is first-order
stationary at \(\Sigma\) but NOT exactly \(t\)-invariant (measured
\(\partial_t[\sqrt{G_\Sigma}\operatorname{tr}E]|_\Sigma\propto t\,Q'(0)\) at \(F\)
constant). These tighten the hypothesis class without touching the value of \(J_1\).

## Target and status

- Edge: `B.nonblock-h2-nonconstant-bg` (frontier chain 3 head, rank 10, untried at
  dispatch). Naming sources (three, recorded in `TARGET.md`): review-144-r2 open avenue 3
  ("Relax (h2): a nonconstant rotation-invariant background"), review-146-r1 avenue 1,
  review-163-r1 ranked avenue (i). Stored hazards: adversary \(F1\)–\(F3\) (answered
  below). `missing_inputs`: "a first-order expansion about a nonconstant background with
  delta rho = 0 directions: nothing upstream supplies it" - this package supplies that
  expansion.
- Problem B, live ledger passage quoted verbatim: "Status: OPEN. Priority: CRITICAL
  PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived." Missing step verbatim
  (opening): "Derive from the microscopic dynamics the entanglement-stationarity
  condition \(\delta S_D=0\) for the allowed fixed-volume variations, and establish the
  area contribution and its relation to the \emph{emergent} metric without presupposing
  that metric or the fluctuation split of Chapter~5..."
- DERIVED or PROGRAMME-CONDITIONAL: this package supplies a conditional
  background-functional derivation (Poisson-limit, Gaussian-order, first-order data of a
  fixed functional). It is NOT the \(\delta S_D=0\) derivation, does not presuppose or
  derive the emergent metric, and closes nothing. Problem B stays exactly as recorded.
  No status, priority or completion label is written or requested.

## Source reading

digest + targeted reads (digest `scratch/digest.md`; `make_digest --check` reports
DIGEST CURRENT/STALE only as a pointer, and the live appH was re-hashed and re-pinned
byte-wise by the generator: sha1 `c43583c5243602236c80800b0b2267ba0fcdbd4f`, 1,033,328 B,
matching the dispatch pin). Read in full: the Problem B ledger passage (appH); the whole
Presentation A paragraph ("Presentation~A in the Poisson limit...", offsets 595834-605203,
including \(g_\rho^{\mu\nu}=\rho K^{\mu\nu}\), \(G^{\mu\nu}=K^{\mu\nu}\), \(G=\rho g_\rho\),
\(|\det g_\rho|=1\), \(\sqrt{|G|}=\rho^2\), \(\omega_\sigma=-\tfrac12\partial_\sigma\ln
\rho\,\mathbb I+\mathcal B_\sigma\), \((\mathcal B^\sigma)^\mu{}_\nu=\eta^{\mu\alpha}
\Theta^{\rho\sigma}\partial_\rho\Theta_{\alpha\nu}\), \(E=\nabla_\sigma\omega^\sigma+
\omega_\sigma\omega^\sigma\), the identity and \(X\)); the modular-flow paragraph of the
block class (Jacobi dependence forcing, \(\sqrt G=\rho^2\), radial \(f=F(r^2)\)); the
item 144 \(\varpi\)-ansatz paragraph ("to first order \(\delta\rho=0\) if and only if
\(\theta_1\delta\omega_{12}+\theta_2\delta\omega_{34}=0\)", "the nonconstant directions
with \(\delta\rho=0\) lie outside the block class"); the item 163 paragraph (first-order
\(\Sigma\)-supported Laplace-type insertions vanish about constant \(\bar\Theta\); "no
fixed weight equals \(2\kappa_X\) for all \(n_D\) (checked at \(n_D=0,1,2\)")); the log
contact "\(-\frac1{12}(\frac1n-n)\operatorname{tr}E\) ... reads in the entropy as
\(-\operatorname{tr}E\,A_G(\Sigma)/24\pi\) per Laplace sector"; the ch17 B passage;
`reports/graph/frontier.yaml`; `reports/adversary/adversary-P-20261129-1258.md`;
`reports/sme-scout-20261203-0405.md`; proposals 144, 163, 164 records. Unreadable files:
none.

## Research and reasoning

1. **Geometry (as in the source).** Block class: \(G_{\mu\nu}\) blocks \(F^2\oplus b^2\)
   (so \(\sqrt{|G|}=\rho^2=(Fb)^2\), \(|\det g_\rho|=1\)), \(\Sigma=\{x^1=x^2=0\}\),
   \(A_G(\Sigma)=\int_\Sigma b^2\). The area \(A_G(\Sigma)\) is independent of \(f\); the
   \(\Sigma\)-density \(\sqrt{G_\Sigma}\operatorname{tr}E\) is the object the recorded
   log contact consumes.
2. **Path and \(\delta\rho=0\).** \(f_tF_t^{-1}=1+tQ(r^2)=b_t^{-1}b\) with opposite
   signs: \(\rho_t=Fb(1-t^2Q^2)\) EXACTLY (the factorization \((1+tQ)(1-tQ)=1-t^2Q^2\));
   hence \(\delta\rho=0\) at \(t=0\) (and off \(\Sigma\)), \(\Sigma\) fixed, and
   \(\partial_t\sqrt{G_\Sigma}|_0=\partial_t[b^2(1-tQ)^2]_0=-2Qb^2\).
3. **trE.** From \(E=\nabla_\sigma\omega^\sigma+\omega_\sigma\omega^\sigma\) with
   \(\omega_\sigma=-\tfrac12\partial_\sigma\ln\rho\,\mathbb I+\mathcal B_\sigma\) and
   \(\mathcal B_\sigma\) antisymmetric-traceless:
   \(\operatorname{tr}E=-2\Box_G\ln\rho+|\partial\ln\rho|^2_G+
   \operatorname{tr}(\mathcal B_\sigma\mathcal B^\sigma)\) (the \(I_4\) piece contributes
   \(-\tfrac12\Box_G\ln\rho\cdot\operatorname{tr}I_4=-2\Box_G\ln\rho\); cross terms are
   traces of a traceless \(\mathcal B\)). \(X=2(\partial b)^2/b^4+8r^2F'^2/F^4\) and
   \(\rho^2X=2F^2(\partial b)^2/b^2+8r^2b^2F'^2/F^2\) is bounded at \(\Sigma\).
4. **First variation (the datum).** Exact symbolic differentiation
   \(J(t)=b_t^2\operatorname{tr}E(t)\) at \(\Sigma\), general \(F,b,Q\):
   \(J_1=32\,Q(0)b^2F'(0)/F(0)^3\) (verify V5 prints
   \(32B^2\,\mathrm{Subs}(F',0)/F(0)^3\); verify V7 pins 32 on a second, independent
   explicit-profile computation: \(F_p=1+r^2/4+r^4/40\), \(Q_p=1+r^2/7\),
   \(b_p=1+\cos x_3/3+\cos2x_4/5\) gives \(J_{1p}=8b_p^2\)). Structural facts (V5/V6):
   \(J_1/\partial_t\sqrt{G_\Sigma}|_0=-16F'(0)/F(0)^3\) is \(y\)-independent and
   content-blind; no \(\partial Q\) and no \(\partial b\) atom survives at \(\Sigma\);
   \(J_1=8Qb^2(\Box_G\ln\rho)_{(1,2)}|_\Sigma\) with \((\Box_G\ln\rho)_{(1,2)}|_\Sigma
   =4F'(0)/F(0)^3\) (V8).
5. **Non-supply.** The recorded \(n_D\)-weighted comparison (163) needs content-dependent
   weights \(2\kappa_X\); the computed coefficient is content-independent on a fixed
   background, so the first-order connection datum of this class cannot reproduce the
   \(\kappa_X\)-weighted insertion; within the class it is exactly proportional to the
   area-density variation. (This is a negative supply statement about this class, not a
   general no-go.)
6. **Hypothesis class of the path (probes P1, P2; now part of the record).** The Schouten
   test on the background bivector vanishes (all components; V1). The path is
   block-diagonal, \(\delta\omega_{i\beta}=0\). With constant \(Q\) the bivector
   \(\Theta(t)=\Theta(0)/(1+tQ)\) is Poisson for all \(t\) (V9b). With nonconstant \(Q\),
   the first-order Schouten component \(N_{134}\) at small \(t\) is
   \(2x^2Q'(r^2)/(bF)\) (V9a: profile identity \(2x_2Q_p'(0)/(B_pF_p)\) and general
   Subs-atom identity, both exact; pretest2/3), so \(\Theta(t)\) is not Poisson at \(t\neq0\). \(J_1=\frac{d}{dt}|_0J(t)\) is still the
   legitimate first variation of the \(\Sigma\)-density functional along a curve through
   the Poisson background in the block-diagonal direction \(\delta\omega_{12}=FQ\),
   \(\delta\omega_{34}=-bQ\); no claim is made that \(\Theta(t)\) is Poisson, that the
   path realizes the \(\varpi\) ansatz of item 144 (whose \(\delta\rho=0\) nonconstant
   directions need mixed components), or that mixed-component directions give the same
   or any value. At constant \(F\): \(J_1=0\) (first-order stationary; V5) but
   \(\partial_t[\sqrt{G_\Sigma}\operatorname{tr}E]|_\Sigma=32t(1-2tQ(0))b^2Q(0)Q'(0)/
   [F^2(1+4tQ(0)+6t^2Q(0)^2+4t^3Q(0)^3+t^4Q(0)^4)]\neq0\) at \(t\neq0\) (probe P2, V10 numeric cross-check), so "exactly
   \(t\)-invariant" is false beyond first order and is not claimed.
7. **Dead claims (killed before submission, recorded so the gatekeeper can check):**
   (a) \(\operatorname{tr}\mathcal B_\sigma\mathcal B^\sigma=\pm X\) - measured neither
   sign on radial block backgrounds (V2, sign 0); (b) "\(J_1\) not proportional to
   \(\delta\sqrt{G_\Sigma}\)" - it IS exactly proportional (V5); (c) "constant-\(b\) kills
   \(J_1\)" - only constant \(\bar\Theta\) or \(F'(0)=0\) does; (d) "the path stays
   Poisson" - false for \(Q'\neq0\) at \(t\neq0\); (e) "at \(F\) constant the density is
   exactly \(t\)-invariant" - first order only.
8. **Presentation A identity observation (side finding; no manuscript change proposed in
   this package).** Using \(\operatorname{tr}E_v=4E_s+\operatorname{tr}(\mathcal B\mathcal
   B)\) (an algebraic identity of the definitions, verified) the connection-sector
   identity of Presentation A, \(\sqrt{|G|}\operatorname{tr}(\tfrac16R_G-E)=\tfrac46\rho
   R[g_\rho]+\rho^2X\), reduces (given the scalar-sector identity stated pointwise in the
   same paragraph) to the fibre identity \(X=-\operatorname{tr}(\mathcal B_\sigma
   \mathcal B^\sigma)\). On radial nonconstant block backgrounds the fibre identity fails
   (item 7a; V3 residual `probe_165_v3.py`), while it holds on the tested
   \(\Theta^{01},\Theta^{23}\) jets quoted in the source. The identity paragraph should
   therefore be read as stated on the class where the fibre identity was established; the
   package makes no manuscript edit about it and the payload never relies on the identity.
   (Exact residual formula recorded in the verify output; VERIFY165 records V3 as an
   explicit residual check rather than a false zero-identity.)
9. **Comparison with the original target.** The edge asked for "a first-order expansion
   about a nonconstant background with \(\delta\rho=0\) directions". Delivered: the
   expansion for the block-diagonal \(\delta\rho=0\) direction, exact in the profiles,
   with the insertion datum and its structural properties. Not delivered (the broader
   target): the \(\delta S_D=0\) stationarity derivation, the microscopic input, higher
   orders, mixed \(\delta\rho=0\) directions.
10. **Literature.** No new citation is introduced and none was needed: every input is
    re-extracted from the live source. The SME scout report of 2026-12-03 was read; no
    literature result is imported into any claim here (nothing was verified for import).

## Claim classification

- \(J_1=32Q(0)b^2F'(0)/F(0)^3\), ratio \(-16F'(0)/F(0)^3\),
  \(8Qb^2(\Box_G\ln\rho)_{(1,2)}|_\Sigma\) form, profile pin \(8b_p^2\): **established
  identity/derivation** (exact symbolic computation, two independent paths).
- Constant-\(\bar\Theta\) vanishing; \(F'(0)=0\) vanishing; \(b\)-derivative cancellation
  at \(\Sigma\); \(Q'\)-independence at \(\Sigma\); \(\delta\rho=0\) to all orders along
  the path; background Poisson; constant-\(Q\) path Poisson; \(N_{134}=2x^2Q'/(bF)\)
  at first order; \(F\)-constant first-order stationarity; non-invariance beyond first
  order at \(F\) constant: **established** (symbolic, within the stated class).
- Non-supply of a \(\kappa_X\)-weighted insertion within the class: **conditional result**
  (conditional on the Poisson-limit/Gaussian/\(n_D=0\) framework and on the recorded
  \(2\kappa_X\) comparison being the target weight).
- Boundedness of \(\rho^2X\) at \(\Sigma\) (input unchanged): **established** from the
  source form; retained as the recorded input it is.
- Physical bearing on Problem B's stationarity step: **unresolved** - the supplied datum
  is an input candidate to the missing step, not the step itself.
- Presentation A fibre reduction \(X=\pm\operatorname{tr}\mathcal B\mathcal B\) failure on
  radial nonconstant backgrounds: **established** (measured residual), presented as an
  observation on the identity's hypothesis class, not as a manuscript edit.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. One paragraph INSERT, no replacements,
no deletions.

- Anchor (verified unique by binary read, count 1): the line
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
  at offset 274573, line 1215, preceded by CRLFCRLF. The payload is inserted immediately
  BEFORE that line. Boundary kept byte-identical: the 163 paragraph above ends
  `... change no status label, and close nothing in Problem~B.` (count 1, stays 1) and
  the anchor paragraph below is untouched.
- Payload: `insert-r1.tex` (CRLF; first line `@@BLOCK-A@@` marker + CR + block + CR; the
  payload rendered for the splice is `insert-r1.tex[13:-2]+CRLFCRLF`, i.e. block + blank
  line). Source of truth `payload_src_r1.tex` (LF, first line `@@BLOCK-A@@`). The
  paragraph title is unique in appH (count 0 before, 1 after).
- What is kept: everything else in appH and every other file. Status/priority/completion
  labels: none written. Closer sentence `Problem~B remains open and PROGRAMME CONDITIONAL.`
  is added once (count 9 -> 10, the payload's single scoped status sentence); the string
  `close nothing for Problem~B.` stays 0; `Status: OPEN`, `CRITICAL PATH`,
  `close nothing in Problem~B.` counts unchanged (11/11/1).
- Stale passages elsewhere: none identified that my paragraph contradicts; no other file
  needs changes. The Presentation A observation (Research item 8) is reported here for
  the record; if a text edit is wanted later it belongs in a separate package.

LaTeX payload (final; hygiene: 63 inline formulas, max inline 39 B < 53; `\bround\b` = 0;
`\LUV` macro used for \(\Lambda_{\mathrm{UV}}\) as in the surrounding paragraphs):

```latex
\paragraph{First-order \(\Sigma\)-data of the connection-sector insertion about radial nonconstant backgrounds (conditional; not closure).}
Keep the Poisson limit, the Gaussian order, the bosonic sectors with \(n_D=0\), \(\alpha=1\), one loop, and the block class \(\Theta^{12}=1/f(x^1,x^2)\), \(\Theta^{34}=1/b(x^3,x^4)\) with \(\rho=fb\) and \(\Sigma=\{x^1=x^2=0\}\) of the paragraph on modular flow of the block class with nonconstant \(\Theta^{12}\), with the trace endomorphism \(\operatorname{tr}E\) of the connection-sector operator of the paragraph on Presentation~A in the Poisson limit, but expand about a radial background \(f=F(r^2)\) with nonconstant profiles along the block-diagonal path \(f_t=F(1+tQ(r^2))\), \(b_t=b(1-tQ(r^2))\), \(Q\) smooth. Then \(\rho_t=Fb(1-t^2Q^2)\) holds exactly, so \(\delta\rho=0\) to all orders in \(t\), \(\Sigma\) is fixed, and \(\partial_t\sqrt{G_\Sigma}|_{t=0}=-2Qb^2\), while the Jacobi identity keeps \(F\) independent of \(x^3,x^4\) and \(b\) independent of \(x^1,x^2\) (exact Schouten check on the background bivector). Exact symbolic arithmetic over the general profiles \(F,b,Q\) gives, on \(\Sigma\), with \(F'(0)=dF/d(r^2)\) at \(r^2=0\) and \(Q=Q(0)\),
\[
\partial_t\bigl[\sqrt{G_\Sigma}\,\operatorname{tr}E\bigr]\big|_{t=0}\;=\;32\,Q\,b^{2}\,F'(0)\,F(0)^{-3},
\]
and the value is \(8Qb^2\) times the \((1,2)\)-block part of \(\Box_G\ln\rho\) at \(\Sigma\). Two structural facts follow from the same arithmetic: no \(b\)-derivative survives in the first-order density (the \((3,4)\)-contributions cancel against the area variation at \(\Sigma\)), so the datum is carried by the radial jet \(F'(0)\) alone; and the density is stationary at \(t=0\) whenever \(F'(0)=0\). The coefficient \(-16F'(0)F(0)^{-3}\) of the area-density variation \(-2Qb^2\) is the same for every Laplace sector at a fixed background: it depends on neither \(Q\) nor \(b\) nor the content, whereas the comparison weight \(2\kappa_X\) of the paragraph on locality of the coupling on the replica cover varies with \(n_D\); no single background of this class therefore supplies a \(\kappa_X\)-weighted first-order \(\Sigma\) insertion, and within this class the first-order endomorphism datum is exactly proportional to the area-density variation. The boundedness input is unchanged: \(\rho^2X\) remains bounded at \(\Sigma\) (its \((1,2)\)-part vanishes as \(r^2\)), so the order \(\LUV^2\) coefficient keeps its flat-cone value. At constant \(\bar\Theta\) the density vanishes, consistent with the recorded first-order vanishing of the paragraph on the edge integral and the logarithmic-order connection-sector coefficient. These statements are for the Poisson limit, the Gaussian order, \(n_D=0\), first order in \(t\) about a smooth radial block background, along the block-diagonal path above with \(Q=Q(r^2)\); the path is Poisson at the background and for \(Q\) constant and is not Poisson away from \(t=0\) when \(Q'\neq0\), so the datum is the first variation in the block-diagonal direction with vanishing mixed components; they do not redefine the wedge, do not treat second or higher order in \(t\), the off-\(\Sigma\) first-order density, mixed-component directions, Dirac content, the Lorentzian section, or the emergent metric, and the insertion datum says nothing about stationarity of \(S_D\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Adversary named tests (F1-F4 of reports/adversary/adversary-P-20261129-1258.md)

- **F1 (is a \(\delta S_D=0\) stationarity smuggled in?)** No. \(J_1\) is the first
  variation along a chosen block-diagonal curve of the fixed background functional
  \(\int_\Sigma\sqrt{G_\Sigma}\operatorname{tr}E\); no stationarity of \(S_D\) (or of any
  entropy) is asserted, tested or implied; the payload states this in scope.
- **F2 (what level of truth is claimed?)** Poisson limit, Gaussian (one-loop
  Laplace-type) order, \(n_D=0\), Euclidean section, first order in \(t\), the radial
  block class; the wedge algebra is not used, the replica is not touched; no
  non-renormalization or all-order claim.
- **F3 (is the wedge redefined or classified?)** No redefinition; no classification; the
  163 paragraph's "no fixed weight equals \(2\kappa_X\)" input is used only as the
  recorded comparison.
- **F4 (is the first law used to prove its own input?)** No. All identities are
  background-functional heat-kernel algebra (definitions of \(\operatorname{tr}E\),
  \(X\), \(\sqrt G=\rho^2\)); the first law is never invoked.

## Verification scripts

All in this folder (re-run from repo root with `python -I`).

- `make_payload_r1.py` - payload build + kit hygiene + all byte guards. Controls (each
  injected and required to fire): MCTRL 6 (closure/solved/do-not-close/forB/closer-count/
  title-count), SCTRL 3 (status words on payload-minus-closer), JCTRL 1 (payload-byte),
  BCTRL 1 (blank-line join), ECTRL 2 (escape-delta, bare-LF), KCTRL 2 (closer 9->10 +
  forB-stays-0), IVCTRL 4 (invariants 11/11/1 + detector alive).
  Expected: `GEN PASS (kit controls fired; MCTRL 6, SCTRL 3, JCTRL 1, ECTRL 2, KCTRL 2,
  BCTRL 1, IVCTRL 4)`, `IDEMPOTENT PASS`,
  `PRE sha1 c43583c5... 1033328 B`, payload 3396 B sha `51ce6bf4`, block 3392 B sha
  `393a392a`, `POST sha1 9d0a04d0f6a156165ac9cbb0a92faf5a9722c6ae 1036724 B`,
  insert offset 274573 line 1215.
- `verify_165_r1.py` - sympy re-derivation, 10 blocks V0-V10 with counterexample teeth
  (off-default profiles `Fp=1+r^2/4+r^4/40`, `Bp=1+cos(x3)/3+cos(2x4)/5`, `Qp=1+r^2/7`,
  constant-q family, point-jet samples; every `zero_id` carries a mutation tooth, every
  nonzero-check a zero-rejection control). V0 pins the live appH bytes and the two
  definition lines; V1 geometry + Poisson; V2 \(\mathcal B\), \(X\), boundedness,
  \(\operatorname{tr}\mathcal B\mathcal B\neq\pm X\) measured; V3 Presentation A identity
  residual recorded explicitly; V4 family/\(\delta\rho=0\); V5 headline + proportionality
  + vanishing cases + profile integral; V6 \(Q',\partial b\) atom absence + \(\rho''(0)
  =-2\rho Q^2\); V7 coefficient pin \(8b_p^2\) with 32->31 and jet-power teeth; V8
  \(\Box\)-perp identity; V9 path Poisson status (background 0; constant-\(q\) path 0 all
  \(t\); \(N_{134}=2x^2Q'/(bF)\) closed form pinned (pretest2/3), nonzero); V10 \(F\)-constant
  first-order stationarity vs non-exact-invariance.
  Expected: `VERIFY165 PASS`, every `Vn done ... FAIL=0`, `CONTROLS fired=NN dead=0`.
  Output: `verify_165_r1.out`.
- `probe_165_path.py` - P1/P2 hypothesis probes (outputs quoted in Research item 6).
- `probe_165_v3.py` - Presentation A identity residual diagnostic.
- `pretest_165_v89.py` - atom-form pretest for V8/V9 identities.
- `patch_verify_r1.py`, `patch2_verify_r1.py` - audit trail of verifier corrections.

Reproduction pack (exact commands and invariant outputs):

- `python -I proposals/165-b-nonblock-h2-nonconstant-bg/make_payload_r1.py` ->
  tail lines `POST sha1 9d0a04d0f6a156165ac9cbb0a92faf5a9722c6ae  1036724 B`,
  `IDEMPOTENT PASS`, `GEN PASS (...)`.
- `python -I proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r1.py` ->
  `VERIFY165 PASS`, all blocks `FAIL=0`. VERIFY-LINE-PENDING
- `python -I scripts/payload_kit.py cert C:\Users\redgi\AppData\Local\Temp\cert165r1b
  chapters/appH-microscopic-proofs.tex=proposals/165-b-nonblock-h2-nonconstant-bg/appH-spliced-r1.tex`
  -> `CERT PASS`, `rc=[0, 0, 0, 0]`, `undefined citations: 0, undefined references: 0,
  multiply defined: 0`, `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`,
  `Output written: 491 pages`, `scratch trees removed: True` (cert_r1.out, current).
- Closer arithmetic: appH live count 9 -> spliced 10; `close nothing for Problem~B.` 0.

Artifact pins (regenerated by the commands above): `payload_src_r1.tex` (LF),
`insert-r1.tex`, `appH-spliced-r1.tex` sha1 `9d0a04d0f6a156165ac9cbb0a92faf5a9722c6ae`,
`cert_r1.out` (CERT PASS), TARGET.md (LF). Full table in `FOLDER-DIGEST.md`.

## Decisions Taken

- Block-diagonal first-variation path (not the 144 \(\varpi\) ansatz): smallest
  rigorous within-class route to a positive first-order datum; the ansatz needs mixed
  components that are not computed. Chosen path favors a derivation-grade output now.
- After probes P1/P2 I narrowed rather than defended the payload: path Poisson status and
  first-order-only stationarity are now stated in the payload and TARGET.md. Rejected:
  leaving the original (overstrong) wording, or moving to constant-\(Q\) (which kills
  \(J_1\)'s dependence structure and weakens the non-supply statement) - both worse for
  the derivation.
- Proportionality statement replaces the earlier non-proportionality guess (measured
  exactly proportional); \(\pm X\) identity dropped (measured sign 0); \(G=f^2
  \delta_\perp\oplus b^2\delta_\parallel\) shorthand replaced by "with \(\rho=fb\)"
  (avoids an undefined notation); \(\Lambda_{\mathrm{UV}}\) written as the local macro
  `\LUV` as the surrounding paragraphs do.
- 0 new citations; no `bib/` change. Closer count 9 -> 10 accepted (one scoped status
  sentence per paragraph, same convention as items 144/163).
- V3 rewritten as an explicit residual measurement after the identity was shown to fail
  on radial nonconstant jets under the verbatim definitions; kept in the record, not in
  the payload. Rejected: silently deleting V3 or re-tuning definitions until it vanished.
- Killed my superseded verify run (PID 28336) after it printed the V3 FAIL that redirected
  the work; no foreign PID touched. `sp.diff(Qp, r2)` invalid (r2 is an expression) fixed
  by using the explicit constant derivative \(Q_p'=1/7\).

## Milestone assessment

Routine. No milestone trigger: Problem B's missing step is not derived; this package
supplies the first-order \(\Sigma\)-data the missing step consumes, plus hypothesis-class
corrections and one side observation on the Presentation A identity.

## Status-label recommendation

Derived from the current agenda/ledger: critical-path set at the full-GR scope is
A, B, C, D1, E, F, G-derived, N; Problem B stays `OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL` exactly as recorded. Affected labels: none. No change proposed or implied.

## Author decision needed

None.

## Remaining open step

Ledger Missing step verbatim: "Derive from the microscopic dynamics the
entanglement-stationarity condition \(\delta S_D=0\) for the allowed fixed-volume
variations, and establish the area contribution and its relation to the \emph{emergent}
metric without presupposing that metric or the fluctuation split of Chapter~5..."
Beyond this package: (i) the microscopic derivation of \(\delta S_D=0\) itself (nothing
here is entanglement-stationarity; \(J_1\) is an insertion-density datum); (ii) the
\(\kappa_X\)-weighted supply problem is NOT solved - the new datum is content-blind, so
within this class it cannot replace the \(2\kappa_X\) weight (stated in the payload);
(iii) second and higher orders in \(t\), off-\(\Sigma\) first-order density, and the
mixed-component \(\delta\rho=0\) directions of the 144 ansatz remain uncomputed; (iv) the
relation of any of it to the emergent metric remains open.

## Special instructions for the gatekeeper

- Scope limits of the payload: first variation of the fixed functional
  \(\sqrt{G_\Sigma}\operatorname{tr}E\) along the block-diagonal path with
  \(\delta\omega_{i\beta}=0\); Poisson limit; Gaussian order; \(n_D=0\); Euclidean; first
  order in \(t\). The path NOT being Poisson at \(t\neq0\) is stated in the payload and
  does not weaken \(J_1\) (chain rule at the Poisson point); verify by re-deriving
  \(J_1\) from the definitions, not from any path-integrability claim.
- Must NOT be asserted from this package: stationarity of \(S_D\) or of any entropy; a
  microscopic origin of \(\bar\Theta\); closure/progress on any label; all-order or
  off-class validity; that the constant background is unphysical (only that within the
  class no background supplies the \(\kappa_X\) weight).
- Re-check with priority: the coefficient 32 (two independent sympy paths: general-profile
  print and profile pin \(8b_p^2\)); the ratio \(-16F'(0)/F(0)^3\) vs \(-2Qb^2\);
  the \(8Qb^2\Box_\perp\) identity; closer count 9->10 and the three invariant strings;
  anchor uniqueness at offset 274573 (regenerate artifacts before checking).
- The V3 Presentation A residual is a recorded observation with an explicit hypothesis
  class (radial nonconstant block jets); it is not used by the payload and is not filed
  as a manuscript error edit here. Judge the observation, not an edit.
- Do not run build_check (mutates the tree); the compile certificate cert_r1.out covers
  the spliced file (491 pages baseline, 0 Overfull > 2pt, 0 undefined/multiply).
<!-- patch4 applied: V9 closed form (b F); P2 polynomial verbatim -->
