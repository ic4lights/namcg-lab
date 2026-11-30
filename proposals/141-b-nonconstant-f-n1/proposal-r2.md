# Proposal 141-b-nonconstant-f-n1, round 2

This round is a wording revision of r1 in response to review-r1 (ACCEPT WITH REQUIRED REVISIONS). No mathematics,
number, citation or scope claim changes beyond findings N1-N6. Every r1 section stands as written in
`proposal-r1.md` unless amended below. The r1 files are not overwritten.

## Result

Unchanged from r1. In the Poisson-limit block class Θ^12 = 1/f(x1,x2), Θ^34 = 1/b(x3,x4), at Gaussian order,
using the chart wedge:

- **Radial f = F(r²), any b.** The fixed-state replica and the geometric (boost) modular flow hold without BW or
  Hislop-Longo.
- **Order LUV².** S_D|_{LUV²} = N_tot LUV² A_G(Σ)/(48π), with c_A = N_tot/6 and A_G(Σ) = ∫b². This is
  independent of f, so δf is null at this order. That is an identity of the class, not stationarity.
- **First order in non-radial f.** d_ε S_n[h] = d_ε S_n[h_0], where h_0 is the radial average of h.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Its DERIVED classification is gated on Problem A
(ch17 L670-674).

## Target and status; Source reading

Unchanged from r1, with one addition. Pins were re-hashed live before regeneration:

- appH: `eb0d2f84326dfc5fa09447cdc19d0588d60ee88a` (932248 B)
- bib: `d9b11fc122ffc1ff4c702b828e07f9567934f675` (40285 B)

Both are unchanged since r1. The digest + targeted reads statement is unchanged. Also read: `review-r1.md` in
full, and the `ass:lorentzian` definition site (ch04 L322) for N5.

## Response to review-r1

| Finding | Action |
|---|---|
| **N1 (major, F3)** | Deleted "and the wedge of the preceding paragraph". The opening sentence now reads, verbatim from the review snippet: "Keep the Poisson limit, the Gaussian order, the bosonic sectors with \(n_D=0\), \(\alpha=1\) and the \(\LUV^2\) term with one proper-time limit per operator, but take". The wedge is defined only in the same paragraph ("the wedge \(x^1>0\) of the slice \(x^2=0\)") and in the scope sentence (a chart region, using ass:dictionary). The 139 Weyl-symbol definition is no longer imported. |
| **N2** | The L20 sentence is replaced by the review snippet verbatim: "The cone is carried by the replica, not by \(\Theta\) as in the family \(f=\lvert z\rvert^{n-1}\), and \(\ln\rho\) carries no flux through \(\Sigma\), unlike the smooth first-order cone, so the coefficient \(c_A^{\mathrm{sm}}\) and the tip term of the replica built from the matrix algebra do not arise." |
| **N3** | Changed to "for constant \(F\) and \(b\) it is the Bisognano--Wichmann statement of the preceding paragraph." The gatekeeper is right: with nonconstant b, Poincaré covariance along Σ fails. |
| **N4** | Correction of the r1 "Note on files": `bib-insert-crlf-r1.bib` (aa03d520…) is **not** a stale artifact. It is a live output of `make_payload_r1.py`, the CRLF form of the two entries, with POST bib = PRE + CRLF + that file. My r1 attempt to remove its write line did not match, so the line stayed, and my note was wrong. In r2 this output is deliberate. `make_payload_r2.py` writes `bib-insert-crlf-r2.bib` and asserts `POST bib == PRE bib + CRLF + bib-insert-crlf-r2.bib` (same sha1 aa03d520…, 655 B). **Integration rule:** the integrator applies the regenerated POST bib `b46df27c…` from the generator run on the live PRE. Neither loose `.bib` file is authoritative on its own. |
| **N5 (optional)** | Taken; see Decisions Taken. The scope sentence now ends: "profiles even in \(x^2\), for nonradial profiles first order in \(\varepsilon\), and, for the boost and its Killing flow, the Lorentzian section of Assumption~\ref{ass:lorentzian}." The label exists (ch04 L322), and the cert shows no undefined references. |
| **N6** | `sym_block_r2.out` re-saved from the unchanged `sym_block_r1.py` (075e1707…), with the S1 diagnostic line included. It contains the S1 Jacobi-components line, 14 PASS lines and `ALL SYMBOLIC CHECKS PASS`. |

No other finding was raised. The adversary tests F1-F7 are as answered in r1; F3 is now fully met by N1.

## Proposed changes

**File `chapters/appH-microscopic-proofs.tex`.** Insert `insert-r2.tex` (sha1
`36d747e583b252c9c603c10d2e66720f0cf622ee`, 7112 bytes, CRLF, ASCII) immediately before the unique line beginning
`\paragraph{Nearest published statements and the reduced-action charge mechanism` (PRE L617, count 1, preceded by
a CRLF blank line). This is the same anchor as r1. Nothing existing is replaced. The heading and the closer are
unchanged: "...or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL."

The r1 → r2 diff is exactly the four replacements N1, N2, N3 and N5, made by `build_r2.py`, each asserted to
match once.

**File `bib/namcg.bib`.** The KabatStrassler1994 and Sewell1982 entries are unchanged from r1 (source
`bib-insert-r1.bib`). POST bib is `b46df27c…`.

**Labels referenced:** ass:dictionary, ass:emergent-op, ass:EE and (new in r2) ass:lorentzian. All resolve. No
new labels.

## Verification scripts (reproduction pack)

Run from the repo root.

| Command | Expected invariant output |
|---|---|
| `python proposals/141-b-nonconstant-f-n1/build_r2.py` (b6e86244…) | `payload_src_r2.tex written, 4 replacements, bytes=7083`; `make_payload_r2.py written` |
| `python proposals/141-b-nonconstant-f-n1/make_payload_r2.py eb0d2f84326dfc5fa09447cdc19d0588d60ee88a d9b11fc122ffc1ff4c702b828e07f9567934f675` (728dca51…) | the lines below (saved: `make_payload_r2.out`) |
| `python proposals/141-b-nonconstant-f-n1/sym_block_r1.py` | `sym_block_r2.out`: S1 line, 14 PASS, `ALL SYMBOLIC CHECKS PASS` |
| lattice scripts | unchanged from r1; outputs `lattice_angular_r1.out`, `lattice_sweep_r1.out` and `lattice_d12_r1.out` stand |

```
PRE appH sha1=eb0d2f84326dfc5fa09447cdc19d0588d60ee88a bytes=932248
PRE bib  sha1=d9b11fc122ffc1ff4c702b828e07f9567934f675 bytes=40285
payload guards: CLEAN            (19 kit CTRL-FIRED + CTRL-FIRED hard-number; 0 DEAD)
bib guards: CLEAN x2             (12 BCTRL-FIRED)
BIB CRLF form (generator output) sha1=aa03d520a1d859377a4466421f0a5fc12ddc13b0 bytes=655 == POST bib minus PRE minus CRLF
INS  sha1=36d747e583b252c9c603c10d2e66720f0cf622ee bytes=7112
POST appH sha1=1347f17952b6606d387c38a0a94a903e03775eba bytes=939360 (PRE+INS=939360) anchor line PRE L617 -> POST L646
POST bib  sha1=b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 bytes=40942
SLICE-CHECK OK
```

CERT (`cert_r2.out`) was produced by `python scripts/payload_kit.py cert <scratch outside repo>
chapters/appH-microscopic-proofs.tex=proposals/141-b-nonconstant-f-n1/appH-spliced-r2.tex
bib/namcg.bib=proposals/141-b-nonconstant-f-n1/namcg-spliced-r2.bib --probe "Modular flow of the block class with
nonconstant" --probe "Lorentzian section of Assumption"`:

```
1347f17952b6606d387c38a0a94a903e03775eba chapters/appH-microscopic-proofs.tex (939360 B)
b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 bib/namcg.bib (40942 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'Modular flow of the block class with nonconstant': 1 ; probe 'Lorentzian section of Assumption': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

**PRE drift.** If anything lands first, re-run the generator without the pin arguments. INS must remain
`36d747e5…`; POST is then recomputed.

## Decisions Taken

- **N5 taken.** Of the payload's claims, the boost Killing field and the modular flow as the flow of ξ are read
  in the Lorentzian section, which is the retained signature of ass:lorentzian (Problem E). Naming it in the
  scope sentence costs one clause and makes the class's premises complete. The Euclidean statements
  (ρ_D ∝ e^{-2πK}, the replica, c_A and Lemma 2) do not use it, and the clause is scoped to "the boost and its
  Killing flow" so that it does not over-restrict them. Rejected: leaving it implicit, as the 139 paragraph
  does. That is not wrong, but it is less explicit about a critical-path premise.
- All other r1 decisions stand.

## Milestone assessment

Routine (unchanged).

## Status-label recommendation

None. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

Unchanged from r1. The forked-avenue ranking is amended to match review-r1's order, which I accept: both top
items are positive-aimed, and the log-term computation has all of its inputs on the page now.

1. The LUV⁰/log term in the radial class, the first order at which δf is not null.
2. Rotation-invariant non-block Θ classes containing the δρ = 0 tensor directions, a direct route to c_A − c_T.
3. Dirac fields in the radial class.
4. A dictionary-free, rotation-covariant cut from Problem A, to which Lemmas 1-2 would transfer.
5. Exact-level radial profiles. These are serialised behind B.relational-wedge.
6. O(ε²) relative-entropy work, last.

## Special instructions for the gatekeeper

- Verify that the r1 → r2 payload diff is exactly the four `build_r2.py` replacements: N1, N2, N3 and N5.
- Re-check that "Assumption~\ref{ass:lorentzian}" resolves (cert: 0 undefined references) and that the N5 clause
  scopes only the Lorentzian reading.
- The integrator applies POST bib `b46df27c…` and POST appH `1347f179…`, both regenerated against the live PRE.
