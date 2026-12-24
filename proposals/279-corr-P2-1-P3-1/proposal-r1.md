# Proposal 279-corr-P2-1-P3-1, round 1

## Result

This package corrects two sets of merged sentences in `chapters/appH-microscopic-proofs.tex`. Each is false as written. The fixes are four in-line REPLACEMENT edits (A, B, C, D). No equation, label, citation or status line changes.

- **P2-1 (Problem B, the paragraphs of items 236/237, PRE L4331-4372).** These paragraphs say the one-loop operator "is the Friedrichs extension of the doubled-coefficient form ... not one self-adjoint extension among many". They apply this to "the scalar and Dirac sectors' transmission data" and to "the scalar and Dirac sectors with the recorded gluings".
  - For the Dirac sectors this is false at the apex. The merged Dirac chain takes the **less singular** extension of the first-order operator at the apex/Sigma. That is L3861, L3925-3932, L4048, L4093-4110, L4264 and the fermion-replica paragraph at L4778.
  - That domain is not the componentwise-regular (Friedrichs) one. Per block the relative traces are a^2 against a^2-|a|. Summed over twists this gives (n^2-1)/(12n) against a parity-dependent, non-analytic extra sum of |a_k|, which `verify_279.py` re-checks for n=1..8.
  - The representation-theorem argument of the "forced" paragraph (L4352) applies to a closed semi-bounded form. It therefore selects the scalar operator and not the Dirac one.
  - Edits A, B and C restrict the Friedrichs statements to the scalar sector. They also record that the Dirac sectors take the less singular extension at the apex. The ray statements (tau=1, sigma=0; the Dirac monodromy (-1)^{n+1}) are kept unchanged.
- **P3-1 (Problem D, finite-N matrix toy, PRE L6622).** The text says "the commutator of two first-order operators is not itself first-order when the curvature is nonzero, and the zeroth-order slot ½R S of the class relation is not optional". Both halves are false read literally.
  - [D_1,D_2] = -cot(theta) D_2 - xi is a vector field. It obeys Leibniz exactly (sympy).
  - S_12 = xi is a derivation of first order, not an operator of order zero. The order-zero slot of the class relation is F_ab.
  - The inference was also weak. The coordinate xi-component -csc^2(theta) is not by itself the obstruction, because D_2 carries a xi-component cot(theta). The split is -csc^2 = -cot^2 (carried by -cot(theta) D_2) + (-1) (the vertical remainder -xi).
  - Edit D states the correct reason: the remainder -xi is vertical and the D_a are horizontal and pointwise independent. So [D_1,D_2] is not an A-combination of the D_a, and the curvature slot, a vertical first-order derivation, is not optional. The displayed facts [D_1,D_2] = -cot D_2 - xi and the csc^2 component are kept.
- **Observation O1 (found while re-deriving P3-1; not edited here, routed).** The toy fields D_a = e_a - omega_a xi commute with xi. They therefore violate the first class relation [S_12, D_1] = -D_2 (Euclidean eta).
  - The "class data" T_12^2 = cot(theta) is the anholonomy of the frame section. It is not the torsion, which contradicts "torsion-free" later in the same paragraph.
  - The equivariant fields B_1 = cos(psi) D_1 - sin(psi) D_2 and B_2 = sin(psi) D_1 + cos(psi) D_2 do satisfy [xi,B_1] = -B_2 and [xi,B_2] = B_1, with [B_1,B_2] = -xi exactly: T = 0 and the curvature slot only. All of this is verified in `verify_279.py` (O1.a-O1.d, with a tooth).
  - This is a third merged inconsistency in the same toy. It needs a slightly larger rewrite (it replaces an existing equation), so it is routed as a follow-up rather than folded in. Edit D's wording stays correct under that follow-up, because [B_1,B_2] = -xi is also outside the span of the B_a.

## Target and status

- **Problem B** (`sec:status-B`, PRE L2200-2204): `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` Original target: fixed-volume tensor-block stationarity from the matrix-derived entanglement equilibrium. The edited paragraphs close with "Problem~B remains open and PROGRAMME CONDITIONAL." Those closers are unchanged.
- **Problem D** (`sec:status-D`, PRE L5683-5687): `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` Original target (D1): local SO(3,1) derived from the matrix algebra. The toy paragraph closes with "the status recorded for Problem~D above is unchanged." That closer is unchanged.
- Chapter 17 full-GR / matrix-derived criterion: A, B, C, D1, E, F, G-derived and N are all OPEN / CRITICAL PATH in the ledger. I found no discrepancy between the ledger lines and CLAUDE.md for B and D.
- Classification of this package: a correction. Nothing is DERIVED for a target, and nothing changes status.

## Source reading

Digest + targeted reads. I did not consult the digest; every anchor was checked against the live tree, pinned at PRE sha1 `dc4dce85d140b6cbee2a3178dbc3cf8fd592332a`, 1,576,724 B. I read the following in full:
- appH L4279-4300 (interface-deformed cone operator setting, "apex" usage);
- L4320-4400 (items 236/237 paragraphs and the connection-sector paragraph that inherits the setting);
- L3920-3932 (the extension, Friedrichs vs less singular);
- L4040-4052 (a^2 vs a^2-|a|);
- L4255-4268 (less singular domain, scale invariance);
- L4778-4782 (fermion replica gluing);
- L6525-6622 (the first-order equivariant class and its relations, D_a coordinate form, the toy).

I also read gatekeeper attestations `scratch/gk278/scan-attestation-2-of-5.md` (P2-1) and `-3-of-5.md` (P3-1), and MILESTONE.md. I grepped "Friedrichs" across `chapters/*.tex` to find all other sentences applying Friedrichs to the Dirac sector; there are none besides edits A-C. There are no unreadable files. This is not a full scan.

## Research and reasoning

### P2-1

**Setting.** Flat cone of angle 2πn, ds^2 = dr^2 + r^2 dχ^2, apex r = 0 (L4282-4284, "apex" used at L4313).

**What PRE L4336-4338 and L4345-4346 assert.**
- The one-loop operator is the Friedrichs extension of the doubled-coefficient form.
- The statements are for the scalar and Dirac sectors with the Friedrichs extension.
- PRE L4365-4366 restates the scope as "the scalar and Dirac sectors' transmission data". This is in the paragraph whose argument is the representation theorem for closed semi-bounded forms.

**What the merged Dirac chain uses.**
- The fermion-replica paragraph (L4778) fixes the less singular self-adjoint extension of the first-order operator γ^μD_μ, whose square is O_f. It shows that this extension, not the componentwise-regular domain, gives an analytic Tr ρ^n: Σa_k^2 = (n^2-1)/(12n) against Σ|a_k| = n/4 or (n^2-1)/(4n).
- L3925 states the less singular domain differs from the Friedrichs one. Unlike the Friedrichs domain, it is not invariant under non-conformal linear maps.
- L4048 gives per-block values a^2 against a^2-|a|.
- L4264 uses that the less singular extension keeps r^{-|a|}.
- So "the one-loop operator is the Friedrichs extension" read for the Dirac sectors at the apex contradicts merged text. It would change the Dirac area coefficient by the extra Σ|a_k| term.

**Where the argument holds.** The representation-theorem argument of L4352-4362 needs a closed semi-bounded form. That is the scalar (and, via L4389, the connection-component) Hessian. The selection statement is therefore valid for the scalar sector. The ray statements are unaffected:
- continuity across rays, which the first paragraph already asserts for the field generically;
- τ=1, σ=0 in the scalar dictionary;
- the Dirac monodromy (-1)^{n+1}.

**Smallest correction.**
- Edit A: the Friedrichs sentence becomes scalar, and one sentence records the Dirac apex extension.
- Edit B: the scope sentence names the extension per sector.
- Edit C: the scope of the "forced" paragraph is restricted to the scalar sector, with the Dirac apex extension recorded and the statement that the argument does not select it.

I chose the scalar restriction over the gatekeeper's alternative ("at the rays; ..."). For a first-order Dirac operator, "the Friedrichs extension of the doubled-coefficient form" has no meaning without further specification; it would need the square. So qualifying it "at the rays" would still attach the term to the Dirac sector.

**Phrase checks.**
- "for nonzero twist" is needed: at a = 0 (the k = 0 block for odd n) the two domains coincide.
- The scalar-sector statement is all the connection-sector paragraph (L4374ff.) inherits through "the argument of the paragraph on the Friedrichs extension". It applies that argument per eigencomponent of a bosonic field, so nothing downstream loses support.

### P3-1

**Definitions (L6535-6538 and L6622).**
- 𝒜 is a commutative algebra, acting as functions on Z.
- 𝒮_cd are anti-Hermitian derivations of 𝒜 (vertical vector fields).
- The class relations are [𝒮_cd, D_a] = η_ad D_c - η_ac D_d and [D_a, D_b] = -T_ab^c D_c + ½R_ab^cd 𝒮_cd + F_ab, with coefficients in 𝒜.
- The toy has S_12 = ξ and D_a = e_a - ω_a ξ, where ω_1 = 0 and ω_2 = -cot θ.

**Derivation.**
- D_1 = ∂_θ and D_2 = cscθ ∂_φ + cotθ ξ.
- Hence [D_1,D_2] = -cscθ cotθ ∂_φ - csc^2θ ξ = -cotθ D_2 + (cot^2θ - csc^2θ) ξ = -cotθ D_2 - ξ.
- The commutator of two vector fields is a vector field, which is a derivation of first order. The sentence "is not itself first-order" is therefore false.
- ½R_12^cd 𝒮_cd = R_12^12 𝒮_12 = -ξ is the slot. It is a function times a derivation, so it is first order. "zeroth-order slot" is false; the zeroth-order slot is F_ab.
- The true content: D_1, D_2, ξ form a pointwise frame of TZ (det = cscθ ≠ 0). So -ξ is not a C^∞-combination of the D_a, and [D_1,D_2] = aD_1 + bD_2 has no solution.
- The teeth: with ω = 0 the commutator lies in the span (a = 0, b = -cot θ), and a sign-flipped target is rejected.
- The coordinate ξ-component -csc^2θ is kept as a true statement. It is split explicitly, since -cot^2θ of it is carried by -cotθ D_2.

**Observation O1.**
- [ξ, D_a] = 0, whereas the first class relation with c=1, d=2, a=1 (Euclidean η) requires [S_12, D_1] = -D_2 ≠ 0.
- The equivariant B_a satisfy both relations, with T = 0 and [B_1,B_2] = -ξ. The opposite rotation sense fails, which is the tooth.
- Consequence: the toy's stated T_12^2 = cot θ is frame anholonomy. This is a pre-existing defect of the same paragraph, not introduced or worsened here, and it is routed (see "Remaining open step").

### Literature

None is needed. Every value is an elementary computation or is quoted from merged appH text and re-checked.

## Claim classification

| Claim | Class |
|---|---|
| [D_1,D_2] = -cotθ D_2 - ξ; ξ-component -csc^2θ = -cot^2θ + (-1) | established (exact, sympy) |
| [D_1,D_2] and S_12 = ξ are first-order derivations (old sentence false) | established |
| -ξ ∉ 𝒜-span of D_a; slot not optional when curvature ≠ 0 | established (pointwise frame) |
| Dirac sectors at the apex take the less singular extension, not Friedrichs/componentwise-regular | established in merged text (L3925, L4048, L4778); arithmetic re-checked |
| Representation-theorem selection applies to the scalar sector | established (closed semi-bounded form, L4352-4362) |
| O1: toy D_a violate the first class relation; equivariant B_a give T = 0, [B_1,B_2] = -ξ | established (exact); not edited |

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex`, PRE sha1 `dc4dce85d140b6cbee2a3178dbc3cf8fd592332a`, 1,576,724 B. These are in-line replacements, applied via `pk.replace_once`. Each OLD occurs exactly once in PRE, and each is checked at its line. The fragment sources are in the proposal folder (`editX_old.tex` / `editX_new.tex`, LF, converted to CRLF by the generator).

**Edit A (PRE L4336-4338; three lines become six).** Before:
```latex
continuous across each ray, and the doubled coefficients enter as a bounded jumping potential. The
one-loop operator is the Friedrichs extension of the doubled-coefficient form, so the normal
derivative is completed continuously. In the dictionary of the interface-deformed cone operator
```
After:
```latex
continuous across each ray, and the doubled coefficients enter as a bounded jumping potential. In
the scalar sector the one-loop operator is the Friedrichs extension of the doubled-coefficient
form, so the normal derivative is completed continuously. The Dirac operator is of first order,
and at the apex \(r=0\) it is the less singular extension of the paragraph on fermion replica
gluing, whose domain differs from the componentwise-regular one for nonzero twist. In the
dictionary of the interface-deformed cone operator
```

**Edit B (PRE L4345-4346; two lines become three).** Before:
```latex
for the flat cone of angle \(2\pi n\), the scalar and Dirac sectors with the recorded gluings, the
uniform transmission data, and the Friedrichs extension of the doubled-coefficient form. They do
```
After:
```latex
for the flat cone of angle \(2\pi n\), the scalar and Dirac sectors with the recorded gluings, the
uniform transmission data, the Friedrichs extension of the doubled-coefficient form in the scalar
sector, and the less singular extension at the apex in the Dirac sectors. They do
```

**Edit C (PRE L4365-4366; two lines become five).** Before:
```latex
recorded doubling structure, the bounded jumping coefficient, and the scalar and
Dirac sectors' transmission data with the recorded gluings. They do not treat
```
After:
```latex
recorded doubling structure, the bounded jumping coefficient, and the scalar
sector's transmission data with the recorded gluings. The Dirac operator is of
first order and takes at the apex the less singular extension of the paragraph
on fermion replica gluing, which is not the Friedrichs extension, so the
argument above does not select it. They do not treat
```

**Edit D (PRE L6622, within the line).** Before:
```latex
the vertical part of \([\mathbb D_1,\mathbb D_2]\) alone is \(-\csc^2\theta\,\xi\neq0\), so the commutator of two first-order operators is not itself first-order when the curvature is nonzero, and the zeroth-order slot \(\tfrac12\mathsf R_{ab}{}^{cd}\mathcal S_{cd}\) of the class relation is not optional.
```
After:
```latex
in the coordinates the \(\xi\)-component of \([\mathbb D_1,\mathbb D_2]\) is \(-\csc^2\theta\), of which \(-\cot^2\theta\) is carried by \(-\cot\theta\,\mathbb D_2\), and the remainder \(-\xi\neq0\) is vertical while the \(\mathbb D_a\) are horizontal, so the commutator of two horizontal lifts is not a combination of the \(\mathbb D_a\) with coefficients in \(\mathcal A\) when the curvature is nonzero, and the slot \(\tfrac12\mathsf R_{ab}{}^{cd}\mathcal S_{cd}\) of the class relation, a vertical derivation of first order and not an operator of order zero, is not optional.
```
The text before Edit D ends "...for every real \(\lambda\) on the base:" and stays, so the colon now introduces the corrected clause. Everything else on L6622 is kept byte-for-byte.

**What stays.**
- Every equation, including [D_1,D_2] = -cot D_2 - ξ, the csc^2 statement and the τ=1, σ=0 dictionary.
- Every "Problem~B remains open..." and "Problem~D ... unchanged" closer.
- L4357 "not one self-adjoint extension among many", now scoped to the scalar sector by Edit C.
- No `\ref`, `\label` or `\cite` is added. "Paragraph on fermion replica gluing" is a prose reference to the existing paragraph at L4778, in the same style as L3861.

**Stale passages elsewhere.** A grep of "Friedrichs" in `chapters/*.tex` finds no other sentence applying it to the Dirac sector; L3925, L3931 and L4544 already distinguish the two or are scalar-only. A grep of "zeroth-order slot" and "class relation" finds only L6622.

## Verification scripts

- `verify_279.py` (sha1 `a3de68a2...`) runs 44 PASS lines and ends `ALL CHECKS PASS`.
  - P3.1-P3.9 cover: the commutator; the csc^2 split; Leibniz for [D_1,D_2] and ξ; that the curvature term is not in the span; R_12^12 = -1; [λξ, D_a] = -(D_aλ)ξ.
  - The teeth are P3.T1 (an order-zero multiplication fails Leibniz), P3.T2 (with ω=0 the commutator is in the span), P3.T3 (a sign-flipped target is rejected) and P2.T1.
  - O1.a-O1.d include the opposite-rotation tooth O1.T.
  - P2.1-P2.3 check, for n=1..8, Σa_k^2 = (n^2-1)/(12n) and the parity formula for Σ|a_k| ≠ 0 at n ≥ 2.
- `make_payload_r1.py` (sha1 `679e8f69...`) does the following:
  - pins PRE;
  - for each edit: checks OLD count == 1 and its line (4336/4345/4365/6622); checks escape survival source to bytes, with a positive control (form-feed eating, or an injected lost `\rho` for fragments without a letter command); runs `pk.check_payload` guards on the full replaced lines (for D, the whole new L6622) with every kit positive control, plus an HTML-entity guard and an `old-exactly-once` control;
  - builds POST by sequential `replace_once`, plus an independent POST rebuilt by slicing PRE;
  - asserts CRLF-only, the label count unchanged and the content pins.
- `cert_r1_out.txt` is the out-of-repo compile certificate.

**Reproduction pack** (from the repo root):
```
python proposals/279-corr-P2-1-P3-1/verify_279.py        # expect 44 PASS, last line: ALL CHECKS PASS
python proposals/279-corr-P2-1-P3-1/make_payload_r1.py    # expect 89 CTRL-FIRED, 0 CTRL-DEAD, 4x "payload guards: CLEAN"
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/279-corr-P2-1-P3-1/appH-spliced-r1.tex --probe "commutator of two horizontal lifts" --probe "componentwise-regular one for nonzero twist"
```

Expected generator lines:
```
edit A: OLD 291 B sha1 1e4a282fe37a7222247eac821f4528c2b2888669 | NEW 530 B sha1 3e93c5ceec0718b413e90d092d0b5de6e95d0af3
edit B: OLD 198 B sha1 00ece1d480f557f75d3929a5226b52439e39b78f | NEW 282 B sha1 1f432f75666d685c2a920b85f8db01d11616a67b
edit C: OLD 161 B sha1 49c91f2186f0dc3c00562d615e8c48642639c830 | NEW 366 B sha1 fc30a891542b21407934ce05270285c2426c6ea5
edit D: OLD 306 B sha1 4f9ea3458cccae6bb1fef2e8c524bb0cc3de637d | NEW 579 B sha1 4f6cda565bfba65d64fdb6abc3b9392e5ac7c4b1
PRE lines 9267, POST lines 9274 (delta +7)
PRE   sha1 dc4dce85d140b6cbee2a3178dbc3cf8fd592332a  1576724 B
POST  sha1 a4900ec71f1a20d9a126c807bb86fe6356aa33e9  1577525 B  (delta +801 B)
POST(independent slice) sha1 a4900ec71f1a20d9a126c807bb86fe6356aa33e9
ALL GENERATOR CHECKS PASS
```

Certificate (`cert_r1_out.txt`):
```
a4900ec71f1a20d9a126c807bb86fe6356aa33e9 chapters/appH-microscopic-proofs.tex (1577525 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'commutator of two horizontal lifts': 1
probe 'componentwise-regular one for nonzero twist': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

## Decisions Taken

1. **P2-1 route: restrict to the scalar sector rather than add "at the rays".** The term "Friedrichs extension of the doubled-coefficient form" is the representation-theorem object of a semi-bounded form. It does not apply to the first-order Dirac operator, so attaching it to the Dirac sector even "at the rays" would keep an ill-posed statement. The rejected alternatives were:
   - the gatekeeper's "at the rays" insertion (rejected for that reason);
   - deleting the Dirac sector from the setting altogether, which would lose the merged monodromy statement the paragraph correctly records.
2. **Edit three P2-1 sentences (A, B, C), not one.** All three carry the same false scope, and fixing only L4357's paragraph would leave L4337/L4346 contradicting L4778.
3. **Edit D also replaces "zeroth-order slot".** ½R S is a function times a derivation, so it is first order. The order-zero slot of the class relation is F_ab. The task asked whether this wording must change; it must.
4. **Keep the csc^2 statement with its split, rather than delete it.** It is true, and deleting it would remove a merged formula. What was invalid was the inference drawn from it.
5. **O1 is routed, not folded in.** Fixing it replaces the toy's commutator equation and its class data with the equivariant B_a. That is a change of a merged equation beyond the two dispatched sentences, so it needs its own package. The verification for that package (O1.a-O1.d) is already in `verify_279.py`.

## Milestone assessment

**M3 (proposed; the gatekeeper decides).** Merged claims are false as written:
- the Friedrichs selection asserted for the Dirac sectors, which contradicts the merged Dirac chain at the apex and would change the Dirac coefficient by Σ|a_k|;
- "commutator of two first-order operators is not first-order" and "zeroth-order slot".

The impact on derivations is nil. No result, coefficient or status in the B or D chains depended on the false readings: the Dirac chain already used the less singular extension, and the toy's conclusion that the slot is not optional survives. If the gatekeeper classes these as "corrections to non-load-bearing text", the item is routine. O1, once fixed, would be a further M3-class correction to the same toy.

## Status-label recommendation

Current critical-path set (Chapter 17 plus the ledger): A, B, C, D1, E, F, G-derived and N, all OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. Affected labels: none. B and D stay unchanged.

## Author decision needed

none

## Remaining open step

- **Follow-up (O1, routed as CORR.279-O1.toy-class-relation-1).** In appH L6622 (POST line number after this splice):
  - replace the toy's D_a = e_a - ω_a ξ with the equivariant B_a (rotation by ψ);
  - restate the class data as T = 0 and R_12^12 = -1, with [B_1,B_2] = -ξ;
  - state [S_12, B_a] per the first relation;
  - adjust [λξ, ·], since for equivariant fields [λξ, B_a] = λ[ξ,B_a] - (B_aλ)ξ.

  Verification is in `verify_279.py` O1.*.
- Problems B and D: unchanged. These are the missing steps recorded in their ledger entries; nothing here narrows them.

## Special instructions for the gatekeeper

- Re-derive [D_1,D_2] by hand: D_2 = cscθ ∂_φ + cotθ ∂_ψ, and ∂_θ(cotθ) = -csc^2θ.
- Confirm that "a vertical derivation of first order" is the correct reading of 𝒮_cd per L6536 ("anti-Hermitian derivations of 𝒜").
- Confirm from L3925, L4048 and L4778 that the merged Dirac chain uses the less singular, non-Friedrichs domain at the apex.
- Check that Edit A's phrase "for nonzero twist" is not over-narrow. At a = 0 the domains coincide, and the k = 0 block exists for odd n.
- Do not read Edit C as a new claim about Dirac transmission at the rays. The only claims are that the Dirac apex extension is the less singular one and that the representation-theorem argument does not select it.
- O1 is reported, not fixed. Please confirm or refute it independently: [ξ, D_1] = 0 against the first class relation.
- Off-default check: `verify_279.py` P2 runs n=1..8. P3.T2 sets ω=0 and must put the commutator in the span.
