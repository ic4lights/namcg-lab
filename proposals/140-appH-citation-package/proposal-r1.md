# Proposal 140-appH-citation-package, round 1

## Result

This package adds no new physics and changes no label. It fixes scan findings 4 and 5 of `reports/full-scan-2026-11-28.md` and two carried bare-math NITs in the same paragraph. All five edits are in-line replacements on two lines of `chapters/appH-microscopic-proofs.tex`, in the Problem G ledger (`sec:status-G`). The package also appends five verified entries to `bib/namcg.bib`. No line is added to or removed from appH.

1. **Finding 4 (former L3506, live L3529, "Odd-sector map of the non-centred Gaussian rank-one edge charge").** The Kuriki–Numata attribution had no citation. It now cites `KurikiNumata2010`. I also checked what that paper proves. Its real case uses undirected graphs (their Theorem 1, and eq. (20) for noncentral chi-square). It covers this law only at **two** degrees of freedom per slot: the slot kernel \((1-\theta t)^{-1}e^{c\theta t/(1-\theta t)}\) is the MGF of \((\theta/2)\chi^2_2(2c)\). The sentence now says so in one clause. A one-degree-of-freedom reading would be false, and the check rejects it. (s1)
2. **Finding 5 (former L3542, live L3565, "Exact conditional diagonal law at D=3").**
   - The HCIZ integral now cites Harish-Chandra 1957 and Itzykson–Zuber 1980. (s2)
   - The process-language clause "whose proof in the literature we have not independently verified" is removed. In its place is a three-step argument from the cited HCIZ integral that makes the stated density formula exact:
     - each Weyl term of \(\widehat\rho\) has an elementary Laplace transform on the cone \(t_1>t_2>0\);
     - the terms sum to \(\det(e^{t_i\lambda_j})/(Z\Delta(t))\);
     - uniqueness of the Laplace transform then gives the density formula, with \(Z=\tfrac12\Delta(\lambda)\) at every ordered spectrum.
   - The paragraph previously reported \(Z=\tfrac12\Delta(\lambda)\) only numerically, at two spectra.
   - The uncited "Duistermaat–Heckman–Kostant" name becomes "Duistermaat–Heckman density formula", citing Duistermaat–Heckman 1982 and Heckman 1982. This attribution is now contextual, not load-bearing. (s3)
3. **Carried NITs, same line.** Bare-text "D=3" is now set as math in the paragraph title (s4) and in its closer (s5). The closer's wording is otherwise unchanged.

The paragraph's mathematical content is otherwise unchanged. Every closer, status line and scope sentence is byte-identical.

## Target and status

- Problem G ledger, live appH L3365–3368: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: G-model and G-external support at most a scope-limited model; G remains OPEN and neither satisfies the matrix-derived criterion."
- Chapter 17 (`ch17-agenda.tex` L726–729): "Problem~G-derived: the infrared boundary entropy density and stationarity relation are derived from the matrix theory, and the \(\Lambda_{\mathrm{eff}}\) scaling or value follows from them. G-model and G-external do not meet this item." No discrepancy between the two sources.
- Both edited paragraphs are fibre-side and state-class conditional statements inside the G ledger. Each closes with "close(s) nothing in Problem~G", and those closers are kept.
- Classification:
  - correction and citation package;
  - the added Laplace argument is an established derivation (DERIVED, elementary) of a statement the text already made;
  - no bearing on G-derived's missing steps (i)–(iv).

## Source reading

Digest + targeted reads. The following were read in full:
- the scan report (`reports/full-scan-2026-11-28.md`, findings 4–6 and the carried register);
- live appH L3495 (Row length; Gaussian state with complex momenta);
- L3523–3529 (Charge-to-edge moment identification, uniform minimiser, odd-sector map; this fixes the slot law as complex Gaussian, with \(\rho_p=p!h_p\), i.e. exponential \(|w|^2\));
- L3555–3567 (the D≥2, heterogeneous, fibre-interval, D=2 MI, full-spectrum, D=3 and coherence paragraphs);
- the G ledger label L3362–3368;
- Chapter 17 L720–735;
- item 083's proposal (origin of the Kuriki–Numata pointer; its round-2 F1–F4 corrections);
- item 138's package (convention model);
- item 139's `bib-insert-r1.bib` and generator (bib composition);
- `reports/sme-scout-20261128-1946.md`. It routes Problem B only (R1–R6) and has no bearing on this package.

Live pins, hashed at generation:
- appH PRE sha1 90412cc2ab5863e3d59267b835f9e3d24930c237, 922,920 B, 4,282 lines;
- bib PRE sha1 144d0d9b36aa1737a0dd84af5510c4c3ce602294, 38,306 B (the dispatch pin).

This is not a full scan. No definition, assumption, scope statement or status passage changes, so protocol 3(c) does not apply.

## Research and reasoning

### s1: Kuriki–Numata

**What the cited paper proves.** I fetched the arXiv record 0912.0577v2 and the ar5iv full text, and checked the DOI on Crossref:
- Theorem 1, real case: moments of real noncentral Wishart, as sums over undirected graphs on \(2n\) vertices with fixed solid edges. Cycles weigh \(\nu\), chains weigh \(\delta\).
- Section 2.3, eq. (20): \(E[w^n]=\sum_m\binom nm\prod_{i=1}^m(\nu+2(n-i))\,\delta^{n-m}\) for \(w\sim\chi^2_\nu(\delta)\), with MGF \((1-2t)^{-\nu/2}e^{\delta t/(1-2t)}\).
- Theorem 5, complex case: directed graphs.
- The paper states no cumulant formula.

**Match to the manuscript clause.** The manuscript writes:
- \(H_n=n!\,[t^n]\prod_i(1-s^2g_it)^{-1}\exp(c_is^2g_it/(1-s^2g_it))\);
- equivalently \(H_n=\sum_\pi\prod_B\kappa_{|B|}\), with \(\kappa_k=(k-1)!s^{2k}\sum_ig_i^k(1+kc_i)\).

Put \(\theta=s^2g_i\). The \(i\)-th factor is the MGF of \((\theta/2)\chi^2_2(2c_i)\). This is the substitution \(\nu=2\), \(\delta=2c\), \(t\to\theta t/2\) in the KN MGF (verify A3). In KN's real graph sum, connected components have weight \(2^{k-1}(k-1)!(\nu+k\delta)\) (verify A2). These are exactly the \(\chi^2_\nu(\delta)\) cumulants. Rescaling at \(\nu=2\), \(\delta=2c\) gives \((k-1)!\theta^k(1+kc)\), the printed \(\kappa_k\). Cumulants add over independent slots, and the set-partition form is the moment–cumulant formula (verify A4).

So the printed "real-graph presentation calculus ... specialised to this rank-one law" is correct, but only at two real degrees of freedom per slot. This is the real form of one complex Gaussian slot, the slot law fixed by the Row length state (\(\rho_p=p!h_p\)). The added clause states the degree and the noncentrality. It does not change the formula.

Teeth: a \(\theta\chi^2_1\) reading has a different second cumulant and is rejected (A3 teeth). The real-graph enumeration is checked against eq. (20) and the MGF for \(n\le4\) (A1).

**What is not claimed.** KN's directed-graph Theorem 5 at \(\nu=1\) gives the same numbers. The text keeps the integrated "real-graph" wording, now made accurate by the degree clause, and does not add the complex alternative.

### s2, s3: HCIZ, the exact Laplace argument, Duistermaat–Heckman

**HCIZ.** For normalized Haar \(U\in\mathrm U(3)\) and \(T=\mathrm{diag}(t_1,t_2,0)\):
\[E\,e^{t_1d_1+t_2d_2}=\int e^{\operatorname{tr}(TU\Lambda U^\dagger)}dU=1!\,2!\,\det(e^{t_i\lambda_j})/(\Delta(t)\Delta(\lambda)).\]
This is the printed right-hand side with constant 2. It is Harish-Chandra 1957 for compact groups, made explicit for \(\mathrm U(N)\) by Itzykson–Zuber 1980. Verify B4 checks it by a 400,000-sample Haar Monte Carlo within \(5\sigma\).

**Exact argument (the new clause).** Fix \(w\in S_3\) and put \(g=\lambda_w-d\), the two-vector \((\lambda_{w(1)}-d_1,\lambda_{w(2)}-d_2)\). Then
\[e^{t_1d_1+t_2d_2}=e^{t_1\lambda_{w(1)}+t_2\lambda_{w(2)}}e^{-t_1g_1-t_2g_2}.\]
Substitute \(a=g_1\), \(b=g_1+g_2\) (unit Jacobian). The region \(k\neq0\) becomes \(a,b>0\), with \(k=\min(a,b)\) and exponent \(-(t_1-t_2)a-t_2b\). Then
\[\int_{a,b>0}e^{-\alpha a-\beta b}\min(a,b)=\int_0^\infty\frac{e^{-(\alpha+\beta)x}}{\alpha\beta}dx=\frac{1}{\alpha\beta(\alpha+\beta)}\qquad(\alpha,\beta>0),\]
with \(\alpha=t_1-t_2\) and \(\beta=t_2\). The denominator is \((t_1-t_2)t_2t_1=\Delta(t_1,t_2,0)\) (B1). Each Weyl term therefore converges absolutely on the open cone \(t_1>t_2>0\), with transform \(\varepsilon(w)e^{t_1\lambda_{w(1)}+t_2\lambda_{w(2)}}/(Z\Delta(t))\). Summing over \(w\) gives \(\det(e^{t_i\lambda_j})/(Z\Delta(t))\), because the alternating sum is the Leibniz expansion with \(t_3=0\) (B2).

Set \(Z=\tfrac12\Delta(\lambda)\). On the cone, the transform of \(\widehat\rho\) then equals the HCIZ transform of the true law of \((d_1,d_2)\), which is compactly supported. Two measures whose bilateral Laplace transforms converge absolutely and agree on a nonempty open set are equal: restrict to a line \(t=t_0+\mathrm i s\) and apply Fourier uniqueness. Hence:
- \(\widehat\rho\) with \(Z=\tfrac12\Delta(\lambda)\) is the conditional density;
- \(\widehat\rho\) is compactly supported;
- the normaliser is \(\tfrac12\Delta(\lambda)\) at every ordered spectrum.

The last point is consistent with the total mass \(\lim_{t\to0}\det/\Delta(t)=\Delta(\lambda)/(0!1!2!)\), checked symbolically in B2. The paragraph's printed values \(3/200\) and \(117/4000\) are the two instances (B3). Verify B3 also integrates \(\widehat\rho\) by adaptive quadrature at three spectra, the third, \((0.45,0.35,0.2)\), not printed, and three \(t\)-points off the cone, including mixed signs. It gives mass 1 and transform = HCIZ to \(10^{-8}\). Teeth: HCIZ constant 1 is rejected.

So the printed density formula no longer rests on an unverified literature proof. It follows from the cited HCIZ integral and the elementary steps above. Those steps are short enough to state in the clause.

**Duistermaat–Heckman.** The push-forward of the invariant (Liouville) measure on the coadjoint orbit \(\{U\Lambda U^\dagger\}\) under the torus moment map (the diagonal) is the Duistermaat–Heckman measure. It is piecewise polynomial (DH 1982). Heckman 1982 computes projections of orbits explicitly. The type-A\(_2\) density above is its instance. This attribution is the standard one; it was verified from the Crossref records (title, journal, volume, pages, DOI) and is not load-bearing. I could not read either Invent. Math. full text (paywalled), so the content attribution is **not independently verified** beyond the titles. That is recorded here only, not in the manuscript. The clause states the derivation from HCIZ, which is what carries the claim.

"Kostant" is dropped from the name. Kostant's 1973 convexity theorem gives the support (the permutahedron), not the density. No citation was supplied for it, and "Duistermaat–Heckman density formula" is the standard name. Dropping the name removes an uncited attribution without loss.

### s4, s5: bare-text math

"D=3" occurs only in this paragraph (title and closer; grep). Both instances are set as \(\(D=3\)\). Dollar-math (about 40 inline `$` groups) and "i.e. normalized" (L3567, a different line) are **not** fixed: neither is the smallest change on the edited lines. Both stay on the NIT register. The new text uses `\( \)`, the house style. Mixing the two within one paragraph is LaTeX-neutral.

### Literature verification record

| key | record verified | URL used | content support |
|---|---|---|---|
| KurikiNumata2010 | authors, title, AISM 62(4) 645–672, 2010, DOI 10.1007/s10463-010-0279-4, arXiv 0912.0577v2 | https://arxiv.org/abs/0912.0577 ; https://ar5iv.arxiv.org/html/0912.0577 ; https://api.crossref.org/works/10.1007/s10463-010-0279-4 | Thm 1, eq. (20), Thm 5 read in ar5iv; matched by A1–A3 |
| HarishChandra1957 | title, Amer. J. Math. 79(1), 1957, DOI 10.2307/2372387 (Crossref gives first page 87); pages 87–120 from the reference list of Harish-Chandra, Publ. IHES 27 (1965) | https://api.crossref.org/works/10.2307/2372387 ; https://www.numdam.org/item/PMIHES_1965__27__5_0 | full text not read; the formula is checked independently (B4) |
| ItzyksonZuber1980 | authors, title, J. Math. Phys. 21(3) 411–421, 1980, DOI 10.1063/1.524438; Crossref abstract: "the problem of eliminating angular variables is illustrated on a simple model coupling two N×N matrices" | https://api.crossref.org/works/10.1063/1.524438 | full text not read; the formula is checked independently (B4) |
| DuistermaatHeckman1982 | authors, title, Invent. Math. 69(2) 259–268, 1982, DOI 10.1007/BF01399506 | https://api.crossref.org/works/10.1007/BF01399506 | full text not read (paywall): not independently verified, contextual |
| Heckman1982 | author, title, Invent. Math. 67(2) 333–356, 1982, DOI 10.1007/BF01393821 | https://api.crossref.org/works?query.bibliographic=Heckman+Projections+of+orbits... | full text not read (paywall): not independently verified, contextual |

No key exists in `bib/namcg.bib` before the package. Grep found no occurrence of Kuriki, Numata, Heckman, Duistermaat, Itzykson or Harish in the bib.

## Claim classification

- s1 degree clause (\((\theta/2)\chi^2_2(2c_i)\) per slot): established identity (A3).
- s1 match of the printed \(\kappa_k\) and \(H_n\) to KN's real presentation at \(\nu=2\): established (A1, A2, A4).
- HCIZ formula for U(3) with constant 2: established theorem (cited), independently checked numerically (B4).
- Laplace transform of each Weyl term, the alternating-sum determinant, uniqueness, and \(Z=\tfrac12\Delta(\lambda)\) for all ordered spectra: established derivation (B1, B2, B3).
- DH/Heckman attribution: standard attribution; record verified, content not independently verified, not load-bearing.
- Everything else in both paragraphs: unchanged. The state-class and fibre-side scope and the "close(s) nothing in Problem~G" closers are retained.
- No new physics. No status, priority or completion label changes.

## Proposed changes

### File 1: `chapters/appH-microscopic-proofs.tex`

Five in-line replacements on two lines. Each OLD occurs exactly once in live appH and once in all of `chapters/`, and each NEW occurs 0 times in PRE (generator-checked). The spans are disjoint and the replacements commute (reverse order, 200 random orders and a direct splice give identical bytes). Everything outside the five spans is kept byte-for-byte.

**s1** (live L3529, mid-sentence; the following text "the shifts never by themselves generate ..." is kept)
```latex
OLD: the real-graph presentation calculus of Kuriki and Numata specialised to this rank-one law;
NEW: the real-graph presentation calculus of Kuriki and Numata~\cite{KurikiNumata2010} specialised to this rank-one law, in which each slot term is \(s^{2}g_i/2\) times a noncentral chi-square variable with two degrees of freedom and noncentrality \(2c_i\);
```
**s2** (live L3565)
```latex
OLD: equals the Harish--Chandra/Itzykson--Zuber integral $2\det
NEW: equals the Harish--Chandra/Itzykson--Zuber integral~\cite{HarishChandra1957,ItzyksonZuber1980} $2\det
```
**s3** (live L3565; replaces the colon clause ending the sentence "... to $2\cdot 10^{-16}$"; the next sentence "For $D>3$ the conditional density ..." is kept)
```latex
OLD: : this is the type-A$_{2}$ case of the Duistermaat--Heckman--Kostant density formula, whose proof in the literature we have not independently verified.
NEW: , and exactly: on the cone \(t_{1}>t_{2}>0\) the \(w\)-term of \(\widehat{\rho}\) has Laplace transform \(\varepsilon(w)\,e^{t_{1}\lambda_{w(1)}+t_{2}\lambda_{w(2)}}/\allowbreak\bigl(Z\,\Delta(t)\bigr)\), so the transform of \(\widehat{\rho}\) is \(\det\bigl(e^{t_{i}\lambda_{j}}\bigr)/\bigl(Z\,\Delta(t)\bigr)\), and uniqueness of the Laplace transform yields the density formula from the integral, with \(Z=\tfrac{1}{2}\Delta(\lambda)\) at every ordered spectrum. This is the type-A\(_{2}\) case of the Duistermaat--Heckman density formula~\cite{DuistermaatHeckman1982,Heckman1982}.
```
**s4** (live L3565, paragraph title)
```latex
OLD: \emph{Exact conditional diagonal law at D=3.}
NEW: \emph{Exact conditional diagonal law at \(D=3\).}
```
**s5** (live L3565, closer; only the math markup changes)
```latex
OLD: these exact D=3 numbers
NEW: these exact \(D=3\) numbers
```

### File 2: `bib/namcg.bib`

Append `bib-insert-r1.bib` (1,628 B, sha1 899ef78b7815dd19037ea8f954b1c2140f9183ee) after the final `}\r\n`, preceded by one `\r\n` (blank-line separator, the item 139 convention). The file contains five entries in this order: KurikiNumata2010, HarishChandra1957, ItzyksonZuber1980, DuistermaatHeckman1982, Heckman1982.

```bibtex
@article{KurikiNumata2010,
  author  = {Kuriki, Satoshi and Numata, Yasuhide},
  title   = {Graph Presentations for Moments of Noncentral {W}ishart Distributions and Their Applications},
  journal = {Ann. Inst. Statist. Math.},
  volume  = {62},
  number  = {4},
  pages   = {645--672},
  year    = {2010},
  doi     = {10.1007/s10463-010-0279-4},
  eprint  = {0912.0577},
  archivePrefix = {arXiv}
}

@article{HarishChandra1957,
  author  = {{Harish-Chandra}},
  title   = {Differential Operators on a Semisimple {L}ie Algebra},
  journal = {Amer. J. Math.},
  volume  = {79},
  number  = {1},
  pages   = {87--120},
  year    = {1957},
  doi     = {10.2307/2372387}
}

@article{ItzyksonZuber1980,
  author  = {Itzykson, C. and Zuber, J.-B.},
  title   = {The Planar Approximation. {II}},
  journal = {J. Math. Phys.},
  volume  = {21},
  number  = {3},
  pages   = {411--421},
  year    = {1980},
  doi     = {10.1063/1.524438}
}

@article{DuistermaatHeckman1982,
  author  = {Duistermaat, J. J. and Heckman, G. J.},
  title   = {On the Variation in the Cohomology of the Symplectic Form of the Reduced Phase Space},
  journal = {Invent. Math.},
  volume  = {69},
  number  = {2},
  pages   = {259--268},
  year    = {1982},
  doi     = {10.1007/BF01399506}
}

@article{Heckman1982,
  author  = {Heckman, G. J.},
  title   = {Projections of Orbits and Asymptotic Behavior of Multiplicities for Compact Connected {L}ie Groups},
  journal = {Invent. Math.},
  volume  = {67},
  number  = {2},
  pages   = {333--356},
  year    = {1982},
  doi     = {10.1007/BF01393821}
}
```

**Composition with item 139.** Item 139 appends `GomisMehen2000` (insert sha1 c846bfb5d3700e6e9838ff4d8e84c79151637b02, 347 B) to the same file end. The keys are disjoint. Either order gives a valid file of 40,285 B:
- 139 then 140: sha1 d9b11fc122ffc1ff4c702b828e07f9567934f675;
- 140 then 139: sha1 8b4c1be11f8418f62bd68524fa7157002b985659.

If 139 integrates first, the bib PRE pin of this package (144d0d9b…) no longer holds and a **re-pin is needed**. The payload bytes are unchanged, and the integrator appends `\r\n` + `bib-insert-r1.bib` to the then-current bib. The appH edits are disjoint from 139's region (B, L527–616), but the appH PRE sha1 also changes if 139 integrates first. The OLD strings are unique text and need only a recount on the new PRE.

### Pins

| pin | OLD sha1 / B | NEW sha1 / B | Δ | PRE line |
|---|---|---|---|---|
| s1 | 4af2543f0edd9d917bce7ab3666f889b1b157d2b / 91 | ab94e22ffe1e4ef630c974baa13a45f1abab7e75 / 252 | +161 | 3529 |
| s2 | a84f1b2f44452054deb2c8028e33c2adb2d5f84c / 58 | fb9c558efc5fe4843a3887b72e1df982762579b8 / 101 | +43 | 3565 |
| s3 | 5c2629639189bb99b955ee237da79943303d9811 / 151 | 0e09898a3edd44ac1b7fbbe8bfb8e378c468bf54 / 584 | +433 | 3565 |
| s4 | bcc04e63309ed7d24bd45d35aa0a91a0bf7d4d46 / 45 | a99fa8ada8ff6b06c7fc3946833f2d7ec8bd4c01 / 49 | +4 | 3565 |
| s5 | 27aa37bd653097a817b51d7c9629c25c0cff4334 / 23 | c6e6302dbccf615cb9c60691beba07e761f6069a / 27 | +4 | 3565 |
| appH PRE → POST | 90412cc2ab5863e3d59267b835f9e3d24930c237 / 922,920 | 357fa7bbc1c0fbccd7039fd01b97c7eabf83514a / 923,565 | +645 | 4,282 lines both |
| bib PRE → POST | 144d0d9b36aa1737a0dd84af5510c4c3ce602294 / 38,306 | 582365b39da8582d9480969859e684e2c419fc35 / 39,936 | +1,630 (= 2 + 1,628) | |

Generator invariants (`make_140_r1.out`):
- changed lines are exactly [3529, 3565];
- line count and CRLF count are unchanged, with no bare LF, no trailing whitespace and no BOM;
- the 3 non-ASCII bytes in PRE are unchanged and untouched;
- `\cite{` count goes 215 → 218;
- `not independently verified` goes 2 → 1; the remaining one is L2089 in Problem C/D and is untouched;
- `Status:`, `CRITICAL PATH`, `PROGRAMME CONDITIONAL`, `remains OPEN`, `remain open`, `close nothing`, `closes nothing`, `\label{` and `\ref{` counts are unchanged.

### Stale passages elsewhere

None. "Kuriki", "Itzykson", "Harish", "Duistermaat" and "Kostant density" occur nowhere else in `chapters/`. The ch01 L144 "Kirillov--Kostant--Souriau" is unrelated.

Nothing else in the manuscript changes: no other sentence, closer, label, status line, file, or bib entry.

## Verification scripts

Folder `proposals/140-appH-citation-package/`:
- `verify_140.py` → `verify_140.out`. Mathematics:
  - A1 enumerates KN Theorem 1 graphs at 1×1 against eq. (20) and the MGF (\(n\le4\));
  - A2 checks the \(\chi^2_\nu(\delta)\) cumulants \(2^{k-1}(k-1)!(\nu+k\delta)\);
  - A3 identifies the kernel as \((\theta/2)\chi^2_2(2c)\) and checks the cumulants \((k-1)!\theta^k(1+kc)\), with a \(\chi^2_1\) tooth;
  - A4 checks the set-partition \(H_n\) against the two-slot shifted kernel at rational data (\(n\le5\));
  - B1 checks the min-kernel Laplace integral and \(\Delta(t_1,t_2,0)\);
  - B2 checks alternating sum = det and the total mass \(\Delta(\lambda)/2\);
  - B3 runs quadrature of \(\widehat\rho\): mass 1 and Laplace transform = HCIZ at three spectra × three \(t\), support, the HCIZ-constant tooth and the printed \(Z\) values;
  - B4 checks HCIZ by Haar Monte Carlo (seed 140).
- `make_140_r1.py` → `make_140_r1.out`. Writes `s1..s5-{old,new}.txt`, `bib-insert-r1.bib`, `appH-spliced-140-r1.tex`, `namcg-spliced-140-r1.bib` and `namcg-composed-139then140-r1.bib`. It checks:
  - hygiene guards, each with injected positive controls: CRLF/bare-LF, ASCII, control bytes, BOM, trailing whitespace `[ \t]\r?\n` and at EOF;
  - bib guards with seven firing mutants: non-ASCII, bare LF, trailing whitespace, end, BOM, duplicate key, brace balance;
  - pin counts, disjointness, non-interference and commutation;
  - keyword invariance;
  - cited keys = inserted keys.
- `cert_140.py` → `cert-140-r1.txt`. An out-of-repo compile in the session scratchpad of PRE and POST, each running pdflatex, bibtex, pdflatex, pdflatex. It records undefined and multiply-defined references, bibtex warnings, Overfull boxes, PDF probes and `.bbl` keys, and runs a throwaway-repo `git diff --check` (core.autocrlf=input) with a positive control.

**Reproduction pack** (from the repo root):
- `python proposals/140-appH-citation-package/verify_140.py` should give 46 `PASS` lines and end in `ALL CHECKS PASS` (exit 0; a few minutes). Invariants: the B3 transforms equal HCIZ to 12 digits, e.g. 1.366961237934 at \(\lambda=(0.6,0.3,0.1)\), \(t=(1.3,-0.4)\); the mass is 1.000000000000; \(\max|\widehat
ho|\) outside the box is \(\le10^{-12}\).
- `python proposals/140-appH-citation-package/make_140_r1.py` should print `POST appH 357fa7bbc1c0fbccd7039fd01b97c7eabf83514a 923565`, `BIB POST 582365b39da8582d9480969859e684e2c419fc35 39936` and `ALL GENERATOR CHECKS PASS`. It aborts if the live appH or bib differs from the PRE pins.
- `python proposals/140-appH-citation-package/cert_140.py <dir outside repo>` should end in `CERT PASS`.

**Compile certificate** (`cert-140-r1.txt`). Out-of-repo builds in the session scratchpad, each a full copy of `namcg-book7.tex`, `chapters/`, `bib/`, `figs/`, `frontmatter/` and the image files, with only appH and the bib swapped.

- PRE (live pins) and POST both run pdflatex, bibtex, pdflatex, pdflatex with rc = [0, 0, 0, 0]. Both have 0 undefined, 0 multiply defined, 0 bibtex `Warning--`, and 458 pages.
- **Overfull boxes.** PRE has one, the known 1.215pt box in this very paragraph (lines 3565--3566). POST has **none**, so the reflow removed the baseline box. No new Overfull box appears and none is above 2pt.
- **PDF probes.** All NEW probes are POST 1 / PRE 0, and all OLD probes are POST 0 / PRE 1. They cover the s1 citation and degree clause, the s2 citation, the s3 uniqueness clause, the s3 DH citation, the removed "not independently verified. For D > 3" and "Kostant density formula" texts, and s4/s5 typeset as "D = 3". The `.bbl` has each of the five new keys once in POST and 0 times in PRE.
- **Whitespace.** A throwaway git repo with core.autocrlf=input: PRE committed, POST overwritten. `git diff --check` gives rc=0 and 0 lines (stdout only; CRLF advisories go to stderr and are not findings). Diffstat: 2 files changed, 59 insertions(+), 2 deletions(-), i.e. 2 appH lines and 57 bib lines. Positive control: POST bib plus `x 
` gives rc=2, `namcg.bib:1327: trailing whitespace.` Restoring POST gives rc=0.
- `CERT PASS`.

**File hashes (sha1, bytes):**

| file | sha1 | B |
|---|---|---|
| `verify_140.py` | 6fa38955c8b6e766981be4f9557a1c0fcf209f77 | 9172 |
| `verify_140.out` | eb8fad5367074fa97bababa7c75bbc5cff87e22b | 2886 |
| `make_140_r1.py` | 02595703218dd52fbb616a914faea9857bdd3054 | 12058 |
| `make_140_r1.out` | 369805bc84186108c52aec195ac1af3dbe43535c | 3132 |
| `cert_140.py` | 473d845896ebeefb0e6c0fde9110e27182148c5b | 6763 |
| `cert-140-r1.txt` | a9fca921700521f391eeafd9e3a153d674eeddde | 1939 |
| `bib-insert-r1.bib` | 899ef78b7815dd19037ea8f954b1c2140f9183ee | 1628 |
| `appH-spliced-140-r1.tex` | 357fa7bbc1c0fbccd7039fd01b97c7eabf83514a | 923565 |
| `namcg-spliced-140-r1.bib` | 582365b39da8582d9480969859e684e2c419fc35 | 39936 |
| `namcg-composed-139then140-r1.bib` | d9b11fc122ffc1ff4c702b828e07f9567934f675 | 40285 |
| `s1-old.txt` | 4af2543f0edd9d917bce7ab3666f889b1b157d2b | 91 |
| `s1-new.txt` | ab94e22ffe1e4ef630c974baa13a45f1abab7e75 | 252 |
| `s2-old.txt` | a84f1b2f44452054deb2c8028e33c2adb2d5f84c | 58 |
| `s2-new.txt` | fb9c558efc5fe4843a3887b72e1df982762579b8 | 101 |
| `s3-old.txt` | 5c2629639189bb99b955ee237da79943303d9811 | 151 |
| `s3-new.txt` | 0e09898a3edd44ac1b7fbbe8bfb8e378c468bf54 | 584 |
| `s4-old.txt` | bcc04e63309ed7d24bd45d35aa0a91a0bf7d4d46 | 45 |
| `s4-new.txt` | a99fa8ada8ff6b06c7fc3946833f2d7ec8bd4c01 | 49 |
| `s5-old.txt` | 27aa37bd653097a817b51d7c9629c25c0cff4334 | 23 |
| `s5-new.txt` | c6e6302dbccf615cb9c60691beba07e761f6069a | 27 |

## Decisions Taken

- **Narrow vs support (s3).** The dispatch allowed narrowing to "is stated in~\cite{}". I chose to support the density formula by the short Laplace argument from the cited HCIZ integral. Narrowing would have left a printed density formula resting only on a numerical match plus an uncited literature result. The derivation costs one clause and also turns the paragraph's two numerical \(Z\) values into a general identity. This decision changes no label or scope. Rejected: citing DH/Heckman as the load-bearing proof, because their content is not independently verified here.
- **"Kostant" dropped** (reason above). Rejected: adding a Kostant 1973 citation, since that paper proves convexity, not the density.
- **"real-graph" kept, with a degree clause** rather than switched to KN's directed (complex) presentation. Both are correct. Keeping the integrated wording is the smaller change, and the clause removes the only possible misreading (\(\nu=1\)).
- **NITs.** I fixed the two bare-math "D=3" instances on the edited line. I did not fix dollar-math or "i.e. normalized" (not the smallest change; the latter is on another line). Both stay on the register.
- **Bib placement.** Append at end, item 139 convention, so the two packages compose by concatenation.

## Milestone assessment

Routine. This is a citation and correction package with no critical-path progress.

## Status-label recommendation

Current critical-path set (ch17 sec:ch17-done and the appH ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem G remains "OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL", unchanged.

## Author decision needed

None.

## Remaining open step

For these findings, none. The Problem G missing steps (i)–(iv) are untouched: deriving the state that sets \(W\) and \(g\), and the infrared boundary entropy density and stationarity from the matrix theory. Still on the NIT register: dollar-math in the D=3 paragraph and L735–796, and "i.e. normalized" at L3567.

## SME-CONSULT questions

The gatekeeper should route these to the SME agent:
1. **KN content.** Confirm from the AISM version (not only arXiv v2) that Theorem 1, eq. (20) and Theorem 5 are numbered and stated as recorded here. Confirm that eq. (20)'s noncentrality convention is \(\delta\) with MGF \((1-2t)^{-\nu/2}e^{\delta t/(1-2t)}\), which the s1 clause "noncentrality \(2c_i\)" relies on.
2. **HC 1957 pages and content.** Confirm pages 87–120 against the JSTOR record (Crossref gives only the first page). Confirm that the integral formula over a compact group (the source of HCIZ) is in this paper, and give the theorem or lemma number if possible.
3. **IZ 1980.** Confirm that the explicit \(\mathrm U(N)\) formula with constant \(\prod_{p=1}^{N-1}p!\) appears there (equation number if possible). The package checks the constant independently for \(N=3\), but the attribution should be confirmed.
4. **DH 1982 and Heckman 1982 content.** Confirm that DH 1982 proves the piecewise-polynomial push-forward (and exact stationary phase) and that Heckman 1982 gives projection-of-orbit densities. Advise whether one of the two should be dropped as the more precise attribution for the type-A\(_2\) density.
5. **Naming.** Is "Duistermaat–Heckman–Kostant density formula" an established name in the literature? If so, which Kostant source would justify it? The package drops it.

## Special instructions for the gatekeeper

- Re-derive B1–B2. The s3 clause asserts exactness and \(Z=\tfrac12\Delta(\lambda)\) for every ordered spectrum, strictly stronger than the previous two numerical instances. Check the uniqueness step: the per-term transforms converge absolutely on the open cone \(t_1>t_2>0\), and the law is compactly supported.
- Check the s1 clause against the slot kernel: \(\theta=s^2g_i\), law \((\theta/2)\chi^2_2(2c_i)\), not \(\chi^2_2(c_i)\). Run A3 off-default if you wish (the symbols are general).
- Do not let the s3 derivation be read as bearing on Problem G beyond the fibre side. The closer "close nothing in Problem~G" is retained and must stay.
- Re-pin both PRE hashes if item 139 (or any appH or bib change) integrates first.
- Must not be asserted: that the DH/Heckman content was verified from full text; that this package advances G-derived.
