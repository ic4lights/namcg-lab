# Proposal 285-b-neighbouring-vacua, round 2

## Result

Round 2 applies the gatekeeper's corrected snippets (a)-(g) from `review-r1.md` (sha1 e849d0a44181f8290c3cfe56ca5f38c728414504) verbatim to the r1 payload source. These are findings M1, M2 and m1-m5. It also fixes the record-only finding m6 in `verify_285.py`. Nothing else changes: there is no new physics and no new assumption, and the bib entry is byte-identical to r1.

The mathematical content is what the gatekeeper verified in r1, now with the review's tiering:

1. **Lemma G (established, exact).** For faithful finite-mode Gaussian families, dS_D = (1/2)Tr(h dGamma), independent of the change of the mean. This is the ledger's fixed-algebra identity written out explicitly. It is not new as an identity.
2. **Linearity (established).** Splitting h = h_1 + h_2 adds nothing to dS_D, whether the split is into a part of the form of the term with xi^nu or into a boundary part. So the first candidate of the defect paragraph (live appH L3799-3803) is consistent with the Herzog-Nishioka and Arias-Blanco-Casini-Huerta boundary terms, under that paragraph's own local-expansion hypothesis. There is no PRIOR-CLAIM-ERROR and no M3. The r1 citation "L3766" was pre-integration numbering.
3. **Herzog-Nishioka term (established, given the canonical-density form of Bisognano-Wichmann).** For the free scalar on the flat half-space, H = 2 pi int x T^xi_00 + 2 pi xi oint phi^2. Its placement in `H_area` of eq:HD-boost is **by the form of the terms only**. The comparison background is the external flat metric, and the operators of eq:Smatrix carry no independent xi (M1).
4. **B-beta (conditional and bounded; not a new no-go).**
   - An isotropic boundary density with constant b_2 gives c -> c + b_2. It cancels the defect only by making the total coefficient zero, as for the further area term of the Adler-Zee paragraph (m3).
   - If b_2 depends on the value of omega, the term falls in the item-270 class.
   - Both statements hold in the setting, and under the local expansion, of the defect paragraph (m5).
5. **Bearing on c_ent = c_T (identification by form; F-gated, D3).** With the field-equation stress, c delta A_G divides between the term with xi^nu and the area term. That division fixes, by the form of the terms, the area coefficient that the Adler-Zee paragraph compares with c_T (M2).

Problem B stays OPEN. Nothing here supplies the compensating first-order contribution.

## Target and status

Unchanged from r1, and re-confirmed by the gatekeeper in review-r1:
- **Problem B:** Status OPEN, Priority CRITICAL PATH, Completion PROGRAMME CONDITIONAL. Source: appH sec:status-B; ch17 agrees.
- **Original target:** derive delta S_D = 0 at fixed volume for allowed variations of the tensor block from the microscopic dynamics, with the area term tied to the emergent metric.
- **Dependencies:**
  - ass:dictionary (A) gates DERIVED;
  - F gates the coefficient (D3);
  - E gates the Lorentzian reading.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED.

## Source reading

Digest + targeted reads. No definition, assumption, scope or status changes, so no full scan is required.

The author has committed since r1 (HEAD ac7fd36). I re-hashed the live PREs before building, and both match the pins:
- appH 0c35d10d88c5e190873abade5bc910a733bcd4ea / 1594128;
- bib 2773ecfe179dcf7de3884ed17a9f6cba53962bec / 45195.

Read in full for r2:
- review-r1.md;
- the payload sources;
- the appH paragraph titles at L3777, L3834 and L3887;
- the Adler-Zee split, L3925-3962, to check the pointers in snippets (e), (f) and (g);
- the V3 and V4 sections of verify_285.py.

No unreadable files.

## Research and reasoning

There is no new derivation. See "Research and reasoning" in proposal-r1 and the gatekeeper's independent re-derivations 1-6 in review-r1.

Before applying each snippet I checked it for concrete errors:
- **(a), (e) "the term with \(\xi^\nu\)".** This matches live L3793 and removes the clash with the curvature coupling xi. No error.
- **(b) Bisognano-Wichmann.** The theorem identifies the modular operator with the boost; the canonical density is its formal form. Since R = 0 on flat space, the state, the algebra and T^can are all independent of xi. For decaying fields the transverse derivatives integrate to zero, by translation invariance of the half-space in x^2 and x^3. No error.
- **(c) "general regions in spacetime dimension three and higher".** Supported by the ABCH abstract. No error.
- **(d) M1 wording.** "background metric of this comparison" refers to the flat metric named at the start of the paragraph ("on flat space"). No error.
- **(e) Pointer to the Adler-Zee paragraph.** The title at live L3887 is "...and the Adler--Zee split of the induced coefficient". That paragraph compares the area coefficient c_A with c_T (L3925, L3946), so "the area coefficient compared with \(c_T\)" is accurate. No error.
- **(f) "the further area term of the paragraph on the Adler--Zee split".** Live L3955 reads "a further area term ...", and L3964-3967 is the constant-coefficient statement. No error.
- **(g) "the paragraph on the \(\LUV^2\) defect as a first-law term".** This shortens the live L3777 title ("The \(\LUV^2\) defect about nonconstant backgrounds as a first-law term, and three terms that do not balance it"). The phrase "as a first-law term" occurs in no other appH paragraph title, so the pointer resolves uniquely. Payload paragraph 3 uses the longer form for the same paragraph. The difference is stylistic, not an error, so the snippet is applied verbatim.

Conclusion: no snippet contains a concrete error, and all are applied verbatim.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Lemma G with its hypotheses | established (exact; V1/V2) |
| 2 | A decomposition of h adds nothing to dS_D | established (linearity) |
| 3 | H = 2 pi int x T^xi_00 + 2 pi xi oint phi^2 (flat half-space, free scalar) | established, given BW in canonical-density form; V5 identity exact |
| 3' | The boundary term placed in H_area of eq:HD-boost | identification by form only (M1) |
| 4 | <phi^2> = O(L_UV^2), with a constant part for a background-tied regulator | standard counting (input); the 1+1 lattice run is an illustration only |
| 5 | First candidate (L3799-3803) is consistent with the HN/ABCH boundary terms | conditional (on its own local-expansion hypothesis) |
| 6 | Isotropic b_2: c -> c + b_2 (already L3964-3967), or the item-270 class | conditional (setting and local expansion of the defect paragraph) |
| 7 | The boundary term as the modular counterpart of the contact term; the division fixes the area coefficient compared with c_T | identification by form (F-gated, D3) |
| 8 | NAMCG boundary operators; normal-dependent terms; tensor and connection blocks | unresolved |

## Proposed changes

**File: chapters/appH-microscopic-proofs.tex.** Pure insertion immediately before the unique anchor `\paragraph{Replica insertion identity (conditional; not closure).}` (PRE L4814, count 1). Nothing is replaced.
- PRE: 0c35d10d88c5e190873abade5bc910a733bcd4ea / 1594128 B.
- INS: a02c7a664e59e367001388b7587113265c30ce82 / 6149 B (68 CRLF).
- POST: 4229cd7b8fd9b746a8eed2227b22d63335d5c71e / 1600277 B. The payload sits at POST L4814-4881 and the anchor at POST L4882.
- No new labels.
- References: eq:first-law and eq:HD-boost (ch06), eq:Smatrix (ch03), ass:EE. Each is defined once (checked in review-r1).
- Citations: HerzogNishioka2016 (already in the bib) and AriasBlancoCasiniHuerta2017 (new).

Changes against r1, all verbatim from review-r1 "Corrected snippet":

| Snippet | Finding | Paragraph | Change |
|---|---|---|---|
| (a) | m2 | 1 | "the term with \(\xi^\nu\)" |
| (b) | m1 | 2 | BW identifies H with the boost generator, written in canonical form; the state, the algebra and T^can are xi-independent; the transverse derivatives integrate to zero |
| (c) | m4 | 2 | "general regions in spacetime dimension three and higher" |
| (d) | M1 | 2 | "Read by the form of the terms, ..."; "the operators of eq:Smatrix carry no independent xi"; "background metric of this comparison"; "varies with that background metric" |
| (e) | M2 + m2 | 3 | the division sentence is extended with the tiered pointer to c_T; the final sentence "What such a term changes ..." is deleted |
| (f) | m3 | 3 | "would cancel the defect only by making that total coefficient zero, as for the further area term of the paragraph on the Adler--Zee split" |
| (g) | m5 | closer | the c and b_2 statements are scoped to the setting and the local expansion of the defect paragraph |

Line breaks were reflowed to at most 115 characters, never breaking inside inline math. `make_payload_r2.py` asserts that the r2 source equals r1 plus the snippets, token for token.

```latex
\paragraph{Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring backgrounds (derivation within the class; bounded obstruction; not closure).}
Let the algebra of \(D\) be generated by finitely many canonical pairs
\(r=(x_1,\dots,x_n,p_1,\dots,p_n)\) with \([r_i,r_j]=\mathrm iJ_{ij}\), and let \(\rho_D(\lambda)\) be a
differentiable family of Gaussian states with mean \(\bar r(\lambda)\) and covariance
\(\Gamma_{ij}=\tfrac12\langle\{r_i-\bar r_i,r_j-\bar r_j\}\rangle\) that is faithful at \(\lambda=0\), that is,
whose symplectic eigenvalues there satisfy \(\nu_k>\tfrac12\). With \(\Gamma(0)=S(\nu\oplus\nu)S^{\mathrm T}\) and
\(S\) symplectic, the reference modular Hamiltonian is
\(H_D^{(0)}=\tfrac12(r-\bar r)^{\mathrm T}h\,(r-\bar r)+\mathrm{const}\), and
\[
  h=S^{-\mathrm T}(\epsilon\oplus\epsilon)S^{-1},\qquad \epsilon_k=2\operatorname{arccoth}(2\nu_k),\qquad
  \frac{\mathrm dS_D}{\mathrm d\lambda}\Big|_{\lambda=0}
  =\frac12\operatorname{Tr}\Bigl(h\,\frac{\mathrm d\Gamma}{\mathrm d\lambda}\Big|_{\lambda=0}\Bigr),
\]
independently of the change of the mean: \(S_D=\sum_ks(\nu_k)\) with \(s'(\nu_k)=\epsilon_k\), and
\(\langle H_D^{(0)}\rangle\) changes at first order only through \(\Gamma\). This is the fixed-algebra identity of
the ledger for Gaussian families (checked numerically on random faithful states with up to eight modes and on the
vacua of harmonic chains under changes of the mass and of local mass and stiffness profiles). A decomposition
\(h=h_1+h_2\), for instance into a part of the form of the term with \(\xi^\nu\) of Equation~\eqref{eq:first-law}
and a part localised at \(\partial D\), splits \(\mathrm dS_D\) into
\(\tfrac12\operatorname{Tr}(h_1\,\mathrm d\Gamma)\) and \(\tfrac12\operatorname{Tr}(h_2\,\mathrm d\Gamma)\) and
adds nothing to it.

For a free scalar \(\phi\) of mass \(m\) on flat space and the half-space \(x^1>0\), the Bisognano--Wichmann
theorem identifies \(H_D^{(0)}\) with \(2\pi\) times the boost generator, written in canonical form as the integral
of \(x^1T^{\mathrm{can}}_{00}\); the coupling \(\xi R\phi^2\) vanishes on flat space, so neither the state nor the
algebra, nor this canonical tensor, depends on \(\xi\). The tensor of the coupling \(\xi R\phi^2\) on flat space is
\(T^{\xi}_{00}=T^{\mathrm{can}}_{00}-\xi\nabla^2\phi^2\), and
\(\int_0^\infty x\,\partial_x^2(\phi^2)\,\mathrm dx=\phi^2|_{x=0}\) for fields that decay, while the transverse
derivatives integrate to zero, so
\[
  H_D^{(0)}=2\pi\int_{x^1>0}x^1\,T^{\xi}_{00}\,\mathrm d^3x+2\pi\xi\int_{x^1=0}\phi^2\,\mathrm d^2x ,
\]
the boundary term of the modular Hamiltonian discussed in~\cite{HerzogNishioka2016}; for general regions in
spacetime dimension three and higher, the local terms of the modular Hamiltonian cannot be formed from the stress
tensor alone~\cite{AriasBlancoCasiniHuerta2017}. Read by the form of the terms, with \(T^{\xi}\) in the place of
\(T^{\mathrm{op}}_{\mu\nu}\), the boundary term belongs to \(H_{\mathrm{area}}\) in Equation~\eqref{eq:HD-boost};
the operators of Equation~\eqref{eq:Smatrix} carry no independent \(\xi\). Its expectation is of order \(\LUV^2\)
per unit area, with a part of that order that is constant for a regulator tied to the background metric of this
comparison, so on a fixed region its first-order change along changes of the mass or of the coupling is of lower
order (in a harmonic chain of 80 sites at \(m=0.1\), the derivative of \(\langle\phi^2\rangle\) at the cut with
respect to \(\ln m^2\) is within one per cent of the value \(-1/(4\pi)\) of the continuum in two dimensions). When
the region varies with that background metric, the part of order \(\LUV^2\) of its change is
\(2\pi\xi\langle\phi^2\rangle\,\delta A\), a multiple of the change of the area, with the coefficient opposite to
that of the contact \(-2\pi\xi A\langle\phi^2\rangle\) in the paragraph on replica prescriptions against published
contact-term treatments.

The boundary terms therefore do not contradict the first candidate of the paragraph on the \(\LUV^2\) defect about
nonconstant backgrounds as a first-law term: under the local expansion the part of order \(\LUV^2\) of \(S_D\) for
the vacua of neighbouring backgrounds is \(c\,A_G(\partial D)\), a boundary term of \(H_D^{(0)}\) is a summand of
\(\delta\langle H_D^{(0)}\rangle\) and of \(c\,\delta A_G(\partial D)\), and only the division of that change
between the term with \(\xi^\nu\) and the area term depends on the choice of the stress; with the stress of the
field equation, that division fixes, by the form of the terms, the area coefficient compared with \(c_T\) in the
paragraph on the Adler--Zee split of the induced coefficient. Were a boundary term
\(\int_{\partial D}b\,\mathrm dA_G\) whose expectation at order \(\LUV^2\) is a constant \(b_2\) a contribution in
addition to \(c\,A_G(\partial D)\), it would change the coefficient of the defect from \(c\) to \(c+b_2\) and would
cancel the defect only by making that total coefficient zero, as for the further area term of the paragraph on the
Adler--Zee split; if \(b_2\) is a smooth function of the value of \(\omega\), the term is of the form treated in
the paragraph on configuration-dependent area coefficients.

These statements are exact for finitely many modes and faithful Gaussian states; those on \(c\) and \(b_2\) are for
the setting and the local expansion of the paragraph on the \(\LUV^2\) defect as a first-law term; and they use the
Bisognano--Wichmann theorem for the free scalar on flat space and the half-space; the order counting in \(\LUV\) is
the standard one for the free scalar. Boundary terms whose coefficients depend on the normal or the extrinsic
geometry of \(\partial D\), and boundary terms from the tensor and connection blocks, are not covered. They do not
compute the boundary terms of the modular Hamiltonian of the fluctuations of Equation~\eqref{eq:Smatrix}, do not
supply a further first-order contribution that cancels the defect, and do not
derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**File: bib/namcg.bib.** Unchanged from r1. Append after the final `}\r\n`:
- PRE: 2773ecfe179dcf7de3884ed17a9f6cba53962bec / 45195.
- INS: b8227adb89a60b447dbdc0302b671085cb5176be / 416.
- POST: 9990907df1522911e2f183348a5952bd762ed188 / 45613.

```bibtex
@article{AriasBlancoCasiniHuerta2017,
  author  = {Arias, Raul and Blanco, David and Casini, Horacio and Huerta, Marina},
  title   = {Local temperatures and local terms in modular {Hamiltonians}},
  journal = {Physical Review D},
  volume  = {95},
  number  = {6},
  pages   = {065005},
  year    = {2017},
  doi     = {10.1103/PhysRevD.95.065005},
  eprint  = {1611.08517},
  archivePrefix = {arXiv}
}
```

**Stale passages elsewhere.** None.

## Verification scripts

All files are in `proposals/285-b-neighbouring-vacua/`. Run every command from the repository root.

| file | sha1 |
|---|---|
| review-r1.md (pinned) | e849d0a44181f8290c3cfe56ca5f38c728414504 |
| payload_src_r1.tex (pinned) | bee5af7e64cbe78a090d6db11aff0c8de4da5c0e |
| payload_src_r2.tex | b738ca8765cb1ce1da184e4a2c76c267a7161215 |
| make_payload_r2.py | 99168da333687a6f0f0dcdfccc54e2391e792904 |
| make_payload_r2.out | 109ea4e1c85eb7761e230ae6f3cb2c0bfeb48944 |
| payload_r2.crlf.tex (INS) | a02c7a664e59e367001388b7587113265c30ce82 |
| bib_entry_r1.bib | 9d19ba06f660a24bce1549ec87e970262b46ee88 |
| appH-microscopic-proofs-spliced-r2.tex | 4229cd7b8fd9b746a8eed2227b22d63335d5c71e |
| namcg-spliced-r2.bib | 9990907df1522911e2f183348a5952bd762ed188 |
| cert-r2.log | 4fbacf77afa940bea514a151109643fb58a3c621 |
| verify_285.py (r2, m6 fixed) | 4b17421dfb47414d991f92eec068ed5bd7783542 |
| verify_285.out (r2) | 6bd2c06700cb943263d50e0f56fd8772698ab043 |
| verify_285_r1.py (byte copy of the r1 script, made before editing) | f33fd50d098d4272706f6fafe7232fd548610d40 |
| verify_285_r1.out (byte copy of the r1 output) | 7f5307cfed6d8b211902d4e33e1ed815707529b1 |

**The m6 fix in `verify_285.py`.**
- **Docstrings.** The V4 docstring now describes what the script actually implements:
  - (a) the exact discrete improvement identity, with its tooth;
  - (b) the first-order change of <phi_0^2> along 80-site chain vacua, as an illustration only that does not test the 4D L_UV^2 counting.

  It also states that no lattice BW kernel is constructed. The V3 docstring is updated in the same way.
- **V3 check.** The tautological V3 assertion (hard-coded `dK_ref = 0.0` and `S_of(G0)-S_of(G0)`) is replaced. The check now evaluates <K_ref>(s) = (1/2)Tr(h(G0 + s^2 a a^T)) numerically and asserts:
  - the central-difference first derivative is ~0 (relative tolerance 1e-9);
  - the second derivative equals a^T h a (relative tolerance 1e-5);
  - a^T h a > 0.

  Entropy invariance under the shift is stated as holding by construction (unitary displacement), not as tested.
- **Other output unchanged.** V3 draws no new random numbers, so the V1, V2, V4 and V5 output is byte-identical to r1. The CR-normalised diff of verify_285.out shows only the V3 line.

**Reproduction pack.**

1. `python proposals/285-b-neighbouring-vacua/verify_285.py`
   - 14 PASS lines, final line `ALL 285 CHECKS PASSED`.
   - V1, V2, V4 and V5 are as in r1.
   - New V3 line: `PASS V3 first-order <K_ref> change under a mean shift vanishes (FD); second order = a^T h a > 0  dK=0.0e+00, d2K=7.016131e+01, a^T h a=7.016131e+01; uncentred change 8.931e+01`
2. `python proposals/285-b-neighbouring-vacua/make_payload_r2.py`. Expected output:
   - `snippet a/b1/b2/c/d1/d2/d3/e1/f/g applied (old once, new verbatim from review)` and `snippet e2 applied (final sentence deleted once)`.
   - `payload_src_r2.tex == payload_src_r1.tex + snippets (a)-(g), up to line breaks: OK`.
   - `CTRL-FIRED snippet-verbatim` (positive control: dropping one word from snippet (d) is detected).
   - `payload guards: CLEAN`, plus the 23 kit `CTRL-FIRED` lines.
   - `backslash-survival: CLEAN` and `CTRL-FIRED backslash-survival`.
   - `status-vocabulary: [b'PROGRAMME CONDITIONAL']` and `CTRL-FIRED status-vocabulary`.
   - `PRE   sha1 0c35d10d88c5e190873abade5bc910a733bcd4ea  1594128 B`
   - `INS   sha1 a02c7a664e59e367001388b7587113265c30ce82  6149 B  CRLF=68`
   - `POST  sha1 4229cd7b8fd9b746a8eed2227b22d63335d5c71e  1600277 B`
   - `anchor PRE line 4814, POST line 4882` and `POST slice check: OK`.
   - `BIB INS  sha1 b8227adb89a60b447dbdc0302b671085cb5176be 416 B`
   - `BIB POST sha1 9990907df1522911e2f183348a5952bd762ed188 45613 B`
   - POST is PRE[:i] + INS + PRE[i:] at the anchor offset (asserted in the script), so its length is 1594128 + 6149 = 1600277.
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/285-b-neighbouring-vacua/appH-microscopic-proofs-spliced-r2.tex bib/namcg.bib=proposals/285-b-neighbouring-vacua/namcg-spliced-r2.bib --probe "Boundary terms of the reference modular Hamiltonian" --probe "Local temperatures and local terms" --probe "Read by the form of the terms"`. Result (cert-r2.log):
   - `rc=[0, 0, 0, 0]`;
   - undefined citations 0, undefined references 0, multiply defined 0;
   - bibtex warnings 0;
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
   - 651 pages; all three probes = 1;
   - diff --check rc=0, with the control FIRED;
   - scratch trees removed;
   - `CERT PASS`.
4. citecheck: as in r1, `AriasBlancoCasiniHuerta2017 VERIFIED doi ok; arxiv ok`. The entry is unchanged.

## Decisions Taken

- **All seven snippets applied verbatim.** None contains a concrete error (see Research and reasoning). The shortened paragraph pointer in (g) resolves uniquely and is kept as written.
- **Reflow only.** The r2 source is reflowed to the existing line-width convention. The generator enforces token equality with r1 plus the snippets, so the reflow cannot carry a wording change.
- **m6: script edited in place.** The script is tracked and named in r1, so I edited it in place. Its r1 bytes are kept as `verify_285_r1.py` and `verify_285_r1.out` (pinned-file supersession).
- **Unchanged from r1:** the insertion site, the bib entry, and the decision not to correct L3799-3803.

## Milestone assessment

Routine. This round revises the wording of a verification and a bounded conditional sharpening. It is not a breakthrough and not M3.

## Status-label recommendation

The critical-path set (ch17 and the problem-ledger appendix) is A, B, C, D1, E, F, G-derived and N. No label is affected. B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

Unchanged from r1, and aligned with review-r1's ranked relaxations. Ranked derivation-first:
1. Compute the boundary operators of K_ref for the fluctuations of eq:Smatrix on the matrix-defined G, especially the second-derivative improvement terms t^{ij} d_i d_j phi^2. These give a normal-dependent term oint t^{nn} phi^2, which lies outside the isotropic 270 class. The computation is within the core and is not A-gated.
2. Restate on G the edge and contact boundary terms of the tensor and connection blocks (Kabat / Donnelly-Wall type). These feed c_ent = c_T and are F-coupled.
3. ABCH extrinsic-geometry local terms for curved boundaries of small balls.
4. Interacting or non-Gaussian corrections to K_ref, and non-pointwise terms.
5. Bottom of the list: failure of the local expansion, and further isotropic boundary operators. Both lead to the same no-go.

The original target still needs the compensating first-order contribution, or the H4 field equation together with c_ent = c_T, derived from the microscopic action without ass:dictionary.

## Special instructions for the gatekeeper

- Re-run `make_payload_r2.py`. It re-applies your snippets from the sha1-pinned review-r1.md and checks the r2 source token for token, so any wording drift fails the assertion.
- Re-check that the H_area placement and the c_T link are now tiered "by the form of the terms", and that the c / b_2 statements are scoped to the defect paragraph's setting. Check also that no sentence reads any of them as a result about the emergent metric.
- The V3 replacement in `verify_285.py` is a genuine numerical check (finite-difference first and second derivatives). It does not derive mean-independence, which is analytic (review-r1 re-derivation 1).
