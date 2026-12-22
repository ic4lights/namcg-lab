# Proposal 255-b-w-relative-twist-response, round 2

## r1 -> r2 diff summary

Wording round. There is no new mathematics, and the verify outputs are not re-run: every r2 sentence is backed by
the pinned r1 outputs (`verify255_{A,B1,B2,C,E}_output.txt`, unchanged).

**Payload edits** (`payload_src_r1.tex` -> `payload_src_r2.tex`, made by `make_src_r2.py` with exactly-once asserted
replacements; there are six wording edits and three source rewraps, and the rewraps leave the whitespace-normalised
text unchanged):

| finding | r1 text | r2 text |
|---|---|---|
| F1 (major) | "Within these checks, no block of the cover then acquires a constant in its first-order response at any integer \(n\), and with the continuation used for the commutative cone the twist factor is unchanged." | "Then no block of the cover acquires a constant in its first-order response for \(n=2,3,4\) within the checks above, and for \(\beta=0\) none does at any \(n\) when \(h=0\), or, when \(h\) has finite support, for the blocks \((0,s)\) with \(\ell=0\). If this holds at every integer \(n\), the twist factor is unchanged with the continuation used for the commutative cone." |
| F1 (major) | "Hence \(\delta S_D\big\|_{\LUV^2}=0\) along them" | "Under that premise \(\delta S_D\big\|_{\LUV^2}=0\) along them" (verbatim) |
| F2 (major) | "The vanishing uses neither ... At first order about the constant block, the \(\LUV^2\) term ... is therefore stationary by conservation of the symplectic flux, and it distinguishes no fixed-volume class." | the gatekeeper's F2 snippet, verbatim ("The vanishing of \(\delta A_G(\Sigma)\) uses neither ... on the directions to which the area formula applies ... stationary whenever the flux vanishes, by conservation of the symplectic flux, and its stationarity selects no fixed-volume class.") |
| F3 (minor) | "\(1-\tfrac a2\cdot\tfrac1a\neq0\)" | "\(1-\tfrac a2\cdot\tfrac1a=\tfrac12\)" (verbatim) |
| F4 (minor) | "\(\rho_V(\lambda)=O(\lambda^2)\) wherever" | "\(\rho_V(\lambda)=O(\lambda^2)\) for \(V\) of finite support wherever" (verbatim) |
| F5 (minor) | profile list for "\(n=2,3,4\)"; the \(\lvert\ell\rvert\le40\) sum; the \(n=1\) block "at any \(t\)" | all three F5 snippets, verbatim. There are two further scope qualifiers of the same kind: "for \(g=(x+1)e^{-x/8}\) the diagonal blocks decay as \(t^{-2}\)" and "for \(n=2,3\) its responses decay" (common shift). |

**Deviations from the snippets (accuracy):**
- **F1, the exact all-\(n\) clause.**
  - *Snippet:* "and none does at any \(n\) for \(g=x+1\), or, when \(h\) has finite support, for the blocks
    \((0,s)\) with \(\ell=0\)".
  - *r2:* "and for \(\beta=0\) none does at any \(n\) when \(h=0\), or, when \(h\) has finite support, for the blocks
    \((0,s)\) with \(\ell=0\)".
  - *Reason.* The sentence's subject is the full profile \(g=\alpha(x+1)+\beta+h\).
    - The exact all-\(n\) argument for the \((0,s)\), \(\ell=0\) blocks is the threshold statement "\(\rho_V=O(\lambda^a)\)
      for \(V\) of finite support", plus linearity in \(g\) and \(dK=K\) for the \(\alpha\) part. It does not cover
      the common shift \(\beta\): the pull-back of \(g=1\) changes every site, so its \(V\) does not have finite
      support. The \(\beta\) part is numerical only (B2, \(n=2,3\)).
    - The snippet's wording leaves \(\beta\) unqualified in the second alternative, so it would assert an exact
      all-\(n\) statement for \(\beta\neq0\).
    - \(\beta=0\), \(h=0\) is \(g=\alpha(x+1)\). This contains the snippet's \(g=x+1\) and is exact for every
      \(\alpha\), because the response is linear in \(g\) and \(dK=K\).
- **F1, "within the checks above" instead of "within these checks".** This points to the numerics paragraph, which
  after F5 lists which profile was run at which \(n\). The common shift was run at \(n=2,3\) and three of the four
  \(h\) profiles at \(n=3\) only, so "for \(n=2,3,4\)" holds for the union of the checks above, not for every
  profile at each \(n\). The F5 additions make that union explicit.
- **F5, the two extra qualifiers.** Diagonal blocks were checked only with \(g=(x+1)e^{-x/8}\) (B2: \(n=2\) (1,1),
  \(n=3\) (1,1),(2,2)). The common shift was checked at \(n=2,3\) (B2). Both are the same kind of fix as F5.
- **Source rewraps.** Three LF-source line breaks were moved so that every body line is at most 120 bytes. This
  changes no wording.

**F6 (record-only), acknowledged.**
- The r1 pinned outputs carry an `rc=0` line that the scripts do not print. I left the r1 files untouched. The new
  r2 output files (`gen_output_r2.txt`, `check_quoted_255_r2_output.txt`, `cert_255_r2_output.txt`) contain only
  script output, with no `rc=` lines.
- The repeated closer on consecutive paragraphs and the L3459 reading are acknowledged; no edit was made.

**Re-checks:** generator (kit guards plus all controls, a new review-wording guard, backslash survival), independent
POST, quote-check (repinned claims; the numeric tokens are unchanged, 7/7), and the out-of-repo certificate
(0 undefined, 0 Overfull > 2pt).
- **New pins:** INS `5f8280b28e1b14d3881bf60638f3fa0582e7014b` / 9,292 B / 102 CRLF; POST
  `880697581c5247a78c67c0dae838c3fc061cb2df` / 1,432,597 B.

## Response to review-r1

| finding | severity | action |
|---|---|---|
| F1 | major | Applied, with the "Under that premise" replacement verbatim. The all-\(n\) persistence is now an explicit premise. The exact all-\(n\) clause is narrowed to \(\beta=0\) (deviation explained above). Guard phrases F1a-F1d; r1 phrases F1-old and F1-hence must be absent. |
| F2 | major | Applied verbatim. Guard phrases F2a-F2c; "The vanishing uses neither" and "distinguishes no fixed-volume class" must be absent. The cert probe "conservation of the symplectic flux" still hits 1. |
| F3 | minor | Applied verbatim (guard F3; `\tfrac1a\neq0` absent; the backslash-survival token list now pins `\tfrac1a=\tfrac12`). |
| F4 | minor | Applied verbatim (guard F4). |
| F5 | minor | All three snippets applied verbatim, plus two same-kind qualifiers (guards F5a-F5f; four r1 phrases must be absent). Quote-check claims repinned: B1 gB, B2 gA, C1 gA (finite support, "any \(t\)"), C1 gB ("within these checks"), and the common shift at n=2 and n=3. |
| F6 | record | Acknowledged; the r2 outputs carry no `rc=` lines. |

## Result

The mathematics is unchanged from r1 (see `proposal-r1.md`, "Result"). The r2 payload states the scope more exactly:
1. **Exact-twist response of `w`.**
   - *Exact for every `n`:* the responses for `g = alpha(x+1)` (`dK = K`), and for `h` of finite support on the
     `(0,s)`, `l = 0` blocks (threshold).
   - *Numerical within the checks:* everything else. That is `n = 2,3,4` with `g_B`; `n = 3` with `g_A`, `g_C` and
     `g_D`; the common shift at `n = 2, 3`; and the diagonal blocks with `g_B`.
   - The twist factor is unchanged, and `delta S_D|_{LUV^2} = 0` holds component by component, **under the explicit
     premise** that no block acquires a constant at every integer `n`. It also needs the transport rule and the
     commutative-cone continuation.
2. **Flux part.**
   - The vanishing of `delta A_G(Sigma)` for zero-flux `delta omega` is kinematic. It uses neither `delta rho = 0`
     nor the field equations.
   - The entropy statement holds only on the directions to which the DtN area formula applies (rotation-invariant
     `delta rho = 0`). There the whole-plane `LUV^2` entropy is stationary whenever the flux vanishes, and that
     stationarity selects no fixed-volume class.
   - For a bounded `D` the change is `-(2/theta2) oint_{dD} iota* varpi`.

**Not established:** the same as in r1. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Unchanged from r1. Re-verified this round:
- The live appH sha1 is `4346586cce850c3db2e9ca5bae728066a064f5ce` / 1,423,305 B, equal to PRE.
- The ledger label (appH L2203-2205) is unchanged: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
  CONDITIONAL."
- The critical-path set is A, B, C, D1, E, F, G-derived and N, as in review-r1. There is no discrepancy.
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma plus a bounded redirect. Not DERIVED.

## Source reading

**Coverage: digest + targeted reads** (wording round).
- I re-read `review-r1.md`, `proposal-r1.md`, `JOURNAL.md`, the r1 payload/generator/quote-check and the pinned
  verify outputs B1, B2 and C. Those outputs are the evidence for the new F5 scope statements.
- I re-hashed appH (equal to PRE), and the anchor is unchanged (unique, PRE L2603).
- No other manuscript passage is relied on beyond those read in r1. **Unreadable files:** none.

## Research and reasoning

No new mathematics. Sections 1-6 of `proposal-r1.md` stand, with the following corrections to its prose, which match
F1/F5:
- **Section 1 "Numerics" bullet and section 3 "C".**
  - "The `n = 1` block response is exactly 0" holds exactly for `g` of finite support (the item-254 lemma). For
    `g_B` it is numerical: `|.| <= 5.3e-11` at `t <= 80` and `1.6e-14` at `t = 320`, with `M = 3000`.
  - "four profile classes" holds for `n = 3`. For `n = 2, 4` only `g_B` was run.
- **Section 4 "Every block has ... at every integer n".** This is exact only for `g = alpha(x+1)`, and for finite-support
  `h` on the `(0,s)`, `l = 0` blocks. Otherwise it holds for `n = 2,3,4` within the checks, and at every integer `n`
  it is the stated premise of the conditional claim (row 8 below).

The gatekeeper's off-default runs (n = 5, 8; l = +1; other profiles) agree with the premise but are likewise finite.
They are not cited in the payload.

## Claim classification

As in r1, with rows 4, 5, 8, 11 and 12 restated:

| # | claim | class |
|---|---|---|
| 1 | Duhamel / Abelian: large-t constant of the first-order response = `-rho_V(0+)` | established identity |
| 2 | Laguerre tip responses `-vt(1+t)^{-1-alpha}`; adjoint `-2kt/(1+t)^3` | established (exact) |
| 3 | block (0,s), l=0 chain = Laguerre(a) - a/2 at the tip; `1 - (a/2)(1/a) = 1/2`; density `4 lam^a/Gamma(1+a)`; no constant for finite-support V, every n | established (exact; Aronszajn-Krein), numerically confirmed (A4) |
| 4 | diagonal blocks: `V 1 = 0`; `rho_V = O(lam^2)` for finite-support V where the tip density is bounded | established mechanism; exact at alpha=0; t^-2 numerical for g_B (n=2,3) |
| 5 | twisted sectors with r>0, the other profiles, the common shift: response decays as `t^{-|L|}`, no ln K | numerical within these checks (n=2,3,4 for g_B; n=3 for g_A, g_C, g_D; n=2,3 for the shift) |
| 6 | rescaling `g = x+1`: `dK = K`, response `t d_t H` | established (exact, every n) |
| 7 | `w w^+ = Phi(J)` is the Poisson-limit pull-back of the radial profile | conditional (transport rule; that it realises `Tr rho_D^n` of the deformed state is unresolved) |
| 8 | twist factor unchanged, `delta S_D|_{LUV^2} = 0` along `g = alpha(x+1)+beta+h`, component by component | conditional result (on 7, on the explicit premise that no block acquires a constant at every integer n, and on the continuation used for the commutative cone) |
| 9 | first-order G-area density on Sigma = `-(2/theta2) iota* delta omega` for every varpi | established identity (Poisson limit, `G^{-1} = Theta Theta^T`) |
| 10 | `delta A_G(Sigma) = -(2/theta2)` x flux; zero for `iota* varpi = o(1/R)` and compact `delta omega`; uses neither delta rho = 0 nor field equations | established (Stokes, `H^2_c(R^4)=0`) |
| 11 | `delta S_D|_{LUV^2} = 0` on rotation-invariant delta rho = 0 directions with zero flux | conditional (integrated DtN formula and its premises; only on the directions to which it applies) |
| 12 | on those directions the whole-plane LUV^2 entropy's stationarity selects no fixed-volume class at first order about the constant block | conditional consequence (bounded: K1-K6) |
| 13 | `delta S_D = 0` from dynamics for the allowed class; ass:EE; emergent-metric relation | unresolved |

## Proposed changes

**File:** the problem-ledger appendix source (`appH-microscopic-proofs.tex`). There is one insertion; nothing is
deleted or replaced.
- **Anchor (unchanged from r1):** the payload goes immediately before the unique line (count 1, PRE L2603):

      \paragraph{The interface-deformed cone operator (model classification; not closure).}

  That line is preceded by a blank line and then by the item-254 paragraph (PRE L2519-2601). The generator asserts
  both facts. All existing text is kept.
- **Payload:** `payload_src_r2.tex` (LF, 9,189 B, sha1 `889866187c38642e2cd253dd28e118ab3efd8778`). It is converted
  to `payload_r2_crlf.tex` (9,292 B, 102 CRLF, sha1 `5f8280b28e1b14d3881bf60638f3fa0582e7014b`), which equals the LF
  source in CRLF form plus one CRLF for the blank separator line.

```latex
\paragraph{The response of the cover \(w\) at finite twist under the pull-back of radial profiles, and the flux of \(\delta\omega\) through \(\Sigma\) (derivation within the class; not closure).}
Keep the setting of the preceding paragraph and take \(2\theta=1\). For a rotation-invariant configuration with
\(XX^\dagger=\Phi(N)\) at \(n=1\), let the cover carry \(ww^\dagger=\Phi(J)\), that is \(\mu_{np+r}^2=\Phi(p+r/n)\).
For \(\Phi(x)=x+1\) this is the coordinate matrix \(w\) of the paragraph on the R\'enyi trace. In the Poisson limit,
where \(XX^\dagger\) is \(r^2\) and \(N\) counts the enclosed symplectic area, it is the pull-back of the radial
profile to the \(n\)-sheeted cover, which at a given \(J\) encloses \(n\) times the area enclosed at \(N=J\); whether
it realises \(\operatorname{Tr}\rho_D^n\) of the deformed state is not shown here. Let \(\Phi(x)=x+1+\varepsilon g(x)\).
In the block \((r,s)\) and the sector \(\ell\), with \(L=\ell+(s-r)/n\), the chain \(K\) of the paragraph on the
R\'enyi trace then changes at first order in \(\varepsilon\), exactly in the twist, by a symmetric Jacobi matrix \(V\),
and its heat trace changes by
\[
  -t\operatorname{Tr}\bigl(Ve^{-tK}\bigr)=-t\int_0^\infty e^{-t\lambda}\rho_V(\lambda)\,\mathrm d\lambda ,
\]
where \(\rho_V\) is the density of the measure \(\operatorname{Tr}(V E_K(\cdot))\) and \(E_K\) is the spectral measure
of \(K\). If \(\rho_V\) is continuous at \(0\), this tends to \(-\rho_V(0^+)\) as \(t\to\infty\). No expansion in the
displacement \(\Delta_n\) of the preceding paragraph is made.

\emph{Threshold.} For the Laguerre Jacobi matrix of index \(\alpha\), with diagonal \(2m+1+\alpha\) and off-diagonal
\(-\sqrt{(m+1)(m+1+\alpha)}\), the spectral measure of the tip site is
\(\lambda^\alpha e^{-\lambda}\,\mathrm d\lambda/\Gamma(1+\alpha)\), so a potential \(v\) at the tip site gives exactly
\(-vt(1+t)^{-1-\alpha}\): a constant \(-v\) for \(\alpha=0\) and decay as \(t^{-\alpha}\) for \(\alpha>0\). The chain of
the block \((0,s)\) with \(\ell=0\) is this matrix with \(\alpha=a=s/n\) minus \(a/2\) at the tip site. Since
\(1-\tfrac a2\cdot\tfrac1a=\tfrac12\), as in the paragraph on the R\'enyi trace, its spectral density at the tip site is
\(4\lambda^a/\Gamma(1+a)\) to leading order, and its generalised eigenvectors stay finite on each site as
\(\lambda\to0\). Hence \(\rho_V(\lambda)=O(\lambda^a)\) for every \(V\) of finite support, and the response decays as
\(t^{-a}\). In an untwisted sector with \(\ell=0\) the generalised eigenvector at \(\lambda=0\) is the constant
sequence, the coefficients of the identity, which every operator \(\Box\) annihilates. A deformation of a diagonal block
therefore has \(V\) annihilating it, and since \(V\) is symmetric, \(\rho_V(\lambda)=O(\lambda^2)\) for \(V\) of
finite support wherever the spectral density at the tip site is bounded, as for \(\alpha=0\) above.

The chains of the cover were evaluated with up to \(2\times10^5\) sites, for every block with \(r<s\) and the sectors
\(\ell=0,-1\), for \(n=2,3,4\) with \(g=(x+1)e^{-x/8}\), and for \(n=3\) with \(g\) of finite support, a bump at
\(x=20\) and \(g=(x+1)^{-3/2}\). In each case the response decays as \(t^{-\lvert L\rvert}\) between \(t=3\times10^3\)
and \(3\times10^4\), and for \(g=(x+1)e^{-x/8}\) the diagonal blocks decay as \(t^{-2}\). Summed over
\(\lvert\ell\rvert\le40\) at \(t\le320\), the response to \(g=(x+1)e^{-x/8}\) does not change when the number of sites
kept is doubled from \(1500\). For \(g\) of finite support the block with \(r=s=0\), the configuration at \(n=1\), has
no first-order response at any \(t\), as the statement of the preceding paragraph on displacements of finite support
requires, and for \(g=(x+1)e^{-x/8}\) it vanishes within these checks. For \(g=x+1\) the change of each chain is the
chain itself, so the response is \(t\,\partial_t\) of the heat trace and has no constant. A common shift \(g=1\) leaves
\(L\) unchanged, and for \(n=2,3\) its responses decay. The same shift applied
to the classes \(s\) alone changes \(L\) and leaves a constant.

\emph{Entropy.} Take \(g=\alpha(x+1)+\beta+h\), with \(\alpha\) and \(\beta\) constant and \(h\) as above. Then no
block of the cover acquires a constant in its first-order response for \(n=2,3,4\) within the checks above, and for
\(\beta=0\) none does at any \(n\) when \(h=0\), or, when \(h\) has finite support, for the blocks \((0,s)\) with
\(\ell=0\). If this holds at every integer \(n\), the twist factor is unchanged with the continuation used for the
commutative cone. That factor is the column sum
\(\tfrac1{12}(\tfrac1n-n)\), which gives \(\tfrac16\) per component. Since \(\Theta^{34}\) is constant, the operator of
each component is the sum of an \((x^1,x^2)\) part and an \((x^3,x^4)\) part. The \(\LUV^2\) term of the entropy is
therefore the twist factor times the factor of the transverse plane, which these deformations leave unchanged.
Under that premise \(\delta S_D\big|_{\LUV^2}=0\) along them for each of the scalar, ghost, \(a^3\) and \(a^4\)
components separately, and so for any weighting of these components, the ghost weight included.
Computed at finite twist, the response is finite
as \(K\to\infty\), unlike its expansion in \(\Delta_n\). These deformations change \(\rho\). Within the block class
with constant \(\Theta^{34}\) the only direction with \(\delta\rho=0\) is the constant relative rescaling of the two
blocks, along which the twist factor is unchanged and the response is the area term alone.

\emph{Flux through \(\Sigma\).} Keep the Poisson limit, the constant block \(\bar\Theta\) and
\(\omega=\bar\omega+\varepsilon\,\mathrm d\varpi\) of the paragraph on rotation-covariant directions, but with
\(\varpi\) arbitrary, and take \(G^{-1}=\Theta\Theta^{\mathrm T}\), the form that gives the block metric of the
paragraph on the modular flow of the block class. The mixed components of \(G^{-1}\) on \(\Sigma\) are then of first
order, but they do not enter the induced metric at first order. For every \(\varpi\),
\[
  \delta A_G(\Sigma)=-\frac2{\theta_2}\int_\Sigma\iota^*\delta\omega
  =-\frac2{\theta_2}\lim_{R\to\infty}\oint_{\lvert y\rvert=R}\iota^*\varpi ,
\]
with \(\iota\) the inclusion of \(\Sigma\) and \(y=(x^3,x^4)\). This is \(-2/\theta_2\) times the flux of
\(\delta\omega\) through \(\Sigma\), while \(\delta\rho\) is proportional to
\(\theta_1\delta\omega_{12}+\theta_2\delta\omega_{34}\). A prefactor of \(G^{-1}\) that is a function of \(\rho\) would
add a multiple of \(\delta\rho\). The flux vanishes whenever \(\iota^*\varpi\) decays faster than \(1/R\), in particular
whenever \(\delta\omega\) has compact support, since a closed two-form of compact support on \(\mathbb R^4\) is the
exterior derivative of a one-form of compact support. With the area formula of the paragraph on the
Dirichlet-to-Neumann data, \(\delta S_D\big|_{\LUV^2}=0\) on every rotation-invariant direction with \(\delta\rho=0\)
and no flux through \(\Sigma\). Such directions with nonconstant area density exist. With \(q=(x^3)^2+(x^4)^2\) and
\(k=(1-2(x^3)^2)e^{-q}\), the choice
\[
  A=-\frac{\theta_2}{2\theta_1}\,e^{-r^2}k,\qquad
  B_4=(1-r^2)\,e^{-r^2}x^3e^{-q},\qquad
  B_3=C=0
\]
has \(\delta\rho=0\), \(\delta\omega_{34}|_\Sigma=k\) and \(\int_\Sigma k\,\mathrm d^2x=0\). The constant relative
rescaling carries the flux \(\delta\omega_{34}\) per unit coordinate area, and a restriction \(\iota^*\varpi\) that
decays as \(1/R\) carries a finite flux.

The vanishing of \(\delta A_G(\Sigma)\) uses neither \(\delta\rho=0\) nor the field equations, and
\(\int\delta\rho\,\mathrm d^4x\) also vanishes for \(\delta\omega\) of compact support. At first order about the
constant block, on the directions to which the area formula applies, the \(\LUV^2\) term of the entropy of the whole
plane \(\Sigma\) is therefore stationary whenever the flux vanishes, by conservation of the symplectic flux, and its
stationarity selects no fixed-volume class. For a bounded region \(D\subset\Sigma\) the change of \(A_G(D)\) is
\(-(2/\theta_2)\oint_{\partial D}\iota^*\varpi\), which does not vanish in general.

These statements are for infinite matrix size with \(K\) Fock states kept, the constant-\(\Theta\) block background,
the cover \(w\) with the rule \(ww^\dagger=\Phi(J)\), the components that \(w\) realises and the Gaussian order. They
are first order in \(\varepsilon\) and of all orders in the twist, and they use heat traces at proper times large
compared with the tip cell and the continuation used for the commutative cone. For the flux they use the Poisson
limit, first order about the constant block, \(G^{-1}=\Theta\Theta^{\mathrm T}\), and the area formula with fixed
proper-time limits under the premises of the paragraph on the Dirichlet-to-Neumann data. They do not show that the
cover with \(\Phi\neq x+1\) realises \(\operatorname{Tr}\rho_D^n\) of the deformed state. They do not treat the
components \(a^1\pm\mathrm ia^2\), the logarithmic and finite terms, second order, bounded regions, nonconstant
backgrounds, Moyal corrections or edge modes, and they do not derive Assumption~\ref{ass:EE}. Problem~B remains open
and PROGRAMME CONDITIONAL.
```

**Notes on the payload (re-checked for r2).**
- The only `\ref` is still `ass:EE` (defined once, ch06:71). There is no `\label` and no `\cite`, and "PROGRAMME"
  occurs once.
- The named paragraphs are unchanged from r1, and all exist.
- One scoped status sentence closes the block, and no label is touched.
- **Stale passages elsewhere:** none (as in r1; review-r1 F6 confirms L3459 needs no edit).

## Verification scripts

All are in `proposals/255-b-w-relative-twist-response/` and run from the repository root. The r1 files are kept
unchanged.

| script | what it checks |
|---|---|
| `verify255.py A/B1/B2/C/E` | unchanged from r1, and not re-run (no mathematical change). Pinned outputs `verify255_*_output.txt`. |
| `make_src_r2.py` (new) | derives `payload_src_r2.tex` from `payload_src_r1.tex` by six exactly-once F1-F5 replacements plus three whitespace-only rewraps (each asserted to be whitespace-equivalent) |
| `gen_payload_255_r2.py` (new) | everything the r1 generator checks (kit guards + 22 kit controls; backslash survival with 3 controls, where `\neq0` is replaced by `\tfrac1a=\tfrac12` in the token list; label words; single PROGRAMME; no label/cite; display balance; inline split; line length <= 120; scope-forbidden with 4 controls; required scope phrases, updated to the r2 wording; numeric-token pin; decimal guard), plus a **review-wording guard**: 15 F1-F5 phrases must be present and 10 replaced r1 phrases absent, whitespace-normalised. Its controls delete each new phrase (15 fire) and re-inject each old phrase (10 fire). Canonical splice; POST by slicing. |
| `check_quoted_255_r2.py` (new) | as in r1, with the payload set to r2 and the claims repinned (28 claims; numeric tokens unchanged, 7); 4 controls |

### Reproduction pack

    python proposals/255-b-w-relative-twist-response/make_src_r2.py
        -> payload_src_r2.tex written: 6 edits, 9189 B
    python proposals/255-b-w-relative-twist-response/gen_payload_255_r2.py      (output pinned in gen_output_r2.txt)
    python proposals/255-b-w-relative-twist-response/check_quoted_255_r2.py     (output pinned in check_quoted_255_r2_output.txt)
    python scripts/payload_kit.py cert <scratch-outside-repo> <appH repo path>=proposals/255-b-w-relative-twist-response/appH-spliced-r2.tex --probe "flux of" --probe "conservation of the symplectic flux"

(`<appH repo path>` is the repository-relative path of `appH-microscopic-proofs.tex` in the chapter directory.)

**Expected generator lines** (`gen_output_r2.txt`):

    payload guards: CLEAN ; CTRL-FIRED x22 (bom ... orphan-name)
    CTRL backslash-survival FIRED x3 ; label-words ; single-PROGRAMME ; no-label/no-cite ; display-balance (3 displays)
    CTRL inline-split ; source-line-length (longest body line = 120) ; scope-forbidden x4
    CTRL required-scope FIRED on altered "selects no fixed-volume class"; 7 required phrases present
    CTRL review-wording FIRED on deletion of each of the 15 F1-F5 phrases
    CTRL review-wording FIRED on re-injection of each of the 10 replaced r1 phrases
    quoted numeric tokens in payload: 1500 20 2\times10^5 320 3\times10^3 3\times10^4 40
    CTRL decimal guard FIRED on injected 0.5 ; CTRL numeric-token pin FIRED on injected t<=640
    PRE   sha1 4346586cce850c3db2e9ca5bae728066a064f5ce  1423305 B
    INS   sha1 5f8280b28e1b14d3881bf60638f3fa0582e7014b  9292 B  CRLF=102
    POST  sha1 880697581c5247a78c67c0dae838c3fc061cb2df  1432597 B
    anchor PRE line 2603, POST line 2705 ; payload POST lines 2603-2704
    GENERATOR DONE

**Independent POST** (outside the kit: `pre[:i] + payload + pre[i:]`, with `i` the byte offset of the anchor):

    Independent POST 880697581c5247a78c67c0dae838c3fc061cb2df 1432597 equals spliced file: True PRE 4346586cce850c3db2e9ca5bae728066a064f5ce 1423305
    payload == CRLF(src) + CRLF: True ; backslashes src/payload 580/580 ; ascii True ; bare LF 0 ; blank line before anchor in POST: True

**Quote check** (`check_quoted_255_r2_output.txt`):

    claims checked: 28, numeric tokens pinned: 7
    CTRL wrong-number FIRED
    CTRL missing-PASS-line FIRED
    CTRL FAIL-line FIRED
    CTRL unpinned-token FIRED
    QUOTE CHECK PASS

**CERT** (`cert_255_r2_output.txt`; the scratch tree was outside the repository and has been removed):

    880697581c5247a78c67c0dae838c3fc061cb2df appH-microscopic-proofs.tex (1432597 B)
    sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
    undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
    bibtex Warning--: 0
    Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
    Output written: 599 pages, 4237213 bytes
    probe 'flux of': 17
    probe 'conservation of the symplectic flux': 1
    throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
    control (trailing space injected): git diff --check rc=2 -> FIRED
    scratch trees removed: True
    CERT PASS

So the margin is clean after the edits: no Overfull \hbox (total 0, max 0.000pt).

### File hashes (round 2)

    889866187c38642e2cd253dd28e118ab3efd8778  payload_src_r2.tex (LF, 9,189 B; equals the latex block above)
    5f8280b28e1b14d3881bf60638f3fa0582e7014b  payload_r2_crlf.tex (9,292 B, 102 CRLF)
    880697581c5247a78c67c0dae838c3fc061cb2df  appH-spliced-r2.tex (1,432,597 B)
    b7269e6caa2e393b4c4efd235ff8c1db7f88ba06  make_src_r2.py
    657539e3c4ce602365cba1811431f13d0ce5888d  gen_payload_255_r2.py
    f31281f0b3d186b0bd6e827f678cfaa45b55164d  check_quoted_255_r2.py
    9f9b1a77270a7857965d1cdd02ad523cef630bba  gen_output_r2.txt
    3faf60bf43caa7419301fcaca9e94efd11a6fbd3  check_quoted_255_r2_output.txt
    2768938dc83aca5438e5f98702f3be56b863b6c5  cert_255_r2_output.txt
    (r1 files unchanged: payload_src_r1.tex 4d2a03ea..., payload_r1_crlf.tex 53e0c9b9..., appH-spliced-r1.tex 1665c867...,
     gen_payload_255.py 02dab875..., check_quoted_255.py d7c9144c..., verify255.py 640839ff...)

## Decisions Taken

- **D1-D5:** unchanged from r1.
- **D6 (F1 exact clause).** The exact all-`n` clause is narrowed to `beta = 0` instead of copying the snippet's
  unqualified alternative.
  - Reason: the threshold argument needs `V` of finite support, and the common shift does not give that. This
    choice favours accuracy, which is what the derivation needs.
  - Rejected: (a) the verbatim snippet, which implies an exact all-`n` statement for `beta != 0`; (b) dropping
    `beta` from `g`, which would discard checked numerical content.
- **D7 (F5 extensions).** Two same-kind scope qualifiers were added: diagonal blocks for `g_B`, and the common shift
  for `n = 2,3`. Rejected: leaving them implicit, which would repeat F5's defect.
- **D8 (F6).** The r1 files are kept as they are (auditable). The new r2 output files carry no `rc=` lines.

## Milestone assessment

Unchanged. The gatekeeper assigned **M2** in review-r1 (the redirect: the first-order whole-plane `LUV^2` entropy
cannot yield a fixed-volume stationarity condition within K1-K6). The r2 wording makes the conditions of that
redirect explicit but does not change it. **Not a breakthrough.**

## Status-label recommendation

- **Critical path:** A, B, C, D1, E, F, G-derived, N.
- **Problem B:** stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

## Author decision needed

None.

## Remaining open step

Unchanged from r1, with the open relaxations ranked as in review-r1:
1. Bounded regions (relax K2).
2. Nonconstant background (relax K4).
3. Supporting steps:
   - that `w_Phi` realises `Tr rho_D^n`;
   - an analytic `rho_V = O(lam^{|L|})` for `r > 0` chains. This would turn the F1 premise into a theorem.
4. Second order.
5. Log and finite terms.
6. Record-only items.

## Special instructions for the gatekeeper

- **Revision-round scope:** the payload diff (above and in `make_src_r2.py`) and these re-checks.
- **Re-check the F1 deviation (D6).** The `(0,s)`, `l = 0` exact clause now requires `beta = 0`. Confirm that the
  pull-back of `g = 1` gives `V` without finite support (every `mu^2` shifts), so the threshold lemma does not apply
  to it.
- **Must not be asserted:**
  - that the all-`n` persistence is shown;
  - that the entropy statement holds off the DtN domain;
  - that stationarity is derived from the dynamics;
  - that the fixed-volume class is selected.

  The review-wording guard and the scope-forbidden guard enforce these.
- **Integrator instruction (on ACCEPT).**
  1. Check that the live appendix source `appH-microscopic-proofs.tex` has PRE sha1 `4346586c...` / 1,423,305 B.
  2. Insert the bytes of `payload_r2_crlf.tex` immediately before the unique line
     `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, as
     `post = pre[:i] + payload + pre[i:]`.
  3. Expect POST `880697581c5247a78c67c0dae838c3fc061cb2df` / 1,432,597 B, byte-equal to `appH-spliced-r2.tex`.
     No other file changes.
  4. Run `python scripts/build_check.py`.
