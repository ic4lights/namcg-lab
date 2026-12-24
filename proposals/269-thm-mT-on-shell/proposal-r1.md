# Proposal 269-thm-mT-on-shell, round 1

## Result

**Positive, conditional, and posit-free.** Under Hypotheses 1-3 and 5 of thm:mT and the corrected geometric identity eq:deltaA-G (c != 0), it is shown that m_T^2 = 0 whenever eq:ward holds on the small diamonds centred at one event p for **one** allowed tensor variation that solves eq:FP-eom (or its traceless projection) near p and is nonzero at p. Neither eq:Top-norm nor any value of the response coefficient lambda (lambda = 0, 1, 2/c, -2/c, ...) is used. A variation of this kind is shown to exist for every real m_T^2. Item 268 left three obligations; here is how each comes out.

- **(d1) Discharged without changing def:allowed.** No compactly supported *global* solution is needed. The Ward identity on diamonds at p sees only the variation on a neighbourhood N of p. The cut-off TT plane wave chi * eps cos(k.x), with k^2 = -m_T^2 and chi = 1 on N, is compactly supported, smooth, traceless and symmetric. It is therefore allowed by lem:arbitrary as written, and it solves eq:FP-eom exactly on N. One nonzero witness at one event suffices, so lem:arbitrary's "rich family" and per-diamond independence are not used.
- **(d2) Discharged for psi and A_mu; the omega sector is bounded.** Every local Lorentz-covariant bilinear coupling of a traceless symmetric T to a scalar or a vector sources it only through d^mu T_{mu nu}. Equivalently, the little-group-equivariant maps TT_k -> scalar and TT_k -> vector are zero; this is checked for timelike and spacelike k. So the witness, which is transverse near p, does not source psi or A_mu there. For an omega_{m[ab]}-type target the equivariant maps form a 2-dimensional space, so symmetry alone does **not** exclude omega mixing. That case rests on the unchanged gauge-fixing claim in the proof of lem:arbitrary (Hypothesis 3), and it is gated on D1.
- **(d3) Discharged by showing the constraint structure is not needed.** The witness satisfies d^mu T_{mu nu} = 0 and dd T = 0. It solves both the unrestricted eq:FP-eom and the traceless projection (the Euler-Lagrange equation of the trace-constrained action eq:FP, ch07 L117-121). On the traceless-projection shell the response lambda(E - m^2 T) is a pure trace, and the axis-difference step of lem:point removes it. The minimal statement needed is that the block equation near p has TT plane-wave solutions at k^2 = -m_T^2. This is derived for eq:FP, and more generally for any Lorentz-covariant two-derivative operator a box T + b(dd-terms) + c' eta ddT - M^2 T with a != 0 (script section B). Neither the FP constraints nor the five-polarisation count enters.

**Circularity check.** The conclusion is not assumed.
- The hypotheses do not mention m_T. They require eq:ward for a solution of the block's own field equation.
- At m_T = 0 they are **satisfiable**: a TT wave packet has E = 0 near p, the response vanishes, and kappa delta A|_V = O(l^6).
- At m_T != 0 they are **unsatisfiable**: every nonzero witness gives E(p) = m_T^2 T(p), which is traceless and nonzero, so it is not proportional to eta.
- Compare the off-shell class of item 268, where the hypotheses are unsatisfiable for **every** m_T (vacuous). The on-shell class is the consistent one, and it selects m_T = 0.

**What the result physically is.** It is said plainly so as not to oversell it. On a solution the block carries no first-order stress, so eq:ward reduces to delta G_uu[cT](p) = O(l^6), which is the source-free linearized Einstein equation for h = cT. A Fierz-Pauli mass is incompatible with that. The content is therefore "entanglement equilibrium (Jacobson's first law) plus the block being the metric perturbation forces the block's free dynamics to be massless". It does not derive Assumption EE, its O(l^6) first law for the non-conformal block, or Problem B.

**Payload.** ch07 only. There are two edits:
- P1 is a new Proposition prop:mT-onshell with its proof and one scoping paragraph, spliced before `\section{Two transverse-traceless polarizations}`.
- P2 is a one-sentence pointer in the Strategy paragraph.

thm:mT, its Hypothesis 6, eq:Top-norm, the Remark and the ch06 bridge are left unchanged; each remains true as written. No status, priority or completion label changes. The only new label is prop:mT-onshell.

## Target and status

- **Target.** The on-shell reformulation of thm:mT (review-268-r1 relaxation 1; proposal-268-r3 obligations (d1)-(d3); frontier edge `thm-mT.on-shell-reformulation`, rank 1, untried).
- **Context problem B.** appH L2201-2204, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L124 reads "*CRITICAL PATH; OPEN.*" The two sources agree; no discrepancy.
- **Original target of B** (ch17 L122-139). Derive delta S_D = 0 at fixed volume for the non-conformal tensor block from the microscopic action, without an already-existing metric. ch17 names Assumption EE "the physical engine of Theorem~\ref{thm:mT}".
- **thm:mT.** It carries no ledger label. It appears at ch17 L34-35 under "closed as arguments from named hypotheses".
- **Critical-path set** (ch17 L19-40, L115-117, and appH): A, B, C, D1, E, F, G-derived, N. Unchanged.
- **Dependencies used:**
  - ch06: eq:ball-moment and the fixed-volume delta A|_V display (item 267), eq:ward / prop:ward, def:allowed;
  - ch07: eq:FP, eq:FP-eom, eq:einstein-op, eq:deltaA-G (item 268), lem:arbitrary, lem:point.
- **Classification.** The new proposition is PROGRAMME-CONDITIONAL: a conditional theorem from named hypotheses that is posit-free with respect to eq:Top-norm. Its algebra and geometry are DERIVED.

## Source reading

Digest plus targeted reads; this is not a full scan. The 3(c) assessment is given at the end of this section.

- **Pins.** `python scripts/make_digest.py --check` printed DIGEST CURRENT. Because the tree is dirty with items 266-268, that check is vacuous, so the pins were re-hashed live. ch07 sha1 e7f71f3156641e3b8f7573992653303fc8915962, 23116 B, equal to the dispatch pin and to the item-268 POST.
- **Read in full:**
  - chapters/ch07-massless-tensor.tex (all 527 lines);
  - ch06 L55-513, which covers ass:EE, eq:vol-exp, eq:HD-boost, eq:first-law, eq:ball-moment and the delta A|_V display, eq:first-law-zero, def:allowed, sec:ch6-does-not, prop:ward/eq:ward and sec:ch6-bridge;
  - ch17 L19-45 and L115-140;
  - appH L2198-2215 (Problem B head);
  - appH L2280-2305 (the lem:arbitrary / def:allowed use site);
  - ch02 L165-185 (eq:T-def);
  - MILESTONE.md;
  - proposals/268: proposal-r3.md in full, review-r1.md (F3 and the ranked relaxations, in targeted reads), and the head of review-r2/r3 via proposal-r3 and the ledger;
  - ledger ## 268;
  - frontier.yaml post268 entries and the edge `thm-mT.on-shell-reformulation`;
  - SME scout 20261222-0934, grepped for tensor-mass / on-shell content (none relevant beyond the O(l^4)/O(l^6) remark already integrated by item 267).
- **label_index** (`label_index_r1.out`) was run for thm:mT, lem:arbitrary, def:allowed, eq:FP-eom and eq:Top-norm. The use sites bearing on the claim were read: ch06 L430/455 (prop:ward), ch06 L509 (bridge), ch07 Strategy, the Remark, Exercise 4, and appH L2288/L2300.
- **Unreadable files:** none.
- **3(c) assessment.** The package adds a new proposition with its own hypotheses. It changes no definition, assumption, scope statement or status passage: thm:mT, def:allowed, ass:EE and prop:ward are untouched. 3(c) should therefore not be triggered. The gatekeeper decides, because the proposition restates thm:mT's hypothesis set in a new form. The next 3(a) rotation is at ordinal 187.

## Research and reasoning

Conventions are signature (-,+,+,+), box = -d_t^2 + nabla^2, and E[T] as in ch07 eq:einstein-op. Write k := c/(16 pi G_eff), which is nonzero because c != 0.

**R1. The Ward identity on a variation that solves the block equation near p.**
- Let T solve on N either (i) E - m^2 T = 0 (eq:FP-eom, the unrestricted FP equation at h = T), or (ii) E - (1/4) eta tr E - m^2 T = 0 (the Euler-Lagrange equation of the trace-constrained eq:FP, ch07 L117-121).
- In both cases E - m^2 T = phi eta on N, with phi = 0 in case (i) and phi = tr E/4 in case (ii).
- The response lambda(E - m^2 T) + (pure trace), which is the form written in sec:ch7-substitution, is then a pure trace f eta on N **for every lambda**.
- By eq:ball-moment with X = f eta, X_uu = -f, so the response contributes -(4 pi kappa/15) l^4 f(p) + O(l^6), independently of u. Script D checks u.u = -1 for 5 axes, and X_uu = -f for all of them.
- With eq:deltaA-G and eq:ball-moment, eq:ward on diamonds centred at p reads
  k (4 pi kappa/15) l^4 E_uu(p) + s(p, l) = O(l^6),
  where s collects the axis-independent pieces (the trace response and a possible non-conformal scalar term, as admitted in lem:point).
- **Axis difference.** E_uu(p) - E_vv(p) = O(l^2) -> 0, so E_uu(p) is constant on unit timelike u. Hence E(p) = a eta (script E: 11 random rational unit timelike axes give a kernel of dimension 1 spanned by eta; control: 4 axes leave more free).
- **Conclusion.** On N, E = m^2 T + phi eta, so m^2 T(p) = (a - phi(p)) eta =: b eta. Taking the trace, 0 = m^2 tr T(p) = 4b, so b = 0 and m^2 T(p) = 0. Since T(p) != 0, m^2 = 0. Script E (exact) checks this; control: without tracelessness, T(p) proportional to eta survives.

**R2. (d1) Existence, with no PDE theory and no change to def:allowed.**
- **The wave.** For real m^2 pick a real k != 0 with k.k = -m^2 (timelike for m^2 > 0, spacelike for m^2 < 0, null for m^2 = 0). The real symmetric eps with eps^mu_mu = 0 and k^mu eps_{mu nu} = 0 form a 5-dimensional space in all three cases (script A, exact nullspace at 6 momenta per seed, two seeds).
- **It solves both equations.** T^0 = eps cos(k.x) has tr T^0 = 0, d^mu T^0_{mu nu} = 0, dd T^0 = 0, and E[T^0] = box T^0 = -k^2 T^0 = m^2 T^0. So E - m^2 T^0 = 0 and the traceless projection vanishes too (script A, exact). Control: a non-transverse traceless polarisation violates eq:FP-eom.
- **The cut-off.** chi T^0, with chi in C_c^infinity and chi = 1 on N containing p = 0, is a smooth, compactly supported, traceless, symmetric variation. lem:arbitrary as written calls it allowed. It solves the equation on N, and T(0) = eps != 0.
- **Why the old obligation disappears.** Item 268 noted that a compactly supported global solution vanishes by uniqueness of the Cauchy problem. That is still true, but the Ward identity is local: eq:ball-moment and delta A|_V depend only on the variation on a neighbourhood of the diamond. A **locally** on-shell variation is enough.
- **Alternative, not used in the payload.** A global spatially compact solution exists as Pi-projected Klein-Gordon data, T = P^{TT}(d) phi with (box - m^2) phi = 0 and Pi = eta - dd/m^2. It is not needed, because it would require reading def:allowed(2) per Cauchy slice.

**R3. (d2) Block independence under the on-shell restriction.**
- **What is and is not needed.** The witness is supported on the tensor block alone. The Ward identity for it involves only T, through eq:deltaA-G and the T-response, so independence matters only for whether a T-only variation is a legitimate solution of the full quadratic dynamics near p. That holds if the T-only configuration does not source the other blocks on N.
- **Scalar and vector blocks.** A local Lorentz-covariant bilinear coupling has a source J = C(d) T, linear in T and Lorentz-covariant. In momentum space C is built from k, eta and epsilon.
  - A scalar can only be k^a k^b T_ab, times a function of k^2. An epsilon contraction with a symmetric T vanishes, and so does the trace.
  - A vector can be k^a T_{a rho} f, k_rho (kkT) g, or epsilon terms. In the epsilon terms T's indices go into the epsilon (zero by symmetry) or contract with k (a divergence).
  - So every such source is a differential operator applied to d^mu T_{mu nu}, which vanishes on N.
- **The same fact by Schur's lemma.** At fixed non-null k, a covariant C restricted to TT_k is equivariant under the little group. Script F computes the dimension of equivariant maps TT_k -> scalar and TT_k -> vector to be 0 for timelike and spacelike k (exact rank). Controls fire: identity TT_k -> traceless symmetric has dim >= 1, and full traceless symmetric -> vector has dim >= 1 (k.T).
- **Omega (bounded).** For an omega_{m[ab]} target the dimension is 2 (numerical SVD rank, both k types). Couplings such as omega^{m a b} d_a T_{m b} are not excluded by symmetry. The T-only witness is legitimate with respect to omega only through the unchanged claim in the proof of lem:arbitrary, that "gauge fixing of ... local Lorentz transformations removes ... omega-mixing at this order". Alternatively, omega is auxiliary and locked to the frame, so that its induced variation is part of the T-variation. Both are Hypothesis-3 / D1 content, which is not derived here.
- **def:allowed(3) and the FP constraints.** The FP constraints (d.T = 0, tracelessness) are conditions on T alone. They impose no relation between blocks, and the witness satisfies them. They therefore do not affect the cross-block independence of def:allowed(3). Within the tensor block, lem:arbitrary's "independently in each small diamond" is not used.

**R4. (d3) The minimal statement about the NAMCG block's constraint structure.**
- **What the proof needs.** One nonzero variation that, near p, solves the block's linear field equation and on whose shell E - m^2 T is pure trace. The witness meets both requirements for:
  - the unrestricted FP equation;
  - the trace-constrained Euler-Lagrange equation, which is the equation of the action actually displayed in eq:FP;
  - any covariant two-derivative operator with a != 0. Script B: O[T] = a box T + b(d_m d^r T_rn + sym) + c' eta ddT - M^2 T vanishes on TT waves iff M^2 = -a k^2, for arbitrary b and c'; then E = (M^2/a) T on the wave.
- **Consequence.** The open question at ch07 L122-127 (whether the psi sector supplies the full FP trace sector and constraints) does not bear on prop:mT-onshell, and the proposition is stated so as not to need it. The text says so: "the proof uses neither the Fierz--Pauli constraints nor the five-polarization count".
- **Derivable from existing text?** Yes. The traceless-projection equation is the Euler-Lagrange equation of eq:FP (Hypothesis 5), as ch07 L117-121 records. No new hypothesis on the constraint structure is introduced.

**R5. Which hypothesis replaces eq:Top-norm.** thm:mT (as restated by item 268) uses Hypothesis 4 (eq:ward for **every** allowed variation, in the form of prop:ward) together with the posit eq:Top-norm in place of eq:T-def. prop:mT-onshell instead uses:
- **(H4')** eq:ward, up to its O(l^6) remainder and an axis-independent term, for **one** allowed variation that solves the block equation near p, with T(p) != 0;
- **(H6')** the response has the form lambda(E - m^2 T) mod eta for **some** lambda. This is already the form written in sec:ch7-substitution, and eq:T-def through h = cT gives lambda = 2/c (ch07 Remark). F7's first-order metric-stress reading gives lambda = 0, which is also covered.

H4' is weaker than Hypothesis 4: it applies the identity to a subclass of the allowed variations. H6' removes the posit; no normalisation and no matching c^2 = 32 pi G_eff is needed. So eq:Top-norm is **replaced by the restriction of eq:ward to locally on-shell variations**.

**R6. Is the on-shell class the right class? (Interpretation, conditional; recorded in the payload with its condition.)**
- **The argument.** ass:EE (ch06 L70-83) concerns "variations of the condensate that preserve the local vacuum character of rho", that is, variations of a state. For a block whose dynamics near D is the quadratic action eq:FP, the Heisenberg field obeys the linear Euler-Lagrange equation. One-point functions in any state therefore solve the traceless projection of eq:FP-eom away from sources (Ehrenfest at linear order). Hence state variations produce exactly the locally on-shell class, and the off-shell compactly supported T of lem:arbitrary are not one-point functions of state variations near D. This gives the on-shell class a principled status, and it explains the item-268 bounded no-go: prop:ward over the *full* off-shell allowed class, with the eq:T-def rule, is unsatisfiable for every m_T. In item 268 that is repaired by the posit, and here by the class restriction.
- **What is not decided.** Whether def:allowed / prop:ward should be **restated** to say this is a core-definition question. It is routed to the fundamentality agent as STRUCTURAL and is **not** done here. The payload says only "Definition~\ref{def:allowed} does not impose this restriction".

**R7. Literature.** No new citation is used. The underlying logic, that the first law of entanglement at fixed volume gives the linearized Einstein equation, is Jacobson 2016 (already cited in ch06/ch07; key Jacobson2016). It is not re-verified in this item because nothing new is attributed to it. The Ehrenfest/one-point-function statement in R6 is standard free-field theory, and no citation is attached.

**R8. A further finding for the record (not in the payload): higher-derivative extension.**
- **The argument.** If the block's linear equation is P(box) T = 0 on TT waves, with P a polynomial (higher-derivative terms, ch07 Remark "return in Chapter 9"), the same argument applies at every root -k^2 = mu of P with mu != 0. The TT wave at that root gives E(p) = mu T(p), which is traceless and nonzero. On the hypotheses of prop:mT-onshell, eq:ward would therefore exclude **every** massive TT pole, not only the FP mass.
- **Why it is not proposed.** eq:first-law contains only the area term. Higher-curvature (Wald-type) entropy corrections would add terms of order l^2 x delta(curvature) that are not in the present first law. The extension therefore holds only for eq:first-law as written.
- **Routing.** Recorded as a lead for Problem N (low-energy pole control) and Chapter 9.

## Claim classification

| Claim | Class |
|---|---|
| On solutions of eq:FP-eom or its traceless projection, lambda(E - m^2 T) is a pure trace for every lambda | established identity |
| eta-terms contribute an axis-independent -(4 pi kappa/15) l^4 f(p) to eq:ball-moment | established (from eq:ball-moment) |
| E_uu(p) independent of timelike u implies E(p) = a eta; then m^2 T(p) = b eta with tr T = 0 gives m^2 T(p) = 0 | established |
| eq:ward for one nonzero locally on-shell variation at p implies m_T^2 = 0 (prop:mT-onshell) | conditional result (H1-3, H5, eq:deltaA-G, H4', H6') |
| Existence of a witness chi eps cos(k.x) for every real m_T^2; 5-dimensional TT polarisation space; allowed by lem:arbitrary | established derivation |
| Hypotheses of prop:mT-onshell satisfiable at m_T = 0 and unsatisfiable at m_T != 0 (non-vacuous, non-circular) | established |
| Local covariant bilinear couplings of traceless T to a scalar or vector source them only through d.T | established (invariant-tensor enumeration; little-group Schur check) |
| omega-sector mixing is not excluded by symmetry (2-dimensional equivariant space); excluded only by the lem:arbitrary gauge-fixing claim | established (bounded); the exclusion is a hypothesis (H3 / D1) |
| The FP constraint structure and five-polarisation count are not used | established |
| State variations of a block with quadratic dynamics are locally on-shell (Ehrenfest) | conditional (block dynamics near D = eq:FP, no sources near D) |
| def:allowed / prop:ward should be restricted to on-shell variations | conjecture/proposal, STRUCTURAL, routed (not made) |
| Higher-derivative extension: every massive TT pole excluded | conditional lead (only for eq:first-law with area term alone); not in payload |
| Assumption EE, its O(l^6) first law for the non-conformal block, Problem B stationarity | unresolved (untouched) |

## Proposed changes

**File: `chapters/ch07-massless-tensor.tex` (only file).**
- **PRE:** sha1 e7f71f3156641e3b8f7573992653303fc8915962, 23116 B (live, pinned in the generator).
- **POST:** sha1 b74026f4e76adc3c909212b87cb475700e9e82fe, 27907 B (+4791 B = P1 4664 B + P2 127 B). The generator and the independent line splicer agree, and the result is byte-equal to `ch07-massless-tensor-spliced-r1.tex`. Bare LF 0, bare CR 0.
- **New label:** prop:mT-onshell. It is absent from every chapter in PRE (asserted) and defined once in POST. It is referenced twice: in P1's scope paragraph and in P2.
- **Refs used, all verified to exist uniquely:** thm:mT, eq:deltaA-G, eq:Top-norm, eq:ward, eq:FP-eom, eq:ball-moment, lem:point, lem:arbitrary, eq:FP, def:allowed, ass:EE, sec:status-B.
- **Kept verbatim:** everything else, in particular thm:mT and its proof, Hypothesis 6, eq:Top-norm, lem:arbitrary, lem:point, the Remark, the Exercises and the ch06 bridge.
- **Stale passages elsewhere: none made false.**
  - The Strategy sentence "For the metric stress they do not cancel; the cancellation is the normalisation ... posited in Theorem~\ref{thm:mT}" stays true, and P2 adds the pointer.
  - The ch06 bridge (E9 of item 268) stays true: it is conditional on the cancellation.
  - ch17 L34-35 ("m_T=0 from entanglement equilibrium plus Fierz--Pauli (Theorem~\ref{thm:mT})") stays true.
  - The F10 tier audit may later cite prop:mT-onshell (routed).

**P1: splice before the unique anchor `\section{Two transverse-traceless polarizations}` (PRE line 382; preceded by a CRLF blank line after `\end{remark}`).** Source: `payload_prop_r1.tex` (LF; applied as CRLF and ending in one blank line).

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
  \(k^\mu\epsilon_{\mu\nu}=0\); for each such \(k^\mu\) these
  \(\epsilon_{\mu\nu}\) form a five-dimensional space. Then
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
enters. For \(m_T=0\) the hypotheses are satisfied by a transverse
traceless variation, for which \(\mathcal{E}_{\mu\nu}[T]=0\) near \(p\);
for \(m_T\neq0\) no variation satisfies them. The variation
\(\chi T^0_{\mu\nu}\) of the proof has \(\partial^\mu T^0_{\mu\nu}=0\)
near \(p\), so the proof uses neither the Fierz--Pauli constraints
nor the five-polarization count,
which are not established for the NAMCG tensor block. A local
Lorentz-covariant bilinear coupling of a traceless symmetric tensor to
a scalar or a vector sources that field only through
\(\partial^\mu T_{\mu\nu}\), so near \(p\) that variation sources
neither \(\psi\) nor \(A_\mu\); a coupling to \(\omega_\mu\) is
excluded only by the gauge fixing in the proof of
Lemma~\ref{lem:arbitrary}. For a block whose dynamics near the diamond
is the quadratic action~\eqref{eq:FP}, expectation values of the block
in a state solve the traceless projection of~\eqref{eq:FP-eom} away
from sources, so the variations used here are those that a variation
of the state produces near the diamond; Definition~\ref{def:allowed}
does not impose this restriction. Proposition~\ref{prop:mT-onshell}
does not derive that Assumption~\ref{ass:EE} applies to such
variations, or the first law with an \(O(\ell^6)\) remainder for the
non-conformal tensor block, and Problem~B
(Section~\ref{sec:status-B}) remains open.
```

**P2: Strategy paragraph, replace-once.** OLD (occurs once in PRE, ch07 L48, kept as the first line of NEW):
```latex
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
```
NEW:
```latex
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
For variations that solve~\eqref{eq:FP-eom} near the diamond no
normalisation is needed (Proposition~\ref{prop:mT-onshell}).
```
The next line, "That is the argument." (a new paragraph), is unchanged.

**Numbering note.** proposition shares the theorem counter (namcg-book7.tex L46). The new environment shifts the numbers of later ch07 environments (ass:gap-psi). Every reference to them goes through \ref; no hard-coded number was found by the certificate (0 undefined, probes as expected).

## Verification scripts

All paths are under `proposals/269-thm-mT-on-shell/`. Run every command from the repository root.

**Mathematics:** `python -u proposals/269-thm-mT-on-shell/onshell_check.py [seed]` (sha1 bf0f0bad113a55c65156966be1995c6fd9abca16). The default seed is 20261222; the off-default seed is 777123. Outputs are `onshell_check.out` and `onshell_check_seed777123.out`. Runtime is about 10-60 s; timing goes to stderr.
- **Expected for both seeds:** 46 PASS, 8 CTRL-FIRED, 0 FAIL, 0 DEAD, 2 INFO, last line `ALL PASS`.
- **Invariants:**
  - (A) for each of 2 timelike, 2 spacelike and 2 null momenta: `dim TT=5`; trace T = 0, d.T = 0 and ddT = 0; `E[T] - m2 T = 0 (eq:FP-eom) and traceless projection = 0`; T(0) = eps. `CTRL-FIRED non-transverse polarisation violates eq:FP-eom`.
  - (B) `O[T]=0 on TT wave iff M2 = -a k^2 (b, c arbitrary)`.
  - (C) `on-shell response = 0 for every lambda (incl. 0)`, `CTRL-FIRED off-shell response depends on lambda`, and `traceless-projection on-shell: response is a multiple of eta`.
  - (D) the ball integral equals (4 pi kappa/15) l^4 X_uu(p) + O(l^6) for 3 axes, including two boosts (exact series of the closed-form integral), and `eta term contributes -f(p) for every axis`.
  - (E) `kernel dimension 1 (11 axes)`, `kernel spanned by eta`, `CTRL-FIRED 4 axes leave more than the eta direction free`, and `m2 T(p) = bb eta and tr T(p) = 0 with m2 != 0 force T(p) = 0`; control `without tracelessness ... survives`.
  - (F) for timelike and spacelike k: equivariant maps TT_k -> scalar dim 0 and -> vector dim 0; `INFO ... omega_{m[ab]}: dim 2`; controls identity -> traceless symmetric and full traceless symmetric -> vector both FIRED.

**Payload generator:** `python proposals/269-thm-mT-on-shell/make_payload_r1.py` (sha1 c995ded0635ef034ca192409ad1c49c1b7f17c91), rc 0, output in `make_payload_r1.out`.
- `PRE   chapters/ch07-massless-tensor.tex sha1 e7f71f3156641e3b8f7573992653303fc8915962 23116 B (pinned, live)`.
- P1 and P2 each give `payload guards: CLEAN`, `html-entity ...: CLEAN` and `escape-survival ...: OK`. Kit controls are all FIRED, including escape-tail, double-backslash-cmd, orphan-name, inline-split, long-inline (max_inline 60 for P1) and closure-claim. Local controls are FIRED for html-entity ×2, backslash-survival ×2, the extra status-label guard, the extra closed-word guard, and wrong PRE pin rejected. **48 CTRL-FIRED, 0 CTRL-DEAD.**
- `INS   sha1 05f015d8a5fd70d290604028654fe25caf4f483a  4664 B  CRLF=85`; `anchor PRE line 382, POST line 467`.
- `edit P2: OLD count 1; old 68 B -> new 195 B (delta +127)`.
- `POST refs all resolve; prop:mT-onshell defined once; refs to it in POST: 2`.
- `POST  chapters/ch07-massless-tensor.tex sha1 b74026f4e76adc3c909212b87cb475700e9e82fe 27907 B`, then `GENERATOR OK`.

**Independent POST:** `python proposals/269-thm-mT-on-shell/indep_post_r1.py` (sha1 d4437c4e752f5f2ecbcd9ae2bf99de5f3ee23819). It is a line-list splice that does not import the kit, and its output is in `indep_post_r1.out`.
- Expected: `POST sha1 b74026f4e76adc3c909212b87cb475700e9e82fe 27907 B; equals spliced-r1: True | bare LF 0 bare CR 0`.

**Certificate (out-of-repo):** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/269-thm-mT-on-shell/ch07-massless-tensor-spliced-r1.tex --probe "On-shell form of Theorem" --probe "no normalisation is needed" --probe "Such a variation exists" --probe "does not impose this restriction"`. Output in `cert_r1.out`.
- rc [0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0.
- **Overfull hbox total 0, > 2pt 0, max 0.000pt.**
- 627 pages, 4424427 B. All four probes = 1.
- git diff --check rc 0, control FIRED; scratch trees removed; `CERT PASS`.
- The base tree is the working tree, including the uncommitted items 266-268.

**label_index:** `label_index_r1.out` (thm:mT, lem:arbitrary, def:allowed, eq:FP-eom, eq:Top-norm).

**Artifacts:** `payload_prop_r1.tex` has sha1 b3c821ed10e273fb7733c6facc44641ec13f50a3; `ch07-massless-tensor-spliced-r1.tex` has sha1 b74026f4e76adc3c909212b87cb475700e9e82fe.

## Decisions Taken

1. **Add a new proposition; do not rewrite thm:mT.**
   - **Reasons.** It is the smallest text that records the result. It leaves item 268's accepted record intact, and that record stays true. It avoids a 3(c) hypothesis restatement of thm:mT, and it lets the author decide later whether the on-shell form should *replace* the posit (which would follow the STRUCTURAL route in item 2).
   - **Rejected:** rewriting Hypotheses 4 and 6 of thm:mT. That needs prop:ward itself restricted, which is a core-definition question, and it would edit accepted text. Also rejected: proposal-only, with no payload; the result is derivation-grade and the reader of ch07 currently sees only the posited form.
2. **Witness by local cut-off, not by global Cauchy data.**
   - **Reasons.** It satisfies def:allowed and lem:arbitrary literally, so no core definition changes (the dispatch stop condition is avoided). It is also elementary: exact plane waves.
   - **Rejected:** restating lem:arbitrary with compactly supported Cauchy data. That needs def:allowed(2) read per slice, which is STRUCTURAL.
3. **Cover both the unrestricted and the trace-constrained field equation.** This makes (d3) moot instead of assuming the FP constraint structure.
4. **Record the omega-sector limitation in the text instead of claiming full block independence.** The symmetry check shows that omega mixing is allowed by symmetry.
5. **The Ehrenfest/state-variation sentence goes into the payload with its explicit condition** ("for a block whose dynamics near the diamond is the quadratic action"), together with the explicit disclaimer that def:allowed does not impose the restriction. Making the restriction part of the core is routed, not done.
6. **The higher-derivative extension (R8) is kept out of the payload.** It depends on the absence of higher-curvature entropy terms, which eq:first-law does not address.

## Milestone assessment

**Routine.** This is a conditional restatement that removes the posit eq:Top-norm from the m_T = 0 conclusion on the on-shell class, and it discharges the routed obligations (d1)-(d3), with the omega sector bounded. No MILESTONE trigger applies:
- M1 does not apply, because no missing step of a Chapter 17 problem is derived; Problem B's stationarity is untouched.
- No no-go is added. Nothing merged is found wrong. No label changes.
- It is not a breakthrough. The gatekeeper may weigh whether returning thm:mT's conclusion to a posit-free form counts, but I do not claim that it does.

## Status-label recommendation

- **Critical-path set:** A, B, C, D1, E, F, G-derived, N (ch17 L19-40, L115-117; appH).
- **Affected label:** Problem B, context only, **unchanged** (OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL).
- **Proposed label changes:** none.

## Author decision needed

None for this package. One STRUCTURAL item is routed to the fundamentality agent; the author decides only if it is pursued.
- Should def:allowed / prop:ward / ass:EE say that the variations are state variations, and hence locally on-shell for the block's dynamics (R6)?
- If adopted, prop:ward with the eq:T-def rule becomes satisfiable for the tensor block (the item-268 off-shell no-go class disappears), and thm:mT's posit eq:Top-norm could be retired in favour of prop:mT-onshell.
- This keeps spacetime emergent: it constrains the class of condensate variations and introduces no metric.

## Remaining open step

Ranked derivation-first:
1. **STRUCTURAL (fundamentality):** the on-shell / state-variation reading of def:allowed and prop:ward (above). This is the step that lets thm:mT itself drop eq:Top-norm.
2. **D1-gated:** omega-sector decoupling of the T-only on-shell variation at quadratic order (the lem:arbitrary gauge-fixing claim), or omega as an auxiliary locked to the frame. Transferable finding: symmetry permits a 2-dimensional space of TT -> omega_{m[ab]} couplings, so a D1 derivation must show that they vanish after gauge fixing, or that they are the auxiliary induced variation.
3. **Problem N / Chapter 9 lead (R8):** on-shell exclusion of every massive TT pole, valid only while eq:first-law carries the area term alone. The next calculation is to add the higher-curvature entropy terms at order l^2 delta R and redo the axis argument.
4. **Upstream, unchanged:** Problem B, that is, Assumption EE and its O(l^6) first law for the non-conformal tensor block (ch06 L277-281 posits it). prop:mT-onshell consumes these as hypotheses.
5. **Still routed from item 268:** F7 (eq:Top-FP "holds for that full theory"; the on-shell result is lambda-independent, so it does not depend on F7), F8, F10 (the tier audit can now cite prop:mT-onshell), and F9 (c normalisation; the on-shell result needs only c != 0).

## Special instructions for the gatekeeper

- **Do not assert:**
  - that thm:mT's posit is removed (thm:mT is unchanged; the posit-free statement is the new proposition with hypothesis H4');
  - that def:allowed or prop:ward is restricted;
  - that omega decoupling is derived;
  - that Assumption EE or the non-conformal first law is derived;
  - any label change.
- **Re-check:**
  - **Non-circularity:** the hypotheses are satisfiable at m = 0 and unsatisfiable at m != 0.
  - **The trace-constrained case:** E - m^2 T = (tr E/4) eta on the shell, so the response is pure trace.
  - **eq:ball-moment's eta-term sign:** X_uu = -f.
  - **The witness:** it is allowed by lem:arbitrary as written, being smooth, compactly supported, traceless and symmetric.
  - **"Sources that field only through d.T"** for scalar and vector targets.
  - **That no existing sentence becomes false:** the Strategy, the Remark, the ch06 bridge and ch17 L34-35.
  - **Off-default parameters:** please run another seed (e.g. 4242) and, if you wish, other momenta; the TT dimension and all PASS lines are seed-independent.
- **Integration:** ch07 only. PRE e7f71f31.../23116 B -> POST b74026f4.../27907 B. Re-hash before splicing. Use `make_payload_r1.py`, or copy the bytes of `ch07-massless-tensor-spliced-r1.tex`.
