# Proposal 216-b-connection-rdm-pbreaking, round 2

## Changes from r1

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS, OPEN 0/2, no blocking findings. Every finding is addressed below. The mathematics of the package is unchanged; all payload edits are wording, made by the byte-level script `edit216_r2.py` (placeholders converted with bytes([92]); control bytes and per-command backslash counts asserted before and after, with positive controls). The payload diff r1 -> r2 is `payload_r1_r2.diff`.

| Finding | Edit (payload `payload_src_r2.tex`) | Tag in `edit216_r2.py` |
|---|---|---|
| **M1** (major): L as written (s^{(d-2)/2} for all d) has no ln s term, so "no logarithmic term" held by fiat, and the parity count would have killed the d = 2 constant, contradicting "the finite term is not constrained"; L was stated for the unnormalised ell_n[eps c_--] | the L sentence replaced **verbatim** by the review's corrected snippet: L is now stated for the normalised combination ell_n - n ell_1, its unbounded part is s^{(d-2)/2} for d < 2 and a ln s term for d = 2, and the finite part lies outside the expansion | `M1+m2` |
| **m2** (minor, folded into M1): "of the same kind as" overstates; name the jump | included in the M1 snippet: "analogous to the second hypothesis ..., here for coefficients that jump across the slice" | `M1+m2` |
| **M2** (major): the rotation-invariant headline could be read as removing the first hypothesis at (6,2) | sentence replaced **verbatim** by the review's snippet: "derived for the bosonic sectors", values "at n_D=0, and of their bosonic part for n_D>0" | `M2+m3` |
| **m3** (minor, folded into M2): the completed replica adds E_delta, Omega_delta and is not literally Tr rho_D^n | included in the M2 snippet: "of the replicas built on the doubled data of rho_D" | `M2+m3` |
| **m1** (minor): the DtN paragraph's reduction is already a statement at every cutoff order about constant Theta-bar | sentence replaced **verbatim** by the review's snippet: "This extends the reduction of the paragraph on Dirichlet-to-Neumann data from the constant block Theta-bar to radial block backgrounds." | `m1` |
| **Downstream consistency with the corrected L** (orchestrator instruction: check every sentence relying on the old L wording) | two minimal edits, see below | `D1`, `D2` |
| **m4** (minor, proposal only): lattice L6 is a linearity consequence, not a test of the I-parity selection rule | corrected in the lattice table and the verification-script table of this proposal; no manuscript action (the manuscript lattice sentence never claimed it) | none |
| **m5** (record keeping): review-215-r2 avenue-5 label error | for the ledger ## 216 entry (orchestrator); confirmed here in "Target and status"; no manuscript text affected | none |

**Snippets checked before use.** I re-derived each snippet and found no mathematical error, so all three are used verbatim.
- M1: with L for ell_n - n ell_1, the unbounded part has dimensions d = 0 (s^{-1}, order Lambda_UV^2), d = 1 (s^{-1/2}, order Lambda_UV) and d = 2 (ln s). C_n := ell_n[eps c_--] - n ell_1[eps c_--] is exactly I-odd, because each of ell_n and ell_1 is (the cover with n = 1 is the plane, and I acts on it). The (-1)^d count then kills d = 0 and d = 2 and leaves d = 1. The finite part is outside L, so "the finite term is not constrained" is now consistent rather than contradicted. The parity count itself is unchanged.
- M2: removing the n_D > 0 Dirac parts is exactly the restriction the last sentence of the c_-- != 0 block already makes, now stated at the headline.
- m1: the DtN paragraph (appH L2721) already says the odd part "enters no first-order Renyi entropy, at any order in the cutoff", so the r1 phrase "there at order Lambda_UV^2 ... and to every order in the cutoff" misdescribed it.

**Downstream sentences checked against the corrected L.**
- "The difference therefore has no term of order \LUV^2 and no logarithmic term" (r1). With L now stated for the normalised combination, the unnormalised ell_n[eps c_--] is not controlled by L: it also carries bulk volume terms and slice terms that cancel only in ell_n - n ell_1. **D1** replaces the subject: "The combination ell_n[eps c_--] - n ell_1[eps c_--] therefore has no term of order \LUV^2 and no logarithmic term".
- "the first-order data of rho_D at these two orders" (r1). For the same reason the conclusion concerns the data entering the Renyi entropies, (ln Z_n - n ln Z_1)/(1-n), which are fixed by ell_n - n ell_1. **D2**: "the first-order R\'enyi data of rho_D at these two orders". The item-215 log functionals are logarithmic coefficients of the replicas at first order in 1-n, so they are covered; the spelling R\'enyi matches the four existing uses in appH.
- "Terms of odd dimension, among them one of order \LUV, are allowed by this argument and not computed, and the finite term is not constrained" (kept). Under the corrected L the only odd d in the unbounded part is d = 1. Higher odd-dimension contributions, if any, lie in the bounded part, which the argument does not constrain, so the sentence is accurate as it stands.
- "This difference is odd under the inversion I ..." (kept). It concerns the exact unnormalised difference and holds for it, and hence for the normalised combination.
- "Along these the replica partition function of rho_D and the integral over the background on the cover agree ..." in the c_-- = 0 block (kept). This is the exact identity of the lemma. The m3 wording concerned only the "of rho_D itself" phrasing in the headline sentence, which is replaced.

No other payload change. The anchor, the insert-only operation, PRE, the closer (13 -> 14), refs and labels are unchanged. The payload still has 22 CRLF lines at POST L2906-2927. `sym216.py` and `lattice216.py` are unchanged (sha1 2d05dc24..., f2831f31...) and were not re-run, since no claim they check changed: the edits are wording and scope only. Their r1 outputs remain valid, and the gatekeeper re-ran both in review-r1.

## Result

Positive, conditional, derivation-grade. For a stated class this package removes the first of the two hypotheses added in the item-215 paragraph ("Along directions that break the reflection of the slice, the replica partition function is taken to be the integral over the background on the cover"), and it bounds what is left elsewhere.

1. **Exact first-order identity (all orders in the cutoff).**
   - Setting: radial block backgrounds Theta^12 = 1/F(r^2), Theta^34 = 1/b(x^3,x^4); Poisson limit, Gaussian order, one loop, alpha = 1; bosonic sectors; first order in t; rho_D the state prepared by H_- with the recorded P pairing (fibre identified).
   - Result, for every n >= 1 and every proper-time limit: ell_n[doubled data] = ell_n[c_{++}] + ell_n[eps c_{--}], and ell_n[c] = ell_n[c_{++}].
   - Consequences: the background integral is the exact mean of the first-order replica data of the states prepared by H_- and H_+, and the error of the first hypothesis is carried only by the component that is odd under both P and R_pi.
2. **First hypothesis derived on c_-- = 0 directions, in the bosonic sectors.** These include every rotation-invariant direction and directions that break P on nonconstant b, with the witness checked symbolically. Every (A, Y, Z) value of item 215 is attained on such directions. So, with the second hypothesis unchanged, every value of the item-215 first-order log functionals at n_D = 0, and of their bosonic part for n_D > 0, is the log response along a rotation-invariant direction of the replicas built on the doubled data of rho_D.
3. **General directions: selection rule under the stated locality assumption L.**
   - L (r2 form): the unbounded part of ell_n - n ell_1 of eps c_-- is s^{(d-2)/2} for d < 2 plus a ln s term at d = 2, times Sigma-integrals of local monomials of dimension d.
   - Exact I-oddness then gives: no Lambda_UV^2 term and no log term in the normalised difference. So at these two orders the first-order Renyi data of rho_D are those of the background integral along every direction of the class, without the first hypothesis.
   - The d = 1 (order Lambda_UV) term is allowed and not computed, and the finite part is not constrained.
4. **Bound.** Dirac sectors are not covered. For n_D > 0, and so at (6,2), the Dirac part keeps the first hypothesis.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing here derives stationarity or Assumption EE.

## Target and status

- **Problem B** (appH L2202-2205, verbatim, re-checked against PRE 6568bdcf): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L123 reads "CRITICAL PATH; OPEN"; there is no discrepancy.
- **Original target:** derive delta S_D = 0 for fixed-volume (including non-conformal tensor-block) variations from the microscopic action, with a specified map g^(0) -> g and no pre-existing metric.
- **Dependencies:** Assumption dictionary (Problem A) and Assumption emergent-op; the recorded P pairing and doubled-data replica (appH L2712-2723); the radial block class (L2661-2711); the item-211 and item-215 data (L2816-2905).
- **Classification:** PROGRAMME-CONDITIONAL. The package removes a hypothesis from a sub-lemma (item 215) and closes nothing.
- **m5 (confirmed).** review-215-r2 "Open avenues" item 5 calls "H2" the content that the item-215 payload states first. Avenues 2 and 5 of that review describe the same hypothesis, the first one. The manuscript text uses only "the first/second of the two hypotheses of the preceding paragraph", so no manuscript text is affected. Note for the ledger ## 216 entry.

## Source reading

Digest plus targeted reads. No full scan was done: the change is insert-only, and protocol 3(c) does not fire (confirmed by review-r1). The live appH was re-hashed for r2: 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1,309,428 B, which equals PRE. The round-1 reads are unchanged (see proposal-r1.md, "Source reading").

Additional reads for r2:
- review-r1 in full;
- the four existing `R\'enyi` uses in appH, to match the spelling;
- the item-215 paragraph wording on the log coefficients (L2856-2904), to confirm that the functionals are logarithmic coefficients of the replicas at first order in 1-n, hence Renyi data;
- the live chapters, searched for every new cert probe (all absent; the guard is in `cert216_r2.py`).

## Research and reasoning

The derivation is that of r1 (proposal-r1.md, "Research and reasoning"; re-derived and accepted in review-r1, Checks 1-6), apart from the changes below.

### Corrected locality assumption and the selection rule (M1)
Write C_n[c] := ell_n[eps c_--] - n ell_1[eps c_--].
- **I-oddness.** The inversion I = R_pi o R_pi^Sigma acts on the n-sheeted cover for every n, including n = 1. Also eps o I = -eps, and I commutes with P and R_pi. So for each n and each s, ell_n[eps (I c)_--; I bg] = -ell_n[eps c_--; bg], and C_n inherits the oddness.
- **L (r2).** As s -> 0, the unbounded part of C_n is sum_{d<2} s^{(d-2)/2} Lambda_d + ln s Lambda_2. Each Lambda_d is a sum of Sigma-integrals of monomials of total dimension d in the jets at Sigma of c and of the background, with a derivative and a connection counting 1 and an endomorphism 2. The bounded part, including the finite term, is not described by L.
  - L is analogous to the second hypothesis of item 215, which concerns the log coefficient of the background replicas.
  - It is a separate assumption because the doubled coefficients jump across the slice.
- **Parity count (unchanged from r1, accepted in review-r1 Check 4).** In tensor-fibre sectors a jet of dimension delta has I-parity (-1)^delta componentwise, so a monomial of dimension d has parity (-1)^d. The functionals Lambda_d are universal local expressions, and C_n is I-odd. Therefore Lambda_0 = Lambda_2 = 0 and Lambda_1 is free.
- **Conclusion.** The normalised difference has no s^{-1} (Lambda_UV^2) term and no ln s term. The Renyi entropies S_n = (ln Z_n - n ln Z_1)/(1-n) at first order in t depend on ell_n - n ell_1. Hence at the area and log orders the first-order Renyi data of rho_D equal those of the background integral along every direction of the class, under L and without the first hypothesis. This includes the item-215 log functionals, which are logarithmic coefficients of the replicas at first order in 1-n.
- **Why the unnormalised form was wrong.** ell_n alone contains n times a bulk volume integral (at orders s^{-2}, s^{-1}, ...) and slice terms. The bulk and slice terms cancel against n ell_1 only in the normalised combination. L for ell_n alone would therefore have been false as stated, as well as lacking the ln s term.

### Bosonic restriction of the headline (M2)
The c_-- = 0 identity is established only for the bosonic sectors, because the setting of the paragraph is bosonic. The item-215 functionals at n_D > 0 carry Dirac weights. So the headline is now restricted to n_D = 0 and to the bosonic part for n_D > 0. This is the same restriction as in the last sentence of the c_-- != 0 block.

### Lattice L6 (m4)
L6 checks ell-difference(R_pi dM) = -ell-difference(dM).
- R_pi acts on the (-,-) component by -1, and the difference is linear in the (-,-) component (lemma).
- So L6 is a consequence of linearity plus the lemma.
- It does **not** test the I-parity selection rule. The lattice has no dimension count, and the selection rule concerns the coefficients of the proper-time expansion, which the lattice does not resolve.
- The r1 label "(the reduced-plane image of I)" is withdrawn as a description of what L6 confirms. The manuscript lattice sentence does not mention L6 or the selection rule and is unchanged.

| Check | Statement | Result |
|---|---|---|
| L1 | doubled = background when c_{--} = 0 | abs diff <= 2.5e-16 (gatekeeper seed 4471: <= 8.9e-16) |
| L2 | difference equals the (-,-) difference | holds |
| L2b | background blind to (-,-) | holds |
| L3 | background = mean of the two states | holds |
| L4 | background sees only (+,+) | holds |
| L5 (teeth) | (-,-) difference nonzero | O(1e-2 to 1e-1), comparable to the response |
| L6 | difference flips sign under R_pi acting on the direction (a linearity consequence of the lemma; not a test of the I-parity selection rule) | holds |
| C1 (control) | P-invariant, R_pi-breaking background makes L1 fail on a (-,+) direction | fires |
| C2 (control) | P-breaking background makes L1 fail | fires |

### Fork analysis and ranked open avenues
The fork analysis is unchanged from r1. The ranking follows review-r1, derivation-first:
1. **Dirac sectors at (6,2).** OS-reflection invariance of the antiperiodic and periodic Dirac replicas under the recorded gluings, then the I-count with the Clifford grading. This would remove the first hypothesis from the fixed-state value -4Y/24pi. It is gated on the fermion-gluing record, not on A.
2. **Prove L for ell_n - n ell_1** with coefficients that jump across the slice, via a polyhomogeneous small-tau expansion on the blow-up of Sigma. This would make the area/log-order statement unconditional for all bosonic directions.
3. **The odd-order (Lambda_UV) Sigma-datum** of rho_D along (-,-) directions.
4. **Backgrounds invariant only under P and R_pi.** The lemma needs no more than this.
5. **Second order in t.**
6. **Bottom: the chart-only pairing.** Likely a further bounded no-go.

## Claim classification

| Claim | Class |
|---|---|
| Background (rho, T1, T2) invariant under P, R_pi, rotations, for general F, b | established (exact symbolic) |
| Lemma ell_n[dbl] = ell_n[c_{++}] + ell_n[eps c_{--}], ell_n[c] = ell_n[c_{++}], and the mean over the two states | established derivation (symmetry), within the recorded doubled-data replica, bosonic sectors; lattice-confirmed |
| First hypothesis at first order along c_{--} = 0 directions, all cutoff orders, bosonic sectors | derived within the recorded replica and pairing; programme-conditional (ass:dictionary, ass:emergent-op) |
| Witness: P-breaking, rotation-invariant, delta rho = 0, Y-density 2 d_3 v, D[X] != 0 | established (exact symbolic; nonvanishing at a sample point) |
| All 215 (A, Y, Z) values attained on rotation-invariant directions | established |
| 215 functionals at n_D = 0 (bosonic part for n_D > 0) as responses of the replicas built on the doubled data of rho_D | conditional on the second hypothesis, ass:dictionary, ass:emergent-op |
| No Lambda_UV^2 or ln s term in ell_n - n ell_1 of eps c_-- for general directions | conditional on L (stated, r2 form) |
| d = 1 term allowed, finite part unconstrained | established (scope statement) |
| Dirac sectors keep the first hypothesis | unresolved (bound) |
| Stationarity, Assumption EE, emergent metric | unresolved (not addressed) |

## Proposed changes

**File and operation.** `chapters/appH-microscopic-proofs.tex`, insert-only, unchanged from r1. The new paragraph goes immediately after the item-215 paragraph, whose last sentence ends "... or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.", and before the unique two-line anchor (PRE L2906-2907):

```
\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}
The nearest published analogues compute entanglement
```

**Anchor and kept text.**
- The anchor occurs once, preceded by a blank CRLF line; both are asserted.
- Nothing is replaced; every existing sentence stays.
- The item-211 sentence "For directions that break the reflection of the slice, the integral over the background is not established as the reduced density matrix of the connection sector" stays true, since only first-order replica data are compared.
- No stale passage elsewhere.

**Closer, labels and refs.**
- The closer "Problem~B remains open and PROGRAMME CONDITIONAL." goes from 13 to 14.
- No new label and no citation.
- Refs ass:dictionary, ass:emergent-op and ass:EE are used once each, and all are defined.

**Pins (r2):**
- PRE: 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1,309,428 B (unchanged; re-hashed).
- SRC: e59910bd7009e5ced350ccd4823b8d937bd5eb62, 8463 B.
- INS: 2a294cc32417c9267b7f7350191302405494ed9a, 8486 B, 22 CRLF.
- POST: a3865d5627f1a11570622a5d6f652ca6f6ad0bd4, 1317914 B.

```latex
\paragraph{The reduced density matrix along directions that break the reflection of the slice (conditional; not closure).}
Keep the setting of the two preceding paragraphs: the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), the radial block background \(\Theta^{12}=1/F(r^2)\), \(\Theta^{34}=1/b(x^3,x^4)\), first order in \(t\) along \(\omega_t=\bar\omega+t\,\mathrm d\varpi\), and the bosonic sectors (scalars, connection sector and ghosts). As in the paragraph on Dirichlet-to-Neumann data, \(\rho_D\) is the reduced density matrix on the wedge \(x^1>0\) of the slice \(x^2=0\) of the state prepared by \(H_-=\{x^2<0\}\), with the reflection \(P\) of the chart and the matrix index and the fibre identified across the slice, so that \(\operatorname{Tr}\rho_D^n\) is the integral on the \(n\)-sheeted cover with the doubled data on every sheet: the coefficients on \(H_-\) and their image under \(P\) on \(H_+\). Let \(c\) be the first-order change of the coefficient fields of the Gaussian action (the measure \(\rho\), \(\rho K^{\mu\nu}\) and the coupling \(\rho\,\Theta^{\lambda\sigma}\partial_\lambda\Theta_{\mu\nu}\)), and \(\ell_n[c]\) its first-order insertion on the cover of the background, with one proper-time limit per operator, so that the first-order change of \(\ln Z_n\) is \(-\ell_n[c]\) for the integral over the background and \(-\ell_n\) of the doubled data for \(\rho_D\).

\emph{Symmetries and a first-order identity.} The coefficient fields of the background are invariant under \(P\) and under the rotations of the \((x^1,x^2)\) plane acting on the chart and the matrix index together, in particular under the rotation \(R_\pi\) by \(\pi\) (exact for general \(F\) and \(b\)). Both act on the cover with the fibre glued without rotation, \(R_\pi\) as the rotation by \(\pi\) about \(\Sigma\), and \(\ell_n\) is invariant under both. Write \(c=c_{++}+c_{+-}+c_{-+}+c_{--}\) by parity under \(P\) and under \(R_\pi\), and \(\epsilon=1\) on \(H_-\), \(\epsilon=-1\) on \(H_+\). The doubled data are \(c_{++}+c_{+-}+\epsilon\,(c_{-+}+c_{--})\), and \(c_{+-}\) and \(\epsilon\,c_{-+}\) are odd under \(R_\pi\), so for every integer \(n\ge1\) and every value of the proper-time limit
\[
  \ell_n[\text{doubled data}]=\ell_n[c_{++}]+\ell_n[\epsilon\,c_{--}],\qquad \ell_n[c]=\ell_n[c_{++}] .
\]
The state prepared by \(H_+\) has the doubled data with \(-\epsilon\) in place of \(\epsilon\), so for every direction the first-order replica data of the integral over the background are the mean of those of the two states.

\emph{Directions with \(c_{--}=0\).} Along these the replica partition function of \(\rho_D\) and the integral over the background on the cover agree to first order in \(t\), at every order in the cutoff, including the logarithmic and finite terms. This holds for every direction invariant under the rotations about \(\Sigma\), whose coefficient fields are then invariant under \(R_\pi\), and these include directions that break the reflection. An example on every radial block background is
\[
  \varpi=A\,(x^1\mathrm dx^2-x^2\mathrm dx^1)+\bigl(\Phi+\tfrac12r^2v\bigr)\mathrm dx^4,\qquad
  r^2A=-\frac1{2b}\int_0^{r^2}\!F(\sigma)\bigl(\partial_3\Phi+\tfrac12\sigma\,\partial_3v\bigr)\mathrm d\sigma ,
\]
with \(\Phi\) and \(v\) functions of \((x^3,x^4)\): \(\delta\rho=0\) holds exactly, the first-order coefficient fields are invariant under the rotations and the \(P\)-odd part of the coupling is not zero, \(\Delta_\perp\delta\omega_{34}=2\partial_3v\) on \(\Sigma\), and \(\mathsf D[X]=2\,\partial_\gamma\ln b\;\partial_\gamma(\delta a/b^2)\) is not zero for suitable \(b\) and \(\Phi\) (exact symbolic arithmetic with a general second-order jet of \(F\) and general \(b\), \(\Phi\), \(v\); nonvanishing checked at a sample point). The data \(\mathsf A\), \(\mathsf Y\), \(\mathsf Z\) and the pointwise data of the two preceding paragraphs are invariant under the rotations about \(\Sigma\), and the rotation average of a closed direction with \(\delta\rho=0\) and compact support on \(\Sigma\) is again such a direction, with the same data. Along these directions the first of the two hypotheses of the preceding paragraph is therefore derived for the bosonic sectors, at every order in the cutoff, and with the second, which is unchanged, every value of the first-order logarithmic functionals of the preceding paragraph at \(n_D=0\), and of their bosonic part for \(n_D>0\), is the first-order logarithmic response along a rotation-invariant direction of the replicas built on the doubled data of \(\rho_D\). This extends the reduction of the paragraph on Dirichlet-to-Neumann data from the constant block \(\bar\Theta\) to radial block backgrounds.

\emph{Directions with \(c_{--}\neq0\).} Here the replica data of \(\rho_D\) differ from those of the background by \(\ell_n[\epsilon\,c_{--}]\), which is not zero on the lattice cover below. This difference is odd under the inversion \(I=-1\) of the chart and the matrix index: \(I\) is \(R_\pi\) composed with the rotation by \(\pi\) of the \((x^3,x^4)\) plane, both act on the cover and map the radial block class to itself, \(I\) commutes with \(P\) and \(R_\pi\), and \(\epsilon\circ I=-\epsilon\). Assume that the part of \(\ell_n[\epsilon\,c_{--}]-n\,\ell_1[\epsilon\,c_{--}]\) that does not stay bounded as the proper-time limit \(s\to0\) is a sum of terms \(s^{(d-2)/2}\) for \(d<2\) and a term in \(\ln s\) for \(d=2\), each times an integral over \(\Sigma\) of monomials of total dimension \(d\) in the jets at \(\Sigma\) of \(c\) and of the background, a derivative and a connection counting one and an endomorphism two; this is a locality assumption analogous to the second hypothesis of the preceding paragraph, here for coefficients that jump across the slice. In the bosonic sectors the fibre is a tensor representation of the matrix index, so \(I\) multiplies a jet of dimension \(\delta\) by \((-1)^\delta\) and a monomial of dimension \(d\) by \((-1)^d\), and only odd \(d\) survive. The combination \(\ell_n[\epsilon\,c_{--}]-n\,\ell_1[\epsilon\,c_{--}]\) therefore has no term of order \(\LUV^2\) and no logarithmic term: under this assumption, and without the first hypothesis, the first-order R\'enyi data of \(\rho_D\) at these two orders, including the logarithmic functionals of the preceding paragraph, are those of the integral over the background along every direction of the class. Terms of odd dimension, among them one of order \(\LUV\), are allowed by this argument and not computed, and the finite term is not constrained; the \((-,-)\) part of the coefficients has nonzero data of dimension one in the class (exact arithmetic for a direction odd under \(R_\pi\) with \(\delta\rho=0\)). For Dirac fields the coefficients take values in the Clifford algebra, whose elements of odd rank break this parity count, and the invariance of their replicas under \(P\) with the recorded gluings is not examined; for \(n_D>0\), and hence at \((N_s,n_D)=(6,2)\), the Dirac part of the functionals keeps the first hypothesis.

On a lattice cover with a fibre of one or two components, \(P\) acting on it as \(\operatorname{diag}(1,-1)\) and \(R_\pi\) as \(-1\), and a background invariant under both, the displayed identities and the mean over the two states hold to rounding for \(n=2,3\) and random directions, the difference is nonzero for directions with a \((-,-)\) part, and the first identity fails when the background breaks \(R_\pi\) or \(P\).

These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\), the bosonic sectors of the three recorded replicas, whose bosonic gluing is without rotation and whose uniform \(E_\delta\) and \(\Omega_\delta\) are invariant under \(P\) and the rotations about \(\Sigma\), and the reflection \(P\) of the chart and the matrix index. They do not treat the reflection of the chart alone, second order in \(t\), non-radial backgrounds, edge modes, Moyal corrections or the measure of the matrix integral, and do not give the modular flow of \(\rho_D\). The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All scripts are in `proposals/216-b-connection-rdm-pbreaking/`. Run each from the repository root, under a 10-min cap.

| Script | sha1[:12] | What it checks | Re-run | Expected |
|---|---|---|---|---|
| `edit216_r2.py` | 2b25d868a1d8 | r1 -> r2 byte edits: exactly-once replacements (M1+m2, D1, D2, M2+m3, m1), per-command backslash counts derived edit by edit, 0 control bytes, with positive controls | `python proposals/216-b-connection-rdm-pbreaking/edit216_r2.py` | `backslashes 417 -> 440; changed command counts: LUV 3->2, ell 11->14, epsilon 11->14, ln 2->3, to 0->1`; SRC sha1 e59910bd... |
| `make216_r2.py` | d2242a08eb33 | PRE pin, kit guards and controls, escape survival (rho, bar, epsilon, to), 26 content pins, 10 replaced-wording guards (each fires on the r1 payload), overclaim and status-token guards, splice, POST by slicing | `python proposals/216-b-connection-rdm-pbreaking/make216_r2.py` | the lines below |
| `test_pins_r2.py` | 520cfcdc9293 | pins and insert-only | `python proposals/216-b-connection-rdm-pbreaking/test_pins_r2.py` | `ALL PINS VERIFIED`, closer 13 -> 14 |
| `cert216_r2.py` | e3ed36b78098 | out-of-repo compile certificate. The 11 new probes are asserted absent from the live chapters and must appear exactly once in the PDF. Negative probes include the replaced r1 wording. | `python proposals/216-b-connection-rdm-pbreaking/cert216_r2.py` | `CERT216-R2 PASS` |
| `sym216.py` | 2d05dc240fae | unchanged from r1 (B, W, M, controls) | as r1 (10-min cap, about 320 s) | `SYM216 PASS 27/27` |
| `lattice216.py` | f2831f3169f7 | unchanged from r1. L6 is a linearity consequence of the lemma, not a test of the selection rule (m4). | as r1, seeds 216 / 90731 / any | `PASS 40/40` |

Supporting files: `edit216_r2-output.txt`, `make216_r2-output.txt`, `test_pins_r2-output.txt`, `cert216_r2-output.txt`, `splice-r2.txt`, `appH-spliced-r2.tex`, `pins_r2.txt`, `payload_r1_r2.diff` and `JOURNAL.md`. `proposal-r2.md` is assembled by `build_proposal216_r2.py`, which asserts that the latex block equals `payload_src_r2.tex` byte for byte. The r1 files are untouched.

**make216_r2.py, kit lines:**
```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
PRE    sha1 6568bdcf5f51afcecc49497d348196b3a91af7e6  1309428 B
PAYLOAD source 8463 B (sha1 e59910bd7009e5ced350ccd4823b8d937bd5eb62) -> CRLF INS 8486 B (sha1 2a294cc32417c9267b7f7350191302405494ed9a), CRLF=22
GUARD  escape survival identical; CTRL fires on rho -> CR, bar -> 0x08, epsilon -> 0x1b, to -> TAB
GUARD  content pins present exactly once (26): heading, pairing, identity, mean, all-orders, P-breaking, witness, Y-density, H1-derived-bosonic, H2-kept, M2-nD, m3-replicas, m1-DtN, inversion, L-normalised, L-log, locality-m2, parity, no-log, Renyi, odd-terms, Dirac, lattice-controls, scope, no-stationarity, closer
GUARD  replaced r1 wording absent (10); CTRL: each guard fires on the r1 payload
GUARD  no label, cite, Status:, Priority:, Completion:, CRITICAL PATH, DERIVED, CLOSED; PROGRAMME CONDITIONAL only in the closer
GUARD  kit payload guards: all pass (598 labels checked)
CTRL   label guard fires on an undefined reference
payload guards: CLEAN
CTRL-FIRED bom
CTRL-FIRED bare-lf
CTRL-FIRED bare-cr
CTRL-FIRED control-byte
CTRL-FIRED double-blank
CTRL-FIRED trailing-ws
CTRL-FIRED label:no-such-label-kit
CTRL-FIRED display-balance
CTRL-FIRED inline-balance
CTRL-FIRED brace-balance
CTRL-FIRED long-inline
CTRL-FIRED non-ascii
CTRL-FIRED start
CTRL-FIRED closer
CTRL-FIRED closer-count
CTRL-FIRED closure-claim
CTRL-FIRED process-language
CTRL-FIRED new-label
CTRL-FIRED escape-tail
CTRL-FIRED inline-split
CTRL-FIRED double-backslash-cmd
CTRL-FIRED orphan-name
CTRL-FIRED token-count:\rho
CTRL   anchor-uniqueness control fires
CTRL   blank-line-join control fires
POST   sha1 a3865d5627f1a11570622a5d6f652ca6f6ad0bd4  1317914 B  (PRE + 8486 B); insert-only by slicing; B closer 13 -> 14
CTRL   idempotence control fires on a second splice
PRE   sha1 6568bdcf5f51afcecc49497d348196b3a91af7e6  1309428 B
POST  sha1 a3865d5627f1a11570622a5d6f652ca6f6ad0bd4  1317914 B
anchor PRE line 2906, POST line 2928
payload POST lines 2906-2927
```

**cert216_r2.py, CERT lines:**
```
GUARD  11 new probes absent from live chapters; NEG probes live counts [0, 0, 0, 0, 0, 0, 0, 0, 0]
overfull boxes (pt, source lines): []
overfull boxes in the payload lines 2906-2927 of POST appH: []
a3865d5627f1a11570622a5d6f652ca6f6ad0bd4 chapters/appH-microscopic-proofs.tex (1317914 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 567 pages, 4047202 bytes
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
negative probes: {'of the same kind as the second hypothesis': 0, 'itself along a rotation-invariant direction': 0, 'to radial block backgrounds and to every order': 0, 'The difference therefore has no term': 0, 'Problem B is closed': 0, 'stationarity is derived': 0, 'supplies the required term': 0, 'selects the replica': 0, 'is the reduced density matrix of the connection sector': 0} | controls fired: True | pdf text bytes: 1407470
closer count (PDF): 14 | source count: 14
kit ok -> True | scratch removed: True
CERT216-R2 PASS
```

## Decisions Taken

- **Review snippets used verbatim (M1, M2, m1).** Each was re-derived and contains no mathematical error (see "Changes from r1").
- **D1/D2 downstream edits.** The orchestrator required consistency of downstream sentences with the corrected L, and with L stated for the normalised combination the r1 subject "The difference" and the object "first-order data" were stronger than the assumption supports.
  - Chosen: the smallest wording that names the normalised combination and the Renyi data.
  - Rejected: keeping r1 wording, which would leave an inconsistency.
  - Rejected: rewriting the selection-rule sentence, which is more than needed.
- **sym216/lattice216 not re-run.** No claim they check changed. The m4 fix is to the description in this proposal only.
- **The earlier r1 decisions stand:** P pairing with the fibre identified; Dirac excluded; no edge prescription; no H1/H2 labels in the manuscript.

## Milestone assessment

Routine. This is a derivation-grade removal of a hypothesis from a conditional sub-lemma of Problem B (item 215), in the bosonic sectors. It is not a critical-path step derived from the matrix theory. Not a breakthrough.

## Status-label recommendation

- Critical-path list (ch17; appH ledger): A, B, C, D1, E, F, G-derived, N.
- Affected labels: none.
- Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

**To close B's original target:**
- derive delta S_D = 0 for fixed-volume tensor-block variations from the microscopic action;
- give the map g^(0) -> g;
- do not rely on Assumption dictionary (Problem A first).

**Within this sub-chain:**
1. Dirac sectors: OS reflection and a Clifford-graded count, needed for (6,2).
2. A proof of L for ell_n - n ell_1.
3. The d = 1 (Lambda_UV) datum and the finite part along (-,-) directions.
4. The second hypothesis; second order in t; non-radial backgrounds; the chart-only pairing; edge modes; the modular flow of rho_D.

## Special instructions for the gatekeeper

**Must not be asserted:**
- that the background integral is the reduced density matrix;
- anything about the modular flow;
- any statement free of the first hypothesis for Dirac sectors, or for the Dirac part at (6,2);
- anything at order Lambda_UV or at finite order along (-,-) directions;
- stationarity or Assumption EE.

**Please re-check:**
1. The verbatim insertion of the three review snippets (diff `payload_r1_r2.diff`).
2. D1/D2 as the minimal consistency edits.
3. That I-oddness holds for ell_1, as well as ell_n, on the n = 1 cover.
4. The replaced-wording guards and their r1 positive control in `make216_r2.py`.
5. POST recomputation: PRE[:i] + CRLF(SRC) + CRLF + PRE[i:].
