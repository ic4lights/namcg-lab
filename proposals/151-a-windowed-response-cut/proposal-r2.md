# Proposal 151-a-windowed-response-cut, round 2

Target edge: `A.map.rank4-windowed-response-cut` (chain-4 head, rank 2, child of
`A.map.rank4-dictionary-free-cut` from review-150-r1 avenue 1, frontier.yaml
POST-75 header): compute/characterise the windowed response of the dictionary-free
cut family \(P_\psi=\mathbf 1_{H_\psi}(X_2,X_3)\) at the rank-4 \(A_{4,12}\)
background using only integrated structure, without invoking Assumption
`ass:dictionary` at the input stage. Round 2 applies the review-r1 required
revisions (payload profile pinning, sourcing correction, three numeric
corrections, optional \(R_\theta\) naming); no new mathematics.

## Result

For the rank-4 stationary point of the integrated manuscript, with the trace
identity, the pairing identity and the cut family taken from the two preceding
paragraphs (items 145 and 150) and with **no use of Assumption~\ref{ass:dictionary}
at input**, the package derives the response theory of the cut family to a
nonnegative window \(\chi\) in the symbol class of item 145:

1. \(N(\psi;\chi):=\operatorname{Tr}(Q(\chi)P_\psi)\) is defined for every \(\psi\)
   (\(Q(\chi)\) trace class by the preceding paragraph; \(P_\psi\) a projection), and
   \[
   N(\psi;\chi)=\frac{1}{(2\pi)^2}\int_\Omega\rho\,\chi\,\mathbf 1_{H_\psi}\,\mathrm d^4x,
   \qquad \rho=\ell^{-2}r^{-2},
   \]
   the trace formula extended from smooth symbols to the half-plane symbol by strong
   limits of the bounded factor and dominated convergence (boundary line
   \(\rho\)-null).
2. With \(w_\chi(r,\varphi)=\iint\chi\,\mathrm dx_0\,\mathrm dx_1\) over the fibre above
   \((x_2,x_3)=(r\cos\varphi,r\sin\varphi)\),
   \(N(\psi)=\int_\psi^{\psi+\pi}g_\chi(\varphi)\,\mathrm d\varphi\),
   \(g_\chi(\varphi)=\frac1{(2\pi)^2\ell^2}\int_0^\infty w_\chi(r,\varphi)\,\mathrm dr/r\):
   the response is the spectral measure of the angular coordinate on the arc
   \((\psi,\psi+\pi)\); it obeys complementarity
   \(N(\psi)+N(\psi+\pi)=\operatorname{Tr}Q(\chi)\), has derivative
   \(\mathrm dN/\mathrm d\psi=g_\chi(\psi+\pi)-g_\chi(\psi)\) (the trace density on the
   two half-lines of the boundary line with opposite signs), transforms covariantly
   \(N(\psi;\chi\circ R_\theta)=N(\psi+\theta;\chi)\) (with \(R_\theta\) the rotation of
   \(V\) through \(\theta\)) matching \(\alpha_\theta(P_\psi)=P_{\psi-\theta}\), and a
   product of cuts contributes \(\int_A g_\chi\) over the arc intersection.
3. For the Gaussian window \(\chi=\exp(-((x_2-r_*)^2+x_3^2)/(2s^2))\,
   \exp(-(x_0^2+x_1^2)/(2t^2))\) (isotropic width \(s\) in the \((x_2,x_3)\)-plane
   about the point of radius \(r_*\), fibre width \(t\); general centre by covariance)
   with the boundary line at signed distance \(d=qs\) from the centre, as
   \(\varepsilon=s/r_*\to0\) at fixed \(q\),
   \[
   N=N_0\left[\Phi(q)+\frac{s^2}{r_*^2}\left(2\Phi(q)-\frac{q\,e^{-q^2/2}}{\sqrt{2\pi}}\right)\right]
   +O\!\left(N_0\frac{s^3}{r_*^3}\right),\qquad N_0=\frac{s^2t^2}{\ell^2r_*^2},
   \]
   (\(\Phi\) the standard normal cdf, \(\phi=\Phi'\) its pdf). The \(O(\varepsilon)\) term
   vanishes because \(\partial_n\rho\) along the boundary normal is proportional to \(d\);
   the coefficient \(c_2(q)=2\Phi(q)-q\phi(q)\) tends to \(2\) as \(q\to+\infty\), which is
   the full-window curvature coefficient \((R^2/2)\Delta\hat\rho=2\), computed here from
   \(\Delta(R^2/r^2)=4/R^2\) (check 3 (7); the integrated text records only the leading
   box-window weight at appH L204-206, not this coefficient). Verified symbolically
   (exact Taylor + signed truncated-Gaussian moments) and numerically (independent polar
   quadrature: three-\(\varepsilon\) Richardson and small-\(\varepsilon\) fits within
   \(\le8\cdot10^{-5}\) of the model at five \(q\) values).

These are the first finite numbers readable from the dictionary-free cut family; the
package converts the item-150 record "they compute no response on \(P_\psi\)" into a
computed response theory. **What is NOT claimed:** Problem B is not released from its
dependence on Assumption~\ref{ass:dictionary}; Problem A is not closed; nothing
identifies \(P_\psi\) with a region of the emergent spacetime (that would use
Assumption~\ref{ass:emergent-op}, untouched); the Gaussian profile law is an asymptotic
for the declared pinned profile and regime, not a general window theorem; no new
citation is proposed and the payload contains none. No status, priority or completion
label is touched.

## Review-r1 finding disposition and r1 -> r2 change history

Review read in full: `proposals/151-a-windowed-response-cut/review-r1.md`
(VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | OPEN: 0/2).

| # | review-r1 finding | r2 action | evidence |
|---|---|---|---|
| 1 | major: payload L31-32 underspecifies the Gaussian window; radial-product reading false (\(c_2(0.8)\approx2.11\)) vs isotropic-planar (\(=1.345\), verified) | payload L31-33 replaced by the mandated profile formula (wording verbatim; line-wrapping and one `)\(` inline-split adaptation, Decisions 9); proposal Result-3 parenthetical corrected to the isotropic-planar reading; byte checker gains a profile-pin guard and an ambiguous-phrase guard (2 new positive controls); `check_two_term` docstring clarified (comment-only) | `diff_payload_r1_r2.py` PASS (mandated wording verbatim, prefix/suffix byte-identical); `check_two_term_r2.out` fit \(c_2(0.8)=1.34456/1.34462\) vs \(2\Phi-q\phi=1.34454\) = isotropic-planar value; `check_payload_r2.out` profile guards PASS, 14/14 controls FIRED |
| 2 | major: "already recorded" sourcing for the full-window coefficient 2 is false | proposal re-sources \(c_2(\infty)=2\) to this package's own computation (\(\Delta(R^2/r^2)=4/R^2\), check 3 (7); \(\operatorname{Tr}Q=N_0(1+2s^2/r_*^2)\) numeric, check 1); live re-read of appH L198-212 confirms the integrated text records only the leading box-window weight \((2\pi)^{-2}\pi^2s^2t^2/(\ell^2r_*^2)\) for a coordinate box; payload sentence "matching the curvature coefficient of the full-window trace" kept (review: defensible as package-verified) | `check_symbolic_r2.out` `(7) 2 PASS`; `check_windowed_r2.out` TrQ line; Source reading |
| 3 | minor: "2%" -> 0.02% | corrected: \((9.2931035-9.2912820)/9.201111=2.0\cdot10^{-4}=0.02\%\) | `check_windowed_r2.out` |
| 4 | minor: "≤6·10⁻⁵" exceeds its own example | corrected to ≤8·10⁻⁵ at all three sites (Result 3, research, classification) | `check_two_term_r2.out` (1.34462 vs 1.34454 = 8·10⁻⁵; max deviation over the five-q table) |
| 5 | minor optional: name \(R_\theta\) | payload now reads "where \(R_\theta\) is the rotation of \(V\) through \(\theta\)"; each new inline ≤ 9 B, pairs close per line (right-margin rule respected; cert: 0 overfull > 2pt) | `diff_payload_r1_r2.out`; `cert_r2.out` |

Payload diff confirmation (coordinator request): the payload's only changes from the
r1 bytes reviewed are the mandated profile sentence (wording verbatim, wrapping
adapted, Decisions 9) and the \(R_\theta\) naming clause; prefix and suffix are
byte-identical; verified mechanically by `diff_payload_r1_r2.py` against the r1 bytes
recovered from the proposal-r1.md fenced block. Byte delta: source +180 B (LF),
CRLF payload INS 3015 -> 3198 B (+183 B, three added line endings).

## Target and status

- Problem A (appH `sec:status-A`, live L12-20): "Status: OPEN. Priority: CRITICAL PATH
  for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general
  matrix-to-modular map remains unproved." Chapter 17 L377-378: "Problem A: the
  infrared dictionary. *OPEN; CRITICAL PATH for the matrix-derived label.*" Original
  target: a derivation of the matrix-to-modular map (specifying Hilbert space, Weyl
  map, continuum limit, error at each order in \(\Theta\)); its Missing step paragraph
  (appH L270-277) is the error-controlled identification of the algebraic inclusion
  generated by \(K_0\) with the modular Hamiltonian of a causal diamond, or with
  \(U_{\mathrm{ent}}[I(A:B)]\), for the general (non-quadratic) matrix model.
- Problem B (appH L283-285): "Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity
  condition for the tensor block is not derived." Not touched by this package.
- Dependencies used, all integrated: rank-4 background and symbol map (appH L146-162);
  item-145 paragraph "Matrix trace and closedness on the rank-\(4\) stationary point"
  (L176-188); item-150 paragraph "Dictionary-free rotation-covariant cuts of the
  rank-\(4\) background" (L220-268).
- The edge record (frontier.yaml POST-75 header, review-150-r1 avenue 1) asked exactly
  for the response on \(P_\psi\); this package supplies it for smeared windows.
- Classification: derived operator/integral identities and one conditional asymptotic
  law on the integrated rank-4 background (PROGRAMME-CONDITIONAL: the background is a
  stationary point under the integrated construction; the general map remains the OPEN
  target). It closes nothing and changes no label. DERIVED content is conditional in
  the sense just stated; nothing here is DERIVED for the matrix-to-modular map.

## Source reading

digest + targeted reads. `scratch/digest.md` present; on this permanently dirty tree
`make_digest --check` is weak freshness evidence, so every relied-on passage was read
in the live files. Round-2 reads: `review-r1.md` in full; live appH L198-212 re-read to
verify the finding-2 sourcing correction (the passage records only the leading weight
\((2\pi)^{-2}\pi^2s^2t^2/(\ell^2r_*^2)\) for the coordinate-box window
\(|(x_2,x_3)-(x_{*2},x_{*3})|\le s\), \(|(x_0,x_1)-(x_{*0},x_{*1})|\le t\) - no Gaussian
window and no curvature coefficient; the Gaussian at L150 is a \(\zeta\)-state); live
PRE pin re-verified this round (`c92e8ebe...`, 985546 B, matches the r1 pins - the tree
has not moved). Carried from r1 (read in full then): appH L12-20, L146-208, L210-268,
L270-277, L279-285; ch17-agenda.tex L372-399 and L665-676; label sites
`ass:dictionary` (ch03-matrix-action.tex L346) and `ass:emergent-op`
(ch08-heat-kernel.tex L288), each defined exactly once. Unreadable files: none.

## Research and reasoning

The mathematics is unchanged from round 1, which review-r1 independently re-derived and
accepted (truncated moments \(m_0=\Phi(q)\), \(m_1=\phi(q)\), \(m_2=\Phi(q)-q\phi(q)\);
\(c_2=3\Phi-m_2-2q\phi=2\Phi-q\phi\); vanishing \(O(\varepsilon)\) term since
\(\partial_n\hat\rho=-2d/R^2\); covariance from \(\rho\)-invariance under
fibre-preserving rotations; trace-extension by dominated convergence). Round 2 pins the
window whose law is stated and re-runs the whole verification stack. The three points
where round 2 changes substance:

**Profile pinning (finding 1).** The verified profile is the isotropic-planar Gaussian
\(\chi(x)=\exp(-((x_2-r_*)^2+x_3^2)/(2s^2))\exp(-(x_0^2+x_1^2)/(2t^2))\). This is
exactly what `check_two_term_asymptotic_r1.py` implements: its polar route completes the
square, \(\exp(-0.5(u^2+(R\sin\theta/s)^2))\) with \(u=(r-R\cos\theta)/s\), whose
exponent is \(-((r\cos\theta-r_*)^2+(r\sin\theta)^2)/(2s^2)\), i.e. the planar isotropic
Gaussian about \((x_2,x_3)=(r_*,0)\), times the fibre factor
\(\exp(-(x_0^2+x_1^2)/(2t^2))\) integrated to \(2\pi t^2\). The discriminating
computation is review-r1's own: the radial-product reading gives \(c_2(0.8)\approx2.11
eq 1.345\), while the implemented profile reproduces \(2\Phi-q\phi=1.34454\) to
\(8\cdot10^{-5}\) at \(\varepsilon=0.002,0.004\) (re-run green this round). The general
centre follows from the already-established covariance and the rotation-invariance of
\(\rho=\ell^{-2}r^{-2}\); the payload says "rotated by covariance".

**Sourcing of \(c_2(\infty)=2\) (finding 2).** The full-window curvature coefficient is
computed within this package: symbolically, \(\Delta(R^2/r^2)=4/R^2\) at \(r=R\) gives
\((R^2/2)\Delta\hat\rho=2\) (`check_symbolic_r2.out`, item (7)); numerically,
\(\operatorname{Tr}Q=9.2931035\cdot10^{-2}\) against the predicted
\(N_0(1+2s^2/r_*^2)=9.2912820\cdot10^{-2}\) with \(N_0=9.201111\cdot10^{-2}\), a
deviation \(2.0\cdot10^{-4}\) of \(N_0\) (0.02%) at \(s/r_*=0.07\), consistent with the
\(O(\varepsilon^3)\) and Gaussian-tail bias. It is *not* inherited from the integrated
text: appH L204-206 (live re-read, Source reading) records only the leading box-window
weight. The r1 wording "already recorded" is removed.

**Numerics quoted.** Small-\(\varepsilon\) fits at \(\varepsilon=0.002,0.004\) match the
model to \(\le8\cdot10^{-5}\) at all five \(q\in\{-0.8,\dots,+0.8\}\) (worst case
\(q=+0.8\): 1.34462 vs 1.34454); three-\(\varepsilon\) Richardson pairs agree
\(<0.025\); correction ratio 3.797; \(c_2(0)=1.01577\) coarse / within tolerance small-
eps; controls (flat density, sign-flipped gradient term, reversed leading term,
pure-\(O(\varepsilon)\) law, \(m_2\) sign) all fire. These numbers were re-generated
this round; `check_symbolic_r2.out` and `check_windowed_r2.out` are byte-identical to
the r1 outputs (deterministic), `check_two_term_r2.out` differs from r1 only in the
source-line number of one scipy IntegrationWarning (55 -> 58, from the docstring edit).

**Position against the original target.** Unchanged from r1: the package supplies the
responses of smeared windows, the quantity the item-150 "no number without a window"
record lacked; it does not turn \(P_\psi\) into geometry, does not use
`ass:dictionary` at input, and derives no general map.

## Claim classification

- Background identities (Jacobian, Pfaffian, \(\rho=\ell^{-2}r^{-2}\), divergence-free):
  established identities, re-derived symbolically (check 3), consistent with integrated
  appH L146-162.
- \(Q(\chi)\) trace class for nonnegative windows of the symbol class: established in
  the manuscript (item-145 paragraph L176-182); reused, not re-proved. Class caveat as
  in r1 Decisions 3 (line-touching windows carry infinite \(\rho\)-mass; computed
  windows sit at \(r_*=10\gg s=0.7\)).
- Trace formula for \(N\), arc representation, complementarity, derivative a.e.,
  covariance, product-arc rule: derivations from integrated inputs plus standard
  functional analysis. Established.
- Two-term Gaussian-profile law with \(c_2=2\Phi-q\phi\) and no \(O(\varepsilon)\) term,
  **for the pinned isotropic-planar profile**: derivation (exact symbolic coefficient
  computation with signed moments) conditional on the declared profile and regime
  \(s/r_*\to0\), \(q\) fixed; \(O(\varepsilon^3)\) remainder not computed. Numerically
  confirmed to \(\le8\cdot10^{-5}\) at five \(q\) values by an independent quadrature.
- \(c_2(\infty)=2\) / \((R^2/2)\Delta\hat\rho\big|_{r=R}=2\) /
  \(\operatorname{Tr}Q=N_0(1+2s^2/r_*^2)\): **computed in this package** (check 3 (7)
  symbolic; check 1 numeric), not inherited from the integrated text, which records
  only the leading box-window weight (appH L204-206). The payload's phrase "matching
  the curvature coefficient of the full-window trace" asserts only the package-verified
  equality between the two computations.
- \(R_\theta\) naming: definitional, matches the \(\alpha_\theta\) action of the
  item-150 paragraph; covariance direction verified numerically with fired
  opposite-direction control.
- Interpretation of \(\mathrm dN/\mathrm d\psi\) as a boundary-line trace-density
  difference: established identity + stated reading; no geometric reading claimed.
- No citation introduced anywhere (no `\cite` in payload; byte-audited).

## Proposed changes

One file, one pure insertion, identical anchor and position to round 1.
`chapters/appH-microscopic-proofs.tex`, inside Problem A's section (`sec:status-A`),
immediately after the item-150 cuts paragraph and before the Missing step paragraph.

- Anchor (quoted, occurs exactly once in live appH, verified `count==1`; `CRLF CRLF`
  immediately precedes it; live line 270):
  `\paragraph{Missing step.}` newline `An error-controlled identification`
- Quoted boundary of the preceding paragraph (live line 268, end of cuts paragraph):
  `or close Problem~A.`
- What is kept: every existing byte, including the cuts paragraph, the Missing step
  paragraph (untouched), and all status/ledger sentences of Problem A. Nothing is
  removed, replaced or reworded; no stale passage elsewhere (title token and closer
  absent from live appH: checker PASS).

Insert (fenced payload, verbatim `payload_src_r1.tex` sha1
`a05b566aff9416938b5802826cb9e36c74c431df`, LF; the kit's `to_crlf_payload` converts to
the 56-line CRLF payload sha1 `c3cc63025dfc0c99dd0b2f2f761a42c6ebcc2df7`, 3198 B):

```latex
\paragraph{Windowed responses of the dictionary-free cut family.}
Keep the background, the trace formula and the cut family
\(P_\psi\) of the preceding paragraphs. For a nonnegative window
\(\chi\) of compact support in \(\Omega\), the operator \(Q(\chi)\)
is trace class, so the response of the cut to the window,
\(N(\psi;\chi):=\operatorname{Tr}\bigl(Q(\chi)P_\psi\bigr)\), is
defined for every \(\psi\), and the trace formula extends from
smooth symbols to the half-plane symbol by dominated convergence
along a smoothing of \(\mathbf 1_{H_\psi}\), the boundary line being
\(\rho\)-null; with \(\rho=\ell^{-2}r^{-2}\),
\[
N(\psi;\chi)=\frac{1}{(2\pi)^2}\int_\Omega\rho\,\chi\,\mathbf 1_{H_\psi}\,\mathrm d^4x .
\]
Put \(w_\chi(r,\varphi)=\iint\chi\,\mathrm dx_0\,\mathrm dx_1\),
integrated over the fibre above
\((x_2,x_3)=(r\cos\varphi,r\sin\varphi)\); then
\[
N(\psi)=\int_\psi^{\psi+\pi}g_\chi(\varphi)\,\mathrm d\varphi,\qquad
g_\chi(\varphi)=\frac{1}{(2\pi)^2\ell^2}\int_0^\infty w_\chi(r,\varphi)\,\frac{\mathrm dr}{r},
\]
so the response depends on \(\chi\) only through \(w_\chi\), is the
spectral measure of the angular coordinate \(\varphi\) on the arc
\((\psi,\psi+\pi)\), obeys the complementarity
\(N(\psi)+N(\psi+\pi)=\operatorname{Tr}Q(\chi)\), has derivative
\(\mathrm dN/\mathrm d\psi=g_\chi(\psi+\pi)-g_\chi(\psi)\), the trace
density on the two half-lines of the boundary line of angle \(\psi\)
taken with opposite signs, and transforms covariantly,
\(N(\psi;\chi\circ R_\theta)=N(\psi+\theta;\chi)\), where
\(R_\theta\) is the rotation of \(V\) through \(\theta\), matching
\(\alpha_\theta(P_\psi)=P_{\psi-\theta}\); a product of cuts
contributes \(\int_A g_\chi\) over the arc intersection \(A\).
For the Gaussian window
\(\chi=\exp\bigl(-((x_2-r_*)^2+x_3^2)/(2s^2)\bigr)\)
\(\exp\bigl(-(x_0^2+x_1^2)/(2t^2)\bigr)\), centred at the circle point
of radius \(r_*\) and rotated by covariance, with the boundary line at
signed distance \(d=q s\) from the centre,
\[
N=N_0\left[\Phi(q)+\frac{s^2}{r_*^2}\left(2\Phi(q)-\frac{q\,\mathrm e^{-q^2/2}}{\sqrt{2\pi}}\right)\right]+O\!\left(N_0\,\frac{s^3}{r_*^3}\right),
\]
where \(N_0=s^2t^2/(\ell^2r_*^2)\) and \(\Phi\) is the standard
normal distribution function, as \(s/r_*\to0\) at fixed \(q\). The
order \(s/r_*\) correction vanishes because the gradient of \(\rho\)
along the boundary normal is proportional to \(d\); the coefficient
of \(s^2/r_*^2\) tends to \(2\) as \(q\to+\infty\), matching the
curvature coefficient of the full-window trace, and the term linear
in \(q\,\mathrm e^{-q^2/2}\) is the boundary-line gradient term.
These are exact operator and integral identities for nonnegative
windows of compact support in \(\Omega\), together with an
asymptotic law for the stated Gaussian profile, verified
symbolically and numerically; they compute responses of smeared
windows only, since \(P_\psi\) is not trace class, they do not
identify \(P_\psi\) with a region of the emergent spacetime, which
would use Assumption~\ref{ass:emergent-op}, they do not release
Problem~B from its dependence on Assumption~\ref{ass:dictionary},
and they do not close Problem~A.
```

Diffs against the r1 block reviewed: exactly the profile sentence and the \(R_\theta\)
naming (mechanically confirmed, `diff_payload_r1_r2.out` ALL CHECKS PASS; unified diff
included there). Refs used: `ass:emergent-op` (defined once, ch08-heat-kernel.tex
L288), `ass:dictionary` (defined once, ch03-matrix-action.tex L346); no `\label`, no
`\cite`, no new citation. Stale passages elsewhere: none (title token and closer
count 0 in live appH). No number in the payload is imported from another proposal.

## Verification scripts

All in `proposals/151-a-windowed-response-cut/`; run from the repo root with
`python -I`. Each check script prints `ALL CHECKS PASS` (exit 0) with every positive
control `FIRED`. Round-2 outputs are saved under `*_r2.out` names; the r1 `.out` files
are retained unmodified as the audit trail of the r1 bytes (recorded per instruction -
`cert_r2.out` is a new file, `cert_r1.out` untouched).

| script (sha1) | output r2 (sha1) | content | controls FIRED |
|---|---|---|---|
| `make_payload_r1.py` (0cc70e8e4d298b53dd7c4948e83755ab7ea68381, unchanged) | `make_r2.out` (9ede5f2f25c9ba1d52fd272fdff98a888bf49b8a) | kit guards CLEAN, canonical splice, byte identity, escape-survival + control, writes `appH-spliced.tex` (= POST pin) | 22 kit + 1 escape |
| `check_symbolic_r1.py` (f21fc1b7af025217148a5e15e3509f29180c0959, unchanged) | `check_symbolic_r2.out` (349c44e4e78ddb927f63311a4d40fa68df134ff0, byte-identical to r1) | Jacobian, Pfaffian, divergence-free, Leibniz, signed moments, \(c_0=\Phi,c_1=0,c_2=2\Phi-q\phi\), (7) full-window coefficient 2 | 7 |
| `check_two_term_asymptotic_r1.py` (e2a780722349d5cfffade9eac19476a44308c209, docstring-only edit: profile pinned in comment; code unchanged) | `check_two_term_r2.out` (8a6ee9106d60943e3141e3a73e6e26da1c0f9037; differs from r1 only by the IntegrationWarning source line 55->58) | polar/Mellin quadrature: leading \(\Phi(q)\), Richardson, small-eps fits ≤8e-5, ratio 3.797, \(c_2(0)=1\), monotone, trend to 2 | 11 |
| `check_windowed_response_r1.py` (04c4a81a510a3899de9bdcb97caf406ce65e8120, unchanged) | `check_windowed_r2.out` (2f08c606d4c174b6bd9adb7b225d5e74eb9a6f79, byte-identical to r1) | three-route response, complementarity \(2.08\cdot10^{-16}\), covariance \(1.48\cdot10^{-26}\), \(\operatorname{Tr}Q=N_0(1+2s^2/r_*^2)\) | 8 |
| `check_payload_bytes_r1.py` (aae5d6b508253d59f5dd7bb80216dbcbfbbdf06a, updated: +profile-pin guard, +ambiguous-phrase guard) | `check_payload_r2.out` (ba7f6f9689561e2b734612097a4dff3ab81f5564) | independent byte audit + PRE/anchor/closer/title pins + hygiene + kit cross-check | 14 |
| `diff_payload_r1_r2.py` (80bab65abcf56dca3c0e9001c7969284d002a2f5, new) | `diff_payload_r1_r2.out` (69e0bbece672a6e7982bb4e8c28aff7c1913d8ca) | r1->r2 payload diff against bytes recovered from proposal-r1.md fence; prefix/suffix byte-identity; mandated wording present, ambiguous phrase absent | 6 PASS-asserts |

Total positive controls firing in r2: 23 (make) + 7 + 11 + 8 + 14 = 63. (Counting
basis: `^CTRL` lines plus the escape-survival control line in the saved outputs; this
basis differs from the prose counts quoted in review-r1, which mixed check-assert and
control lines.)

Reproduction pack (kit lines pasted from `make_r2.out` and `cert_r2.out`):

```
payload guards: CLEAN
(22 CTRL-FIRED lines)
escape_survival(src, payload): equal command multisets
escape_survival control FIRED: {'\\psi': (24, 23)}
PRE   sha1 c92e8ebec25081db01453ce50145c1e24c4eb70a  985546 B
INS   sha1 c3cc63025dfc0c99dd0b2f2f761a42c6ebcc2df7  3198 B  CRLF=56
POST  sha1 605595d8198bf0a891b5375adb2cdb96b2ac44c7  988744 B
anchor PRE line 270, POST line 326
payload POST lines 270-325
CERT: python -I scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO> chapters/appH-microscopic-proofs.tex=proposals/151-a-windowed-response-cut/appH-spliced.tex --probe "Windowed responses of the dictionary-free cut family"
605595d8198bf0a891b5375adb2cdb96b2ac44c7 chapters/appH-microscopic-proofs.tex (988744 B)
rc=[0, 0, 0, 0]; undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 479 pages, 3483010 bytes
probe 'Windowed responses of the dictionary-free cut family': 1
git diff --check rc=0 (control with trailing space FIRED); scratch trees removed: True
CERT PASS
```

Expected invariants on re-run: the four check scripts exit 0 with last line
`ALL CHECKS PASS` and every `CTRL` line `FIRED`; `make_payload_r1.py` reproduces the
PRE/INS/POST pins above from the current tree; the cert prints `CERT PASS` with
`Overfull ... > 2.0pt 0`, 479 pages, probe count 1; `diff_payload_r1_r2.py` exits 0.
The 479 vs 477 (un-spliced live tree) pagination difference is the insertion's text
pagination, as reconciled in review-r1.

## Decisions Taken

Carried from r1 (unchanged, re-verified this round): 1 anchor choice; 2 kit
`closer_token` = body phrase `half-plane symbol` (title token defeats the kit's
`_inject` split; independent checker still verifies title uniqueness); 3 trace-class
window class mirrors item 145 with the line-touching caveat; 4 moment sign
\(m_2=\Phi-q\phi\); 5 numerical route set; 6 sign-flip control gating at \(|q|>0.2\);
7 notation (`fibre`, `\iint`, max inline 56 B r1 / 48 B r2 with all long formulas in
displays); 8 \(N_0\) convention.

Round-2 decisions:

9. **Mandated-snippet wrapping adaptation.** The review's corrected snippet was
   transcribed with its wording and formula bytes verbatim, but its line breaking
   leaves the inline pair `\(...\)` open across two source lines, which trips the kit's
   `inline-split` guard (its `CTRL-FIRED inline-split` would block the payload) and the
   right-margin directive (an 82-byte unbreakable inline box). The profile is therefore
   typeset as two adjacent inline groups,
   `\(\chi=\exp\bigl(-((x_2-r_*)^2+x_3^2)/(2s^2)\bigr)\)` and
   `\(\exp\bigl(-(x_0^2+x_1^2)/(2t^2)\bigr)\)`, each closing on its own line and each
   ≤ 48 B. Adjacent inline groups separated by a space render as the product intended
   by the snippet (the space reads as multiplication); every formula and wording
   character of the mandated snippet is preserved (`diff_payload_r1_r2.py` asserts the
   factors and the phrases "circle point" / "rotated by covariance"). Rejected: raising
   the kit `max_inline` or deleting the inline-split guard (weaker guards); a single
   82-byte inline on one line (overfull risk, cert would need to carry it).
10. **Output-file naming.** Fresh runs saved as `*_r2.out` (and `make_r2.out`,
    `cert_r2.out`, `diff_payload_r1_r2.out`); r1 `.out`/`cert_r1.out` retained as the
    byte-audit trail of the r1 payload. This records which cert belongs to which bytes.
11. **Regression guards for finding 1.** `check_payload_bytes_r1.py` now pins the
    profile formula (count 1) and rejects the phrase `product-Gaussian`, each with an
    injected positive control (both FIRED), so a future byte pass cannot silently
    reintroduce the ambiguous reading.
12. **`check_two_term_asymptotic_r1.py` comment-only edit.** The docstring now states
    the isotropic-planar profile explicitly and notes the radial-product reading is not
    implemented; the code is byte-identical, outputs differ only in one warning
    source-line number. Rejected: leaving the stale "product Gaussian" wording in the
    script that the payload now contradicts in the safe direction.
13. **Payload "matching the curvature coefficient of the full-window trace" kept**
    (review-r1: defensible as package-verified fact; the paragraph's closer declares
    symbolic and numerical verification). The proposal-side sourcing was corrected
    instead.

## Milestone assessment

Routine. No MILESTONE.md trigger fires: Problem A's Missing step is untouched, no
critical-path problem closes, no label changes, no new assumption. Round 2 converts an
ACCEPT-WITH-REQUIRED-REVISIONS into corrected, re-certified bytes; the package's
material content (derivation-grade response theory for the object the integrated text
recorded as carrying no computed number) is unchanged from r1.

## Status-label recommendation

Derived current critical-path list (ch17 L372-399 + ledger): A, B, C, D1, E, F,
G-derived, N - all remain OPEN/CRITICAL PATH as printed. Affected labels: **none**.
Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME
CONDITIONAL (appH L15-20); Problem B untouched.

## Author decision needed

None.

## Remaining open step

Problem A's original target (the general matrix-to-modular map) is unchanged; its named
Missing step (appH L270-277) is still open: an error-controlled identification of the
algebraic inclusion generated by \(K_0\) with the modular Hamiltonian of a causal
diamond or with \(U_{\mathrm{ent}}[I(A:B)]\) for the general non-quadratic matrix model.
Within this edge, what remains open is any reading of the response as geometric modular
data: identifying \(P_\psi\) (or \(g_\chi\)) with a region of the emergent spacetime
would use Assumption~\ref{ass:emergent-op} and is not claimed; linking
\(N(\psi;\chi)\) to modular/Bisognano-Wichmann data still needs the dictionary, and the
\(O(\varepsilon^3)\) coefficient of the profile law is not computed.

## Special instructions for the gatekeeper

- Scope limits: one pure 56-line insertion into `chapters/appH-microscopic-proofs.tex`
  before the unique L270 anchor; nothing removed; Missing-step, ledger-label and all
  status sentences must remain byte-identical. Re-verify anchor uniqueness and the
  CRLFCRLF join against the live tree (PRE pin `c92e8ebe...`, 985546 B - re-verified by
  me this round before splicing).
- **Do not flag the snippet wrapping as a deviation** (Decisions 9): the mandated
  wording and formula characters are verbatim; the inline pair was split at `)\(` so it
  closes per line, as the kit's own `inline-split` guard and the right-margin directive
  require. `diff_payload_r1_r2.py` is the machine-readable confirmation of exactly which
  bytes moved.
- The byte checker gained two guards (profile formula count 1; no `product-Gaussian`
  phrase) with injected positive controls - re-run to confirm both FIRED; this is the
  regression teeth for review-r1 finding 1.
- Re-derive by hand: the truncated moment \(m_2=\Phi(q)-q\phi(q)\), the coefficient
  structure \(c_2=3\Phi-(\Phi-q\phi)-2q\phi=2\Phi-q\phi\), the covariance direction
  against \(\alpha_\theta(P_\psi)=P_{\psi-\theta}\), and \(\Delta(R^2/r^2)=4/R^2\) (the
  now-package-internal source of the coefficient 2). Confirm the completed-square
  identity in `check_two_term_asymptotic_r1.py` implements the payload formula.
- Must NOT be asserted: closure of Problem A; release of Problem B from
  `ass:dictionary`; any region/geometry identification of \(P_\psi\); a general-window
  or all-orders version of the profile law; that `ass:dictionary` was derived or used;
  that the coefficient 2 was previously recorded in the manuscript (r1's error,
  corrected).
- Control counting basis: this proposal counts `^CTRL` lines in the saved outputs
  (63 firing in r2); review-r1's prose counts mixed assert and control lines - not a
  discrepancy in content.
- `check_two_term` intentionally emits one scipy IntegrationWarning (roundoff at the
  tail; result verified at two smaller \(\varepsilon\) where it is absent) - not an
  error. The payload's class sentence reuses the item-145 statement; the line-touching
  caveat (r1 Decisions 3) is inherited quantifier, recorded not changed.
- No citation added: `citecheck.py` not required; no `bib/` change proposed. No files
  outside `proposals/151-a-windowed-response-cut/` were modified; the live tree's
  `chapters/` bytes are untouched (PRE pin unchanged post-run: verify with sha1sum).
