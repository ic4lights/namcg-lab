# JOURNAL - item 242-b-apex-channel-completion (append-only)

## r1 - 2026-12-19 - session start
- Dispatch: Problem B, chain-3 head, frontier edge B.nonblock-h2-apex-channel-completion,
  proposed integration ordinal 157. Two source-named facets, one sub-problem:
  (i) a spectral/trace input capturing the per-ray root splitting; (ii) the apex radial
  contribution on the limit-circle range 0 <= mu < 1, incl. self-adjoint-extension dependence.
- Pins read this session: frontier.yaml sha1 2831280d925544245dc581c01a10ac100857e5ff / 3,792,951 B
  (as dispatched); digest.md on-disk pin 59e0ddf0766faf8d8c8c2cd0907be92e9de5f99b / 28,213 B;
  appH POST (post-241) sha1 817b678badc8904ef0369c732b73d6e44f8590b2 / 1,376,052 B / 7,033 CRLF.
- No file written outside proposals/242-b-apex-channel-completion/.

## Round r1 completion (2026-12-19)

Backup of the pre-append JOURNAL.md: JOURNAL_r1_backup.md  sha1 6cecab239061faf128b04129a861ac4eed65cf59  807 B
Superseded JOURNAL.md (entry 1 only):  sha1 6cecab239061faf128b04129a861ac4eed65cf59  807 B

Result: apex extension is form-selected (facet (ii) discharged); the sigma=0 per-ray
dilation family has certified roots {m +- delta}, sin(pi delta)=d^2/sqrt(4+d^4), and
C_ray = B_2(delta)/2 - 1/12 exactly (2.2e-14), reducing to (1/12)(1/n-n) at d=0;
n=2 splits into two rigidly shifted sectors, both in closed form, with finite
X-independent C_ray; zero-cell criterion tr M(0)>2 checked on 7 families.
NOT a general completion: generic certified data still diverge as in item-241.

Artifacts written this round (sha1, bytes):
  cert242_r1.py                      9c5130d618477cd098fe3a47adda17d4cfdaad41  2394
  cert242_r1_output.txt              915119fbfff6b0782f242a0622feeedd83c08b54  1462
  explore242_a.py                    2da8bfefdb481665841a04dfccb1348692ae7773  4422
  explore242_b.py                    2b7767cc75bbf9e00670959f34b378d104b3db35  5224
  explore242_c.py                    a969bbf362f76bdd2c0d6efc2b5c1be5543c361e  5841
  explore242_d.py                    fa2c9896def8310af189fe940e310a1557389851  6740
  explore242_e.py                    f246ae7de1094108b8368af26d4f269cb2a39e0f  9768
  explore242_f.py                    41553b2c13404a5fe43ed23b74c9c380381d4dd9  4305
  explore242_g.py                    ff45e78f5eb63b1c3254833b7ec7f1740f112881  6287
  explore242_h.py                    115792852cd5702f3d9f5af1b4d3c22a7f0be840  3721
  gen242_r1.py                       e7c8486a75e4c080bfbeda8bcc4520b37c4a6252  9403
  gen242_r1_output.txt               f569efc2d0f17abc3ea7ae29637c0d65cf966dfa  1893
  payload_242_r1.tex                 1606883f943a316e71d06d5d755a5a904e9c1e03  3205
  proposal-r1.md                     7413469256a310e92dea21844b78ac3a4d9ded04  30116
  verify242_r1.py                    4fa37d7f3106ffdb2227aebd58e2f3445dc48639  14110
  verify242_r1_output.txt            8f82305cd0e517898f771914243e7d6c8c52c888  6921

Pins: appH PRE 817b678badc8904ef0369c732b73d6e44f8590b2 / 1376052 B / 7033 CRLF;
      payload 1606883f943a316e71d06d5d755a5a904e9c1e03 / 3205 B / 12 CRLF;
      POST 5091439242b54228f6de74d654707d81dbec3964 / 1379257 B / 7045 CRLF.
      digest 59e0ddf0 (navigation only); frontier.yaml 2831280d / 3792951 B.

No file outside proposals/242-b-apex-channel-completion/ was written. No git write
command was run. build_check.py and make_digest.py were not run (orchestrator-exclusive).

## Round r2 - 2026-12-20 - revision round (review-r1.md ACCEPT WITH REQUIRED REVISIONS)

Backup of the pre-append JOURNAL.md: JOURNAL_r2_backup.md  sha1 e9ee67ab53ab46a4a1d160ade9c0c71888d30347  3408 B
(= the JOURNAL.md state at dispatch; append-only, the r1 entry above was NOT edited.)

Review addressed: review-r1.md  sha1 1243eaaa694b110f9817309e6191bb339e43f1be  19399 B  (frozen, read in full).
Verdict: ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS none | PROGRESS first | OPEN 0/1.

Dispositions:
  MAJOR 1  FIXED   - the r1 apex sentence stated the branch-selection test in the kinetic-only
                     Liouville form. False at mu=1/2 (the "singular" branch is r^0=1, K=0 exactly)
                     and incomplete at mu=0 (the regular branch has K=(1/4)ln(1/eps) -> inf, so
                     kinetic energy alone cannot select). Replaced by the gatekeeper's corrected
                     snippet, copied from the review-r1.md fence, NOT from any message:
                     snippet_242_r2.txt  sha1 636e914b648c2c1fb71d50a98cf9b6fa66ae350c  419 B
                     (pure ASCII, no CR, no trailing newline -> no conversion needed).
                     The corrected test is the form already recorded at appH L2271-2273,
                     int(|g'|^2 + mu^2|g|^2)dx with 1/4-lambda = mu^2, equivalently the cone form
                     int(|R'|^2 r + mu^2 R^2/r)dr. Values: regular mu(1-eps^{2mu}) -> mu, exactly 0
                     at mu=0; singular mu(eps^{-2mu}-1) -> inf for EVERY mu in (0,1) incl. 1/2;
                     log branch ln(1/eps) -> inf at mu=0.
  MINOR 1  ADOPTED - "energy-finite functions" -> "the closure of smooth sections under the form
                     norm" (matches appH L2315-2316). Researcher decision, recorded in proposal-r2.
  MINOR 2  RECORDED- proposal-r1.md L331 quotes escape_survival as 71/27; the recorded gen output
                     says 70/26 (authoritative). r2 value: 76 tokens / 27 distinct, delta exactly
                     {\lambda:1, \mu:5} from the three raw-byte edits.
  MINOR 3  RECORDED- explore242_b.py L124 lambda-index crash; records not gates; numbers reproduce
                     from explore242_d.py D4.
  MINOR 4  RECORDED+ REFINED - 0.003183 (proposal-r1 L433) is 2*delta at d=0.1, not the binding
                     separation; the binding one is 2*delta(d=0.05) = 7.9577e-4. Policy still holds
                     (C-run spacing 5e-4 is finer). The review's "G1 integer-point separation"
                     label for 0.003183 is also not what the number is.
  MINOR 5  RECORDED- verify242_r1.py V7 reuses item-241's "G1" tag on different data; rename
                     deferred (frozen file).
  MINOR 6  ADOPTED - closer "derived for ... the two sectors at n=2" -> "checked for ..." (the
                     n=2 finiteness is numerical at two d values). Researcher decision.

Payload edits: 3 raw-byte replacements on the FROZEN r1 payload, +236 B, 3205 -> 3441 B.
New verification: verify242_r2.py, mu in {0,.05,.1,.2,.3,.4,.49,.5,.51,.6,.7,.8,.9,.99} -- the FULL
limit-circle range INCLUDING 1/2, which the r1 V8 grid {0.2,0.4,0.6,0.8,0.99} skipped.
16/16 checks, 9/9 positive controls fired, exit 0. Teeth: W4 kinetic-only = 0.000000e+00 at mu=0.5
while the corrected form gives 5.0e+09; W5 kinetic-only = (1/4)ln(1/eps) diverging while the
corrected form gives 0 at mu=0; W4-ctrl asserts the r1 grid omission so the blind spot is visible.

Frozen r1 set re-run untouched: verify242_r1.py output BYTE-IDENTICAL to the recorded run
(both sha1 8f82305cd0e517898f771914243e7d6c8c52c888, 6921 B; 23/23 checks, 10/10 controls).

Superseded r1 pins -- NOT to be carried forward:
  payload_242_r1.tex      1606883f943a316e71d06d5d755a5a904e9c1e03  3205 B  (frozen, still on disk)
  gen242_r1.py            e7c8486a75e4c080bfbeda8bcc4520b37c4a6252  9403 B  (frozen)
  cert242_r1.py           9c5130d618477cd098fe3a47adda17d4cfdaad41  2394 B  (frozen)
  verify242_r1.py         4fa37d7f3106ffdb2227aebd58e2f3445dc48639  14110 B (frozen)
  proposal-r1.md          7413469256a310e92dea21844b78ac3a4d9ded04  30116 B (frozen)
  POST prediction         5091439242b54228f6de74d654707d81dbec3964  1379257 B / 7045 CRLF  SUPERSEDED

r2 artifacts (sha1, bytes):
  snippet_242_r2.txt                  636e914b648c2c1fb71d50a98cf9b6fa66ae350c  419
  payload_242_r2_canonical.tex        918acc9a77857d4805090adc4e286ef8f680a193  3441
  gen242_r2.py                        4a65eb8c9933f5d7b9c5c6614ef88b9f731e358b  10500
  gen242_r2_output.txt                df5928911dc877c2d3cc71df54b2dc776b875dc9  2748
  verify242_r2.py                     4d33b16175dda0ccdf997cb4861c0918cabaf257  12067
  verify242_r2_output.txt             db409c6f5e03f94805d1f53f6b1b90607dc17bba  7669
  verify242_r1_rerun_r2_output.txt    8f82305cd0e517898f771914243e7d6c8c52c888  6921
  cert242_r2.py                       3109d57d694c6c1603fbc9dfc38c579ffcb6c932  3029
  cert242_r2_output.txt               5484c5114d9851f8b97ce1df49e072f7d8f06a98  1636
  marginscan242_r2.py                 c95c8dd3d303981cce46463b8a9e66178c13bcec  6353
  marginscan242_r2_output.txt         98c623ed1cd4c55a6685ed9d3e6ee38f4a043c44  962
  marginscan242_r2_attempt1_FAIL.py   7c9caa53097994e1cf2aa1ef6e679556a296b849  3443  (superseded copy)
  marginscan242_r2_output_attempt1_FAIL.txt  2994861bc26eed233df3796eb26e5e9ea496c932  974
  fence242_r2.py                      8539f1dabe1cc017c43fcfa71abca8559c92912f  7078
  fence242_r2_output.txt              2a787bfbcdc2a713de1969b65143a044c0f17061  1279
  JOURNAL_r2_backup.md                e9ee67ab53ab46a4a1d160ade9c0c71888d30347  3408
  proposal-r2.md                      (hash recorded in the dispatch message; this file is appended
                                       after the proposal is finalised, so it cannot self-pin)

Certificate: cert242_r2.py -> CERT PASS. Out-of-repo splice + pdflatex/bibtex/pdflatex/pdflatex
rc=[0,0,0,0]; 0 undefined citations, 0 undefined references, 0 multiply defined; 0 bibtex warnings;
Overfull hbox total 0, >2.0pt 0, max 0.000pt; 583 pages; 17/17 presence probes; git diff --check
rc=0 with a fired trailing-space control; scratch trees removed.
Margin scan (redundant cross-check): MARGIN SCAN PASS, r1 and r2 both 0 overfull, CTRL-r1/CTRL-r2
both FIRED. Scratch %TEMP%\margin242r2_81otzhcg removed by the script.
Fence identity: fence242_r2.py -> 14 passed, 0 failed, FENCE IDENTITY PASS. The proposal's
```latex fence equals payload_242_r2_canonical.tex byte-for-byte after LF->CRLF, and the payload
sentence equals the review-r1.md fence byte-for-byte. Idempotent on re-run.

New discrepancy recorded (not disputed): review-r1.md MAJOR 1 quotes the mu=0 regular-branch
kinetic energy as "measured 628.8 at eps=1e-10"; the analytic value is (1/4)ln(1/eps)=5.7565,
confirmed at four truncations (W5). 628.8 is a uniform-grid discretization artifact. The
qualitative claim -- kinetic energy alone diverges at mu=0, so it cannot select -- is correct and
is exactly what the revision turns on.

Pins: appH PRE 817b678badc8904ef0369c732b73d6e44f8590b2 / 1376052 B / 7033 CRLF (re-verified live
twice: at round start and inside the certificate); anchor count 1 at byte offset 356531, line 2491.
POST prediction f0d6b98e7e0618f5b42179f0f29d88ea112405c5 / 1379493 B / 7045 CRLF
(= PRE + 3441 B payload), payload at POST lines 2491-2502, anchor 2491 -> 2503.
The integrator must recompute these live and re-verify the anchor before splicing. Ordinal 157.

No file outside proposals/242-b-apex-channel-completion/ was written. No git write command was run.
build_check.py and make_digest.py were not run (orchestrator-exclusive). No status, priority or
completion label was changed. Facet (i) of the edge remains NOT closed: generic certified data
still diverge per item-241.
