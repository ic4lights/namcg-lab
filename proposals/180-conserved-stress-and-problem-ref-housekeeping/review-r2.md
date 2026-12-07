VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
All 19 edits of item 180 r2 (S1-S4 and P01-P15) are correct and reproduce byte for byte, and they compile cleanly over the current tree. The ordinal-103 full scan is now complete, and none of its five slices found a contradiction with the package. C1 and C2 do not claim separate conservation, so they go to a follow-up item and are not folded into this package.

## Source reading
- **Mode.** Full scan, done as split slices, plus my own digest + targeted reads. This discharges the protocol 3(a) requirement for ordinal 103.
- **Slice records.** I read all five, in `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk180\` (scan-T1.md to scan-T5.md).
- **Coverage.**
  - appH is covered in full by T1-T4: L1-1300 and L4790-5595 in T1, L1300-3000 in T2, L3000-4200 in T3, L4200-4800 in T4. Each slice confirmed the hash 90965513….
  - T5 covers the other 29 files, read in the item-180 POST state: 11 spliced files (ch13 r2, the others r1) and 18 working-tree files.
  - The manifest is 30 files.
- **Current tree still matches what was scanned.** I re-hashed just now:
  - appH is 90965513e28a9f7c50292fdbce09c8c4dffe3717, 5,594 lines, unchanged since the scan;
  - all 11 PRE pins still match (610044a6, 97d712d7, f529a369, 223e0c46, a3526d1f, fa222122, cc39a5ba, eaba42f9, f305038a, b01bd832, 1a5fb39b).
- **Read directly for this finalization.** ch06 L338-356 (C1), ch16 L150-168 (C2), ch10 L336-343.
- **Scope of my own reading.** I personally read only the targeted passages listed here and in the provisional r2. The full-scan attestation rests on the slice agents' records.

## Claim under review
The claim is unchanged from the provisional r2.
- **Stress wording.** Four sites (appE L16, appJ L118, ch18 L6, ch13 L338-339) said the entanglement or extra stress is conserved on its own. They are reworded to joint conservation under `thm:conservation`. ch13 L344-345 becomes "an extra density outside a conserved total stress".
- **References.** The 15 `Problem~\ref{sec:status-I}` sites printed "Problem L.9" and are fixed.
- **Problem I** (verbatim): "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological extension; prerequisite only if drag is claimed as derived or predicted. Completion: PROGRAMME CONDITIONAL." It is untouched.
- **Critical path.** No critical-path problem is affected. Under the current Chapter 17 criterion these are A, B, C, D1, E, F, G-derived and N.

## Checks performed
- **Carried from the provisional r2, all done directly by me:**
  - the r1→r2 ch13 diff is exactly S4, and S4 matches my snippet verbatim;
  - the 10 reused POST files are byte-identical to r1;
  - PRE and POST pins re-hashed; ch13 r2 encoding is clean (CRLF, ASCII, no BOM);
  - the mirror run of `selftest` and `make180_r2` gives PASS, 375 FIRED, 0 DEAD, and output identical to `make180-r2.out`;
  - my own out-of-repo certificate gives CERT PASS: 0 undefined references, 0 Overfull hbox, 509 pages, identical to `cert180-r2.out`;
  - no label change and no process language.
- **Slice results.**
  - T1-T4 found 0 conflicts with item 180 and no `Problem~\ref{sec:status-*}` in appH.
  - The conservation mentions T3 recorded are consistent with joint-only conservation: the L4101 and L4086 negations or hypotheticals, and L4179/4185 (a stress conserved only together with its supplied source).
  - T5 found that no `Problem~\ref` site remains, no separate-conservation claim remains, and every edited sentence reads correctly in context. It raised two minor interactions, C1 and C2.
  - The status lines the slices quoted agree with the ledger. G's ch17/appH qualifier drift is a pre-existing item awaiting an author decision (S5 #11) and is not affected by 180.

**C1 and C2, checked directly.**
- **C1, ch06 L346-351:** "Whether \(\nabla^\mu\Tent_{\mu\nu}=0\) holds on shell is not automatic from the sign of \(\lambda\). It is a calculation, reserved for Chapter~11."
  - This is a forward-looking question, not a claim; "not automatic" is true.
  - It is misleading because it implies Chapter 11 settles separate conservation, when ch11 L137 says separate conservation "is not implied".
  - It is not edited by 180 and was not introduced by it.
- **C2, ch16 L157 heading:** "Non-conservation of the extra stress."
  - The body correctly states the falsifier against `thm:conservation`. Only the heading could be read as asking for separate conservation.
  - I recorded this in r1 (Finding 3) as needing no action. It stays minor.
- **Why both go to a follow-up.**
  - Neither sentence claims \(\nabla^\mu\Tent_{\mu\nu}=0\), so neither is the defect this package corrects, and neither contradicts any edited text.
  - Folding them in would add ch16 to the package and reopen certified pins, all to improve framing rather than to correct an error.
  - My r2 sibling sweep looked for assertions of conservation and did not catch these phrasings. That scope limit is now recorded; it does not affect the correctness of the package.

## Findings
1. **Full scan (r1/r2 blocker): CLOSED.** The five slices cover all 30 files and found 0 conflicts.
2. **r1 Finding 1: CLOSED.** r1 Finding 3 was adopted and verified.
3. **Minor, follow-up (not required here). C1, ch06 L349-351.** The pointer implies Chapter 11 settles separate conservation. A replacement is under Corrected snippet.
4. **Minor, follow-up (not required here). C2, ch16 L157.** The heading should match the joint-conservation reading. A replacement is under Corrected snippet.
5. **Record, outside this proposal, ranked for follow-up.** Only N1 is a possible mathematical error, so it comes first.
   1. **N1 (T5), appF L37-43.** It defines \(\Tent=-(2/\sqrt{-g})\,\delta U_{\rm ent}/\delta g\), which differs from ch11 `eq:Tent-var` (defined via \(S_{\rm ent}=-\int dt\,U_{\rm ent}\)) in sign and in the time integral. I have not verified this myself.
   2. **C1 and C2**, as above.
   3. **N5.** ch02 L489-491 and ch04 L61 cite an "ultraviolet note" that is not in the bibliography, and ch02 overstates what ch11 proves.
   4. **N9.** appD L14 names McGaugh 2016 without a `\cite`.
   5. **The rest:**
      - N3 garbled appC toy-potential sentence;
      - N4 ch08 L409-411 overstatement;
      - N7 stale gradient-vierbein definitions;
      - N2 and N6 wording;
      - N8 ch18 "not obtained" list;
      - the Problem G n-th-preceding-paragraph references off by one (T4 #1);
      - hard-coded chapter numbers (T1, T2, T4, T5).
   6. **S5 #11 (G label wording) remains an AUTHOR item**, unaffected by 180.

## Scope of what is established
- **Established (textual).**
  - `thm:conservation` gives only joint conservation of the total stress.
  - The four corrected sites now state exactly that.
  - After integration, no chapter claims the entanglement or extra stress is conserved on its own (full scan).
  - All `Problem`-prefixed `sec:status-*` references print correctly.
- **Classification.** M3 in kind: a correction of merged claims (PRIOR-CLAIM-ERROR, same family as item 178), plus housekeeping. Nothing is DERIVED or PROGRAMME-CONDITIONAL output, and nothing closes.
- **Labels.** None change. Problem I stays OPEN / OPTIONAL / PROGRAMME CONDITIONAL, and every critical-path problem keeps its label. Not a breakthrough.

## Recommended disposition
Integrate as-is. The integrator re-checks each PRE pin, then replaces each file wholesale with its spliced file from `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\180-conserved-stress-and-problem-ref-housekeeping\`, then runs `scripts/build_check.py`.

| file | PRE sha1 / B | POST sha1 / B | spliced file |
|---|---|---|---|
| chapters/appE-rar-bridge.tex | 610044a67f19d5c1f5c40121b7b21698ed9137e6 / 13921 | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 | appE-rar-bridge-spliced-r1.tex |
| chapters/appJ-summary.tex | 97d712d72c0ffeebd16a357b4421065ce8b4be4e / 5721 | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 | appJ-summary-spliced-r1.tex |
| chapters/ch18-epilogue.tex | f529a3690c924011463c8966791580a3f5c2b2f2 / 4319 | 6f32f4a39a3b130e6522d702e934e6427beedb15 / 4399 | ch18-epilogue-spliced-r1.tex |
| chapters/appC-integrator.tex | 223e0c4694449e2dd152143c4c284d8e8e3b3e22 / 7889 | 0a88b1f183299d732528804a08aa2fb1cd91aeb8 / 7901 | appC-integrator-spliced-r1.tex |
| chapters/ch02-preliminaries.tex | a3526d1fc2b9b617d2560d5c7ff68221b5c7e895 / 23615 | b009e50e31263479452dde65434c37eaa74e239b / 23627 | ch02-preliminaries-spliced-r1.tex |
| chapters/ch06-entanglement-equilibrium.tex | fa2221221e0c3ba7c8c1e1c22e38d11ac87af029 / 20170 | 693d82a1fe35cdf7d7b74c14e2476848246f9506 / 20182 | ch06-entanglement-equilibrium-spliced-r1.tex |
| chapters/ch10-lorentz-locking.tex | cc39a5baa3d692fd97b01bb8ba81b061c57cc2c4 / 18486 | 13aa049fead9528eaab0afeeac36d6d820813061 / 18498 | ch10-lorentz-locking-spliced-r1.tex |
| chapters/ch11-conservation.tex | eaba42f96af5dfef63604da73c0d8622d8d46708 / 18360 | ccb796f5ddebb7abc561b27c4172ded77806b827 / 18379 | ch11-conservation-spliced-r1.tex |
| chapters/ch13-cores-galaxies.tex | f305038a11bd66ccca103867375ad4567e5f5e04 / 17258 | 3995a0adb2ad1fd4e9e244a2caab2da9d738ed60 / 17374 | ch13-cores-galaxies-spliced-r2.tex |
| chapters/ch14-dissipation.tex | b01bd8322474cda0ccc6297fa4ce1b00ea1bce81 / 17372 | f074631d092fb6b63cef70215fc0f320e1a5e7a1 / 17432 | ch14-dissipation-spliced-r1.tex |
| chapters/ch17-agenda.tex | 1a5fb39b47ff9e8eec0f7da349b1e048b1f764db / 39763 | 76e2d8bfbb938631eae3295fa3caef30097e6e34 / 39763 | ch17-agenda-spliced-r1.tex |

After integration, open a follow-up housekeeping item for C1 and C2, with N1 ranked first in the list above. That item must be anchored on the POST ch06 file (693d82a1…).

## Corrected snippet
These are for the follow-up item, not this package. They need no new physics or assumption, use CRLF, and the follow-up's certificate must re-check Overfull hbox.

**C1, ch06 POST L349-351.** Replace:
```latex
\(\Tent_{\mu\nu}\) by the same rule as~\eqref{eq:T-def}. Whether
\(\nabla^\mu\Tent_{\mu\nu}=0\) holds on shell is not automatic from
the sign of \(\lambda\). It is a calculation, reserved for Chapter~11.
```
with:
```latex
\(\Tent_{\mu\nu}\) by the same rule as~\eqref{eq:T-def}. Whether
\(\Tent_{\mu\nu}\) enters a conserved total stress is not automatic
from the sign of \(\lambda\). Theorem~\ref{thm:conservation} gives
only joint conservation with the matter and tensor stresses, not
\(\nabla^\mu\Tent_{\mu\nu}=0\) separately.
```

**C2, ch16 L157.** Replace `\paragraph{Non-conservation of the extra stress.}` with `\paragraph{Extra stress outside a conserved total.}`.
