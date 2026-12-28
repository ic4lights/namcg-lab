SME-CONSULT: answered 1/2 | verified 5 | unverified 2

**Q1. Which sign goes with e^{iS}? (answered, confidence high on the conventions, medium-high on the YM-reduction claim)**

- **KNT sign.**
  - Kim–Nishimura–Tsuchiya, arXiv:1108.1540, read via the ar5iv full-text rendering. It writes S_b = −(1/4g²) tr([A_μ,A_ν][A^μ,A^ν]) with η = diag(−1,1,…,1).
  - It says the Euclidean weight e^{−S} is "replaced by e^{iS}", so Z = ∫dA dΨ e^{iS}. The Euclidean model is reached by A_0 = iA_10.
  - The two papers below were read through arXiv HTML rendering, not the PDF. Both are pre-merge-scale text extractions, and the fetch tool summarised them.
  - Review arXiv:2210.17537 (Nishimura et al.) gives the same S_b and Z_L = ∫dA e^{iS_b}Pf M.
  - Anagnostopoulos–Azuma–Hirasawa–Nishimura–Papadoudis–Tsuchiya, arXiv:2604.19836, Eq. 2.2 and 2.5, gives S_b = −(1/4g²)Tr[A_μ,A_ν][A^μ,A^ν] with weight e^{iS_b}.
  - This matches the appH L7800 quartic.
- **Steinacker sign.**
  - arXiv:2609.08955 (Invitation), read in HTML up to about the first half, so the section 7.2 text on induced EH was not read. Eq. 38 reads S_IKKT = Tr(+¼[T_a,T_b][T^a,T^b] + …), with weight e^{iS_ε}.
  - It notes that its Euclidean YM model carries −1/(4g²). It states the signature convention (−++++−) for the emergent geometry.
  - So the Steinacker sign is opposite to KNT's, with the same e^{iS}. The appH L7800 remark is accurate as a statement about these sources.
- **Does Steinacker's sign reduce from positive-energy YM in (−,+,+,+)?**
  - The sources do not say this explicitly. I checked it only by direct computation.
  - Take the KNT S_b with Hermitian A and η^{00} = −1. It splits into +(1/2g²) tr[A_0,A_i]² − (1/4g²) tr[A_i,A_j]².
  - Each commutator is anti-Hermitian, so tr[ , ]² = −‖[ , ]‖². That gives S_b = −(1/2g²)‖[A_0,A_i]‖² + (1/4g²)‖[A_i,A_j]‖².
  - Standard Lorentzian YM has L = +kinetic − potential. KNT therefore has kinetic energy negative and potential positive, i.e. S_KNT = −S_std.
  - The Steinacker sign has S = +S_std. It matches e^{iS_std}, the positive-energy convention in (−,+,+,+).
  - This agrees with the appH L7800 statement that the two integrals are complex conjugates for real O and Hermitian matrices.

**Q2. Is the time-orientation difference stated in the literature? (not located, confidence low that no such statement exists)**

- I found no passage in any source I read that says KNT-sign e^{iS} fluctuations have negative-energy kinetic terms relative to standard e^{iS} QFT. I found none that says the two conventions differ by time orientation or complex conjugation. What I did read:
  - KNT 1108.1540: the convention is stated, with no comparison to standard QFT.
  - Steinacker 2609.08955: Eq. 38 appears to use the opposite sign, and the text says the Lorentzian model is not related to the Euclidean one by Wick rotation. It uses an infinitesimal rotation T⁰→e^{iε}T⁰, T^i→e^{−iε}T^i for the iε prescription.
  - 2604.19836: A_0 is gauge-ordered and time is defined with absolute values, so time orientation is set by construction. A fixed time orientation does not remove the sign, because the sign depends on the weight, not on the time direction.
- Two web searches also found nothing. They covered "opposite sign", "time orientation" and "complex conjugate" together with IKKT.
- The equivalence S_KNT = −S_std, so e^{iS_KNT} = conj(e^{iS_std}) for real observables, follows from the algebra above. It is presumably known in the community, but I cannot cite it. The manuscript should treat it as a direct computation, not as a literature result.
- I did not read the following, so they remain unverified:
  - Anagnostopoulos et al., 2604.19836, beyond the first ~100k characters, and the Steinacker Invitation second half.
  - The mass-term sign remarks in the KEK slides (Tripathi), which appeared only in a search snippet.

**arXiv:2303.08012 (Steinacker, "One-loop effective action and emergent gravity on quantum spaces in the IKKT matrix model").**

- Verified: title, author and abstract only, from the arXiv abstract page. The abstract says the 3+1-dimensional Einstein–Hilbert action arises at one loop, with an effective Newton constant set by the Kaluza–Klein scale.
- The abstract does not address the sign of the induced kinetic or EH term. It does not say whether the sign is positive.
- I did not read the full text, so whether the body fixes the sign is unverified. I would not cite it as support for the sign claim without reading it. Note also that its title and abstract concern Euclidean-type spaces, so it is not obviously tied to the e^{iS} weight at all.

**Sources.** All checked through the fetch tool.
- arXiv:1108.1540 (ar5iv full text; quoted S_b, e^{iS} and η).
- arXiv:2210.17537 (ar5iv full text; same).
- arXiv:2604.19836 (HTML, about 100k of 121k characters).
- arXiv:2609.08955 (HTML, about 100k of 200k characters).
- arXiv:2303.08012 (abstract page only).
- Not independently verified: arXiv:1208.0711 (KNT, late times; abstract only, no sign information), the Tripathi KEK slides, and the Steinacker Invitation §7.2.
