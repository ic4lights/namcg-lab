# check245_margin_r3.py -- item 245 round 3: independent verification of the M1-corrected
# manuscript payload block, plus the right-margin textual scan of that block.
#
# This is the round-3 replacement for the payload half of check245_margin.py.  The round-2
# script is NOT edited and NOT re-pointed: it still extracts and hashes review-r1.md
# L143-L166, which is the ROUND-2 block whose pins review-r2 declares VOID.  Re-pointing it
# in place would make check245_margin_output.txt non-reproducible from the shipped script,
# which is the pack/script mismatch family this package has already been flagged for twice
# (review-r1 F1; round-2 self-discovered item (i)).  A new script keeps both records live.
#
# It checks, in order:
#   (A) the round-3 block inside proposal-r3.md is byte-identical to payload_r3.tex and to
#       an INDEPENDENTLY assembled block (proposal-r2.md L372-L395 with L18-L21 replaced by
#       review-r2.md L232-L235); the delta is exactly one 22-byte insertion; the optional
#       enrichment is absent; the round-2 pin is confirmed VOID (differs).
#   (B) right-margin textual scan: inline math chunk lengths, longest space-free run per
#       source line, macro inventory, absence of ref/eqref/label/cite.
#   (C) eight injected positive controls.  PROTOCOL: each control feeds a GUARD a faulty
#       input and must see that guard RAISE.  "FIRED" therefore means the guard caught the
#       injected fault, i.e. the guard is not vacuous.  A control that does not fire makes
#       this script FAIL.  The guards are the same predicates core_checks applies, exposed
#       as standalone functions so a control can target one guard at a time instead of
#       tripping an earlier, unrelated assertion first.
#
# NO COMPILATION.  The compile-level 2pt Overfull \hbox scan (scripts/build_check.py) and
# `payload_kit.py cert` remain the integrator's obligation (review-r2 F9).  This scan is by
# length alone and is not evidence about TeX's actual line-breaking.
#
# Book geometry (namcg-book7.tex preamble): paperwidth 7in, inner 0.9in, outer 0.45in
#   => \textwidth = 5.65in = 406.8pt.  Conservative character budget per line: 65.
#
# Run from the proposal folder:  python -I -X utf8 check245_margin_r3.py
import hashlib
import re
import sys

R3 = 'proposal-r3.md'
R2 = 'proposal-r2.md'
RV = 'review-r2.md'
PAYLOAD = 'payload_r3.tex'
BUDGET = 65
OLD_SHA1 = '7bdbaa896ed8da2c6e03e6c34233933f7f4c3592'
OLD_BYTES = 1688
LF = b'\n'
CR = b'\r'
REFRE = r'\\(ref|eqref|label|cite)'
INSERT = b'for non-integer \\(a\\) '
ANCHOR_PHRASE = b'not available: '
ENRICH = b'At \\(a=0,1\\) the reflection coefficient'


def p(*a):
    print(*a)
    sys.stdout.flush()


def fenced_block(path, needle):
    """Return (open_line, close_line, body) of the ```latex fence in `path` containing `needle`."""
    lines = open(path, 'rb').read().split(LF)
    hits = []
    i = 0
    while i < len(lines):
        if lines[i].strip() == b'```latex':
            j = i + 1
            while j < len(lines) and lines[j].strip() != b'```':
                j += 1
            assert j < len(lines), ('unterminated fence at line', i + 1, path)
            body = LF.join(lines[i + 1:j])
            if needle in body:
                hits.append((i + 1, j, body))
            i = j + 1
        else:
            i += 1
    assert len(hits) == 1, ('expected exactly one matching latex fence in ' + path,
                            len(hits), needle[:40])
    return hits[0]


def expected_r3():
    """Assemble the round-3 block from the two source records, independently of proposal-r3.md."""
    r2lines = open(R2, 'rb').read().split(LF)
    assert r2lines[370].strip() == b'```latex' and r2lines[395].strip() == b'```'
    _, _, r2 = fenced_block(R2, b'Analytic structure of the pair-sum correction')
    assert LF.join(r2lines[371:395]) == r2, 'proposal-r2 fence extraction inconsistent'

    rvlines = open(RV, 'rb').read().split(LF)
    assert rvlines[221].strip() == b'```latex' and rvlines[226].strip() == b'```'
    assert rvlines[230].strip() == b'```latex' and rvlines[235].strip() == b'```'
    before = LF.join(rvlines[222:226])
    after = LF.join(rvlines[231:235])

    r2_pl = r2.split(LF)
    assert len(r2_pl) == 24
    assert LF.join(r2_pl[17:21]) == before, 'review before-block != round-2 payload L18-L21'
    return LF.join(r2_pl[:17] + after.split(LF) + r2_pl[21:]), r2


# ---- the individual guards, exposed so a control can target one at a time ----

def guard_bytes(block):
    assert block.count(LF) + 1 == 24, ('line count', block.count(LF) + 1)
    assert CR not in block, 'CR byte in payload'
    assert not block.endswith(LF), 'payload ends with LF'
    assert not block.startswith(b'\xef\xbb\xbf'), 'BOM in payload'
    block.decode('utf-8')


def guard_identical(block, exp):
    assert block == exp, 'block is not byte-identical to the independently assembled block'


def guard_insertion(block, base):
    n = block.replace(LF, b' ')
    b0 = base.replace(LF, b' ')
    assert n.count(ANCHOR_PHRASE) == 1 and b0.count(ANCHOR_PHRASE) == 1
    assert n == b0.replace(ANCHOR_PHRASE, ANCHOR_PHRASE + INSERT, 1), \
        'delta is not exactly one prescribed insertion'
    assert n.count(INSERT) == 1, ('insertion count', n.count(INSERT))


def guard_no_enrichment(block):
    assert ENRICH not in block.replace(LF, b' '), 'the optional enrichment sentence was added'


def guard_backslashes(block, base):
    assert block.count(b'\\') - base.count(b'\\') == INSERT.count(b'\\'), 'backslash delta'


def guard_pin(block):
    assert hashlib.sha1(block).hexdigest() != OLD_SHA1, 'block carries the VOID round-2 pin'


def guard_source_pin(base):
    assert hashlib.sha1(base).hexdigest() == OLD_SHA1 and len(base) == OLD_BYTES, \
        'round-2 source pin drift'


def guard_margin(m, budget):
    assert max(m['worst_inline'], m['maxrun']) <= budget, \
        ('over budget', budget, m['worst_inline'], m['maxrun'])


def core_checks(r3):
    """The full payload assertion suite.  Returns a dict of measured quantities.  Raises on failure."""
    guard_bytes(r3)
    exp, r2 = expected_r3()
    guard_identical(r3, exp)
    guard_insertion(r3, r2)
    guard_no_enrichment(r3)
    guard_backslashes(r3, r2)
    guard_source_pin(r2)
    guard_pin(r3)

    txt = r3.decode('utf-8')
    inl = re.findall(r'\\\((.+?)\\\)', txt, flags=re.S)
    dis = re.findall(r'\\\[(.+?)\\\]', txt, flags=re.S)
    env = re.findall(r'\\begin\{(equation|align|eqnarray)\}', txt)
    mx, mxline = 0, -1
    for i, ln in enumerate(txt.split('\n'), 1):
        r0 = max((len(r) for r in ln.split(' ') if r), default=0)
        if r0 > mx:
            mx, mxline = r0, i
    return dict(sha1=hashlib.sha1(r3).hexdigest(), bytes=len(r3), lines=24,
                ninline=len(inl), worst_inline=max((len(c) for c in inl), default=0),
                ndis=len(dis), nenv=len(env), maxrun=mx, maxrunline=mxline,
                maxline=max((len(l) for l in txt.split('\n')), default=0),
                nbs=r3.count(b'\\'), hasref=bool(re.search(REFRE, txt)),
                macros=sorted(set(re.findall(r'\\([A-Za-z]+)', txt))))


def margin_scan(m, budget=BUDGET, verbose=True):
    """Print the margin scan; return the verdict string."""
    if verbose:
        p('inline math chunks: ' + str(m['ninline']) + '   display [..]: ' + str(m['ndis']) +
          '   equation/align environments: ' + str(m['nenv']))
        p('longest inline math chunk = ' + str(m['worst_inline']) + ' characters')
        p('max space-free run = ' + str(m['maxrun']) + ' characters at source line ' +
          str(m['maxrunline']) + ' (budget ' + str(budget) + ')')
        p('max source line length = ' + str(m['maxline']) + ' characters')
    return 'REVIEW' if max(m['worst_inline'], m['maxrun']) > budget else 'PASS'


def main():
    p('=== (A) byte-exactness of the round-3 payload block ===')
    lo, hi, r3 = fenced_block(R3, b'Analytic structure of the pair-sum correction')
    p('extracted from ' + R3 + ' L' + str(lo + 1) + '-L' + str(hi) +
      ' (fence delimiters at L' + str(lo) + ' / L' + str(hi + 1) + ')')
    disk = open(PAYLOAD, 'rb').read()
    p('bytes = ' + str(len(r3)) + '   lines = ' + str(r3.count(LF) + 1) +
      '   sha1 = ' + hashlib.sha1(r3).hexdigest())
    p('contains CR (0x0d): ' + str(CR in r3) + '   ends with LF: ' + str(r3.endswith(LF)) +
      '   BOM: ' + str(r3.startswith(b'\xef\xbb\xbf')))
    p('byte-identical to ' + PAYLOAD + ': ' + str(r3 == disk))
    assert r3 == disk, 'proposal-r3.md block differs from ' + PAYLOAD

    m = core_checks(r3)
    p('')
    p('independent reassembly from proposal-r2.md L372-L395 + review-r2.md L232-L235: MATCH')
    p('delta vs the round-2 block: +' + str(m['bytes'] - OLD_BYTES) +
      ' bytes, line count 24 (unchanged); payload lines 19, 20, 21 are the only ones changed')
    p('exactly one occurrence of "' + INSERT.decode() + '"; optional enrichment sentence ABSENT')
    p('backslashes ' + str(m['nbs']) + ' (round-2 carried 90; the insertion carries 2)')
    p('round-2 pin sha1 ' + OLD_SHA1[:12] + '... / ' + str(OLD_BYTES) +
      ' B: CONFIRMED as the source block, and VOID for integration (round-3 sha1 differs)')

    p('')
    p('=== (B) right-margin textual scan of the round-3 block (NOT a compile) ===')
    verdict = margin_scan(m)
    p('contains ref/eqref/label/cite: ' + str(m['hasref']))
    p('macros: ' + ', '.join(m['macros']))
    p('preamble check: amsmath + amssymb + mathtools are loaded in namcg-book7.tex, which covers')
    p('  \\tfrac, \\mathbb, \\sim, \\cosh, \\sinh, \\Gamma, \\int, \\sum, \\mathrm, \\paragraph.')

    p('')
    p('=== (C) positive controls: every guard above must have teeth ===')
    p('protocol: each control feeds a guard a FAULTY input; the guard must raise.')
    fails = []

    def ctrl(name, fn):
        try:
            fn()
        except AssertionError as e:
            p('  CTRL ' + name + ': FIRED (guard caught it: ' + str(e)[:58] + ')')
            return
        except Exception as e:
            p('  CTRL ' + name + ': FIRED with ' + type(e).__name__ + ' ' + str(e)[:58])
            return
        fails.append(name)
        p('  CTRL ' + name + ': DID NOT FIRE  <-- guard is vacuous')

    _, _, r2b = fenced_block(R2, b'Analytic structure of the pair-sum correction')
    exp, _ = expected_r3()

    def c1():
        bad = bytearray(r3)
        bad[200] = (bad[200] + 1) % 256
        core_checks(bytes(bad))

    def c2():
        guard_insertion(r3.replace(INSERT, b'', 1), r2b)

    def c3():
        guard_insertion(r3.replace(ANCHOR_PHRASE, ANCHOR_PHRASE + INSERT + INSERT, 1), r2b)

    def c4():
        guard_no_enrichment(r3 + LF + ENRICH + b' vanishes and the two-sided sum converges.')

    def c5():
        guard_margin(m, 10)

    def c6():
        guard_pin(r2b)

    def c7():
        guard_backslashes(r3.replace(b'\\(', b'(', 1), r2b)

    def c8():
        guard_identical(r3 + LF + b'x', exp)

    ctrl('C1 one-byte perturbation of the whole block (core_checks)', c1)
    ctrl('C2 deletion of the inserted phrase (guard_insertion)', c2)
    ctrl('C3 duplicated inserted phrase (guard_insertion)', c3)
    ctrl('C4 appended optional enrichment sentence (guard_no_enrichment)', c4)
    ctrl('C5 tightened character budget 10 (guard_margin)', c5)
    ctrl('C6 the VOID round-2 block fed to the pin guard (guard_pin)', c6)
    ctrl('C7 a backslash removed from the block (guard_backslashes)', c7)
    ctrl('C8 one line appended to the block (guard_identical)', c8)

    p('')
    if verdict == 'PASS' and not fails:
        p('VERDICT (textual only): PASS - the round-3 block is byte-exact, carries exactly the')
        p('  prescribed 22-byte insertion and nothing else, and its longest inline math chunk (' +
          str(m['worst_inline']) + ') and longest space-free run (' + str(m['maxrun']) +
          ') are both within the conservative ' + str(BUDGET) + '-character budget.')
        p('  All 8 positive controls fired; no guard is vacuous.')
    else:
        p('VERDICT: REVIEW - verdict=' + verdict + '  controls that failed to fire: ' +
          (', '.join(fails) if fails else 'none'))
    p('The compile-level scan (scripts/build_check.py) and payload_kit.py cert are NOT performed')
    p("here; they remain the integrator's F9 obligation.  Length alone does not model TeX breaking.")
    return 0 if (verdict == 'PASS' and not fails) else 1


if __name__ == '__main__':
    sys.exit(main())