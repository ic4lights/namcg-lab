# Proposal 269-thm-mT-on-shell, round 2

## Result

Unchanged in substance from round 1; this round applies the gatekeeper's three corrected snippets verbatim and adds a check of the new explicit witness.

- **Established (round 1, re-confirmed by the gatekeeper's independent re-derivation).** Assume Hypotheses 1-3 and 5 of thm:mT and eq:deltaA-G with c != 0, but not eq:Top-norm. Let the stress response be lambda(E - m_T^2 T) up to a multiple of eta, for any lambda. Suppose eq:ward holds, on the small diamonds centred at p, up to O(l^6) and an axis-independent term, for one allowed tensor variation that solves eq:FP-eom (or its traceless projection) near p and has T(p) != 0. Then m_T^2 = 0. Such a variation exists for every real m_T^2.
- **Round-2 changes to the payload text (P1 only; P2 unchanged).**
  - **F1 (major).** The scoping sentence now states only the Ehrenfest direction: if the block's dynamics near the diamond is eq:FP, first-order state variations give variations of the on-shell kind. It no longer identifies the two classes, no longer suggests that the proof's witness is realised by a state variation in ass:EE's class, and drops the undefined phrase "away from sources".
  - **F2 (minor).** The clause "these epsilon form a five-dimensional space" is replaced by an explicit existence statement: after a rotation, k lies in the (t,z)-plane, and epsilon_12 = epsilon_21 = 1 (all other components zero) is a nonzero traceless transverse polarization. The proof no longer states a dimension, so it no longer seems to conflict with the paragraph's "five-polarization count" (ch07's Fierz-Pauli dof count).
  - **F3 (minor).** "the hypotheses are satisfied by" becomes "meets the conditions placed on the variation, eq:ward included". Hypotheses 1-3 and 5 are not properties of a variation.
- **New check (onshell_check_r2.py).** The F2 witness was checked for timelike, spacelike and null k, both in standard frames and at random rational momenta, with exact sympy arithmetic. It is symmetric, traceless and transverse; T^0 = eps cos(k.x) is divergence-free and solves eq:FP-eom and its traceless projection; T^0(0) = eps != 0, and eps is not proportional to eta. The axis contraction E(0)_{uu} differs between the axes u_a = (1,0,0,0) and u_b = (3,2,2,0) by exactly 8 m_T^2. So eq:ward fails for this witness precisely when m_T != 0, which is the contraction the proof's conclusion needs. Result: 91 PASS, 7 CTRL-FIRED, 0 FAIL, for both seeds.
- **Not claimed.** No progress on Problem B, Assumption EE, the non-conformal O(l^6) first law or omega decoupling (D1). thm:mT is unchanged. There is no label change.

## Target and status

As in round 1, re-read for this round.
- **Target.** The on-shell form of thm:mT (frontier edge `thm-mT.on-shell-reformulation`; item-268 obligations (d1)-(d3)).
- **Context problem B.** appH: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 reads "*CRITICAL PATH; OPEN.*" The two agree.
- **thm:mT** has no ledger label. ch17 lists it among the arguments "closed as arguments from named hypotheses".
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N. Unchanged.
- **Classification.** prop:mT-onshell is PROGRAMME-CONDITIONAL. Its algebra and geometry are DERIVED.

## Source reading

Digest plus targeted reads; this is not a full scan.
- **Re-read this round:** review-r1.md (in full), proposal-r1.md, payload_prop_r1.tex, and ch07 L86-105 (eq:FP-eom, eq:einstein-op, re-read to fix the operator for the witness check).
- **Live ch07 re-hashed** at the start and end of this round: sha1 e7f71f3156641e3b8f7573992653303fc8915962, 23116 B, equal to the pinned PRE.
- **No other chapter text is relied on beyond round 1's reads.** The gatekeeper's note F4 (appB also differs, item 267) is acknowledged; this payload does not rely on appB.
- **3(c) is not triggered.** The edit is an insertion of a new proposition with its own hypotheses; no definition, assumption, scope or status passage is changed. That is the gatekeeper's r1 assessment, and the r2 changes are confined to wording inside the new block.

## Research and reasoning

The round-1 derivation stands; see proposal-r1.md, "Research and reasoning", and the gatekeeper's re-derivation in review-r1.md, "Checks performed". The points touched in round 2 are below.

**F1: what the Ehrenfest argument gives, and what it does not.**
- **What it gives.** If the block's dynamics near D is the quadratic action eq:FP, the Heisenberg equation for the block operator is linear. Then <T>_rho solves the traceless projection of eq:FP-eom near D for every state rho, and so does the first-order variation d<T>_{rho+delta rho}. So first-order state variations lie inside the on-shell class used by prop:mT-onshell. That is all the new sentence asserts.
- **What it does not give.**
  - Every on-shell variation is a state variation. In particular, the cut-off TT plane wave is not shown to arise from some delta rho.
  - Such a delta rho is in ass:EE's class ("preserve the local vacuum character").

  Both are part of the STRUCTURAL route (Remaining open step 1).
- **"There" replaces "away from sources".** The quadratic-action hypothesis already excludes sources near D.

**F2: the explicit witness.**
- **Choice of k.** Take a nonzero real k^mu with k.k = -m_T^2. A spatial rotation takes its spatial part onto the z-axis, so k^mu = (w, 0, 0, q) with m_T^2 = w^2 - q^2. This covers timelike (|w| > |q|), spacelike (|w| < |q|) and null (|w| = |q| != 0) k.
- **The polarization.** Take eps_12 = eps_21 = 1, all other components zero (indices down).
  - It is traceless: eta^{mu nu} eps_{mu nu} = 0, because eps has no diagonal entry.
  - It is transverse: k^mu eps_{mu nu} = k^1 eps_{1 nu} + k^2 eps_{2 nu} = 0, because k^1 = k^2 = 0.
  - It is nonzero.
- **The plane wave.** For T^0 = eps cos(k.x), d^mu T^0_{mu nu} = -sin(k.x) k^mu eps_{mu nu} = 0. So E[T^0] = box T^0 = -k.k T^0 = m_T^2 T^0, and T^0 solves eq:FP-eom. Since E - m^2 T = 0, its traceless projection also vanishes.
- **The contraction the proof uses.** The proof needs the tensor E(p) = m_T^2 T(p) to be not proportional to eta when m_T != 0. With T(p) = eps, E(p)_{uu} = m_T^2 eps_{uu} = 2 m_T^2 u^1 u^2. This is 0 for u_a = (1,0,0,0) and 8 m_T^2 for u_b = (3,2,2,0), which is unit timelike since -9 + 4 + 4 = -1. So the axis-difference step of the proof is non-trivial for this witness exactly when m_T != 0. At m_T = 0 the contraction vanishes for every axis, consistent with the witness meeting eq:ward at m_T = 0 (F3).
- **The rotation step is needed.** The same eps with k = (2,1,0,0) is not transverse; this is a positive control in the script.

**F3.** This is a wording correction only. The m_T = 0 satisfiability and m_T != 0 unsatisfiability are those checked in round 1 and re-checked by the gatekeeper.

**Literature.** No new citations and no new literature claims.

## Claim classification

Round 1's table stands, with these rows changed:

| Claim | Class |
|---|---|
| Existence of a witness chi eps cos(k.x) for every real m_T^2: after a rotation k is in the (t,z)-plane and eps_12 = eps_21 = 1 is traceless, transverse and nonzero; allowed by lem:arbitrary | established derivation (onshell_check_r2.py) |
| For the F2 witness, E(0)_{uu} is axis-dependent iff m_T^2 != 0 (difference 8 m_T^2 between u_a and u_b) | established (onshell_check_r2.py) |
| First-order state variations of a block whose dynamics near D is eq:FP are on-shell variations (Ehrenfest direction only) | conditional (block dynamics near D = eq:FP) |
| Every on-shell variation, or the proof's witness, is a state variation in ass:EE's class | unresolved; STRUCTURAL; not claimed (removed from text by F1) |
| Round-1 row "5-dimensional TT polarisation space" | still true (onshell_check.py section A, dim TT = 5) but no longer stated in the payload |

## Proposed changes

**File: `chapters/ch07-massless-tensor.tex` (only file).**
- **PRE:** sha1 e7f71f3156641e3b8f7573992653303fc8915962, 23116 B (live; re-hashed this round; pinned in the generator).
- **POST:** sha1 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb, 27976 B (+4860 B = P1 4733 B + P2 127 B). The generator and the independent line splicer agree, and both are byte-equal to `ch07-massless-tensor-spliced-r2.tex`. Bare LF 0, bare CR 0.
- **New label:** prop:mT-onshell only. It is defined once in POST and referenced twice (P1 scoping paragraph, P2).
- **Refs:** the same set as round 1 (thm:mT, eq:deltaA-G, eq:Top-norm, eq:ward, eq:FP-eom, eq:ball-moment, lem:point, lem:arbitrary, eq:FP, def:allowed, ass:EE, sec:status-B). All of them are verified by the generator, which checks that every ref in POST resolves.
- **Kept verbatim:** everything else in ch07, including thm:mT, Hypothesis 6, eq:Top-norm, lem:arbitrary, lem:point, the Remark, the Exercises, and the item-268 text.

**P1: new proposition, proof and scoping paragraph.**
- **Placement:** spliced immediately before the anchor `\section{Two transverse-traceless polarizations}`. The anchor occurs once (PRE L382) and is preceded by a blank line.
- **Source:** `payload_prop_r2.tex`, sha1 d794d0ae286ec40d3b4f9b5ca76f1da0a922e7f3, 4646 B LF source; CRLF-converted by the kit.
- **Construction:** the source is payload_prop_r1.tex with review-r1's F1, F2 and F3 OLD -> NEW pairs applied verbatim. The generator asserts byte equality, and a one-word drift control fires for each pair.

```latex
\begin{proposition}[On-shell form of Theorem~\ref{thm:mT}]
  \label{prop:mT-onshell}
  Assume Hypotheses~1--3 and~5 of Theorem~\ref{thm:mT} and the
  identity~\eqref{eq:deltaA-G} with \(c\neq0\), but neither the
  normalisation~\eqref{eq:Top-norm} nor~\eqref{eq:ward} for all allowed
  variations. Let the bulk stress response in~\eqref{eq:ward} be
  \(\lambda(\mathcal{E}_{\mu\nu}[T]-m_T^2T_{\mu\nu})\), up to a multiple
  of \(\eta_{\mu\nu}\), for some constant \(\lambda\), which may be
  zero. Let \(T_{\mu\nu}\) be an allowed tensor variation that
  solves~\eqref{eq:FP-eom}, or its traceless projection, on a
  neighbourhood \(N\) of an event \(p\), with \(T_{\mu\nu}(p)\neq0\).
  If~\eqref{eq:ward} holds for this variation on every small diamond
  centred at \(p\), up to its \(O(\ell^6)\) remainder and a term
  independent of the axis, then \(m_T^2=0\). Such a variation exists
  for every real value of \(m_T^2\).
\end{proposition}

\begin{proof}
  On \(N\) the tensor \(\mathcal{E}_{\mu\nu}[T]-m_T^2T_{\mu\nu}\) is a
  multiple of \(\eta_{\mu\nu}\), so for every \(\lambda\) the stress
  response is a multiple of \(\eta_{\mu\nu}\) there. By~\eqref{eq:ball-moment}
  a term \(f\eta_{\mu\nu}\) contributes
  \(-\tfrac{4\pi\kappa}{15}\ell^4f(p)+O(\ell^6)\), which does not depend
  on the axis \(u^\mu\). With~\eqref{eq:deltaA-G}
  and~\eqref{eq:ball-moment}, \eqref{eq:ward} for diamonds centred at
  \(p\) inside \(N\) reads
  \[
    \frac{c}{16\pi\Geff}\,\frac{4\pi\kappa}{15}\,\ell^4\,
    \mathcal{E}_{\mu\nu}[T](p)\,u^\mu u^\nu
    +s(p,\ell)
    =O(\ell^6),
  \]
  with \(s\) independent of \(u^\mu\). The difference for two axes,
  divided by \(\ell^4\), gives in the limit \(\ell\to0\) that
  \(\mathcal{E}_{\mu\nu}[T](p)u^\mu u^\nu\) does not depend on
  \(u^\mu\), so \(\mathcal{E}_{\mu\nu}[T](p)=a\,\eta_{\mu\nu}\) for some
  \(a\), as in the proof of Lemma~\ref{lem:point}. On \(N\) the tensor
  \(\mathcal{E}_{\mu\nu}[T]-m_T^2T_{\mu\nu}\) is a multiple of
  \(\eta_{\mu\nu}\), so \(m_T^2T_{\mu\nu}(p)=b\,\eta_{\mu\nu}\) for some
  \(b\). Its trace gives \(b=0\), because \(T_{\mu\nu}\) is traceless.
  Hence \(m_T^2T_{\mu\nu}(p)=0\), and \(T_{\mu\nu}(p)\neq0\) gives
  \(m_T^2=0\).

  For existence, take a nonzero real \(k^\mu\) with
  \(k_\mu k^\mu=-m_T^2\) and a nonzero real constant symmetric
  \(\epsilon_{\mu\nu}\) with \(\epsilon^\mu{}_\mu=0\) and
  \(k^\mu\epsilon_{\mu\nu}=0\); after a rotation \(k^\mu\) lies in the
  \((t,z)\)-plane, and \(\epsilon_{12}=\epsilon_{21}=1\), all other
  components zero, is such a tensor. Then
  \(T^0_{\mu\nu}=\epsilon_{\mu\nu}\cos(k\cdot x)\) has
  \(\partial^\mu T^0_{\mu\nu}=0\) and
  \(\mathcal{E}_{\mu\nu}[T^0]=\square T^0_{\mu\nu}\), which equals
  \(m_T^2T^0_{\mu\nu}\),
  so it solves~\eqref{eq:FP-eom} and its traceless projection, and
  \(T^0_{\mu\nu}(0)=\epsilon_{\mu\nu}\). Let \(\chi\) be smooth with
  compact support and equal to one on a neighbourhood of \(p=0\). Then
  \(\chi T^0_{\mu\nu}\) is allowed by Lemma~\ref{lem:arbitrary} and has
  the stated properties.
\end{proof}

The proof uses the stress response only on a solution, where it
vanishes up to a multiple of \(\eta_{\mu\nu}\) for every \(\lambda\);
this is why neither~\eqref{eq:Top-norm} nor the coefficient \(\lambda\)
enters. For \(m_T=0\) a transverse traceless variation, for which
\(\mathcal{E}_{\mu\nu}[T]=0\) near \(p\), meets the conditions placed
on the variation, \eqref{eq:ward} included; for \(m_T\neq0\) no
variation meets them. The variation
\(\chi T^0_{\mu\nu}\) of the proof has \(\partial^\mu T^0_{\mu\nu}=0\)
near \(p\), so the proof uses neither the Fierz--Pauli constraints
nor the five-polarization count,
which are not established for the NAMCG tensor block. A local
Lorentz-covariant bilinear coupling of a traceless symmetric tensor to
a scalar or a vector sources that field only through
\(\partial^\mu T_{\mu\nu}\), so near \(p\) that variation sources
neither \(\psi\) nor \(A_\mu\); a coupling to \(\omega_\mu\) is
excluded only by the gauge fixing in the proof of
Lemma~\ref{lem:arbitrary}. If the dynamics of the block near the diamond is the quadratic
action~\eqref{eq:FP}, expectation values of the block in a state solve
the traceless projection of~\eqref{eq:FP-eom} there, so first-order
variations of the state give variations of the kind used here;
Definition~\ref{def:allowed} does not impose this restriction. Proposition~\ref{prop:mT-onshell}
does not derive that Assumption~\ref{ass:EE} applies to such
variations, or the first law with an \(O(\ell^6)\) remainder for the
non-conformal tensor block, and Problem~B
(Section~\ref{sec:status-B}) remains open.
```

**P2: Strategy paragraph, replace-once. Unchanged from round 1.** OLD (occurs once in PRE, ch07 L48, kept as the first line of NEW):
```latex
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
```
NEW:
```latex
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
For variations that solve~\eqref{eq:FP-eom} near the diamond no
normalisation is needed (Proposition~\ref{prop:mT-onshell}).
```

**r1 -> r2 diff (P1 source; P2 identical):**

| Pair | Location | r1 text (abridged) | r2 text (verbatim from review-r1) | Bytes |
|---|---|---|---|---|
| F2 | proof, existence paragraph | "for each such k^mu these eps form a five-dimensional space. Then" | "after a rotation k^mu lies in the (t,z)-plane, and eps_12 = eps_21 = 1, all other components zero, is such a tensor. Then" | 121 -> 180 (+59) |
| F3 | scoping paragraph, sentence 2 | "For m_T=0 the hypotheses are satisfied by a transverse traceless variation, ...; for m_T != 0 no variation satisfies them." | "For m_T=0 a transverse traceless variation, ..., meets the conditions placed on the variation, eq:ward included; for m_T != 0 no variation meets them." | 185 -> 221 (+36) |
| F1 | scoping paragraph, penultimate sentence | "For a block whose dynamics ... away from sources, so the variations used here are those that a variation of the state produces near the diamond; def:allowed does not impose this restriction." | "If the dynamics of the block near the diamond is the quadratic action eq:FP, expectation values ... solve the traceless projection of eq:FP-eom there, so first-order variations of the state give variations of the kind used here; def:allowed does not impose this restriction." | 354 -> 327 (-27) |
| total | P1 | 4578 B LF source / 4664 B CRLF | 4646 B LF source / 4733 B CRLF | +68 / +69 |
| POST | ch07 | b74026f4... / 27907 B | 0f94c11d... / 27976 B | +69 |

**Fence handling.** Each review fence body ends with the newline before its closing ```. The snippets are sentence-bounded, and F1 and F3 continue mid-line in the payload. So that single terminal LF is dropped from both OLD and NEW; F2's OLD and NEW both end at "Then", and the newline after it is kept. Apart from that one character, each review NEW string is reproduced byte for byte. Two rebuilds confirm this: the generator's regex extraction and the independent splitter's `split('```latex\n')` rebuild.

**Source-line note.** F1's NEW starts mid-line after "Lemma~\ref{lem:arbitrary}. " and ends before " Proposition~\ref{prop:mT-onshell}". Two source lines are therefore longer than 80 characters. That affects only the .tex source; the typeset output has no Overfull box (certificate). The lines were not reflowed, so the review bytes are preserved verbatim.

**Numbering note.** Unchanged from round 1: proposition shares the theorem counter, and every reference goes through \ref.

## Verification scripts

All paths are under `proposals/269-thm-mT-on-shell/`. Run every command from the repository root. No round-1 file was modified.

**Round-1 mathematics (unchanged, still valid):** `python -u proposals/269-thm-mT-on-shell/onshell_check.py [seed]`. Expected: 46 PASS, 8 CTRL-FIRED, 0 FAIL, `ALL PASS` (gatekeeper re-ran it at seeds 777123 and 4242).

**F2 witness check (new):** `python proposals/269-thm-mT-on-shell/onshell_check_r2.py [seed]` (sha1 74496fe4c99ee6a8f113f3faa7562907c3fd6d62). Outputs: `onshell_check_r2.out` (default seed 20261222) and `onshell_check_r2_seed4242.out`. Runtime is a few seconds.
- **Coverage:** 9 momenta, each with k = (w,0,0,q).
  - standard frames: rest timelike (2,0,0,0), spacelike (0,0,0,3), null (1,0,0,1);
  - random rational: 2 timelike, 2 spacelike, 2 null (one with q = -w).
- **Per momentum, all PASS:** sym, traceless, transverse, div, onshell (E - m^2 T^0 = 0), tproj (traceless projection = 0), nonzero (T^0(0) = eps), not_eta, axis (E(0)_uu axis-dependent iff m^2 != 0), and `contraction difference equals 8 m^2`.
- **Positive controls, all FIRED:**
  - traceless detector (eps_11 = 1);
  - transverse detector (eps_03 = eps_30 = 1 with k = (2,0,0,1));
  - rotation-needed (eps_12 with k = (2,1,0,0) is not transverse);
  - wrong-sign mass detector;
  - nonzero detector (eps = 0);
  - axis detector;
  - not-eta detector (eps = eta is rejected).
- **Extra PASS:** eta_uu = -1 for both axes, so an eta term is axis-independent.
- **Expected last lines, both seeds:** `SUMMARY: 91 PASS, 7 CTRL-FIRED, 0 FAIL` and `ALL PASS`.
- **Invariant:** `INFO rest timelike m^2=4  E(0)_uu(u_b)-E(0)_uu(u_a) = 32 (= 8 m^2)`; null cases give 0.

**Payload generator:** `python proposals/269-thm-mT-on-shell/make_payload_r2.py` (sha1 ed89fb1d73e0e6ede9ad64cc52d2e1e53e572bcf), rc 0, output in `make_payload_r2.out`.
- **Extraction and verbatim checks:**
  - `F1: OLD 354 B found once -> NEW 327 B (delta -27)`, `F2: OLD 121 B found once -> NEW 180 B (delta +59)`, `F3: OLD 185 B found once -> NEW 221 B (delta +36)`;
  - `F1/F2/F3 NEW byte-equal in r2 source: yes`;
  - `CTRL-FIRED drift F1 (one word 'there' changed)`, `... F2 ('tensor')`, `... F3 ('meets')`.
- **r1-only wording:** 5 phrases are asserted absent from r2 ("five-dimensional space", "away\nfrom sources", "the variations used here are those", "the hypotheses are satisfied by a transverse", "no variation satisfies them"). Each has a control that FIRED, showing the phrase is present in r1.
- **Output source:** `payload_prop_r2.tex sha1 d794d0ae286ec40d3b4f9b5ca76f1da0a922e7f3 4646 B (LF source)`.
- **Guards, P1 and P2:** `payload guards: CLEAN`, `html-entity P1/P2: CLEAN` (each control FIRED), `escape-survival P1/P2: OK` (backslash-survival control FIRED for each). The extra status-label and closed-word guards FIRED their controls. Every kit control is FIRED for both payloads, and the wrong PRE pin is rejected.
- **Control count: 56 CTRL-FIRED lines, 0 CTRL-DEAD.** That is 41 kit plus 15 local.
- **Splice lines:**
  - `INS   sha1 2f0525233dcf07185456158814768bdaef5c66ea  4733 B  CRLF=86`;
  - `anchor PRE line 382, POST line 468`;
  - `edit P2: OLD count 1; old 68 B -> new 195 B (delta +127)`;
  - `POST refs all resolve; prop:mT-onshell defined once; refs to it in POST: 2`.
- **Final lines:** `POST  chapters/ch07-massless-tensor.tex sha1 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb 27976 B`, then `GENERATOR OK`.

**Independent POST:** `python proposals/269-thm-mT-on-shell/indep_post_r2.py` (sha1 f03e3b339f609b7555375633b9647204f81cfded). It does not import the kit. It rebuilds the r2 source from payload_prop_r1.tex and the six review fences with a split-based parser and checks it against payload_prop_r2.tex. Then it does a line-list splice from live PRE. Output in `indep_post_r2.out`.
- `r2 source rebuilt from r1 + review fences equals payload_prop_r2.tex: True`.
- `POST sha1 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb 27976 B; equals spliced-r2: True | bare LF 0 bare CR 0`.

**Proposal block check:** `python proposals/269-thm-mT-on-shell/check_block_r2.py`. It asserts that the P1 latex fence in this file is byte-equal to payload_prop_r2.tex. Expected: `proposal-r2 P1 block == payload_prop_r2.tex: True`.

**Certificate (out-of-repo):** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/269-thm-mT-on-shell/ch07-massless-tensor-spliced-r2.tex --probe "On-shell form of Theorem" --probe "no normalisation is needed" --probe "Such a variation exists" --probe "meets the conditions placed" --probe "first-order variations of the state give" --probe "is such a tensor"`. Output in `cert_r2.out`.
- `0f94c11d25654e6c1f33da7a9be830f8cb9f31bb chapters/ch07-massless-tensor.tex (27976 B)`.
- rc [0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0.
- **Overfull hbox total 0, > 2.0pt 0, max 0.000pt.**
- 627 pages, 4424708 B. All six probes = 1; three of them are new F1/F2/F3 phrases.
- git diff --check rc 0, control FIRED; scratch trees removed; `CERT PASS`.
- The base tree is the working tree, including the uncommitted items 266-268.

**Artifacts:**
- `payload_prop_r2.tex`: sha1 d794d0ae286ec40d3b4f9b5ca76f1da0a922e7f3.
- `ch07-massless-tensor-spliced-r2.tex`: sha1 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb.
- `review-r1.md`, the source of the fences: sha1 f8cd21a1a4094ceeaad6e46161580de754e9849c.
- Round-1 files are untouched: `payload_prop_r1.tex` (sha1 b3c821ed10e273fb7733c6facc44641ec13f50a3), make_payload_r1.py, indep_post_r1.py, spliced-r1, onshell_check.py.

## Decisions Taken

1. **Apply F1-F3 verbatim, with no reflow.** Byte equality with the reviewed snippets matters more than how the source lines look. The over-long source lines have no typeset effect (0 Overfull).
2. **Terminal fence newline.** Drop the newline that closes each fence from both OLD and NEW. This is the only reading under which every OLD occurs once in the r1 source, because the snippets are sentence-bounded and continue mid-line. It is applied identically by two independent parsers.
3. **Use a separate add-on script (onshell_check_r2.py)** for the witness instead of editing onshell_check.py. This keeps round 1's hash-pinned script and outputs auditable.
4. **Routed follow-ups recorded here, not in the manuscript**, as the review directs. See Remaining open step.

## Milestone assessment

Routine, as in round 1 and as the gatekeeper's r1 verdict found (MILESTONE: none). The result removes the posit eq:Top-norm only on a restricted variation class, and that restriction is not derived. No critical-path step is derived.

## Status-label recommendation

- **Critical-path set:** A, B, C, D1, E, F, G-derived, N.
- **Affected label:** Problem B, context only, **unchanged** (OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL).
- **Proposed label changes:** none. The only new LaTeX label is prop:mT-onshell.

## Author decision needed

None for this package. The STRUCTURAL item below goes to the fundamentality agent; the author decides only if it is pursued.

## Remaining open step

Ranked derivation-first, as in review-r1.

1. **STRUCTURAL (fundamentality agent):** the state-variation / on-shell reading of ass:EE, def:allowed and prop:ward.
   - **Why it matters.** This is the only route by which thm:mT itself can drop eq:Top-norm. It must show, or posit as a core reading, that ass:EE's variations are state variations. By the Ehrenfest direction (F1) these are then on-shell. It must also settle the converse question for the class the proof uses, that is, whether a cut-off TT plane wave is realised by an admissible delta rho.
   - **Gatekeeper observation, recorded.** The witness is allowed. So thm:mT's Hypothesis 4 (eq:ward for all allowed variations) already implies H4' (eq:ward for one on-shell variation) for any lambda, and the posit eq:Top-norm is logically redundant in thm:mT. That redundancy is vacuous, however. Item 268 showed that Hypothesis 4 with lambda != -c/(16 pi G_eff) is unsatisfiable over the off-shell allowed class, so the implication is between a vacuous premise and the conclusion. The STRUCTURAL restriction is what turns this into a non-vacuous statement.
   - **Emergence.** The route constrains the class of condensate variations and introduces no metric.
2. **D1-gated:** show that the 2-dimensional space of TT -> omega_{m[ab]} couplings vanishes after the gauge fixing in lem:arbitrary, or that omega is an auxiliary locked to the frame. Transferable finding for D1: symmetry alone permits these couplings (onshell_check.py section F, dim 2).
3. **Problem N / Chapter 9 lead (R8), kept out of the manuscript:** on-shell exclusion of every massive TT pole. This holds only while eq:first-law carries the area term alone. The next calculation is to add the higher-curvature entropy terms at order l^2 delta R and redo the axis argument. It enters the manuscript only after that calculation.
4. **Upstream, unchanged:** Problem B, that is, Assumption EE and its O(l^6) first law for the non-conformal tensor block. prop:mT-onshell consumes them as hypotheses.
5. **Still routed from item 268:** F7, F8, F10 and F9, unchanged from round 1.

## Special instructions for the gatekeeper

- **Re-check:**
  - that each of F1, F2 and F3 in payload_prop_r2.tex is byte-equal to your review-r1 snippet, apart from the terminal fence newline (Decisions 2). The generator and indep_post_r2.py both assert this;
  - that P2 is unchanged;
  - that the F2 witness is traceless, transverse and nonzero, and that its contraction is axis-dependent iff m_T != 0, for all three causal types (onshell_check_r2.py; run an off-default seed);
  - POST 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb / 27976 B from live PRE e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B;
  - the certificate: 0 undefined, Overfull > 2pt = 0.
- **Do not assert:**
  - that thm:mT's posit is removed;
  - that def:allowed or prop:ward is restricted;
  - that the proof's witness is a state variation in ass:EE's class;
  - that omega decoupling, Assumption EE or the non-conformal first law is derived;
  - any label change.
