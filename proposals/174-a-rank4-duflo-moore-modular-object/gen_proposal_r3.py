# -*- coding: utf-8 -*-
"""Item 174 r3: proposal-r3.md = proposal-r2.md + "Changes from r2" + r3 payload line, hashes, scripts, certificate.
Every replacement applies exactly once.  Run from the repo root:
    python proposals/174-a-rank4-duflo-moore-modular-object/gen_proposal_r3.py"""
import os

D = 'proposals/174-a-rank4-duflo-moore-modular-object'
p = open(os.path.join(D, 'proposal-r2.md'), 'rb').read().decode('utf-8')
assert '\r' not in p

CHANGES = r'''# Proposal 174-a-rank4-duflo-moore-modular-object, round 3

## Changes from r2

This round answers the r2 verdict (ACCEPT WITH REQUIRED REVISIONS, `review-r2.md`). Finding 1 is the only required change, and it is the only change: payload L50.

| r2 finding | Class | Action | Edit |
|---|---|---|---|
| 1. L50 names ln h_P "the Plancherel modular Hamiltonian"; under the book's convention H = -ln rho (appB eq:appB-SH, ch06 eq:HD-SD, payload L69 -ln Delta_L) it is -ln h_P | minor, required | **Adopted verbatim**, the gatekeeper's first option. The conjugacy identity [X_0, ln h_P] = 2i ell is unchanged; [X_0, -ln h_P] = -2i ell, so X_0 is conjugate to -ln h_P up to the sign convention of the conjugate pair, as the gatekeeper's snippet states. | L50 |
| 2. Optional: Tr(varrho .) explicit | optional | Not adopted (the review marks it not required; keeping r3 to one line). | none |
| 3. Optional: cross-reference to Problem G exit (i) | optional, declined by the gatekeeper | Not adopted. | none |
| 4. Optional: closer grammar | optional | Not adopted (173 precedent, as in r2). | none |
| 5-8. Outside the proposal (ch13 eq:G-sss sign, label wording, S5 follow-ups) | outside | Not in this package; no file outside the proposal folder is touched. They need separate items. | none |

**The edit (payload_src_r2.tex L50 -> payload_src_r3.tex L50):**
```
- One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian.
+ One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).
```
- `edit174_r3.py` pins payload_src_r2.tex (36949149..., 9,230 B) and applies the edit exactly once (+23 B).
  - Stale-text check: the r2 wording "Plancherel modular Hamiltonian." is gone and the r3 line occurs exactly once.
  - Three positive controls fire: r2 text restored, r2 text re-injected, r3 text duplicated.
  - Line diff: only L50 changed. Backslashes 695 + 4 = 699.
- `gen_make174_r3.py` derives `make174_r3.py` from the pinned `make174_r2.py` (b1cd51ea..., 16,822 B) by 13 exactly-once replacements:
  - r3 pins and file names;
  - backslash count 699;
  - a new forbidden guard `forbid-stale-L50` with its control;
  - the full corrected L50 as a required token (36 tokens), with a control that flips `-\ln h` to `\ln h`;
  - the bib POST is recomputed and asserted equal to the pinned `bib-spliced-r2.bib` (1acf6e41..., 41,590 B), which is reused unchanged.
- The mathematics, the bib, the anchor, the placement and every other payload line are unchanged from r2.

**r3 hashes:**
- appH: PRE c5f79e808752add37ca0835057272d95c3ca357d (1,080,031 B, re-hashed); INS 634d42dc19b51a7b4ce5b0900f46a44635ab0b36 (9,330 B, 76 CRLF); POST 5ad72b56adba3b04662ad1bac6bd46b6280db95f (1,089,361 B).
- bib: PRE b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 (40,942 B, re-hashed); POST 1acf6e41562218d5eaf3053f09689bea3a2ccc37 (41,590 B), unchanged from r2.
- payload_src_r3.tex: 74fe110c2d5967cf57d4381ad22245acd264e736 (9,253 B).

**Certificate (cert174-r3.out):** rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0; Overfull hbox total 0, > 2.0pt 0, max 0.000pt; 507 pages; probe 'Plancherel modular Hamiltonian': 1; git diff --check rc=0 with its control FIRED; CERT PASS.

The sections below are r2's, with the payload line, the hashes, the scripts and the certificate updated to r3.

'''

R = [
    ('# Proposal 174-a-rank4-duflo-moore-modular-object, round 2\n\n', CHANGES),
    (r'**Payload.** payload-r2.bin: 9,307 B, CRLF (76 line endings), sha1 cb1480dca3b1cd9aa59361d8eeaca322f81804fe. Its source is payload_src_r2.tex: LF, 9,230 B, sha1 36949149245fc9f89d2523f567a5b08b613ac2e8.',
     r'**Payload.** payload-r3.bin: 9,330 B, CRLF (76 line endings), sha1 634d42dc19b51a7b4ce5b0900f46a44635ab0b36. Its source is payload_src_r3.tex: LF, 9,253 B, sha1 74fe110c2d5967cf57d4381ad22245acd264e736.'),
    ('make174_r2.py asserts this adjacency.', 'make174_r3.py asserts this adjacency.'),
    ('\n' + r'One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian.' + '\n',
     '\n' + r'One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).' + '\n'),
    ('## Verification scripts\n\n',
     '## Verification scripts\n\n'
     'New in r3 (no r2 file was modified):\n'
     '- **edit174_r3.py.** payload_src_r2 -> payload_src_r3, the single L50 edit, exactly once; 3 stale-text controls FIRED; only L50 changed; backslashes 695 + 4 = 699. Writes payload_src_r3.tex and SRC_PIN_r3.txt. Output: edit174-r3.out.\n'
     '- **gen_make174_r3.py.** Derives make174_r3.py from the pinned make174_r2.py (13 exactly-once replacements). Output: gen_make174-r3.out.\n'
     '- **make174_r3.py.** The r3 generator: r2 guards plus `forbid-stale-L50` (control FIRED) and the corrected L50 as required token (control FIRED); bib POST asserted equal to bib-spliced-r2.bib. Writes payload-r3.bin and appH-spliced-r3.tex. Output: make174-r3.out.\n'
     '- **gen_proposal_r3.py.** Builds this file from proposal-r2.md.\n'
     '- selftest174-r3.out, cert174-r3.out.\n\n'
     'r2 scripts (unchanged, kept for the audit trail):\n\n'),
    ('### Reproduction pack (run from the repository root)\n```\n',
     '### Reproduction pack (run from the repository root)\n'
     'r3 commands:\n```\n'
     'python proposals/174-a-rank4-duflo-moore-modular-object/edit174_r3.py        # "EDIT L50 applied exactly once (+23 B)", 3 x CTRL-FIRED, r3 sha1 74fe110c...\n'
     'python proposals/174-a-rank4-duflo-moore-modular-object/gen_make174_r3.py    # make174_r3.py sha1 11d7a3ea2eefe2e88b9c7dd5d7597243282b7d05 17415 B\n'
     'python proposals/174-a-rank4-duflo-moore-modular-object/make174_r3.py        # INS 634d42dc... 9330 B; POST 5ad72b56... 1089361 B\n'
     'python scripts/payload_kit.py selftest                                       # SELFTEST PASS (23 positive controls fired; ...)\n'
     'python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/174-a-rank4-duflo-moore-modular-object/appH-spliced-r3.tex bib/namcg.bib=proposals/174-a-rank4-duflo-moore-modular-object/bib-spliced-r2.bib --probe "Duflo" --probe "Aniello" --probe "Plancherel modular Hamiltonian" --probe "standard pair built from the matrices alone"\n'
     '```\n'
     'r2 commands (still valid; they reproduce the r2 artifacts):\n```\n'),
    ('Kit and guard lines (from make174-r2.out):\n```\n'
     'payload guards: CLEAN   (CTRL-FIRED x23 kit; forbid-* x15 + 3 negative controls; escape-survival x6; required-tokens 35, x7 controls)\n',
     'Kit and guard lines (from make174-r3.out):\n```\n'
     'payload guards: CLEAN   (CTRL-FIRED x23 kit; forbid-* x16 + 3 negative controls; escape-survival x6; required-tokens 35, x8 controls)\n'),
    ('INS   sha1 cb1480dca3b1cd9aa59361d8eeaca322f81804fe  9307 B  CRLF=76\n'
     'POST  sha1 4431d9298a471d69feb90c182b975d889dd07fc5  1089338 B\n',
     'INS   sha1 634d42dc19b51a7b4ce5b0900f46a44635ab0b36  9330 B  CRLF=76\n'
     'POST  sha1 5ad72b56adba3b04662ad1bac6bd46b6280db95f  1089361 B\n'),
    ('BIB PRE 40942 B -> POST 41590 B (sha1 1acf6e41562218d5eaf3053f09689bea3a2ccc37); 130 keys, all unique\n```\n'
     'Certificate (cert174-r2.out):\n',
     'BIB PRE 40942 B -> POST 41590 B (sha1 1acf6e41562218d5eaf3053f09689bea3a2ccc37); 130 keys, all unique\n'
     'bib POST equals the pinned bib-spliced-r2.bib (sha1 1acf6e41..., 41590 B); reused unchanged\n```\n'
     'Certificate (cert174-r3.out, appH-spliced-r3.tex + bib-spliced-r2.bib):\n'),
    ("probe 'Duflo': 3; 'Aniello': 1; 'standard pair built from the matrices alone': 1; 'translations with positive generator': 1\n",
     "probe 'Duflo': 3; 'Aniello': 1; 'Plancherel modular Hamiltonian': 1; 'standard pair built from the matrices alone': 1\n"),
    ('**r2 hashes:**\n'
     '- appH: PRE c5f79e808752add37ca0835057272d95c3ca357d (1,080,031 B); INS cb1480dca3b1cd9aa59361d8eeaca322f81804fe (9,307 B); POST 4431d9298a471d69feb90c182b975d889dd07fc5 (1,089,338 B).\n',
     '**r3 hashes** (r2 INS cb1480dc... 9,307 B and POST 4431d929... 1,089,338 B are superseded):\n'
     '- appH: PRE c5f79e808752add37ca0835057272d95c3ca357d (1,080,031 B); INS 634d42dc19b51a7b4ce5b0900f46a44635ab0b36 (9,330 B); POST 5ad72b56adba3b04662ad1bac6bd46b6280db95f (1,089,361 B).\n'),
    ('- Other files: payload_src_r2.tex 36949149245fc9f89d2523f567a5b08b613ac2e8;',
     '- Other files: payload_src_r3.tex 74fe110c2d5967cf57d4381ad22245acd264e736; payload_src_r2.tex 36949149245fc9f89d2523f567a5b08b613ac2e8;'),
    ('## Decisions Taken\n\n',
     '## Decisions Taken\n\n'
     '- **r3, finding 1: the first option, verbatim** ("...the Plancherel modular Hamiltonian \\(-\\ln h_{\\mathrm P}\\)."). It names the modular Hamiltonian in the book\'s convention H = -ln rho, consistent with payload L69. Rejected: the alternative "the generator \\(\\ln h_{\\mathrm P}\\) of \\(\\sigma^{\\mathrm P}\\)", which is equally correct but duplicates the word "generator" already used at L48.\n'
     '- **r3, optional findings 2-4: not adopted**, to keep the round to the one required line.\n'),
    ('Routine. The r1 assessment is unchanged:', 'Routine. The r1 and r2 assessment is unchanged:'),
    ('## Special instructions for the gatekeeper\n\n',
     '## Special instructions for the gatekeeper\n\n'
     '- **r3 re-check:** only payload L50 changed (diff in "Changes from r2"); re-run edit174_r3.py, gen_make174_r3.py, make174_r3.py and the certificate; confirm INS 634d42dc... and POST 5ad72b56..., and that the bib POST is the r2 one.\n'),
]
for old, new in R:
    assert p.count(old) == 1, 'count %d: %r' % (p.count(old), old[:80])
    p = p.replace(old, new, 1)
assert 'Plancherel modular Hamiltonian.' not in p.split('## Changes from r2')[1].split('## Result')[1]
open(os.path.join(D, 'proposal-r3.md'), 'wb').write(p.encode('utf-8'))
print('wrote proposal-r3.md (%d replacements, each exactly once), %d B' % (len(R), len(p.encode('utf-8'))))
