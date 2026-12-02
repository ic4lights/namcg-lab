"""Item 148 r2 proposal splicer. Run from this folder:
    python -I make_proposal_r2.py
Assembles proposal-r2.md by consuming the '<!--P2-->' sentinel written by the researcher's first pass:
the r1 sections that carry forward unchanged (Adversary tests, Claim classification is inside the first
pass, Proposed-changes intro, payload latex fence with the ONE mandated sentence replacement, the
authoritative-bytes note, the three math-script verification rows, off-default coverage, Decisions Taken,
Milestone, Status-label, Author decision, Remaining open step, Special-instruction bullets) are extracted
by line range from proposal-r1.md, so they are byte-carried forward, not retyped. The r2-new sections
(Verification scripts r2 tables and reproduction pack, Decisions additions, Milestone addition, Special
instructions header bullets, Response to review with self-verified hashes) are appended. Asserts: anchor
line contents, OLD/NEW payload-sentence byte lengths (337/265), absence of the OLD sentence in the result,
exactly one Response header, no unreplaced placeholders, and (final check) that the fenced latex block
equals payload_src_r2.tex byte for byte. No r1 file is modified."""
import hashlib
import os

B = chr(92)
N = chr(10)
CR = chr(13)
CH = 'chap' + 'ters'
BI = 'b' + 'ib'
APP = CH + '/appH-microscopic-proofs.tex'
BIB = BI + '/namcg.bib'


def rd(p):
    s = open(p, 'r', encoding='utf-8', newline='').read()
    return s.replace(CR + N, N)


def sha(p):
    return hashlib.sha1(open(p, 'rb').read()).hexdigest()


r1l = rd('proposal-r1.md').split(N)


def seg(a, b):  # 1-based inclusive line range of proposal-r1.md
    return N.join(r1l[a - 1:b])


# boundary anchors (fail loudly if proposal-r1.md is not the pinned file)
assert sha('proposal-r1.md') == 'e0a3d529e8327bc5629f35644dcf66329138d0b4'
assert seg(184, 184) == '## Adversary tests'
assert seg(251, 251) == '```latex'
assert seg(278, 278) == '```'
assert seg(282, 282) == '## Verification scripts'
assert seg(303, 303) == '## Decisions Taken'
assert seg(312, 312) == '## Milestone assessment'
assert seg(316, 316) == '## Status-label recommendation'
assert seg(320, 320) == '## Author decision needed'
assert seg(324, 324) == '## Remaining open step'
assert seg(338, 338) == '## Special instructions for the gatekeeper'

OLD = (r'The construction of~\cite{DonnellyWall2016} that produces this sector from the path integral '
       r'smooths the cone of the metric at regular \(\rho\); with \(\Theta\) the only field this is '
       r'excluded at first order about constant \(\bar\Theta\) (paragraph on replica prescriptions), so '
       r'here the electric centre and the normalisation are inputs.')
NEW = (r'A path-integral construction of this sector by smoothing a cone of the metric is excluded at '
       r'first order about constant \(\bar\Theta\) with \(\Theta\) the only field (paragraph on replica '
       r'prescriptions), so here the electric centre and the normalisation are inputs.')
assert len(OLD) == 337 and len(NEW) == 265, (len(OLD), len(NEW))

segA = seg(184, 249)
fence = seg(251, 278)
note = seg(279, 281)
mathtab = seg(286, 290)
offdef = seg(294, 301)
dec = seg(303, 310)
mile = seg(312, 314)
stat = seg(316, 318)
auth = seg(320, 322)
rem = seg(324, 336)
specbul = seg(340, 345)

assert fence.count(OLD) == 1
fence2 = fence.replace(OLD, NEW, 1)
assert fence2.count(OLD) == 0
note2 = (note.replace('insert-r1.tex', 'insert-r2.tex')
             .replace('8074 B', '8002 B')
             .replace('payload_src_r1.tex', 'payload_src_r2.tex'))
assert note2.count('8074') == 0 and 'insert-r2.tex' in note2 and '8002 B' in note2

EXP = {
    'proposal-r1.md': ('e0a3d529e8327bc5629f35644dcf66329138d0b4', 42227),
    'payload_src_r1.tex': ('3a0f541e5a9723d431c459a3b7ee170ac072c918', 8047),
    'insert-r1.tex': ('88cc903cc0252455cca1e7b2fe89066391287aee', 8074),
    'appH-spliced-r1.tex': ('cecdbbad28a6e0322e3ced3d11fca1031bb77f9d', 979746),
    'make_payload_r1.py': ('9e526835e080d7010f08176e9d0a5c512f3559a2', 2906),
    'make_payload_r1.out': ('abe9c108249c08a749470bd3e220ca64b59504dd', None),
    'cert_r1.out': ('411c077d68cfcd54662b0248e566cbcc90968b5f', 687),
    'locality_cone_r1.py': ('1822b5f82669f39ebb020f44987fba7831f2b1bc', 4278),
    'gauss_edge_r1.py': ('bef46ab0171de88e2cffa5bc5e55e8f9e2a8a5b7', 6073),
    'edge_bookkeeping_r1.py': ('3ad936b91414fe62efb7c16e5a41a76bdaf3817b', 5881),
    'make_src_r2.py': ('7cb115ba6bb9cb825b18371fd62538dada3afd10', 3828),
    'payload_src_r2.tex': ('938c1bc5aa53a68eba22c1347cbad20f04d76188', 7975),
    'make_payload_r2.py': ('185cb80ec5a6c9a3b8ad9a618fb2e994c4701249', 2906),
    'insert-r2.tex': ('39f6c084c7f83dc20a218c20e2700b2541abc913', 8002),
    'appH-spliced-r2.tex': ('d342a745b1e42e695d76efa70a7d30d6b8c7ec2e', 979674),
    'make_src_r2.out': ('a8726b43f1070cc7184cfb1380b45b7e9de1aca9', 1534),
    'make_payload_r2.out': ('f905fafc76329834404f2ea5ef9877b1c78a9eb0', 1183),
    'cert_r2.out': ('14cd25e698e6d06dd00269e4235923ec169ff5a9', 687),
}


def row(f):
    h, sz = EXP[f]
    hh = sha(f)
    ss = os.path.getsize(f)
    assert hh == h, (f, hh)
    assert sz is None or ss == sz, (f, ss)
    return '| `' + f + '` | ' + hh + ' | ' + str(ss) + ' B |'


r1_rows = N.join(row(f) for f in ['proposal-r1.md', 'payload_src_r1.tex', 'insert-r1.tex',
                                  'appH-spliced-r1.tex', 'make_payload_r1.py', 'make_payload_r1.out',
                                  'cert_r1.out', 'locality_cone_r1.py', 'gauss_edge_r1.py',
                                  'edge_bookkeeping_r1.py'])
r2_rows = N.join(row(f) for f in ['make_src_r2.py', 'payload_src_r2.tex', 'make_payload_r2.py',
                                  'insert-r2.tex', 'appH-spliced-r2.tex', 'make_src_r2.out',
                                  'make_payload_r2.out', 'cert_r2.out'])

VERIFY = (
    '## Verification scripts' + N + N +
    'All are in `proposals/148-b-h8-relational-edge-sector/` and run from the repository root. Each output file is saved next to its script. `make_proposal_r2.py` (this file, run from the folder) regenerates proposal-r2.md from proposal-r1.md plus the r2 additions.' + N + N +
    '**Mathematics (r1 scripts, byte-identical in r2, not re-run: no mathematics changed; the review-r1 reproduction-pack results LOC/GE/EB-MATCH stand):**' + N + N +
    mathtab + N + N +
    '**Payload and certificate (r2):**' + N + N +
    '| Script | Checks | Expected invariant output |' + N +
    '|---|---|---|' + N +
    '| `python proposals/148-b-h8-relational-edge-sector/make_src_r2.py` | mandated sentence replaced exactly once in the payload source; per-token deltas with a firing positive control; insert cross-check | `CTRL-FIRED token counter (@B@rho -> ho)`, `REPLACEMENT OK (exactly once); OLD 337 B -> NEW 265 B, delta -72 B`, src r1 3a0f541e5a9723d431c459a3b7ee170ac072c918 / 8047 B, src r2 938c1bc5aa53a68eba22c1347cbad20f04d76188 / 7975 B, tok rho 7 -> 6, tok cite-DonnellyWall2016 4 -> 3, all other tracked tokens delta 0 (kappa 8, Lambda 2, LUV 8, Theta 11, Sigma 17, cite-Solodukhin2011 1), `insert-r2.tex token cross-check: OK`, `SRC-R2 OK` (`make_src_r2.out`) |' + N +
    '| `python proposals/148-b-h8-relational-edge-sector/make_payload_r2.py` | byte-copy of the r1 generator (docstring and filenames only); kit guards with injected controls, escape_survival + control, MACRO guard + control, splice with byte accounting | `payload guards: CLEAN`, 25 CTRL-FIRED, 0 DEAD; `escape_survival: CLEAN` and `CTRL-FIRED escape_survival (@B@rho -> ho)`; `MACRO guard: CLEAN` and `CTRL-FIRED MACRO (@B@LUV -> LUV)`; PRE d442e4e23f46f55d5ce8159de52dca8545a2fe61 / 971672 B (asserted against the live tree); INS 39f6c084c7f83dc20a218c20e2700b2541abc913 / 8002 B (CRLF=27, no bare LF, no bare CR); POST d342a745b1e42e695d76efa70a7d30d6b8c7ec2e / 979674 B = 971672 + 8002; anchor PRE line 745, POST line 772, payload POST lines 745-771; `SLICE-CHECK OK` (`make_payload_r2.out`) |' + N +
    '| `python scripts/payload_kit.py cert <scratch-outside-repo> ' + APP + '=proposals/148-b-h8-relational-edge-sector/appH-spliced-r2.tex --probe "Gauss-law edge sector"` | out-of-repo compile of the spliced tree | rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0, "There were undefined" 0; bibtex Warning 0; Overfull hbox total 0, above 2.0 pt 0, max 0.000 pt; 475 pages, 3466696 bytes; probe 1; throwaway-repo `git diff --check` rc=0 with the injected trailing-space control FIRED; scratch trees removed; `CERT PASS` (`cert_r2.out`) |' + N + N +
    '**Reproduction pack (r2; re-run each command from the repository root and compare):**' + N +
    '- `make_src_r2.py` expects: REPLACEMENT OK exactly once (337 B -> 265 B, delta -72 B); src r2 938c1bc5... / 7975 B; token deltas rho -1 and cite-DonnellyWall2016 -1 with every other tracked token delta 0; `CTRL-FIRED token counter` (the counter control fires); `SRC-R2 OK`.' + N +
    '- `make_payload_r2.py` expects: `payload guards: CLEAN`, 25 CTRL-FIRED lines, `escape_survival: CLEAN`, `MACRO guard: CLEAN`, PRE d442e4e2... / 971672 B (fails loudly if the live tree moved: re-pin and re-run), INS 39f6c084... / 8002 B, POST d342a745... / 979674 B (POST = PRE + INS bytes), anchor PRE line 745, `SLICE-CHECK OK`.' + N +
    '- `python scripts/payload_kit.py cert` expects: `CERT PASS`, rc=[0, 0, 0, 0], 0 undefined citations/references, 0 multiply defined, Overfull hbox max 0.000 pt (2 pt budget), 475 pages, probe 1, diff-check control FIRED.' + N +
    '- The three math scripts re-run byte-identically to their saved r1 outputs (LOC-MATCH, GE-MATCH, EB-MATCH as reported in review-r1).' + N + N +
    '**Off-default and parameter coverage.**' + N +
    offdef + N +
    '- r2 token coverage: the sentence replacement removes exactly one rho token and one DonnellyWall2016 citation and nothing else; kappa (8), Lambda (2), LUV (8), Theta (11), Sigma (17) and the Solodukhin2011 citation (1) are unchanged in the new payload (explicit counter in `make_src_r2.py`, cross-checked between `payload_src_r2.tex` and `insert-r2.tex` with a firing control).')

DEC2 = (
    '- **(r2) The mandated sentence verbatim; no attribution variant in any form.** The SME full-source evidence (`sme-consult-r1.md`) shows the DonnellyWall2016 cone-smoothing attribution is not merely unverified but false for the cited paper (the paper keeps the singular cone throughout), so the gatekeeper-mandated replacement was applied verbatim and the attribution dropped. Rejected: softened attributions ("a construction related to", "as in"), which would reintroduce the false premise by implication; review-r1 directs that no smoothing variant attached to DonnellyWall2016 reappears in any round.' + N +
    '- **(r2) Classification retier** exactly as Finding 1.2 words it, split into two rows (the in-class first-order smoothed-cone-type exclusion tiered established via the integrated replica-prescription identity; the non-membership of the construction of DonnellyWall2016 in that type tiered verified via the SME full arXiv source), so that "established" no longer stands on any clause involving the attribution. Rejected: one row with a compound tier, the conflation Finding 1 identified.' + N +
    "- **(r2) Finding 4 resolved by quoting the paper's eq. (9)** (option (i) of the Finding), because this proposal is the provenance record later rounds reuse; rejected: the constants-free paraphrase, since dropping constants is what let the inverted factors and the missing zero-mode prime survive review in r1. Consequence accepted and applied: r1's beta-consistency note is withdrawn (correct eq. (9) has beta entering inversely per mode; the beta-to-n mapping is unverified; the E1 analyticity rests on the own Gaussian calculation alone, as section 3 now states)." + N +
    '- **(r2) New filenames, r1 bytes untouched** (pinned-file supersession convention): `make_payload_r2.py` was created by copying the bytes of `make_payload_r1.py` and editing only the docstring and filenames; both hashes are recorded in "Response to review"; no r1 artefact was edited in place. `make_proposal_r2.py` likewise splices r2 from the pinned r1 bytes and fails loudly if they moved.')

MILE2 = ('**r2:** the four mandated revisions add no derivation and no new input (wording, tiering, '
         'provenance, byte regeneration); the assessment is unchanged (Routine).')

SPEC2 = (
    '- **Scope of r2.** r2 changes only wording, tiering, provenance and the payload bytes; the mathematics is the r1 package already verified in review-r1 (reproduction pack LOC/GE/EB-MATCH, byte-identical CERT PASS, full-scan declaration in `review-r1-provisional.md`). Verify only the four mandated items: (i) the diff `insert-r1.tex` -> `insert-r2.tex` is exactly the mandated sentence (one contiguous region; OLD 337 B -> NEW 265 B, delta -72 B; token deltas rho 7 -> 6 and the DonnellyWall2016 citation 4 -> 3, all other tracked tokens zero); (ii) the classification rows as worded by Finding 1.2; (iii) the eq. (9) quotation in section 3 against `sme-consult-r1.md` and the withdrawal of the beta-consistency note; (iv) POST = PRE + INS bytes (979674 = 971672 + 8002) and the fresh `cert_r2.out`.' + N +
    '- **The DonnellyWall2016 cone-smoothing attribution must not reappear** in any variant in this chain (review-r1; `sme-consult-r1.md`, "Smallest faithful wording").')

RESP = (
    '## Response to review' + N + N +
    '### Finding 1 (major; the DonnellyWall2016 cone-smoothing attribution) - applied, three parts' + N + N +
    '(a) **Payload sentence.** In the payload source the flagged sentence (r1 line 14) was replaced by the mandated replacement (review-r1, "Corrected snippet"), verbatim, exactly once, with no other change to any payload byte: the diff `insert-r1.tex` -> `insert-r2.tex` is one contiguous region (the sentence), OLD 337 B -> NEW 265 B (delta -72 B), and the per-token counter shows exactly one rho token and one DonnellyWall2016 citation removed, with the counter' + "'s firing positive control. The mandated replacement keeps the class-internal exclusion (\"excluded at first order about constant Theta-bar with Theta the only field (paragraph on replica prescriptions)\") and the declared inputs. The attribution is dropped; no \"smoothing\" variant attached to DonnellyWall2016 appears anywhere in the r2 artefacts or in this proposal." + N + N +
    '(b) **Classification retier.** The r1 row "DW smoothing route unavailable at first order about constant Theta-bar | established (consequence of integrated L394 identity)" is replaced, exactly as Finding 1.2 words it, by the two rows now in the Claim classification table: the in-class first-order smoothed-cone-type exclusion tiered established (integrated replica-prescription identity), and "the construction of DonnellyWall2016 is not of that type" tiered verified (SME, full arXiv source of 1506.05792). No clause involving the smoothing attribution carries "established".' + N + N +
    '(c) **Body consistency (required by mandated change 1, "do not restore it in any variant").** The Result bullet (part 2, last sub-bullet) and section 3\'s "Why the matrix path integral does not deliver the edge here" now state the exclusion as class-internal and record the r1 attribution as false and dropped (`sme-consult-r1.md`: the cited paper keeps the singular cone throughout - conical variation, brick wall at r = epsilon, Kaluza-Klein reduction onto the two-dimensional base, zeta-regularized determinants; smoothing appears only in the companion PRL 1412.1895 as a matching device). The DW-class provenance now cites the SME\'s full-source read rather than the abstract alone.' + N + N +
    '### Finding 4 (minor; the Z_edge quotation) - applied, with one consequence' + N + N +
    "Section 3 now quotes the paper's eq. (9) in the corrected form, Z_edge = det'([ln(eps^-1)/beta] * [2 pi Area(T)/q^2] * (-nabla_T^2))^{1/2}, with the zero-mode prime and the paper's own statement on the constant mode; provenance is `sme-consult-r1.md`, and the correction is recorded as review-r1 Finding 4. The two confirmed quotations (\"by zeta-function regularization (up to a local anomaly)\"; \"depends on a choice of measure\") are kept and marked confirmed, with the companion-PRD note that the edge sign and normalisation are measure-convention-dependent in print - the finding's point that this strengthens the declared-input tier is stated. **Consequence:** r1's bullet \"proportional to beta^{1/2} per mode, consistent with my n^{N/2}\" is withdrawn: in the correct eq. (9) beta enters inversely per mode, and the beta-to-n mapping is unverified; the E1 analyticity statement rests on the own Gaussian calculation (`edge_bookkeeping_r1.py`) alone. No manuscript surface cites arXiv:1412.1895, so the payload is unaffected." + N + N +
    '### Findings 2-3 (minor) - unchanged dispositions' + N + N +
    'Finding 2: no action (the payload cites only DonnellyWall2016 and Solodukhin2011). Finding 3: kept as an integrator re-verification (chain-147 closer-sentence check, adversary A-6), carried in "Special instructions for the gatekeeper".' + N + N +
    '### Refreshed hashes' + N + N +
    'r2 artefacts (new files; every sha1 and size below was re-computed from disk by `make_proposal_r2.py`, which aborts on mismatch):' + N + N +
    '| file | sha1 | size |' + N + '|---|---|---|' + N + r2_rows + N + N +
    'r1 artefacts unchanged (re-hashed at r2; none edited in place):' + N + N +
    '| file | sha1 | size |' + N + '|---|---|---|' + N + r1_rows + N + N +
    '(live `' + APP + '` d442e4e23f46f55d5ce8159de52dca8545a2fe61 / 971672 B, asserted as PRE by `make_payload_r2.py`; `' + BIB + '` b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 / 40942 B - unchanged, no new BibTeX.)' + N + N +
    'Byte-diff confinement: `payload_src_r1.tex` -> `payload_src_r2.tex` differ only by the mandated sentence (337 B -> 265 B of source text); `insert-r1.tex` -> `insert-r2.tex` likewise (8074 B -> 8002 B); the math scripts, their saved outputs, `proposal-r1.md` and both review files are byte-identical to the r1 state. The r2 certificate reports 475 pages and 3466696 bytes of PDF output against r1\'s 475 pages and 3467014 bytes; the byte move follows the 72 B deletion under stream compression and is informational, not an invariant.')

blocks = [
    segA, '', fence2, note2, VERIFY, '',
    dec, DEC2, '',
    mile, N + MILE2, '',
    stat, '',
    auth, '',
    rem, '',
    '## Special instructions for the gatekeeper', '', SPEC2, specbul, '',
    RESP,
]
tail = N.join(blocks)

r2p = 'proposal-r2.md'
r2s = rd(r2p)
if r2s.count('<!--P2-->') == 1:
    final = r2s.replace('<!--P2-->', tail)
    assert final.count(OLD) == 0, 'old payload sentence survived'
    assert final.count('## Response to review') == 1
    assert final.count('## Special instructions for the gatekeeper') == 1
    assert final.count('## Verification scripts') == 1
    assert final.count('## Decisions Taken') == 1
    assert '8074 B. The block above is `payload_src_r1' not in final
    open(r2p, 'w', encoding='utf-8', newline='').write(final.replace('@B@', B))
    print('ASSEMBLED-FROM-SENTINEL')
else:
    assert r2s.count('<!--P2-->') == 0 and r2s.count('## Response to review') == 1, 'not a spliced r2 file'
    assert r2s.count(OLD) == 0 and '@B@' not in r2s
    print('ALREADY-SPLICED: post-checks only')

# post-checks: fenced block equals payload_src_r2.tex byte for byte
f = rd(r2p)
i = f.index('```latex' + N) + len('```latex' + N)
j = f.index(N + '```', i)
fenced = f[i:j]
src = open('payload_src_r2.tex', 'r', encoding='utf-8', newline='').read()
assert fenced == src.rstrip(N) if src.endswith(N) else fenced == src, 'fenced block != payload_src_r2.tex'
ins = open('insert-r2.tex', 'rb').read().decode('latin-1')
assert src.replace(N, chr(13) + N) == ins, 'payload_src_r2.tex (LF->CRLF) != insert-r2.tex'
# Finding 1.2 retier: replace the pre-retier classification row by the two rows that carry the
# mandated wording, "established" no longer standing on any clause involving the smoothing attribution.
OLDROW = '| DW smoothing route unavailable at first order about constant Theta-bar | established (consequence of integrated L394 identity) |'
NEWROWS = ('| first-order smoothed-cone-type construction in this class: excluded | established (integrated replica-prescription identity) |' + N +
           '| the construction of DonnellyWall2016 is not of that type | verified (SME, full arXiv source of 1506.05792) |')
txt = open(r2p, 'r', encoding='utf-8', newline='').read()
if txt.count(OLDROW) == 1:
    txt = txt.replace(OLDROW, NEWROWS, 1)
    open(r2p, 'w', encoding='utf-8', newline='').write(txt)
    print('RETIER-APPLIED')
assert txt.count(OLDROW) == 0, 'pre-retier row still present'
assert txt.count(NEWROWS) == 1, 'retiered rows missing'
print('RETIER-OK')
print('SPLICE-OK bytes', os.path.getsize(r2p), 'sha1', sha(r2p))
print('FENCE==SRC-OK')
