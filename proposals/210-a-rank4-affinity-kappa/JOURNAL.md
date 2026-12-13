# JOURNAL 210 r1

start r1 2026-12-13
PRE pin verified live: eefe0b303ac09e34461a56d5809c018222341362 1261155 B; DIGEST CURRENT (dirty-chapters: yes; pins re-hashed live)
read: digest; appH L1-20, L164-176 (Weyl pairs, U_{alpha,n}), L1323-1335 (S_2, HS fluctuations, constant shifts not HS), L1820-2058 (items 202-209 + Missing step); ch03 eq:Smatrix L139-160; ch17 L640-690; proposal-209-r1 + review-209-r1 open avenues; review-208-r1 open avenues; review-206-r2 kappa lines; ledger ## 204-## 209 headers/kappa lines; frontier edge A.map.rank4-affinity-scalar-sector-kappa (pointer); scout 2(b)/2(c) (leads, none used)
plan: (i) converse: every (mu, M) realised -> exact 32-parameter family; (ii) translation quotient: T(Y+c') = T(Y)+Mc', T = T_c mod constant shifts, finite-rank parts by R U a U*; finite-N commutant {r a + s Tr a 1}; (iii) norm continuity (HS or op) -> mu = 0 via Q_j/j, trace norm insufficient; (iv) finite-rank truncation compatibility L(Q_j f Q_j) -> L(f) strongly -> mu = 0, M = R, kappa = 0; class satisfies it, item-206 example fails; (v) covariance through U_{alpha,n} -> M = R on e_0, e_1
verify210_r1: off-default (25,5,99) failed V4-example-diverges (threshold compared err at j=D with err at j=4, where the truncation error of R c U Q_j U* dominates for small c_2) -> replaced by the exact lower bound err(j) >= j|c_2| - 2||Rc|| and slope check; now PASS at (60,3,210),(40,4,7),(90,2,31),(25,5,99),(120,3,1),(33,6,5)
payload: two wording fixes ("is compatible"; "of the paragraph on affine gauge-covariant transformations"); SRC a116a992 6208 B, INS b7e7dec9 6239 B 30 CRLF, POST ba578480 1267394 B
cert: probe "So the transformations with these properties are" read 0 in PDF text (line-break/hyphenation) -> shortened to "are exactly these maps"; baseline PRE 551 pp, POST 553 pp, 0 overfull, 0 undefined, closer 27 -> 28; CERT210-R1 PASS
proposal-r1.md written; extra off-default 70 7 11 PASS 148; live appH sha1 unchanged eefe0b30

# JOURNAL 210 r2

start r2 2026-12-13: review-r1 ACCEPT WITH REQUIRED REVISIONS read in full; PRE re-hashed live eefe0b30 1261155 B (unchanged)
payload: build_src_r2.py applies exactly F1 (insert equivalence sentence after line 24), F2 (line 13 mu-only wording), F3 (line 11 "Modulo constant shifts, ..."), difflib-asserted; F3 wording checked correct (mod shifts the action is R U a U*, HS-extendable); SRC 91bc84ac 6422 B, INS 02908015 6454 B 31 CRLF, POST b866cbb4 1267609 B
make210_r2: first run failed the bare-'mu' guard ('mu' inside commute/multiples) -> word-boundary bare-token guard with its own control; then rc 0, guards CLEAN, 20 content pins, stale-r1-wording guard (control fires on r1 payload)
verify210_r2: r1 + V8 (Finding 4: s_N = lam/N -> mu = 0, M = R + lam violates (Tr); s_N = lam/N^2 -> M = R); PASS default 153 and off-default (70,7,11),(15,2,3)=148,(200,8,77),(25,5,99),(33,6,5),(40,4,7)
cert210_r2 attempt 1: probe "is therefore equivalent to" read 2 (phrase exists once elsewhere in appH) -> FAIL on probe only; replaced by "truncation is therefore equivalent to"; attempt 2 CERT210-R2 PASS 553 pp, 0 overfull (max 0.000pt), 0 undefined, closer 28, 7 negative probes 0
test_pins_r2: ALL PINS VERIFIED; r1 files untouched (hashes 73779004, 69d83908 unchanged)
proposal-r2.md written (Changes from r1 + diff; Decision 1 and avenue 2 carry the Finding 4 caution; "natural compatibility" claim dropped)
