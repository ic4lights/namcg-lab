# Proposal 240-b-per-ray-nonuniform-data, round 1

## Result

For ray-dependent (per-ray) transmission data \((\tau_j,\sigma_j)\) on the flat cone of the
integrated item-235 model class, the branch (sector) equation is the monodromy product trace
condition

\[
  M(\mu)=(PJ_{2n-1})\cdots(PJ_0)\in\mathrm{SL}(2,\mathbb{R}),\qquad
  \operatorname{tr}M(\mu)=2,
\]

derived from single-valuedness on the cone (established, model-internal). The uniform
sub-case recovers the integrated classification exactly (\(M=(JP)^{2n}\), Frobenius/Chebyshev,
free lattice \(\mu\in\tfrac1n\mathbb Z\)); data of period \(n\) reduce via \(M=Q^2\) and
Cayley--Hamilton to the half-circle equation \((\operatorname{tr}Q)^2=4\) in \(n\) factors
(\(n=1\): \(T(\mu)=\pm2\); \(n=2\): an explicit closed form, symbolically verified).

Class scope (the positive correction this package carries): under the cover convention forced
by the model class, the discrete symmetries do NOT impose non-uniform data. The Bloch shift
\(\chi\mapsto\chi+\ell\) used in the classification is a lift of the rotation \(R_\pi\) by
\(\pi\) about \(\Sigma\), and the data invariant under it are exactly the uniform data; the
half-turn \(\chi\mapsto\chi+n\pi\) is the unique order-two lift for \(n\) odd (for \(n\) even
no lift has order two) and its invariants are the period-\(n\) data. Per-ray data are
therefore the non-equivariant class: the symmetries act on the cover for every data and
constrain the replica insertions independently of the transmission data. This corrects the
frontier-edge wording "the case the \(R_\pi\) and inversion-\(I\) symmetries actually impose"
(a proposal-language statement of items 235-r3/236-r1); it creates no discrepancy with the
integrated text, whose \(R_\pi\) statements concern deck-invariant coefficient fields.

Honest scope limits (RULE-1): the positive content is the AREA SECTOR (clause T2 — the roots
of the trace condition are the angular spectrum, the spectral input to the heat-trace
coefficients and the area contribution; the half-circle reduction makes the first
non-uniform instances computable) and the CLASS SCOPE above. The area-response coefficient
itself is NOT computed, and NO stationarity (T1) progress is claimed: by the item-239
localisation (appH L2384-2388) these data carry no data for the modular Hamiltonian
\(H_D\) or the state variations \(\delta\rho_D\). Problem B remains OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL; nothing here closes its missing step.

## Target and status

- Frontier edge: `B.nonblock-h2-per-ray-nonuniform-data` (gap B / Problem B; chain-3 head;
  rank 10; state untried at dispatch; proposed integration ordinal 155).
- Problem ledger entry (appH L2202-2205, re-verified live this session): "Status: OPEN.
  Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- Original target (appH L2225-2234): derive from the microscopic dynamics the
  entanglement-stationarity condition \(\delta S_D=0\) for the allowed fixed-volume
  variations, and establish the area contribution and its relation to the emergent metric.
- Dependencies: Problem A gates the DERIVED classification of B (ch17: a derivation of B
  invoking Assumption `ass:dictionary` is DERIVED only after Problem A, wholly author-parked);
  the map \(g^{(0)}\to\) emergent metric is Problem F. Items 235-239 are integrated inputs
  (lineage, not re-proved here).
- This package: a bounded sub-lemma of the missing step's area-sector clause plus the class
  scope. Classification: PROGRAMME-CONDITIONAL contribution; no label change proposed.

## Source reading

digest + targeted reads. Digest status: `scratch/digest.md` read at dispatch; on this
permanently-dirty tree `make_digest --check` is vacuous (memory: 2026-12), so source pins
were re-hashed: `chapters/appH-microscopic-proofs.tex` sha1
`681437c7bbeba54084fc1aef3b8ba6770a17d022`, 1,367,249 bytes — matches the dispatch pin,
re-verified this session. Files read IN FULL: the Problem B ledger entry and missing step
(L2199-2234); the item-235 classification block (L2236-2286); the item-236/237/238 payloads
(L2288-2371); the item-239 stationarity-assembly payload (L2373-2400); the anchor and the
first-law paragraph (L2402-2412); the first-order area-response paragraph (L2879-2889); the
\(R_\pi\)/inversion/\(I\) symmetry paragraphs (L3129-3164). Notation scan: `chart`, `slice`,
`apex`, `wedge`, `inversion` all occur before the anchor; `normal plane` does NOT (avoided);
\(R_\pi\) and \(I\) do NOT occur before the anchor (defined inline in the payload).
Discrepancies found: none.

## Research and reasoning

### 1. Per-ray monodromy and the trace condition (established, model-internal)

Keep the item-235 setting: flat cone of total angle \(2\pi n\),
\(\mathrm ds^2=\mathrm dr^2+r^2\mathrm d\chi^2\), \(\chi\in[0,2\pi n)\), rays \(\chi_j=j\pi\),
spacing \(\ell=\pi\). Replace uniform data by
\(u(\chi_j^+)=\tau_j u(\chi_j^-)\), \(u'(\chi_j^+)=\tau_j^{-1}(u'(\chi_j^-)+\sigma_j u(\chi_j^-))\),
\(\tau_j>0\), \(\sigma_j\) real. The Wronskian is conserved across each ray (same identity as
the uniform case, ray by ray), so the jump matrix
\(J_j=\begin{smallmatrix}\tau_j&0\\ \sigma_j/\tau_j&\tau_j^{-1}\end{smallmatrix}\) has
\(\det J_j=1\); with the arc transfer \(P\) of the classification (\(\det P=1\)), the
monodromy \(M(\mu)=(PJ_{2n-1})\cdots(PJ_0)\) lies in \(\mathrm{SL}(2,\mathbb R)\). A
solution single-valued on the cone exists iff \(1\) is an eigenvalue of \(M(\mu)\); since
\(\det M=1\) the eigenvalues are \(\lambda,\lambda^{-1}\) and this is iff
\(\operatorname{tr}M(\mu)=2\). This is the monodromy product trace condition the edge asks
for; it replaces the Bloch reduction, which requires the shift \(\chi\mapsto\chi+\ell\) to be
a symmetry of the data.

Entry-formula record: the first hand derivation wrote \((PJ)_{12}=s/\tau\) instead of
\(s/(\mu\tau)\); caught by the numeric spot \(\det(PJ)=0.90\neq1\) before scripting
(JOURNAL note). The script's `PJ_at` is the corrected form.

Root structure: \(\operatorname{tr}M-2=(\lambda-1)^2/\lambda\) touches zero quadratically, so
\(M\) is generically parabolic (defective) at roots and `np.linalg.eig` is ill-conditioned
there; the script extracts the kernel vector via SVD of \(M-I\) (residual \(7.95\times10^{-14}\)).
Entries \(\sigma_j/(\mu\tau_j)\) blow up as \(\mu\to0\); in wide sweeps \(\|M\|_F\) reaches
\(2.9\times10^{10}\), so numeric residuals of exact identities are judged against
conditioning-relative tolerances and the exact identities are carried by the symbolic checks.

### 2. Uniform sub-case recovery (established; cross-checks the integrated text)

For uniform data \(M=(JP)^{2n}\) and Frobenius' identity gives
\(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\); hence \(\operatorname{tr}M=2\) iff
\(T_{2n}(T(\mu)/2)=1\) iff \(T(\mu)=2\cos(\pi k/n)\), \(k=0,\dots,2n-1\) — exactly the
integrated spectrum (L2261-2264), including all Bloch sectors at once. Free case
\((\tau,\sigma)=(1,0)\): \(\operatorname{tr}M=2\cos(2n\pi\mu)\), roots \(\mu\in\tfrac1n\mathbb
Z\) (L2300-2301, L2357). Verified: symbolic residual 0 (S0.1, S1.1a); numeric Frobenius
relative residual \(1.06\times10^{-14}\) (S0.3); root-set recovery for 4 data pairs at
\(n=2,3\), all within \(2\times10^{-3}\) (S2); integer-root structure \(\tau=1\)/\(\tau=1.4\)
(S2.3); controls fire (perturbed \(\tau_0\) breaks the lattice; uniform-vs-perturbed root
sets differ, 17 vs 23).

### 3. Factor-order invariance and direction sensitivity (established; the S6.G2 finding)

With \(M_{PJ}=(PJ_{2n-1})\cdots(PJ_0)\) and \(M_{JP}=(J_{2n-1}P)\cdots(J_0P)\), the atomic
word of \(M_{JP}\) is a cyclic rotation of that of \(M_{PJ}\) (move the leading \(P\) to the
end), so \(M_{JP}=P^{-1}M_{PJ}P\) exactly: the traces are identically equal for ALL data and
the spectrum cannot distinguish per-factor order. The original injected-error control "factor
order changes the trace" was therefore mathematically impossible (run 3: \(|\mathrm d\operatorname{tr}|=8.9\times10^{-16}\), CONTROL-MISSED). A one-position roll of the jump data is
likewise a cyclic relabeling and is trace-invariant, so it cannot serve as a replacement
control either. The trace condition IS direction-sensitive: reversing the traversal word
changes \(\operatorname{tr}M\) (\(|\mathrm d\operatorname{tr}|=2.14\), control S6.G4 fires).
Final encoding: check S6.G2a verifies the conjugacy identity (residual \(1.11\times10^{-16}\));
control S6.G2b verifies \(M_{JP}\neq M_{PJ}\) entrywise (max diff \(1.28\), fires).

### 4. Period-\(n\) reduction and explicit instances (established)

If \(\tau_{j+n}=\tau_j\), \(\sigma_{j+n}=\sigma_j\), then \(M=Q^2\) with the half-circle
product \(Q=(PJ_{n-1})\cdots(PJ_0)\) (the two halves of the word are re-indexings of the same
product), and \(\operatorname{tr}M=(\operatorname{tr}Q)^2-2\) by Cayley--Hamilton
(\(\det Q=1\)). The branch equation becomes \((\operatorname{tr}Q)^2=4\), i.e.
\(\operatorname{tr}Q=\pm2\): an equation in \(n\) factors instead of \(2n\). Instances:
\(n=1\): \(Q=PJ_0\), \(\operatorname{tr}Q=T(\mu)\), branch equation \(T(\mu)=\pm2\) — the two
branches of the classification (S4.1, residual \(4.4\times10^{-16}\); control S4.C1 fires on
the wrong single-ray \(T\)). \(n=2\): with \(c=\cos(\pi\mu)\), \(s=\sin(\pi\mu)\),

\[
  \operatorname{tr}Q
  =c^2\Bigl(\tau_0\tau_1+\frac{1}{\tau_0\tau_1}\Bigr)
   +\frac{cs}{\mu}\Bigl(\frac{\sigma_0\tau_1}{\tau_0}
                              +\frac{\sigma_1\tau_0}{\tau_1}\Bigr)
   +\frac{s^2\,\sigma_0\sigma_1}{\mu^2\tau_0\tau_1}
   -s^2\Bigl(\frac{\tau_0}{\tau_1}+\frac{\tau_1}{\tau_0}\Bigr)
   +\frac{cs}{\mu\,\tau_0\tau_1}(\sigma_0+\sigma_1),
\]

hand-derived, symbolically verified against the direct product with residual 0 (S4.2a) and
numerically over 200 draws (max residual \(5.3\times10^{-15}\), S4.2b). Uniform \(n=2\)
consistency: \((\operatorname{tr}Q)^2=4\iff T_4(T/2)=1\) (S4.3). Free \(n=2\):
\(\operatorname{tr}Q=2\cos(2\pi\mu)\) (S4.4). Controls: broken period \(\Rightarrow M\neq Q^2\)
(residual 1.67) and half-circle root sets differ (22 vs 23) — both fire.

### 5. Cover convention and the equivariance classes (established within the convention)

The model class states the slice lifts to the \(2n\) rays \(\chi_j=j\pi\) (L2241). The flat
cone is the \(n\)-sheeted cover of the chart transverse to the slice, branched at the apex:
the angular projection is \(\chi\bmod 2\pi\), so the rays fall in pairs over the two sides of
the slice (even \(j\) over \(x^1>0\), odd \(j\) over \(x^1<0\)), the deck group is generated
by the sheet shift \(\chi\mapsto\chi+2\pi\), and the free lattice \((1/n)\mathbb Z\) is
consistent with the cone circumference \(2\pi n\). Lifts of the rotation \(R_\pi\) by \(\pi\)
about \(\Sigma\) are then \(\chi\mapsto\chi+(2k+1)\pi\), \(k\in\mathbb Z_n\):

- \(k=0\): the shift \(\chi\mapsto\chi+\ell\) used in the Bloch reduction (L2259-2260) is
  exactly the \(k=0\) lift; it acts on ray labels as \(j\mapsto j+1\), and the data invariant
  under it are EXACTLY the uniform data. The uniformity of the classification is the
  equivariance condition of the shift used in the reduction.
- \(n\) odd: the half-turn \(\chi\mapsto\chi+n\pi=\sigma_\ell^{\,n}\) is the UNIQUE order-two
  lift (\(n\mid 2k+1\) solvable iff \(n\) odd); its ray action is \(j\mapsto j+n\) and its
  invariants are the period-\(n\) data — the \(M=Q^2\) class of section 4.
- \(n\) even: no lift has order two (every lift squares to the nontrivial deck transformation
  \(\delta^{2k+1}\)); the half-turn is then the deck transformation \(\delta^{n/2}\), and
  period-\(n\) data are its invariants.
- The chart inversion \(I\) (L3145: \(R_\pi\) composed with the rotation by \(\pi\) of the
  \((x^3,x^4)\) plane) has the same action on ray labels as \(R_\pi\), its extra factor being
  a rotation along \(\Sigma\), trivial on ray labels.

Consequence (the class-scope finding): the symmetries do not force non-uniform transmission
data. They act on the cover for every data and constrain the replica insertions (the parity
identities L3132-3134, L3145) independently of \((\tau_j,\sigma_j)\); the per-ray class is the
class of directions whose data are not equivariant under the chosen lift. No integrated-text
discrepancy: the \(R_\pi\) paragraphs concern coefficient fields, which are deck-invariant
(doubled data on every sheet, L2297/L3130), so their \(R_\pi\) parity is lift-independent;
the lift analysis concerns ray data only. The frontier-edge wording and the proposal-language
of 235-r3/236-r1 ("the case the \(R_\pi\) and inversion-\(I\) symmetries actually impose")
are corrected by this statement; the record update is the orchestrator's, not a manuscript
change.

### 6. Area sector (clause T2) and the stationarity limitation (scope)

The roots of \(\operatorname{tr}M(\mu)=2\) are the angular spectrum for ray-dependent data —
the spectral input the item-239 localisation says transmission data determine ("they
determine the ray conditions, the angular spectrum and the heat-trace coefficients, hence the
area contribution", L2382-2384). The period-\(n\) half-circle reduction makes the first
non-uniform instances computable (section 4). NOT claimed: the area-response coefficient for
the per-ray class (the heat-trace coefficient of the per-ray stratum is not an explicit
lattice sum; the ingredient caveat at L2887 for state contributions to \(c_A-c_T\) is a
separate recorded question and is untouched here), and NO stationarity claim: by L2384-2388
these data carry no data for \(H_D=-\ln\rho_D\) or \(\delta\rho_D\), where the stationarity
condition lives; \(\delta S_D=0\) remains not derived.

### 7. Literature

No new literature input was needed: the derivation is model-internal (transfer matrices on a
flat cone). The scout leads consulted at dispatch (KLP/Vertman-type root-asymptotics caution)
remain relevant only to the open avenue "explicit root analysis beyond \(n=2\)" and were not
used for any claim here. Nothing in this proposal imports an unverified literature result.

## Claim classification

- C1 (established, model-internal derivation): per-ray monodromy trace condition
  \(\operatorname{tr}M(\mu)=2\); \(M\in\mathrm{SL}(2,\mathbb R)\); single-valuedness
  equivalence. [S1.1a/b, S1.2a-d, controls S1.C1]
- C2 (established): uniform sub-case recovers the integrated item-235 branch equation and
  spectrum exactly; free lattice \((1/n)\mathbb Z\). [S0.1-S0.4, S2, controls S0.C1, S2.C1]
- C3 (established): per-factor order is conjugation-invariant for the spectrum; traversal
  direction is not. [S6.G2a/G2b, S6.G4]
- C4 (established): period-\(n\) reduction \(M=Q^2\), \((\operatorname{tr}Q)^2=4\); \(n=1\)
  recovery \(T=\pm2\); \(n=2\) closed form. [S3.1-S3.3, S4.1-S4.4, controls S3.C1/C2, S4.C1]
- C5 (established within the cover convention; the convention itself is forced by the model
  class): lift analysis — Bloch-shift invariants = uniform; half-turn = unique involution
  lift for \(n\) odd with period-\(n\) invariants; for \(n\) even no involution lift exists;
  \(I\) acts as \(R_\pi\) on ray labels. Hence the symmetries do not impose non-uniform data.
- C6 (input/lineage): items 235-239 integrated results (classification, identification
  \(\tau=1,\sigma=0\), Friedrichs discharge, connection-sector data, localisation) — cited,
  not re-proved; record-consistency spot checks S5.1 are NOT a re-attempt of the registered
  \(\tau=1\) no-go.
- C7 (correction, not a manuscript claim): the frontier-edge / 235-r3 / 236-r1 wording that
  the symmetries "actually impose" ray-dependent data is incorrect at the data level; the
  correct statement is C5.
- C8 (unresolved): which transmission data the NAMCG doubling gluing produces in
  non-equivariant directions (4D data-level action of \(R_\pi/I\) on the gluing); the
  area-response coefficient for the per-ray class; the stationarity \(\delta S_D=0\) (gated
  on Problem A and the Problem F map).

## Proposed changes

One file, one insert-only block.

- File: `chapters/appH-microscopic-proofs.tex` (pin `681437c7bbeba54084fc1aef3b8ba6770a17d022`,
  1,367,249 bytes, re-verified live).
- Anchor: the line `\paragraph{Which first law is established (conditional; not closure).}`
  (L2402). Verified this session: occurs exactly once (count==1), immediately preceded by the
  item-239 closer `...Problem~B remains open and\r\nPROGRAMME CONDITIONAL.\r\n\r\n`.
- Operation: insert-only before the anchor — the payload below, followed by one blank line
  (CRLF), then the unchanged anchor line. Payload bytes: 4884 (ending CRLF) + 2 (blank line)
  = 4886 inserted; POST file size 1,367,249 + 4,886 = 1,372,135 bytes. Payload source file:
  `payload_240_r1.tex` (sha1 `f84555e1bf43cd2703436e0236a05d19b8b8c828`, 4,884 bytes, CRLF,
  UTF-8 no BOM, trailing CRLF included).
- No existing sentence is replaced or removed; no equation is altered; no `\label` added; no
  `\ref` needed (the payload is self-contained; \(T_{2n}\), \(\Sigma\), chart, slice, apex,
  Wronskian, Chebyshev notation all occur earlier; \(R_\pi\) and \(I\) are defined inline
  because they do not occur before the anchor).
- Closer discipline: the block-2 final sentence is distinct from every existing closer in the
  region; "Problem~B remains open and PROGRAMME CONDITIONAL." is NOT repeated (review-236
  finding 4).
- Right-margin scan: payload compiled in a minimal document outside the repo reproducing the
  book geometry (7in x 10in, inner 0.9in, outer 0.45in), lmodern, T1, microtype,
  amsmath/amssymb/amsthm/mathtools, `\setstretch{1.12}`, `\emergencystretch=2em`; two
  `pdflatex -interaction=nonstopmode -halt-on-error` passes, EXIT=0, ZERO Overfull \hbox
  lines, no errors, no undefined control sequences. Full book-level compile certificate via
  `scripts/payload_kit.py cert` is deferred to r2 per dispatch.

Payload (`payload_240_r1.tex`, verbatim):

```latex
\paragraph{The per-ray transmission data and the monodromy trace condition (derivation; not closure).}
Keep the setting of the paragraph on the interface-deformed cone operator and replace the
uniform transmission data by ray-dependent data
\[
  u(\chi_j^+)=\tau_j\,u(\chi_j^-),\qquad
  u'(\chi_j^+)=\tau_j^{-1}\bigl(u'(\chi_j^-)+\sigma_j\,u(\chi_j^-)\bigr),
\]
with \(\tau_j>0\) and \(\sigma_j\) real at the \(2n\) rays. The Wronskian is conserved across
each ray, the jump matrices
\(J_j=\bigl(\begin{smallmatrix}\tau_j&0\\ \sigma_j/\tau_j&\tau_j^{-1}\end{smallmatrix}\bigr)\)
of these data and the arc transfer \(P\) of the classification have determinant one, and the
monodromy
\[
  M(\mu)=(PJ_{2n-1})\cdots(PJ_0)
\]
lies in \(\mathrm{SL}(2,\mathbb{R})\). A solution is single-valued on the cone exactly when
\(1\) is an eigenvalue of \(M(\mu)\), so the sector condition is the trace condition
\(\operatorname{tr}M(\mu)=2\); the Bloch reduction itself requires the shift
\(\chi\mapsto\chi+\ell\) to be a symmetry of the data, and the data invariant under this
shift are the uniform ones. For uniform data \(M=(JP)^{2n}\) and
\(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\), recovering the branch equation above, with the free
lattice \(\mu\in\tfrac1n\mathbb{Z}\) at \((\tau,\sigma)=(1,0)\). Reversing the traversal
reverses the word and changes \(\operatorname{tr}M\) in general, while interchanging the two
factors of each product is the conjugation \(M\mapsto P^{-1}MP\), which leaves the spectrum
unchanged. When the data have period \(n\), \(\tau_{j+n}=\tau_j\) and
\(\sigma_{j+n}=\sigma_j\), then \(M=Q^2\) for the half-circle product
\(Q=(PJ_{n-1})\cdots(PJ_0)\), and \(\operatorname{tr}M=(\operatorname{tr}Q)^2-2\) by
Cayley--Hamilton, so the branch equation becomes \((\operatorname{tr}Q)^2=4\), an equation in
\(n\) factors. For \(n=1\) the half-circle product is the single factor \(PJ_0\) and the
branch equation is \(T(\mu)=\pm2\); for \(n=2\), with \(c=\cos(\pi\mu)\) and
\(s=\sin(\pi\mu)\),
\[
  \operatorname{tr}Q
  =c^2\Bigl(\tau_0\tau_1+\frac{1}{\tau_0\tau_1}\Bigr)
   +\frac{cs}{\mu}\Bigl(\frac{\sigma_0\tau_1}{\tau_0}
                              +\frac{\sigma_1\tau_0}{\tau_1}\Bigr)
   +\frac{s^2\,\sigma_0\sigma_1}{\mu^2\tau_0\tau_1}
   -s^2\Bigl(\frac{\tau_0}{\tau_1}+\frac{\tau_1}{\tau_0}\Bigr)
   +\frac{cs}{\mu\,\tau_0\tau_1}\,(\sigma_0+\sigma_1).
\]
These statements are for the flat cone of angle \(2\pi n\), the scalar field without matrix
fibre, and the Wronskian-conserving ray-dependent jump family. They identify the sector
condition and its equivariant sub-cases but do not solve it for a specified gluing.

\paragraph{The equivariance classes of the ray data (class scope; not closure).}
Keep the setting of the paragraph on the per-ray transmission data. The flat model is the
\(n\)-sheeted cover of the chart transverse to the slice, branched at the apex, and its
angular projection is \(\chi\bmod 2\pi\): the \(2n\) rays fall in pairs over the two sides of
the slice, and the deck transformations are the sheet shifts \(\chi\mapsto\chi+2\pi k\). The
rotation by \(\pi\) about \(\Sigma\), denoted \(R_\pi\), lifts to the shifts
\(\chi\mapsto\chi+(2k+1)\pi\), the shift \(\chi\mapsto\chi+\ell\) used in the Bloch reduction
is the \(k=0\) lift, and the chart inversion \(I\) has the same action on the ray labels, its
additional factor being a rotation along \(\Sigma\). The data invariant under the \(k=0\) lift
are exactly the uniform data, so the uniformity of the classification is the equivariance
condition of the shift used in the reduction. When \(n\) is odd the half-turn
\(\chi\mapsto\chi+n\pi\) is the unique lift of order two, and its invariants are the
period-\(n\) data, for which the branch equation is the \(n\)-factor equation above; when
\(n\) is even every lift of \(R_\pi\) squares to a non-trivial deck transformation, and the
half-turn is then a deck transformation whose invariants are the period-\(n\) data. The
symmetries act on the cover for every choice of transmission data; they do not force
non-uniform data at the rays, and the per-ray class is the class of directions whose data are
not equivariant under the chosen lift. The roots of the trace condition are the angular
spectrum and hence the spectral input to the heat-trace coefficients and the area
contribution of the localisation above, and the half-circle reduction makes the first
non-uniform instances computable. These statements are for the flat cone model, the lift
conventions recorded above, and the scalar transmission data. They identify no transmission
data of the NAMCG doubling gluing beyond the recorded uniform and connection-sector data,
they do not compute the area response of the per-ray class, and they add no closure to the
stationarity or to the missing step of Problem~B.
```

Stale passages elsewhere: none. The frontier-edge wording correction (C7) is recorded in this
proposal and in `JOURNAL.md`; `reports/graph/frontier.yaml` is outside this agent's write
scope, so the record update is flagged for the orchestrator/integrator, not made here.

## Verification scripts

- `proposals/240-b-per-ray-nonuniform-data/verify240_r1.py`
  (sha1 `df2234906a0eb6cc89328099836bb0c81d2be4a7`, 33,327 bytes) and its captured output
  `verify240_r1_output.txt` (sha1 `2935508d4acfd699372b8bd3571b3ea5c07910fa`, 7,731 bytes).

Reproduction pack:

- Command: `python -I verify240_r1.py` from the proposal folder (Python 3 with numpy and
  sympy; numpy 2.x-compatible; deterministic — `np.random.default_rng(240)`; runtime within the
  execution cap; no repo build, no network).
- Expected invariant output (all must hold):
  - final lines: `SUMMARY: 39 checks, 11 positive controls; FAILS=0, CONTROLS-MISSED=0`,
    `RESULT: ALL GREEN`, process exit code 0;
  - symbolic exact-identity checks with residual 0: S0.1 (\(T\) closed form = \(\operatorname{tr}(JP)\)),
    S1.1a (\(\det M=1\)), S3.1a (\(M=Q^2\)), S3.1b (Cayley--Hamilton trace identity),
    S4.2a (\(n=2\) closed form = direct product);
  - root-count invariants: S1.2a 34 roots (per-ray \(n=3\)); S2 16-24 roots per configuration
    (uniform recovery, 8 configurations); S3.3 23/34 roots (branch equivalence);
  - control firings with the recorded magnitudes: S0.C1 (lattice breaks under perturbed
    \(\tau_0\)); S1.C1 (analytic check fails off the branch equation, 2.04); S2.C1 (17 vs 23
    roots); S3.C1 (residual 1.67); S3.C2 (22 vs 23); S4.C1 (5.70e-01); S6.G1 (wrong \(J\):
    1.10e+04); S6.G2b (entrywise diff 1.28); S6.G3 (uniform conjugacy); S6.G4 (reversed
    word, 2.14); S6.G5 (mixed data: half-circle roots differ from full-circle);
  - conditioning envelope: S7 grid worst relative residuals \(\le 9.5\times10^{-15}\) with
    \(\|M\|_F\) up to \(2.9\times10^{10}\) (reported, not hidden).
- Teeth: every guard has an injected-error positive control that fires (11 controls, all
  fired in run 4); off-default parameter values throughout (grids and random draws outside
  the example values); the one control that could not fire as designed (S6.G2) was converted
  into a check of the cyclicity identity plus a firing replacement control (see Research 3).
- `payload_240_r1.tex` (sha1 `f84555e1bf43cd2703436e0236a05d19b8b8c828`, 4,884 bytes, CRLF,
  no BOM, trailing CRLF included): margin scan as recorded in Proposed changes; the full `payload_kit` hygiene/cert
  pass is deferred to r2 per dispatch (r2 must run
  `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=<spliced-file>`
  and paste the CERT line).

## Decisions Taken

1. S6.G2 repaired, not dropped: the factor-order control was mathematically impossible
   (trace cyclicity: \(M_{JP}=P^{-1}M_{PJ}P\)); it is now a CHECK of the conjugacy identity
   plus a firing CONTROL that the matrices differ entrywise. The cyclicity fact is recorded
   in the script comments and in JOURNAL (it is a structural property of the branch
   equation: order-of-factors convention-insensitivity, direction-sensitivity). Rejected
   alternative: a one-position data roll as replacement control — shown trace-invariant
   (cyclic relabeling), unusable.
2. Class scope reported lift-dependently: the session-1 note "R_pi forces uniformity" is
   refined to "the invariance class depends on the lift: uniform for the Bloch shift
   (\(k=0\)), period-\(n\) for the half-turn (unique involution lift, \(n\) odd); no
   involution lift for \(n\) even". The correction to the edge wording (C7) is recorded in
   the proposal; no manuscript text outside the payload is touched, and `frontier.yaml` is
   not edited (outside write scope).
3. Payload structure: two `\paragraph` blocks (derivation; class scope), each with its own
   scoped status sentence, the second ending in the distinct closer. Rejected: a single
   block (too long, one status sentence for two results) and copying any existing closer
   verbatim (review-236 finding 4).
4. The \(n=2\) closed form is kept in the payload (first explicit non-uniform instance;
   symbolically verified) in a margin-safe multi-line display.
5. Notation: \(R_\pi\) and \(I\) defined inline in the payload (they do not occur before the
   anchor); `normal plane` avoided (not used before the anchor); no `\ref` (self-contained;
   avoids label risk); explicit \(J_j\) added inline via `smallmatrix` (mathtools is in the
   book preamble) so the \(n=2\) formula is self-contained.
6. Area-sector claim limited to "spectral input" (T2 clause) — the area-response coefficient
   is explicitly NOT computed; stationarity explicitly NOT claimed (RULE-1 limitation).
7. Margin scan: best-effort minimal-document compile for r1 (zero overfulls); full
   book-level certificate deferred to r2 per dispatch.
8. No label change proposed anywhere; Problem B stays OPEN / CRITICAL PATH / PROGRAMME
   CONDITIONAL.

## Milestone assessment

Routine. No MILESTONE.md trigger is believed to apply: Problem B remains OPEN; the result is
a bounded sub-lemma (trace condition, equivariant sub-cases, class scope) on the critical
path, with the original target (stationarity from microscopic dynamics) untouched; no DERIVED
classification is claimed for any problem. The gatekeeper decides.

## Status-label recommendation

Critical-path list re-derived from the current sources: Chapter 17 at the full-GR /
matrix-derived scope requires A, B, C, D1, E, F, G-derived and N (ch17-agenda L640-679, read
at dispatch; order D1, C, F, N, B, G; B DERIVED only after A). The Problem B ledger label
(appH L2202-2205) reads "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
CONDITIONAL." — re-verified live this session. Affected labels: NONE. No change proposed.

## Author decision needed

NONE. The class-scope correction (C7) concerns a frontier-record wording, not a label,
scope statement, or core assumption; the payload records only model-internal derivations.

## Remaining open step

To close the original target of Problem B (derive \(\delta S_D=0\) from the microscopic
dynamics with the area contribution related to the emergent metric), still required.
Ranked derivation-first per the author directive 2026-11-20: positive-aimed avenues whose
success yields derivation-grade data for a named missing step first; the negative-aimed
avenue is on the record at the bottom and is not proposed as the next package while
anything positive-aimed is open.

1. Area-response computation on the per-ray / period-\(n\) class: the spectral input (roots
   of \(\operatorname{tr}M=2\); \(n=2\) closed form) is now available, but the heat-trace
   coefficient of the per-ray stratum is not an explicit lattice sum and the first-order area
   response is not computed. This is the positive-aimed next package for clause T2.
2. Identification of which transmission data the NAMCG doubling gluing produces in
   non-equivariant directions: the 4D data-level action of \(R_\pi/I\) on the gluing (which
   gluing induces which equivariance class), closing the class-scope clause at the theory
   level rather than the model level.
3. Root analysis beyond \(n=2\): structure of \(\operatorname{tr}Q=\pm2\) for general \(n\)
   (the scout caution on KLP/Vertman-type asymptotics applies; no claim made here).
4. Upstream gating: Problem A (modular identification of \(H_D\); wholly author-parked) and
   the Problem F map \(g^{(0)}\to\) emergent metric — these gate the DERIVED status of B
   regardless of items 1-3.
5. On the record at the bottom (negative-aimed; not proposed as the next package while
   1-3 are open): the per-ray analogue of the \(\tau=1\) imaginary-\(\mu\) branch. The
   registered no-go (item-235) covers \(\tau=1,\sigma<0\) uniform data; per-ray data with
   \(\tau_j\neq1\) or \(\sigma_j>0\) lie outside that class and are unresolved. Its exact
   hypothesis class is the uniform \(\tau=1\) family; the no-go is NOT re-attempted or
   extended here.

## Special instructions for the gatekeeper

- Scope limits: the payload claims only (i) the trace condition and equivariant sub-cases,
  (ii) the class scope (lift analysis), (iii) the T2 spectral-input clause. It must NOT be
  read as: an area response computed for per-ray data; stationarity progress; a DERIVED
  status for B; an extension of the registered \(\tau=1\) no-go (S5.1 is record consistency
  only).
- Re-derive independently: the trace condition (section 1), the Frobenius recovery (section
  2), the conjugacy cyclicity (section 3 — this is the subtle one: verify the atomic-word
  rotation argument), the \(M=Q^2\) reduction (section 4 — verify the re-indexing of the two
  word halves), and the lift analysis (section 5 — verify: lifts are \(\chi\mapsto\chi+(2k+1)\pi\);
  order \(=2n/\gcd(2k+1,n)\); involution exists iff \(n\) odd; invariance classes as stated).
- Re-check the \(n=2\) closed form against the script (`verify240_r1.py` lines 522-526, S4.2a
  residual 0) — do not trust the transcription; the payload formula and the script formula
  must match symbol-by-symbol.
- Verify the cover-convention forcing: the 2n-rays-over-two-sides statement and the sheeted
  projection \(\chi\bmod 2\pi\) must be consistent with appH L2241 and with the free lattice;
  confirm no contradiction with L3132/L3138 (coefficient fields are deck-invariant, so their
  \(R_\pi\) parity is lift-independent).
- Anchor mechanics: re-verify count==1 live before integration; confirm the insert-only
  splice (payload + one blank line before the anchor) and the POST byte accounting
  (1,372,135 bytes); confirm CRLF and no BOM in the spliced file; confirm the two closers do
  not repeat any existing closer verbatim.
- What must not be asserted: that the symmetries impose per-ray data (they do not — C5/C7);
  that per-ray data are the data of the doubling gluing (C8 unresolved); any closure of
  Problem B.
- r2 obligations: full `payload_kit` hygiene + splice + cert pass; paste PRE/INS/POST/CERT
  lines; re-run the verification script if any script byte changes (current pins above).