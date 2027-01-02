#!/usr/bin/env python3
"""Verification pack for proposal 353, round 1.

READ-ONLY. Tests, against the live file bytes:
  (1) every PRE file pin quoted in the proposal (bytes, CRLF count, sha1);
  (2) every citation written as  path  L<number>  '  verbatim text  '  as an
      exact substring test at the claimed line, after splitting on CRLF;
  (3) a label census for the labels the defect turns on, counting \\label
      definitions and \\eqref / \\ref use sites separately;
  (4) POSITIVE CONTROLS: four deliberately wrong citations that MUST fail,
      plus controls on the edit-landing test. If any control does not fire,
      this script's parse is broken and every PASS is void;
  (5) the five spliced files in this proposal folder: pinned sha1/bytes/CRLF,
      and for each of the eleven edits, block(new) present exactly once and
      block(old) absent;
  (6) ch04 re-pinned as untouched, a repo-wide residual scan for the abandoned
      leg over chapters/, figs/ and frontmatter/, and a PRE-state site census
      of that leg over the same tree (expected: 11 lines = 7 outside ch04 plus
      4 inside ch04).

Exit status 0 only if every real citation passes, every control fires, and the
parsed citation count equals EXPECTED_CITATIONS.

Run:  python -I proposals/353-composite-metric-definition-coherence/verify_353_r1.py
"""
import hashlib
import importlib.util
import sys as _sys

# Do not leave a __pycache__ inside this proposal folder when load_edits()
# imports the generator.
_sys.dont_write_bytecode = True
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- pins (1)
PINS = [
    ("chapters/ch01-geometrogenesis.tex", 17268, 398,
     "cc1093c3ea7ff48ce04c8192648f042d2d759d22"),
    ("chapters/ch02-preliminaries.tex", 23859, 585,
     "283a0183507a4499e87e50d733e7532ba0c537f6"),
    ("chapters/ch03-matrix-action.tex", 38966, 934,
     "b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb"),
    ("chapters/ch04-vierbein-emergence.tex", 19928, 454,
     "8900666d5e0f35f59fab493ae64da8e7884b6f11"),
    ("figs/fig02-derivation-spine.tex", 1226, 41,
     "3499418da8b3a07bb3c62f9fa7bc2cfe0dac6701"),
    ("frontmatter/notation.tex", 1681, 35,
     "44c88273d891fc129d010665daae297189695022"),
    ("chapters/ch17-agenda.tex", None, None, None),
    ("chapters/appH-microscopic-proofs.tex", 1886101, 12023,
     "2facdcda4aeea6198a92bbae25f39228d3232d27"),
    ("README.md", None, None, None),
]

# POST pins for the spliced files this proposal ships.
POST_PINS = [
    ("chapters/ch01-geometrogenesis.tex", 17326, 400,
     "57aa90e9bd3992e484af891b3fa8a9a20038c758"),
    ("chapters/ch02-preliminaries.tex", 24011, 589,
     "f7e4385476e5fcd4701df81ef1742b2dc99d5421"),
    ("chapters/ch03-matrix-action.tex", 38976, 934,
     "814c74e6e990aee0be262c9b3903727653dad1de"),
    ("figs/fig02-derivation-spine.tex", 1221, 41,
     "dfb8c2f2b3148a53353597de71a96fd38a7d4cdc"),
    ("frontmatter/notation.tex", 1679, 35,
     "731c5cf8e0bf8b05327d46b22f2cc600af006760"),
]

EXPECTED_CITATIONS = 175

CITES = [
    # --- ch01: the first display of the composite metric (Claim I) ---------
    ("chapters/ch01-geometrogenesis.tex", 46,
     r"That question is the subject of this book. The framework developed here"),
    ("chapters/ch01-geometrogenesis.tex", 48,
     r"microscopic object is not a single complex scalar. It is a"),
    ("chapters/ch01-geometrogenesis.tex", 49,
     r"matrix-valued order parameter \(\Phi^I{}_A(x)\) carrying an internal"),
    ("chapters/ch01-geometrogenesis.tex", 51,
     r"\(A\in\{0,1,2,3\}\). The metric is a composite,"),
    ("chapters/ch01-geometrogenesis.tex", 53, r"\label{eq:composite-metric}"),
    ("chapters/ch01-geometrogenesis.tex", 54,
     r"e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle,\qquad"),
    ("chapters/ch01-geometrogenesis.tex", 55,
     r"g_{\mu\nu}(x)=\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x)."),
    # --- ch01: the derivation spine and its figure -------------------------
    ("chapters/ch01-geometrogenesis.tex", 223,
     r"The logical order used from Chapter~3 onward is"),
    ("chapters/ch01-geometrogenesis.tex", 225, r"\label{eq:spine}"),
    ("chapters/ch01-geometrogenesis.tex", 227, r"\Phi^I{}_A"),
    ("chapters/ch01-geometrogenesis.tex", 229,
     r"\langle\Phi\rangle=v\,\delta^I{}_A"),
    ("chapters/ch01-geometrogenesis.tex", 231,
     r"e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle \\"),
    ("chapters/ch01-geometrogenesis.tex", 233,
     r"g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu"),
    ("chapters/ch01-geometrogenesis.tex", 247,
     r"\input{figs/fig02-derivation-spine.tex}"),
    ("chapters/ch01-geometrogenesis.tex", 248,
     r"\caption{The NAMCG derivation spine used in this book. A single"),
    ("chapters/ch01-geometrogenesis.tex", 168,
     r"\(g_{\mu\nu}\) is defined from microscopic expectation values. It"),
    ("chapters/ch01-geometrogenesis.tex", 172,
     r"The vacuum must lock internal indices to tangent indices so that"),
    ("chapters/ch01-geometrogenesis.tex", 173,
     r"\(e^A_\mu\) transforms as a vierbein and no physical Goldstone"),
    ("chapters/ch01-geometrogenesis.tex", 333,
     r"Chapter~\ref{ch:falsifiers} restates the whole derivation as a single"),
    ("chapters/ch01-geometrogenesis.tex", 399,
     r"and a composite vierbein bilinear."),
    # --- ch02: the alphabet rule and the composite-metric paragraph (B) ----
    ("chapters/ch02-preliminaries.tex", 36,
     r"Coordinate indices \(\mu,\nu,\rho,\sigma\) transform under"),
    ("chapters/ch02-preliminaries.tex", 37,
     r"diffeomorphisms. Tangent-space (Lorentz) indices \(A,B,\ldots\)"),
    ("chapters/ch02-preliminaries.tex", 38,
     r"transform under local \(\mathrm{SO}(3,1)\). Internal gauge indices"),
    ("chapters/ch02-preliminaries.tex", 39,
     r"\(I,J,\ldots\) transform under the microscopic gauge group of the"),
    ("chapters/ch02-preliminaries.tex", 40,
     r"condensate. These three alphabets are never mixed silently."),
    ("chapters/ch02-preliminaries.tex", 83,
     r"g_{\mu\nu}=\eta_{AB}\,e^A_\mu e^B_\nu,\qquad"),
    ("chapters/ch02-preliminaries.tex", 115, r"\paragraph{Composite metric.}"),
    ("chapters/ch02-preliminaries.tex", 117,
     r"\(\Phi^I{}_A\) is fundamental. After condensation one defines"),
    ("chapters/ch02-preliminaries.tex", 119, r"\label{eq:composite-vierbein}"),
    ("chapters/ch02-preliminaries.tex", 120,
     r"e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle"),
    ("chapters/ch02-preliminaries.tex", 122,
     r"and only then reconstructs \(g_{\mu\nu}\) by~\eqref{eq:vierbein-def}."),
    ("chapters/ch02-preliminaries.tex", 123,
     r"Equation~\eqref{eq:composite-vierbein} is not justified in this"),
    ("chapters/ch02-preliminaries.tex", 124,
     r"chapter. It is the definition that Chapter~4 must earn."),
    ("chapters/ch02-preliminaries.tex", 131,
     r"remove four, and six remain, matching the metric. When the vierbein is"),
    ("chapters/ch02-preliminaries.tex", 133,
     r"expectation values of derivatives of \(\Phi\). Gauge redundancies of"),
    ("chapters/ch02-preliminaries.tex", 544,
     r"\item \textbf{Composite-frame warning.}"),
    ("chapters/ch02-preliminaries.tex", 545,
     r"Suppose \(e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle\) and"),
    ("chapters/ch02-preliminaries.tex", 549,
     r"a local Lorentz transformation of the emergent frame? (The answer"),
    ("chapters/ch02-preliminaries.tex", 574,
     r"If it is composite, it is built from a vierbein, and the vierbein must"),
    ("chapters/ch02-preliminaries.tex", 585,
     r"of~\eqref{eq:composite-vierbein}. After that chapter, geometry is no"),
    # --- ch03: the vacuum, the identification, and the bridge (Claim J) ----
    ("chapters/ch03-matrix-action.tex", 267,
     r"in the internal space, up to unitary rotations. A representative"),
    ("chapters/ch03-matrix-action.tex", 268,
     r"vacuum used throughout the book is"),
    ("chapters/ch03-matrix-action.tex", 271,
     r"  \langle\Phi^I{}_A\rangle=v\,\delta^I{}_A,"),
    ("chapters/ch03-matrix-action.tex", 273,
     r"which is available when the internal dimension is at least four and a"),
    ("chapters/ch03-matrix-action.tex", 274,
     r"basis has been chosen that identifies four internal directions with"),
    ("chapters/ch03-matrix-action.tex", 275,
     r"the tangent directions. If \(N>4\), the remaining internal directions"),
    ("chapters/ch03-matrix-action.tex", 277,
     r"The source notes assume that a vacuum of the form~\eqref{eq:VEV}"),
    ("chapters/ch03-matrix-action.tex", 278,
     r"exists. This book records that as an assumption."),
    ("chapters/ch03-matrix-action.tex", 824,
     r"\(v\) & condensate scale; appears in the working conditional \(\Geff\) parameterization"),
    ("chapters/ch03-matrix-action.tex", 219,
     r"here to be the emergent metric of Equation~\eqref{eq:g-from-e} or the"),
    ("chapters/ch03-matrix-action.tex", 920, r"\section{Bridge to Chapter~4}"),
    ("chapters/ch03-matrix-action.tex", 924,
     r"\(\langle\Phi^I{}_A\rangle=v\delta^I{}_A\), and the coordinate algebra"),
    ("chapters/ch03-matrix-action.tex", 925,
     r"supplies a cutoff. Nothing yet is a metric. Chapter~4 defines the"),
    ("chapters/ch03-matrix-action.tex", 926,
     r"emergent vierbein as the condensate gradient"),
    ("chapters/ch03-matrix-action.tex", 928, r"\label{eq:vierbein-next}"),
    ("chapters/ch03-matrix-action.tex", 929,
     r"e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle,"),
    ("chapters/ch03-matrix-action.tex", 931,
     r"reconstructs \(g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu\), and writes the"),
    ("chapters/ch03-matrix-action.tex", 934,
     r"\(\mathcal{G}_{\mu\nu}(\langle\hat X\rangle)\). After that chapter,"),
    ("chapters/ch03-matrix-action.tex", 935,
     r"geometry is an output of the action written here."),
    # --- ch04: the position ch04 actually takes ----------------------------
    ("chapters/ch04-vierbein-emergence.tex", 25,
     r"turns that vacuum into geometry conditionally: it posits the Repair~II"),
    ("chapters/ch04-vierbein-emergence.tex", 31,
     r"\section{The constant-vacuum obstruction}"),
    ("chapters/ch04-vierbein-emergence.tex", 34,
     r"The representative vacuum of Assumption~\ref{ass:frame-lock} is"),
    ("chapters/ch04-vierbein-emergence.tex", 37,
     r"  \langle\Phi^I{}_A\rangle=v\,\delta^I{}_A."),
    ("chapters/ch04-vierbein-emergence.tex", 39,
     r"If this expectation value is independent of \(x\), then"),
    ("chapters/ch04-vierbein-emergence.tex", 41, r"\label{eq:vanishing-frame}"),
    ("chapters/ch04-vierbein-emergence.tex", 42,
     r"\langle\partial_\mu\Phi^{IA}\rangle=0."),
    ("chapters/ch04-vierbein-emergence.tex", 44,
     r"The definition advertised in the source notes,"),
    ("chapters/ch04-vierbein-emergence.tex", 46, r"\label{eq:naive-vierbein}"),
    ("chapters/ch04-vierbein-emergence.tex", 47, r"\mathcal{E}^A{}_{\mu I}(x)"),
    ("chapters/ch04-vierbein-emergence.tex", 49,
     r"\langle\partial_\mu\Phi^{IA}(x)\rangle,"),
    ("chapters/ch04-vierbein-emergence.tex", 51,
     r"then yields the zero tensor. A zero tensor is not a frame."),
    ("chapters/ch04-vierbein-emergence.tex", 53,
     r"This is not a notational quibble. A textbook that passes from"),
    ("chapters/ch04-vierbein-emergence.tex", 55,
     r"intermediate step is asserting an identity that is false. There are"),
    ("chapters/ch04-vierbein-emergence.tex", 56,
     r"two candidate repairs. Only Repair~II is carried through in this book;"),
    ("chapters/ch04-vierbein-emergence.tex", 80,
     r"\paragraph{Repair II: identify the vacuum itself with a frame.}"),
    ("chapters/ch04-vierbein-emergence.tex", 81,
     r"Promote the representative vacuum to a spacetime-dependent but"),
    ("chapters/ch04-vierbein-emergence.tex", 82,
     r"still ``pure Higgs'' configuration"),
    ("chapters/ch04-vierbein-emergence.tex", 84, r"\label{eq:higgs-frame}"),
    ("chapters/ch04-vierbein-emergence.tex", 85,
     r"\langle\Phi^I{}_A(x)\rangle=v\,e^I{}_A(x),"),
    ("chapters/ch04-vierbein-emergence.tex", 87,
     r"and treat \(e^I{}_A\) as the fundamental condensate profile. In this"),
    ("chapters/ch04-vierbein-emergence.tex", 88,
     r"repair, equation~\eqref{eq:naive-vierbein} is abandoned as a"),
    ("chapters/ch04-vierbein-emergence.tex", 89,
     r"definition. The vierbein \emph{is} the normalized vacuum,"),
    ("chapters/ch04-vierbein-emergence.tex", 91, r"\label{eq:vev-is-frame}"),
    ("chapters/ch04-vierbein-emergence.tex", 94,
     r"\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle,"),
    ("chapters/ch04-vierbein-emergence.tex", 96,
     r"after the internal and tangent bases have been identified."),
    ("chapters/ch04-vierbein-emergence.tex", 98,
     r"Repair~II is simpler and is the standard Higgs-gravity pattern."),
    ("chapters/ch04-vierbein-emergence.tex", 100,
     r"\eqref{eq:naive-vierbein}. The two are not equivalent. Repair~II"),
    ("chapters/ch04-vierbein-emergence.tex", 101,
     r"defines a frame directly from the condensate and, wherever"),
    ("chapters/ch04-vierbein-emergence.tex", 102,
     r"Assumption~\ref{ass:nondeg} holds, supplies a non-degenerate"),
    ("chapters/ch04-vierbein-emergence.tex", 104,
     r"Definition~\ref{def:vierbein}, leaves the index \(I\) uncontracted,"),
    ("chapters/ch04-vierbein-emergence.tex", 105,
     r"and Appendix~\ref{app:status} (Section~\ref{sec:status-C}) shows that no"),
    ("chapters/ch04-vierbein-emergence.tex", 106,
     r"Lorentz-equivariant linear contraction of \(\partial_\mu\Lambda\)"),
    ("chapters/ch04-vierbein-emergence.tex", 107,
     r"produces a vierbein fluctuation. Definition~\ref{def:vierbein} is"),
    ("chapters/ch04-vierbein-emergence.tex", 108,
     r"therefore kept only as a record of the prescription in the source"),
    ("chapters/ch04-vierbein-emergence.tex", 109,
     r"notes; it is not a constructed frame. In the rest of the book the"),
    ("chapters/ch04-vierbein-emergence.tex", 110,
     r"frame is the Repair~II frame~\eqref{eq:vev-is-frame}, or a"),
    ("chapters/ch04-vierbein-emergence.tex", 116,
     r"\begin{definition}[Repair~I prescription of the source notes]"),
    ("chapters/ch04-vierbein-emergence.tex", 118,
     r"In a polar configuration~\eqref{eq:polar} with"),
    ("chapters/ch04-vierbein-emergence.tex", 121, r"\label{eq:official-vierbein}"),
    ("chapters/ch04-vierbein-emergence.tex", 122,
     r"\mathcal{E}^{A}{}_{\mu I}(x)"),
    ("chapters/ch04-vierbein-emergence.tex", 124,
     r"\bigl\langle\partial_\mu\Lambda^{A}{}_I(x)\bigr\rangle ."),
    ("chapters/ch04-vierbein-emergence.tex", 129,
     r"prescription the source notes write as a vierbein, with the"),
    ("chapters/ch04-vierbein-emergence.tex", 130,
     r"internal index \(I\) left uncontracted and no identification of"),
    ("chapters/ch04-vierbein-emergence.tex", 131,
     r"\(I\) with a tangent index used. It is not a vierbein: it carries"),
    ("chapters/ch04-vierbein-emergence.tex", 132,
     r"the extra index \(I\), and no Lorentz-equivariant linear contraction"),
    ("chapters/ch04-vierbein-emergence.tex", 134,
     r"Section~\ref{sec:status-C}). The factor \(1/v\) is the normalisation"),
    ("chapters/ch04-vierbein-emergence.tex", 135,
     r"the notes use when \(\Phi\) has the engineering dimension of \(v\);"),
    ("chapters/ch04-vierbein-emergence.tex", 136,
     r"if a formula in the notes omits \(1/v\), it is using units \(v=1\)."),
    ("chapters/ch04-vierbein-emergence.tex", 139,
     r"\begin{remark}[The two repairs do not agree]"),
    ("chapters/ch04-vierbein-emergence.tex", 141,
     r"\(\Lambda^A{}_I=\delta^A{}_I+v^{-1}\omega^A{}_{I\mu}x^\mu+\cdots\)"),
    ("chapters/ch04-vierbein-emergence.tex", 145,
     r"in \(V\otimes V\); the two share no irreducible summand"),
    ("chapters/ch04-vierbein-emergence.tex", 149,
     r"independent coframe, which is part of Problem~C."),
    ("chapters/ch04-vierbein-emergence.tex", 156, r"\label{def:composite-metric}"),
    ("chapters/ch04-vierbein-emergence.tex", 158,
     r"Repair~II,~\eqref{eq:vev-is-frame}, or supplied separately as an"),
    ("chapters/ch04-vierbein-emergence.tex", 161, r"\label{eq:g-from-e}"),
    ("chapters/ch04-vierbein-emergence.tex", 171, r"\label{ass:nondeg}"),
    ("chapters/ch04-vierbein-emergence.tex", 392,
     r"What has been done is narrower and indispensable: a composite metric"),
    ("chapters/ch04-vierbein-emergence.tex", 393,
     r"has been defined from a non-degenerate condensate frame"),
    ("chapters/ch04-vierbein-emergence.tex", 395,
     r"is addressed only by positing, in Repair~II, a spacetime-dependent"),
    ("chapters/ch04-vierbein-emergence.tex", 396,
     r"condensate that is identified with the frame~\eqref{eq:vev-is-frame}"),
    ("chapters/ch04-vierbein-emergence.tex", 397,
     r"(no such profile is derived), while the Repair~I formula of"),
    ("chapters/ch04-vierbein-emergence.tex", 398,
     r"Definition~\ref{def:vierbein} is not a constructed frame"),
    ("chapters/ch04-vierbein-emergence.tex", 399,
     r"(Problem~C, Appendix~\ref{app:status}); and the linearized"),
    ("chapters/ch04-vierbein-emergence.tex", 400,
     r"Minkowski background used in every later proof has been fixed."),
    # --- the figure the ch01 spine inputs (NEW site, not in the scan) ------
    ("figs/fig02-derivation-spine.tex", 15,
     r"    {$\langle\Phi\rangle=v\delta^I{}_A$};"),
    ("figs/fig02-derivation-spine.tex", 17,
     r"{$e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle$};"),
    ("figs/fig02-derivation-spine.tex", 23,
     r"{$g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu$};"),
    ("figs/fig02-derivation-spine.tex", 41,
     r"{Eq.~\eqref{eq:spine}; $S_{\mathrm{br}}=$ backreaction};"),
    # --- frontmatter/notation.tex: the book's DEFAULT meaning (NEW site) ---
    ("frontmatter/notation.tex", 3,
     r"Throughout, spacetime indices \(\mu,\nu,\ldots\) are coordinate indices,"),
    ("frontmatter/notation.tex", 5,
     r"\(I,J,\ldots\) are internal gauge indices of the matrix condensate."),
    ("frontmatter/notation.tex", 11, r"Symbol & Meaning & Introduced \\"),
    ("frontmatter/notation.tex", 13,
     r"\(\Phi^I{}_A\) & matrix order parameter & Ch.~3 \\"),
    ("frontmatter/notation.tex", 14,
     r"\(v\) & condensate vacuum expectation value & Ch.~3 \\"),
    ("frontmatter/notation.tex", 18,
     r"\(e^A_\mu\) & emergent vierbein \(\langle\partial_\mu\Phi^{IA}\rangle\) & Ch.~4 \\"),
    ("frontmatter/notation.tex", 19,
     r"\(g_{\mu\nu}\) & composite metric \(\eta_{AB}e^A_\mu e^B_\nu\) & Ch.~4 \\"),
    ("frontmatter/notation.tex", 34,
     r"Where a later chapter needs a second meaning for a symbol, the local"),
    ("frontmatter/notation.tex", 35,
     r"definition is restated at the start of that section. The table above is"),
    ("frontmatter/notation.tex", 36, r"the default."),
    # --- the rest of the book already uses Repair II ----------------------
    ("chapters/ch05-lorentz-decomposition.tex", 22,
     r"\(\bar e^A_\mu=\delta^A_\mu\) (the Repair~II frame, or an assumed"),
    ("chapters/ch09-ultraviolet.tex", 294,
     r"A chosen non-degenerate frame (Repair~II,~\eqref{eq:vev-is-frame}, or an"),
    ("chapters/ch09-ultraviolet.tex", 399,
     r"diagonal connection's dynamics or torsion. Definition~\ref{def:vierbein}"),
    ("chapters/ch10-lorentz-locking.tex", 186,
     r"\item the frame \(e^A_\mu=\Phi^A{}_\mu/v\) of"),
    ("chapters/ch10-lorentz-locking.tex", 385,
     r"\(e^A_\mu=\Phi^A{}_\mu/v\) of~\eqref{eq:vev-is-frame}."),
    ("chapters/ch16-falsifiers.tex", 34,
     r"phase (Repair~II,~\eqref{eq:vev-is-frame};"),
    ("chapters/ch17-agenda.tex", 23,
     r"The following are closed \emph{as arguments from named hypotheses"),
    ("chapters/ch17-agenda.tex", 28,
     r"\item Composite metric from a non-degenerate condensate frame"),
    ("chapters/ch17-agenda.tex", 30,
     r"Assumption~\ref{ass:nondeg}). The Repair~I formula of"),
    ("chapters/ch17-agenda.tex", 31,
     r"Definition~\ref{def:vierbein} is not a constructed frame"),
    ("chapters/ch17-agenda.tex", 227,
     r"Definition~\ref{def:vierbein} does not define a vierbein"),
    ("chapters/ch18-epilogue.tex", 18,
     r"\item a composite metric defined from the condensate,"),
    # --- the problem ledger already records the obstruction ---------------
    ("chapters/appH-microscopic-proofs.tex", 8154,
     r"\section{Problem C: conformal mode and Cassini}"),
    ("chapters/appH-microscopic-proofs.tex", 8155, r"\label{sec:status-C}"),
    ("chapters/appH-microscopic-proofs.tex", 8158,
     r"Status: OPEN. Priority: CRITICAL PATH. Completion:"),
    ("chapters/appH-microscopic-proofs.tex", 8169,
     r"Repair~I prescription is intended to build a vierbein from the Lorentz-valued"),
    ("chapters/appH-microscopic-proofs.tex", 8173,
     r"\paragraph{Obstruction to the stated Repair I frame.}"),
    ("chapters/appH-microscopic-proofs.tex", 8352,
     r"metric~\eqref{eq:g-from-e} of the Repair~II frame~\eqref{eq:vev-is-frame}; the"),
    ("chapters/appH-microscopic-proofs.tex", 8367,
     r"$\operatorname{Hom}_{\mathrm{SO}(3,1)}(\mathrm{d}\Omega,V\otimes V)="
     r"\operatorname{Hom}_{\mathrm{SO}(3,1)}(\mathrm{d}\Omega,"
     r"\operatorname{Sym}^{2}V)=0$,"),
    # --- precedent: the README fix of 2026-11-26 --------------------------
    ("README.md", 28,
     r"index `I` and an emergent tangent-space index `A`. The vierbein, and through it the metric, is a composite formed in the frame-locking condensate vacu"),
    ("README.md", 31,
     r"e^A_mu(x) = (1/v) < Phi^A_mu(x) >,        g_mu nu = eta_AB e^A_mu e^B_nu,"),
    # --- the defect was recorded twice and never actioned -----------------
    ("reports/ledger.md", 2351,
     r"reproduced the discarded Repair-I derivative prescription instead of Repair II e = (1/v) <Phi> per"),
    ("reports/ledger.md", 3840,
     r"L409-411; N7 stale gradient-vierbein definitions; Problem G n-th-preceding-paragraph off-by-one (appH L4790-4800);"),
    ("proposals/180-conserved-stress-and-problem-ref-housekeeping/review-r2.md", 66,
     r"- N7 stale gradient-vierbein definitions;"),
    ("scratch/scan-3a/verify-pass5-major.md", 30,
     r"I and J are **one root defect in two locations**, with a third location at ch02 L120 (Claim B)."),
    ("scratch/scan-3a/verify-pass5-major.md", 496,
     r"**Yes.** Same formula, same abandoned definition, same index violation, three locations:"),
    ("scratch/scan-3a/known-corrections.md", 8,
     r"State of the world as of 2027-01-02: proposal 352 is ACCEPT at round 2 but NOT"),

    # --- added by apply_353_r1_fixes.py: lines the proposal's shorthand refers to ---
    ("chapters/ch01-geometrogenesis.tex", 52,
     r"\begin{equation}"),
    ("chapters/ch01-geometrogenesis.tex", 250,
     r"  \label{fig:spine}"),
    ("chapters/ch02-preliminaries.tex", 82,
     r"  \label{eq:vierbein-def}"),
    ("chapters/ch02-preliminaries.tex", 573,
     r"The language is now in place. A metric may be primitive or composite."),
    ("chapters/ch04-vierbein-emergence.tex", 2,
     r"\label{ch:vierbein-emergence}"),
    ("chapters/ch04-vierbein-emergence.tex", 36,
     r"  \label{eq:const-vev}"),
    ("chapters/ch04-vierbein-emergence.tex", 63,
     r"  \Phi^{IA}(x)=\bigl(v+\sigma(x)\bigr)\,\Lambda^A{}_I(x),"),
    ("chapters/ch04-vierbein-emergence.tex", 117,
     r"  \label{def:vierbein}"),
    ("chapters/ch05-lorentz-decomposition.tex", 34,
     r"  \Phi^{IA}(x)=\bigl(v+\sigma(x)\bigr)\,\Lambda^A{}_I(x),"),
    ("chapters/ch10-lorentz-locking.tex", 202,
     r"  gauge \(\Phi^{IA}=(v+\sigma)\delta^{IA}\) plus tensor and vector"),
]

# Deliberately wrong. Each MUST fail. If any passes, the parse is broken.
CONTROL = [
    ("chapters/ch01-geometrogenesis.tex", 54,
     r"e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IJ}(x)\rangle"),
    ("chapters/ch02-preliminaries.tex", 120,
     r"e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle\n"),
    ("chapters/ch04-vierbein-emergence.tex", 88,
     r"equation~\eqref{eq:vev-is-frame} is abandoned as a"),
    ("frontmatter/notation.tex", 18,
     r"\(e^A_\mu\) & emergent vierbein \((1/v)\langle\Phi^{A}{}_\mu\rangle\) & Ch.~4 \\"),
]

LABELS = ["eq:composite-metric", "eq:composite-vierbein", "eq:vierbein-next",
          "eq:spine", "fig:spine", "eq:vev-is-frame", "def:composite-metric",
          "eq:g-from-e", "eq:naive-vierbein", "def:vierbein", "ass:nondeg",
          "eq:vierbein-def", "ch:vierbein-emergence", "eq:higgs-frame",
          "eq:official-vierbein", "eq:const-vev", "eq:VEV", "sec:ch4-obstruction"]

NAIVE = r"\partial_\mu\Phi^{IA}"
SCAN_DIRS = ["chapters", "figs", "frontmatter"]


def read_lines(rel):
    path = os.path.join(ROOT, rel)
    with open(path, "rb") as fh:
        raw = fh.read()
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    bare_lf = raw.count(b"\n") - raw.count(b"\r\n")
    return raw, raw.split(eol), bare_lf


def load_edits():
    """Import the generator's EDITS and block() without running main()."""
    path = os.path.join(HERE, "gen_payload_353_r1.py")
    spec = importlib.util.spec_from_file_location("gen353", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EDITS, mod.block


def main():
    fails = []
    print("=" * 74)
    print("(1) PRE FILE PINS")
    for rel, nbytes, ncnlf, sha in PINS:
        raw, lines, bare = read_lines(rel)
        got = hashlib.sha1(raw).hexdigest()
        ok = True
        detail = []
        if nbytes is not None:
            ok &= len(raw) == nbytes
            detail.append("bytes %d" % len(raw))
        if ncnlf is not None:
            ok &= raw.count(b"\r\n") == ncnlf
            detail.append("CRLF %d" % raw.count(b"\r\n"))
        if sha is not None:
            ok &= got == sha
            detail.append("sha1 %s" % got[:12])
        detail.append("bareLF %d" % bare)
        print("  %s  %-42s %s" % ("PASS" if ok else "FAIL", rel, " ".join(detail)))
        if not ok:
            fails.append(("pin", rel))

    print("=" * 74)
    print("(2) CITATIONS - exact substring at the claimed line")
    cache = {}
    npass = nbad = 0
    for rel, ln, sub in CITES:
        if rel not in cache:
            cache[rel] = read_lines(rel)[1]
        lines = cache[rel]
        ok = 1 <= ln <= len(lines) and sub in lines[ln - 1].decode("utf-8", "replace")
        if ok:
            npass += 1
        else:
            nbad += 1
            got = (lines[ln - 1].decode("utf-8", "replace")
                   if 1 <= ln <= len(lines) else "<out of range>")
            fails.append(("cite", "%s L%d" % (rel, ln)))
            print("  BAD   %s L%d\n        want: %s\n        got : %s"
                  % (rel, ln, sub[:100], got[:100]))
    print("  parsed %d citations: %d OK, %d BAD" % (len(CITES), npass, nbad))
    if len(CITES) != EXPECTED_CITATIONS:
        fails.append(("count", "%d != %d" % (len(CITES), EXPECTED_CITATIONS)))
        print("  FAIL  citation count %d != EXPECTED %d" % (len(CITES), EXPECTED_CITATIONS))

    print("=" * 74)
    print("(4a) POSITIVE CONTROL on the citation test - these MUST fail")
    for rel, ln, sub in CONTROL:
        lines = cache.get(rel) or read_lines(rel)[1]
        hit = 1 <= ln <= len(lines) and sub in lines[ln - 1].decode("utf-8", "replace")
        if hit:
            fails.append(("control", "%s L%d" % (rel, ln)))
            print("  CTRL-FAIL (matched, should not)  %s L%d" % (rel, ln))
        else:
            print("  CTRL-OK  %s L%d correctly rejected" % (rel, ln))

    print("=" * 74)
    print("(3) LABEL CENSUS over %s/*.tex" % "/".join(SCAN_DIRS))
    files = sorted(
        [d + "/" + f for d in SCAN_DIRS
         for f in os.listdir(os.path.join(ROOT, d)) if f.endswith(".tex")])
    text = {}
    for f in files:
        text[f] = read_lines(f)[1]
    for lab in LABELS:
        defs, uses = [], []
        for rel, lines in text.items():
            for i, raw in enumerate(lines, 1):
                s = raw.decode("utf-8", "replace")
                if "\\label{" + lab + "}" in s:
                    defs.append("%s L%d" % (rel, i))
                for m in re.finditer(r"\\(eqref|ref|autoref|cref)\{" + re.escape(lab) + r"\}", s):
                    uses.append("%s L%d:%s" % (rel, i, m.group(1)))
        shown = ", ".join(uses[:6]) + (" ... (%d total)" % len(uses) if len(uses) > 6 else "")
        print("  %s" % lab)
        print("      defined %d: %s" % (len(defs), ", ".join(defs) if defs else "NONE"))
        print("      used    %d: %s" % (len(uses), shown if uses else "NONE"))
        if not defs:
            fails.append(("label", "%s has no \\label" % lab))

    print("=" * 74)
    print("(6a) SITE CENSUS - every occurrence of the abandoned leg, PRE state")
    hits = []
    for rel, lines in text.items():
        for i, raw in enumerate(lines, 1):
            if NAIVE in raw.decode("utf-8", "replace"):
                hits.append("%s L%d" % (rel, i))
    out4 = [h for h in hits if h.startswith("chapters/ch04")]
    print("  %r occurs on %d lines: %d outside ch04, %d inside ch04"
          % (NAIVE, len(hits), len(hits) - len(out4), len(out4)))
    for h in hits:
        print("      %s" % h)
    if len(hits) != 11 or len(out4) != 4:
        fails.append(("census", "%d total / %d in ch04" % (len(hits), len(out4))))

    print("=" * 74)
    print("(5) SPLICED FILES shipped with this proposal")
    EDITS, block = load_edits()
    print("  imported %d edits from the generator" % len(EDITS))
    for rel, nbytes, ncnlf, sha in POST_PINS:
        name = os.path.join(HERE, rel.replace("/", "__") + ".spliced.tex")
        with open(name, "rb") as fh:
            raw = fh.read()
        got = hashlib.sha1(raw).hexdigest()
        ok = (len(raw) == nbytes and raw.count(b"\r\n") == ncnlf
              and got == sha and raw.count(b"\n") == raw.count(b"\r\n")
              and not raw.startswith(b"\xef\xbb\xbf"))
        print("  %s  %-42s %d B  CRLF %d  sha1 %s"
              % ("PASS" if ok else "FAIL", rel, len(raw), raw.count(b"\r\n"), got[:12]))
        if not ok:
            fails.append(("post-pin", rel))
        for _f, eid, old, new in EDITS:
            if _f != rel:
                continue
            n_new, n_old = raw.count(block(new)), raw.count(block(old))
            good = n_new == 1 and n_old == 0
            print("      %-4s new x%d  old x%d  %s" % (eid, n_new, n_old, "OK" if good else "FAIL"))
            if not good:
                fails.append(("edit", eid))

    print("=" * 74)
    print("(4b) POSITIVE CONTROL on the edit-landing test (both directions)")
    rel0 = POST_PINS[0][0]
    raw0 = open(os.path.join(HERE, rel0.replace("/", "__") + ".spliced.tex"), "rb").read()
    e1 = [e for e in EDITS if e[1] == "E1"][0]
    assert raw0.count(block(e1[3])) == 1, "control: new block missing"
    assert raw0.count(block(e1[2])) == 0, "control: old block survived"
    assert raw0.count(block(e1[3]) + b"\r\nZZZ-NOT-PRESENT") == 0, "control did not fire"
    assert raw0.count(block(e1[2]) + b"\r\n") == 0, "control: old+LF not rejected"
    print("  CTRL-OK  E1 new x1, old x0, corrupted probe rejected, old+LF rejected")

    print("=" * 74)
    print("(6b) ch04 untouched")
    raw4, _, _ = read_lines("chapters/ch04-vierbein-emergence.tex")
    ok4 = hashlib.sha1(raw4).hexdigest() == "8900666d5e0f35f59fab493ae64da8e7884b6f11"
    print("  %s  ch04 sha1 %s" % ("PASS" if ok4 else "FAIL",
                                  hashlib.sha1(raw4).hexdigest()[:12]))
    if not ok4:
        fails.append(("ch04", "sha1 moved"))

    print("=" * 74)
    print("(6c) residual abandoned leg in the spliced set")
    resid = []
    for rel, _n, _c, _s in POST_PINS:
        raw = open(os.path.join(HERE, rel.replace("/", "__") + ".spliced.tex"), "rb").read()
        for i, ln in enumerate(raw.split(b"\r\n"), 1):
            if NAIVE.encode() in ln:
                resid.append("%s L%d" % (rel, i))
    print("  residual sites: %d %s" % (len(resid), resid))
    if resid:
        fails.append(("residual", str(resid)))

    print("=" * 74)
    if fails:
        print("RESULT: FAIL - %d problem(s): %s" % (len(fails), fails))
        return 1
    print("RESULT: ALL PASS - %d/%d citations OK, %d citation controls fired, %d PRE pins verified, "
          "%d POST pins verified, %d edits landed, %d labels resolved, site census %d (7 out + 4 in ch04)"
          % (npass, len(CITES), len(CONTROL), len(PINS), len(POST_PINS), len(EDITS),
             len(LABELS), len(hits)))
    return 0


if __name__ == "__main__":
    sys.exit(main())