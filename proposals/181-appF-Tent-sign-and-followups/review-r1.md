VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
I re-derived N1 myself, including a check at a generic non-flat Lorentzian metric. The merged `eq:appF-Tent` is exactly minus the book's own definition `eq:Tent-var`, and the proposed fix is correct and minimal. C1, C2, N9, N5 and N3 are accurate and minimal. All seven POST files reproduce byte for byte, and the out-of-repo full-book certificate over the current tree passes.

## Source reading
- **Mode.** Digest + targeted reads. This is not a full scan, and I do not claim one. `make_digest --check` printed `DIGEST CURRENT`, but on this permanently dirty tree that says nothing about freshness, so I re-hashed every pin directly.
- **Read in full:**
  - appF, the whole file;
  - ch11 L1–215 (`eq:EFE-total`, `eq:T-total-def`, `eq:Tent-var`, `thm:conservation` and its proof, the remark, `eq:Tent-split`, `eq:U-PN`, `eq:four-force` with \(L_{\rm ent}=-U_{\rm ent}\));
  - ch02 L160–190 (`eq:T-def`), L215–226 and L478–495;
  - ch06 L280–356 (`def:Uent`, the C1 site);
  - ch04 L52–66, L110–118 and L268–282;
  - ch16 L150–166;
  - appD L8–20;
  - appC L18–30 and L80–116;
  - ch01 L300–312;
  - ch10 L405–413;
  - the Problem I ledger entry (`sec:status-I`);
  - review-180-r2 (C1/C2 snippets, N-list);
  - scratch/gk180/scan-T5.md;
  - the ledger tail (items 179 and 180).
- **Protocol 3(c).** N1 edits a displayed defining equation in appF. However, appF says it "introduces no new hypothesis", and the edit brings that restatement into line with the controlling definition `eq:Tent-var` (ch11). The book's definition of \(T^{\rm ent}\) does not change. I judge that 3(c) is met in substance by the following:
  - **(i)** The ordinal-103 full scan (scan-T5: COMPLETE 29/29, item-180 POST state, including uncommitted item 178). That scan itself raised N1.
  - **(ii)** The only delta since then is item 179, in appH and bib. I verified this two ways:
    - all five modified PRE pins trace to the 178-r2 or 180-r2 POST pins (appF `ccbc82a1`, ch04 `c17edefd` → item 178; ch06 `693d82a1`, ch02 `b009e50e`, appC `0a88b1f1` → item 180);
    - ch16 and appD equal HEAD.
  - **(iii)** My own greps across all of `chapters/**/*.tex`, appH included, for every \(T^{\rm ent}\) definition or variation site and every use of the affected labels.
- **Unreadable files.** None.

## Claim under review
- **N1.** appF `eq:appF-Tent` defines \(T^{\rm ent}_{\mu\nu}=-(2/\sqrt{-g})\,\delta U_{\rm ent}/\delta g^{\mu\nu}\). That is minus ch11 `eq:Tent-var`, which is \(-(2/\sqrt{-g})\,\delta S_{\rm ent}/\delta g^{\mu\nu}\) with \(S_{\rm ent}=-\int dt\,U_{\rm ent}\). The fix varies \(S_{\rm ent}\) and points to `eq:Tent-var`.
- **The others.** C1, C2, N9, N5 and N3 are housekeeping and claim corrections.
- **Affected problem.** None on the critical path. The package touches the Problem I context. Its ledger entry reads verbatim: "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological extension; prerequisite only if drag is claimed as derived or predicted. Completion: PROGRAMME CONDITIONAL." It is unchanged.
- **Critical path.** The current Chapter 17 set (A, B, C, D1, E, F, G-derived, N) is untouched. No label changes.

## Checks performed

**1. N1, direct re-derivation.**
- **Premises, checked against the source.**
  - `eq:T-def` varies an action \(S_{\rm m}\).
  - `def:Uent` defines \(U_{\rm ent}=-\lambda I\), with \(\lambda>0\) of dimension energy. The chapter calls it a potential (\(U_{\rm ent}\le 0\), "lowers the potential").
  - ch11 `eq:four-force` uses \(L_{\rm ent}=-U_{\rm ent}\), so \(S_{\rm ent}=\int dt\,L_{\rm ent}=-\int dt\,U_{\rm ent}\), which is `eq:Tent-var`.
- **Positive control.** Take \(U=\int d^3x\sqrt{-g}\,V\) and use \(\delta\sqrt{-g}/\delta g^{\mu\nu}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\).
  - ch11 rule: \(T_{\mu\nu}=-Vg_{\mu\nu}\), so \(T_{00}=+V\) at \(\eta\). This is the standard potential term of \(L=-\tfrac12(\partial\phi)^2-V\).
  - appF PRE rule: \(T_{\mu\nu}=+Vg_{\mu\nu}\), so \(T_{00}=-V\).
- **My own script.** scratchpad `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\9cd9332b-cbe9-4fa7-8f0d-ee67449c893c\scratchpad\gk_sign.py`. It uses all ten independent inverse-metric components, evaluated at a non-diagonal Lorentzian point rather than at \(\eta\).
  - ch11 gives \(T+Vg=0\), and appF PRE gives \(T-Vg=0\) (residual \(10^{-16}\)).
  - For a static observer, \(\rho_{\rm ch11}=+V\) and \(\rho_{\rm appF}=-V\).
- **Not a convention difference.** By linearity the discrepancy is an overall sign for every functional \(U[g]\). The \(\int dt\) only converts the equal-time 3-density derivative into the 4-density derivative.
- **The researcher's `check_n1_sign.py`** re-ran: TEST1, TEST2 and TEST3 pass, with output identical to the .out file.
- **Agreement with `eq:EFE-total`.** POST appF gives `eq:appF-NAMCG` = `eq:EFE-total` with `eq:T-total-def`, term for term. PRE disagreed in the sign of the entropic source.
- **Downstream.**
  - `eq:appF-Tent` is used only at appF L86 ("not~\eqref") and L89 ("not derived from"). Both are negative, so neither is affected.
  - The sign of \(\rho_{\rm ent}\) in `eq:appF-Poisson` comes from `ass:track` (appF L71–74), not from the variational sign.
  - `eq:Tent-var` is used at ch04:276, which is correct.
- **Other sites.**
  - No other `\delta U_{\rm ent}/\delta g` formula exists anywhere in `chapters/`. The only `\delta U` hit is appF:40.
  - **appH:** no \(T^{\rm ent}\) or \(S_{\rm ent}\) variation site at all, so nothing to report.
  - Informal phrasing with no formula and no sign: ch11 L9–10 ("obtain \(\Tent\) by metric variation of \(U_{\rm ent}\)") and ch10 L409–410 ("obtained by varying \(U_{\rm ent}\)"). Both defer to Chapter 11, so they are not a sign slip (minor finding 2).

**2. C1.**
- The text is the review-180-r2 snippet verbatim except for the inserted clause ", applied to \(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\) as in~\eqref{eq:Tent-var}". Checked against review-180-r2 L104–116.
- The clause is accurate and minimal. It removes the textual root of N1: `eq:T-def` applied literally to \(U_{\rm ent}\) reproduces appF's wrong sign.
- The joint-conservation sentence matches `thm:conservation` ("Separate conservation of any one summand is not implied.").

**3. C2, N9, N5 and N3.**
- **C2.** The heading matches the review-180-r2 wording. It fits the body, which keeps `thm:conservation` intact, so the claim is joint.
- **N9: the citation is accurate.**
  - Bib entry `McGaugh2016`: McGaugh, Lelli, Schombert, PRL 117, 201101, 2016. Crossref confirms it for DOI 10.1103/PhysRevLett.117.201101 (title "Radial Acceleration Relation in Rotationally Supported Galaxies", 117(20), 201101, 2016).
  - arXiv:1609.05917 confirms the journal reference. I read p. 4 of the paper: Eq. (4) is \(g_{\rm obs}=g_{\rm bar}/(1-e^{-\sqrt{g_{\rm bar}/g_\dagger}})\), with \(g_\dagger=1.20\pm0.02\,(\text{rand})\pm0.24\,(\text{sys})\times10^{-10}\) m s\(^{-2}\). That matches appD `eq:appD-nu` and its value \(g_\dagger\).
  - The paper credits the functional form to its own ref. [40], but the fit and \(g_\dagger\) are its own. The existing description "published RAR interpolator of McGaugh, Lelli & Schombert (2016)" is therefore fair.
- **N9: citecheck.** On the repository entry it returns `NO-IDENTIFIER`. I verified the record by hand as above.
- **N5.**
  - "Ultraviolet note" occurs only at ch02:490 and ch04:60. It has no bib entry, so dropping it invents nothing and loses no provenance: Repair I stays attributed to "the source notes" at ch04:116.
  - The new ch02 sentence states exactly what `thm:conservation` gives, conditionally ("under its hypotheses"), and no more.
- **N3.** \(\mu\mathbf a_N=-\nabla(-G_{\rm toy}M\mu/d)\) is correct. It is consistent with `eq:appC-acc` (L25) and `eq:appC-E` (L84).

**4. Mechanics.**
- **PRE pins.** All 7 match the table (sha1 and bytes). Item 178 is uncommitted in appF and ch04; item 180 is uncommitted in ch06, ch02 and appC. ch16 and appD equal HEAD.
- **POST pins.** All 7 match. `make181.py` recomputed POST in memory (write=False) and matches the spliced files.
- **Changes are confined to the stated sites.** `diff` PRE→POST shows changes only there: appF L40, 42 and +44–45; ch06 L349–351→349–355; ch16 L158; appD L14→14–15; ch02 L489–491→489–492; ch04 L60; appC L102–104→102–103.
- **Encoding.** All POST files are CRLF only (0 bare LF), have no BOM, and are pure ASCII.
- **Payload kit.** `payload_kit selftest` gives SELFTEST PASS (23 controls). `make181.py` gives guards CLEAN, escape_survival CLEAN, all controls fired, refs and cites resolved, status vocabulary unchanged, MAKE181 OK.
- **Certificate.** I ran my own out-of-repo full-book certificate over the current tree with the 7 POST files:
  - rc [0,0,0,0], 513 pp;
  - 0 undefined citations, 0 undefined references, 0 multiply defined;
  - bibtex warnings 0;
  - Overfull \hbox: 0 in total, none > 2pt;
  - both probes = 1;
  - `git diff --check` clean, with the control firing;
  - **CERT PASS**.
  - My first certificate run returned CERT FAIL only because a probe I added myself ("as in eq") cannot appear in the PDF, where the reference renders as an equation number. On the rerun with the pack's probes it passes.
- I did not run `fix_make181.py`, and I wrote nothing inside the repository.

**5. Labels and language.**
- No label is added, removed or duplicated.
- The used labels `eq:Tent-var`, `eq:T-def`, `thm:conservation`, `ch:conservation` and `app:status` are each defined once.
- No process language and no status-vocabulary change.

## Findings
1. **Minor (proposal text only, no manuscript effect). Location: proposal §N3 evidence.** It says appC "L26 fix[es] \(U_N\)". L25–26 define \(\mathbf a_{\rm N}\); \(U_{\rm N}\) appears only at the repaired site. The repair itself is correct, so no action is needed.
2. **Minor, optional follow-up. Location: ch11 L9–10 and ch10 L409–410.**
   - **Finding.** Both use the informal phrase "metric variation of / varying \(U_{\rm ent}\)".
   - **Reason.** Neither gives a formula, and both defer to Chapter 11's `eq:Tent-var`, so neither carries the N1 sign slip.
   - **Action.** None is required. A later sweep could append "through \(S_{\rm ent}\)".
3. **Minor, optional. Location: bib `McGaugh2016`.**
   - **Finding.** The entry has no DOI.
   - **Action.** Adding `doi = {10.1103/PhysRevLett.117.201101}` is optional, not required. I verified the record by hand (Crossref, arXiv and the paper's Eq. 4), and the key is already in use at ch13 and appE. It would make citecheck return VERIFIED mechanically in future, so I recommend it for a later bib-hygiene item. It would also need its own review and `bib/` integration.

No blocking or major findings.

## Scope of what is established
- **Established identity.**
  - PRE `eq:appF-Tent` equals \(-\)`eq:Tent-var` for every \(U_{\rm ent}[g]\).
  - The ch11 sign is the one consistent with `eq:T-def` applied to an action, with `def:Uent` as a potential energy, and with \(L_{\rm ent}=-U_{\rm ent}\). The control potential gives \(T_{00}=+V\).
  - POST appF agrees with `eq:EFE-total`.
- **Established textually.** No merged result inherits appF's sign.
- **Not established, and unchanged by this package.**
  - The sign and form of \(T^{\rm ent}_{\mu\nu}\) from an actual metric variation of the mutual-information functional, including whether \(T^{\rm ent,rev}_{00}\ge0\), is not derived. `ass:track` supplies \(\rho_{\rm ent}\).
  - Problems H and I remain OPEN as recorded.
- **Classification of the package.**
  - N1 is a correction of merged text.
  - The rest is housekeeping.
  - No DERIVED or PROGRAMME-CONDITIONAL output.
  - No label change.
- **Milestone judgement: M3, with PRIOR-CLAIM-ERROR.**
  - **Why not the routine exception.** I considered the exception for "sign corrections to non-load-bearing text" and rejected it. Taken with `eq:appF-NAMCG`, the error is a false displayed field equation in merged text: it flips the sign of the gravitating entropic source against `eq:EFE-total`. That is a sign error in a merged mathematical statement, not in prose.
  - **Impact is low.** No derivation consumed it.
  - **Not a BREAKTHROUGH.**

## Recommended disposition
Integrate as-is, replacing each file wholesale with its spliced file after re-pinning PRE.

| file | PRE sha1 / B | POST sha1 / B |
|---|---|---|
| chapters/appF-field-equation.tex | ccbc82a191eb9d8798be13390f9cb631c7e58624 / 3333 | 383f4b7466d0b045743eefee9c26716a92f0c0ac / 3424 |
| chapters/ch04-vierbein-emergence.tex | c17edefd44ad2e8b07d4ac2388d3401071231411 / 19956 | 8900666d5e0f35f59fab493ae64da8e7884b6f11 / 19928 |
| chapters/ch06-entanglement-equilibrium.tex | 693d82a1fe35cdf7d7b74c14e2476848246f9506 / 20182 | b16db838b69c2a9f1a163b7308db940ad5c42a3d / 20384 |
| chapters/ch02-preliminaries.tex | b009e50e31263479452dde65434c37eaa74e239b / 23627 | 955f856bd76c6f7074f9864737bdaf482a02a7e3 / 23722 |
| chapters/appC-integrator.tex | 0a88b1f183299d732528804a08aa2fb1cd91aeb8 / 7901 | 30d779bf2bb694bce81961c855925148b2e26da3 / 7888 |
| chapters/ch16-falsifiers.tex | 81b2f23ed40d57bb478c0c021065f8afd3c8e0cb / 16832 | b33a575f0930ab471d011042f56c497c670e3d9a / 16834 |
| chapters/appD-empirical.tex | 56f36208934f5ec06816b43c4ce7a7a250e4cf2b / 4630 | 7344808b485414f351c10c62a498e84ffe5d6153 / 4650 |

- **Uncommitted base.** appF and ch04 carry uncommitted item 178; ch06, ch02 and appC carry uncommitted item 180; ch16 and appD equal HEAD.
- **Not touched.** appH and bib.
- **Integrator.** Run `build_check` after integrating.
- **Orchestrator.** M3 stops the loop for the author per MILESTONE.md trigger 3.

## Corrected snippet
None required.
