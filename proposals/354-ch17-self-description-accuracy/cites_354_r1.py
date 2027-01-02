"""Proposal 354 r1 citation verifier.

Every citation of the form  path L<number> - 'verbatim text'  used in
proposal-r1.md is tested here as an EXACT SUBSTRING of the bytes of that file
at that line. .tex files are CRLF, UTF-8 without BOM.

The harness prints the length of the list it checked. A check that parsed
nothing cannot report success (the failure mode two earlier passes in this
chain hit).

Run from the repo root:
    python -I proposals/354-ch17-self-description-accuracy/cites_354_r1.py
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# (relpath, line, verbatim substring)
CITES = [
    # ---- ch17: the F-24 passage
    ("chapters/ch17-agenda.tex", 579, r"with the order-one constant \(c_\star\) obtained from the calculation"),
    ("chapters/ch17-agenda.tex", 580, r"and not from galaxy data. The values \(c_\star=1\) and"),
    ("chapters/ch17-agenda.tex", 581, r"\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is"),
    ("chapters/ch17-agenda.tex", 582, r"adopted, and a scaling"),
    ("chapters/ch17-agenda.tex", 584, r"not fix \(c_\star\). A computed spectrum that does not reproduce"),
    ("chapters/ch17-agenda.tex", 588, r"Assumption~\ref{ass:sqrt-mod}."),
    ("chapters/ch17-agenda.tex", 577, r"  g_s=c_\star\,\kappa_{\mathrm{IR}},"),
    # ---- ch17: the F-13 passage
    ("chapters/ch17-agenda.tex", 802, r"The main text is complete. Appendix~A records the Seeley--DeWitt"),
    ("chapters/ch17-agenda.tex", 804, r"Appendix~B records the replica formula and the modular Hamiltonian"),
    ("chapters/ch17-agenda.tex", 805, r"at the thickness used in Chapter~6. Appendix~C records the"),
    ("chapters/ch17-agenda.tex", 807, r"Appendix~D records the SPARC ranking of \(\nu_{\sqrt{}}\) against"),
    ("chapters/ch17-agenda.tex", 808, r"the RAR, simple MOND, and baryons-only. None of the appendices"),
    ("chapters/ch17-agenda.tex", 809, r"introduces a new physical hypothesis. If an appendix appears to"),
    ("chapters/ch17-agenda.tex", 810, r"do so, the hypothesis belongs in the main text or it does not"),
    ("chapters/ch17-agenda.tex", 811, r"belong in the book."),
    ("chapters/ch17-agenda.tex", 799, r"\section{Bridge to the appendices}"),
    # ---- appE: the counterexample to the universal, and the c_star evidence
    ("chapters/appE-rar-bridge.tex", 161, r"\begin{assumption}[Square-root modular response]"),
    ("chapters/appE-rar-bridge.tex", 162, r"  \label{ass:sqrt-mod}"),
    ("chapters/appE-rar-bridge.tex", 170, r"    =\sqrt{\frac{g_{\mathrm{N}}}{g_s}},"),
    ("chapters/appE-rar-bridge.tex", 174, r"    \frac{\kappa_{\mathrm{IR}}}{2\pi},"),
    ("chapters/appE-rar-bridge.tex", 179, r"and the order-one factor in \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)"),
    ("chapters/appE-rar-bridge.tex", 180, r"is a working convention of this assumption, not fixed here; both are"),
    ("chapters/appE-rar-bridge.tex", 189, r"Assumption~\ref{ass:sqrt-mod} is the missing sentence of"),
    ("chapters/appE-rar-bridge.tex", 190, r"Problem~H. It is not implied by Theorem~\ref{thm:mT}. It is"),
    ("chapters/appE-rar-bridge.tex", 250, r"\(g_s=c_\star\kappa_{\mathrm{IR}}\) and \(c_\star\) fixed by the"),
    ("chapters/appE-rar-bridge.tex", 251, r"calculation. Then \(g_s\) is not a SPARC fit, and"),
    ("chapters/appE-rar-bridge.tex", 4, r"This appendix states the strongest logical contact between NAMCG"),
    ("chapters/appE-rar-bridge.tex", 6, r"currently defend. It does not solve Problem~H. It does not"),
    ("chapters/appE-rar-bridge.tex", 9, r"conjecture whose failure would leave Appendix~\ref{app:empirical}"),
    # ---- appL: the weaker case
    ("chapters/appL-coupling.tex", 1, r"\chapter{A Phenomenological Redshift-Dependent Multiplier (Outside the Proved Chain)}"),
    ("chapters/appL-coupling.tex", 4, r"This appendix records a purely phenomenological modification that"),
    ("chapters/appL-coupling.tex", 7, r"Chapters~3--12, and it does not close any open problem."),
    ("chapters/appL-coupling.tex", 23, r"\(\gamma\) are free. No equation in the monograph fixes them."),
    # ---- appH: the undetermined-factor statement (CURRENT line numbers, post-352)
    ("chapters/appH-microscopic-proofs.tex", 11360, r"\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) in"),
    ("chapters/appH-microscopic-proofs.tex", 11361, r"Appendix~\ref{app:rar-bridge} with the undetermined factor"),
    ("chapters/appH-microscopic-proofs.tex", 11362, r"\(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~\ref{ch:agenda} before claiming"),
    # ---- appA/appB/appC/appF: the per-appendix self-description convention
    ("chapters/appA-seeley-dewitt.tex", 5, r"It introduces no new physical hypothesis. Conventions follow"),
    ("chapters/appB-modular.tex", 5, r"Chapters~6, 11, and~12. It introduces no new physical hypothesis."),
    ("chapters/appC-integrator.tex", 5, r"in Chapter~15. It introduces no new physical hypothesis. The force"),
    ("chapters/appF-field-equation.tex", 6, r"Einstein's equation. It introduces no new hypothesis."),
    # ---- appD: the named appendix with no such self-description
    ("chapters/appD-empirical.tex", 1, r"\chapter{SPARC Rotation Curves: A Coefficient-Level Consistency Check}"),
    ("chapters/appD-empirical.tex", 29, r"computed from the SPARC mass models. No additional galactic"),
    ("chapters/appD-empirical.tex", 30, r"parameters are introduced."),
]

ok = bad = 0
lines_out = []
for rel, ln, quoted in CITES:
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    with open(p, "rb") as f:
        raw = f.read()
    ls = raw.decode("utf-8").split("\r\n")
    actual = ls[ln - 1] if ln - 1 < len(ls) else "<PAST EOF>"
    hit = quoted in actual
    ok += hit
    bad += (not hit)
    tag = "OK " if hit else "BAD"
    lines_out.append("%s %s L%d" % (tag, rel, ln))
    if not hit:
        lines_out.append("     quoted : %r" % quoted)
        lines_out.append("     actual : %r" % actual)

print("citations checked: %d   OK: %d   BAD: %d" % (len(CITES), ok, bad))
assert len(CITES) > 40, "citation list parsed too small; check the harness"
for l in lines_out:
    print(l)
assert bad == 0, "%d BAD citations" % bad
print("ALL CITATIONS OK")

with open(os.path.join(os.path.dirname(__file__), "output_cites_354_r1.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines_out) + "\ncitations checked: %d   OK: %d   BAD: %d\nALL CITATIONS OK\n"
        % (len(CITES), ok, bad))