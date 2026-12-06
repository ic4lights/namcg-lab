#!/usr/bin/env python3
r"""Item 178 r1: writes the old/new source blocks (raw strings, LF; edit178_r1.py converts to CRLF).

Run from the repository root:  python proposals/178-ch01-ch04-appF-housekeeping/mkblocks_r1.py
Writes only inside the proposal folder.
"""
import os

D = 'proposals/178-ch01-ch04-appF-housekeeping'

BLOCKS = {
    # ---- item 1: ch04 L269-274
    'old_ch04_A_r1.tex': r"""emergent geometry, beyond the kinematic \(\Theta\) correction. At
this stage of the book it is a name, not a formula. Chapters~8
and~11 compute pieces of it: the Einstein--Hilbert term from the
heat kernel, and the entropic stress tensor from mutual information.
Until those calculations exist, \(\mathcal{G}_{\mu\nu}\) must not be
assigned a phenomenology.
""",
    'new_ch04_A_r1.tex': r"""emergent geometry, beyond the kinematic \(\Theta\) correction. At
this stage of the book it is a name, not a formula. Later chapters
bear on pieces of it only conditionally.
Theorem~\ref{thm:Geff} of Chapter~\ref{ch:heat-kernel} is a truncated
identity for the curvature coefficient that supplies no physical value
of \(\Geff\) (Problem~F, Section~\ref{sec:status-F}).
Theorem~\ref{thm:conservation} of Chapter~\ref{ch:conservation} gives,
under its hypotheses, only the joint conservation of the total stress;
it does not determine the form of the entropic stress built from
mutual information. Until those pieces are evaluated,
\(\mathcal{G}_{\mu\nu}\) must not be assigned a phenomenology.
""",
    # ---- item 4: ch01 L268
    'old_ch01_E_r1.tex': r"""remains open (Problem~\ref{sec:status-B}).
""",
    'new_ch01_E_r1.tex': r"""remains open (Problem~B, Section~\ref{sec:status-B}).
""",
    # ---- item 4 (same defect, same file): ch01 L279-280
    'old_ch01_I_r1.tex': r"""remains open in Problem~\ref{sec:status-I}. If the reader treats the
Python drag as the theory, the book has failed.
""",
    'new_ch01_I_r1.tex': r"""remains open in Problem~I (Section~\ref{sec:status-I}). If the reader
treats the Python drag as the theory, the book has failed.
""",
    # ---- item 2: ch01 L307-310
    'old_ch01_B_r1.tex': r"""\paragraph{Vacuum backreaction in galaxies and compact binaries.}
The same conserved extra tensor sources a modification of Poisson's
equation; a phenomenological drag in compact binaries is tested as a
separate assumption, not derived from that tensor.
""",
    'new_ch01_B_r1.tex': r"""\paragraph{Vacuum backreaction in galaxies and compact binaries.}
The entanglement stress \(\Tent_{\mu\nu}\)
of~\eqref{eq:conservation-preview}, whose conservation is established
only jointly with the matter and tensor stresses
(Theorem~\ref{thm:conservation}), sources a modification of Poisson's
equation; a phenomenological drag in compact binaries is tested as a
separate assumption, not derived from that tensor.
""",
    # ---- item 3: ch01 L330-332
    'old_ch01_F_r1.tex': r"""Chapter~16 restates the whole derivation as a single chain. Chapter~17
lists what would falsify the framework. Read Chapter~17 before deciding
that the theory is closed.
""",
    'new_ch01_F_r1.tex': r"""Chapter~\ref{ch:falsifiers} restates the whole derivation as a single
chain and lists what would falsify the framework.
Chapter~\ref{ch:agenda} lists the open calculations and states what
would have to be derived before the framework may be called complete.
Read Chapter~\ref{ch:agenda} before deciding that the theory is closed.
""",
    # ---- item 2: appF L1 (title)
    'old_appF_C_r1.tex': r"""\chapter{Einstein Gravity Plus a Conserved Extra Tensor}
""",
    'new_appF_C_r1.tex': r"""\chapter{Einstein Gravity Plus Extra Stress Tensors}
""",
    # ---- item 2: appF L92-94 (end of file, no final newline in PRE)
    'old_appF_D_r1.tex': r"""Einstein equates curvature to ordinary stress. NAMCG equates
the same curvature to ordinary stress plus a divergenceless
entanglement stress of baryonic regions.""",
    'new_appF_D_r1.tex': r"""Einstein equates curvature to ordinary stress. NAMCG equates
the same curvature to ordinary stress plus an entanglement stress
of baryonic regions. Theorem~\ref{thm:conservation} makes the total
stress divergenceless; it does not make the entanglement stress
separately divergenceless.""",
}

if __name__ == '__main__':
    for name, text in BLOCKS.items():
        open(os.path.join(D, name), 'wb').write(text.encode('ascii'))
        print('wrote %s (%d B, backslashes %d)' % (name, len(text), text.count('\\')))
