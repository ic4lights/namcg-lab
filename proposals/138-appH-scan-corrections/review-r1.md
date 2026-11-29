ACCEPT | none | none
VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
All nine replacements fix integrated text that was false or overstated. Each re-derived from the passage's own definitions; none changes a conclusion, number, label or closer. Every pin matches exactly once, POST reproduces byte for byte in any order, and the out-of-repo build is clean.

## Findings
No blocking, major or minor findings.
- Item 1 (s1, L2200): anti-Hermitian K of a complex 4x4 block has 16 real directions; orbit map alpha -> alpha v (v != 0) has real rank dim G_int; counts U(4) 0, SU(4) 16-15=1, SO(4) 10, U(1) 15; printed 4 wrong. `16-\dim G_{\mathrm{int}}` elsewhere only at L2327 (formula; says it does not apply to SO(3,1)); `\mathrm{SU}(4)` only at L2199 in all 30 files. Nothing downstream uses the 4.
- Item 2 (s2, L3360): \label{sec:status-D} at L829, next \section (E) at L1872, so the table at L1832-1839 ("M on vectors 4, 5/3 R, (-11, 86, 40)") lies in sec:status-D; its operator is "the ghost operator M specified in Section sec:status-F", the same M as L3360. Re-derived by hand (a_1 = tr(R/6 - E), E=-Ric, tr Omega^2 = -Riem^2): Riem^2 4-15=-11, Ric^2 -4+90=86, R^2 10+30=40. "not evaluated" was false; new parenthetical repeats the table's caveats; "not used here" true (table says a_2 entries "are not used in the sector data of Section sec:status-F"). Consequence "so W_C and delta_W are not fixed for the truncation" stays true.
- Item 3 (s3, s4, L1866, L1868): old wording overstated (statement (ii) only gives containment of the infinitesimal holonomy algebra; full Hol flat on an open U misses S_cd there). With the qualifier s3 follows from (ii) pointwise; s4: qualifier forces hol=so(3,1), simply connected base gives Hol connected = SO+(3,1), P(z)=Z, commutant constants by (i), "no fibre generators supplied beyond A" by (ii). Omitting the real-analytic / Kobayashi-Nomizu example is right (never in live text; only secondary support).
- Item 4 (s5, L561): eps=n-1, coupling scale g: n nu_pm = l +- g eps + eps^2(1/8 - g^2/2)/l + ...; nu_+ + nu_- = 2l - 2l eps + O(eps^2) (old claim false); nu_+ + nu_- - 2nu_l = -g^2 eps^2/l + O(eps^3) (sympy e^2 g^2 (e-1)/l through third order), O((n-1)^2) for every g. L563 still follows (d_n[-(nu_+ + nu_-)/2] at n=1 is l for every g). "the chains confirm this" matches item 136 r1 (proposal-r1.md L139: excess scales as h^2, ratios 4.13, 4.01).
- Item 5 (s6-s9, L3555), d_i = G_ii/tau (also L3553, L3557): s7 Sum d_i = Tr G/tau = 1. s6 G_ii^2 + G_jj^2 = lambda_i^2 + lambda_j^2 - 2(lambda_i-lambda_j)^2 s^2 c^2 (exact, sympy), P_2 needs tau^-2; renaming dummy j->k removes a real clash. s8: 10 plane-pair/order variants at (pi/4, pi/4): each (d1,d2) Jacobian is tau^-2 times a product of the same type; printed product appears (up to sign) for orders where (12) acts after (13)/(23); factor tau^-2 general since tau constant on the fibre; only "nonzero" used. s9 G_11 = Sum_j lambda_j |u_1j|^2 so G_11/tau needs lambda_j/tau (Haar check 4e-16); density 2 min(t/mu, (1-t)/(1-mu)) matches a 40,000-sample histogram, unchanged. No conclusion changes; L3557 already correct.
- Splice and hygiene: PRE re-hashed 2fcc0e50... 922,635 B; each OLD once in appH and once across 30 files; each NEW 0 times in PRE; no NEW contains an OLD. Own splice gives POST 90412cc2... 922,920 B in stated, reverse and [5,1,8,3,9,2,6,4,7] orders; byte-identical to appH-spliced-138-r1.tex; reverse splice restores PRE. Changed lines 561, 1866, 1868, 2200, 3360, 3555; line count unchanged; CRLF, no bare LF/CR; changed lines ASCII, no trailing whitespace. Throwaway repo core.autocrlf=input: git diff --check rc 0 (6+/6-); positive control rc 2.
- Scripts: make_138_r1.py ALL GENERATOR CHECKS PASS; verify_138.py FAILS 0, ALL PASS. Own mutations behave (wrong s7 NEW changes POST; corrupted s1 OLD matches 0; non-matching plane orders differ; asymmetric expansion keeps -2l term).
- Compile cert (scratchpad gk138): pdflatex/bibtex/pdflatex/pdflatex rc 0; 0 undefined, 0 multiply defined, 0 bibtex warnings; 458 pp; only Overfull 1.215pt baseline at L3565-3566. Probes on POST: each NEW once, each OLD 0. On the tracked repo PDF s1, s2, s6-s9 reversed (s3-s5 read 0 there: PDF predates 134/136).
- Labels/language: Status: 11/11, CRITICAL PATH 11/11, PROGRAMME CONDITIONAL 54/54 unchanged; \ref{ 353 -> 354 (verified sec:status-D); no process language; no new physics.
- Observation, no action: in s2 the causal "so" is slightly loose but the sentence is true.

## Accepted text
- File: `chapters/appH-microscopic-proofs.tex`
- PRE: 2fcc0e50d4847178702b05d6a21c4bfc21089a9b, 922,635 B.
- Operation: nine in-line replacements, each OLD replaced once by NEW, in order s1..s9 (order-independent). Pin files in `proposals/138-appH-scan-corrections/`:

| pin | old file / sha1 | new file / sha1 |
|---|---|---|
| s1 | s1-old.txt / 0b9eec00b5a01c494ffa954dc86fbb7269434803 | s1-new.txt / 8e7cd015940865882aed7edb01af8010233f3fa1 |
| s2 | s2-old.txt / 41ad1c9f30ce4d43eb1d105d475bc0fe246bf42a | s2-new.txt / 4932986b7802741ebcd78c5a25a251f49b38c6fe |
| s3 | s3-old.txt / 94672172ed3b57a7e399da4c2e86532897027d48 | s3-new.txt / fbdf4a07ac753134bf4dbbb2e53f0dbafbeca841 |
| s4 | s4-old.txt / 4a99d50a961f9fb4362ef3e9b08ec87489e1a91e | s4-new.txt / 268e813853288595cbba86796fbf486a9c7b1953 |
| s5 | s5-old.txt / 4a6720ef48cc2b4cb3f72698be89b953df5a8fe4 | s5-new.txt / ae29016dac37a8112bd621161ca9f00e371ff859 |
| s6 | s6-old.txt / a88aa4649efe9118be64e18b28884e005cb2f25a | s6-new.txt / ed024bb753eab68ee008babc3ab421a5b37f1875 |
| s7 | s7-old.txt / 83c7a7ed571d1f0d478936f9098e671dfc31db8d | s7-new.txt / 4f434fd68e640594b755db106b998b040c8820ec |
| s8 | s8-old.txt / a408010db9f55038ff67128b2dc474c2cccc76c3 | s8-new.txt / 03f28b2e83d74a0bb058393f26ebac18cac40c6c |
| s9 | s9-old.txt / 4f1b2bddfb1f2309bccfc7175e7452b32b1d9da2 | s9-new.txt / 8d5b15a385fc8b760a774ce1cab943977e20c16a |

- POST: 90412cc2ab5863e3d59267b835f9e3d24930c237, 922,920 B, identical to `appH-spliced-138-r1.tex`. bib unchanged.

## Classification of claims
- Established identities within each paragraph's stated class: item 1 counts 0, 1, 10, 15; item 2 (-11, 86, 40) as pointwise identities with continuation not fixed; item 4 series for nu_pm; item 5 four normalisation identities and unchanged density.
- Conditional, scope unchanged: item 3 sentences (pointwise infinitesimal holonomy hypothesis, tree level, supplied backgrounds, simply connected base); L563 consequence within item 136's class.
- Unresolved, unchanged: W_C and delta_W not fixed for the truncation.
- Literature: real-analytic statement attributed to Kobayashi-Nomizu (via secondary Palfia) not independently verified and not used in the manuscript.
- Labels verbatim and unchanged: B (L159), D (L832), F (L2129), G (L3366) each "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." No target advanced.

## Scan statement
Digest plus targeted reads; not a full scan. Read in full: appH L548-566, L1826-1871, L2174-2213, L2318-2332, L3356-3360, L3553-3557, ledger status lines and the section/label map, reports/full-scan-2026-11-28.md (grep), item 136 r1 L139. No definition, assumption, scope statement or status passage changed, so 3(c) does not apply (s2 sits in a paragraph's internal "Status of items" list but only corrects a factual record of what has been evaluated). 3(a) done at ordinal 63; next due at 68. No background processes; scratch build in the gatekeeper's session scratchpad (gk138).
