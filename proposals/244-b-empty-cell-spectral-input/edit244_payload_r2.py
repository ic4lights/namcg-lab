r"""Item 244 round 2 -- apply the gatekeeper's two corrected payload snippets.

Run from anywhere:  python -I proposals/244-b-empty-cell-spectral-input/edit244_payload_r2.py

Reads payload_src_r1.tex (pinned by sha1 and length), applies the two exact
replacements given VERBATIM in review-r1.md "Corrected snippet" items 1 and 2
(F5+F3+F11 at r1 L26-36, F4 at r1 L47-50), and writes

    payload_src_r2.tex            authored, LF only, no trailing newline
    payload_244_r2_canonical.tex  CRLF only, one embedded trailing blank line

Nothing else is written and no repository file outside this folder is touched.
The scoped closer (r1 L54-60, the single "PROGRAMME CONDITIONAL" sentence) and
the pair-sum display are asserted byte-identical to r1: the review did not ask
for either to change, and this script must not change them either.

Every guard below is a pure predicate over bytes, so every injected positive
control calls the very function that is counted (the r1 dead-control defect,
review finding F2, cannot recur here).  No size prediction is transcribed from
an earlier round: the r1 canonical size is recomputed live (review finding F1).
"""
import hashlib
import importlib.util
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes((13, 10))
NL = bytes((10,))
NLS = chr(10)

spec = importlib.util.spec_from_file_location(
    'payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

SRC1 = os.path.join(HERE, 'payload_src_r1.tex')
SRC2 = os.path.join(HERE, 'payload_src_r2.tex')
CANON = os.path.join(HERE, 'payload_244_r2_canonical.tex')
REVIEW = os.path.join(HERE, 'review-r1.md')
REVIEW_SHA1 = 'cf5576244a6f50aebb2facac12731a1b9aed3941'
REVIEW_LEN = 23479

R1_SHA1 = 'f0c965df31cc7147f01dba428e5087a34db2609f'
R1_LEN = 4336
R1_LINES = 60

CLOSER_HEAD = b'This paragraph is conditional and narrowly scoped.'

FAILS = []
FIRED = []
NCTRL = [0]


def guard(name, ok, detail=''):
    print(('  OK    ' if ok else '  GUARD-FAIL ') + name +
          ('  ' + detail if detail else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def control(name, fired):
    NCTRL[0] += 1
    print(('  CTRL-FIRED  ' if fired else '  CTRL-SILENT ') + name)
    if fired:
        FIRED.append(name)
    else:
        FAILS.append('ctrl:' + name)
    return bool(fired)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def cdelta(ca, cb):
    """Signed per-token delta over the union of keys.
    Counter.__sub__ silently drops non-positive entries, so the idiom
    cmds(new) - cmds(old) cannot report a removed command."""
    out = {}
    for k in set(ca) | set(cb):
        v = ca.get(k, 0) - cb.get(k, 0)
        if v:
            out[k] = v
    return out


def cmds(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))


def dcount(b, tok):
    return b.count(tok)


# review-r1.md "Corrected snippet" item 1 (F5 + F3 + F11), verbatim.
NEW_A = (
    r"For \(a\) in \((0,1)\) the pair of lattices attached to one offset sums to one half up" + NLS +
    r"to an exponentially small correction," + NLS +
    r"\begin{equation}" + NLS +
    r"  S(a,x)\;=\;\sum_{j\ge0}\mathrm e^{-x}I_{a+2j}(x)" + NLS +
    r"            \;+\;\sum_{j\ge0}\mathrm e^{-x}I_{(2-a)+2j}(x)" + NLS +
    r"            \;=\;\tfrac12+O(\mathrm e^{-2x})," + NLS +
    r"\end{equation}" + NLS +
    r"which the computation establishes and does not prove: the decay rate is what the" + NLS +
    r"numerics resolve, while neither an analytic proof of \(S\) nor the coefficient of the" + NLS +
    r"correction is supplied here. What is established is the density statement itself, that a" + NLS +
    r"spacing-two lattice of Bessel orders reproduces the uniform density, one half per offset" + NLS +
    r"pair. Attribution of the correction to Poisson summation is a mechanism reading, not a" + NLS +
    r"derived statement."
).encode('ascii')

# review-r1.md "Corrected snippet" item 2 (F4), verbatim.
NEW_B = (
    r"empty. What replaces the missing uniform-cone" + NLS +
    r"channel is therefore not a root inside the cell but the pair of split parabolic shears at" + NLS +
    r"\(\pm u_0\) and \(\pm(1-u_0)\), each of weight one, which together carry theta mass one." + NLS +
    r"No part of the certified mass is inherited from the uniform-cone \(\mu=0\) channel: that" + NLS +
    r"channel carries the non-integrable term identified in the obstruction above, and the finite" + NLS +
    r"mass \(n\) on the uniform cone comes from the bulk lattice. What restores convergence on the" + NLS +
    r"empty-cell data is that the certified set is a spacing-two lattice whose smallest offset" + NLS +
    r"\(u_0=\pi^{-1}\arccos(\operatorname{sech}\eta)\) is strictly positive for every \(\eta>0\)."
).encode('ascii')

# strings the review requires GONE from the payload (F3, F4, F11)
FORBIDDEN = [
    ('r1-identity-intro', b'The identity is what the computation establishes'),
    ('r1-mechanism-asserted', b'The mechanism'),
    ('r1-schlafli', b'Schl'),
    ('r1-theta-pi', bytes((92,)) + b'theta=' + bytes((92,)) + b'pi'),
    ('r1-pair-sum-identification', b'whose pair sum is one half, that is the same'),
    ('r1-redistributed', b'redistributed by the shear'),
]
# strings the review requires PRESENT exactly once (F3, F4, F5)
REQUIRED = [
    ('r2-establishes-not-proves',
     b'which the computation establishes and does not prove'),
    ('r2-no-analytic-proof',
     b'neither an analytic proof of ' + bytes((92,)) + b'(S' + bytes((92,)) + b') nor the coefficient of the'),
    ('r2-mechanism-reading',
     b'Attribution of the correction to Poisson summation is a mechanism reading, not a'),
    ('r2-theta-mass-one', b'which together carry theta mass one'),
    ('r2-no-inheritance',
     b'No part of the certified mass is inherited from the uniform-cone'),
    ('r2-non-integrable',
     b'channel carries the non-integrable term identified in the obstruction above'),
    ('r2-bulk-lattice', b'comes from the bulk lattice'),
    ('r2-smallest-offset-positive',
     b'is strictly positive for every ' + bytes((92,)) + b'(' + bytes((92,)) + b'eta>0' + bytes((92,)) + b')'),
]

BS = bytes((92,))
LP = BS + b'('
RP = b'\\' + b')'


def g_needles_unique(src, old_a, old_b):
    """E1: each r1 needle occurs exactly once."""
    bad = []
    if src.count(old_a) != 1:
        bad.append('needle-A-count=%d' % src.count(old_a))
    if src.count(old_b) != 1:
        bad.append('needle-B-count=%d' % src.count(old_b))
    return bad


def g_replacements(new, old_a, old_b, new_a, new_b):
    """E2: each r2 block occurs exactly once; each r1 needle is gone."""
    bad = []
    if new.count(new_a) != 1:
        bad.append('new-A-count=%d' % new.count(new_a))
    if new.count(new_b) != 1:
        bad.append('new-B-count=%d' % new.count(new_b))
    if old_a in new or old_b in new:
        bad.append('r1-needle-survives')
    return bad


def g_forbidden_required(new):
    """E3: r1 false/softened strings absent; r2 strings present exactly once."""
    bad = []
    for name, nd in FORBIDDEN:
        if nd in new:
            bad.append('forbidden-present:' + name)
    for name, nd in REQUIRED:
        if new.count(nd) != 1:
            bad.append('required-count:%s=%d' % (name, new.count(nd)))
    return bad


def g_closer_unchanged(old, new):
    """E4: the scoped closer is byte-identical to r1's and PROGRAMME CONDITIONAL
    still occurs exactly once."""
    bad = []
    if old.count(CLOSER_HEAD) != 1 or new.count(CLOSER_HEAD) != 1:
        bad.append('closer-head-count')
    elif old[old.index(CLOSER_HEAD):] != new[new.index(CLOSER_HEAD):]:
        bad.append('closer-bytes-changed')
    if new.count(b'PROGRAMME CONDITIONAL') != 1:
        bad.append('programme-conditional-count=%d' % new.count(b'PROGRAMME CONDITIONAL'))
    return bad


def g_display_unchanged(old_a, new_a):
    """E5: the pair-sum display block is byte-identical to r1's."""
    o = old_a.split(NL)[2:7]
    n = new_a.split(NL)[2:7]
    return [] if o == n else ['display-bytes-changed']


def g_authored_bytes(new):
    """E6: authored output is LF-only, pure ASCII, no BOM, no trailing newline."""
    bad = []
    if bytes((13,)) in new:
        bad.append('authored-has-CR')
    if new.startswith(bytes((0xEF, 0xBB, 0xBF))):
        bad.append('authored-bom')
    if any(c > 127 for c in new):
        bad.append('authored-non-ascii')
    if new.endswith(NL):
        bad.append('authored-trailing-newline')
    return bad


def g_canonical(authored, canon):
    """E7: canonical form is kit.to_crlf_payload(authored), CRLF-only, exactly one
    embedded trailing blank line, no bare CR/LF, no trailing whitespace, ASCII."""
    bad = []
    if canon != kit.to_crlf_payload(authored):
        bad.append('canonical!=to_crlf_payload')
    if re.search(rb'(?<!\r)\n', canon):
        bad.append('canon-bare-lf')
    if re.search(rb'\r(?!\n)', canon):
        bad.append('canon-bare-cr')
    if not canon.endswith(CRLF + CRLF):
        bad.append('canon-no-blank-join')
    if re.search(CRLF + CRLF + CRLF, canon):
        bad.append('canon-double-blank')
    if re.search(rb'[ \t]\r?\n', canon):
        bad.append('canon-trailing-ws')
    if any(c > 127 for c in canon):
        bad.append('canon-non-ascii')
    return bad


def g_escape_survival(old, new, old_a, old_b, new_a, new_b):
    """E8: item-144 escape-eating guard.  The command multiset delta of the whole
    file equals the delta of the two blocks alone, the per-command deltas equal the
    values predicted by hand, the inline-math delimiters balance and gain exactly
    the predicted counts, and no control byte is introduced."""
    bad = []
    d_file = cdelta(cmds(new), cmds(old))
    d_blocks = cdelta(cmds(new_a), cmds(old_a))
    for k, v in cdelta(cmds(new_b), cmds(old_b)).items():
        d_blocks[k] = d_blocks.get(k, 0) + v
    d_blocks = {k: v for k, v in d_blocks.items() if v}
    if d_file != d_blocks:
        bad.append('delta-mismatch')
    for tok, want in ((BS + b'theta', -1), (BS + b'pi', 0), (BS + b'arccos', 1),
                      (BS + b'operatorname', 1), (BS + b'eta', 2), (BS + b'mu', 0),
                      (BS + b'mathrm', 0), (BS + b'begin', 0), (BS + b'end', 0),
                      (BS + b'sum', 0), (BS + b'tfrac', 0),
                      (BS + b'pm', 0), (BS + b'ge', 0)):
        got = d_file.get(tok, 0)
        if got != want:
            bad.append('token-delta:%s got %d want %d' % (tok.decode(), got, want))
    if dcount(new, LP) - dcount(old, LP) != 3:
        bad.append('lparen-delta=%d' % (dcount(new, LP) - dcount(old, LP)))
    if dcount(new, RP) - dcount(old, RP) != 3:
        bad.append('rparen-delta=%d' % (dcount(new, RP) - dcount(old, RP)))
    if dcount(new, LP) != dcount(new, RP):
        bad.append('inline-math-unbalanced')
    if bytes((13,)) in new:
        bad.append('control-byte-introduced')
    return bad


def g_deltas(old, new, old_lines, new_lines, pred_lines, pred_bytes):
    """E9: the line and byte deltas equal the predicted values."""
    bad = []
    if new_lines - old_lines != pred_lines:
        bad.append('line-delta=%d want %d' % (new_lines - old_lines, pred_lines))
    if len(new) - len(old) != pred_bytes:
        bad.append('byte-delta=%d want %d' % (len(new) - len(old), pred_bytes))
    return bad


def g_snippets_verbatim(review, new_a, new_b):
    """E10: NEW_A and NEW_B are byte-identical to the two fenced latex blocks
    under the "## Corrected snippet" heading of the pinned review-r1.md.  This is
    the machine-checked form of "applied the review's corrections exactly": the
    authoritative text is read from the review file, not retyped here."""
    bad = []
    if len(review) != REVIEW_LEN:
        bad.append('review-len=%d' % len(review))
    lines = [l.rstrip(bytes((13,))) for l in review.split(NL)]
    blocks = []
    i = 0
    while i < len(lines):
        if lines[i].startswith(b'```latex'):
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].startswith(b'```'):
                buf.append(lines[j])
                j += 1
            blocks.append(NL.join(buf))
            i = j
        else:
            i += 1
    if len(blocks) != 2:
        bad.append('review-blocks=%d' % len(blocks))
    elif blocks[0] != new_a:
        bad.append('block1-mismatch')
    elif blocks[1] != new_b:
        bad.append('block2-mismatch')
    return bad


def main():
    src = open(SRC1, 'rb').read()
    print('== pin r1 authored source ==')
    guard('r1 sha1 pinned', sha1(src) == R1_SHA1, sha1(src))
    guard('r1 length pinned', len(src) == R1_LEN, '%d B' % len(src))
    lines = src.split(NL)
    guard('r1 line count', len(lines) == R1_LINES, '%d lines' % len(lines))
    guard('r1 L26 boundary', lines[25].startswith(b'For ' + LP + b'a' + RP), lines[25][:40].decode())
    guard('r1 L36 boundary', lines[35].startswith(b'the Schl'), lines[35][:40].decode())
    guard('r1 L47 boundary', lines[46].startswith(b'empty. What replaces'), lines[46][:40].decode())
    guard('r1 L50 boundary', lines[49].startswith(b'theta mass that the'), lines[49][:40].decode())

    OLD_A = NL.join(lines[25:36])    # r1 L26-L36  (review correction 1)
    OLD_B = NL.join(lines[46:50])    # r1 L47-L50  (review correction 2)

    print('== guards on the r1 source ==')
    guard('E1 needles unique in r1', not g_needles_unique(src, OLD_A, OLD_B),
          'A %d B %d bytes' % (len(OLD_A), len(OLD_B)))
    disp = OLD_A.split(NL)[2:7]
    guard('E5 display block occurs once in r1', src.count(NL.join(disp)) == 1)

    new = src.replace(OLD_A, NEW_A, 1).replace(OLD_B, NEW_B, 1)
    canon = kit.to_crlf_payload(new)
    r1_canon = kit.to_crlf_payload(src)

    print('== guards on the r2 result ==')
    guard('E2 replacements applied', not g_replacements(new, OLD_A, OLD_B, NEW_A, NEW_B))
    guard('E3 forbidden absent / required present', not g_forbidden_required(new))
    guard('E4 closer unchanged', not g_closer_unchanged(src, new))
    guard('E5 display unchanged', not g_display_unchanged(OLD_A, NEW_A))
    guard('E6 authored bytes', not g_authored_bytes(new),
          '%d B, %d lines' % (len(new), new.count(NL) + 1))
    guard('E7 canonical form', not g_canonical(new, canon),
          '%d B, %d CRLF' % (len(canon), canon.count(CRLF)))
    bad8 = g_escape_survival(src, new, OLD_A, OLD_B, NEW_A, NEW_B)
    guard('E8 escape survival', not bad8, repr(bad8))
    pred_lines = ((NEW_A.count(NL) + 1) - (OLD_A.count(NL) + 1) +
                  (NEW_B.count(NL) + 1) - (OLD_B.count(NL) + 1))
    pred_bytes = (len(NEW_A) - len(OLD_A)) + (len(NEW_B) - len(OLD_B))
    guard('E9 predicted deltas', not g_deltas(src, new, src.count(NL) + 1,
                                              new.count(NL) + 1, pred_lines, pred_bytes),
          'lines %+d, bytes %+d' % (pred_lines, pred_bytes))

    review = open(REVIEW, 'rb').read()
    guard('review-r1.md sha1 pinned', sha1(review) == REVIEW_SHA1, sha1(review))
    guard('E10 snippets verbatim from review', not g_snippets_verbatim(review, NEW_A, NEW_B))

    print('== kit guards on the canonical payload (fail-closed) ==')
    labels = kit.chapter_labels(ROOT)
    CLOSER = b'Problem~B remains open and' + CRLF + b'PROGRAMME CONDITIONAL.' + CRLF + CRLF
    CLOSER_TOKEN = b'Problem~B remains open'
    cfg = kit.GuardConfig(start=BS + b'paragraph{', closer=CLOSER, closer_token=CLOSER_TOKEN,
                          labels=labels, cite_keys=None, ascii_only=True,
                          allow_new_labels=False, max_inline=90, closure_check=True,
                          escape_checks=True, allow_inline_split=False)
    bad = kit.guards(canon, cfg)
    guard('kit guards clean', not bad, repr(bad))
    ctrls = kit.positive_controls(canon, cfg)
    dead = [nm for nm, mut in ctrls.items() if nm not in kit.guards(mut, cfg)]
    guard('kit positive controls all fire', not dead, repr(dead))

    print('== injected positive controls (each calls the counted predicate) ==')
    control('ctrl E1 duplicated needle caught',
            bool(g_needles_unique(src + OLD_A + CRLF, OLD_A, OLD_B)))
    control('ctrl E1 deleted needle caught',
            bool(g_needles_unique(src.replace(OLD_A, b'', 1), OLD_A, OLD_B)))
    control('ctrl E2 surviving r1 needle caught',
            bool(g_replacements(src.replace(OLD_B, NEW_B, 1), OLD_A, OLD_B, NEW_A, NEW_B)))
    control('ctrl E3 inserted forbidden string caught',
            bool(g_forbidden_required(new + b' redistributed by the shear.')))
    control('ctrl E3 deleted required string caught',
            bool(g_forbidden_required(new.replace(REQUIRED[3][1], b'', 1))))
    control('ctrl E4 mutated closer caught',
            bool(g_closer_unchanged(src, new.replace(b'PROGRAMME CONDITIONAL.',
                                                     b'PROGRAMME CONDITIONAL, closed.'))))
    control('ctrl E4 deleted closer caught',
            bool(g_closer_unchanged(src, new.replace(CLOSER_HEAD, b'This paragraph is scoped.', 1))))
    control('ctrl E5 mutated display caught',
            bool(g_display_unchanged(OLD_A, NEW_A.replace(b'tfrac12', b'tfrac13'))))
    control('ctrl E6 injected CR caught',
            bool(g_authored_bytes(new.replace(b' correction,', b' correction,' + CRLF))))
    control('ctrl E6 injected non-ASCII caught',
            bool(g_authored_bytes(new.replace(b'empty.', b'empty' + bytes((0xC3, 0xA9)) + b'.'))))
    control('ctrl E7 stripped blank-line join caught',
            bool(g_canonical(new, canon.rstrip(CRLF))))
    control('ctrl E7 bare LF caught',
            bool(g_canonical(new, canon.replace(CRLF, NL, 1))))
    control('ctrl E8 dropped backslash caught',
            bool(g_escape_survival(src, new.replace(BS + b'operatorname{sech}',
                                                    b'operatorname{sech}'),
                                   OLD_A, OLD_B, NEW_A, NEW_B)))
    control('ctrl E8 escape-eaten control byte caught',
            bool(g_escape_survival(src, new.replace(BS + b'arccos',
                                                    BS + b'arc' + bytes((13,)) + b'cos'),
                                   OLD_A, OLD_B, NEW_A, NEW_B)))
    control('ctrl E9 wrong line-delta prediction caught',
            bool(g_deltas(src, new, src.count(NL) + 1, new.count(NL) + 1,
                          pred_lines + 1, pred_bytes)))
    control('ctrl E10 mutated snippet caught',
            bool(g_snippets_verbatim(review, NEW_A + NL, NEW_B)))
    control('ctrl E10 swapped snippets caught',
            bool(g_snippets_verbatim(review, NEW_B, NEW_A)))

    print('== write ==')
    with open(SRC2, 'wb') as f:
        f.write(new)
    with open(CANON, 'wb') as f:
        f.write(canon)

    print('== pins (recomputed live) ==')
    for name, b in (('payload_src_r2.tex (authored, LF)', new),
                    ('payload_244_r2_canonical.tex', canon)):
        print('  %-38s sha1 %s  bytes %d  CRLF %d  LF %d'
              % (name, sha1(b), len(b), b.count(CRLF), b.count(NL)))
    print('  r1 authored superseded: sha1 %s  %d B  (still on disk, untouched)' % (R1_SHA1, R1_LEN))
    print('  r1 canonical recomputed live: %d B' % len(r1_canon))
    print('  deltas vs r1: %+d bytes, %+d lines authored; %+d bytes canonical'
          % (pred_bytes, pred_lines, len(canon) - len(r1_canon)))

    print('')
    print('RESULT  guards failed: %d   controls fired: %d of %d injected   kit controls: %d'
          % (len(FAILS), len(FIRED), NCTRL[0], len(ctrls)))
    if FAILS:
        print('  failures:', FAILS)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())