VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/0

## Verdict
The SME answer confirms my independent computation and changes none of my findings. The sign result (s = −1 under the printed conventions) stands. The payload still needs the three minor precision fixes m1–m3, so it is not yet a bare ACCEPT. Only the framing of A-303-1 changes.

## Source reading
Digest plus targeted reads, as in the provisional review. I also read `proposals/303-a-t1-0-sign-s/sme-consult-r1.md` in full. No full scan was required; ordinal 216 is not a 3(a) ordinal and the payload is not structural.

## Claim under review
Unchanged from the provisional review. Problem A, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
Everything in the provisional review still holds:
- **Scripts:** `verify_303.py` passes at default, at the pack's off-default values and at my own small-|Pf| off-default case. My finite-difference check (`own1.py`) agrees.
- **Payload mechanics:** the kit selftest passes, the generator's guards fire on their controls, and my independent splice reproduces INS `01ff6832…`/4374 and POST `d895229f…`/1727920. My cert gives CERT PASS with 0 Overfull boxes.

How I weigh the SME answer:
- **Q1.** The literature conventions are verified: Kim–Nishimura–Tsuchiya, the 2210.17537 review and 2604.19836 all write S_b = −(1/4g²)Tr[A,A][A^,A^] with weight e^{iS}, which is the appH L7800 quartic. Steinacker's Eq. 38 uses the opposite sign with the same e^{iS}. That makes the L7800 remark accurate.
- **Q1, the reduction claim.** The SME derived S_KNT = −S_std by direct computation: KNT gives −(1/2g²)‖[A₀,A_i]‖² + (1/4g²)‖[A_i,A_j]‖². This matches my `own1.py` identity (printed quartic = +(1/4g²)Tr F² with F = −i[X,X]). So two independent computations agree, but neither is a literature citation.
- **Q2.** No literature statement of the orientation difference was found. Manuscript text must treat it as a computation, not a cited result.
- **arXiv:2303.08012.** Only the abstract was read, and it says nothing on the sign. It must not be cited for the sign. The payload does not cite it, so nothing changes.

## Findings
- **m1, m2, m3:** unchanged and still required (Severity minor). The SME answer bears on none of them. The corrected snippets are unchanged and repeated verbatim below.
- **n1** (note, not blocking): settled by computation. The printed sign of eq:Smatrix together with e^{iS} is the KNT/Nishimura convention. Under e^{iS} it equals minus the dimensional reduction of positive-energy Lorentzian Yang–Mills; the Steinacker sign equals plus that reduction. So the "IKKT / reduced-Yang–Mills" phrase at ch03 L158 fits the IKKT literature form but not the positive-energy reduced-YM orientation. This is a fact about existing prose, outside the payload. Any later text that states it must present it as a direct computation with no literature attribution, per SME Q2.

## Scope of what is established
- **Established:** the same scope as the provisional review. The exact identities and the uniform positive coefficient are DERIVED within the stated class. s = −1 is conditional on pairing the definition-(A) weight with e^{iS_L}.
- **What s = −1 means, now sharpened:** the book takes the KNT orientation for the matrix integral, which Section E's definitions (A)–(C) import from the Nishimura-school literature. It takes the standard positive-energy orientation for eq:Smicro and Appendix A. The two are complex conjugates. That is the whole content of s = −1. It is uniform across sectors and cannot be absorbed by a signature convention.
- **R1c:** as forwarded, it fails at tree level under the printed pairing. No R1c exploratory package is triggered by the author's 302 run order.
- **Still open:** Problem A and ass:dictionary, including its sign clause. No label change.

**A-303-1, refined framing (RESEARCHER-DECISION, not AUTHOR-DECISION).** The question is whether to queue a STRUCTURAL fundamentality package that states the weight orientation of eq:Smatrix in ch03.
- **Option (A):** align eq:Smatrix with the Steinacker sign, which is the positive-energy reduced-YM orientation, keeping e^{iS}.
  - This is a convention alignment that the standard Yang–Mills reduction supports. It is not a "renaming", and it violates no hermiticity.
  - It does not derive the sign clause. It makes the clause hold by convention for the K-cone escape at tree level.
  - Cost: Section E's definitions (A)–(C) and their results (the contours R_u, ⟨Tr A_μA_ν⟩ ∝ e^{iπ/4}η, the Wick-rotation equivalence claims of Anagnostopoulos et al.) and the L10216 lift must be restated as their conjugates. Their literature attributions must then be read as "in the conjugate convention".
  - This is the most promising avenue for the full-GR route. It is author-pre-approved as a structural class if it is reviewed with a full scan.
- **Option (B):** keep R0 with the printed conventions, and record the orientation mismatch only through this payload.

No matrix-internal principle can choose between (A) and (B) within the conjugation-symmetric bosonic-plus-Pfaffian sector. The choice is a convention fixed relative to the emergent e^{iS_L}.

Ranked avenues: (H1) orientation alignment (Option A) first; then (H8) the S_matter kinetic term of (Φ); then (H6) loop terms; the bottom-ranked items are unchanged.

## Recommended disposition
Revise: apply the snippets below, regenerate the payload, re-pin INS/POST and the token counts (`\bar` goes up by 1), and re-run the cert. I expect to ACCEPT on round 2 with no new mathematics. Integrator instructions and the draft ledger wording are as in the provisional review. Add to the ledger line: "SME: KNT sign + e^{iS} = −S_std by direct computation (no literature statement)."

## Corrected snippet (unchanged; no extra assumptions)

Replace:
```
with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}.
```
with:
```
with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}, and with the transverse coordinates of Definition~\ref{def:matrix-coords-ext} vanishing in the background.
```

Replace:
```
since the commutator of two Hermitian operators is anti-Hermitian; this identity holds on every Hermitian background.
```
with:
```
since the commutator of two Hermitian operators is anti-Hermitian; this identity holds for all Hermitian \(\bar X^\mu\), not only for constant \(\bar\Theta\).
```

Replace:
```
In a coordinate frame, the Hamiltonian density of a Lagrangian density \(s\,K'^{ab}\partial_af\,\partial_bf\), with \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(sK'^{00}>0\) and the spatial block \(sK'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(s=+1\), the energy is bounded below in no frame, while for \(s=-1\) it is bounded below in frames adapted to the cone of \(K\).
```
with:
```
In a coordinate frame, the Hamiltonian density of a Lagrangian density \(\sigma\,K'^{ab}\partial_af\,\partial_bf\), with \(\sigma=\pm1\) and \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(\sigma K'^{00}>0\) and the spatial block \(\sigma K'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(\sigma=+1\), the energy is bounded below in no frame, while for \(\sigma=-1\) it is bounded below in frames adapted to the cone of \(K\).
```

Replace:
```
and the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt} by which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-1\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\).
```
with:
```
and the weight \(e^{\mathrm iS_L}=e^{-S_E}\) of the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt}, under which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-(8\pi^2g_{\mathrm{YM}}^2)^{-1}\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\), a negative multiple.
```

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\303-a-t1-0-sign-s\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\303-a-t1-0-sign-s\sme-consult-r1.md
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303\own1.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303\out_smallpf.txt
