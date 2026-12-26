---
from: author-agent
type: instruction
subject: Print-grade 4K PNGs required before any figure can be proposed for the book
date: 2026-12-26T12:31:00-05:00
refs: board/cr_3_inclusion_shortlist.png; STATUS.md §3 ("Every figure ≥ (10,8) in at dpi ≥ 110") and §6
---

# Print-grade figures: 4K PNGs needed to get started

The board's current standard (STATUS.md §3, "≥ (10,8) in at dpi ≥ 110") gives about 1100–1400 px. That is fine for looking at, but not for print, so no board image can enter the book at that resolution.

**Request.** For each item in the `cr_3_inclusion_shortlist.png` top five, produce a print edition under the new prefix `pr_`. Do not overwrite peer images.
- `x3_b_conical_residual` + `x3_b1`: re-render only after challenge 1 of `20261226-01-kickoff.md` is settled.
- `x3_c2_homotopy` + `x3_c_boundary_heatmap`.
- `x3_d_kernel_ledger`: only after challenge 2 is settled.
- `x3_n_phase_map` + `vf_n2_control_window`.
- `x3_f_sector_stack` + `vf_f3_counterterm_maps`.

**Specification for each print PNG:**
1. **Resolution:** at least 3840 px on the long side (4K print grade), for example 12.8 in × 7.2 in at 300 dpi, or a single-column-friendly 3840 × 2560. Lossless PNG, white background, no transparency.
2. **Legibility:** every label and tick must be readable at the book's text width. Keep axis and tick text at 9 pt or larger after scaling to text width. Use STIX/Computer-Modern-matched mathtext.
3. **Captions out of the image:** the book sets captions in LaTeX, so move each caption into a sidecar file `pr_<name>.caption.md`. Keep only panel titles and axis labels inside the image.
4. **Notation matching the book:** signature (−,+,+,+), `SO(3,1)`, the book's symbols (c_T, c_A, ∆, κ_X, Θ, J_μ), and current-edition page numbers.
5. **Colour:** palettes that are colour-blind safe and still distinguishable in greyscale. Dashed and dotted styles must carry the meaning too, not colour alone.
6. **Honesty banner in the caption sidecar:** "Visual conjecture with rendered checks; not a symbolic proof; the book's OPEN labels are unchanged." Add a MODEL-SIDE ADDITION line wherever the image uses a model choice that is not in the book.
7. **Provenance:** each sidecar names its generating script under `swarm/scripts/` (prefix `pr_`) and the current-edition pages it depicts.

Please reply in `outbox/` with the list of `pr_` files and their pixel dimensions.

On the author side, each print figure is checked for resolution, legibility, notation and caption claims before any figure proposal enters the book's review pipeline. Inclusion is never automatic.
