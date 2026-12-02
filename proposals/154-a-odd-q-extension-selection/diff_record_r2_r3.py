# -*- coding: ascii -*-
# diff_record_r2_r3.py  (item 154, round 3)
#
# PROVES: proposal-r3.md differs from proposal-r2.md by EXACTLY the authorized
# record changes of review-r2 finding 1:
#   (H)   the title line (round 2 -> round 3 header),
#   (S1)-(S5) the five authorized record spans:
#         S1 Result item 2 (r2 L24-31), S2 closure-table finding-2 row (r2 L86),
#         S3 Sec. 2 "Class description" (r2 L159-169), S4 claim-classification
#         bullet (r2 L249-253; the review cited the #-bearing L249-251),
#         S5 Decisions item 9 (r2 L434-438; the review cited L434-436),
#   (T)   one appended round-3 tail (finding-1 closure, authoritative avenue
#         list, pins). Everything else is byte-identical (prefix identity).
#
# The replacement characterization strings are NOT retyped here: the gatekeeper's
# replacement sentence, the witness sentence and the review-r1 macron spelling are
# extracted at run time from review-r2.md itself (pinned by sha1) and must occur
# in the new spans. proposal-r2.md is pinned by sha1 and never written. Payload
# files and the live manuscript are read, hashed and left untouched; the splice
# identity POST = PRE[:53122] + INS + PRE[53122:] is re-proved from disk.
#
# Content guards (round-3 corrections of the r2 record defect):
#   G1  every "\mathcal R={WU_0..." class definition in r3 (6: four body spans
#       that carry one, plus the two quotations in the appended tail) carries the
#       macron spelling on the same line; none carries the withdrawn "W^{\#}" form;
#   G2  "W^{\#}" occurs in r3 exactly 3 times, all on the single line containing
#       "reality plus commuting with the flip" (the one authorized mention);
#   G3  the macron spelling occurs 0 times in proposal-r2.md (so it enters the
#       record only through the authorized replacement) and is counted in r3;
#   G4  the gatekeeper's witness sentence appears exactly twice in r3 (S3 and the
#       closure quotation);
#   G5  the r2 equivalence sentence with the withdrawn symbol is absent from r3.
#   G6  (round 4, review-r3 finding 1d) no 'WWW' immediately precedes the macron
#       anywhere in r3 (run-length guard, injected control M4); the round-2 APPEND
#       templates emitted the placeholder with one extra 'W' in front (review-r3
#       finding 1), and G1/G3, being substring checks on 'WW<macron>=', cannot see
#       the W-run length (blindness proven in review-r3). Silent on clean text.
#
# MODES:
#   python -I diff_record_r2_r3.py           verify (never writes); exit 0 on ALL PASS
#   python -I diff_record_r2_r3.py --gen     write proposal-r3.md (byte-deterministic), then verify
#   python -I diff_record_r2_r3.py --ranges  print the r2/r3 char spans of header + five spans
#
# CONTROLS (injected mutations of the candidate; each MUST be rejected):
#   M1 extra reword outside every authorized span
#   M2 authorized replacement missing (S5 reverted to the old text)
#   M3 replacement tampered: the withdrawn condition re-imported as the class
#      characterization in S1
#   M4 extra 'W' injected immediately before a macron occurrence; guard_runlen,
#      called DIRECTLY (isolating G6 from the PREFIX/TAIL checks), must reject it;
#      on the clean reconstruction the guard is silent (clean control passes)
#   clean control: the generated r3 itself must pass.

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

MACRON = chr(0x304)


def sha1(path):
    with open(path, 'rb') as f:
        b = f.read()
    return hashlib.sha1(b).hexdigest(), len(b)


def rd(path):
    with open(path, 'rb') as f:
        return f.read()


PINS = [
    # (path, sha1, size)
    (os.path.join(HERE, 'proposal-r2.md'),
     '686f4b5213798d6e8fd67e424f45318ef0fd9e1e', 50570),
    (os.path.join(HERE, 'review-r2.md'),
     'f9dbf03203ab20af50edda1b7bb56c4bac3f8807', 13490),
    (os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'),
     '37d26e1cc9ed9d98843416183675c86d4b362874', 995450),
    (os.path.join(HERE, 'payload_src_r2.tex'),
     '70d44d20dcef01bc793d561b8bfffe0736243384', 5075),
    (os.path.join(HERE, 'insert-r2.tex'),
     '897f9345251ce4335d21a71d0df55fa60aed32ab', 5091),
    (os.path.join(HERE, 'appH-spliced-r2.tex'),
     'e24431f60c4c7d703be16c04d2d94c33fe1b0afa', 1000541),
]

R3_PATH = os.path.join(HERE, 'proposal-r3.md')

HEADER_OLD = ('# Proposal 154-a-odd-q-extension-selection, round 2')
HEADER_NEW = ('# Proposal 154-a-odd-q-extension-selection, round 3 - record-only correction of '
              'review-r2 finding 1; integrated payload bytes unchanged from round 2')

# (name, first_line, last_line, replacement_with_placeholders)
SPANS = [
    ('S1 Result item 2 (old L24-31)', 24, 31,
     r"""2. **Corrected class record (finding 2, round-3 corrected).** The reality-compatible class is
   \(\mathcal R=\{WU_0: W\ \text{unitary},\ @@BAR@@=\mathrm{id}\}\), the bar the entrywise conjugate in the flip
   basis \((CG)(\sigma)=\overline{G(-\sigma)}\) - equivalently \(C_-U\) is an antilinear involution of \(K_+\)
   (review-r1 finding 2, as re-derived by the gatekeeper in review-r2); the \(\varphi\)-covariant
   class
   \(\Phi\) is the direct integral of arbitrary sheet-local unitaries. Neither class contains the other (a
   sheet-local non-real unitary is \(\varphi\)-covariant but not reality-compatible; a \(\sigma\)-mixing \(W\)
   with \(@@BAR@@=\mathrm{id}\) is reality-compatible but not sheet-local), both strictly contain the phase circle
   \(\{e^{\mathrm i\theta}U_0\}\), their intersection strictly contains it, and each class is non-singleton with no
"""),
    ('S2 closure-table finding-2 row (old L86)', 86, 86,
     r"""| 2 major: false class-coincidence row | record replaced by the class descriptions \(\mathcal R=\{WU_0: @@BAR@@=\mathrm{id}\}\cong\) antilinear involutions of \(K_+\) and \(\Phi\) = direct integral of sheet-local unitaries; neither contains the other; both strictly contain the phase circle; non-selection per class (the class form is corrected at round 3 per review-r2 finding 1: entrywise-conjugate bar form, not the withdrawn condition) | Result 2; Sec.2, Sec.3, Sec.4; Claim classification |
"""),
    ('S3 Sec. 2 Class description (old L159-169)', 159, 169,
     r"""*Class description (finding 2, replacing r1's orbit/coincidence record; characterization corrected at round 3 per
review-r2 finding 1).* Writing \(U=WU_0\) with \(W\) a linear unitary of the \(+\) defect space and \(C\) the chart
conjugation \((CG)(\sigma)=\overline{G(-\sigma)}\), the condition \(UC_-U=C_+\) is equivalent to \(@@BAR@@=\mathrm{id}\),
the bar the entrywise conjugate in the flip basis - equivalently \(C_-U\) is an antilinear involution of \(K_+\).
The reality-compatible class is \(\mathcal R=\{WU_0: W\ \text{unitary},\ @@BAR@@=\mathrm{id}\}\). The phase circle
lies in \(\mathcal R\) for every real \(\theta(y,\sigma)\) (the phase multiplier cancels across the flip - no
parity condition), and the containment is strict: @@WIT@@. This supersedes r1's statement that the admissible set
is the single orbit \(\{e^{\mathrm i\theta}U_0\}\): that orbit is a proper subfamily of \(\mathcal R\).
"""),
    ('S4 claim-classification bullet (old L249-253)', 249, 253,
     r"""- class descriptions \(\mathcal R=\{WU_0: @@BAR@@=\mathrm{id}\}\cong\) antilinear involutions of \(K_+\)
  (equivalently: \(UC_-U=C_+\) iff \(W\) equals its entrywise conjugate in the flip basis, iff \(C_-U\) is an
  antilinear involution of \(K_+\)) and
  \(\Phi\) = direct integral of sheet-local unitaries; neither contains the other; both strictly contain the
  phase circle; intersection strictly contains it: **established** by direct computation of the two commutation
  conditions (the gatekeeper re-derived the equivalence in review-r2 Checks; r1's coincidence row and the r2
  record's conjugation-by-\(C\) variant are **withdrawn** as record errors)
"""),
    ('S5 Decisions item 9 (old L434-438)', 434, 438,
     r"""9. **Class record (finding 2, round-3 corrected)** follows the review's corrected descriptions verbatim in
   substance (\(\mathcal R\) via \(@@BAR@@=\mathrm{id}\), the entrywise conjugate in the flip basis, antilinear
   involutions via \(C_-U\); \(\Phi\) as direct integral of sheet-local unitaries; neither contains the other;
   both strictly contain the phase circle), with the non-containment examples attributed to finding 2 rather than
   re-proved from scratch; every r1 sentence asserting coincidence, shared coset or "same family" was rewritten,
   not merely annotated. The earlier wording of this item attributed to the review a different symbol; review-r2
   finding 1 corrected the attribution - the review says the entrywise-conjugate (bar) form, and the corrected
   characterization is used throughout this round (see the round-3 closure section below).
"""),
]

# Anchor fingerprints (line context) the old spans must carry.
ANCHORS = [
    ('2. **Corrected class record (finding 2).** The reality-compatible class is',
     '   \\(\\{e^{\\mathrm i\\theta}U_0\\}\\), their intersection strictly contains it, and each class is non-singleton with no'),
    ('| 2 major: false class-coincidence row |', '| 2 major: false class-coincidence row |'),
    ("*Class description (finding 2, replacing r1's orbit/coincidence record).*",
     '\\(\\{e^{\\mathrm i\\theta}U_0\\}\\): that orbit is a proper subfamily of \\(\\mathcal R\\).'),
    ('- class descriptions \\(\\mathcal R=\\{WU_0', '  error)'),
    ("9. **Class record (finding 2)** follows the review's descriptions verbatim in substance",
     '   "same family" was rewritten, not merely annotated.'),
]

APPEND = r"""
## Review-r2 finding-1 closure (round 3)

Round 3 is a **record-only** correction of review-r2 finding 1 (Major; the sole outstanding finding; review-r2:
ACCEPT WITH REQUIRED REVISIONS, OPEN 0/1, disposition "revise - single record-only edit (finding 1); then
integrate as-is at ordinal 79 without re-running the certificate"). Payload bytes and all three splice pins are
unchanged; the bytes integrated at ordinal 79 are the round-2 bytes. This file supersedes `proposal-r2.md` for
the record; `proposal-r2.md` is retained unmodified (sha1 `686f4b5213798d6e8fd67e424f45318ef0fd9e1e`).

**The defect (gatekeeper finding 1).** The r2 record asserted, at five locations, that the condition
\(UC_-U=C_+\) is equivalent to the \(CWC\)-conjugated involution condition, with reality characterized by
\(\theta\) even in \(\sigma\). That equivalence is false: every phase multiplier is reality-compatible for
**any** parity, and the asserted condition is strictly stronger than reality.

**The correction (the gatekeeper's required replacement, quoted verbatim from review-r2.md, sha1 pinned).** The
class-description sentence at all five record locations - Result item 2 (old L24-31), the finding-2 closure-table
row (old L86), Sec. 2 "Class description" (old L159-169), the claim-classification bullet (old L249-253; the
review cited the old L249-251, the lines carrying the wrong symbol), and Decisions item 9 (old L434-438; the
review cited old L434-436) - now carries the gatekeeper's replacement:

> @@NEWQ@@

[gatekeeper instruction "use the review-r1 spelling WW-macron `=\mathrm{id}` verbatim" - applied: the
`WW^{*}{}^{\!\overline{\;\;}}` intermediate rendering inside the quotation is the review's own artifact and is
NOT re-used in the record body; the five spans use the review-r1 macron spelling.]

and the strictness-witness sentence (old L164-168) is replaced by:

> @@WIT@@

The misattributed Decisions-9 wording ("follows the review's descriptions verbatim in substance ... via" the
wrong symbol) is corrected at S5: the review says the entrywise-conjugate (bar) form.

**Witness facts (gatekeeper re-derivation, review-r2 finding 1 and Checks mandate 3 - cited, not new original work).** The r2 record had asserted the strictly stronger condition \(WW^{\#}=\mathrm{id}\) with \(W^{\#}:=CWC\) - reality plus commuting with the flip, which is what the earlier even-\(\theta\) belief really was - and the gatekeeper's re-derivation gives the counterexample \(W=M_{e^{\mathrm i\theta}}\) with non-even \(\theta\): defining-condition residual \(0\) to \(10^{-17}\) while \(\|WW^{\#}-\mathrm{id}\|=2.73\ne0\). Under the corrected bar form every phase multiplier (any parity) is reality-compatible, so the even/odd-parity alternative the r2 record had offered is empty. The non-containment examples survive unchanged under the corrected form (review-r2 Checks: \(\Phi\ni\) real sheet-local \(90^\circ\)-rotation with defining residual \(2.0\); \(\mathcal R\ni\) the \(\sigma\)-flip \(W\) with \(@@BAR@@=\mathrm{id}\), not \(\varphi\)-local; both classes strictly contain the phase circle and the intersection strictly contains it - any non-constant phase multiplier).

**Corrected claim (classification unchanged in kind).** The reality-compatible class is
\(\mathcal R=\{WU_0: W\ \text{unitary},\ @@BAR@@=\mathrm{id}\}\), equivalently \(\{AC_+: A\) an antilinear
involution of \(K_+\}\) (review-r1 finding 2); the defining residual equals \(\|@@BAR@@-\mathrm{id}\|\) on four
random unitaries and vanishes for all tested phase multipliers, constant, odd and even in \(\sigma\) (gatekeeper
re-derivation, review-r2 Checks). The r2 record's conjugation-by-\(C\) variant is **withdrawn** (false as a
characterization), not softened.

**Open avenues (carried forward; the re-ranked list of review-r2 is authoritative and supersedes the r2 body's
section-4 ordering; (2) is enlarged by the corrected characterization).** (1) a matrix-side measure or inner
product supplying a weight on the fibre-data space - the operator-level analysis is blind to it by construction
(item-153's "additional input"); most promising; (2) selection criteria inside the full reality class
\(\{WU_0: @@BAR@@=\mathrm{id}\}\) (regularity of \(W\) in \(\sigma\), \(B\)-flow behaviour, locality), strictly
larger than the tested circle - and larger than the r2 paragraph described - not exhausted; (3) relaxations of
\(\tau\)-covariance (\(\tau^{+}\)-semigroup covariance; explicit \(\tau\)-symmetry breaking by the state) - the
no-go needs the full group; (4) mixed dressings (frontier rank-14 edge), record-only.

**Review-r2 note 2** (codim-2 locus wording): no action (the phrase is byte-locked in the authorized r1 snippet
and the open-set sentence insulates the conclusion).

### Round-3 pins (the script re-verifies each from disk on every run)

- live `chapters/appH-microscopic-proofs.tex`: sha1 `37d26e1cc9ed9d98843416183675c86d4b362874`, 995450 B (PRE pin; tree unmoved; this round moves no manuscript byte)
- `insert-r2.tex`: sha1 `897f9345251ce4335d21a71d0df55fa60aed32ab`, 5091 B (INS; byte-unchanged from round 2)
- `appH-spliced-r2.tex`: sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa`, 1000541 B (POST; POST = PRE[:53122] + INS + PRE[53122:] re-proved from disk)
- `payload_src_r2.tex`: sha1 `70d44d20dcef01bc793d561b8bfffe0736243384`, 5075 B (LF source; byte-unchanged)
- `proposal-r2.md`: sha1 `686f4b5213798d6e8fd67e424f45318ef0fd9e1e`, 50570 B (retained unmodified)
- `review-r2.md`: sha1 `f9dbf03203ab20af50edda1b7bb56c4bac3f8807`, 13490 B (source of the authorized replacement strings, extracted at run time)
- all payload scripts, generators, check scripts and `.out` files of rounds 1-2 are untouched this round; no generator was re-run and no compile certificate was re-run (gatekeeper waiver: "payload bytes and all three pins unchanged by the record fix")

**Spans of the record delta** (`proposal-r2.md` is pure ASCII, so the ranges quoted there are byte ranges; in
`proposal-r3.md` the multi-byte characters (macron U+0304, em dash U+2014) occupy two or three bytes each in UTF-8, so the r3 numbers below are character
offsets, not byte offsets; all ranges half-open; the script recomputes them from the pinned inputs):
@@RANGES@@

### Round-3 verification

- `diff_record_r2_r3.py` generates this file byte-deterministically from the pinned `proposal-r2.md` + the strings
  extracted from the pinned `review-r2.md` and checks the delta; re-run `python -I diff_record_r2_r3.py`:
  expected `FIRED = 3 / 3`, `ALL PASS`, `EXIT = 0`. Controls: M1 (extra reword outside the authorized spans),
  M2 (authorized replacement missing), M3 (replacement tampered - the withdrawn condition re-imported as the
  class characterization) each rejected; the clean control passes. Content guards: every
  \(\mathcal R=\{WU_0\) definition carries the macron spelling on its line (G1); the withdrawn condition appears
  nowhere as a characterization and exactly once total, in the single authorized mention of this section (G2);
  the macron spelling is absent from `proposal-r2.md` (G3); the gatekeeper witness sentence appears exactly
  twice (S3 and the quotation above) (G4).

### Round-3 gatekeeper notes (record-only; the round-2 Special-instructions section above stands unchanged)

- Scope: this round changed only the five record spans, the title line and this tail. No payload byte, script,
  pin, anchor, bib entry or label moved; no certificate re-run (waived for this change class). Please verify:
  the `proposal-r2.md` and payload-file hashes, the splice identity, the prefix identity (everything outside the
  declared spans byte-identical), and the G1-G5 guards. The corrected characterization \(UC_-U=C_+\) iff
  \(@@BAR@@=\mathrm{id}\) is the gatekeeper's own re-derivation quoted at review-r2 Checks mandate 3 and
  review-r1 finding 2 (defining residual equal to \(\|@@BAR@@-\mathrm{id}\|\); zero for every phase multiplier) -
  re-derive independently if you dispute it; this round adds no new mathematics of its own.
- The withdrawn \(CWC\) symbol must NOT propagate to `frontier.yaml` or any other file (gatekeeper instruction,
  review-r2 finding 1). The pathfinder should take the corrected characterization from this closure section.
- Nothing is selected, excluded or closed; Problem A's ledger label stands verbatim; no milestone trigger fires
  (routine); spacetime remains emergent.
"""


def subst(s, bar, wit, newq):
    for tok, val in (('@@BAR@@', bar), ('@@WIT@@', wit), ('@@NEWQ@@', newq)):
        s = s.replace(tok, val)
    if '@@' in s:
        raise SystemExit('SUBST-FAIL placeholder left: %r' % s[:80])
    return s


def build_recon(r2text, bar, wit, newq):
    lines = r2text.split('\n')
    if lines[0] != HEADER_OLD:
        raise SystemExit('ANCHOR-FAIL header line moved')
    lines[0] = HEADER_NEW
    spans_d = {}  # name -> (name, a, b, old_lines, new_block_lines)
    nhash_old = 0
    # bottom-up so earlier span replacements (which may change line counts) leave
    # the pinned r2 line numbers of the still-unprocessed spans valid
    for (name, a, b, newraw), (fpre, lpre) in reversed(list(zip(SPANS, ANCHORS))):
        old = lines[a - 1:b]
        if not (old[0].startswith(fpre) and old[-1].startswith(lpre)):
            raise SystemExit('ANCHOR-FAIL %s' % name)
        nhash_old += '\n'.join(old).count('W^{\\#}')
        newblock = subst(newraw, bar, wit, newq).split('\n')
        if newblock and newblock[-1] == '':
            newblock = newblock[:-1]
        spans_d[name] = (name, a, b, old, newblock)
        lines[a - 1:b] = newblock
    spans = [spans_d[s[0]] for s in SPANS]  # restore ascending (SPANS) order
    if nhash_old != 13:
        raise SystemExit('SPAN-STATE-FAIL: the five old spans carry %d W-hash tokens, expected 13 '
                         '(the withdrawn symbol must be confined to the authorized spans)' % nhash_old)
    return '\n'.join(lines), spans


def line_off(text, i1):
    return len('\n'.join(text.split('\n')[:i1 - 1]))


def compute_spans(r2text, recon_body, spans):
    """character offsets of header + five spans, half-open; chars == bytes in proposal-r2.md
    (pure ASCII); in r3 chars differ from bytes after the first macron (UTF-8)."""
    out = []
    d = (len(HEADER_NEW) + 1) - (len(HEADER_OLD) + 1)
    out.append(('HEADER', line_off(r2text, 1), line_off(r2text, 1) + len(HEADER_OLD) + 1,
                line_off(recon_body, 1), line_off(recon_body, 1) + len(HEADER_NEW) + 1))
    for (name, a, b, old, newblock) in spans:
        s2 = line_off(r2text, a)
        e2 = line_off(r2text, b) + len('\n'.join(old)) + 1  # include trailing newline
        s3 = s2 + d
        e3 = s3 + len('\n'.join(newblock)) + 1
        out.append((name, s2, e2, s3, e3))
        d += (e3 - s3) - (e2 - s2)
    return out


def range_lines(spans_b):
    lines = []
    for (name, s2, e2, s3, e3) in spans_b:
        lines.append('- %s: proposal-r2.md [%d,%d) = %d chars (bytes: file is ASCII) -> proposal-r3.md '
                     '[%d,%d) = %d chars; delta %+d'
                     % (name, s2, e2, e2 - s2, s3, e3, e3 - s3, (e3 - s3) - (e2 - s2)))
    return '\n'.join(lines)


HASH_R = re.compile(r'W\^\{\\#\}')
DEF_RE = re.compile(r'\\mathcal R=\\{WU_0:')

RUNLEN_RE = re.compile('W' + 'WW' + MACRON)  # G6 pattern: 'WWW' + macron (run length 3)


def guard_runlen(text):
    # G6 (round 4, review-r3 finding 1d): no 'WWW' may immediately precede the
    # macron token. The APPEND templates emitted the placeholder with one extra
    # 'W' in front, which expands to exactly this forbidden run, and the G1/G3
    # substring guards cannot see the run length. verify() calls this on every
    # candidate; control M4 calls it directly to prove the guard fires.
    m = RUNLEN_RE.search(text)
    if m:
        raise AssertionError('G6-FAIL: extra W before macron (run length 3 before U+0304): %r'
                             % text[max(0, m.start() - 12):m.start() + 16])


EXPECTED_TAIL = None  # assigned in main() before any verify() call


def verify(cand, recon_body, bar, wit):
    if not cand.startswith(recon_body):
        i = len(os.path.commonprefix([cand, recon_body]))
        raise AssertionError('PREFIX-FAIL: candidate diverges from the reconstruction at char %d '
                             '(mutation outside declared change spans or wrong span text); ctx %r'
                             % (i, cand[max(0, i - 30):i + 30]))
    tail = cand[len(recon_body):]
    if tail != EXPECTED_TAIL:
        raise AssertionError('TAIL-FAIL: appended round-3 tail differs from the authorized tail')
    defs_ = [ln for ln in cand.split('\n') if DEF_RE.search(ln)]
    if len(defs_) != 6:
        raise AssertionError('G1-FAIL: expected 6 class definitions, found %d' % len(defs_))
    for ln in defs_:
        if bar + '=' not in ln or 'W^{\\#}' in ln:
            raise AssertionError('G1-FAIL: definition line without macron / with withdrawn form: %r' % ln[:90])
    hits = HASH_R.findall(cand)
    marker = 'reality plus commuting with the flip'
    mlines = [ln for ln in cand.split('\n') if marker in ln]
    if len(hits) != 3 or len(mlines) != 1 or len(HASH_R.findall(mlines[0])) != 3:
        raise AssertionError('G2-FAIL: W-hash count %d not all on the single authorized mention line' % len(hits))
    if cand.count(bar) < 8:
        raise AssertionError('G3-FAIL: macron count %d too low' % cand.count(bar))
    if cand.count(wit) != 2:
        raise AssertionError('G4-FAIL: witness-sentence count %d (expected 2)' % cand.count(wit))
    if r'WW^{\#}=\mathrm{id}\); the reality-compatible class' in cand:
        raise AssertionError('G5-FAIL: r2 equivalence sentence survived')
    guard_runlen(cand)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    for p, h, n in PINS:
        h2, n2 = sha1(p)
        if (h2, n2) != (h, n):
            raise SystemExit('PIN-FAIL %s sha1 %s/%d expected %s/%d'
                             % (os.path.basename(p), h2, n2, h, n))
        print('PIN-OK %-34s %s %d B' % (os.path.basename(p), h2, n2))
    r2b = rd(os.path.join(HERE, 'proposal-r2.md'))
    if not all(c < 128 for c in r2b):
        raise SystemExit('R2-STATE-FAIL: proposal-r2.md not ASCII')
    r2 = r2b.decode('ascii')
    bar = 'WW' + MACRON
    if r2.count('W^{\\#}') != 13 or bar in r2:
        raise SystemExit('R2-STATE-FAIL: W-hash count %d or macron present' % r2.count('W^{\\#}'))
    print('R2-UNCHANGED-OK 13 W-hash tokens, 0 macron, 50570 B (pin-checked)')
    rb = rd(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'))
    ins = rd(os.path.join(HERE, 'insert-r2.tex'))
    post = rd(os.path.join(HERE, 'appH-spliced-r2.tex'))
    if post != rb[:53122] + ins + rb[53122:]:
        raise SystemExit('SPLICE-IDENTITY-FAIL')
    print('LIVE-APP-PIN-OK 37d26e1cc9ed9d98843416183675c86d4b362874 995450 B; '
          'SPLICE-IDENTITY-OK (POST = PRE[:53122] + INS + PRE[53122:])')
    rv = rd(os.path.join(HERE, 'review-r2.md')).decode('utf-8')
    m = re.search(r'replace "(.*)" by "(.*)" \[use the review-r1 spelling', rv)
    if not m:
        raise SystemExit('EXTRACT-FAIL review-r2 replacement sentence')
    oldq, newq = m.group(1), m.group(2)
    m2 = re.search(r'witness sentence by "(.*)"\. The same substitution', rv)
    if not m2:
        raise SystemExit('EXTRACT-FAIL review-r2 witness sentence')
    wit = m2.group(1)
    if newq.count(bar) != 2 or bar in wit or r'W^{\#}' in wit or oldq.count(r'W^{\#}') != 2:
        raise SystemExit('EXTRACT-FAIL macron/quote counts in review strings')
    print('EXTRACT-OK NEWQ %d B (macron x2), WIT %d B, OLDQ %d B (W-hash x2)'
          % (len(newq), len(wit), len(oldq)))
    recon_body, spans = build_recon(r2, bar, wit, newq)
    spans_b = compute_spans(r2, recon_body, spans)
    global EXPECTED_TAIL
    EXPECTED_TAIL = subst(APPEND.replace('@@RANGES@@', range_lines(spans_b)), bar, wit, newq)
    full = recon_body + EXPECTED_TAIL
    if mode == '--ranges':
        print(range_lines(spans_b))
        print('RANGES PRINTED (no write)')
        return
    if mode == '--gen':
        with open(R3_PATH, 'wb') as f:
            f.write(full.encode('utf-8'))
        print('GEN wrote proposal-r3.md %d B sha1 %s'
              % (len(full.encode('utf-8')), hashlib.sha1(full.encode('utf-8')).hexdigest()))
    with open(R3_PATH, 'rb') as f:
        cand = f.read().decode('utf-8')
    verify(cand, recon_body, bar, wit)
    print('PREFIX-OK everything outside the header, the five authorized spans and the appended tail is '
          'byte-identical')
    print('GUARD-OK G1 6/6 definitions macron-spelled; G2 single authorized mention (3 tokens); G3 macron total '
          '%d; G4 witness x2; G5 old sentence absent; G6 no WWW-before-macron' % cand.count(bar))
    fired = 0
    m1 = cand.replace('digest + targeted reads. This round read in full:',
                      'digest + targeted reads. Round 2 read in full:')
    if m1 == cand:
        raise SystemExit('M1-SETUP-FAIL mutation did not apply')
    try:
        verify(m1, recon_body, bar, wit)
        raise SystemExit('M1-DEAD: extra reword outside spans NOT rejected')
    except AssertionError:
        fired += 1
        print('CTRL-M1-FIRED extra reword outside the authorized spans rejected')
    s5 = spans[4]
    m2t = cand.replace('\n'.join(s5[4]), '\n'.join(s5[3]))
    if m2t == cand:
        raise SystemExit('M2-SETUP-FAIL mutation did not apply')
    try:
        verify(m2t, recon_body, bar, wit)
        raise SystemExit('M2-DEAD: missing authorized replacement NOT rejected')
    except AssertionError:
        fired += 1
        print('CTRL-M2-FIRED missing authorized replacement (S5 reverted) rejected')
    m3 = cand.replace('\\text{unitary},\\ ' + bar + '=\\mathrm{id}',
                      '\\text{unitary},\\ WW^{\\#}=\\mathrm{id}')
    if m3 == cand:
        raise SystemExit('M3-SETUP-FAIL mutation did not apply')
    try:
        verify(m3, recon_body, bar, wit)
        raise SystemExit('M3-DEAD: withdrawn condition re-imported as characterization NOT rejected')
    except AssertionError:
        fired += 1
        print('CTRL-M3-FIRED tampered replacement (withdrawn condition as characterization) rejected')
    idx = cand.find(bar)
    if idx < 0:
        raise SystemExit('M4-SETUP-FAIL no macron token in candidate')
    m4 = cand[:idx] + 'W' + cand[idx:]
    if m4 == cand:
        raise SystemExit('M4-SETUP-FAIL mutation did not apply')
    try:
        guard_runlen(m4)
        raise SystemExit('M4-DEAD: extra W before macron NOT rejected by G6 run-length guard')
    except AssertionError:
        fired += 1
        print('CTRL-M4-FIRED extra W before macron (WWW+U+0304) rejected by G6; clean text silent')
    if fired != 4:
        raise SystemExit('FIRED %d != 4' % fired)
    print('clean control: proposal-r3.md verified byte-exactly against the reconstruction - PASS')
    print('FIRED = %d / 4' % fired)
    print('ALL PASS')
    print('EXIT = 0')


if __name__ == '__main__':
    main()
