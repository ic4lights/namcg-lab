SME-CONSULT: answered 2/2 | verified 5 | unverified 3

I read the IKKT and Sakai papers myself. I downloaded both PDFs from arXiv and extracted the text locally. The Chepelev–Tseytlin check covers only the arXiv abstract.

## Q1: the right citation for "one-loop effective action vanishes for c-number commutators"

**Answer: yes.** IKKT1997 states this directly. Confidence is high for the central case and the vanishing of the F², F³ terms. It is medium for the phrase "first nonzero term at fourth order in the fluctuation", which is a derived consequence and not IKKT's wording.

**What I verified in hep-th/9612115 (full text, read locally):**
- **§3.2, eq. (3.14)** gives the one-loop effective action around a general background A_μ = p_μ. It is Re W = ½ Tr log(P²δ_μν − 2iF_μν) − ¼ Tr log((P² + (i/2)F_μν γ^μν)(1 + γ_11)/2) − Tr log P². The three terms are the bosons, the fermions and the ghosts. Here P_μ X = [p_μ, X] and F_μ X = [f_μ, X] with f_μν = i[p_μ, p_ν]. The Majorana-Weyl condition is built in, and the fermion term carries the factor (1+γ_11)/2.
- **Text below (3.16):** "The cases in which f_μν = c-number c_μν have a special meaning. These correspond to BPS-saturated backgrounds." Then, "Since F_μν = 0 in these cases, we have Re W = (½·10 − ¼·16 − 1) Tr log(P²) = 0 (3.17), and Im W = 0 (3.18) … the one-loop quantum corrections vanish due to the supersymmetry."
- **The count in (3.17)** is the content balance 10/2 − 16/4 − 1 = 0. It holds for the vector (10), the Majorana-Weyl spinor (16) and the ghosts. This is exactly the NAMCG "(D, s) = (10, 16)" cancellation.
- **Appendix (A.7)–(A.18)** is the derivation. It is a background-field expansion to second order in the quantum fluctuation, with the gauge-fixing and ghost terms and the anomaly term δ. The appendix shows δ = 0 for F = 0, because the P_μ can be simultaneously diagonalised. IKKT does not pursue the Im W / Pfaffian phase for a non-commuting background.
- **(3.51)** states: "Due to the supersymmetry, contributions of bosons and fermions cancel each other to the third order in F_μν." The first surviving term is a quartic trace of F, W = −Tr(1/P² F_μν 1/P² F_νρ 1/P² F_ρσ 1/P² F_σμ) + …, with O(F⁵) corrections. This is the F⁴ term, and it is the origin of the 1/r⁸ D-string/D-brane interaction in (3.52).

**Caveats for the paragraph:**
1. IKKT expands in the background field strength F, with F = [p, p] as an operator. It does not expand in a fluctuation about a central background.
   - The NAMCG statement "Γ[X̄+A] − Γ[X̄] = O(A⁴)" follows from IKKT by a short step. F[X̄+A] = [X̄, A] + [A, A] is O(A), because the central part acts as zero in the adjoint. So (3.51) gives O(A⁴).
   - That is a consequence of IKKT, not their statement. I would phrase it as "follows from (3.17) and (3.51) of IKKT".
2. IKKT's case is formal and operator-level. It also assumes Majorana-Weyl spinors. The NAMCG complex chiral-16 variant with C = 0 is therefore a modification. Your corrected snippet already says "without its Majorana condition", which is consistent.
3. Attribution F10 is sound: the vanishing is IKKT's own result, §3.2 (3.17)–(3.18).

**Other candidates:**
- **Chepelev–Tseytlin, hep-th/9709087** (Nucl. Phys. B515:73, 1998). I verified the abstract only. It matches the leading long-distance forces to F⁴ terms in the one-loop SYM effective action. It is supporting context for "F⁴ is the leading term" and not a primary source for central-background vanishing. I did not read the full text.
- **Blaschke–Steinacker and Steinacker's review or book.** Not verified. I did not fetch them, so I cannot say whether they state the central-commutator vanishing. I recommend IKKT1997 §3.2 as the primary citation, optionally with Chepelev–Tseytlin for F⁴.

## Q2: is the converse (cancellation only at D = 10 with 16 components) standard?

**Answer: only partly.** Confidence is high on what Sakai says. It is medium to low that the exact converse is a standard statement.

**What I verified in arXiv:1709.02588 (bib key `Sakai2017`, which matches the bib entry; I read abstract plus §4 eq. (89)–(90) in the full text):**
- Eq. (89) is a one-loop induced mass term. Its coefficient has the factor (d−2) − 2^{[d/2]−κ}, where κ = 1 for a Majorana fermion and κ = 2 for a Majorana-Weyl fermion (eq. (90)).
- Sakai's own conclusion: "all of the fields, including the vielbein, remain massless in the IIB matrix model (d = 10)".
- At d = 10 with κ = 2 the coefficient is 8 − 2³ = 0.

**Caveats:**
1. **The coefficient is a different quantity from the order-F² term.** It is a mass term in Sakai's operator interpretation, from a semiclassical/principal-bundle expansion. It is not the order-F² term of the fluctuation operator that proposal 311 calls c₀ or c₂. The two cancellations are of the same type, because both count bosonic against fermionic modes, but Sakai is not a citation for the NAMCG coefficient.
2. **Sakai's coefficient does not single out d = 10.** (d−2) = 2^{[d/2]−κ} also holds for (d, κ) = (3, 1), (4, 1), (6, 1) and (10, 2).
   - This is the familiar list of dimensions 3, 4, 6, 10 where minimal SYM exists.
   - It corresponds to c₀ = D − 2 − s/2 = 0, that is s = 2(D−2): (4, 4), (6, 8), (10, 16). Check: with κ = 1, s/2 = 2^{[d/2]−1}.
   - It does not give D = 10 alone. The uniqueness comes from the second condition, c₂ = (s−16)/8 = 0, so s = 16. Combined with c₀ = 0 that forces D = 10.
   - So the converse in the form "only D = 10 with 16 components" rests on proposal 311's own c₂ computation. It does not come from Sakai.
3. **Other standard references for the classification are unverified.** The dimension-and-spinor-count classification of SYM (3, 4, 6, 10) is usually credited to Brink–Schwarz–Scherk 1977 and Gliozzi–Scherk–Olive. I did not fetch them, so I cannot attach them to a paragraph.

**Suggested handling, as advice only:** cite IKKT §3.2 (3.17) and (3.51) for the forward statement. For the converse, either cite Sakai only for the c₀-type balance and state that c₂ is a separate condition derived in the proposal, or state the converse as proved within the class and not cited.

## Sources
- Verified, full text, extracted locally: Ishibashi–Kawai–Kitazawa–Tsuchiya, hep-th/9612115, §3.2 (3.14)–(3.18), (3.51), Appendix (A.7)–(A.18).
- Verified, abstract plus §4 eq. (89)–(90) in the extracted full text: Sakai, arXiv:1709.02588 (Nucl. Phys. B925 (2017) 195, per bib).
- Verified, abstract only: Chepelev–Tseytlin, hep-th/9709087.
- Not independently verified: Blaschke–Steinacker, Steinacker's review and book, Brink–Schwarz–Scherk and Gliozzi–Scherk–Olive.

Working files are in `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\p1\`, as `ikkt.txt` and `sakai.txt`.
