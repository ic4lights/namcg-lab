# make_payload248r1.py
#
# Item 248, round 1: two in-line corrections to chapters/appH-microscopic-proofs.tex.
#
#   EDIT A  the gap sentence at the "Quadratic Hessian of the displayed action"
#           paragraph of the Problem F ledger section currently states that the
#           quadratic mixing of A_mu with Phi "is not evaluated, and no gauge-fixed
#           coupled Hessian is given".  About 220 lines later, in the SAME section,
#           the paragraph "Conditional gauge-fixed Hermitian block in the compact
#           U(4) branch" gives exactly that coupled Hessian.  EDIT A scopes the gap
#           sentence and points at it.
#
#   EDIT B  a scope note inserted immediately before "Thus the derivative mixing
#           is between Y and A_mu", recording the exact hypothesis class of the
#           integrated completion-of-the-square identity and relocating the
#           SO(3,1)-branch obstruction from the Hessian algebra to the flat-direction
#           count.
#
# Run from the repository root:
#   python proposals/248-f-coupled-phi-a-hessian/make_payload248r1.py
#
# Writes ONLY inside proposals/248-f-coupled-phi-a-hessian/.

import io
import os
import re
import sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
REL = 'chapters/appH-microscopic-proofs.tex'

PRE_SHA1 = '0658413f502579940f39d536d4abae9e960cf059'
PRE_LEN = 1400059

OLD_A = (b"This is the \\(\\Phi\\)--\\(\\Phi\\) block at fixed \\(A_\\mu=0\\);\r\n"
         b"quadratic mixing of \\(A_\\mu\\) with \\(\\Phi\\) through the covariant\r\n"
         b"derivative is not evaluated, and no gauge-fixed coupled Hessian is given.\r\n")

OLD_B = b"Choose the linearized unitary gauge"

FALSE_CLAIM = b"no gauge-fixed coupled Hessian is given"
PARA_REF = b"Conditional gauge-fixed Hermitian block in the compact"

CLOSER_A = b"\\(\\mathrm{SO}(3,1)\\)-compatible construction.\r\n"
CLOSER_B = b"not boost invariant.\r\n"

RESULTS = []


def rec(name, ok, detail=''):
    RESULTS.append((name, bool(ok)))
    print(('OK   ' if ok else 'FAIL ') + name + (('   ' + detail) if detail else ''))


def bs_multiset(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))


def to_crlf_inline(src):
    """CRLF-normalise for an in-line replacement: exactly one trailing CRLF, no blank
    line.  pk.to_crlf_payload appends a blank line, which is right for splice_before
    (it keeps the blank-line join) and wrong for replace_once, where it would open a
    paragraph break in the middle of a paragraph."""
    s = src.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n'
    return s.replace(b'\n', b'\r\n')


def own_guards(p, src, name):
    """Guards the kit does not provide, each with its own positive control."""
    bad = []
    # G1: backslash survival between the source file and the CRLF payload.
    if bs_multiset(src) != bs_multiset(p):
        bad.append('G1-backslash-survival')
    # G2: the payload must be pure text for an in-line replacement: no display
    #     delimiters, no \paragraph, no \label, no \cite, no itemize.
    if re.search(rb'\\\[|\\\]|\\paragraph|\\label|\\cite|\\item', p):
        bad.append('G2-not-inline-text')
    # G3: no double space and no space before punctuation.
    if re.search(rb'  | [,.;:]', p):
        bad.append('G3-spacing')
    return bad


def own_controls(p, src, name):
    out = {}
    out['G1-backslash-survival'] = p.replace(b'\\Phi', b'Phi', 1)
    out['G2-not-inline-text'] = p + b'\\label{kit-248}\r\n'
    out['G3-spacing'] = p.replace(b'The\r\n', b'The  \r\n', 1)
    return out


def run_own(p, src, name):
    bad = own_guards(p, src, name)
    rec(name + ' own guards: ' + ('CLEAN' if not bad else repr(bad)), not bad)
    dead = []
    for cname, mut in own_controls(p, src, name).items():
        fired = cname in own_guards(mut, src, name)
        print('CTRL-248%s-%s %s' % ('A' if name.endswith('A') else 'B',
                                    'FIRED' if fired else 'DEAD', cname))
        if not fired:
            dead.append(cname)
    rec(name + ' own positive controls all fire', not dead, repr(dead))


def main():
    pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
    print('PRE  %s  sha1=%s  bytes=%d' % (REL, pk.sha1(pre), len(pre)))
    rec('PRE pinned: CRLF-only, no BOM',
        pre.count(b'\r\n') == 7296 and not pre.startswith(b'\xef\xbb\xbf'))

    labels = pk.chapter_labels()
    for lab in (b'eq:Smicro', b'eq:V'):
        rec('label present in the manuscript: ' + lab.decode(), lab in labels)

    srcA = open(os.path.join(HERE, 'payload_a_r1_src.tex'), 'rb').read()
    srcB = open(os.path.join(HERE, 'payload_b_r1_src.tex'), 'rb').read()
    pA = to_crlf_inline(srcA)
    pB = to_crlf_inline(srcB)

    cfgA = pk.GuardConfig(start=None, closer=CLOSER_A,
                          closer_token=b'compatible construction.',
                          labels=labels, ascii_only=True, allow_new_labels=False)
    cfgB = pk.GuardConfig(start=None, closer=CLOSER_B,
                          closer_token=b'not boost',
                          labels=labels, ascii_only=True, allow_new_labels=False)

    print('--- payload A ---')
    pk.check_payload(pA, cfgA)
    run_own(pA, srcA, 'A')
    print('--- payload B ---')
    pk.check_payload(pB, cfgB)
    run_own(pB, srcB, 'B')

    # anchor uniqueness
    rec('EDIT A old anchor occurs exactly once', pre.count(OLD_A) == 1,
        'count=%d' % pre.count(OLD_A))
    rec('EDIT B old anchor occurs exactly once', pre.count(OLD_B) == 1,
        'count=%d' % pre.count(OLD_B))
    rec('the referenced paragraph heading exists in PRE', pre.count(PARA_REF) == 1)
    rec('the false gap claim is present in PRE (so EDIT A really removes it)',
        pre.count(FALSE_CLAIM) == 1)

    # positive control on the anchor guards
    rec('CTRL-248-anchor: a doubled anchor is detected',
        (pre + OLD_A).count(OLD_A) == 2)
    rec('CTRL-248-para: a misspelt paragraph reference is detected',
        pre.count(b'Conditional gauge-fixed Hermitick block') == 0)

    postA = pk.replace_once(pre, OLD_A, pA)
    rec('EDIT A byte accounting',
        len(postA) == len(pre) - len(OLD_A) + len(pA),
        'delta=%d expected=%+d' % (len(postA) - len(pre), len(pA) - len(OLD_A)))
    j = postA.index(pA)
    i = pre.index(OLD_A)
    rec('EDIT A POST recomputed by slicing (prefix, payload, suffix)',
        postA[:j] == pre[:i] and postA[j:j + len(pA)] == pA
        and postA[j + len(pA):] == pre[i + len(OLD_A):])

    k = postA.index(OLD_B)
    post = pk.replace_once(postA, OLD_B, pB + OLD_B)
    rec('EDIT B byte accounting',
        len(post) == len(postA) + len(pB),
        'delta=%d expected=%d' % (len(post) - len(postA), len(pB)))
    rec('EDIT B POST recomputed by slicing',
        post[:k] == postA[:k] and post[k:k + len(pB)] == pB
        and post[k + len(pB):] == postA[k:])
    rec('EDIT B is a pure insertion (OLD_B preserved)', post.count(OLD_B) == 1)

    # the false claim must be gone, and the pointer must be present
    rec('POST: the false gap claim is gone', post.count(FALSE_CLAIM) == 0)
    rec('POST: the pointer to the compact paragraph is present',
        post.count(b'the paragraph on the compact gauge-fixed') == 1)
    rec('POST: the scope note is present exactly once', post.count(pB) == 1)
    rec('POST: CRLF-only preserved', post.count(b'\n') == post.count(b'\r\n'))
    rec('POST: no BOM', not post.startswith(b'\xef\xbb\xbf'))

    outdir = HERE
    with open(os.path.join(outdir, 'appH-spliced-r1.tex'), 'wb') as fh:
        fh.write(post)

    print()
    print('PRE  sha1=%s bytes=%d' % (pk.sha1(pre), len(pre)))
    print('PAYA sha1=%s bytes=%d' % (pk.sha1(pA), len(pA)))
    print('PAYB sha1=%s bytes=%d' % (pk.sha1(pB), len(pB)))
    print('POST sha1=%s bytes=%d' % (pk.sha1(post), len(post)))
    print('EDIT A: %d -> %d bytes (delta %+d), anchor line %d'
          % (len(OLD_A), len(pA), len(pA) - len(OLD_A), pk.line_of(pre, i) ))
    print('POST CRLF lines: %d (PRE %d)' % (post.count(b'\r\n'), pre.count(b'\r\n')))

    with open(os.path.join(outdir, 'splice-report-r1.txt'), 'w', encoding='ascii') as fh:
        fh.write('item 248 round 1 splice report\n')
        fh.write('PRE  %s sha1=%s bytes=%d\n' % (REL, pk.sha1(pre), len(pre)))
        fh.write('PAYA sha1=%s bytes=%d\n' % (pk.sha1(pA), len(pA)))
        fh.write('PAYB sha1=%s bytes=%d\n' % (pk.sha1(pB), len(pB)))
        fh.write('POST sha1=%s bytes=%d\n' % (pk.sha1(post), len(post)))
        fh.write('EDIT A at line %d: %d -> %d bytes (delta %+d)\n'
                 % (pk.line_of(pre, i), len(OLD_A), len(pA), len(pA) - len(OLD_A)))
        fh.write('POST CRLF lines %d (PRE %d)\n' % (post.count(b'\r\n'), pre.count(b'\r\n')))
        for nm, ok in RESULTS:
            fh.write('%s %s\n' % ('PASS' if ok else 'FAIL', nm))

    nfail = sum(1 for _, ok in RESULTS if not ok)
    print()
    print('own+kit checks recorded: %d   failures: %d' % (len(RESULTS), nfail))
    if nfail:
        print('RESULT: FAIL')
        return 1
    print('RESULT: ALL PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())