ACCEPT WITH REQUIRED REVISIONS | none | none
VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

(Split review: pass 1 math journal at out-gk136-math-journal.txt; passes 2+3 below, saved by the orchestrator.)

## Verdict
The central result holds and the reproduction pack reproduces. The pass-1 findings M1, M2 (major) and m1-m4 (minor) are payload wording issues that must be corrected in r2 before a bare ACCEPT. Pass 2 found nothing blocking.

## Findings
### Pass 1 (math), carried with smallest corrections
- **M1 (major)** "Consequence for the area term", first sentence: the payload never says which deformation eps links c_n - n c_1 to R(n), and reads as if (n-1)/(4n) were the only nonlinear part (the flat-cone term (1/12)(1/n - n) is nonlinear too). Replace with: "For a deformation \(\varepsilon\) that changes \(A_G(\Sigma)\) at fixed tip data, \(c_n-nc_1\) is proportional to \(R(n)\), and the tip adds to the flat-cone term the term \((n-1)/(4n)\), which is not linear in \(n\) and is not a change of variables."
- **M2 (major)** "now with neither a branch nor a tip-data dependence" and the scope sentence: tip-data independence holds only at proper times large compared with the tip cell; by eq:LUV-def s_min = LUV^{-2} is comparable with one Fock cell. Write "now with no branch dependence and, at proper times large compared with the tip cell, no tip-data dependence", and add to the scope: "for \(\LUV\sim\Theta^{-1/2}\) of Equation~\eqref{eq:LUV-def} the proper-time limit is comparable with the tip cell, and that regime is not treated." Supported by my mutation: once the exact zero mode is removed, tip data moves the constant by ~1e-2 at the tested windows.
- **m1 (minor)** "the matrix coordinates generate the algebra of the cover, so" is a defining choice. Write "In this replica the matrix coordinates generate the algebra of the cover, so ...".
- **m2 (minor)** "\(c_A^{\mathrm{sm}}=-N_{\mathrm{tot}}/12\)" misnames the smooth replica. Write "has the area coefficient \(-N_{\mathrm{tot}}/12\), the value of \(c_A^{\mathrm{sm}}\) of the paragraph on the smooth first-order cone".
- **m3 (minor)** scope: add "with the sum over \(\ell\) taken as for the commutative cone".
- **m4 (minor)** "A commutator is traceless, so \(\operatorname{Tr}(\Box\phi)=0\)" -> "For finitely supported \(\phi\), \(\operatorname{Tr}(\Box\phi)=0\) ...".
- **n1 (nit)** state "at \(N=\infty\)" in the first paragraph (makes F4 inapplicability visible).
- **n2 (nit)** give the tolerance for Friedrichs values at l=1,2: "to \(1.2\times10^{-3}\)".

### Pass 2 (repro): no blocking or major findings
- Default `python verify_136.py`: 9m22s, ALL PASS; after CR stripping byte-identical to verify_136.out.
- Off-default `--K 20000 --seed 7` (4m18s): ALL PASS. Max C1 deviation 1.4e-4 (n=1.5; payload claims 2e-4); max tip-data shift 2.2e-4 (payload claims 3e-4); D, E constants agree with defaults to ~1e-4; E2 ratios 4.00-4.57.
- Own mutation (scratchpad copy, phantom link below m=0 in the l=0 chain, `d[0] += lam[0]**2`, reduced K=12000): C1 FAIL at every sampled n (b ~ 0.086-0.105 vs 0.1875-0.333), C2 FAIL (tip shifts up to 1.6e-2), C4 FAIL (slope 0.039 vs 0.25); D, E still PASS as expected. Section C agreement depends on the exact zero mode; n<1 failures reflect a slow crossover over the tested windows, supporting the M2 scoping.
- Hashes and hygiene: live appH PRE d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8 (911946 B); bib 144d0d9b... unchanged; insert-r1.tex 619b5978082702e7cd2ffa0ab766beee5291ef23, 5384 B, 19 CRLF, no BOM, ASCII, no control bytes, no bare LF/CR, ends CRLF; POST d1b4e0fc14a06af5cedba751f10b4083e0640cab, 917330 B. Anchor `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}` occurs once in chapters/ (appH L548). POST = pre[:j]+ins+pre[j:] exactly (+5384 B), no triple blank line at the join.
- Cert spot-check (cert-136-r1.txt): appH and bib hashes equal POST and bib pin; all rc 0; 0 undefined, 0 multiply defined, 0 bibtex warnings; only the 1.215pt baseline box; both pdftotext probes 1 hit. Not recompiled; cert covers r1 bytes only.
- Terminology "the less singular one for n > 1" matches appH L323 usage. No finding.

## Required for r2
- [ ] New filenames: insert-r2.tex, payload_src_r2.tex, appH-spliced-136-r2.tex; keep all r1 files byte-intact.
- [ ] Canonical splice replace(anchor, payload + anchor, 1) at the single anchor above; re-pin PRE as live appH sha1 at r2 time (expected d73c83ee... unless another integration lands); compute POST independently. Re-run hygiene guards and injected controls on the r2 bytes.
- [ ] Out-of-repo compile cert on the r2 bytes: pdflatex, bibtex, pdflatex, pdflatex; 0 undefined, 0 multiply defined; no Overfull \hbox above 2pt beyond the 1.22pt baseline box; PDF probe for the new M2 scope sentence.
- [ ] Byte diff insert-r1 -> insert-r2 showing only M1, M2 (both places), m1-m4 and, if adopted, n1, n2.
- [ ] verify_136.py need not change (no numerical claim changes). If n2 is adopted, 1.2e-3 must match the D1 tolerance in verify_136.out (max D1 deviation there 1.17e-3).

## Classification of claims
Problem B ledger label (appH L159-160), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- Exact for every lambda_m: sector Jacobi form; l=0 graph Laplacian with no link below m=0; coupling zero at l=0 and +-(delta_m - delta_{m+l}) for l != 0; Tr(Box phi)=0 for finitely supported phi, constant an exact zero mode.
- Derived in the Poisson limit: zero flux selects phi -> const; signed index mu=(1-n)/(2n); tip term (n-1)/(4n), analytic in n.
- Conditional: R(n), c_A=-N_tot/12, shift -(N_s+2)/4, gap (14-N_s)/4, kappa_X-independence at first order; under block class, n_D=0, one loop, alpha=1, the LUV^2 term, s >> tip cell, inherited l-sum, Friedrichs in the limit-circle l=1 sector (numerical).
- Numerical only: tip-data independence, Friedrichs values at |l|=1,2, doublet constants at sampled n.
- Bounded negative: under these hypotheses the algebra-regulated tip does not supply -4kappa_X; G_A=G_T only for N_s=14 (a condition on content, not a prediction).
- Status: no label change, no milestone, not a breakthrough. Spacetime stays emergent. Problem B remains OPEN.

## Open avenues (ranked, derivation-first)
1. Show that Tr rho_D^n of the matrix state is this replica (turns the trace-selected branch from a choice into a derivation; gating step for B).
2. Regime with cutoff comparable with the tip cell (LUV ~ Theta^{-1/2}): Moyal and finite-cell corrections at the tip could supply -4kappa_X (the hypothesis M2 says is untreated).
3. Dirac sector (n_D > 0): L329 condition N_s + 4n_D = 14; spin term at the tip may give a kappa_X-dependent contribution.
4. A first-order coupling of rho^2 X to c_n beyond the block class (e.g. non-diagonal [x1,x2]); here it first enters at O((n-1)^2).
5. Edge modes and the matrix-integral measure as non-commutator tip terms (mutation and T1 show such terms move the constant).

## Scan statement
Digest plus targeted reads; not a full scan. Ordinal 62 is not a full-scan ordinal (next 63); the package changes no definition, assumption, scope or status passage. DIGEST CURRENT. Working-tree appH matched PRE d73c83ee... before and after the review. Repro outputs and the mutated script are in the gatekeeper's session scratchpad (gk136r: default.out, off.out, mut.out, verify_mut_tiplink.py). No repository files written; no processes left running.
