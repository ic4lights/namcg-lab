# Proposal 136-b-ncone-replica, round 2

## Result

Round 2 applies the r1 review findings M1, M2 (both places), m1, m2, m3, m4 and the nits n1, n2, using the exact corrections the review gives. It changes no mathematics, no numerical claim and no script. The r1 result stands, narrowed as the review requires:

- **The replica.** The replica is built from the matrix algebra for the transverse factor of the Poisson-limit block class at N = infinity (n1). It is the weighted shift X|m+1> = lambda_m|m>, with lambda_m^2 = ((n+1)(m+c))^{2/(n+1)}. In the Poisson limit this is the cone of angle 2 pi n carried by Theta.
- **The choice of replica.** That the matrix coordinates generate the algebra of the cover is a defining choice of this replica, not a derived property (m1). I withdraw the r1 prose claim "the only replica of that kind"; it was never in the payload.
- **Exact facts (any lambda_m).**
  - The sector Jacobi form.
  - The l = 0 graph Laplacian with no link below m = 0.
  - The coupling vanishes at l = 0 and equals ±(delta_m - delta_{m+l}) on a^1 ± i a^2.
  - For finitely supported phi, Tr(Box phi) = 0 (m4).
- **Derived in the Poisson limit.**
  - Zero flux selects phi -> const, with signed index mu = (1-n)/(2n).
  - The tip term is -mu/2 = (n-1)/(4n), analytic in n.
  - R(n) = (1/12)(1/n - n) + (n-1)/(4n) + O((n-1)^2).
- **What links c_n - n c_1 to R(n) (M1).** The link holds for a deformation eps that changes A_G(Sigma) at fixed tip data. The tip adds (n-1)/(4n) to the flat-cone term, which is itself nonlinear in n. The added term is not linear in n and is not a change of variables.
- **Area coefficient (m2, M2).** The area coefficient is -N_tot/12, the value of c_A^sm of the smooth first-order-cone paragraph. It has no branch dependence. It has no tip-data dependence only at proper times large compared with the tip cell. The regime Lambda_UV ~ Theta^{-1/2} of eq:LUV-def, where the proper-time limit is comparable with the tip cell, is not treated.
- **Bounded negative.** The tip shift relative to the fixed-state replica is -(N_s+2)/4, which does not depend on kappa_X. In this class -4 kappa_X is not supplied, and G_A = G_T holds only for N_s = 14 (n_D = 0).
- **Numerical support.** The Friedrichs values at |l| = 1, 2 are met to 1.2x10^{-3} (n2; verify_136.out D1 maximum deviation 1.17x10^{-3}, at l = 2, n = 1.5).

Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. Classification: a conditional sub-lemma plus a bounded negative. It is not a breakthrough.

## Target and status

Unchanged from r1:
- Problem B (appH `sec:status-B`, L159-160) reads, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L121-123 says "CRITICAL PATH; OPEN"; there is no discrepancy.
- The full-GR critical-path set (ch17 and appH) is A, B, C, D1, E, F, G-derived and N.
- Original target: fixed-volume stationarity delta S_D = 0 from the microscopic dynamics, and the area term with its relation to the emergent metric, without presupposing it.
- Dependencies are as in r1: ass:emergent-op as in the Poisson-limit paragraphs; state selection (Tr rho_D^n) partly belongs to D; ass:dictionary is not invoked.
- Classification: PROGRAMME-CONDITIONAL sub-lemma.

## Source reading

Digest + targeted reads; not a full scan. `python scripts/make_digest.py --check` printed DIGEST CURRENT. I read in full:
- review-r1.md;
- out-gk136-math-journal.txt;
- proposal-r1.md;
- payload_src_r1.tex / insert-r1.tex;
- make_136.py and verify_136.out.

Targeted reads:
- ch03 L117-122 (`eq:LUV-def`: Lambda_UV ~ Theta^{-1/2}; the label is defined once, in ch03-matrix-action.tex L119);
- appH L215-221 (definition of c_n through eps);
- appH L262-268 (A_G(Sigma) notation);
- the item-135 c_n passages.

No files were unreadable. The payload changes no definition, assumption, scope or status passage.

## Research and reasoning

No new mathematics; see proposal-r1.md "Research and reasoning" for the full derivation. The gatekeeper re-derived parts (a)-(g) in pass 1 (journal). The r2 edits are wording corrections. The reasoning behind each:

- **M1.** In the preceding paragraph (appH L215-221), c_n = d_eps ln Z_n is defined for a general deformation eps. The heat-trace constant R(n) enters c_n - n c_1 only through deformations that change A_G(Sigma) while holding the tip data fixed. With the tip data fixed, the dependence of the transverse trace on eps factorises through A_G(Sigma) times R(n), as in L262.
  The r1 sentence also read as if (n-1)/(4n) were the only nonlinear part. The flat-cone term (1/12)(1/n - n) is nonlinear too. The new sentence says the tip *adds* (n-1)/(4n) to it.
- **M2.** Tip-data independence (C2) was measured only at s in [100, 3000], far above the tip cell. By eq:LUV-def, s_min = Lambda_UV^{-2} ~ Theta, which is one Fock cell. The review's mutation shows that, without the exact zero mode, tip data move the constant by about 1e-2. The claim is therefore scoped to s >> tip cell, and the cell-scale regime is named as untreated.
- **m1.** The phrase "the matrix coordinates generate the algebra of the cover" defines which replica is built. Prefixing "In this replica" marks it as a definition.
- **m2.** c_A^sm names the smooth replica of L313-316. The algebra replica has the same value; it is not the same object.
- **m3.** The sum over l uses the zeta regularisation of the commutative cone (L259-262). That is inherited, and the payload now says so.
- **m4.** Tr(Box phi) = 0 needs phi to be trace class with the trace cyclic. Finitely supported phi suffice, and the identity is used only there (A2). The truncated chain is handled by A4.
- **n1.** "At N = infinity" makes visible that the adversary's finite-N objection (F4) does not apply.
- **n2.** In verify_136.out D1, the largest |b - pred| is 1.17e-3, at l = 2, n = 1.5 (-0.42302 vs -0.42185). The next largest is 9.8e-4, at l = 1, n = 1.5. So "to 1.2x10^{-3}" is a correct upper bound on the shipped default run.

Literature: unchanged from r1; no new citations.

## Claim classification

As the review states, verbatim in substance:

- **Established, exact for every lambda_m:**
  - the sector Jacobi form;
  - the l = 0 graph Laplacian with no link below m = 0;
  - the coupling is 0 at l = 0 and ±(delta_m - delta_{m+l}) for l != 0;
  - Tr(Box phi) = 0 for finitely supported phi, and the constant is an exact zero mode.
- **Derived in the Poisson limit:**
  - zero flux selects phi -> const;
  - mu = (1-n)/(2n);
  - the tip term (n-1)/(4n), analytic in n.
- **Conditional:**
  - R(n), c_A = -N_tot/12, the shift -(N_s+2)/4, the gap (14-N_s)/4, and kappa_X-independence at first order;
  - these hold under: the block class, n_D = 0, one loop, alpha = 1, the Lambda_UV^2 term, s >> tip cell, the inherited l-sum, and Friedrichs in the limit-circle l = 1 sector (numerical).
- **Numerical only:**
  - tip-data independence (s >> tip cell);
  - Friedrichs values at |l| = 1, 2 (to 1.2e-3);
  - doublet constants at the sampled n.
- **Bounded negative:**
  - under these hypotheses the algebra-regulated tip does not supply -4 kappa_X;
  - G_A = G_T only for N_s = 14. This is a condition on content, not a prediction.
- **Unresolved:**
  - Tr rho_D^n of the matrix state;
  - the Dirac sector;
  - the regime s ~ tip cell (Lambda_UV ~ Theta^{-1/2});
  - Moyal corrections, edge modes, and the measure;
  - the stationarity of the tensor block;
  - the map g^(0) -> g.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Anchor:** the payload is inserted immediately before the paragraph that begins
`\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
(PRE L548). The anchor prefix `\paragraph{Nearest published statements and the reduced-action charge mechanism` occurs exactly once in the live appH (count 1, verified by the generator) and once in chapters/*.tex.

**Splice:** canonical `post = pre.replace(anchor, payload + anchor, 1)`. The payload ends with CRLF CRLF, which is the same blank-line join convention as r1: the anchor's preceding blank line is kept and no triple blank line is created.

**What stays:** all existing text, including every equation. Nothing is replaced or removed.

**What is new:** one paragraph block (four paragraphs), PRE L548 -> POST L548-566. It adds no labels. Refs used: `\ref{ass:EE}` (ch06) and `\eqref{eq:LUV-def}` (ch03 L119). Both labels are defined once.

**Payload** (`insert-r2.tex`; shown with LF here; the file is CRLF):

```latex
\paragraph{Replica built from the matrix algebra and the tip regulated by the algebra (conditional; not closure).}
Keep the notation \(c_n\) of the preceding paragraph and the setting of the paragraph on the replica cone coefficient in the block class \(\Theta^{12}=1/f\), \(\Theta^{34}=1\), with \(n_D=0\), one loop, \(\alpha=1\) and the \(\LUV^2\) term. On the Fock space of the \((x^1,x^2)\) factor at \(N=\infty\) let \(X=x^1+\mathrm ix^2\) be the weighted shift \(X|m+1\rangle=\lambda_m|m\rangle\), \(\lambda_m>0\), so that \([X,X^\dagger]\) is diagonal with entries \(\delta_m=\lambda_m^2-\lambda_{m-1}^2\) (\(\lambda_{-1}=0\)). In the Poisson limit \(\lambda_m^2\) is \(r^2\) and \([X,X^\dagger]\) is \(2\Theta^{12}\), so
\[
  \lambda_m^2=\bigl((n+1)(m+c)\bigr)^{2/(n+1)}
\]
gives \(f=r^{n-1}\), the cone of angle \(2\pi n\) carried by the Poisson structure, with \(\rho\propto r^{n-1}\). Here \(c>0\) and any change of finitely many \(\lambda_m\) are data of the tip, which the algebra regulates. In this replica the matrix coordinates generate the algebra of the cover, so their contraction \(\gamma\) is regular and the cone is carried by \(\rho\), whereas in the pulled-back replica the coordinates are pulled back by the \(n\)-to-one projection and do not separate the sheets.

\emph{Exact structure.} The operator \(\Box=\sum_a[x^a,[x^a,\cdot\,]]\) preserves \(\ell\) on \(\phi=\sum_m\phi_m|m\rangle\langle m+\ell|\) and acts there as the Jacobi matrix with diagonal \(\tfrac12(\lambda_{m-1}^2+\lambda_m^2+\lambda_{m+\ell-1}^2+\lambda_{m+\ell}^2)\) and off-diagonal \(-\lambda_m\lambda_{m+\ell}\); for \(\ell=0\) this is the graph Laplacian with conductances \(\lambda_m^2\) and no link below \(m=0\). Since \([x^1,x^2]=\tfrac{\mathrm i}2[X,X^\dagger]\) is diagonal, the coupling \(2[[x^a,x^b],\cdot\,]\) of the connection operator vanishes for \(\ell=0\) and acts on \(a^1\pm\mathrm ia^2\) for \(\ell\neq0\) as multiplication by \(\pm(\delta_m-\delta_{m+\ell})\); \(a^3\), \(a^4\) and the ghosts carry \(\Box\). These statements are exact for every choice of the \(\lambda_m\).

\emph{Branch selected by the trace.} For finitely supported \(\phi\), \(\operatorname{Tr}(\Box\phi)=0\) and the \(\ell=0\) chain carries no flux into the tip. In the Poisson limit this sector is \(-\partial_m m^p\partial_m\) with \(p=2/(n+1)\), whose zero modes are \(1\) and \(m^{1-p}\) with flux \(0\) and \(1-p\); zero flux selects \(\phi\to\mathrm{const}\). In the proper distance this is the Bessel problem of index \(|n-1|/(2n)\) of the paragraph on replica prescriptions, with the solution \(\propto u^{\mu}\), \(\mu=(1-n)/(2n)\): the regular branch for \(n<1\) and the less singular one for \(n>1\), analytic in \(n\). Its constant term is \(-\mu/2=(n-1)/(4n)\), so for each bosonic component the constant of the relative transverse heat trace is
\[
  R(n)=\frac1{12}\Bigl(\frac1n-n\Bigr)+\frac{n-1}{4n}+O\bigl((n-1)^2\bigr).
\]
The chains were diagonalised with \(2\times10^4\) and \(3\times10^4\) sites at proper times large compared with the tip cell. For \(0.8\le n\le1.5\) the \(\ell=0\) constant is \((n-1)/(4n)\) to \(2\times10^{-4}\), and it changes by less than \(3\times10^{-4}\) when \(c\) or the first six \(\lambda_m\) are changed. The \(\ell=1,2\) scalar sectors take the Friedrichs values \(-\nu_\ell/2\), \(\nu_\ell=\sqrt{\ell^2+((n-1)/2)^2}/n\), to \(1.2\times10^{-3}\), also where \(\nu_1<1\). The doublet sectors follow the Poisson-limit indices \(\nu_\pm\) with \(n^2\nu_\pm^2=\ell^2\pm2\ell(n-1)+((n-1)/2)^2\); the sum \(\nu_++\nu_-\) has no term of first order in \(n-1\) for any scale of the coupling, and the chains confirm this for the scales tested. A potential at the tip, which is not a commutator, moves the \(\ell=0\) constant away from \((n-1)/(4n)\).

\emph{Consequence for the area term.} For a deformation \(\varepsilon\) that changes \(A_G(\Sigma)\) at fixed tip data, \(c_n-nc_1\) is proportional to \(R(n)\), and the tip adds to the flat-cone term the term \((n-1)/(4n)\), which is not linear in \(n\) and is not a change of variables. Per component \(-\partial_nR|_{n=1}=\tfrac16-\tfrac14=-\tfrac1{12}\), so the replica of the algebra has the area coefficient \(-N_{\mathrm{tot}}/12\), the value of \(c_A^{\mathrm{sm}}\) of the paragraph on the smooth first-order cone, now with no branch dependence and, at proper times large compared with the tip cell, no tip-data dependence. Relative to the fixed-state replica the tip term is \(-(N_s+2)/4\), a count of bosonic components that does not depend on \(\kappa_X\): the coupling that carries \(\rho^2X\) enters \(c_n\) only at order \((n-1)^2\). The term \(-4\kappa_X\) required in the paragraph on the matrix gauge realisation is therefore not produced as such, and \(G_A=G_T\) holds in this replica only for \(N_s=14\), the case \(n_D=0\) of the condition \(N_s+4n_D=14\) of the paragraph on replica prescriptions.

These statements are for the block class, the Poisson limit away from the tip, the bosonic sectors with \(n_D=0\), one loop, \(\alpha=1\), the \(\LUV^2\) term with proper times large compared with the tip cell, and the sectors \(|\ell|\le2\) checked numerically at the sampled \(n\), with the sum over \(\ell\) taken as for the commutative cone; the tip itself is treated exactly. For \(\LUV\sim\Theta^{-1/2}\) of Equation~\eqref{eq:LUV-def} the proper-time limit is comparable with the tip cell, and that regime is not treated. They do not show that \(\operatorname{Tr}\rho_D^n\) of the matrix state is this replica, and they do not treat Moyal corrections at the cutoff, the Dirac sector, edge modes or the measure of the matrix integral. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Byte diff insert-r1 -> insert-r2.** I computed a word-level diff with `difflib.SequenceMatcher` on whitespace-split tokens. Every changed token falls in one of the seven listed edits. There is no other byte change: line structure and CRLF count are unchanged at 19, and the size goes from 5384 B to 5820 B (+436 B).

| Edit | insert-r1 | insert-r2 |
|---|---|---|
| n1 | `...of the \((x^1,x^2)\) factor let \(X=...` | `...of the \((x^1,x^2)\) factor at \(N=\infty\) let \(X=...` |
| m1 | `...data of the tip, which the algebra regulates: the matrix coordinates generate the algebra of the cover, so...` | `...data of the tip, which the algebra regulates. In this replica the matrix coordinates generate the algebra of the cover, so...` |
| m4 | `A commutator is traceless, so \(\operatorname{Tr}(\Box\phi)=0\) and the...` | `For finitely supported \(\phi\), \(\operatorname{Tr}(\Box\phi)=0\) and the...` |
| n2 | `...\(\nu_\ell=\sqrt{\ell^2+((n-1)/2)^2}/n\), also where \(\nu_1<1\).` | `...\(\nu_\ell=\sqrt{\ell^2+((n-1)/2)^2}/n\), to \(1.2\times10^{-3}\), also where \(\nu_1<1\).` |
| M1 | `The tip therefore supplies a cone-only contribution to \(c_n-nc_1\) that is not linear in \(n\), the term \((n-1)/(4n)\), and it is not a change of variables.` | `For a deformation \(\varepsilon\) that changes \(A_G(\Sigma)\) at fixed tip data, \(c_n-nc_1\) is proportional to \(R(n)\), and the tip adds to the flat-cone term the term \((n-1)/(4n)\), which is not linear in \(n\) and is not a change of variables.` |
| m2 + M2 (place 1) | `...has the area coefficient \(c_A^{\mathrm{sm}}=-N_{\mathrm{tot}}/12\) of the paragraph on the smooth first-order cone, now with neither a branch nor a tip-data dependence.` | `...has the area coefficient \(-N_{\mathrm{tot}}/12\), the value of \(c_A^{\mathrm{sm}}\) of the paragraph on the smooth first-order cone, now with no branch dependence and, at proper times large compared with the tip cell, no tip-data dependence.` |
| m3 + M2 (place 2) | `...checked numerically at the sampled \(n\); the tip itself is treated exactly.` | `...checked numerically at the sampled \(n\), with the sum over \(\ell\) taken as for the commutative cone; the tip itself is treated exactly. For \(\LUV\sim\Theta^{-1/2}\) of Equation~\eqref{eq:LUV-def} the proper-time limit is comparable with the tip cell, and that regime is not treated.` |

Raw difflib opcode output (tokens):

```
insert -[] +[ at \(N=\infty\)]
replace -[regulates:] +[regulates. In this replica]
replace -[A] +[For]
replace -[commutator] +[finitely]
replace -[is] +[supported]
replace -[traceless, so] +[\(\phi\),]
insert -[] +[to \(1.2\times10^{-3}\), ]
replace -[The] +[For a deformation \(\varepsilon\) that changes \(A_G(\Sigma)\) at fixed]
replace -[therefore] +[data,]
replace -[supplies] +[\(c_n-nc_1\)]
replace -[a] +[is]
replace -[cone-only contribution] +[proportional]
replace -[\(c_n-nc_1\)] +[\(R(n)\),]
replace -[that] +[and the tip adds to the flat-cone term the term \((n-1)/(4n)\), which]
replace -[\(n\), the term \((n-1)/(4n)\),] +[\(n\)]
delete -[ it] +[]
replace -[\(c_A^{\mathrm{sm}}=-N_{\mathrm{tot}}/12\)] +[\(-N_{\mathrm{tot}}/12\), the value of \(c_A^{\mathrm{sm}}\)]
replace -[neither a] +[no]
replace -[nor] +[dependence]
replace -[a] +[and, at proper times large compared with the tip cell, no]
replace -[\(n\);] +[\(n\), with the sum over \(\ell\) taken as for the commutative cone;]
insert -[] +[ For \(\LUV\sim\Theta^{-1/2}\) of Equation~\eqref{eq:LUV-def} the proper-time limit is comparable with the tip cell, and that regime is not treated.]
```

**Finding disposition.**

| Finding | Severity | Disposition |
|---|---|---|
| M1 | major | Applied verbatim: the review's sentence replaces the first sentence of "Consequence for the area term". |
| M2 (place 1) | major | Applied verbatim: "now with no branch dependence and, at proper times large compared with the tip cell, no tip-data dependence". |
| M2 (place 2) | major | Applied verbatim as a new sentence after the first scope sentence: "For \(\LUV\sim\Theta^{-1/2}\) of Equation~\eqref{eq:LUV-def} the proper-time limit is comparable with the tip cell, and that regime is not treated." Label verified (ch03 L119, once). Compile: renders "Equation (3.3)", no Overfull box, 1 PDF hit. |
| m1 | minor | Applied: the colon becomes a full stop followed by "In this replica the matrix coordinates generate...". The r1 prose claim "only replica of that kind" is withdrawn (Result). |
| m2 | minor | Applied verbatim. |
| m3 | minor | Applied: ", with the sum over \(\ell\) taken as for the commutative cone" added after "at the sampled \(n\)" in the scope sentence. |
| m4 | minor | Applied verbatim: "For finitely supported \(\phi\), \(\operatorname{Tr}(\Box\phi)=0\) ...". |
| n1 | nit | Adopted: "at \(N=\infty\)" in the first paragraph. |
| n2 | nit | Adopted: "to \(1.2\times10^{-3}\)". Checked against verify_136.out D1: the maximum deviation is 1.17e-3 (l=2, n=1.5), so the bound holds. |
| Pass-2 items | none | No action needed. r1 files are byte-intact (hashes below). |

**Stale passages elsewhere.** None.
- The r1 payload was never integrated, so no live text carries the removed phrases. A grep of chapters/*.tex for "tip data", "tip-data" and "tip cell" returns no hits.
- The passages the gatekeeper checked (appH L316, L318, L320, L357, L519, L546) are unaffected, because every r2 edit narrows the claim.
- The closer is unchanged: "Problem~B remains open and PROGRAMME CONDITIONAL."

**Right margin.** The M2 sentence contains `\eqref{eq:LUV-def}` and the short inline `\(\LUV\sim\Theta^{-1/2}\)`. It breaks cleanly. The cert build has no Overfull \hbox other than the 1.215pt baseline box at main-file lines 3542-3543, which lies outside the payload and is also present in r1.

## Verification scripts

Files in `proposals/136-b-ncone-replica/`.

r1 files are unchanged, re-hashed at r2 time:

| File | sha1 |
|---|---|
| `insert-r1.tex` | `619b5978082702e7cd2ffa0ab766beee5291ef23` (5384 B) |
| `appH-spliced-136-r1.tex` | `d1b4e0fc14a06af5cedba751f10b4083e0640cab` (917330 B) |
| `payload_src_r1.tex` | `9e670f254ebbaebda6f360fb8eb5b099c063418f` |
| `make_136.py` | `3ba134538573f13bd69ada31958fa808e6ac9a0b` |
| `proposal-r1.md` | `f81f397422ea959724f9c1fa31f29e291adaf806` |
| `cert-136-r1.txt` | `6e92a42ae8ac78a027df815ecfc3100db1200080` |
| `verify_136.py` | `19ab5fa7eeafa803147e918824d44dfc1e4e13b7` |
| `verify_136.out` | `f10b237dce76b5bc419ee102a43ff8ff94745992` |

New r2 files:

| File | Content | sha1 |
|---|---|---|
| `payload_src_r2.tex` | r1 source plus the seven exact replacements. Each replacement was asserted to occur once. | `e236bec9c425a029d0df2680a5619ea87eff9321` |
| `make_136_r2.py` | New generator file. `make_136.py` is left byte-intact (pinned-file supersession: old `3ba13453...`, new `37d91630edf349f725c2d010996b58623ad4c09c`). The only diff from make_136.py is the docstring and the r1 -> r2 filenames (payload_src, insert, appH-spliced). Guards, controls and the splice logic are identical. | `37d91630edf349f725c2d010996b58623ad4c09c` |
| `make_136_r2.out` | Generator output: payload guards CLEAN; 14/14 CTRL-FIRED; PRE/INS/POST pins. | |
| `insert-r2.tex` | 5820 B, 19 CRLF, ASCII, no BOM, no bare LF/CR, no control bytes, ends CRLF CRLF. | `df9d64cdb5ac1254ee62fd2d23b8290041ff4c47` |
| `appH-spliced-136-r2.tex` | POST, 917766 B. | `2ec9de7d8bfc50958bd0c263f109155c411f77a8` |
| `cert-136-r2.txt` | Compile certificate. | `c292c6ce8e42257087c5a849ccaef3531e4a960a` |

**Pins.**

| Object | sha1 | Bytes |
|---|---|---|
| PRE (live appH, re-pinned immediately before generation and again after cert) | `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8` | 911946 |
| INS (insert-r2.tex) | `df9d64cdb5ac1254ee62fd2d23b8290041ff4c47` | 5820 |
| POST (appH-spliced-136-r2.tex) | `2ec9de7d8bfc50958bd0c263f109155c411f77a8` | 917766 |
| POST − PRE | | 5820 = payload size |
| bib/namcg.bib (unchanged) | `144d0d9b36aa1737a0dd84af5510c4c3ce602294` | |

POST was recomputed independently, outside the generator, as `pre[:i] + ins + pre[i:]` with i the anchor index; it is byte-equal. The anchor count is 1 in PRE and 1 in POST. The bytes before the anchor are CRLF CRLF, and no triple blank line appears at the join. The anchor moves from PRE L548 to POST L567; the payload occupies POST L548-566.

**Compile cert (out of repo, r2 bytes)** in a session scratchpad copy:
- pdflatex / bibtex / pdflatex / pdflatex, rc 0/0/0/0; 458 pp;
- 0 undefined, 0 multiply defined, 0 bibtex `Warning--`;
- Overfull: only the 1.215pt baseline box;
- pdftotext probes:
  - M2 scope sentence "the proper-time limit is comparable with the tip cell, and that regime is not treated": 1;
  - M1 "is proportional to R(n), and the tip adds to the flat-cone term": 1;
  - M2 place 1: 1;
  - m1: 1;
  - removed phrase "neither a branch nor a tip-data dependence": 0;
  - title: 1.

**Reproduction pack** (from the repo root):
1. `python proposals/136-b-ncone-replica/make_136_r2.py`. Expected: `payload guards: CLEAN`; 14 lines `CTRL-FIRED`; `PRE sha1 d73c83ee... 911946 B`; `INS sha1 df9d64cd... 5820 B CRLF=19`; `POST sha1 2ec9de7d... 917766 B`; anchor PRE line 548, POST line 567. It asserts that the PRE pin matches and stops otherwise.
2. `python proposals/136-b-ncone-replica/verify_136.py`. Unchanged and not re-run, since no numerical claim changed. The gatekeeper's pass-2 default run (ALL PASS, byte-identical to verify_136.out) still applies. The n2 bound is read off verify_136.out section D: max |b − pred| = 1.17e-3.
3. Compile: copy the tree out of repo, substitute appH-spliced-136-r2.tex, and run the four-pass sequence. Expected as in cert-136-r2.txt.

## Decisions Taken

1. **Generator.** I created a new file, `make_136_r2.py`, rather than editing `make_136.py` in place. This keeps the hash-pinned r1 generator auditable, and both hashes are recorded.
2. **Placement of the M2 scope addition.** It is a separate sentence immediately after the first scope sentence, which ends "the tip itself is treated exactly". It is not inserted into that sentence. This keeps a long sentence from growing longer and keeps the cell-scale exclusion next to the hypothesis it qualifies (proper times large compared with the tip cell).
3. **Placement of the m3 clause.** It is attached to "the sectors \(|\ell|\le2\) checked numerically at the sampled \(n\)", since the l-sum is what the inherited regularisation concerns.
4. **n1 and n2 adopted.** Both are factual and verified, and both make the scope clearer.

All r1 decisions (choice of replica, no bundling, n_D = 0, no edit of L318/L357, placement after the 135 paragraph) stand.

## Milestone assessment

Routine. There is no MILESTONE.md trigger. The package is a conditional sub-lemma with a bounded negative, now more tightly scoped.

## Status-label recommendation

Critical-path list (ch17 and appH): A, B, C, D1, E, F, G-derived and N. B stays "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." No change is recommended, and the payload makes no label edit.

## Author decision needed

None.

## Remaining open step

Unchanged from r1. To close B one still needs:
- (i) fixed-volume tensor-block stationarity from eq:Smatrix;
- (ii) proof that Tr rho_D^n of the matrix state is this replica (modular Hamiltonian at Sigma; partly D);
- (iii) the map g^(0) -> g.

Ranked open avenues, derivation-first, per the review:
1. Show that Tr rho_D^n of the matrix state is this replica. This is the gating step.
2. The cell-scale regime Lambda_UV ~ Theta^{-1/2}, which the payload now names as untreated. Moyal and finite-cell corrections at the tip could supply -4 kappa_X there. Review mutation evidence: tip data move the constant by about 1e-2 once the exact zero mode is removed.
3. The Dirac sector (n_D > 0), which tests the condition N_s + 4 n_D = 14 at matrix level.
4. A first-order coupling of rho^2 X beyond the block class.
5. Edge modes and the matrix-integral measure as non-commutator tip terms.

Bottom: more coordinates or non-block Theta; the expected outcome is the same component count.

## Special instructions for the gatekeeper

- **Scope of the round.** Only the listed wording edits changed; please confirm with the token diff above. No numerical claim changed, so verify_136.py was not re-run.
- **Pins.** Re-check PRE `d73c83ee...` against the live appH, and check INS and POST against make_136_r2.out.
- **Things the payload must not be read to assert:**
  - tip-data independence at the cutoff scale;
  - a derivation of Tr rho_D^n;
  - G_A = G_T as a prediction.
  The M2 sentence now excludes the first explicitly.
- **Unchanged.** The closer and the labels are unchanged, and no labels are added.

No files outside the assigned proposals/ folder were changed. One out-of-repo cert build was run in the session scratchpad. The only stray process was my own `sed` text-flattening pipe left by a PDF-probe command; I stopped it. No background processes remain.
