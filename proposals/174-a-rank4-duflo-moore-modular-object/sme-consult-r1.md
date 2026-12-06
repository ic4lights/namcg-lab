SME-CONSULT: partly answered

DM's own paper was not read. The sciencedirect fetch returned 403, so every statement about DM's convention below comes from secondary arXiv sources that I read in full text. I could not read DM's pages directly.

## Q1. Which operator is "the Duflo–Moore operator"?

**Both conventions are in the literature, and the name is used for both operators.**

- **DM's own object.** Aniello (arXiv:quant-ph/0302200v3, §1, after Thm 1, read in full text) writes:
  - "Duflo and Moore call the square of D_U^{-1} the formal degree of the representation U."
  - His D_U is the operator in ⟨ψ₁,ψ₂⟩⟨D_Uφ₂,D_Uφ₁⟩, which is your 𝒞.
  - So DM's formal degree is K = 𝒞^{-2}. This is your first option, with the form ‖K^{-1/2}ξ‖²‖η‖².
  - arXiv:0902.3101 (line 247 of my text extraction) repeats the same sentence.
- **Führ–Mayer** (below, Thm 2.1) state DM's Plancherel theorem for non-unimodular groups with K as DM's operator.
  - The Plancherel transform is f ↦ (π(f)K^{1/2}), Hilbert–Schmidt.
  - K obeys π(x)Kπ(x)* = Δ(x)^{-1}K.
  - They cite DM Thm 5, Cor. 1 to Thm 5, and Lemma 1.
  - They note that Führ's earlier paper "uses the operators C = K^{-1/2}".
  - They call K itself "Duflo–Moore operators". So the wavelet-literature 𝒞 and Führ–Mayer's K both carry the name.
- **Wavelet literature** uses 𝒞 = K^{-1/2}.
  - Aniello calls D_U the "Duflo–Moore operator", with semi-invariance weight Δ^{1/2} (his Prop. 1).
  - Milad–Taylor Thm 3.2 (arXiv:2203.00584) has π(x)Cπ(x)* = Δ^{1/2}C and ⟨V_{η₁}ξ₁,V_{η₂}ξ₂⟩ = ⟨ξ₁,ξ₂⟩⟨Cη₂,Cη₁⟩. They say it is "formulated from Theorem 3 of" DM. The operator is unique up to a constant r>0.
  - Gazeau–Koide–Murenzi (§3.2, eq. 3.17) call C_DM the Duflo–Moore operator and use the same relation.
  - I did not open Grossmann–Morlet–Paul or Ali–Antoine–Gazeau. Gazeau et al. cite Ali–Antoine–Gazeau for this operator, so the book is a secondary pointer only.
- **Normalization.** Aniello notes that rescaling the Haar measure by λ rescales D by λ^{1/2}. Milad–Taylor give uniqueness only up to r>0. So "the normalization fixed by this orthogonality relation and this Haar measure" is accurate and is needed.

**Answer.** DM's formal degree is K = 𝒞^{-2}, with weight Δ^{-1}. Calling 𝒞 "the Duflo–Moore operator" is standard in the wavelet literature but is not DM's own object. Führ–Mayer use the same name for K, so the bare phrase is ambiguous.

**Bibliographic data**
- Aniello, "Square integrable projective representations and square integrable representations modulo a relatively central subgroup (I): basic results", arXiv:quant-ph/0302200v3. The journal reference was not verified. The header lists only Aniello as author.
- Raja Milad and Keith F. Taylor, "A Two Plus One Dimensional Continuous Wavelet Transform", arXiv:2203.00584 [math.FA], v1, 2022. The journal was not found.
- Hartmut Führ and Matthias Mayer, "Continuous wavelet transforms from semidirect products: Cyclic representations and Plancherel measure", arXiv:math-ph/0102002v1. The journal reference was not verified.
- Gazeau, Koide, Murenzi, "2-D Covariant Affine Integral Quantization(s)", arXiv:1911.00578v2 [math-ph]. The journal was not verified.

All four were read in text extracted from the arXiv PDFs.

## Q2. The 2D similitude group

**Partly confirmed.** Gazeau–Koide–Murenzi (arXiv:1911.00578, eqs. 3.17–3.19) treat the 2-D similitude group SIM(2) = ℝ₊*⋊SO(2) ⋉ ℝ² ≅ ℂ^×⋉ℂ. The group is not unimodular, and its unique irreducible representation acts on L²(ℝ²∖{0}, d²x) as e^{ip·x}ψ(·) with a q-rescaling.
- The orthogonality relation is eq. 3.17: ∫d²q d²p ⟨U(q,p)ψ₁|φ₁⟩⟨U(q,p)ψ₂|φ₂⟩* = ⟨C_DMψ₁|C_DMψ₂⟩⟨φ₂|φ₁⟩, with the left Haar measure d²q d²p (eq. 3.11).
- C_DM is a multiplication operator in the x-picture. As extracted, eq. 3.18 reads C_DM(x) = 2π/|x| (the extraction garbled the symbols).
- Eq. 3.19 gives ‖C_DM ψ‖² = (2π)² ∫ d²x |ψ(x)|²/|x|². This matches 𝒞 = 2π/|ζ| in form and constant. Here x plays the role of the payload's ζ, and the representation sits in the same Fourier-type picture.
- They cite Antoine–Murenzi–Vandergheynst–Ali, "Two-dimensional wavelets and their relatives", and Ali–Antoine–Gazeau for this. I did not open either.

**Caveats.**
- The extraction of the representation formula and of the Haar density is garbled. I did not match their coordinates (q,p) to the payload's (a,b) to confirm that d²q d²p equals d²b d²a/|a|⁴.
- The constant 2π is tied to the Haar normalization. I confirm the structure and the factor (2π)² for their measure, not an exact identity of normalizations.
- I did not find an independent second reference giving 2π/|k| for Murenzi's original (a>0, θ) wavelet convention. Murenzi's thesis is not independently verified.

The payload's own derivation (Plancherel in b, then u = aζ) stands independent of this, so the literature agrees at the level of structure and constant.

## Q3. Tr(𝒞^{-1}·𝒞^{-1}) as the transported Plancherel weight

**Standard source, not independently checked in the original.** Führ–Mayer Thm 2.1 (arXiv:math-ph/0102002) gives DM's non-unimodular Plancherel theorem, attributed to DM Thm 5.
- For type-I G, there are a measure μ_G on Ĝ and a field of positive operators K_π.
- f ↦ (π(f)K_π^{1/2}) is a unitary map L²(G) → ∫^⊕ B₂(H_π) dμ_G.
- K_π is unimodular iff scalar.
- Once K_π is fixed, μ_G is determined (Thm 2.1 (iv)).
- When the regular representation is a multiple of a single irreducible, Ĝ's relevant support is one point and the Plancherel weight is carried by π. Then ‖f‖² = c‖π(f)K^{1/2}‖²_HS for a constant c fixed by μ_G.
- This matches the payload's L18 relation ‖f‖_{L²(G_π)} = ‖π(f)𝒞^{-1}‖_HS, with K = 𝒞^{-2}, K^{1/2} = 𝒞^{-1} and unit weight. So the payload's φ_P = Tr(𝒞^{-1}·𝒞^{-1}) is the weight in DM's Plancherel formula.

Caveat: Thm 2.1 assumes a type-I regular representation. I did not verify that for G_π from a source, and the payload does not need it because the identity is proved directly. Führ–Mayer also do not state the normalization c of the single-point measure; the payload's direct proof fixes it.

DM Thm 5 itself and Führ's book LNM 1863 were not read.

## Recommended wording for L16 (description only)

The corrected snippet (L16) is acceptable as a minimal fix. It would be sharper if it:
1. said that 𝒞 is the inverse square root of DM's formal degree, so that h_P = 𝒞^{-2} is DM's own formal-degree operator (K in Führ–Mayer);
2. kept the "normalization fixed by this orthogonality relation and this Haar measure" clause;
3. cited a wavelet-literature statement of the relation, such as Milad–Taylor Thm 3.2 or Aniello Thm 1, alongside DM, because DM itself was not checked;
4. optionally cited Führ–Mayer Thm 2.1 at L18 as the Plancherel statement in DM's setting.

The L16 sentence should not say "the formal degree" for 𝒞. It also should not call 𝒞 "the" Duflo–Moore operator without the normalization phrase, since the literature uses the name for both 𝒞 and K.

## Not verified

- DM's own theorem statements and conventions (Thm 3, Thm 5, Lemma 1, Cor. 1), because the primary source was not read.
- Grossmann–Morlet–Paul, Ali–Antoine–Gazeau, Antoine–Murenzi–Vandergheynst–Ali and Murenzi's thesis, by direct reading.
- Journal references for Aniello, Führ–Mayer, Milad–Taylor and Gazeau–Koide–Murenzi (arXiv ids are the only verified identifiers).
- The coordinate and Haar match between Gazeau et al.'s SIM(2) and the payload's G_π.

Sources:
- [Aniello, quant-ph/0302200](https://arxiv.org/abs/quant-ph/0302200)
- [Führ–Mayer, math-ph/0102002](https://arxiv.org/abs/math-ph/0102002)
- [Milad–Taylor, 2203.00584](https://arxiv.org/abs/2203.00584)
- [Gazeau–Koide–Murenzi, 1911.00578](https://arxiv.org/abs/1911.00578)
- [Star products: a group-theoretical point of view, 0902.3101](https://arxiv.org/abs/0902.3101) (one-sentence use only)
