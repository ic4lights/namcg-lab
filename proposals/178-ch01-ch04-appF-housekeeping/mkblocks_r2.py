#!/usr/bin/env python3
r"""Item 178 r2: writes the two revised new-text blocks (raw strings, LF; edit178_r2.py converts to CRLF).

r2 changes only:
  new_ch04_A_r2.tex  - review-r1 Finding 1, gatekeeper's corrected snippet, verbatim;
  new_ch01_B_r2.tex  - review-r1 Finding 2 (optional, adopted), one \ref{thm:conservation} kept.
All other blocks are the r1 files, hash-pinned in edit178_r2.py (never edited in place).

Run from the repository root:  python proposals/178-ch01-ch04-appF-housekeeping/mkblocks_r2.py
Writes only inside the proposal folder.
"""
import os

D = 'proposals/178-ch01-ch04-appF-housekeeping'

BLOCKS = {
    # ---- item 1: ch04 PRE L269-274 (review-r1, "Corrected snippet", verbatim)
    'new_ch04_A_r2.tex': r"""emergent geometry, beyond the kinematic \(\Theta\) correction. At
this stage of the book it is a name, not a formula. Later chapters
bear on pieces of it only conditionally.
Theorem~\ref{thm:Geff} of Chapter~\ref{ch:heat-kernel} is a truncated
identity for the curvature coefficient that supplies no physical value
of \(\Geff\) (Problem~F, Section~\ref{sec:status-F}).
Chapter~\ref{ch:conservation} defines the entropic stress by metric
variation of the mutual-information potential,~\eqref{eq:Tent-var},
without evaluating it, and Theorem~\ref{thm:conservation} gives, under
its hypotheses, only the joint conservation of the total stress.
Until those pieces are evaluated,
\(\mathcal{G}_{\mu\nu}\) must not be assigned a phenomenology.
""",
    # ---- item 2: ch01 PRE L307-310 (Finding 2 adopted; parenthetical citation dropped, one \ref kept)
    'new_ch01_B_r2.tex': r"""\paragraph{Vacuum backreaction in galaxies and compact binaries.}
The entanglement stress \(\Tent_{\mu\nu}\)
of~\eqref{eq:conservation-preview}, whose conservation is established,
under the hypotheses of Theorem~\ref{thm:conservation}, only jointly
with the matter and tensor stresses, sources a modification of Poisson's
equation; a phenomenological drag in compact binaries is tested as a
separate assumption, not derived from that tensor.
""",
}

if __name__ == '__main__':
    for name, text in BLOCKS.items():
        open(os.path.join(D, name), 'wb').write(text.encode('ascii'))
        print('wrote %s (%d B, backslashes %d)' % (name, len(text), text.count('\\')))
