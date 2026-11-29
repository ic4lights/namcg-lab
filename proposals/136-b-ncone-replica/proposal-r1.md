# Proposal 136-b-ncone-replica, round 1

## Result

**What is established.**
- **The replica.** I built the replica of the matrix algebra itself for the transverse factor of the Poisson-limit block class (Theta^12 = 1/f, Theta^34 = 1). It is a weighted shift X = x^1 + i x^2, with X|m+1> = lambda_m|m> on the Fock space at N = infinity and lambda_m^2 = ((n+1)(m+c))^{2/(n+1)}.
- **Poisson limit.** This is the cone of angle 2 pi n carried by the Poisson structure: f = r^{n-1} and rho ∝ r^{n-1}. The matrix coordinates generate the algebra of the cover, so this is the only replica of that kind. The tip m ≈ 0 is regulated by the algebra. The constant c and any finite set of lambda_m are tip data.
- **Exact facts (any lambda_m).**
  - Box = sum_a ad_{x_a}^2 is a Jacobi matrix on each angular sector l. For l = 0 it is the graph Laplacian with conductances lambda_m^2.
  - The connection-operator coupling 2 ad_{[x_a,x_b]} vanishes on l = 0. On a^1 ± i a^2 it is diagonal, ±(delta_m − delta_{m+l}).
  - Tr(Box phi) = 0.
- **Derived branch selection.** Because a commutator is traceless, the l = 0 sector has zero flux at the tip. In the Poisson limit that picks phi → const, which is the Bessel solution u^mu with signed index mu = (1−n)/(2n). This branch is analytic in n: regular for n < 1 and less singular for n > 1. It removes the branch non-analyticity recorded for the unregularised singular-rho cone.
- **The tip term.** The s-wave constant is −mu/2 = (n−1)/(4n). Per bosonic component, R(n) = (1/12)(1/n − n) + (n−1)/(4n) + O((n−1)^2).
- **Answer to the dispatched question.** Yes. The algebra-regulated tip supplies a cone-only contribution to c_n − n c_1 that is not linear in n, namely (n−1)/(4n). It is not a change of variables, which is consistent with item 135.
- **Value of the area coefficient.** The tip term gives −1/4 per component, so c_A^alg = −N_tot/12, the smooth-cone value of appH L316. That value is now derived for this replica, with no branch dependence and no tip-data dependence.
- **Not −4 kappa_X.** Relative to the fixed-state replica the shift is −(N_s+2)/4, a component count that does not involve kappa_X. The coupling that carries rho^2 X enters c_n only at O((n−1)^2).
- **Consequence for G_A = G_T.** In this replica G_A = G_T holds iff N_s = 14 (at n_D = 0). This is the n_D = 0 case of the existing condition N_s + 4 n_D = 14.
- **Numerical support.** Chains of 2×10^4 (off-default run) and 3×10^4 (default run) sites were diagonalised:
  - l = 0 matches (n−1)/(4n) to ≤ 1.4e−4 for n in [0.8, 1.5];
  - the constant changes by ≤ 2.2e−4 under tip-data changes (c = 0.5, 0.7, 2, 3, and random first-six conductances);
  - |l| = 1, 2 scalar sectors take their Friedrichs values, including the limit-circle sector l = 1 at n > 1. The residual of ≤ 1.2e−3 at n = 1.5 is a fit-window systematic: it falls to 6e−5 at a 10× larger window;
  - doublet sectors follow the predicted Poisson-limit indices. Their excess has no first-order term: the symmetric quotient scales as h^2 for coupling scales 1 and 2, and the excess is identically zero at scale 0;
  - teeth: a tip potential (not a commutator) moves the l = 0 constant off the predicted value.

**What is not established.**
- That Tr rho_D^n of the matrix state equals this replica. The state is not derived.
- Fermions, Moyal corrections at the cutoff (proper times comparable with the tip cell), edge modes, and the matrix-integral measure.
- Stationarity of the tensor block.

Problem B stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.

**Classification.** A conditional sub-lemma (a derived branch selection plus the value of the tip term in the stated class) together with a bounded negative: in this class the algebra-regulated tip does not supply −4 kappa_X. It is not DERIVED for B, and it is not a breakthrough.

## Target and status

- **Problem B** (appH `sec:status-B`, L156–160): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L121–123 says "CRITICAL PATH; OPEN", with no discrepancy. B is on the Chapter 17 full-GR critical-path list: A, B, C, D1, E, F, G-derived and N (ch17 order item at L664–665: "derive the fixed-volume tensor-block stationarity from the microscopic action").
- **Original target** (appH L181–190): derive delta S_D = 0 for fixed-volume variations from the microscopic dynamics, and establish the area term and its relation to the emergent metric without presupposing it.
- **Frontier edge.** Chain 3 head `B.ncone-replica` (reports/graph/frontier.yaml L355), from review-135-r1 open avenue 1. Item 135 (appH L527–546) showed d_eps S_D = −d_n(c_n − n c_1)|_{n=1}. Any −4 kappa_X must therefore come from a departure of c_n from linearity that is not a change of variables. The coefficient −4 kappa_X is required in the matrix-gauge-realisation paragraph (L510).
- **Dependencies.**
  - The identification of G with the emergent metric (ass:emergent-op) is used as in the Poisson-limit paragraphs.
  - Which replica the matrix state realises belongs to the state and modular Hamiltonian, which is partly Problem D.
  - B-as-lemma must not invoke ass:dictionary for DERIVED (ch17). This package does not invoke ass:dictionary.
- **Completion.** PROGRAMME-CONDITIONAL sub-lemma. B remains open.

## Source reading

Digest + targeted reads; not a full scan. The payload changes no definition, assumption, scope or status passage; it adds one conditional paragraph. I did not read `scratch/digest.md`. I navigated by grep and line ranges on the live files, and the live appH sha1 equals the dispatch PRE pin.

What I read in full:
- appH L156–255: B ledger label, missing step, first-law paragraph, replica insertion identity.
- appH L256–300: replica cone coefficient, normalisation, gauge paragraph.
- appH L313–334: smooth first-order cone, replica prescriptions.
- appH L482–552: covariant variables, matrix gauge realisation, the 065 Schwinger–Dyson paragraph, the item-135 paragraph, nearest published.
- ch17 L118–128 and L660–668.
- The ch03 eq:LUV-def lines.
- proposals/135-b-jacobian/review-r1.md and review-r2.md, in full.
- frontier.yaml edges B.ncone-replica and B.jacobian-derivative-anomaly.
- reports/ledger.md: the 135 entries.
- reports/adversary/adversary-P-20261128-1705.md: F4.
- reports/sme-scout-20261127-0807.md: grep only. It contains no Problem B route.

No files were unreadable.

## Research and reasoning

### 1. Which object is "the replica of the matrix algebra"

The replica in the Poisson-limit paragraphs (L262: "every background field (Theta, hence G, g_rho, rho, ...) pulled back") pulls the matrix coordinates X^a back by the n-to-one projection of the cover. Pulled back that way, the coordinates are functions of z = w^n and do not separate the sheets. They therefore do not generate the algebra of the cover.

A replica whose algebra is generated by the matrix coordinates has the X^a as a chart, so gamma = X^*eta is the regular flat contraction (L486). The cone of G = omega gamma^{-1} omega^T must then be carried by omega. In the block class G_perp = rho^2 gamma_perp, so this means rho carries the flux. That is the "Poisson-structure cone" of L298 and L316 (f = |z|^{n-1}).

On the matrix side I realise it as a weighted shift on the Fock space of the (x^1, x^2) factor at N = infinity:
- X|m+1> = lambda_m|m> and [X, X†] = diag(delta_m), with delta_m = lambda_m^2 − lambda_{m−1}^2.
- The Poisson limit has lambda_m^2 ↔ r^2 and [X, X†] ↔ 2 Theta^12. With Theta^12 = r^{1−n}, d(lambda^2)/dm = 2(lambda^2)^{(1−n)/2}, which gives lambda_m^2 = ((n+1)(m+c))^{2/(n+1)} (B1).
- At n = 1, c = 1 this is the Moyal plane, X = sqrt2 a.

On adversary F4: this configuration is an infinite-dimensional weighted shift and is not of Lie type (it is Heisenberg only at n = 1, which is still infinite-dimensional). F4 binds finite-dimensional Hermitian Lie-type condensates, so it does not apply. Finite truncations are used only as numerical devices. For l = 0 the K×K truncation is exactly the Neumann chain (A4).

### 2. Exact structure (sections A1–A7, exact at finite truncation and at N = infinity)

- **Sector Jacobi matrix.** With E_m = |m><m+l|, I derived from the four shift relations:

      Box E_m = ½(lambda_{m−1}^2 + lambda_m^2 + lambda_{m+l−1}^2 + lambda_{m+l}^2) E_m − lambda_m lambda_{m+l} E_{m+1} − lambda_{m−1} lambda_{m+l−1} E_{m−1},

  where Box = ½([X,[X†,.]] + [X†,[X,.]]) = sum_a ad_{x_a}^2 (A1). The script verifies this row by row for a random weighted shift (A3).
  - n = 1, lambda_m^2 = m+1 gives diagonal 2m + l + 1 and off-diagonal −sqrt((m+1)(m+l+1)): the Laguerre Jacobi matrix J_l of the Moyal Laplacian. This is the positive control.
- **Coupling.** [x^1, x^2] = (i/2)[X, X†] is diagonal (A5), so ad_{[x^1,x^2]} vanishes on diagonal matrices, the l = 0 sector (A6). The connection fluctuation operator is O_ab = Box delta_ab + 2 ad_{[x_a,x_b]}, the background Feynman-gauge form whose Poisson limit is the 2{Theta_ab, .} coupling of the Poisson-limit paragraphs. On a^1 ± i a^2, the coupling is multiplication by ±(delta_m − delta_{m+l}) (A7).
- **Other sectors.** a^3, a^4 and the ghosts carry Box: [x^1, x^3] = 0 and [x^3, x^4] is central in the 34 factor.
- **Trace identity.** Tr(Box phi) = 0 for every trace-class phi, since Box is a sum of commutators (A2).

### 3. Branch selection (B2–B5)

The l = 0 chain has no link below m = 0. Summing the chain equation gives sum_m (Box phi)_m = 0, which is A2 restricted to the sector: there is no flux into the tip.

- **Continuum form.** In the Poisson limit the sector is H = −d_m m^p d_m with p = 2/(n+1). Here m is the symplectic area coordinate, and the overall scale of the conductance is irrelevant for scale-invariant constants.
- **Zero modes.** They are 1 and m^{1−p}, with fluxes m^p phi' equal to 0 and B(1−p) (B3). Zero flux therefore selects phi → const.
- **Bessel form.** With t = (2/(2−p)) m^{(2−p)/2}, H = −(d_t^2 + (q/t) d_t), q = p/(2−p) (B2), on L^2(t^q dt). Setting chi = t^{(q−1)/2} phi gives the Bessel operator on L^2(t dt) with index |q−1|/2 = |n−1|/(2n). This is the s-wave index of L320 ("nu_0 = |n−1|/(2n)").
- **Signed index.** phi = const means chi ∝ t^mu with mu = (q−1)/2 = (1−n)/(2n) (B4). This is +nu_0, the regular branch, for n < 1, and −nu_0, the less singular branch, for n > 1. It is one analytic family.
- **Constant term.** For the Bessel heat kernel with I_mu, the relative constant ∫(K_mu − K_0) t dt = −mu/2 is analytic for mu > −1, so the s-wave constant is (n−1)/(4n).
- **Comparison with L320.** There, "the constant −nu_0/2 gives the entropy coefficient 1/6 − 1/4 per component for n < 1 and 1/6 + 1/4 for n > 1, non-analytic at n = 1; the less singular branch exchanges the two." The zero-flux branch gives 1/6 − 1/4 on both sides (B6, B7).

### 4. Area coefficient (B6–B10)

- **Sum over sectors.** The l ≠ 0 sectors at first order in n−1 have nu_l = |l|/n + O((n−1)^2). Near n = 1 only |l| ≤ 1 is limit-circle, and the numerics show that the matrix picks Friedrichs there (D1). The zeta-regularised sum over l then gives the flat-cone term (1/12)(1/n − n), and the s-wave adds (n−1)/(4n).
- **Per component.** −dR/dn at n = 1 is 1/6 − 1/4 = −1/12.
- **Weights.** N_s scalars, the connection (4 components) and the ghosts (weight −2) give c_A^alg = −N_tot/12 (B8). This equals the second column of the table at L276–284 and c_A^sm of L316.
- **Comparison with c_T.** With c_T = N_tot/6 − 4 (L291), c_A^alg − c_T = (14 − N_s)/4 (B9). Relative to the fixed-state c_A = N_tot/6 the shift is −(N_s+2)/4 (B10). This is the "bosonic contacts −¼(N_s+2)" of L316.
- **kappa_X independence.**
  - kappa_X is the coefficient of rho^2 X, X = T^2. On this cone |T|^2 ∝ (n−1)^2/u^2 (L298), and the integral ∫ u du (n−1)^2/u^2 is (n−1)^2 log. With the tip fixed by the algebra this is analytic, so it gives no entropy.
  - In operator language, the coupling's l-sector effect is n^2 nu_±^2 = l^2 ± 2l(n−1) + ((n−1)/2)^2 (B12, B13). Its first-order contribution cancels in the ± sum (B11), and the coupling is identically absent at l = 0 (A6).
  - Hence the tip term does not depend on kappa_X: E2 shows a zero first-order slope for coupling scales 0, 1 and 2.
- **Reading against item 135.** The nonlinear part of c_n − n c_1 is R(n) times dA_G/deps for a deformation that varies A_G(Sigma) at fixed tip data. Item 135 required that this be a deformation of replica data rather than a change of variables, and it is. Its value, however, is −1/4 per bosonic component, not −4 kappa_X. The two agree only on the content surface N_s = 14 (n_D = 0).

### 5. Numerics (sections C–E, T)

- **Extraction of the constant.** Each sector chain is truncated at K sites with a Neumann outer end, which contributes the universal +1/4. The constant term of Tr e^{−sH} is fitted over s in [10, 200] with the basis {s^{−1/2}, 1, s^{−1}, s^{−3/2}, s^{1/2}, s, s^{3/2}}. The positive powers absorb the outer-end corrections in sqrt(s)/U.
- **Control.** At n = 1 (Laguerre) the method returns 0.25000 (D1, and the l = 0 rows in C).
- **Window stability.** In exploration, the 5-term and 7-term fits over the windows (10, 200), (20, 400) and (40, 800) agree to ≤ 3e−4 for the 7-term basis.

- **Tip-data lesson (recorded honestly).** The absolute 7-term fit over s in [10, 200] gave large spurious tip-data dependence for c ≠ 1: 0.36 against 0.19 at n = 0.8. Exploring larger windows showed slow convergence to the universal value. For example, at c = 3, n = 1 the window sequence (5,100), (10,200), (20,400), (40,800) gave 0.333, 0.294, 0.269, 0.256 against 0.25. That is because the correction terms grow with the size of the tip. The shipped script therefore measures tip-data dependence on the *difference* of heat traces at equal far field. In the difference the outer end and the IR cancel, so it can be fitted at larger s ([100, 3000]). It gives Db ≤ 2.2e−4. The absolute constant is fitted only for c = 1.

Default run (`verify_136.out`, K = 30000), with dev = |b − (1/4 + (n−1)/(4n))|:

| n | b(c=1) | prediction | Friedrichs | dev | Db (c = 0.5 / c = 3 / rand6) |
|---|---|---|---|---|---|
| 0.80 | 0.18762 | 0.18750 | 0.18750 | 1.2e−4 | 1e−5 / −8e−5 / 1e−5 |
| 0.90 | 0.22227 | 0.22222 | 0.22222 | 5e−5 | — |
| 0.95 | 0.23686 | 0.23684 | 0.23684 | 2e−5 | — |
| 1.05 | 0.26188 | 0.26190 | 0.23810 | 2e−5 | — |
| 1.10 | 0.27269 | 0.27273 | 0.22727 | 4e−5 | — |
| 1.20 | 0.29160 | 0.29167 | 0.20833 | 7e−5 | — |
| 1.50 | 0.33319 | 0.33333 | 0.16667 | 1.4e−4 | max 2.2e−4 |

- **Slope.** The symmetric slope at n = 1 is 0.2502 (prediction 0.2503 at h = 0.05). The value is analytic there, so the one-sided values do not split into ±1/4.
- **Scalar l = 1, 2.**
  - l = 1: −0.30595 at n = 0.9 (prediction −0.30625), −0.20532 at n = 1.1 (−0.20511), −0.09457 at n = 1.5 (−0.09359). The other branch would give +0.59 to +0.81.
  - l = 2: deviations of the same size.
  - n = 1: exactly −1/4 and −3/4.
- **Doublet.** Constants agree with the nu_± predictions to ≤ 7e−4. The symmetric quotient of the excess b+ + b− − 2b_s is −8.6e−4 at h = 0.05 and −3.55e−3 at h = 0.1 (ratio 4.13), and −8.0e−4 / −3.2e−3 (ratio 4.01) for l = 2. Ratios near 4 mean the quotient scales as h^2, so there is no first-order term.
- **Tip potential (teeth).** At n = 1.2, adding a potential of 5 at the tip gives b = 0.091, against the zero-flux value 0.292.
- **Off-default run** (`verify_136_offdefault.out`: K = 20000, seed 7, c = 0.7 and 2, n = 0.85, 1.15, 1.3, other windows): ALL PASS, with dev ≤ 1.1e−4 and Db ≤ 7e−5.
- **Mutation** (`mutation_noneumann.out`). Removing the Neumann outer end makes the outer end Dirichlet-like. b then shifts by −1/2 (−0.2272 at n = 1.1), and 4 checks FAIL.

### 6. Literature

No new citations. The facts used are standard and already cited at the anchors used: the flat-cone heat-kernel term (Solodukhin 2011, cited L266) and the Bessel s-wave index (L320). The standard facts that the Bessel heat-kernel constant is −mu/2 with signed mu, and the limit-point/limit-circle classification, are used without a new citation. I am not importing a published result about noncommutative cones. I did not search for one, and none is cited.

### 7. Hypotheses and relaxations (no-go part: the tip does not supply −4 kappa_X)

The no-go depends on these hypotheses:
- (h1) the Poisson-limit block class with a weighted-shift transverse factor;
- (h2) n_D = 0;
- (h3) one loop, alpha = 1;
- (h4) the Λ^2 term at proper times large compared with the tip cell;
- (h5) nearest-neighbour, rotation-invariant tip data (a weighted shift);
- (h6) the replica is the algebra replica rather than the state's Tr rho^n;
- (h7) first order in n − 1.

Relaxations, with what each gives or would give:
- (h2) **Dirac sector in the algebra replica.** Not computed. The Dirac operator on the weighted shift is a positive-aimed computation: it would derive the n_D term of N_s + 4n_D = 14 at the matrix level. This is rank 1 below.
- (h4) **Proper times comparable with the tip cell** (Λ_UV ~ Theta^{−1/2}, eq:LUV-def). Here the tip data can enter: the chain constant is tip-data independent only asymptotically. Not computed. Rank 2.
- (h5) **Non-rotation-invariant tip data or a tip potential.** A potential is not a commutator and moves the constant (T1). Inside the algebra, a potential arises only from non-commutator terms: mass terms, or a Robin-type edge from the state. This connects to B.edge-sector-state, which is blocked while D is parked.
- (h6) **Selection by the state.** Whether the matrix state's Tr rho^n is this replica or the fixed-state replica needs the modular Hamiltonian, which is Problem D. What transfers: if the state realises the algebra replica, then c_A = −N_tot/12 is derived, and G_A = G_T becomes the content condition.
- (h7) **Second order.** It gives no first-law content.
- (h1) **More than four coordinates, or non-block Theta.** Not examined. Expected outcome: the same component-count structure (low value).

## Claim classification

**Established (exact identities).**
- A1–A7: the sector Jacobi form; the coupling vanishes at l = 0 and is diagonal on a^1 ± i a^2; Tr(Box phi) = 0.
- B1–B4: the Bessel reduction and the zero-flux branch.

**Conditional.**
- B5–B13 and C–E: the s-wave constant (n−1)/(4n) (an analytic derivation, numerically verified at the sampled n and tip data); per-component c = −1/12; c_A^alg = −N_tot/12; the gap (14 − N_s)/4; kappa_X independence at first order.
- These hold in the Poisson-limit block class, n_D = 0, one loop, alpha = 1, the Λ^2 term at proper times large compared with the tip cell, sectors |l| ≤ 2 checked numerically, and zeta-regularised l-sum as in the commutative cone.
- The sum over l and the use of the flat-cone term are inherited from L266.

**Numerical evidence (not proof).** The tip-data independence for c ∈ {0.5, 1, 3} plus random first-six conductances, and the Friedrichs selection at |l| = 1, 2.

**Unresolved.**
- Whether Tr rho_D^n of the matrix state is this replica.
- The Dirac sector.
- The regime s ~ tip cell.
- Stationarity of the tensor block (B's missing step).
- The map g^(0) → g.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (CRLF). One canonical splice. No other file changes, and no bib change.

- **PRE.** sha1 `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8`, 911946 B. This equals the live file.
- **ANCHOR.** `\paragraph{Nearest published statements and the reduced-action charge mechanism`. It occurs once in appH and once in `chapters/`, at PRE L548, preceded by `\r\n\r\n`. This is the same anchor item 135 used, so the new paragraph follows the item-135 paragraph directly.
- **Operation.** `POST = PRE.replace(ANCHOR, PAYLOAD + ANCHOR, 1)`.
- **PAYLOAD.** `proposals/136-b-ncone-replica/insert-r1.tex`, sha1 `619b5978082702e7cd2ffa0ab766beee5291ef23`, 5384 B. It has 19 CRLF and 0 bare LF, is ASCII with no BOM, starts `\paragraph{` and ends `PROGRAMME CONDITIONAL.\r\n\r\n`.
- **POST.** sha1 `d1b4e0fc14a06af5cedba751f10b4083e0640cab`, 917330 B (= PRE + 5384). The payload occupies POST L548–566 and the anchor sits at POST L567. The byte copy is `appH-spliced-136-r1.tex`.
- **Kept.** Everything. No existing sentence is replaced.

Text (identical to `payload_src_r1.tex`, LF there; CRLF in insert-r1.tex):

```latex
\paragraph{Replica built from the matrix algebra and the tip regulated by the algebra (conditional; not closure).}
Keep the notation \(c_n\) of the preceding paragraph and the setting of the paragraph on the replica cone coefficient in the block class \(\Theta^{12}=1/f\), \(\Theta^{34}=1\), with \(n_D=0\), one loop, \(\alpha=1\) and the \(\LUV^2\) term. On the Fock space of the \((x^1,x^2)\) factor let \(X=x^1+\mathrm ix^2\) be the weighted shift \(X|m+1\rangle=\lambda_m|m\rangle\), \(\lambda_m>0\), so that \([X,X^\dagger]\) is diagonal with entries \(\delta_m=\lambda_m^2-\lambda_{m-1}^2\) (\(\lambda_{-1}=0\)). In the Poisson limit \(\lambda_m^2\) is \(r^2\) and \([X,X^\dagger]\) is \(2\Theta^{12}\), so
\[
  \lambda_m^2=\bigl((n+1)(m+c)\bigr)^{2/(n+1)}
\]
gives \(f=r^{n-1}\), the cone of angle \(2\pi n\) carried by the Poisson structure, with \(\rho\propto r^{n-1}\). Here \(c>0\) and any change of finitely many \(\lambda_m\) are data of the tip, which the algebra regulates: the matrix coordinates generate the algebra of the cover, so their contraction \(\gamma\) is regular and the cone is carried by \(\rho\), whereas in the pulled-back replica the coordinates are pulled back by the \(n\)-to-one projection and do not separate the sheets.

\emph{Exact structure.} The operator \(\Box=\sum_a[x^a,[x^a,\cdot\,]]\) preserves \(\ell\) on \(\phi=\sum_m\phi_m|m\rangle\langle m+\ell|\) and acts there as the Jacobi matrix with diagonal \(\tfrac12(\lambda_{m-1}^2+\lambda_m^2+\lambda_{m+\ell-1}^2+\lambda_{m+\ell}^2)\) and off-diagonal \(-\lambda_m\lambda_{m+\ell}\); for \(\ell=0\) this is the graph Laplacian with conductances \(\lambda_m^2\) and no link below \(m=0\). Since \([x^1,x^2]=\tfrac{\mathrm i}2[X,X^\dagger]\) is diagonal, the coupling \(2[[x^a,x^b],\cdot\,]\) of the connection operator vanishes for \(\ell=0\) and acts on \(a^1\pm\mathrm ia^2\) for \(\ell\neq0\) as multiplication by \(\pm(\delta_m-\delta_{m+\ell})\); \(a^3\), \(a^4\) and the ghosts carry \(\Box\). These statements are exact for every choice of the \(\lambda_m\).

\emph{Branch selected by the trace.} A commutator is traceless, so \(\operatorname{Tr}(\Box\phi)=0\) and the \(\ell=0\) chain carries no flux into the tip. In the Poisson limit this sector is \(-\partial_m m^p\partial_m\) with \(p=2/(n+1)\), whose zero modes are \(1\) and \(m^{1-p}\) with flux \(0\) and \(1-p\); zero flux selects \(\phi\to\mathrm{const}\). In the proper distance this is the Bessel problem of index \(|n-1|/(2n)\) of the paragraph on replica prescriptions, with the solution \(\propto u^{\mu}\), \(\mu=(1-n)/(2n)\): the regular branch for \(n<1\) and the less singular one for \(n>1\), analytic in \(n\). Its constant term is \(-\mu/2=(n-1)/(4n)\), so for each bosonic component the constant of the relative transverse heat trace is
\[
  R(n)=\frac1{12}\Bigl(\frac1n-n\Bigr)+\frac{n-1}{4n}+O\bigl((n-1)^2\bigr).
\]
The chains were diagonalised with \(2\times10^4\) and \(3\times10^4\) sites at proper times large compared with the tip cell. For \(0.8\le n\le1.5\) the \(\ell=0\) constant is \((n-1)/(4n)\) to \(2\times10^{-4}\), and it changes by less than \(3\times10^{-4}\) when \(c\) or the first six \(\lambda_m\) are changed. The \(\ell=1,2\) scalar sectors take the Friedrichs values \(-\nu_\ell/2\), \(\nu_\ell=\sqrt{\ell^2+((n-1)/2)^2}/n\), also where \(\nu_1<1\). The doublet sectors follow the Poisson-limit indices \(\nu_\pm\) with \(n^2\nu_\pm^2=\ell^2\pm2\ell(n-1)+((n-1)/2)^2\); the sum \(\nu_++\nu_-\) has no term of first order in \(n-1\) for any scale of the coupling, and the chains confirm this for the scales tested. A potential at the tip, which is not a commutator, moves the \(\ell=0\) constant away from \((n-1)/(4n)\).

\emph{Consequence for the area term.} The tip therefore supplies a cone-only contribution to \(c_n-nc_1\) that is not linear in \(n\), the term \((n-1)/(4n)\), and it is not a change of variables. Per component \(-\partial_nR|_{n=1}=\tfrac16-\tfrac14=-\tfrac1{12}\), so the replica of the algebra has the area coefficient \(c_A^{\mathrm{sm}}=-N_{\mathrm{tot}}/12\) of the paragraph on the smooth first-order cone, now with neither a branch nor a tip-data dependence. Relative to the fixed-state replica the tip term is \(-(N_s+2)/4\), a count of bosonic components that does not depend on \(\kappa_X\): the coupling that carries \(\rho^2X\) enters \(c_n\) only at order \((n-1)^2\). The term \(-4\kappa_X\) required in the paragraph on the matrix gauge realisation is therefore not produced as such, and \(G_A=G_T\) holds in this replica only for \(N_s=14\), the case \(n_D=0\) of the condition \(N_s+4n_D=14\) of the paragraph on replica prescriptions.

These statements are for the block class, the Poisson limit away from the tip, the bosonic sectors with \(n_D=0\), one loop, \(\alpha=1\), the \(\LUV^2\) term with proper times large compared with the tip cell, and the sectors \(|\ell|\le2\) checked numerically at the sampled \(n\); the tip itself is treated exactly. They do not show that \(\operatorname{Tr}\rho_D^n\) of the matrix state is this replica, and they do not treat Moyal corrections at the cutoff, the Dirac sector, edge modes or the measure of the matrix integral. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Labels and references.** The payload uses only `\ref{ass:EE}` (defined once, ch06). There are no new labels. Cross-references are by paragraph description; the referenced paragraphs are listed with their live lines:

| Referenced paragraph | Live lines |
|---|---|
| preceding paragraph (item 135) | L527 |
| replica cone coefficient | L256 |
| replica prescriptions | L320 (Bessel index L320, condition N_s + 4n_D = 14 at L329) |
| smooth first-order cone (in the spin-term paragraph) | L313/L316 |
| matrix gauge realisation (−4 kappa_X) | L501/L510 |

**Stale-sentence check (item-135 lesson).** I grepped `chapters/` for "noncommutative cone", "tip regularisation", "not derived here", "branch issue" and "not computed anywhere".
- **L316**, "The branch issue of the unregularised singular-rho cone is not removed." Still true: the new paragraph treats the algebra-regulated cone, not the unregularised one, and states that it has no branch dependence.
- **L318**, "which replica the matrix state selects depends on the state and the tip regularisation, which are not derived here." The word "here" is local to that paragraph. The new paragraph derives the tip of the algebra replica but explicitly does not derive the state's selection ("They do not show that Tr rho_D^n of the matrix state is this replica"). Still true; no edit needed.
- **L357**, "which replica the matrix state selects is not derived here." Still true.
- **L519 (065)**, "for Moyal corrections and the measure of the matrix integral it is not computed anywhere in this book." Still true. The new paragraph computes no Jacobian term: the replica is a change of background with the flat matrix measure, and the payload disclaims both Moyal corrections at the cutoff and the matrix-integral measure.
- **L546 (135)**, "They do not treat ... the measure of a noncommutative cone." This is a scope statement of that paragraph and is still true, since the new paragraph also does not compute a measure Jacobian.
- **No contradiction with L316's "For a regularised smooth family ... c_A^sm = −N_tot/12".** The new paragraph agrees with it and supplies the algebra-level derivation.

**Right margin.** The two displays are short. Inline math is short; the longest inline pieces are `\(n^2\nu_\pm^2=\ell^2\pm2\ell(n-1)+((n-1)/2)^2\)` and `\(\nu_\ell=\sqrt{\ell^2+((n-1)/2)^2}/n\)`, and both set without overfull. Compile scan: one Overfull \hbox, 1.215pt at lines 3542–3543. That is the repo baseline box (3523–3524 after item 135) shifted by +19, the payload's line count. There is no new box and none above 2pt.

## Verification scripts

Files in `proposals/136-b-ncone-replica/`:

| File | Purpose |
|---|---|
| `verify_136.py` | Sections A (exact matrix identities), B (sympy), C–E (numerics), T (teeth). |
| `verify_136.out` | Default run. |
| `verify_136_offdefault.out` | Off-default run. |
| `make_136.py` | Generator: CRLF payload, 14 hygiene guards with 14 injected positive controls (all CTRL-FIRED), anchor and PRE checks, canonical splice, independent slice recomputation of POST. Output in `make_136_r1.out`. |
| `payload_src_r1.tex` | Payload source. |
| `insert-r1.tex` | Payload bytes. |
| `appH-spliced-136-r1.tex` | POST bytes. |
| `mutation_noneumann.out` | Mutation run (Neumann outer end removed): 4 FAIL. |
| `cert-136-r1.txt` | Out-of-repo compile certificate (session scratchpad copy, pdflatex/bibtex/pdflatex/pdflatex rc 0/0/0/0, 458 pp, 0 undefined, 0 multiply defined, 0 bibtex warnings, only the 1.215pt baseline box; pdftotext probe of the title = 1). |

**sha1 pins (proposal folder):**

| File | sha1 |
|---|---|
| `verify_136.py` | `19ab5fa7eeafa803147e918824d44dfc1e4e13b7` |
| `verify_136.out` | `f10b237dce76b5bc419ee102a43ff8ff94745992` |
| `verify_136_offdefault.out` | `e2eba4708518eb4f39a81ee59fbbd09c5ecc8ba7` |
| `mutation_noneumann.out` | `7ed0145b540c831b6ab4ef294bc0cccb78136f49` |
| `make_136.py` | `3ba134538573f13bd69ada31958fa808e6ac9a0b` |
| `make_136_r1.out` | `2e2fbbbeb7d557906970ef6fc03989e43781c5a5` |
| `payload_src_r1.tex` | `9e670f254ebbaebda6f360fb8eb5b099c063418f` |
| `insert-r1.tex` | `619b5978082702e7cd2ffa0ab766beee5291ef23` (5384 B) |
| `appH-spliced-136-r1.tex` | `d1b4e0fc14a06af5cedba751f10b4083e0640cab` (917330 B) |
| `cert-136-r1.txt` | `6e92a42ae8ac78a027df815ecfc3100db1200080` |

**Reproduction pack** (from the repo root):

1. `python proposals/136-b-ncone-replica/verify_136.py` (defaults K = 30000, about 10–15 min). Expected `ALL PASS`, with 31 PASS lines and output byte-identical to `verify_136.out`. Invariants:
   - A1–A7 PASS (exact);
   - B6 c = −1/12; B8 c_A^alg = −N_tot/12; B9 gap (14 − N_s)/4, zero only at N_s = 14; B11 d/dn(nu_+ + nu_− − 2 nu_s)|_1 = 0;
   - C1 the s-wave constant equals 1/4 + (n−1)/(4n) within 1.5e−3 (observed ≤ 1.4e−4); C2 the tip-data shift is < 1.5e−3 (observed ≤ 2.2e−4); C3 it differs from Friedrichs for n > 1; C4 the slope is 0.2502;
   - D1 Friedrichs values for l = 1, 2, with n = 1 giving 1/4 − l/2;
   - E2 first-order doublet excess ≈ 0 for g = 0, 1, 2;
   - teeth T1–T3 PASS, meaning the mutation is detected.
2. Off-default (shipped): `python proposals/136-b-ncone-replica/verify_136.py --K 20000 --seed 7 --tipc 0.7,2 --nlist 0.85,1.15,1.3 --window 12,240 --dwindow 80,2500`. Expected ALL PASS, byte-identical to `verify_136_offdefault.out`.
3. `python proposals/136-b-ncone-replica/make_136.py`. Expected payload guards CLEAN, 14× CTRL-FIRED, and the PRE/INS/POST sha1s above.
4. Mutation teeth:
   - **Run.** In `chain()`, I dropped the `d[-1] -= ...` Neumann line and ran the result with `--K 8000 --nlist 1.1 --tipc 1 --window 8,120 --dwindow 40,600`. Output `mutation_noneumann.out`: C1, D1, D2 and E1 FAIL (4 FAIL), and b shifts by −0.5.
   - **Suggested, not run by me:**
     - in section C, replace the prediction by the Friedrichs value. C1 FAILs (T2 already does this internally);
     - add `d[0] += 5` to the l = 0 chain. C1 FAILs (T1).

## Decisions Taken

1. **Which replica of the algebra to build.**
   - Chosen: the weighted-shift realisation, in which the matrix coordinates generate the algebra and the cone is carried by Theta.
   - Rejected: a "cyclic cover" algebra H ⊗ C^n with Laguerre index |l|/n. Its l-sector operators J_{|l|/n} are not of the form sum_a ad_{x_a}^2 for a single matrix configuration: the off-diagonals lambda_m lambda_{m+l} are fixed by one sequence lambda for all l at once. It would also put the cone in a structure not generated by the matrix coordinates.
   - The chosen route keeps spacetime emergent, since the conical geometry is a property of the matrix configuration.
2. **Bundling.** I did not bundle B.jacobian-derivative-anomaly. It shares no derivation with this package: Moser/Seiberg–Witten maps concern field redefinitions at N = infinity, not the tip spectrum. It stays queued.
3. **Fermions.** n_D = 0 only. The Dirac operator on the weighted shift needs its own construction and gluing analysis; it is ranked first among the open avenues.
4. **No edit of L318 or L357.** Both are local "not derived here" statements and remain true, as argued in the stale-sentence check. Adding a forward reference would cost a second splice for no gain in accuracy.
5. **Where to place the paragraph.** After the item-135 paragraph rather than next to L313–318. The dispatched question is framed in item 135's c_n language, and the 135 closing sentence names the noncommutative cone. The paragraph refers back to L313–329 by description.

## Milestone assessment

Routine. The branch selection derived from tracelessness is a genuine algebra-level sub-lemma, but it does not derive a critical-path step. It fixes the replica coefficient within a conditional class and shows that −4 kappa_X is not supplied there. No MILESTONE.md trigger applies.

## Status-label recommendation

Critical-path list from ch17 and appH: A, B, C, D1, E, F, G-derived and N. Affected label: B is unchanged ("Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."). No change is recommended.

## Author decision needed

None.

## Remaining open step

To close B one still needs:
- (i) fixed-volume stationarity of the tensor block from eq:Smatrix;
- (ii) the area coefficient of the replica that the matrix state actually realises (Tr rho_D^n), which needs the modular Hamiltonian at Sigma;
- (iii) the map g^(0) → g.

Within this edge, the ranked open avenues (derivation-first):

| Rank | Avenue | Aim | Status |
|---|---|---|---|
| 1 | Dirac sector on the weighted shift (B.ncone-replica-dirac) | Derive the n_D coefficient of the algebra replica. This would test whether N_s + 4n_D = 14 is the matrix-level condition. | Positive-aimed. |
| 2 | Proper times comparable with the tip cell (Λ_UV ~ Theta^{−1/2}) | Compute the s-dependent relative trace of the chains, where the tip data can enter. This is the only place inside the algebra replica where a tip-data-dependent, non-universal term could appear. | Positive-aimed. |
| 3 | B.jacobian-derivative-anomaly (frontier) | Unchanged. | Unchanged. |
| 4 | B.largeN-saddle-measure (frontier) | Unchanged. | Unchanged. |
| 5 | State selection (B.edge-sector-state) | What transfers: if the state realises the algebra replica, c_A = −N_tot/12 is derived and G_A = G_T is the content condition N_s = 14 at n_D = 0. | Gated on D (blocked-by author direction). |
| 6 (bottom) | More coordinates or non-block Theta | Expected outcome: the same component-count result. | Low value. |

## Special instructions for the gatekeeper

- **Do not let the payload be read as** deriving B, deriving Tr rho_D^n of the state, or deriving G_A = G_T. The statement is conditional on the class, and "G_A = G_T only for N_s = 14" is a content condition, not a prediction.
- **The "Friedrichs" claim at l = 1, n > 1 is numerical** (limit-circle sector). Please run the off-default pack and one more n, for example `--nlist 1.4`.
- **Re-derive by hand:**
  - the sector formula (four shift relations);
  - the zero-flux → phi = const → mu = (1−n)/(2n) chain, including the sign: chi = t^{(q−1)/2} phi and q − 1 = (1−n)/n;
  - −dR/dn|_1 = −1/12.
- **The l-sum is zeta-regularised as in the commutative cone.** This is inherited, not re-derived at the matrix level.
- **The fit basis is empirical.** The n = 1 Laguerre control and the window stability are the evidence for it.
- **Runtime.** The default run takes about 10–15 minutes, with about 80 tridiagonal diagonalisations at K = 3×10^4, about 8 s each. Running the default and off-default runs in parallel is fine.
- **Fit systematics.** The absolute-constant fits are biased at small windows when the tip data differ from c = 1. This is why tip independence is measured on heat-trace differences (C2). Please try one wider `--dwindow`, for example 300,6000, to see the shift decrease.

