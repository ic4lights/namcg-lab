# Proposal 280-corr-O1-problemD-toy, round 1

## Result

This corrects a merged error (PRIOR-CLAIM-ERROR O1, routed by the item-279 review). The paragraph "A finite-N matrix toy for the class relations" (appH PRE L6628-6629, Problem D ledger section) illustrates the two relations of the first-order equivariant class. It used the fields `D_a = e_a - omega_a xi`. Those are the horizontal lifts of a fixed frame. Three statements in it were wrong:

1. **The fields violate the first relation.** They commute with `xi`, but the first relation at L6544 (c,d,a = 1,2,1, Euclidean eta) requires `[S_12, D_1] = -D_2 != 0`. They lack the fibre factor `u_a^b` of the class's coordinate form at L6546.
2. **Torsion was misread.** "T_12^2 = cot theta" is the anholonomy `[e_1,e_2] = -cot theta e_2` of the fixed frame, not torsion of the class. It also contradicted "torsion-free" in the same paragraph.
3. **The local-rotation formula was incomplete.** `[lambda xi, D_a] = -(D_a lambda) xi` lacks the rotation term `lambda^c_a D_c` of the general formula at L6548.

The fix is the equivariant operators, which are the coordinate form of the class with `A_a = 0` and `u` the rotation by `psi`:

- `D_1 = cos psi h_1 - sin psi h_2`
- `D_2 = sin psi h_1 + cos psi h_2`
- `h_a = e_a - omega_a xi`
- `S_12 = xi`

The following identities are exact (sympy, with teeth):

- `[S_12, D_1] = -D_2`, `[S_12, D_2] = D_1` (all (c,d,a)).
- `[D_1, D_2] = -xi`, so `T = 0`, `R_12^12 = -1`, `F = 0`.
- `sum_a [D_a,[D_a,D_b]] = -D_b`, the contracted identity `R_ab^ae = -Ric_b^e` at Ric = 1.
- `D_a` and `xi` are divergence-free in `sin theta dtheta dphi dpsi`, consistent with `t_a = 0`.
- `[lambda xi, D_a] = lambda [xi, D_a] - (D_a lambda) xi = lambda^c_a D_c - (D_a lambda) S_12`.

The item-279 Edit D conclusion still holds and is kept: the commutator is vertical, `-xi` is outside the A-span of the horizontal `D_a`, and the slot is a first-order vertical derivation that is not optional. It now rests on `[D_1,D_2] = -xi` directly. The old equation `[h_1,h_2] = -cot theta h_2 - xi` is kept as a true statement about the fixed-frame lifts `h_a`, with its correct reading (anholonomy, removed by `u`). Nothing is derived toward Problem D. This is a correction with no effect on any coefficient, result or status.

## Target and status

- **Problem D (local Lorentz).** Ledger (appH L5692-5697): Status OPEN, Priority CRITICAL PATH, Completion PROGRAMME CONDITIONAL. Reduced scope: D2 supports only a scope-limited Presentation-B model, and the matrix-derived criterion is unmet.
- **Chapter 17** (ch17 L329-361), "CRITICAL PATH; OPEN". D1 closure requires the omega, A, B and ghost operators and the field content to be specified, and the locked frame to be derived and non-degenerate. Agenda and ledger agree, so there is no discrepancy.
- **Original target (D1):** derive local Lorentz gauge symmetry from the matrix algebra and condensate.
- **This package:** a correction of an illustrative toy paragraph inside the Problem D ledger section. It is neither DERIVED nor PROGRAMME-CONDITIONAL progress on D. It is a PRIOR-CLAIM-ERROR fix (M3 class).
- **Dependencies:** the first-order equivariant class paragraph (appH L6541-6548: relations, coordinate form, local-rotation formula) and the matrix-equation identity `R_ab^ae = -Ric_b^e` (L6554). The item-279 Edit D text (integrated, now inside L6629) must stay correct.

## Source reading

Digest + targeted reads. I read in full:

- CLAUDE.md.
- The item-279 review (O1 re-derivation, findings), its `verify_279.py` (O1 checks) and `editD_new.tex`, and ledger `## 279`.
- appH L6525-6560: the end of the preceding representation paragraph, the whole first-order equivariant class paragraph (relations, coordinate form with fibre factor `u_a^b`, Hermiticity measure and `t_a`, local rotations), the matrix equation, the spectrum, sources and scope.
- The toy paragraph L6628-6629 in full.
- The ledger label of Problem D (L5690-5697) and ch17 L329-361.

Later uses were found by grep, not by a scan.

- "matrix toy" occurs once in chapters.
- `T_{12}{}^2` occurs once (the line being corrected).
- L6668 (ghost vector block) uses "bare frame derivations D_a = e_a" on the two-sphere, but it states its own convention explicitly: "torsion given by the anholonomy of the frame". It does not reference the toy, is internally consistent, and is left unchanged.

No full scan was done, and none is owed (correction package; it changes no definition, assumption, scope statement or status passage).

## Research and reasoning

**Setup.** On the unit sphere:

- coframe `theta^1 = dtheta`, `theta^2 = sin theta dphi`, frame `e_1 = d_theta`, `e_2 = csc theta d_phi`;
- `omega^12 = -cos theta dphi`, so `omega_1 = 0` and `omega_2 = -cot theta`;
- fibre angle `psi`, with `xi = d_psi`.

**Coordinate form (L6546).**
`D_a = u_a^b e_b^mu (d_mu - u_f^g omega_mu^c_g d/du_f^c) + t_a - i A_a`.

For `u = [[cos psi, -sin psi], [sin psi, cos psi]]` and `omega^1_2 = -omega^2_1 = omega^12`, the rate `u_f^g omega^c_g` equals `omega · du_f^c/dpsi` for each entry. So the vertical part is `omega_mu d_psi`, and `D_a = u_a^b h_b` with `h_a = e_a - omega_a xi` (check 1.1). The merged fields are the `h_a`, which drop `u`.

**First relation.** `[xi, h_a] = 0`. The first relation requires `[S_12, D_1] = -D_2`, so the `h_a` fail it for either sign of `S_12` (teeth 0.5, 0.6). For `D_a = u_a^b h_b`, `xi` differentiates only `u`: `[xi, D_1] = -sin psi h_1 - cos psi h_2 = -D_2` and `[xi, D_2] = D_1`. This holds for all (c,d,a) with `S_21 = -S_12` (check 2.1). Non-equivariant variants fail: the opposite rotation sense, the double angle, and a constant rotation (teeth 2.T). `S_12 = -xi` also fails (tooth 2.2), which fixes `S_12 = xi`, as the paragraph already states.

**Second relation.**

- `[D_1, D_2]`: the coefficient-derivative terms give `cot theta D_2` (since `h_2(cos psi) = -cot theta sin psi`, etc.). `(c^2 + s^2)[h_1,h_2] = -cot theta h_2 - xi` contributes the rest, and the `cot theta` parts cancel, leaving `[D_1,D_2] = -xi` exactly (check 3.1).
- Comparing with `-T_ab^c D_c + (1/2) R_ab^cd S_cd + F_ab`: `T = 0`, `F = 0`, and `(1/2)(R_12^12 S_12 + R_12^21 S_21) = R_12^12 xi = -xi` gives `R_12^12 = -1`.
- Consistency checks:
  - `d omega^12 = sin theta dtheta ^ dphi`, which evaluates to +1 on `(e_1,e_2)` (check 3.5; Gauss curvature 1).
  - `sum_a [D_a,[D_a,D_b]] = -D_b` (check 4.1). This is `R_ab^ae D_e = -Ric_b^e D_e` with `Ric = delta`, the sign of the identification at L6554.
  - With the `h_a` the same sum fails (tooth 4.2).

**Torsion reading.** `[h_1,h_2] = -cot theta h_2 - xi` is true (check 0.2) and stays in the text, attributed to the `h_a`. Its `-cot theta h_2` is the frame anholonomy (check 0.1). The class `T` is defined only for operators that satisfy the first relation, and for those `T = 0`. So the toy is torsion-free, as its closing sentence says.

**Hermiticity.** The measure at L6546 is `|det e|^{-1} d^2y dHaar = sin theta dtheta dphi dpsi`.

- `div D_1 = div D_2 = div xi = 0` (check 6.1), consistent with `t_a = (1/2) T_ac^c = 0`.
- Tooth: `div h_1 = cot theta`. The fixed-frame lifts would need a nonzero measure term (check 6.2).

**Local rotations.** For `lambda` on the base, `[lambda xi, D_a] = lambda [xi, D_a] - (D_a lambda) xi`, since the second term comes from `D_a` acting on `lambda`. With `lambda^12 = lambda` and `lambda^c_a = lambda^cd delta_da`, this equals `lambda^c_a D_c - (D_a lambda) S_12`, the general formula of L6548 (checks 5.1, 5.2). For SO(2), `lambda^12 = det(u) lambda_hat^12 = lambda_hat`, so a base function is the correct parameter (check 5.4). The merged form fails for the class operators (tooth 5.3).

**Edit D (item 279) survives.**

- `[D_1,D_2] = -xi != 0` is vertical.
- `det(D_1, D_2, xi) = csc theta != 0`, so these form a pointwise frame, and `-xi` is not in the span of the `D_a` (checks 3.6, 3.7).
- The commutator obeys Leibniz (check 3.8). The slot is a first-order vertical derivation, not of order zero.

The sentence is rephrased only in its first clause: the `csc^2` split described the `h_a`, so it is replaced by the direct `[D_1,D_2] = -xi`. The fact the split carried is kept through the `[h_1,h_2]` equation.

**Unchanged claims re-checked.**

- The fuzzy-sphere spectrum `{l(l+1)}` with multiplicity `2l+1` is exact for N = 2..5 (check 7.1). The other fuzzy-sphere statements are independent of the `D_a` and untouched.
- The closing scope sentence ("compact in base and fibre, Abelian in fibre, torsion-free and two-dimensional ...") is now consistent.

**Literature:** none needed or cited. The bib is unchanged.

## Claim classification

- `D_a = u_a^b h_b` is the coordinate form of the class for this connection: established (exact; check 1.1).
- First relation; `[D_1,D_2] = -xi`; `T = 0`, `R_12^12 = -1`, `F = 0`: established (exact identities).
- Contracted identity `sum_a [D_a,[D_a,D_b]] = -D_b`: established (exact).
- Divergence-free in the class measure (`t_a = 0`): established (exact).
- Local-rotation formula with rotation term: established (exact).
- `[h_1,h_2] = -cot theta h_2 - xi` with the anholonomy reading; the `h_a` violate the first relation: established (exact).
- Slot not optional (Edit D): established (exact), unchanged in content.
- Scope: the toy discharges no assumption. Problem D is unchanged (unresolved step D1 remains).

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`.** One in-line replacement inside PRE line 6629 (the toy paragraph body).

- **OLD:** the 1,122-byte mid-line fragment from "The class data of this connection are \(\mathsf T_{12}{}^2=\cot\theta\)," through "...is not an operator of order zero, is not optional." (file `editO1_old.tex`, byte-exact; occurs exactly once in PRE; sha1 b7799dbd...).
- **Kept:** everything before it on the line (setup: sphere, coframe, frame, `omega^12`) and everything after it, from "At finite \(N\) the derivation part ..." to the status sentence.

NEW (source `editO1_new.tex`; LF converted to CRLF; adds 4 line breaks for one display):

```latex
In the coordinate form of the class, with \(A_a=0\), \(\xi=\partial_\psi\) along the fibre angle \(\psi\), \(u\) the rotation by \(\psi\) and \(h_a=e_a-\omega_a\xi\) the horizontal lifts of the fixed frame, the operators are \(\mathbb D_1=\cos\psi\,h_1-\sin\psi\,h_2\) and \(\mathbb D_2=\sin\psi\,h_1+\cos\psi\,h_2\), and with \(\mathcal S_{12}=\xi\) they satisfy exactly
\[
[\mathcal S_{12},\mathbb D_1]=-\mathbb D_2,\qquad[\mathcal S_{12},\mathbb D_2]=\mathbb D_1,\qquad[\mathbb D_1,\mathbb D_2]=-\xi,
\]
so the class data of this connection are \(\mathsf T=0\), \(\mathsf R_{12}{}^{12}=-1\) (the curvature two-form \(\mathrm d\omega^{12}\) evaluates to \(+1\) on \((e_1,e_2)\)) and \(\mathsf F=0\), and \([\mathbb D^a,[\mathbb D_a,\mathbb D_b]]=-\mathbb D_b\) is the contracted identity with \(\mathsf R_{ab}{}^{ae}=-\mathrm{Ric}_b{}^e\) at unit Ricci curvature. The \(\mathbb D_a\) and \(\xi\) are divergence-free in the measure \(\sin\theta\,\mathrm d\theta\,\mathrm d\varphi\,\mathrm d\psi\), as \(\mathsf t_a=0\) requires, and for every real \(\lambda\) on the base \([\lambda\xi,\mathbb D_a]=\lambda[\xi,\mathbb D_a]-(\mathbb D_a\lambda)\xi\), the local-rotation formula of the class with \(\lambda^{12}=\lambda\). The lifts \(h_a\) of the fixed frame commute with \(\xi\) and so violate the first relation; they satisfy \([h_1,h_2]=-\cot\theta\,h_2-\xi\), in which \(-\cot\theta\,h_2\) is the anholonomy \([e_1,e_2]=-\cot\theta\,e_2\) of the fixed frame and not a torsion, and the fibre factor \(u\) removes it. In the coordinates \([\mathbb D_1,\mathbb D_2]=-\xi\neq0\) is vertical while the \(\mathbb D_a\) are horizontal, so the commutator of two horizontal lifts is not a combination of the \(\mathbb D_a\) with coefficients in \(\mathcal A\) when the curvature is nonzero, and the slot \(\tfrac12\mathsf R_{ab}{}^{cd}\mathcal S_{cd}\) of the class relation, a vertical derivation of first order and not an operator of order zero, is not optional.
```

Notes on the edit:

- No `\ref`, `\label`, `\cite` or equation label is added or removed, and no status sentence is touched. Since there are no references or citations, there are no labels to verify.
- "the coordinate form of the class" and "the local-rotation formula of the class" refer in prose to the class paragraph (L6541-6548) that the toy already calls "the class above".
- `\mathbb D_a` now names the class operators, consistent with the class paragraph. The fixed-frame lifts are renamed `h_a`.
- No stale passages elsewhere (see Source reading).

## Verification scripts

- `verify_280.py` (sympy, exact): 30 PASS checks and 2 NOTE lines. It covers the merged data, the coordinate form, the first relation with non-equivariant teeth, the second relation (T, R, F), the contracted identity, local rotations with the rotation term, Hermiticity with the `h_1` tooth, and the kept fuzzy-sphere spectrum at N = 2..5.
- `make_payload_r1.py`: pins PRE, checks that OLD occurs exactly once at line 6629, does the canonical `replace_once`, computes an independent slice POST, runs the kit guards plus all CTRL positive controls, and runs its own guards (escape survival, backslash count, HTML entity), each with an injected positive control. It also checks the CRLF structure, label count and display balance, and pins content.
- `appH-spliced-r1.tex`: the spliced file. `cert_r1_out.txt`: the out-of-repo certificate.

Reproduction pack (run from the repo root):

```
python scripts/run_capped.py --timeout 300 -- python proposals/280-corr-O1-problemD-toy/verify_280.py
  -> 30 lines "PASS ...", 2 lines "NOTE ...", "ALL CHECKS PASS"; key invariants: 2.1, 3.1 ([D1,D2] = -xi), 4.1, 5.1, 6.1; teeth 0.5, 2.T x3, 3.3, 5.3, 6.2
python scripts/run_capped.py --timeout 300 -- python proposals/280-corr-O1-problemD-toy/make_payload_r1.py
  -> OLD count in PRE = 1; OLD at PRE line 6629; escape-survival NEW OK; CTRL-FIRED escape-survival; CTRL-FIRED backslash-count
     payload guards: CLEAN (x2), every CTRL-* FIRED incl. html-entity, token-count:\mathbb, old-exactly-once
     OLD 1122 B sha1 b7799dbdd8df92d095d51800c63230a5d86f95e0 | NEW 1964 B sha1 fe6f14378dee285b1be034e7f7bb47c483717758
     PRE lines 9274, POST lines 9278 (delta +4)
     PRE   sha1 a4900ec71f1a20d9a126c807bb86fe6356aa33e9  1577525 B
     POST  sha1 b498394c6f3d68a5495500220b8ecb01421519dd  1578367 B  (delta +842 B)
     POST(independent slice) sha1 b498394c6f3d68a5495500220b8ecb01421519dd
     ALL GENERATOR CHECKS PASS
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/280-corr-O1-problemD-toy/appH-spliced-r1.tex --probe "the anholonomy"
  -> rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; Overfull hbox total 0, >2.0pt 0;
     641 pages; git diff --check rc=0 with control FIRED; CERT PASS
```

Overfull scan: 0 boxes in total, 0 above 2pt.

## Decisions Taken

- **Naming.** `\mathbb D_a` is kept for the class operators (the equivariant ones), matching the class paragraph and every later use of `\mathbb D_a` in the section. The fixed-frame lifts become `h_a`. Rejected: introducing `B_a` (the review's sketch name). That would add a third symbol for the same class operators and break the class paragraph's notation.
- **Merged equation `[D_1,D_2] = -cot theta D_2 - xi`.** Kept as a true statement about `h_a`, not deleted. It records where the cot term goes (anholonomy, removed by `u`), and the edit stays a minimal replacement. Rejected: deleting it, which would lose the explanation of the old torsion reading.
- **Edit D clause.** Re-based on `[D_1,D_2] = -xi`, with the rest of the sentence kept verbatim. Rejected: keeping the `csc^2` split for the `D_a`, which would be false for the class operators (tooth 3.3).
- **Added content (contracted identity, Hermiticity).** Each is one clause. They are included because they certify the class membership the toy claims (`t_a = 0`, and the sign `R_ab^ae = -Ric`), and each is exact and tooth-checked. Rejected: a bare substitution without them, which would leave the class-membership claim unverified in the text.

## Milestone assessment

M3 (correction of a materially false merged claim): toy fields violating the class relation they illustrate, plus a torsion misreading and an incomplete rotation formula. No result, coefficient or status depended on them. No breakthrough.

## Status-label recommendation

The current critical-path set (ch17 + ledger) is A, B, C, D1, E, F, G-derived and N. Affected label: Problem D. It is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed

None.

## Remaining open step

For the correction: none. For Problem D (D1), unchanged: derive that the matrix integral selects the first-order equivariant class (with SO(3,1), noncompact fibre and the locked non-degenerate frame) from the microscopic data, and specify the omega, A, B and ghost operators and the field content, as in ch17 L329-361. The toy contributes nothing toward that beyond illustration.

## Special instructions for the gatekeeper

- Re-derive `[D_1,D_2] = -xi` by hand. The coefficient terms give `+cot theta D_2`, which cancels the anholonomy. Also re-derive the first relation, using the sign of `S_12 = xi` against L6544 with Euclidean eta.
- Confirm that `u_a^b` (row a) with `u = R(psi)` matches the coordinate form at L6546, including the sign of the vertical term (check 1.1).
- Confirm that the Edit D content survives (vertical, outside the span, first-order slot) and that the closing "torsion-free" is now consistent.
- Do not assert that the toy derives anything for D1, or that `h_a` "has torsion". The text says anholonomy, not torsion.
- L6668 uses an explicitly different convention (bare frame derivations, torsion = anholonomy). It is out of scope and is not to be harmonized here.
