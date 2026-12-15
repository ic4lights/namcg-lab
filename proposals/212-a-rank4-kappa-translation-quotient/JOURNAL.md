# JOURNAL 212 r1

start r1 2026-12-13
PRE pin verified live: e79fa4bbed6fdabc0f58a9c15d5349bc021d5146 1274533 B; DIGEST CURRENT (dirty-chapters: yes; vacuous, pins re-hashed live)
read: digest; appH L12-21 (ledger label), L1255-1321 (Euler elements), L1323-1394 (S_2, h_fl, j_P, constant shifts not HS), L1396-1472 (K_0, H_quad), L1474-1656 (readings, calculus, comparison, lifting rule, transfer form, no selection weight, regulated trace, lifted members), L1658-1818 (candidate spaces, S_3/S_4 defects, rigidity, involution, Lie-theoretic open step), L1820-2089 (items 202-210 + Missing step); ch03 eq:Smatrix L139-160; ch06 def:rhoD L132-146; ch17 L640-735; review-210-r2 Open avenues; ledger ## 210; frontier post135 decision/edge (pointers only)
closer count: "and close nothing in Problem~A." live 28 (the looser "close nothing in Problem~A." is 29); dispatch 28 -> 29 is correct for the full phrase
plan: (i) quotient intrinsic: joint kernel of derivations = constant shifts (L1335 injectivity of [X_2,.]); (ii) composition law [[R,0],[mu,M]], semidirect product, kernel acts trivially mod shifts; (iii) induced action HS-bounded for all (mu,M), Q_j/j discontinuity sits in the C-component; (iv) per-use audit: Delta S/S_2-4, j_P (L1364 lemma), h_fl, L_P, K_0/H_quad/lifting/comparison, Fock data, flow-vs-H_D; (v) lift witnesses t nu Tr a and (e^{tm}, int e^{sm} nu); (vi) uses that see kappa: literal recorded form, functionals nonzero on C (trace-class Lambda, Tr Lambda != 0), non-commutator action terms
verify212_r1: first run FAIL V5 numeric (left Riemann quadrature O(h) error 2.4e-4) -> exact Van Loan block expm; vacuous V4 teeth line replaced by explicit scalar shift t nu_{k2} of P_u; PASS default (14,5,212) and off-default (30,7,5),(9,3,1),(60,10,77),(20,2,99),(45,12,2026)
payload: SRC 83895780 7767 B 29 lines; 3 wording fixes before pinning (j_P "unique positive complex structure"; K_0 "derivations and their joint functional calculus"; regulated trace named by its formula)
make212_r1: first run failed bare-'neq' guard control (removing the backslash glued 'neq' to 'Lambda') -> control replaces the backslash by a space; then rc 0, kit guards CLEAN, 20 content pins, 20 overclaim tokens; INS 42ac0975 7798 B 30 CRLF; POST c7f47afc 1282331 B; anchor PRE L2081 -> POST L2111
test_pins_r1: ALL PINS VERIFIED (closer 28 -> 29)
cert212_r1: CERT212-R1 PASS, 557 pp, 0 overfull (max 0.000pt), 0 undefined, closer 29 in PDF, 11 probes 1 each, 7 negative probes 0 (controls fired); scratch removed
live appH re-hashed after all runs: e79fa4bb unchanged
proposal-r1.md written

# JOURNAL 212 r2

start r2 2026-12-13 (review-r1: ACCEPT WITH REQUIRED REVISIONS; findings 1-3 minor required, 4 optional)
PRE re-hashed live: e79fa4bbed6fdabc0f58a9c15d5349bc021d5146 1274533 B (unchanged; again after all runs)
item-210 sentences cited by clause (c) re-read: "neither the kinetic action nor covariance under U_0 restricts them"; "this relation leaves mu ... free"
edit212_r2: byte-level, '@' placeholder -> bytes([92]); first heredoc version lost a backslash in a regex (shell), rewritten via Write with byte-code scanners; (a) bs 10->10 (+mathsf -mathfrak), (b) 0->0, (c) 8->14 (+2 \( +2 \) +mathcal +alpha); total 332->338; 0 control bytes; bytes outside clauses identical
finding 4 not applied (sentences 10-12 carry the HS-bound for all (mu,M), the discontinuity location, and the HS extension used by sentences 15 and 26)
SRC r2 b3e3e0f81cf313dd370317fb7252ee6241ba1855 7769 B 29 lines; INS 8d6c5feefce5084f111b88510d228b9826b3890a 7800 B CRLF 30; POST fb8ad0be812e1ab782558cd6ccf23f9e1a6cb355 1282333 B
make212_r2: rc 0, guards CLEAN, 22 CTRL-FIRED, 6 r1-gone guards (each present once in r1) + reverted-clause control, 3 r2 clause pins, 22 overclaim tokens
verify212_r2: V8 added (U_0 finite-part trace cancellation, teeth non-unitary 1+0.3P); PASS default and 30 7 5, 9 3 1, 60 10 77, 20 2 99, 45 12 2026, 25 4 3
test_pins_r2: ALL PINS VERIFIED (closer 28 -> 29; r1 wordings absent)
cert212_r2: CERT212-R2 PASS, 557 pp, 0 overfull (max 0.000pt), 0 undefined, 14 probes (3 new r2 probes 1 each), 10 negative probes 0 with controls, scratch removed
proposal-r2.md written (avenue 4 added to Remaining open step, not payload)
