# Proposal 276-corr-appH-L1544-multiplier, round 1

## Result

PRIOR-CLAIM-ERROR correction (record level, conclusion unaffected). In `chapters/appH-microscopic-proofs.tex` L1544
(paragraph "The factorwise joint functional calculus on the product space", Problem A ledger), the kernel multiplier
of the transported commutator of \(M_g\), \(g(\zeta)=\zeta_1^2\), is printed as

    g((1+q)u) - g(qu) = u_1^2 (1+2 q_1).

With \(\mathsf q\) and \(u\) complex (L1337: "read as a complex number"), the correct value is

    g((1+q)u) - g(qu) = u_1^2 (1+2 q_1) - 2 q_2 u_1 u_2  =  u_1 (u_1 + 2 Re(q u)).

The printed equality holds only where \(\mathsf q_2u_1u_2=0\) (for example, real \(\mathsf q\)). The conclusion of the sentence,
\(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\), still holds. The corrected multiplier depends on \(\mathsf q\)
(\(\partial_{\mathsf q_1}=2u_1^2\)), so it is not a function of \(u\) alone, and in particular it is not \(g(u)=u_1^2\).
The edit replaces one 44-byte span with a 156-byte span. It also defines \(u\), which the paragraph used without
defining, and the component conventions \(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\), \(u=u_1+\mathrm iu_2\). Nothing else changes.

## Target and status

- Problem A (appH L16: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label"; PROGRAMME CONDITIONAL).
  The passage sits in the rank-4 point / fluctuation-transport block of the Problem A ledger.
- Original target of Problem A: unchanged and untouched. This is a correction to a supporting computation inside a
  bounded negative ("the calculus does not follow from the transport as a homomorphism"). The negative stays valid
  within its class.
- Dependencies: none new. The correction uses only the definitions at L1337-1340 (\(\mathfrak K\), \(\mathsf q\), \(\mathcal Y\))
  and L1526 (\(X_2=-\ell\zeta_1\), \(X_3=-\ell\zeta_2\)).
- Classification: DERIVED (an elementary identity). No status, priority or completion change.
- Origin: the ordinal-187 full scan (`scratch/gk273/scan-attestation-1-of-5.md`, F4) and
  `proposals/273-b-adler-zee-defect-split/review-r3.md` (PRIOR-CLAIM-ERROR, routed). This is integration ordinal 190,
  an M3 correction.

## Source reading

Digest + targeted reads. `python scripts/make_digest.py --check` printed `DIGEST CURRENT` (head e0843d8). As the
memory note records, the tree is permanently dirty, so the live appH bytes were pinned directly:
SHA-1 70babee6fd28fcf71c0a9a5c120b25894546cc88, 1,557,940 B. These match the orchestrator's PRE. (`git hash-object` gives a
different blob id, aa250d9b...; the PRE pin is the plain-file SHA-1 that `payload_kit.read` uses.)

Read in full:
- appH L16 (the Problem A status line);
- L1325-1345 (the definitions of \(S_2\), \(\mathsf D\), \(\mathfrak K\), \(\mathsf q\), \(\mathcal Y\) and the transport relations);
- L1520-1548 (the whole paragraph that contains L1544, plus its closing lines);
- L1097 (the explicit convention \(\zeta=\zeta_1+\mathrm i\zeta_2\));
- the L1686-1695 composition-law paragraph, which reuses the symbols \(\mathsf q_1,\mathsf q_2\) (see Decisions);
- the scan finding F4 and review-273-r3 L66-70 and L142.

Repeat search: `grep` for `kernel multiplier`, `1+2\mathsf q_1`, `g((1+\mathsf q)u)`, `u_1^2` and `M_g` over `chapters/*.tex`
finds the multiplier only at L1544. No other passage repeats or consumes it.

## Research and reasoning

Setting (L1337-1340). Here \(\mathsf q=\zeta'/(\zeta-\zeta')\in\mathbb C\) and
\((\mathcal Y(\psi\otimes\mathsf e))(\zeta,\zeta')=\psi(\zeta-\zeta')\mathsf e(\mathsf q)/|\zeta-\zeta'|\). Put \(u=\zeta-\zeta'\). Then
\(\zeta'=\mathsf qu\) and \(\zeta=(1+\mathsf q)u\) as complex numbers, with \(\zeta=\zeta_1+\mathrm i\zeta_2\) (L1097).

Commutator. \([M_g,A]\) has kernel \((g(\zeta)-g(\zeta'))A(\zeta,\zeta')\). Pulled back through \(\mathcal Y\), it multiplies
\(\psi(u)\mathsf e(\mathsf q)\) by \(m(u,\mathsf q)=g((1+\mathsf q)u)-g(\mathsf qu)\). This is the left side printed at L1544, and it is correct.

Evaluation for \(g(\zeta)=\zeta_1^2\). We have \((\mathsf qu)_1=\operatorname{Re}(\mathsf qu)=\mathsf q_1u_1-\mathsf q_2u_2\) and
\(((1+\mathsf q)u)_1=u_1+\mathsf q_1u_1-\mathsf q_2u_2\). With \(a=u_1\) and \(b=\mathsf q_1u_1-\mathsf q_2u_2\),
\((a+b)^2-b^2=a^2+2ab\), so

    m = u_1^2 + 2u_1(q_1u_1 - q_2u_2) = u_1^2(1+2q_1) - 2q_2u_1u_2.

The printed form drops the \(-2\mathsf q_2u_1u_2\) term. It equals \(m\) exactly when \(\mathsf q_2u_1u_2=0\).

Downstream sentences re-checked:
1. "not \(g(u)=u_1^2\)": \(m-u_1^2=2u_1\operatorname{Re}(\mathsf qu)\), which is not identically zero. The statement stands.
2. "so \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\)": \(M_g\otimes1\) multiplies by a function of \(u\) alone, while
   \(\partial_{\mathsf q_1}m=2u_1^2\not\equiv0\). The inequality stands, with or without the \(\mathsf q_2\) term.
3. "the map agrees with the transport relation on the span of \(X_2\) and \(X_3\)": for linear \(g\) one has
   \(g((1+\mathsf q)u)-g(\mathsf qu)=g(u)\) exactly. Both \(\zeta_1\) and \(\zeta_2\) were verified, so the statement stands.
4. No statement elsewhere asserts a vanishing, a sign or the \(\mathsf q_1\)-only form, so nothing else is stale.

Special case. The printed form is the restriction to real \(\mathsf q\) (\(\mathsf q_2=0\)). Real \(\mathsf q\) is a null set in
\(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\), so it cannot be what the text meant. A full correction is the right edit,
not a clause restricting to \(\mathsf q_2=0\).

Convention sensitivity. Under the conjugate identification \(\zeta=\zeta_1-\mathrm i\zeta_2\), the \(\mathsf q_2\) term would flip
sign. The replacement therefore pins \(u=u_1+\mathrm iu_2\) and \(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\), which agrees with L1097.

No literature is involved.

## Claim classification

- \(m(u,\mathsf q)=u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\): **established identity** (sympy plus a hand derivation).
- The printed L1544 equality: **false in general** (counterexample below). It is exact only on \(\mathsf q_2u_1u_2=0\).
- \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\): **established**, unchanged.
- Exact transport on the span of \(X_2,X_3\): **established**, unchanged.

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex`, line 1544 (single line, inside the paragraph "The factorwise joint
functional calculus on the product space"). The edit is a byte-surgical replacement.

OLD span. It occurs exactly once in PRE (verified):

```latex
=u_1^2(1+2\mathsf q_1)\), not \(g(u)=u_1^2\)
```

NEW span:

```latex
=u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\), with \(u=\zeta-\zeta'=u_1+\mathrm iu_2\) and \(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\), not \(g(u)=u_1^2\)
```

What is kept: everything else on L1544 and in the paragraph. That includes the left side
\(g((1+\mathsf q)u)-g(\mathsf q u)\), the conclusion \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\) and the
span-of-\(X_2,X_3\) clause. No label, `\ref`, citation or status sentence is added or changed. The resulting sentence reads:
"... the transported commutator of \(M_g\) has kernel multiplier
\(g((1+\mathsf q)u)-g(\mathsf q u)=u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2\), with \(u=\zeta-\zeta'=u_1+\mathrm iu_2\) and
\(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\), not \(g(u)=u_1^2\), so \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\); ..."

Stale passages elsewhere: none (see the repeat search above).

## Verification scripts

All scripts are in `proposals/276-corr-appH-L1544-multiplier/`.

- `verify_multiplier.py` (output in `verify_multiplier_out.txt`) does the following:
  - sympy derivation of \(m\);
  - \(m-\mathrm{NEW}=0\) and \(m-\mathrm{OLD}=-2\mathsf q_2u_1u_2\);
  - a direct kernel check (\(\zeta-\zeta'=u\), \(\zeta'/(\zeta-\zeta')=\mathsf q\), \(g(\zeta)-g(\zeta')=m\));
  - exact transport of linear \(g\) (both \(\zeta_1\) and \(\zeta_2\));
  - \(\partial_{\mathsf q}m\neq0\);
  - the \(\mathsf q_2=0\) special case.

  Teeth:
  - the exact point \(u=1+2\mathrm i\), \(\mathsf q=\tfrac13+\tfrac12\mathrm i\) gives direct \(=-1/3\), NEW \(=-1/3\), OLD \(=5/3\) (asserted);
  - 1000 seeded random points: NEW holds 1000/1000 and OLD fails 1000/1000.
- `make_payload_r1.py` (output in `make_payload_r1_out.txt`) runs the REPLACEMENT pipeline on `payload_kit`:
  - pins PRE and checks that OLD occurs exactly once, at L1544;
  - checks escape survival of NEW against `payload_src_r1.tex`;
  - builds POST with `replace_once` and checks it against an independent slice;
  - checks that the CRLF count is unchanged and that the only changed line is 1544;
  - runs the kit guards on the full new line (start/closer off because the edit is in-line);
  - runs a proposal-level HTML-entity guard;
  - pins the content (new term, \(u\) definition, conclusion kept);
  - writes `appH-spliced-r1.tex`.

  Positive controls, all FIRED: every kit control, plus `escape-survival` (eaten `\zeta`), `old-exactly-once` (doubled
  OLD refused) and `html-entity` (`&amp;` injected).
- `cert_r1_out.txt`: out-of-repo compile certificate.

Reproduction pack (run from the repository root):

```
python proposals/276-corr-appH-L1544-multiplier/verify_multiplier.py
  expect: m - NEW = 0 ; m - OLD = -2*q2*u1*u2 ; teeth direct -1/3, OLD 5/3, NEW -1/3 ;
          random 1000: NEW holds 1000 /1000; OLD fails 1000 /1000 ; ALL CHECKS PASS
python proposals/276-corr-appH-L1544-multiplier/make_payload_r1.py
  expect: OLD count in PRE: 1 ; OLD at line 1544 ; changed lines: [1544] ; payload guards: CLEAN ;
          CTRL-FIRED x 22 (incl. escape-survival, old-exactly-once, html-entity) ;
          PRE   sha1 70babee6fd28fcf71c0a9a5c120b25894546cc88  1557940 B
          OLD   sha1 713c9175d4d382c2675c3123103d7b3383ec05c4  44 B
          NEW   sha1 07fdee7b5b7bb1e81d9e5c952d0543d6fdd9dc1a  156 B
          POST  sha1 0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086  1558052 B  (delta +112 B)
          POST(independent slice) sha1 0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/276-corr-appH-L1544-multiplier/appH-spliced-r1.tex
  expect: rc=[0, 0, 0, 0]; undefined 0 / multiply defined 0; Overfull hbox total 0, > 2.0pt 0;
          635 pages; git diff --check rc=0, control FIRED; CERT PASS
```

## Decisions Taken

1. **Full correction rather than a \(\mathsf q_2=0\) clause.** Real \(\mathsf q\) is a null set of \(\mathfrak K\), so the printed form
   cannot be the intended general statement. Rejected alternative: "for real \(\mathsf q\), ...", which would make the
   sentence true but useless as a witness on \(\mathfrak K\).
2. **Define \(u\) and the components in the same clause.** \(u\) appears nowhere else in the paragraph, and the sign of
   the \(\mathsf q_2\) term depends on the complex identification. Adding "with \(u=\zeta-\zeta'=u_1+\mathrm iu_2\) and
   \(\mathsf q=\mathsf q_1+\mathrm i\mathsf q_2\)" fixes both at a cost of about 70 bytes. Rejected alternative: printing the
   bare term, which would leave the sign convention-dependent.
3. **Symbol reuse.** The L1686-1688 paragraph uses \(\mathsf q_1,\mathsf q_2,\mathsf q_3\) for three different complex
   ratios. L1544 already used \(\mathsf q_1\) as a component, and the two passages are separate paragraphs with local
   definitions. I keep the existing notation and do not rename across paragraphs, which would be a larger, non-minimal edit.
4. **Hash discrepancy note.** The PRE pin is the file SHA-1 (`sha1sum`). The `git hash-object` id differs, as expected.
   This is not a discrepancy in the tree.

## Milestone assessment

Routine (M3 PRIOR-CLAIM-ERROR correction of a supporting computation; no derivation-grade advance).

## Status-label recommendation

Current critical-path set (ch17 criterion and ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none.
Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

Nothing remains for this correction. Problem A's missing step is unchanged by it. The other scan findings routed with it
(F1 Sym^n defect, which is an AUTHOR-DECISION; F2, F3, F5, F6) are not addressed here.

## Special instructions for the gatekeeper

- Re-derive \((\mathsf qu)_1=\mathsf q_1u_1-\mathsf q_2u_2\) under \(\zeta=\zeta_1+\mathrm i\zeta_2\) (L1097) and confirm the new multiplier.
- Confirm that the edit asserts nothing beyond the corrected identity and the definition of \(u\). In particular it does not
  strengthen the bounded negative or touch the span-of-\(X_2,X_3\) clause.
- Re-run the three commands above, and check that POST differs from PRE only on L1544.
