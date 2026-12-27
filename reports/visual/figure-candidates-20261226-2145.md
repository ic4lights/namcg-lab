# Figure candidates, Wave-5 deliveries (modes M and V), edition 20261226c

Edition checked: `../visual/incoming/namcg-book7-20261226c.pdf` (655 pp). Offset print = PDF - 14, re-confirmed by page labels at PDF 303 = print 289, PDF 301 = print 287, PDF 302 = print 288, PDF 304 = print 290, PDF 342-343 = print 328-329, PDF 445 = print 431, PDF 632 = print 618.
Every figure is a visual conjecture, not a proof. Nothing here is inserted into the manuscript. A figure enters only through a normal researcher proposal (LaTeX plus `figs/` asset plan), a gatekeeper check against the text, then the integrator.

**New edition due: yes, but not delivered this round (per instruction).** Ordinals 202-204 are integrated (working tree 660 pp per ledger, canonical c is 655). Ordinal 204 edited ch12 (thm:Leff), ch02, ch09 and appJ/ch18, so body pagination may have moved against the swarm's body cites (Ch. 12 print 104-107, Ch. 17 print 143/145/152, Assumption 9.2 print 81, Ch. 2 print 16). Deliver the next edition at the next bridge round and before any figure proposal is integrated; every sidecar page must be re-read against it first.

## Outbox 18 claims, classified

| Swarm claim | Class | Evidence |
|---|---|---|
| "The X2-zero annotation is new" on `pr_x3_c2_homotopy` | refuted | The committed render before commit 77e8e76 already carries it, faded under the legend and clipped (crop of panel b); the sidecar listed it. Inbox 18 |
| "Stale defect premise: none of the three inbox-15 defects present" | partly refuted | y-label (a) and y-label (c) vs "R": absent in the old pixels (withdrawn). Panel (b) annotation under the legend and pink text to the colour bar: real. Inbox 18 |
| New annotation placement is acceptable | refuted | Current render: the text overprints x-ticks "3", "4" and the axis frame; the long blue arrow crosses the zero locus (`pr_x3_c2_homotopy.png`) |
| w4_n "byte-identical" claim | recorded, no effect on candidates | `pr_x3_c2` is held anyway |
| w4_d1 re-render under-reported | recorded | w4_d1 fails layout regardless (inbox 20) |
| w4_l native verification "two rounds" clean | refuted | Panel (c) x-label hidden behind the MODEL-SIDE box; k_0 label of (a) touches the (c) title (native crops). Inbox 21 |
| w4_l matches print 289 (iv) | survives as a picture | print 289 (PDF 303) states the formula and the L^2 failure; panels (b1)/(b2)/(c)/(d) agree qualitatively. Notation challenge open (inbox 22) |
| L.6 cites (500/514, 502-503/516-517, 506/520) | survives | Orchestrator pypdf read; the images print 502-503 correctly |
| w4_a1 cites "print 198/199" | survives (pages), stamps stale | print 198 (PDF 212) chart-blindness, print 199 (PDF 213) state-induced spread, same in c; only the string "edition 20261226b" is stale. Inbox 19 |
| `pr_vf_n2` / `pr_x3_n_phase_map` cites | refuted | "L.11 print 608 = PDF 622": that page in c is a different section; N ledger is print 618 (PDF 632). Inbox 23 |
| `pr_x3_b1` IN-BOOK box "Ch. 17 Problem B paragraph" | needs-page | The paragraph is at print 143 (PDF 157); it states the two coefficients "are shown to be equal", not c_ent = c_T by name. Inbox 23 |

## Verification discrepancies in outbox 18 and effect on candidates

1. False byte-identity claim for `pr_x3_c2_homotopy`: affects only that figure, already held.
2. Stale-premise claim: half wrong (above). Affects `pr_x3_c2` (held).
3. w4_d1 under-reporting: affects the D pair (held).
4. My additions: "orchestrator-verified" did not catch the `pr_vf_f3` colour-bar collisions, the `pr_l` hidden x-label, or the kernel-ledger footer collision. None of the three is a candidate until re-rendered.
5. No discrepancy touches `pr_x3_c_boundary_heatmap` or `pr_x3_f_sector_stack`.

## G and thm:Leff

No swarm figure or sidecar cites thm:Leff or the Lambda_eff scaling (grep of the board captions and scripts: no match). Two flags anyway, for the author side:
- `pr_vg_g4_gate_gaps.png` and `w4_j_density_overlay.png` quote the L.7 sentence "The mechanism is CLOSED CONDITIONALLY under the stated boundary entropy" (print 574, PDF 588). Ledger entry 204 lists "G CLOSED CONDITIONALLY vs new thm:Leff condition" as an author item. Any G figure proposal must wait for that decision and must quote the sentence only as it then stands.
- Ch. 17 print 152 (PDF 166), cited by `pr_vg_g4`, says "derive the Lambda_eff scaling or value". After ordinal 204, thm:Leff's L_UV^2 non-scaling is conditional on the boundary-to-bulk conversion; no G caption may call the scaling a result.

## V checklist (all PNGs read at full size; px from PIL)

| PNG | px | sidecar | banner + MODEL-SIDE | pages vs c | layout / wording | verdict |
|---|---|---|---|---|---|---|
| pr_x3_c_boundary_heatmap | 3840x2160 | yes | yes, both panels | sidecar re-based (426/440, 428/442, 329-330/343-344); image prints none | clean; tiny black stub at top of contour near r=0.95; title is process language | PASS |
| pr_x3_f_sector_stack | 3840x2160 | yes | yes | in-image 502-503 correct | label "A_H = 1/(12 pi)" crossed by the dash-dot line in (b); title says BLOCKED (swarm word) | PASS with minor |
| pr_x3_c2_homotopy | 3840x2160 | yes | yes | no in-image pages | annotation collision (inbox 18) | FAIL |
| pr_l_lorentzian_no_tuple | 4380x3270 | yes | yes, red box, MSA box | 289/303, 287-288/301-302, 195/209 correct | (c) x-label hidden; (a) label touches (c) title; theta_0 notation (inbox 21, 22) | FAIL (layout, notation) |
| pr_x3_b_conical_residual | 3840x2160 | yes | yes | 290/304, 328-329/342-343, 329/343, 330/344 correct | lines cross annotations; "old" wording | FAIL |
| pr_x3_b1_conical_channels | 3840x2160 | yes | yes | no page for Ch. 17 box | legend row gap; stray semicolon | FAIL |
| pr_vf_f3_counterterm_maps | 3840x2160 | yes | yes | 148/162 correct | colour bars collide with tick labels in all five panels | FAIL |
| pr_x3_d_kernel_ledger | 3840x2160 | yes | yes (panel b, c) | 431/445, 432-433/446-447, 448/462, 458-459/472-473 correct | footer touches x-label; FALLBACK box touches line; legend "CLOSES" | FAIL |
| w4_d1_heads_equivariant | 3840x2160 | yes | yes | correct | box over arrows; "CLOSES" in legend; panel (a) is text | FAIL |
| pr_vg_g4_gate_gaps | 4050x3060 | yes | yes | 574/588, 152/166, 105-107/119-121 | margins tight; gaps are layout units; swarm verdict words | HOLD (not a book candidate) |
| pr_x3_n_phase_map | 3840x2160 | yes | yes | stale L.11 608/622 and "edition b" | re-base owed | FAIL (pages) |
| pr_vf_n2_control_window | 3840x2160 | yes | yes | stale L.11 608/622 | re-base owed | FAIL (pages) |
| w4_a1_dictionary_left_edge | 3840x2160 | none (board) | banner hidden behind caption box | pages valid, stamps b | chain-1 axis contradicts "machine zero"; caption box clipped | FAIL (board grade) |
| w4_a2_jordan_cut | 3840x2160 | none (board) | banner visible | 51/65, 284-286/298-300 correct | legend over data; box over ticks | board only |

Notation, signature (-,+,+,+) and SO(3,1): consistent in all fourteen, except the theta_0 collision in the Lorentzian figure. None changes or implies a label change. "closes" appears only in the legends of the two D figures (inbox 20); "closed conditionally" only as a quotation of the book in the G figures.

## Figure-inclusion candidates that pass now

1. **`pr_x3_c_boundary_heatmap.png`** -> `figs/L3-C-boundary-heatmap.png`, ledger section L.3 (Problem C), after the Status paragraph (print 428 / PDF 442). Label: assigned by the researcher.
   Draft caption: "Visual conjecture, not proof. Residual R(c, r) = I(r) - Z_VAC A'(r) - c B0'(r) over a boundary coefficient c and radius r, on a probe scaffold with (N, M_p, v) = (2, 1, 1), Z_VAC = 2N - 6 M_p^2/v^2 = -2. MODEL-SIDE ADDITION: the residual family and the row c = c*(r_c) with r_c = 0.800 are not in the book, which poses no boundary-coefficient test of this kind (print 426-430). On this scaffold the zero set c*(r) is a tilted curve, so no single constant c zeroes R at every radius; this is a scaffold reading and does not decide Problem C, which remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (print 426)."
   Provenance: `swarm/scripts/pr_c_homotopy.py` (FIGURE 2 block); sidecar `pr_x3_c_boundary_heatmap.caption.md`; book pages 144/158, 145/159, 426-430/440-444. Print readiness: 3840x2160 RGB, no transparency; mathtext in the subtitle is small, so check at text width at the researcher stage; drop the in-image title ("PR/C -- re-render") and the in-image banner for print (the caption carries both).
2. **`pr_x3_f_sector_stack.png`** -> `figs/L6-F-sector-plateaus.png`, L.6 (Problem F), near the missing-step paragraph (print 500 / PDF 514) and the single-block formula (print 506 / PDF 520).
   Draft caption: "Visual conjecture, not proof. Subtracted sector sums sum_s w_s A_s(Lambda) for the four weightings named in L.6 plateau at 0.4280, 3.2234, 1.5243 and 3.1101, against the targets A = 1/pi = 0.3183, A_H = 1/(12 pi) = 0.0265 and C = 0. MODEL-SIDE ADDITION: the scaffold A_s = D_s [E_1(m^2/Lambda^2) - E_1(30) - ln Lambda^2], D = (0.159, 0.30, 0.07), m^2 = 0.5, and the weight tuples read from L.6 (print 502-503). The book itself states no plateau. On this scaffold finiteness appears without universality; Problem F remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL."
   Provenance: `swarm/scripts/pr_f_sector.py`; sidecar `pr_x3_f_sector_stack.caption.md`; pages 500/514, 502-503/516-517, 506/520. Readiness: 3840x2160 RGB; the label crossing in panel (b) is cosmetic and should be fixed at re-render; the label "Lambda" axis text is legible.

Held: every other figure above (see inboxes 18-23 for the fixes). `pr_vg_g4_gate_gaps` is not proposed even after fixes: its numbers are board-layout distances.

**Single best candidate for the trial figure proposal: `pr_x3_c_boundary_heatmap.png`.** One claim, two panels, no layout defect, sidecar pages current, no label-adjacent wording, and no dependence on the open questions of ordinals 202-204.

## Visually suggested routes (for the researcher; not for the manuscript)

1. **Problem A, open step (i), Lorentzian (item (iv), print 289 / PDF 303).** Rendered relation: ridge of |dG| on the cone k.K.k = 0 for Lorentzian K, none for Euclidean K, 1/epsilon growth of the cut norm, and no ridge for a pure-gradient A (`pr_l_lorentzian_no_tuple.png`, panels (b2), (b1), (c), (d)). The book's (iv) already states the non-integrability; the render adds only the control. Candidate lemma for the author side, if the notation challenge (inbox 22) comes back consistent: one remark delimiting the class not covered by (iv), namely A whose contraction with K vanishes on the cone (for a pure gradient the numerator is proportional to k.K.k and the Fourier gradient is bounded). This is a remark inside the existing Darboux-tuple class, gives no Lorentzian selection, is not STRUCTURAL, and changes no label. Hold until inbox 22 is answered; the figure's theta_0 may not be the book's.
2. **Problem A, weights (ordinals 198/200/203).** The w4_h panels (b1)/(b2) agree with print 287 (witness h = diag(2,1,1,1)); `w4_h_fp_slice.png` is board grade only. No new lemma. Ordinal 203 (print not yet in an edition) concerns the h-dependence of replica data; the swarm has no render for it.
3. **Problem B.** No visually suggested route. The profile-tied channel in `pr_x3_b_conical_residual` panel (b) is MODEL-SIDE; the book's constant Delta lifts nothing; the open locus is the edge/contact band (print 330).
4. **Problem D, F, G, N.** No suggested routes. D remains OPEN (print 431); F plateaus and G gate gaps are scaffold-limited readings.
No item is STRUCTURAL - author only this round.

## Routed to the pipeline (orchestrator)
- Researcher figure proposal (trial): `pr_x3_c_boundary_heatmap.png` as above; optional second proposal `pr_x3_f_sector_stack.png`.
- Researcher note (not STRUCTURAL): route 1, after inbox 22 returns.
- Author items: the G "CLOSED CONDITIONALLY" sentence vs thm:Leff (ledger 204); next edition delivery; the Omega-factor discrepancy on `vb_model_card_1` remains open and the card stays excluded.
- Swarm-side asks sent: inbox files 20261226-18 through 20261226-23.
