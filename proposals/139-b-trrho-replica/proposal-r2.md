# Proposal 139-b-trrho-replica, round 2

This round answers review-r1, which returned ACCEPT WITH REQUIRED REVISIONS with findings M1, M2, m1-m3 and N1-N4. The mathematics, the class and the scope are those of round 1. Only the sentences named in the findings change. Round-1 sections not restated here (Source reading, Research and reasoning, Claim classification apart from the rows below) are unchanged and remain in `proposal-r1.md`. No r1 file was overwritten.

## Findings resolution

| Finding | Resolution |
|---|---|
| M1 major (payload L4, L14; proposal item 2; table) | The L4 sentence now reads: "For \(w\) to carry one copy of the twisted spectrum of \(\operatorname{Tr}\rho_D^n\) in each of its \(n\) columns, the \(n^2\) blocks must carry each twist \(k/n\) with multiplicity \(n\)." At L14, "whose \((1-n\partial_n)\) at \(n=1\) is the same" is replaced by "so \(w\) realises \((\operatorname{Tr}\rho_D^n)^n\) for these components, with the same entropy." Result item 2 and the classification row are corrected below. |
| M2 major (payload L20; B10) | The `R(n)` continuation sentence is replaced by: "The tip term \((n-1)/(4n)\) of the paragraph on the replica built from the matrix algebra is \((1-N)/4\) at \(n=1/N\) and is absent from this value." B10 in `verify_139_r2.py` is relabelled. It now checks only the tip term at `1/N` and the flat-cone value, and makes no claim on `R(n)` beyond its tip term. |
| m1 minor (L14) | "decay with the tails" becomes "decrease at rates consistent with the tails". "Each twisted sector therefore has the regular-branch constant." becomes "Within these checks each twisted sector has the regular-branch constant, exactly for \(c_r=1\) and \(\ell=0\)." |
| m2 minor (scope, L22) | Added at the end of the scope sentence: "and, for the Dirac fields, the conditions of the paragraph on fermion replica gluing." |
| m3 minor (L20) | The no-go now states its class: "For rotation-covariant \(w\) as above, one complex coordinate and the classical equation \([w,[w,w^\dagger]]=0\) without sources, this equation holds if and only if ..." and "The far field \(\theta\) of the state in every class then forces equal offsets". |
| N1 nit (L8) | "Then \(L\) is the charge" becomes "Then \(-L\) is the charge". |
| N2 nit (proposal only) | Corrected below: `Tr(e^{-tJ} - e^{-tJ0}) = int xi d(e^{-t lambda})`, i.e. `int xi f'` with `f = e^{-t lambda}`. |
| N3 nit (L20) | "solves the equations of motion except on the first \(n\) states" becomes "violates the equations of motion at most on the first \(n\) states". |
| N4 nit, optional (L22) | Taken: "have no perturbatively unitary S-matrix". |
| BREAKTHROUGH judgement | The gatekeeper judged the package routine. Recorded below, without argument. |

## r1 -> r2 byte-diff summary

- `insert-r1.tex` (1cb3ce9f1b3734e8a4d93e21f97b0429c911ffbe, 8296 B) becomes `insert-r2.tex` (ce97c80345eb686961879ce8955add2e4f6db5c8, 8683 B), +387 B.
- CRLF count: 27 in both. The line structure is unchanged.
- A sentence-level difflib comparison gives 7 replace hunks (11 sentences) and no inserts or deletes. Every hunk is one of the findings above (M1 x2, M2, m1 x2, m2, m3 x2, N1, N3, N4). The title, displays, citations and closer are unchanged.
- `payload_src_r2.tex` is generated from `payload_src_r1.tex` by 12 asserted unique replacements (one of them an identity). The r1 source is untouched.

## Result (revised item 2 and the affected claims; the rest as r1)

Item 2, corrected per M1:
- A rotation-covariant `w`, with `J` of period `2 pi n` and the constant-Theta far field, is a direct sum of residue-class weighted shifts with offsets `c_r`. `Box` acts on block `(r,s)` as the `n = 1` chain with `l -> L = l + c_s - c_r`.
- `w` carries one copy of the twisted spectrum of `Tr rho_D^n` in each of its `n` columns if and only if the `n^2` blocks carry each twist `k/n` with multiplicity `n`.
- This holds if and only if the offsets are a coset of `(1/n)Z` mod 1, i.e. `w w^dag = 2 theta (J + c)`.
- Such `w` realises `(Tr rho_D^n)^n` (`ln Z_w - n^2 ln Z_1 = n W_n`), which has the same entropy because `W_1 = 0`.

Orbifold, corrected per M2: the Z_N-invariant fluctuations give `(N^2-1)/(12N)`, which is the flat-cone value at `n = 1/N`. The 136 tip term `(n-1)/(4n)`, derived in closed form there, equals `(1-N)/4` at `1/N` and is absent from that value. Nothing is claimed about the full 136 `R(n)` off its tested range.

Krein sign (N2): `Tr(e^{-tJ} - e^{-tJ0}) = int xi(lambda) d(e^{-t lambda})`, so `D(t) = -t int xi e^{-t lambda} d lambda ~ a t^{-a}` for `xi ~ -a lambda^a / Gamma(a+1)`.

Claim-classification rows changed:

| Claim | Class |
|---|---|
| Coset lemma: one copy of the `Tr rho_D^n` twist spectrum per column iff offsets are a coset of `(1/n)Z`, i.e. `w w^dag = 2 theta (J + c)`; `w` then realises `(Tr rho_D^n)^n`, with the same entropy | established (elementary; B6, B6b, A4, B8) |
| Twisted sectors other than `c_r = 1, l = 0` have the regular-branch constant | numerical evidence (C4, C6: decreasing differences at rates consistent with `t^{-a}`, `t^{-(1-a)}`; finite sample) |
| Orbifold `(N^2-1)/(12N)` equals the flat-cone value at `n = 1/N`; the 136 tip term is `(1-N)/4` there and absent | established identity (B9, B10 relabelled); consistency datum only |
| Dynamical no-go | established within: one complex coordinate, a single rotation generator, `N = infinity` weighted shifts, the classical sourceless equation, the far field `theta` in every class |

## Target and status

Unchanged from r1. Problem B: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." No label change.

## Proposed changes

### File 1: `chapters/appH-microscopic-proofs.tex`

- **Placement.** Insert `insert-r2.tex` immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism` (PRE L590).
- **Splice.** Canonical `text.replace(anchor, payload + anchor, 1)`. POST is recomputed independently by slicing.
- **Blank lines.** The joins are 137 paragraph | blank | payload | blank | anchor. The payload occupies POST L590-616 and the anchor moves to POST L617.
- No existing text changes.

LF view of `insert-r2.tex` (the integrated bytes are CRLF, ending CRLF CRLF):

```latex
\paragraph{R\'enyi trace of the constant-\(\Theta\) state and the coordinate matrix of its replica (conditional; not closure).}
Keep the block class and the notation of the two preceding paragraphs at \(n=1\), that is constant \(\Theta^{12}=\theta\) and \(\Theta^{34}\), with \(n_D=0\), one loop, \(\alpha=1\) and the \(\LUV^2\) term; then \(XX^\dagger=2\theta(N+1)\) for \(c=1\). The commutators \([x^a,x^b]\) are central, the coupling of the connection operator vanishes, and the scalar, connection and ghost operators act as \(\Box\) on every component. The Weyl map, built from the coordinate matrices alone, is a unitary map from Hilbert--Schmidt matrices to \(L^2(\mathbb R^4)\); it intertwines \(\Box\) with \(-(\Theta^{12})^2(\partial_1^2+\partial_2^2)-(\Theta^{34})^2(\partial_3^2+\partial_4^2)\), and the inner rotation \(\phi\mapsto e^{\mathrm i\beta N}\phi\,e^{-\mathrm i\beta N}\) with the rotation of the \((x^1,x^2)\) plane. Each component is therefore a free massless field. For the wedge algebra generated by these fields smeared with test functions supported in the wedge, the modular flow is the rotation~\cite{BisognanoWichmann1976}. Hence \(\operatorname{Tr}\rho_D^n\) is the trace of the rotation by \(2\pi n\), at integer \(n\) the product over twisted fields with monodromies \(e^{2\pi\mathrm ik/n}\)~\cite{CasiniHuerta2009}, with the vector index unrotated at integer \(n\) as in the paragraph on fermion replica gluing: the fixed-state replica.

\emph{Selected coordinate matrix.} Let the replica carry a self-adjoint \(J\) with simple spectrum \((\mathbb N_0+j_0)/n\), so that the rotation by \(2\pi n\) is the identity on the matrices, and a coordinate matrix \(w=x^1+\mathrm ix^2\) with \(e^{\mathrm i\beta J}we^{-\mathrm i\beta J}=e^{-\mathrm i\beta}w\). Then \(w\) lowers the index \(m\) of \(J\) by \(n\), so it lies in the \(\mathbb Z_n\)-invariant class generated by \(X^n\) and \(N\), and up to a diagonal unitary it is the direct sum over the residue classes \(m=np+r\) of weighted shifts. With constant \(\Theta^{12}\) away from the tip, \(\mu_{np+r}^2=2\theta(p+c_r)\) up to finitely many weights, with offsets \(c_r\). The operator \(\Box\) preserves each block \((r,s)\) and, away from the tip, acts on \(|np+r\rangle\langle n(p+\ell)+s|\) as the chain of the sector \(\ell\) of the \(n=1\) configuration with \(\ell\) replaced by \(L=\ell+c_s-c_r\) (exact). For \(w\) to carry one copy of the twisted spectrum of \(\operatorname{Tr}\rho_D^n\) in each of its \(n\) columns, the \(n^2\) blocks must carry each twist \(k/n\) with multiplicity \(n\). This requires every difference \(c_s-c_r\) to lie in \(\tfrac1n\mathbb Z\) modulo \(1\) and the \(c_r\) to be distinct modulo \(1\), so the offsets form a coset of \(\tfrac1n\mathbb Z\) modulo \(1\). Up to the labelling of the classes and tip data,
\[
  c_r=c+\frac rn,\qquad ww^\dagger=2\theta(J+c),
\]
the relation \(XX^\dagger=2\theta(N+1)\) of the \(n=1\) configuration with \(J\) of period \(2\pi n\). Then \(-L\) is the charge of the matrix element under \(J\), each column carries every angular momentum in \(\tfrac1n\mathbb Z\) once, and away from the tip the spectrum is that of a field on the flat cone of angle \(2\pi n\) with \(\rho\) regular. Equal offsets give \(n^2\) copies of the \(n=1\) configuration and no twist; the generator \(X^n\) of the replica built from the matrix algebra gives \(n'=1/n\), and the \(X\) of that replica has
\[
  XX^\dagger=\bigl((n+1)(N+c)\bigr)^{2/(n+1)},
\]
which for \(n\neq1\) is not of the displayed form.

\emph{Tip.} The twisted sectors are off-diagonal blocks, on which no trace is defined, so the zero-flux selection of the paragraph on the replica built from the matrix algebra does not apply to them. For \(c_r=1\) the \(\ell=0\) chain of the block \((r,s)\) is \(2\theta\) times the Laguerre Jacobi matrix of index \(a=c_s-c_r\in(0,1)\) minus \(\theta a\) at the tip site. The Laguerre \(m\)-function at threshold is \(1/a\), and \(1-\tfrac a2\cdot\tfrac1a=\tfrac12>0\), so there is no bound state and no zero-energy resonance. By Krein's spectral shift the heat-trace difference to the regular branch then decays as \(a(2\theta t)^{-a}\) at large proper time \(t\). The approach is a power law in \(t\), not exponential. The chains were diagonalised with \(2\times10^4\) and \(4\times10^4\) sites for \(a=\tfrac14,\tfrac13,\tfrac25,\tfrac12,\tfrac23,\tfrac34\). The difference agrees with the Krein integral to \(2\times10^{-4}\). For \(c_r\in\{\tfrac3{10},\tfrac12,\tfrac54,\tfrac43,\tfrac{17}{10},\tfrac52\}\) and for perturbed first six weights, the \(\ell=0\) and \(\ell=-1\) differences decrease at rates consistent with the tails \(t^{-a}\) and \(t^{-(1-a)}\), and sectors with \(\lvert L\rvert>1\) take \(\tfrac14-\lvert L\rvert/2\) with the Neumann end. Within these checks each twisted sector has the regular-branch constant, exactly for \(c_r=1\) and \(\ell=0\). With the sum over \(\ell\) as for the commutative cone, one column gives
\[
  \sum_{k=0}^{n-1}\Bigl(-\frac k{2n}\Bigl(1-\frac kn\Bigr)\Bigr)=\frac1{12}\Bigl(\frac1n-n\Bigr),
\]
the flat-cone term without the tip term \((n-1)/(4n)\). For the scalar, ghost, \(a^3\) and \(a^4\) components the \(n\) columns give \(\ln Z_w-n^2\ln Z_1=n(\ln Z_n-n\ln Z_1)\), so \(w\) realises \((\operatorname{Tr}\rho_D^n)^n\) for these components, with the same entropy. For the components \(a^1\pm\mathrm ia^2\) the coupling adds \(\mp2\theta a\) at the tip site of these sectors, and for one sign \(1-\tfrac{3a}2\cdot\tfrac1a<0\), a bound state below the continuum. For these two components \(w\) is therefore not a realisation of \(\operatorname{Tr}\rho_D^n\), whose replica is fixed by the first part.

\emph{Consequences, orbifold and dynamics.} In this class the area coefficient of \(\operatorname{Tr}\rho_D^n\) is \(c_A=N_{\mathrm{tot}}/6\), the value of the paragraph on the replica cone coefficient. With Dirac fields added as in the paragraph on fermion replica gluing, whose fixed-state value \(+\tfrac13\) is also their value on the replica built from the matrix algebra, \(c_A-c_T=4-n_D\). The coefficient \(-N_{\mathrm{tot}}/12\) of that replica, and the condition \(N_s+4n_D=14\), are not those of \(\operatorname{Tr}\rho_D^n\) of this state. The \(\mathbb Z_N\)-invariant fluctuations of the \(n=1\) configuration, \(\ell\in N\mathbb Z\), are by the Weyl map the fields on \(\mathbb C/\mathbb Z_N\); their relative constant is
\[
  \frac1N\sum_{k=1}^{N-1}\frac1{4\sin^2(\pi k/N)}=\frac{N^2-1}{12N},
\]
the value of \(\tfrac1{12}(\tfrac1n-n)\) at \(n=1/N\). The tip term \((n-1)/(4n)\) of the paragraph on the replica built from the matrix algebra is \((1-N)/4\) at \(n=1/N\) and is absent from this value. For rotation-covariant \(w\) as above, one complex coordinate and the classical equation \([w,[w,w^\dagger]]=0\) without sources, this equation holds if and only if \([w,w^\dagger]\) is \(n\)-periodic in \(m\), which gives \(\mu_{np+r}^2=(p+1)\mu_r^2\). The far field \(\theta\) of the state in every class then forces equal offsets, that is \(n\) untwisted copies. The selected \(w\) violates the equations of motion at most on the first \(n\) states, where \([w,w^\dagger]\) carries the offsets, and the replica built from the matrix algebra solves them nowhere for \(n\neq1\). In this class no twisted replica is on shell at the tip, so the step of~\cite{LewkowyczMaldacena2013} that replaces a regularised cone by a solution is not available, and a replica in which \(\Theta\) adjusts with \(n\) is not derived.

These statements are for the constant-\(\Theta\) member of the block class, the Gaussian order, the wedge algebra of fields smeared in the Weyl symbol, integer \(n\) with the continuation used for the commutative cone, the \(\LUV^2\) term and proper times large compared with the tip cell, and, for the Dirac fields, the conditions of the paragraph on fermion replica gluing. Beyond the Gaussian order the star product enters, and the transverse plane contains the Euclidean time of the modular flow. Field theories with noncommutativity between time and space have no perturbatively unitary S-matrix~\cite{GomisMehen2000}, so the Bisognano--Wichmann step is not available there by the same argument. These statements do not treat backgrounds with nonconstant \(\Theta\) at \(n=1\), wedge subsystems defined by spectral projectors or relational constructions, the gauge-sector modular flow beyond its components, edge modes or the measure of the matrix integral. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

### File 2: `bib/namcg.bib`

Unchanged from r1. The entry `GomisMehen2000` is appended as `old + b"\r\n" + new`. `bib-insert-r2.bib` is byte-identical to `bib-insert-r1.bib`.

### Stale-sentence audit

Unchanged from r1, and confirmed by the gatekeeper: L318, L357, L565 and L587 remain true, so no second splice is needed.

## Verification scripts

| File | Status in r2 |
|---|---|
| `verify_139_r2.py` | Copy of `verify_139.py` with only B10 relabelled and re-checked (M2). Section B10 now checks that the 136 tip term at `n = 1/N` is `(1-N)/4` and that the flat-cone value at `1/N` is `(N^2-1)/(12N)`. `verify_139.py` (2a2ffbb8...) is kept unchanged. |
| `verify_139_r2.out` | Default run: `SUMMARY: 0 failure(s)`, 5m24s (sha1 5f9f5021db07f07a279617d7d4077f97dcfd0469). An earlier r2 launch was interrupted when two copies ran concurrently on the same output file; its partial output was discarded and the clean rerun is the recorded one. |
| `make_139_r2.py` / `make_139_r2.out` | Copy of `make_139_r1.py` with r2 file names only. The r1 generator is kept (4ce38b4a...). Payload guards are CLEAN. All 18 payload controls and 6 bib controls FIRED, including the trailing-whitespace guard `[ \t]\r?\n`, which has a self-test plus an injected control. |
| `cert_139_r2.py` / `cert-139-r2.txt` | Copy of `cert_139.py` with r2 file names and probes for the changed sentences. |

**Certificate (`cert-139-r2.txt`).**
- pdflatex/bibtex/pdflatex/pdflatex, rc `[0,0,0,0]`, 462 pages.
- 0 undefined citations, 0 undefined references, 0 multiply defined, 0 bibtex warnings.
- One Overfull box: 1.215pt at lines 3592--3593, the baseline box shifted by +27 lines. None exceeds 2pt.
- PDF probes for the new wording, each found once: `in each of its n columns`, `realises (Tr`, `is absent from this value`, `decrease at rates consistent with`, `Within these checks each twisted sector`, `the conditions of the paragraph on fermion replica gluing`, `without sources`, `at most on the first n states`, `perturbatively unitary`, `with multiplicity n. This requires`.
- Removed r1 wording, each found 0 times: `differs from it by`, `no unitary S-matrix`.
- `'??'` 0. The anchor heading is found once.
- Throwaway repository with `core.autocrlf=input`: `git diff --check` rc=0, 0 lines. Control with an injected trailing space: rc=2 (`appH.tex:593: trailing whitespace.`). The scratch trees were removed.

**Reproduction pack** (from the repo root):
1. `python proposals/139-b-trrho-replica/verify_139_r2.py`
   - Expect `SUMMARY: 0 failure(s)`.
   - B4 `(1 - n**2)/(12*n)`.
   - B14 `[1/2, 0, -1/2]`.
   - C3 at `a = 1/2`: `D_chain = D_Krein = [0.10724 0.04727 0.01572]`.
   - T3 doublet minimum eigenvalue at `a = 1/2`: `-0.0587`.
2. Off-default run, within about 10 minutes: `python proposals/139-b-trrho-replica/verify_139_r2.py --alist 0.2,0.6 --tipc 0.4,1.6 --times 500,1500,5000`. This was not run for r2. Only B10 changed, and it is symbolic, so the r1 off-default output `verify_139_offdefault.out` (0 failures) still applies to every numerical section.
3. `python proposals/139-b-trrho-replica/make_139_r2.py`, which prints the pins below.
4. `python proposals/139-b-trrho-replica/cert_139_r2.py <dir outside the repo>`.

**Pin table**

| Object | sha1 | bytes |
|---|---|---|
| appH PRE (re-pinned immediately before generation) | 90412cc2ab5863e3d59267b835f9e3d24930c237 | 922920 |
| payload `insert-r2.tex` (CRLF=27) | ce97c80345eb686961879ce8955add2e4f6db5c8 | 8683 |
| appH POST `appH-spliced-139-r2.tex` | 9b974031c7d3c5eae3b5de06e8d1b8fffe78990e | 931603 |
| bib PRE (re-pinned) | 144d0d9b36aa1737a0dd84af5510c4c3ce602294 | 38306 |
| bib payload `bib-insert-r2.bib` (= r1) | c846bfb5d3700e6e9838ff4d8e84c79151637b02 | 347 |
| bib POST `namcg-spliced-139-r2.bib` | f2d38e2a90c7eab9fccb140d9673e8abedf923e5 | 38655 |
| `make_139_r2.py` (r1 generator kept: 4ce38b4a376948fea49e4f36ac917ce994ddcb39) | 2d6501de4420da7a2ea6fc000b610246a770316d | - |
| `verify_139_r2.py` (r1 kept: 2a2ffbb8d684211f61455aba46752766d27f146e) | c08e2342ab015297e39ee2b66b3e0dd97f695d55 | - |
| `cert_139_r2.py` (r1 kept: a7ced0c2666162672238d135a12ae11be667013a) | 6bcba7c91c000804fdca1a691aa8be9bf24cb04d | - |
| `insert-r1.tex` (unchanged) | 1cb3ce9f1b3734e8a4d93e21f97b0429c911ffbe | 8296 |

Anchor: PRE L590, POST L617. The payload occupies POST L590-616.

**Parallel item 140.** Item 140 is a citation package in the Problem G region and has not been integrated. Its passages do not overlap this anchor (appH L590, Problem B region). If 140 integrates first and changes appH or the bib, the integrator must re-pin PRE. The anchor-based canonical splice and the `old + "\r\n" + new` bib append remain valid as long as the anchor stays unique and the bib still ends `}\r\n`.

## Decisions Taken

1. **M1.** The gatekeeper's wording is adopted verbatim, and "for these components" is added at L14 to keep the doublet caveat that follows accurate.
2. **M2.** The tip-term formulation is adopted. B10 is relabelled to check only the closed-form tip term, without evaluating the truncated `R(n)` at `1/N`.
3. **m3.** The no-go hypotheses are placed inside the sentence that states the equivalence, so that the hypothesis class precedes the conclusion. The later sentence "In this class no twisted replica is on shell at the tip" is kept.
4. **N4.** Adopted. "Perturbatively unitary" is the exact scope of the fetched abstract.
5. **Separate r2 scripts.** The generator, verifier and certificate are new copies rather than in-place edits, so the r1 bytes and hashes remain auditable.

## Milestone assessment

**Routine.** The gatekeeper judged the package not a BREAKTHROUGH: the BW step makes the L286 working assumption precise at `f = 1`, and the selection lemma is elementary. This is recorded without further argument. The result is a consequential redirect for chain 3: `-4 kappa_X` must be sought against the fixed-state gap `4 - n_D`.

## Status-label recommendation

None. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

Unchanged from r1, with avenues ranked derivation-first:
1. Non-constant `f` (a perturbative modular Hamiltonian, or Hislop-Longo).
2. A relational or spectral-projector wedge.
3. A doublet gauge function.
4. A tip source or transverse coupling for the dynamical replica.
5. At the bottom, the fermion realisation in `w` and the interacting BW obstruction.

## Special instructions for the gatekeeper

- Confirm that the r1 -> r2 diff consists only of the 11 listed sentence changes. Running difflib on `insert-r1.tex` and `insert-r2.tex` gives 7 replace hunks.
- Re-check that the M1 wording does not attribute multiplicity `n` to `Tr rho_D^n`.
- Re-check that no live text evaluates `R(n)` at `1/N`.
- The scope, prohibitions and re-derivation items from r1 still apply.
