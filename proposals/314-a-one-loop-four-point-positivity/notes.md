# 314 notes (progressive)

## 2026-12-28 start
- PRE appH sha1 030cad22f36e441ad83d24351421df3898d5085e / 1777989 B: MATCHES (sha1 of bytes; git blob hash differs, irrelevant).
- Read: ledger ## 215-224; appH sec:status-A paragraphs L3117-3368 (items 217, 219, 220, 221, 223, 224) in full.
- 307 (stalled, not integrated): symmetrisation lemma (rotation form on rho-even = sigma_1-RP of mu_s) and tree V four-leg
  form on null-vector products indefinite in fuzzy torus. Usable as method only, not citable in text.
- IKKT1997 pdf pp. 11-17 read (rendered): (3.17),(3.24),(3.51),(3.52). (3.51) gives the ordered F^4 structure
  W = -Tr(P^-2 F_mn P^-2 F_nl P^-2 F_lr P^-2 F_rm) - 2 Tr(..F_mn..F_lr..F_mr..F_ln) + 1/2 Tr(..F_mn..F_mn..F_lr..F_lr)
      + 1/4 Tr(..F_mn..F_lr..F_mn..F_lr) + O(F^5), in the expansion where [P,F] is dropped (leading 1/d).
- Chepelev-Tseytlin hep-th/9709087: abstract only (F^4 terms of 1-loop SYM reproduce leading potentials). Body NOT read.

## Plan
1. Reduction: at (10,16), C=0, common cut-off, transverse A: delta(-Box)=0; weighted traces of 1,2,3 generators vanish
   -> order-A^4 term = four-generator term only. Duhamel normalisation t^4/4 int_Delta3.
2. Closed-form plane-wave kernel: 16 sign patterns eps; planar = eps constant; Gaussian K-integral exact.
3. UV finite (integrand ~ t at t->0), IR finite at varsigma=0 generic momenta.
4. Sign on linearly polarised transverse plane waves: strictly negative; tree quartic vanishes there.
5. Positivity: order counting (F^4 at relative g^4, tree four-leg at g^2); rho non-invariance witness; R_pi invariance.

## gens.py (done, output gens.out)
- IKKT (10,16): weighted traces of 1,2,3 generators vanish for all ordered index choices (max 0.0).
  Controls fire: D=6 chiral (s=4) 2-gen 1.5, 3-gen 0.75; D=10 spinor weight -1/4: 2-gen 1.0, 3-gen 0.5.
- -2 * sum_i w_i tr[(S.F1)(S.F2)(S.F3)(S.F4)] == IKKT (3.51) ordered structure after cyclic averaging, ratio 1.000000
  on 3 random quadruples (S.F = sum_{a<b} Sigma^{ab} F_ab). So the commuting limit of my Gamma^(4) is IKKT (3.51) exactly.
- single unit generator: sum w tr Sigma^4 = 3/2.

## kernel.py + checks (done)
- t1.py: simplex volumes exact; n=2 generator term of my machinery == item-224 formula (vector species, t0=0.3, vs=0.2)
  to 10 digits (-0.0269448209 both). Convention: Gamma = 1/2 * (item-224 "second variation").
- t2.py: n=4 Moyal/Gaussian closed form vs brute-force Gauss-Hermite 36^4: rel diff 1e-15.
- t3.py: Duhamel 4th-order coeff = (t^4/4) int_Delta3 (3.5962444 both; without 1/4 off by 4).
- explore1.py: single linearly polarised real wave: Gamma^(4) < 0 at all 16 (theta, p, t0, vs) combos tried, Im ~ 1e-17.
- explore2-4: two-wave (lin/circ), designed orthogonal 3-4 waves, random 3-wave, lattice {a,b,a+b,a-b} 4-wave families:
  Gamma^(4) < 0 on all 40 configs (Im <= 1e-14). No class-wide claim (307 lesson): report on computed families only.
- explore5: W[u o rho] == W(theta1 -> -theta1) != W (rel ~0.5-3%); W[u o R_pi] == W exactly; control with momenta in
  (x1,x2) only: rho-invariant. explore6: rho-difference stable under quadrature m=6..16 (0.1680->0.1695); t0->0 converges
  ~ t0^2 (UV finite).
- Order counting: phi = u/g; tree four-leg first-order chaos-2 term relative O(g^2); Gamma^(4) relative O(g^4).
- Decision: rotation-form positivity of the four-linear form with two legs reflected NOT computed (12-dim integral);
  recorded as the open step. Hermiticity argument for rho kept in proposal only (density step not written out).

## payload r1 (done)
- payload_src_r1.tex; make_payload_r1.py -> INS 60f5d6d6.../5917 B CRLF=35; POST 6a0d91f8efaaba8fe252d66fdf6904b867e0f2c2/1783906 B.
- First cert FAILED (19.2pt overfull: Gamma^(4) display with \qquad F_i definition); moved F_i to text; cert_r1.out PASS:
  rc=[0,0,0,0], 0 undefined, 0 overfull >2pt, 704 pp, 5/5 probes once, diff-check control FIRED.
- verify_314.py ALL PASS default and --offdef.
- Next: proposal-r1.md.

## proposal-r1.md written (done). Package complete for round 1.

## Round 2 (2026-12-28): review-r1.md ACCEPT WITH REQUIRED REVISIONS -> r2

### review-r1.md read in full
VERDICT ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS RESEARCHER-DECISION | PROGRESS first.
F1 (minor, wording): "the weighted trace ... is 3/2" invites reading 3/2 as the weighted trace of the full
four-generator product; reviewer supplies replacement text (R1). F2 (minor, scope): item 219 (appH L3190-3192)
already records rho carrying V to the theta1-reversed functional; decide keep/drop the rho clause (R2, mine);
must NOT say rho reflection positivity fails. F3 (minor, clarity): name the paragraph behind "the preceding
paragraph" (R3). Reviewer re-derived IKKT (3.51), the Duhamel 1/4 and the kernel independently; could not compile
(permission denied) so relied on the pinned cert_r1.out; did not reproduce the 46-configuration count.

### R1 accuracy analysis (check_r1_wording.py, ALL PASS)
The reviewer's replacement names the object "a single unit generator Sigma_i^{mu I} of the plane of Theta p and a".
That identification is false in general: for one real wave each leg carries delta F_{mu I} prop. (Theta p)_mu a_I,
so the leg generator is the SIMPLE BIVECTOR B = (Theta p) wedge a (simple because Theta p lives in the first four
coordinate blocks and a in the last six, hence orthogonal), a combination of up to 24 coordinate-pair generators.
Verified numerically (C1-C6):
  C1  sum_i w_i tr((Sigma^{ab})^4) = 3/2 for all 45 coordinate pairs (max dev 0.00e+00)  -> reviewer's NUMBER is right
  C1b split: vector 2.000000, spinor -0.500000
  C3  B simple: rank 2, B^2 = -|w|^2|a|^2 P_plane; spinor square -1/4 |w|^2|a|^2 1 (20 trials)
  C2  sum_i w_i tr(B^4) = (3/2)|Theta p|^4|a|^4 for simple B (max dev 1.82e-12)           -> 3/2 is right for B too
  C5  leg-coefficient product of a real wave = 1/16 > 0 (max dev 1.49e-17), independent of phase
  C4  four legs sharing one generator: weighted trace = (prod c_j)(3/2)|Theta p|^4|a|^4 (max dev 1.71e-13)
  C6  CONTROL: non-simple bivector (e0^e4 + e1^e6) has weighted trace 0, not 3/2 -> simplicity is essential
So r1 was not false (3/2 holds for a coordinate-pair generator AND for the simple bivector), but the LABEL was
wrong. Applied the reviewer's text with the label corrected: generator named Sigma_i by apposition, "the same for
all four legs" added (needed for the factorisation of the four-leg product), explicit four-fold product kept.
Longest new inline math body 64 B < kit max_inline 90 B: no guard threshold loosened.

### R2 decision (mine): KEEP the rho clause, tightened
Reason: it is the only record in the package that the one-loop quartic term shares the rho non-invariance already
recorded for V, which avenue (5) / the rho-RP question consumes; dropping it would leave the symmetry sentence with
only R_pi invariance. Tightening names item 219's paragraph by the manuscript's own phrasing ("the paragraph on a
reflection of the Gaussian fluctuation measure", cf. appH L3359) and closes with "which records the same
non-invariance for the one-loop term and not a new property of rho". No sentence claims rho reflection positivity
fails; guards forbid "reflection positive", "Hermitian", "sesquilinear", "fails" with positive controls.

### R3 applied
"...the two-point formula of the preceding paragraph, on the one-loop self-energy with a common proper-time
cut-off". Named paragraph = item 224 (appH L3327), which does contain the two-point formula (L3350-3354); item 223
(L3293) is the paragraph with the content. Apposition style matches appH L3357/L3359.

### Tier-3 Hermiticity: stays out (guards no-hermiticity-argument / no-reflection-positivity-claim / no-fails-claim).

### payload r2 (done)
- payload_src_r2.tex sha1 da1916efa9e0e1befdb450020576d32b8eea94c7 / 6308 B (+427 B over r1).
- make_payload_r2.py sha1 cfe30643b1b1db68429cde2b7e2c8f21475f831f -> GENERATOR OK (make_payload_r2.out):
  PRE re-hashed 030cad22.../1777989 B; payload guards CLEAN; 23 CTRL-FIRED kit controls; escape survival OK
  (170 backslash commands); GUARD status/crlf/noeps/nolabel/closer/scope/accounting/slice all True; 16 package
  CTRL-FIRED lines incl. provenance-drift and provenance-noop (r2 must equal r1 + the three EDITS, each old
  text exactly once); status lines unchanged: 17; refs ['ass:dictionary']; cites ['IKKT1997'].
- INS 3138149bb33f0e4a6bcb4e5ae0f44d4248cdcc20 / 6344 B CRLF=35.
  POST 1421b385bc1f777a67d9c334d70eca9b83920049 / 1784333 B. Anchor PRE line 3370 -> POST line 3405;
  payload occupies POST lines 3370-3404.
- verify_314.py default and --offdef: ALL PASS, byte-identical to the r1 pins (1758 B each).

### cert r2
- First run: rc=[0,0,0,0], 0 undefined, 0 multiply defined, 0 bibtex warnings, Overfull hbox total 0 / >2pt 0 /
  max 0.000pt, 704 pages, git diff --check rc=0 with the trailing-space control FIRED, scratch removed -- but
  probe 'on the one-loop self-energy with a common proper-time cut-off' returned 0. Cause: the kit flattens
  probes with re.sub(r'-\s*\n\s*','',txt) then re.sub(r'\s+',' ',txt), so a hyphenated compound broken at a
  line end ("proper-\ntime") is de-hyphenated to "propertime" and a probe containing that hyphen cannot match.
  The compile itself was clean; the probe string was fragile, not the text. Saved as cert_r2_probe1.out after
  re-running with the hyphen-free probe 'the preceding paragraph, on the' (count 2: one pre-existing wrapped site
  at appH L10561 "of the preceding\nparagraph, on the continuation", plus mine).
- Second run (cert_r2.out): unique hyphen-free probe 'point formula of the preceding paragraph, on the'.

### Margin note
The 19.2pt overfull of the Gamma^(4) display was an r1 problem, already fixed in r1 by moving the \qquad F_i
definition into text. r2 does not touch that display. Both r2 compiles show 0 boxes over 2pt.

## Round 2b: bare \Sigma_i rejected, explicit plane contraction adopted

The first r2 wording named the generator by the bare symbol \(\Sigma_i\) ("the unit generator
\(\Sigma_i\) of the plane of \(\Theta p\) and \(a\)"). That symbol is already used in this appendix
for something else: appH L7965 "\(\sum_iw_id_i=0\) and \(\sum_iw_i\operatorname{tr}(\Sigma_i\cdots\Sigma_i)=0\)"
and appH L9358 "Because \(\Sigma_i\) acts on the species index only", where \(\Sigma_i\) denotes the
species generator array, the manuscript everywhere else writing \(\Sigma_i^{ab}\) with an explicit pair.
Introducing a bare \(\Sigma_i\) for a contracted plane generator would therefore add a second referent for
an existing symbol. Superseded variant kept as payload_src_r2a.tex (sha1 da1916efa9e0e1befdb450020576d32b8eea94c7,
6308 B) with its certificate cert_r2a.out (sha1 c4d55971b27df85edc3e5fcabd70bb14733f4344, CERT PASS, 8/8 probes
once, 0 overfull) so the iteration stays auditable.

Final R1 wording (payload_src_r2.tex, sha1 c6f8891b1c11d31175c8665c0f6744ab8b7b47f1, 6381 B): the plane
generator is written out as \(\Sigma_i^{(p,a)}=\sum_{\mu,I}(\Theta p)_\mu a_I\,\Sigma_i^{\mu I}\), "carried by
all four legs up to sign and coefficient", and the trace is given exactly,
\(\sum_iw_i\operatorname{tr}((\Sigma_i^{(p,a)})^4)=\tfrac32\,|\Theta p|^4|a|^4\), which is what
check_r1_wording.py C2 and C4 verify (max dev 1.82e-12 and 1.71e-13). This is strictly more accurate than the
reviewer's "unit generator ... is 3/2", which hides the |\Theta p|^4|a|^4 normalisation.
New guard no-bare-sigma-i: regex \Sigma_i(?!\^) must not match; positive control injected.
Longest inline math body in the payload is 72 B (the pre-existing \(\mathcal F_i\) definition), the new
\(\Sigma_i^{(p,a)}\) definition is 65 B; kit max_inline is 90 B, no threshold loosened.

Regenerated pins (make_payload_r2.py sha1 d22b1b5091b6e72a1e62c6534f91f42a1225bee6, 11522 B):
  payload guards CLEAN, 40 CTRL-FIRED lines, escape survival OK (173 backslash commands),
  provenance 5881 B -> 6381 B over R3,R1,R2 each old text exactly once,
  GUARD status/crlf/noeps/nolabel/closer/scope/accounting/slice all True, status lines unchanged: 17,
  refs ['ass:dictionary'], cites ['IKKT1997'].
  INS 157d4e31253cdeab7c862a548082cd76df10181c / 6417 B / CRLF=35
  POST de01b9aa30a04c9910d97ea5278af3b7749d3a50 / 1784406 B
  anchor PRE line 3370 -> POST line 3405; payload occupies POST lines 3370-3404.
verify_314.py default and --offdef: ALL PASS, byte-identical to the r1 pins (acc39fc0... / ba95582..., 1758 B).

## Round 2 final (2026-12-28): CERT PASS, proposal-r2.md written

- cert_r2.out: spliced de01b9aa.../1784406 B; rc=[0,0,0,0]; 0 undefined citations/references,
  0 multiply defined, 0 bibtex warnings; Overfull hbox total 0 / >2.0pt 0 / max 0.000pt; 704 pages;
  8/8 probes at count 1; git diff --check rc=0 with the trailing-space control FIRED; scratch removed;
  CERT PASS.
- Proposal probes are hyphen-free and source-unique (the kit flattens '-\n' to '', so a hyphenated
  compound broken at a line end cannot be matched by a probe containing that hyphen).
- proposal-r2.md written: sha1 e863e32b5db448cfb4502b8ba8e3e78587492bde, 34999 B.
- Verified this session: r1 payload NOT integrated (the string "The one-loop quartic term of the
  transverse fluctuations" is absent from the current appH); appH L3190-3192 is item 219's rho
  passage; appH L3357/L3359 use "the paragraph on ..." naming; appH L7965/L9358 use bare Sigma_i;
  appH L10561 is the pre-existing wrapped "preceding paragraph, on the" site; ch17 L721-723 is the
  Problem A criterion; make_digest --check prints DIGEST STALE (head changed), so PRE was re-hashed.
