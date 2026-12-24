# Proposal 273-b-adler-zee-defect-split, round 4

## Result

Round 4 applies the gatekeeper's review-r3 finding N2 (minor) **verbatim**: in the Identification sentence, `with the stress taken from the induced action, a term of the form` becomes the two-line review snippet `with the stress taken from the induced action and with the sign that the field equation of the block` / `assigns to its sources, as in the normalisation paragraph, a term of the form`. The generator extracts the OLD/NEW pair from review-r3.md (sha1 `0434af0e5a3d38db5f13659da0aa55e63d8ddbdd`) and asserts byte equality, with drift controls. Nothing else in the payload changes (+113 B LF source, +114 B CRLF payload, one added line). No mathematics changes. INS/POST match the gatekeeper-computed values exactly: INS `0f3872046591f8a26b2dfd49eff6e2938d56ee04` / 8,115 B / 89 CRLF; appH POST `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B; bib POST `2773ecfe179dcf7de3884ed17a9f6cba53962bec` (unchanged).

**Convention now explicit (record).** The (b) pairing (entropy term of coefficient Delta together with a xi-term at c_T Lambda^2 S/16pi^2 = S/(8 pi G_T)) holds **under the field-equation stress sign**, the convention adopted in the normalisation paragraph (appH L4249), under which the requirement reads G_T = G_A. Under the eq:T-def sign, L4249 records the response -G^(1)/(8 pi G_T); the induced stress then enters as +c_T dA against the fixed compensator -c_A dA, and the paired entropy coefficient would be -(c_A + c_T), not Delta. The payload's "Lorentzian sign" scope sentence concerns the separate Euclidean-Lorentzian sign of L3679-3680 and is unchanged.

The rest of this Result is carried over from round 3.

Round 3 applied the gatekeeper's review-r2 finding N1 (minor) **verbatim**: in the Identification sentence, `area coefficient \(\Delta\), the gap of the normalisation paragraph,` becomes `area coefficient \(\Delta\), minus the gap of the normalisation paragraph,`. The generator extracts the OLD/NEW pair from review-r2.md and asserts byte equality, with drift controls. This removes the sign contradiction with the payload's own earlier sentence "\(-\Delta=4-n_D\) is the gap" (the gap is 1/G_A - 1/G_T = c_A - c_T = -Delta in units of Lambda_UV^2/2pi, positive at n_D = 0 where Delta = -4). Nothing else in the payload changes (+6 B, "minus "). No mathematics changes. INS/POST match the gatekeeper-computed values exactly: INS `d4e532f2cf8b2e4c7b79c34e1be4b84ce286f646` / 8,001 B; appH POST `b8034580b48f43afe5fdee035b73a266c43ad83a` / 1,537,942 B; bib POST `2773ecfe179dcf7de3884ed17a9f6cba53962bec` (unchanged).

The rest of this Result is carried over from round 2.

Round 2 applied the gatekeeper's review-r1 findings F1-F8 **verbatim** (byte equality with the review's "Corrected snippet" section, enforced mechanically by the generator) and the optional O1 re-wrap. No mathematics changes. The record is corrected in three places (§5 sentence, C6, C10/C11 scope note).

**Positive, exact (unchanged from r1; gatekeeper re-derived by an independent method).** For every closed nondegenerate omega (Poisson limit, eta = delta, four matrix coordinates), at every point and off shell:

- (I1) `Box_G ln rho - |V|_G^2 - Y = - d_nu J^nu`;
- (I2) `X = -4 R_G + 6 |V|_G^2 - 10 Box_G ln rho - 2 d_nu J^nu`.

Proved in exact arithmetic over Q(theta1): 80 second-jet directions, 40 first-jet directions and their 780 pair sums (corrected count wording, F7). The Moser paragraph's X-relation (on J = dJ = 0 jets) is the special case; its ϑ-relation stays numerical.

**Conditional consequences (unchanged in content, scope sharpened):**

- The order-Lambda^2 density equals `sqrt G (c_T R_G + b|V|^2) + 4 kappa_X rho^2 V.J` up to a divergence; c_T = N_tot/6 - 4 kappa_X is the unique R_G coefficient within presentations by R_G, |V|^2, divergences and multiples of V.J.
- `c_T = c_A + Delta`, `Delta = n_D - 4`; in the presentation above, `Delta = -4 kappa_X - n_D`, where `-n_D` is the excess of the antiperiodic Dirac gluing in c_A (F6).
- The item-266 defect splits as `c_A dA|_V = c_T dA|_V + (c_A - c_T) dA|_V`. The first term is the Wald variation of the induced density **in the presentation above** (F2). The second is `-Delta dA|_V`, which is the G_T/G_A gap.
- An entropy term of coefficient Delta cancels the defect iff c_T = 0 (N_s = 22 - 8 n_D). Otherwise it leaves c_T dA|_V, and **a further area term cancels this remainder only by making the total area coefficient zero** (F1; the r1 wording "which no term of this kind cancels" was false under its natural reading and is withdrawn).
- For n_D > 0, including (6,2), all of this **additionally assumes** that the item-257 bounded-region local expansion, recorded for the bosonic sectors, holds for the Dirac sectors with the antiperiodic gluing. That extension is not derived (F3).
- The compensator **can be written as** (a) an entropy term of coefficient Delta (minus the G_T/G_A gap; N1) plus, for c_T != 0 and **with the stress taken from the induced action and with the field-equation sign of the normalisation paragraph (N2; L4249)**, (b) a xi-term with c_T Lambda^2 S/16pi^2 (F5). Neither is supplied. Under the eq:T-def sign the paired entropy coefficient would be -(c_A + c_T).

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Unchanged from r1, and re-confirmed against the live tree:

- **Problem B.** appH L2203-2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L122-123**: "*CRITICAL PATH; OPEN.* The fixed-algebra first-law identity is established, but not the required stationarity." The two sources agree.
- **Critical-path set** (re-derived): A, B, C, D1, E, F, G-derived, N. H, I and J are optional.
- **Original target.** δS_D = 0 for fixed-volume variations of the non-conformal tensor block, from the microscopic action, with a specified map g^(0) -> g, no pre-existing metric, and no import of Jacobson's hypothesis.
- **Dependencies.** As in r1, plus the explicit dependency added by F3: the item-257 locality paragraph (appH L2806-2812, "the bosonic sectors with \(n_D=0\)", L2809) and its Dirac extension, which is **not derived** (ledger `## 266`: "c_A = 2 at (6,2), pending Dirac extension of item 257").
- **Package class.** PROGRAMME-CONDITIONAL. (I1) and (I2) are DERIVED. Closes nothing.

## Source reading

**Digest + targeted reads. Not a full scan.** (The literal ordinal-187 full scan is run separately by the gatekeeper after this math round.)

- **Pins re-hashed live (r4, unchanged from r2/r3):** appH `79a3a97e6f377cb7890072627b5efd96d2cb9369` / 1,529,941 B; bib `f41cd0c0461d0c7574b3d0dd38da216a6cd87629` / 44,866 B. Both match the dispatch and the review.
- **Read for r4:** review-r3.md in full (N2, adjudications, routed list); proposal-r3.md, payload_src_r3.tex, make_payload_r3.py and its output; a grep for the N2 phrase "assigns to its sources" in the live chapters (pre-splice occurrences: appH L4249, the normalisation paragraph, and ch07 L381).
- **Read for r3:** review-r2.md in full; proposal-r2.md, payload_src_r2.tex, make_payload_r2.py and its output. Nothing else changed (identical appH/bib pins).
- **Read for r2:**
  - review-r1.md in full;
  - proposal-r1.md, payload_src_r1.tex, make_payload_r1.py and its output;
  - appH L2809 and the other "bosonic sectors with \(n_D=0\)" scope lines (grep: L2809, L2900, L3113, L3289, L3393, L4459, L4525, L4578, L4604, L4607), confirming that the item-257 local expansion and its successors are scoped to n_D = 0;
  - ledger `## 266` (L224 and L9352/L9358: "pending Dirac extension of item 257").
- Everything else is as read in r1 (listed there); nothing in it changed in the live tree, since the appH pin is identical.
- **Unreadable files:** none.

## Research and reasoning

The mathematics of r1 §§1-4 and §6 is unchanged and was independently re-derived by the gatekeeper (review-r1 "Checks performed": an explicit ω = ω̄ + dA test at five seeds; c_T, b, Δ, per-sector values, the α family and the units chain re-derived by hand). This section records only what r2, r3 and r4 change and why.

### N2 (r4): stress-sign convention of the (b) pairing (minor)

-c_A dA is fixed. Write -c_A = Delta - c_T. The term -c_T dA is the response of the induced action, c_T Lambda^2 S/16pi^2 = S/(8 pi G_T) since 1/G_T = c_T Lambda^2/2pi, only under the sign that the field equation of the block assigns to its sources; that is the convention adopted at L4249, where the requirement is G_T = G_A. Under the eq:T-def sign L4249 records the response with the opposite sign (requirement G_T = -G_A); if the induced stress enters as +c_T dA, the entropy coefficient pairing with it is -c_A - c_T = -(c_A + c_T). The r3 wording left the convention implicit. N2 names it by citing the normalisation paragraph; no new physics and no new claim. The generator asserts the r3-only wording is absent (positive control: present in r3) and that the review snippet occurs byte-for-byte once.

### N1 (r3): sign of the gap in the Identification sentence (minor)

The normalisation paragraph defines the gap as 1/G_A - 1/G_T, which equals c_A - c_T in units of Lambda_UV^2/2pi, i.e. 4 - n_D = -Delta, positive (2Lambda^2/pi) at n_D = 0. The r2 Identification sentence called Delta itself "the gap", contradicting the payload sentence "\(-\Delta=4-n_D\) is the gap" nine source lines earlier. With N1 the entropy coefficient Delta is "minus the gap", consistent at both sites. The generator asserts that both sites read consistently and that the r2 wording is absent (positive control: present in r2). The matching Result bullet of this record is aligned; no other record sentence called Delta the gap (grep of "gap" in proposal-r2.md: the Result split bullet and the payload's earlier sentence already say -Delta is the gap).

### F1: the remainder sentence (major)

- **r1 claim.** Payload: "which no term of this kind cancels"; proposal §5: "No constant-coefficient area term … cancels that remainder".
- **Why it is false as naturally read.** After "Every area term with a constant coefficient contributes a multiple of the same change", "of this kind" reads as "constant-coefficient area term". A term of coefficient -c_T contributes -c_T dA|_V and cancels c_T dA|_V. What r1 meant is that cancellation requires the *total* area coefficient (c_A + Δ + k) to vanish. That is the item-270 isotropic class statement, and it is a condition on the coefficient, not an impossibility.
- **Correct statement (F1 verbatim).** "a further area term cancels this remainder only by making the total area coefficient zero."
- **Proof.** All constant isotropic area terms change by k·dA|_V. With dA|_V ≠ 0 on the item-265 directions, (c_T + k)·dA|_V = 0 iff c_T + k = 0.

**Corrected record of r1 §5, last bullet.** It now reads: "Every constant-coefficient area term (Wald charge in any presentation, E_delta / holonomy / Kabat-DW contact, edge) contributes a multiple of dA|_V. When c_T != 0, an additional such term cancels c_T dA|_V only if its coefficient is -c_T, i.e. only by making the total area coefficient zero. This is item 270's isotropic class at constant coefficient, not a new no-go." The r1 Result bullet "No constant-coefficient area term (contact or edge) cancels that remainder" is withdrawn in the same sense.

### F2: Wald coefficient is presentation-dependent (major)

L4400/L4404 record that the density fixes no value of r. The Wald/Noether coefficient c_W(r) moves with the presentation, and it equals c_T only in the (I2) presentation by R_G, |V|^2, divergences and V.J. The r1 payload already said this in the Adler-Zee sub-block; F2 adds the qualifier at the Wald sentence. Agreed.

### F3: Dirac extension of the item-257 local expansion (major, scope)

c = c_A Λ²/8π on nonconstant backgrounds rests on the locality paragraph, whose local expansion for bounded regions is stated for n_D = 0 (L2809). For n_D > 0, the defect split, the statement that the defect is "the shared term alone", and the (6,2) clause all use that expansion for the Dirac sectors with antiperiodic gluing. That is not derived. r1 recorded this need only in §7 and "Remaining open step", not in the payload. F3 inserts the qualifier immediately after "so the defect is the shared term alone." Agreed: the (6,2) pointer is conditional on it.

### F4, F5, F6, F7, F8 (minor)

- **F4.** Solodukhin's "entanglement entropy" is defined by his §7.1 prescription, which drops the conical delta of the curvature coupling. "as defined there" scopes the claim and removes the tension with the Gauss-law −1 that Donnelly–Wall identify with the Kabat term (L4713).
- **F5.** −c_A δA = Δ δA − c_T δA is one member of a one-parameter family of rewritings, −c_A = (Δ + t) − (c_T + t). The choice t = 0 is singled out only by taking the stress from the induced action (coefficient c_T). Hence "can therefore be written as the sum of" and "with the stress taken from the induced action".
- **F6.** In Δ = −4κ_X − n_D the gluing enters with a minus sign: c_A = N_tot/6 + n_D, so the gluing raises c_A by n_D (L4270, L4274). The generator checks c_A − N_tot/6 = n_D and −4κ_X − n_D = n_D − 4 on a grid of 30×6 contents (quote-check entry 5).
- **F7.** The count is 40 directions plus 780 = 40·39/2 pair sums, i.e. 820 polarisation evaluations. This matches item 265's own wording. The quote-check asserts nQ = 40 + 780 = 820 from the saved chunk outputs.
- **F8.** The R_G coefficient of the connection density alone is (α − 21)/6, while c_T(α) is the coefficient of the whole density (scalars and ghosts included). Hence "in the whole density".

### O1 (optional, taken)

r1 source line 64 is re-wrapped after "therefore". This is whitespace only; the generator asserts that the whitespace-flattened text is unchanged. Some verbatim snippets (F4, F6, F2, F5) produce source lines of 131-159 characters. They are left unwrapped so that each review snippet occurs byte-for-byte in the source. TeX reflows them, and the certificate shows 0 Overfull boxes.

### The optional L4400 route (recorded, not in the payload)

Gatekeeper observation: L4400 says that the r = −4 torsion remainder "vanishes on every such mode and not on pairs of modes with different wave vectors". By (I1) and (I2) that remainder equals 6|V|² − 2 Box ln ρ − 2∂J. Its plane-wave averages therefore vanish for every superposition of δρ = 0 modes, so the sentence is true only in a pointwise reading.

- **Decision.** Not in this package. It is a tier/wording audit of an existing passage, it is disjoint from this payload's claims, and touching L4400 would turn a pure insertion into an edit of a merged passage.
- **Routed** as (R-e) below. A follow-up package can propose "pointwise" or an equivalent qualifier at L4400, with (I1)/(I2) as the derivation.

## Claim classification

As in r1, with these changes:

| # | Claim | Class |
|---|---|---|
| C1-C5, C7-C9 | unchanged from r1 | unchanged (C1, C2 established; the rest conditional as stated in r1) |
| C6 | c_T(alpha) from (I2) on J = 0 backgrounds **equals** the recorded value, which was obtained from off-shell mode fits (L4260); Delta(alpha) = -4 there | conditional. **Corrected:** r1 said "now a derivation", which overstated this. What is established is an exact symbolic equality between the coefficient read off the recorded alpha-density via (I2) and the recorded off-shell-fit value. The alpha-density itself remains the recorded input, and c_A(alpha) keeps its domain choice. |
| C10 | Defect coefficient c = c_A Lambda²/8π on nonconstant backgrounds | conditional (L4698 local-expansion assumption; item 265/266 class). **Added note:** for n_D > 0 this further requires the Dirac extension, with antiperiodic gluing, of the item-257 bounded-region local expansion (stated for n_D = 0, L2809). That extension is **not derived**. |
| C11 | Defect split; "an entropy term of coefficient Delta cancels the defect iff c_T = 0"; the fraction -Delta/c_A; the remainder c_T dA\|_V is cancelled by a further area term only if the total area coefficient becomes zero | conditional (C8, C10). **Added note:** every n_D > 0 instance, **including (6,2)**, inherits C10's unproved Dirac extension. The r1 sentence "no constant-coefficient area term cancels that remainder" is **withdrawn** (F1). |
| C12 | Compensator **can be written as** (a) entropy of coefficient Delta + (b) a xi-term at c_T, with the stress taken from the induced action **under the field-equation sign of L4249** (N2) | identification (rewriting, one member of a one-parameter family singled out by the stress choice and its sign convention; supplies nothing; under the eq:T-def sign the pairing is -(c_A + c_T)) |
| C13 | (6,2): stationarity on the class ⇔ an entropy term of coefficient -c_A | conditional (C11 at c_T = 0, **and the Dirac extension of C10**); existence of the term **unresolved** |
| C14, C15 | unchanged from r1 | unresolved / record only |
| C16 | F4: the Solodukhin contact term is absent from the entanglement entropy *as defined there* (his §7.1 prescription) | literature, read from the arXiv v4 text by both the researcher and the gatekeeper |

## Proposed changes

### chapters/appH-microscopic-proofs.tex (pure insertion; same anchor as r1)

- **Anchor.** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
  - Occurs exactly once (generator assert) at PRE L3768, preceded by a CRLF blank line (kit assert).
  - It follows the item-270 paragraph, which ends "Problem~B remains open and PROGRAMME CONDITIONAL."
- **Insertion.** The block below goes immediately before the anchor, followed by one blank line. Nothing is replaced and all existing text is kept.
- **Hashes.**
  - PRE `79a3a97e6f377cb7890072627b5efd96d2cb9369` / 1,529,941 B.
  - INS `0f3872046591f8a26b2dfd49eff6e2938d56ee04` / 8,115 B / 89 CRLF (r4; equals the gatekeeper-computed value).
  - POST `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B (r4; equals the gatekeeper-computed value), recomputed by slicing in the generator and again in a separate one-liner.
  - Payload POST lines 3768-3856; the anchor moves to L3857.
- **Authoritative bytes.** `payload_src_r4.tex` (sha1 `1801fb2f30c0702526b58a971a8ec7d453a51ad7`, 8,025 B, LF) and the CRLF `payload_r4_crlf.tex`. The block below is inserted mechanically from that file, so it is identical.

```latex
\paragraph{The \(\LUV^2\) defect about nonconstant backgrounds and the Adler--Zee split of the induced coefficient (derivation within the class; identification; not closure).}
Keep the setting, the balls and the directions of the preceding three paragraphs, the fixed-state replica with the
antiperiodic Dirac gluing, \(N_{\mathrm{tot}}=N_s+2-4n_D\), \(\kappa_X=1-\tfrac12n_D\), and write
\(X=T_{\lambda\mu\nu}T^{\lambda\mu\nu}\), \(Y=T_{\lambda\mu\nu}T^{\mu\lambda\nu}\) and \(V_\mu=\partial_\mu\ln\rho\). For
every closed nondegenerate \(\omega\), at every point and with no field equation imposed,
\[
  \Box_G\ln\rho-\lvert V\rvert_G^2-Y=-\partial_\nu\mathfrak J^\nu,\qquad
  X=-4R_G+6\lvert V\rvert_G^2-10\,\Box_G\ln\rho-2\,\partial_\nu\mathfrak J^\nu,
\]
with \(\partial_\nu\mathfrak J^\nu\) the divergence in the matrix chart. Both were proved in exact arithmetic over the
rational functions of \(\theta_1\) by the reduction and polarisation used for the identity of the paragraph on the
fixed-volume area change about nonconstant backgrounds (80 second-jet directions, 40 first-jet directions and their 780
pair sums); they fail with \(4R_G\) replaced by \(3R_G\), without the term in \(\mathfrak J\), or with the weight of \(Y\)
halved. Where \(\mathfrak J=\partial\mathfrak J=0\) the second is the relation between \(X\), \(R_G\),
\(\lvert V\rvert_G^2\) and \(\Box_G\ln\rho\) recorded numerically in the paragraph on Moser variables below.

\emph{The induced density.} With \(\rho R[g_\rho]=\sqrt G\,(R_G+3\Box_G\ln\rho-\tfrac32\lvert V\rvert_G^2)\) and
\(\rho^2\partial_\nu\mathfrak J^\nu\) equal to \(\partial_\nu(\rho^2\mathfrak J^\nu)-2\rho^2V_\nu\mathfrak J^\nu\), the
\(\LUV^2\) density \(\tfrac{N_{\mathrm{tot}}}6\rho R[g_\rho]+\kappa_X\rho^2X\) of the paragraph on the order
\(\Lambda^2\) below equals, for every closed \(\omega\) and up to a divergence,
\[
  \sqrt G\,\bigl(c_T\,R_G+b\,\lvert V\rvert_G^2\bigr)+4\kappa_X\,\rho^2V_\nu\mathfrak J^\nu,\qquad
  c_T=\frac{N_{\mathrm{tot}}}6-4\kappa_X,\qquad b=6\kappa_X-\frac{N_{\mathrm{tot}}}4 .
\]
On the two modes with \(\delta\rho=0\) about constant \(\bar\Theta\), \(\lvert V\rvert_G^2\) and \(V_\nu\mathfrak J^\nu\)
are of third order or higher, divergences do not contribute, and \(\sqrt G\,R_G\) has the eigenvalue \(-\tfrac14\)
recorded for \(\rho R[g_\rho]\). The coefficient \(c_T\) of the normalisation paragraph below, and the value \(1\) of
\(\rho^2X\) on those modes recorded in the paragraph on Moser variables, therefore follow from the identity, and no
other coefficient of \(R_G\) is compatible with a presentation by \(R_G\), \(\lvert V\rvert_G^2\), divergences and
multiples of \(V_\nu\mathfrak J^\nu\). For \(n_D=0\), with the connection density
\(\tfrac{3+\alpha}6\rho R[g_\rho]+\rho^2X\) of the paragraph on the gauge parameter on backgrounds with
\(\mathfrak J=0\), the coefficient of \(R_G\) in the whole density is the value \(c_T(\alpha)\) recorded there, and
\(c_T(\alpha)-c_A(\alpha)=-4\) as recorded there. The term in \(V_\nu\mathfrak J^\nu\) vanishes together with its
first variation on the backgrounds and directions of the preceding paragraphs, where
\(\mathfrak J=\delta\mathfrak J=0\); so does the term \(c'^2\rho^2\mathfrak J_\nu\mathfrak J_\nu\) that a gauge
function \(D_\mu a^\mu+c'\mathfrak J_\mu a^\mu\) adds about constant \(\bar\Theta\), where it lowers \(c_T\).
Whether such a gauge function adds other terms about nonconstant backgrounds is not examined.

\emph{Adler--Zee split.} Write \(c_T=c_A+\Delta\) with \(c_A=N_{\mathrm{tot}}/6+n_D\), the area coefficient of the
fixed-state replica. Then \(\Delta=n_D-4\): \(0\) for each scalar component and for the ghosts, \(-4\) for the
connection sector and \(+1\) for each Dirac field. In the form of the Adler--Zee formula for the induced Newton
constant~\cite{CasiniMazzitelliTeste2015}, \(c_A\) is the term shared with the area coefficient, and \(\Delta\)
collects the curvature-coupling and contact terms; for gauge fields the contact term of~\cite{Solodukhin2015contact} is absent from the entanglement entropy as
defined there. In the presentation above, \(\Delta\) is the coupling
\(-4\kappa_X\) of \(\rho^2X\) to \(R_G\) together with \(-n_D\), the excess of the antiperiodic Dirac gluing in \(c_A\), and the remainder has no curvature
coupling. Other presentations move parts of \(\Delta\) between the charge on \(\Sigma\) and the remainder, as
recorded in the paragraphs on the order \(\Lambda^2\) and on Moser variables. The sum \(\Delta\) is fixed by \(c_A\)
and \(c_T\).

\emph{The defect.} By the paragraph on locality of the coupling on the replica cover below, under the local
expansion assumed there, the coefficient \(c\) of the preceding paragraphs is \(c_A\LUV^2/8\pi\) on the nonconstant
backgrounds of this class as well, so the defect is the shared term alone.
For \(n_D>0\) this also takes the local expansion for bounded regions of the slice, recorded for the bosonic
sectors, to hold for the Dirac sectors with the antiperiodic gluing, which is not derived here. With
\[
  \delta A_G(\partial D)\big|_V=\tfrac{4\pi}{15}\,\ell^4\,\delta\bigl[\mathfrak S_{\mu\nu}n^\mu n^\nu\bigr](p)+O(\ell^6)
\]
and the common factor \(\LUV^2/8\pi\),
\[
  c_A\,\delta A_G(\partial D)\big|_V=c_T\,\delta A_G(\partial D)\big|_V+(c_A-c_T)\,\delta A_G(\partial D)\big|_V .
\]
The first term is the fixed-volume first variation of the Wald functional \((c_T\LUV^2/8\pi)A_G\) of the induced
density in the presentation above, whose terms in \(\lvert V\rvert_G^2\) and \(V_\nu\mathfrak J^\nu\) contain no curvature. The second is
\(-\Delta\) times the area change, and \(-\Delta=4-n_D\) is the gap \(1/G_A-1/G_T\) of the normalisation paragraph
and of the paragraph on the order \(\Lambda^2\), in units of \(\LUV^2/2\pi\). Every area term with a constant
coefficient contributes a multiple of the same change. An entropy term with coefficient \(\Delta\) therefore
cancels the defect if and only if \(c_T=0\), that is
\(N_s=22-8n_D\), as at \((N_s,n_D)=(6,2)\), where \(c_A=2\) and \(\Delta=-2\). For other content with
\(c_A\neq0\) it cancels the fraction \(-\Delta/c_A\) and leaves \(c_T\,\delta A_G(\partial D)|_V\); a further area
term cancels this remainder only by making the total area coefficient zero.

\emph{Identification.} The further contribution of the state required by the paragraph on the defect as a first-law
term can therefore be written as the sum of an entropy term of area coefficient \(\Delta\), minus the gap of the normalisation paragraph,
and, for \(c_T\neq0\), with the stress taken from the induced action and with the sign that the field equation of the block
assigns to its sources, as in the normalisation paragraph, a term of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law} with
\(c_T\LUV^2\mathfrak S/16\pi^2\) in the place of the stress. The Gauss-law edge sector of the paragraph on locality
of the coupling supplies \(-1\) of \(\Delta\), with the electric centre and its normalisation as inputs, and carries
no weight \(\kappa_X\). No term of the matrix algebra with the remaining coefficient \(n_D-3\), and none of the second
form, is derived here, and identifying the two terms does not supply them. Whether the Iyer--Wald identity of the
paragraph on covariant variables supplies the second term on solutions of an order-\(\LUV^2\) background equation is
not examined.

These statements are for the hypotheses of the preceding three paragraphs, the Poisson-limit operators, one loop,
the \(\LUV^2\) term with one proper-time limit, the fixed-state replica and, outside the stated \(\alpha\) family,
\(\alpha=1\). The two identities hold for every closed \(\omega\). They do not treat Moyal corrections, the
logarithmic and finite terms, the Lorentzian sign, presentations using the gradient of \(\vartheta\) beyond what
is recorded, or the replica selected by the matrix state, and they do not derive Assumption~\ref{ass:EE} or a
value of \(G_{\mathrm{eff}}\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

### r3 -> r4 diff table

| N | r3 text (source) | r4 text (verbatim from review-r3) | NEW sha1 |
|---|---|---|---|
| N2 | `and, for \(c_T\neq0\), with the stress taken from the induced action, a term of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law} with` | `and, for \(c_T\neq0\), with the stress taken from the induced action and with the sign that the field equation of the block` + newline + `assigns to its sources, as in the normalisation paragraph, a term of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law} with` | 89b2f9ea |

Size: SRC 7,912 -> 8,025 B (LF); INS 8,001 -> 8,115 B; CRLF 88 -> 89. The CRLF payloads differ only by this replacement (asserted in the independent POST check). Longest source line 175 characters (reflowed by TeX; certificate 0 Overfull).

### r2 -> r3 diff table

| N | r2 text (source) | r3 text (verbatim from review-r2) | NEW sha1 |
|---|---|---|---|
| N1 | `area coefficient \(\Delta\), the gap of the normalisation paragraph,` | `area coefficient \(\Delta\), minus the gap of the normalisation paragraph,` | f8a018d8 |

Size: SRC 7,906 -> 7,912 B (LF); INS 7,995 -> 8,001 B; CRLF 88 (unchanged). The CRLF payloads differ only by this replacement (asserted in the independent POST check).

### r1 -> r2 diff table

| F | r1 text (source) | r2 text (verbatim from review-r1) | NEW sha1 |
|---|---|---|---|
| F7 | `(80 second-jet directions, 820 first-jet directions and pair` / `sums)` | `(80 second-jet directions, 40 first-jet directions and their 780` / `pair sums)` | 1d0490aa |
| F8 | `the coefficient of \(R_G\) is the value \(c_T(\alpha)\) recorded there,` | `the coefficient of \(R_G\) in the whole density is the value \(c_T(\alpha)\) recorded there,` | e3aa9007 |
| F4 | `for gauge fields the published contact term is absent from the` / `entanglement entropy~\cite{Solodukhin2015contact}.` | `for gauge fields the contact term of~\cite{Solodukhin2015contact} is absent from the entanglement entropy as` / `defined there.` | 3cf5a841 |
| F6 | `together with the Dirac gluing term,` | `together with \(-n_D\), the excess of the antiperiodic Dirac gluing in \(c_A\),` | 3d72c61e |
| F3 | (after) `…so the defect is the shared term alone.` | inserted: `For \(n_D>0\) this also takes the local expansion for bounded regions of the slice, recorded for the bosonic` / `sectors, to hold for the Dirac sectors with the antiperiodic gluing, which is not derived here.` | cb389392 |
| F2 | `…of the induced` / `density,` | `…of the induced` / `density in the presentation above,` | 5374a483 |
| F1 | `\(c_T\,\delta A_G(\partial D)\|_V\), which no term` / `of this kind cancels.` | `\(c_T\,\delta A_G(\partial D)\|_V\); a further area` / `term cancels this remainder only by making the total area coefficient zero.` | 16377844 |
| F5a | `term therefore splits into an entropy term` | `term can therefore be written as the sum of an entropy term` | 150833a2 |
| F5b | `and, for \(c_T\neq0\), a term of the form` | `and, for \(c_T\neq0\), with the stress taken from the induced action, a term of the form` | a65895b1 |
| O1 | line 64 (165 chars) | same words, broken after "therefore" (whitespace only, asserted) | n/a |

Size: SRC 7,473 -> 7,906 B (LF); INS 7,559 -> 7,995 B; CRLF 85 -> 88.

### bib/namcg.bib (append one entry; unchanged from r1)

- BIB PRE `f41cd0c0461d0c7574b3d0dd38da216a6cd87629` / 44,866 B.
- INS `1719093c21aab81f96f7f5134b1c267a08cb94ed` / 327 B (identical to r1; asserted).
- BIB POST `2773ecfe179dcf7de3884ed17a9f6cba53962bec` / 45,195 B.

```bibtex
@article{Solodukhin2015contact,
  author  = {Solodukhin, Sergey N.},
  title   = {Newton constant, contact terms and entropy},
  journal = {Physical Review D},
  volume  = {91},
  pages   = {084028},
  year    = {2015},
  doi     = {10.1103/PhysRevD.91.084028},
  eprint  = {1502.03758},
  archivePrefix = {arXiv}
}
```

citecheck (r1, unchanged entry, re-confirmed by the gatekeeper): `Solodukhin2015contact VERIFIED doi ok; arxiv ok`.

### Stale passages elsewhere

None. The review confirms that L4436, L4404 and L4472 stay true: the "(numerical, not proved)" at L4436 attaches to the ϑ-relation, which stays numerical. An optional forward pointer from the Moser paragraph and the L4400 pointwise-wording audit are routed to later packages ((R-c), (R-e)) and are not part of this payload.

### Right-margin certificate (r4, out-of-repo; `cert_r4_out.txt`)

- `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]`
- `undefined citations: 0, undefined references: 0, multiply defined: 0`; `bibtex Warning--: 0`
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 629 pages
- probes: `'Adler'` 3, `'in the presentation above'` 1, `'total area coefficient zero'` 1, `'antiperiodic Dirac gluing in'` 1, `'minus the gap of the normalisation'` 1, `'assigns to its sources'` 3 (N2 phrase; the two pre-existing occurrences are appH L4249 and ch07 L381, so the count rises 2 -> 3)
- certified files: appH `163a735e…` (1,538,056 B), bib `2773ecfe…` (45,195 B)
- `git diff --check rc=0`; trailing-space control FIRED; scratch trees removed
- `CERT PASS`

### Right-margin certificate (r3, superseded; `cert_r3_out.txt`)

- `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]`
- `undefined citations: 0, undefined references: 0, multiply defined: 0`; `bibtex Warning--: 0`
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 629 pages
- probes: `'Adler'` 3, `'in the presentation above'` 1, `'total area coefficient zero'` 1, `'antiperiodic Dirac gluing in'` 1, `'minus the gap of the normalisation'` 1
- certified files: appH `b8034580…` (1,537,942 B), bib `2773ecfe…` (45,195 B); 629 pages
- `git diff --check rc=0`; trailing-space control FIRED; scratch trees removed
- `CERT PASS`

## Verification scripts

New in r4 (r1-r3 files untouched):

| file | sha1 | role |
|---|---|---|
| `make_payload_r4.py` | `5c4ddbd1cccea079f8a4daf6d2740b09e016d312` | extracts the N2 pair from review-r3.md, applies it verbatim, drift controls, r3-only wording absent control, kit guards, own guards (html-entity, backslash survival incl. `\rho` -> CR and `\neq` -> LF), quote-check, splice, bib, expected INS/CRLF/POST/BIB-POST check |
| `make_payload_r4_out.txt` | | generator output |
| `payload_src_r4.tex` | `1801fb2f30c0702526b58a971a8ec7d453a51ad7` | LF source |
| `payload_r4_crlf.tex` | `0f3872046591f8a26b2dfd49eff6e2938d56ee04` | CRLF payload |
| `appH-spliced-r4.tex` / `namcg-spliced-r4.bib` / `bib_entry_r4_crlf.bib` | `163a735e…` / `2773ecfe…` / `1719093c…` | spliced files |
| `cert_r4_out.txt` | | compile certificate |
| `make_proposal_r4.py` | | builds this record from proposal-r3.md (payload block swapped verbatim from `payload_src_r4.tex`) |

Inputs pinned by the r4 generator: `payload_src_r3.tex` `ebd7ac1e185959388c9c27672c9647b9cd0dd863`; `review-r3.md` `0434af0e5a3d38db5f13659da0aa55e63d8ddbdd`.

**r4 generator checks.** Extraction of the single `Replace` / `with` ```` ```latex ```` pair after "## Corrected snippet" in review-r3.md (asserted to differ from OLD only by the inserted clause " and with the sign that the field equation of the block\nassigns to its sources, as in the normalisation paragraph" and to contain exactly one newline); OLD unique in the r3 source; NEW present exactly once and OLD absent in r4; drift controls (altered review snippet -> mismatch; altered payload -> mismatch; absent OLD refused), each fired; r3-only wording absent (positive control on r3); r2-only and r1-only wording still absent; gap-sign consistency; literal `>` kept; kit guards with all 23 controls and 6 bib controls; html-entity and backslash-survival controls; quote-check (11 quotes, 2 controls); splice; POST by slicing; assertion against the gatekeeper-computed INS (sha1, bytes, 89 CRLF), POST and BIB POST.

r3 record (kept for audit):

New in r3 (r1 and r2 files untouched):

| file | sha1 | role |
|---|---|---|
| `make_payload_r3.py` | `6c5b2de0b7c0153d4732b7a23ef8a486bcf36809` | extracts the N1 pair from review-r2.md, applies it verbatim, drift controls, r2-only wording absent control, gap-sign consistency, kit guards, own guards, quote-check, splice, bib, expected-hash check |
| `make_payload_r3_out.txt` | | generator output |
| `payload_src_r3.tex` | `ebd7ac1e185959388c9c27672c9647b9cd0dd863` | LF source (written on first run, asserted identical on later runs) |
| `payload_r3_crlf.tex` | `d4e532f2cf8b2e4c7b79c34e1be4b84ce286f646` | CRLF payload |
| `appH-spliced-r3.tex` / `namcg-spliced-r3.bib` / `bib_entry_r3_crlf.bib` | `b8034580…` / `2773ecfe…` / `1719093c…` | spliced files |
| `cert_r3_out.txt` | | compile certificate |

Inputs pinned by the r3 generator: `payload_src_r2.tex` `dd0cb9a71803b57ee5768e5873bcfc7fae4d4450`; `review-r2.md` `da459051dc6ec4adb864ac10f52de66a8a374a90`.

**r3 generator checks.** Extraction of the single `Replace` / `with` ```` ```latex ```` pair after "## Corrected snippet" in review-r2.md (asserted to differ from OLD only by "minus "); OLD unique in the r2 source; NEW present exactly once and OLD absent in r3; drift controls (altered review snippet -> mismatch; altered payload -> mismatch; absent OLD refused), each fired; r2-only wording absent (positive control on r2); r1-only wording (8 phrases) still absent; gap-sign consistency (both sites); literal `>` kept; kit guards with all 23 controls and 6 bib controls; own html-entity guard and backslash-survival controls (`\ell`, `\rho` -> CR, `\neq` -> LF); quote-check (11 quotes, 2 controls); splice; POST by slicing; assertion against the gatekeeper-computed INS/POST/BIB POST.

r2 record (kept for audit):

New in r2 (r1 files untouched):

| file | sha1 | role |
|---|---|---|
| `make_payload_r2.py` | `8126d76006d05139dcfb80445b69246e722fa46c` | extracts the F pairs from review-r1.md, applies them verbatim, runs O1, guards, controls, quote-check, splice, bib |
| `make_payload_r2_out.txt` | | generator output |
| `payload_src_r2.tex` | `dd0cb9a71803b57ee5768e5873bcfc7fae4d4450` | LF source (the generator writes it on first run, then asserts it is identical on later runs) |
| `payload_r2_crlf.tex` | `7fd50a809865987f5e1f51e43c23db93cea8beee` | CRLF payload |
| `appH-spliced-r2.tex` / `namcg-spliced-r2.bib` / `bib_entry_r2_crlf.bib` | `e835a0e3…` / `2773ecfe…` / `1719093c…` | spliced files |
| `cert_r2_out.txt` | | compile certificate |

Inputs pinned by the generator: `payload_src_r1.tex` `e2f2acca08af01be7c61f508494ae8375f542d93`; `review-r1.md` `179dd29005f4c39fd8b5b96db94ee804a877aef4` (sha1 printed). The mathematics scripts are unchanged from r1 (`prove_scalar_identities.py` c60a70ab…, `az_algebra.py` 037c9dd6…, `onshell_controls.py` 25dd86f3…, `scalars.py` 85c57f60…).

**How the generator extracts and checks the review snippets.**

- **Extraction.** It reads review-r1.md, takes the text between "## Corrected snippet" and "No integrator instructions", and splits it at `F<d> — ` headings. In each block it pairs every backticked OLD with the following ```` ```latex ```` NEW. It asserts that exactly 9 pairs are found, in the order F7 F8 F4 F6 F3 F2 F1 F5 F5.
- **Line breaks in OLD.** The review writes source line breaks as a literal backslash-n, but LaTeX such as `\neq` (F5b) also contains that sequence. The generator therefore tries every reading of each backslash-n and requires exactly one reading to occur in the source, exactly once.
- **Application and byte check.**
  - `replace` pairs substitute NEW for OLD.
  - The F3 `after` pair inserts OLD + LF + NEW.
  - Each review NEW, and each full replacement, must then occur byte-for-byte exactly once in the r2 source.
- **Drift controls (each must fire):**
  - (a) Altering the review's F2 snippet makes the verbatim check fail at F2.
  - (b) Altering the payload's `\(-n_D\)` makes it fail at F6.
  - (c) An absent OLD is refused.
- **r1-only wording absent.** 8 phrases are checked. Each is asserted present in r1, which is the positive control, and absent from r2.
- **Literal `>` kept.** `\(n_D>0\)` must be present and `&gt;` absent. The own html-entity guard fires on an injected ` &gt; `.
- **Backslash survival.** The guard runs on the payload, with controls `\ell` -> `ell`, `\rho` -> CR and `\neq` -> LF.
- **Quote-check.** 11 quotes are asserted present in the payload and backed by the saved outputs. This includes the new F7 count (40 + 780 = 820) and the new F6 gluing excess (grid check). Two controls fire: an altered backing output, and absent variants including the r1 "820 first-jet" wording.

### Reproduction pack

**r4 (current):** all commands from the repo root, each capped at 10 minutes.

1. `python -B proposals/273-b-adler-zee-defect-split/make_payload_r4.py`. Expected:
   - `PRE appH 79a3a97e6f377cb7890072627b5efd96d2cb9369 1529941 anchor line 3768`; `PRE bib  f41cd0c0461d0c7574b3d0dd38da216a6cd87629 44866`
   - `review-r3.md sha1 0434af0e5a3d38db5f13659da0aa55e63d8ddbdd 15021`
   - `extracted N2 OLD 146 B -> NEW 259 B  sha1(NEW) 89b2f9ea6f726b4fc9fccd79cfd3ed130a4840eb`
   - `VERBATIM: review N2 NEW present byte-for-byte exactly once; OLD absent; +113 B`
   - three drift/old-resolution `CTRL-FIRED` lines; `r3-only wording absent: 1 phrase (CTRL-FIRED on r3)`; `r2-only wording still absent: 1 phrase`; `r1-only wording still absent: 8 phrases`; `gap sign consistent: -Delta is the gap (two sites)`
   - `SRC r4 1801fb2f30c0702526b58a971a8ec7d453a51ad7 8025`
   - `bib guards: CLEAN` (6 `BCTRL-FIRED`); `payload guards: CLEAN` (23 kit `CTRL-FIRED`); `CTRL-FIRED html-entity (own guard, &gt;)`; `backslash survival: OK 232 commands` with `\ell`, `\rho -> CR`, `\neq -> LF` controls fired; `quote-check: 11 quotes present and backed` with 2 controls
   - `INS sha1 0f3872046591f8a26b2dfd49eff6e2938d56ee04 8115 B CRLF=89`
   - `POST sha1 163a735e3a604543311711d5e061d22176ccdb0b 1538056 B`; anchor POST line 3857
   - `BIB POST sha1 2773ecfe179dcf7de3884ed17a9f6cba53962bec 45195 B`
   - `EXPECTED (gatekeeper-computed) INS/POST/BIB POST: MATCH`; `DONE`
   - `grep -c CTRL-FIRED` = 39.
2. Independent POST check (separate one-liner): `pre[:i] + payload_r4_crlf + pre[i:]` -> `163a735e… 1538056`, equal to `appH-spliced-r4.tex`; `bib + CRLF + entry` -> `2773ecfe…`, entry identical to r3; `payload_r3_crlf` with the N2 replacement (CRLF form) equals `payload_r4_crlf` (True, +114 B, 89 CRLF); longest LF source line 175.
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/273-b-adler-zee-defect-split/appH-spliced-r4.tex bib/namcg.bib=proposals/273-b-adler-zee-defect-split/namcg-spliced-r4.bib --probe "Adler" --probe "in the presentation above" --probe "total area coefficient zero" --probe "antiperiodic Dirac gluing in" --probe "minus the gap of the normalisation" --probe "assigns to its sources"` -> `CERT PASS`, 0 undefined, 0 Overfull > 2pt, probe `assigns to its sources` 3.

**r3 (superseded; kept for audit):**

1. `python -B proposals/273-b-adler-zee-defect-split/make_payload_r3.py`. Expected:
   - `review-r2.md sha1 da459051dc6ec4adb864ac10f52de66a8a374a90 8785`
   - `extracted N1 OLD 68 B -> NEW 74 B  sha1(NEW) f8a018d864e26e66411addd2655286669a43b604`
   - `VERBATIM: review N1 NEW present byte-for-byte exactly once; OLD absent; +6 B`
   - `CTRL-FIRED verbatim drift (review snippet altered -> mismatch)`; `CTRL-FIRED verbatim drift (payload altered -> mismatch)`; `CTRL-FIRED old-resolution (absent OLD refused)`
   - `r2-only wording absent: 1 phrase (CTRL-FIRED on r2)`; `r1-only wording still absent: 8 phrases`; `gap sign consistent: -Delta is the gap (two sites)`
   - `SRC r3 ebd7ac1e185959388c9c27672c9647b9cd0dd863 7912`
   - `bib guards: CLEAN` (6 `BCTRL-FIRED`); `payload guards: CLEAN` (23 kit `CTRL-FIRED`); html-entity, 3 backslash-survival and 2 quote-check controls fired; `backslash survival: OK 232 commands`; `quote-check: 11 quotes present and backed`
   - `INS sha1 d4e532f2cf8b2e4c7b79c34e1be4b84ce286f646 8001 B CRLF=88`
   - `POST sha1 b8034580b48f43afe5fdee035b73a266c43ad83a 1537942 B`
   - `BIB POST sha1 2773ecfe179dcf7de3884ed17a9f6cba53962bec 45195 B`
   - `EXPECTED (gatekeeper-computed) INS/POST/BIB POST: MATCH`; `DONE`
   - In all, 33 `CTRL-FIRED` lines plus 6 `BCTRL-FIRED` (`grep -c CTRL-FIRED` = 39).
2. Independent POST check: `pre[:i] + payload_r3_crlf + pre[i:]` -> `b8034580… 1537942`, equal to `appH-spliced-r3.tex`; `bib + CRLF + entry` -> `2773ecfe… 45195`; and `payload_r2_crlf` with the N1 replacement equals `payload_r3_crlf` (True).
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/273-b-adler-zee-defect-split/appH-spliced-r3.tex bib/namcg.bib=proposals/273-b-adler-zee-defect-split/namcg-spliced-r3.bib --probe "Adler" --probe "in the presentation above" --probe "total area coefficient zero" --probe "antiperiodic Dirac gluing in" --probe "minus the gap of the normalisation"` -> `CERT PASS`, 0 undefined, 0 Overfull > 2pt, probe `minus the gap of the normalisation` 1.

**r2 (superseded; kept for audit):**

All commands are run from the repo root with `python` (3.x). Each one is capped at 10 minutes.

1. `python -B proposals/273-b-adler-zee-defect-split/make_payload_r2.py`. Expected:
   - `extracted 9 OLD/NEW pairs from review-r1.md: F7 F8 F4 F6 F3 F2 F1 F5 F5`
   - `VERBATIM: all 9 review NEW snippets present byte-for-byte, exactly once`, followed by the 9 per-pair lines whose NEW sha1 values match the diff table
   - `CTRL-FIRED verbatim drift (review snippet altered -> F2 mismatch)`; `CTRL-FIRED verbatim drift (payload altered -> F6 mismatch)`; `CTRL-FIRED old-resolution (absent OLD refused)`
   - `r1-only wording absent: 8 phrases (each CTRL-FIRED on r1)`; `literal ">" kept: \(n_D>0\)`
   - `SRC r2 dd0cb9a71803b57ee5768e5873bcfc7fae4d4450 7906`
   - `bib guards: CLEAN` with 6 `BCTRL-FIRED`; `payload guards: CLEAN` with 23 kit `CTRL-FIRED`
   - `CTRL-FIRED html-entity (own guard, &gt;)`; `backslash survival: OK 232 commands` with 3 backslash controls fired
   - `quote-check: 11 quotes present and backed`, with 2 quote controls fired
   - `INS sha1 7fd50a809865987f5e1f51e43c23db93cea8beee 7995 B CRLF=88`
   - `POST sha1 e835a0e380c3bd32bc587565329d56d622b1cbd3 1537936 B`
   - `BIB POST sha1 2773ecfe179dcf7de3884ed17a9f6cba53962bec 45195 B`
   - `DONE`
   - In all, the output contains 32 `CTRL-FIRED` lines.
2. Independent POST check: `pre[:i] + payload_r2_crlf + pre[i:]` at the anchor index -> `e835a0e3… 1537936`, equal to `appH-spliced-r2.tex`. `bib + CRLF + entry` -> `2773ecfe… 45195`.
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/273-b-adler-zee-defect-split/appH-spliced-r2.tex bib/namcg.bib=proposals/273-b-adler-zee-defect-split/namcg-spliced-r2.bib --probe "Adler" --probe "in the presentation above" --probe "total area coefficient zero" --probe "antiperiodic Dirac gluing in"` -> `CERT PASS`, 0 undefined, 0 Overfull > 2pt.
4. Mathematics (unchanged from r1; the gatekeeper already ran it): reproduction pack items 1-3 of proposal-r1.md, with the expected outputs given there (L 80 / Q 820, 0/0; teeth True; `ALL ASSERTIONS PASSED`).

## Decisions Taken

- **N2 adopted verbatim (r4)** with no counter-argument: the (b) pairing with Delta holds only under the field-equation stress sign of L4249; under the eq:T-def sign the paired coefficient would be -(c_A + c_T). Naming the convention in the payload is the minimal fix; enforced by byte equality against review-r3.md. Record wording (Result, C12) aligned. No other payload change.
- **Routed, not bundled (r4).** The gatekeeper's review-r3 routed list is recorded as routed and left untouched by this package: (R-d) optional Moser back-pointer at L4436/L4404; (R-e) L4400 pointwise wording; (R-g) Delta notation harmonisation near L3715-3766; (R-h) "gap of the normalisation paragraph" naming at L4380/4381 vs L7577; (R-i) ch06 L232-235 and appB L139-141 forward promise; **appH L1544 multiplier PRIOR-CLAIM-ERROR** (minor; correct form `u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2`, conclusion unaffected; routed to the author, not caused by item 273); appH L1514-1519 Sym^n defect (MAJOR, AUTHOR-DECISION, carried); appH L893 Problem A closer; L1710/L1726 upright n; L1716 disclaimer; hard-coded chapter numbers (appH, ch17, ch06, appA); appH per-ray status hygiene; appH L6315/L6328 stale pointers; R7 (author only); ch08/ch17/ch16 content-independent A; ch02 L500-504 bosonic scope note; gk267 F4-F6; carried C1-C14.
- **N1 adopted verbatim (r3)** with no counter-argument: the gap of the normalisation paragraph is 1/G_A - 1/G_T = c_A - c_T = -Delta, so calling Delta "the gap" was a sign error in the wording. Verbatim adoption is enforced by byte equality against review-r2.md. The matching record wording (Result bullet (a)) is aligned. No other change.
- **F1-F8 adopted verbatim** with no counter-argument. Each finding is mathematically correct: F1 is a true error in r1, F2 and F3 are missing qualifiers, and F4-F8 are precision fixes. Verbatim adoption is enforced by mechanical byte equality against the review file.
- **O1 taken**, with whitespace only. The long lines that the verbatim snippets introduce are not re-wrapped, because re-wrapping would break byte equality with the review. TeX output is unaffected (0 Overfull).
- **Record corrections.**
  - The §5 sentence is restated (see F1 above), and the r1 Result bullet is withdrawn.
  - C6 is softened to an equality with the recorded off-shell-fit value.
  - C10, C11 and C13 now carry the Dirac-extension dependency.
- **L4400 tier/wording route.** It is not bundled, because it would be a non-insertion edit of a merged passage on a disjoint claim. It is routed as (R-e). It is derivation-backed: (I1) and (I2) give the remainder as 6|V|² − 2 Box ln ρ − 2∂J.
- **Bib unchanged.** The same entry and the same INS/POST as r1.
- **No RESEARCHER-DECISION findings** in review-r1.

## Milestone assessment

**Routine.** This agrees with review-r1:

- M1 does not fire: neither stationarity nor ass:EE is derived.
- M2 does not fire: after F1 the only negative content lies inside the item-266/270 classes.
- M3 does not fire: no merged claim is wrong. The L4400 observation is a wording audit, not a finding against merged mathematics.

## Status-label recommendation

The critical-path set is A, B, C, D1, E, F, G-derived and N. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. **No label change.** The payload contains no Status/Priority/Completion line.

## Author decision needed

None.

## Remaining open step

Ranked derivation-first, adopting the gatekeeper's ranking:

1. **Dirac extension of the item-257 bounded-region local expansion with antiperiodic gluing.** This is within the core and derivation-grade. It gates every n_D > 0 statement of this package, including (6,2) and c_A = 2 there; it is also the ledger `## 266` pending item. **Transfers:** if it holds, C10, C11 and C13 lose their extra hypothesis at (6,2).
2. **At (6,2), an entropy term of coefficient −1 after the Gauss edge**, from a second or non-singlet U(N) edge sector (scout R6; Fliss–Frenkel not independently verified). Gated on 1 for the replica side.
3. **H4: the Iyer–Wald identity of the (I2) form** √G(c_T R + b|V|²) + 4κ_X ρ² V·J on an order-Λ² background. F-gated. V·J enters at first order there, since J = O(Λ²).
4. **Replica selection.** c_A^sm = 0 = c_T at (6,2). This is an equality of vanishing coefficients; the replica the matrix state selects is not derived.
5. **Orientation-dependent or non-pointwise area densities** (item 270 relaxation 3).
6. **Lorentzian sign** (E-gated). It does not affect the split.

The rest of the Problem B target is unchanged from r1:

- the entropy term (a) and the xi-term (b) from the matrix theory;
- the Lorentzian section;
- Moyal corrections;
- G as the emergent metric (ass:emergent-op);
- the bounded-region subsystem for nonconstant Θ (A);
- fixed-volume stationarity from the microscopic action;
- the map g^(0) -> g.

**Routed items (for the frontier):**

- (R-a) Dirac extension of item 257 (rank 1).
- (R-b) (6,2) second-edge-unit entropy (rank 2).
- (R-c) H4 Iyer–Wald of the (I2) density.
- (R-d) Optional Moser-paragraph forward pointer.
- (R-e) L4400 "vanishes on every such mode and not on pairs of modes with different wave vectors": a pointwise-reading tier/wording audit, using (I1) and (I2).
- (R-f) Record only: the W2 Moser relation is exact at 4 jets; no off-shell form has been found.

## Special instructions for the gatekeeper

- **r4:** re-run `make_payload_r4.py`; confirm the extracted N2 pair is your snippet (review-r3.md sha1 `0434af0e…`), that INS (8,115 B / 89 CRLF) / POST equal your computed values, and that the r3 -> r4 CRLF payload difference is exactly N2 (+114 B). The ordinal-187 full scan should carry over if the 31 manifest hashes are unchanged (only proposal-folder files were written). Do not let the payload be read as asserting that the book's induced-action stress supplies term (b) under the eq:T-def sign.
- **r3:** re-run `make_payload_r3.py`; confirm the extracted N1 pair is your snippet (review-r2.md sha1 `da459051…`), that INS/POST equal your computed values, and that the r2 -> r3 CRLF payload difference is exactly N1 (+6 B). The r2 items below remain as recorded.

- **Re-run the generator.** Confirm that the 9 extracted pairs are exactly your snippets, including the F3 insertion point and the `\neq` / backslash-n disambiguation in F5b.
- **Confirm the hashes.**
  - The review-r1.md sha1 `179dd290…` matches your file.
  - The 9 NEW sha1 values match the diff table.
- **Confirm the sentence joins.** Check that the joins read correctly:
  - F3: "…alone.\nFor \(n_D>0\) … not derived here. With";
  - F5: "…as a first-law term can therefore be written as the sum of an entropy term …, and, for \(c_T\neq0\), with the stress taken from the induced action, a term of the form …".
- **Do not let the payload be read as:**
  - deriving stationarity, ass:EE, G_T = G_A or G_eff;
  - stating that a contact term is an entropy;
  - stating that any edge sector supplies Δ;
  - making any n_D > 0 statement without the Dirac-extension qualifier.
- **Ordinal 187.** The literal full scan is still owed by the separate gatekeeper passes.
