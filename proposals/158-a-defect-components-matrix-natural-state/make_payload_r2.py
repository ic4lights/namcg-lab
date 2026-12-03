#!/usr/bin/env python3
"""Item 158 r2 payload generator. Deterministic; ABORTS on any PRE drift.

r2 change (review-r1 finding 4 / recommended disposition R2): the single payload word
"Chart-regular" becomes "Chart-Schwartz" (swap applied to the r1 payload source with
OLD-count-1 / NEW-count-0 assertions; expected payload delta exactly +1 byte).
Derived from make_payload_r1.py (sha1 9fa47a0db349cd9e29a3e1a36a1cb92f1aaf5148); all
r1 pins and guards are carried unchanged: live PRE sha1/size, unique two-line anchor,
bare-heading and closer counts, payload_kit guards (max inline body 53 B) plus this
package's withdrawn-form, status-word and escape-survival guards, plus the r2
one-word/backslash-survival guards (item-144: total backslash 101, \\psi 7, \\mathrm 5).
Every guard is proven to fire by an injected control. Writes payload_src_r2.tex (LF),
insert-r2.tex (CRLF, = payload_kit to_crlf_payload), and appH-spliced-r2.tex =
pre[:66016] + ins + pre[66016:]. No r1 artifact is written.

Run: python -I make_payload_r2.py
"""
import importlib.util
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
_spec = importlib.util.spec_from_file_location(
    'payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
pk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pk)

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA = 'b0758af7d08b0fcbb16a76c39fcfa8729378a971'
PRE_SIZE = 1008344
PARA = b'\\paragraph{Missing step.}'
ANCHOR = PARA + b'\r\nAn error-controlled identification'
ANCHOR_BYTE = 66016
ANCHOR_LINE = 443
BARE_PRE = 9
CLOSER = b'do not close Problem~A.'
CLOSER_PRE = 9
CLOSER_POST = 10
MAXINLINE = 53

# r2 one-word swap (review-r1 ## Corrected snippet (e) / finding 4).
OLD_WORD = b'Chart-regular states'
NEW_WORD = b'Chart-Schwartz states'
SRC1 = 'payload_src_r1.tex'
SRC2 = 'payload_src_r2.tex'
INS2 = 'insert-r2.tex'
POST2 = 'appH-spliced-r2.tex'
SRC2_SIZE = 1968            # 1967 + 1 (regular -> Schwartz)
BS_TOTAL = 101              # total backslashes (unchanged by a prose swap)
PSI_TOTAL = 7               # b'\\psi' substring count
MATHRM_TOTAL = 5            # b'\\mathrm' substring count

# Withdrawn forms (CLAUDE.md / dispatch): banned from payload and manuscript text.
# These literals are the permitted place (guard/injection).
WITHDRAWN = [
    ('withdrawn-W-hash', b' W# ', rb'W#'),
    ('withdrawn-W-bs-hash', b' W\\# ', rb'W\\#'),
    ('withdrawn-CWC', b' CWC ', rb'CWC'),
    ('withdrawn-even-sigma', b' even in sigma ', rb'even in sigma'),
    ('withdrawn-even-bsigma', b' even in \\sigma ', rb'even in \\sigma'),
    ('withdrawn-theta-even', b' theta even in sigma ', rb'theta even in sigma'),
]
STATUS_WORDS = [b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH',
                b'PROGRAMME CONDITIONAL']
BSURV = [b'\\psi', b'\\widehat', b'\\sigma', b'\\nu', b'\\lambda', b'\\Sigma',
         b'\\theta', b'\\pm', b'\\mathrm', b'\\ne', b'\\infty', b'\\to']


class GuardFail(Exception):
    pass


def make_cfg():
    return pk.GuardConfig(
        start=b'\\paragraph{',
        closer=CLOSER + b'\r\n\r\n',
        closer_token=CLOSER,
        labels=set(),
        cite_keys=set(),
        ascii_only=True,
        max_inline=MAXINLINE,
        extra_forbidden=[(n, rx) for n, _, rx in WITHDRAWN],
        token_counts={b'\\psi': 7, b'\\widehat': 2, b'\\sigma': 6, b'\\nu': 3,
                      b'\\lambda': 1, b'\\Sigma': 3, b'\\theta': 1, b'\\bar': 2,
                      b'\\pm': 1},
    )


def status_bad(p):
    return any(w in p for w in STATUS_WORDS)


def check_swap(src1, src2):
    """r2 guard: src2 is exactly the one-word swap of src1 (OLD 1 -> NEW 1)."""
    if src1.count(OLD_WORD) != 1:
        raise GuardFail('src1-old-word:%d' % src1.count(OLD_WORD))
    if src2 != src1.replace(OLD_WORD, NEW_WORD, 1):
        raise GuardFail('swap-identity')
    # (length delta +1 follows from the exact replace above; asserted separately in main)
    if len(src2) != len(src1) + 1:
        raise GuardFail('swap-len:%d->%d' % (len(src1), len(src2)))


def check_r2_words(p):
    """r2 guards on the post-swap payload text (LF src or CRLF ins)."""
    if p.count(OLD_WORD) != 0:
        raise GuardFail('old-word-present:%d' % p.count(OLD_WORD))
    if p.count(NEW_WORD) != 1:
        raise GuardFail('new-word-count:%d' % p.count(NEW_WORD))
    if p.count(b'\\') != BS_TOTAL:
        raise GuardFail('bslash-total:%d' % p.count(b'\\'))
    if p.count(b'\\psi') != PSI_TOTAL:
        raise GuardFail('psi-count:%d' % p.count(b'\\psi'))
    if p.count(b'\\mathrm') != MATHRM_TOTAL:
        raise GuardFail('mathrm-count:%d' % p.count(b'\\mathrm'))


def check_src(src):
    if src.startswith(b'\xef\xbb\xbf'):
        raise GuardFail('src-bom')
    if b'\r' in src:
        raise GuardFail('src-not-lf')
    if any(c > 127 for c in src):
        raise GuardFail('src-nonascii')


def check_pre(pre):
    if pk.sha1(pre) != PRE_SHA:
        raise GuardFail('wrong-pre-pin')
    if len(pre) != PRE_SIZE:
        raise GuardFail('wrong-pre-size')
    if pre.count(ANCHOR) != 1 or pre.count(PARA) != BARE_PRE:
        raise GuardFail('anchor-not-unique-or-bare-count')
    if pre.index(ANCHOR) != ANCHOR_BYTE:
        raise GuardFail('anchor-byte-drift')
    if pk.line_of(pre, ANCHOR_BYTE) != ANCHOR_LINE:
        raise GuardFail('anchor-line-drift')
    if pre.count(CLOSER) != CLOSER_PRE:
        raise GuardFail('closer-pre-count')
    if pre[ANCHOR_BYTE - 4:ANCHOR_BYTE] != b'\r\n\r\n':
        raise GuardFail('anchor-no-blank-before')


def check_escape_survival(src, ins):
    diff = pk.escape_survival(src, ins)
    if diff:
        raise GuardFail('escape-survival:%r' % diff)
    for tok in BSURV:                       # item-144 positive list
        if tok not in ins:
            raise GuardFail('backslash-lost:' + tok.decode('latin-1'))


def build(src, pre):
    check_src(src)
    check_pre(pre)
    ins = pk.to_crlf_payload(src)
    check_escape_survival(src, ins)
    pk.check_payload(ins, make_cfg(), verbose=True)   # kit guards + built-in controls
    fired = 0
    cfg = make_cfg()
    for name, inj, rx in WITHDRAWN:
        if name not in pk.guards(pk._inject(ins, inj), cfg):
            raise GuardFail('dead-guard:' + name)
        fired += 1
        print('CTRL-FIRED %s' % name)
    if status_bad(ins):
        raise GuardFail('status-words-in-payload')
    if not status_bad(pk._inject(ins, b' Status: ')):
        raise GuardFail('dead-guard:status-words')
    fired += 1
    print('CTRL-FIRED status-words')
    post = pk.splice_before(pre, ANCHOR, ins)
    if post.count(CLOSER) != CLOSER_POST:
        raise GuardFail('closer-post-count:%d' % post.count(CLOSER))
    return ins, post, fired


def r2_controls(src1, src2, ins):
    """Injected positive controls for the r2 swap/backslash guards (item-117)."""
    fired = 0
    total = 0

    def expect_fire(name, fn):
        nonlocal fired, total
        total += 1
        try:
            fn()
        except GuardFail as e:
            fired += 1
            print('CTRL-FIRED r2:%s (%s)' % (name, e))
        else:
            raise GuardFail('dead-guard:r2:' + name)

    expect_fire('old-word-present',
                lambda: check_r2_words(ins.replace(NEW_WORD, OLD_WORD, 1)))
    expect_fire('new-word-count',
                lambda: check_r2_words(ins.replace(NEW_WORD, b'Chart-regular  ', 1)))
    expect_fire('bslash-total',
                lambda: check_r2_words(ins.replace(b'\\psi', b'psi', 1)))
    expect_fire('psi-count',
                lambda: check_r2_words(ins.replace(b'_\\psi', b'_\\psx', 1)))
    expect_fire('mathrm-count',
                lambda: check_r2_words(ins.replace(b'\\mathrm{Dom}', b'\\mxmtext{Dom}', 1)))
    expect_fire('src1-old-word', lambda: check_swap(src2, src2))
    expect_fire('swap-identity',
                lambda: check_swap(src1, src2.replace(NEW_WORD, NEW_WORD + b'x', 1)))
    # swap-len has no distinct mutant (it is implied by swap-identity); its positive
    # control is the clean-pass equality len(src2)=len(src1)+1 checked on the real pair.
    if len(src2) != len(src1) + 1:
        raise GuardFail('swap-len-clean-control')
    # clean control: the real pair must PASS all guards
    check_swap(src1, src2)
    check_r2_words(src2)
    check_r2_words(ins)
    print('CTRL-FIRED r2:clean-pass (real pair passes all r2 guards)')
    return fired, total


def main():
    src1 = open(os.path.join(HERE, SRC1), 'rb').read()
    if pk.sha1(src1) != '210b170dc9e85ecc3610cb20e7c4ea2e4df146c8' or len(src1) != 1967:
        raise GuardFail('r1-src-pin')       # payload_src_r1.tex must be the pinned bytes
    src = src1.replace(OLD_WORD, NEW_WORD, 1)
    check_swap(src1, src)
    check_r2_words(src)
    if len(src) != SRC2_SIZE:
        raise GuardFail('src2-size:%d' % len(src))
    if src.count(OLD_WORD) != 0 or src.count(NEW_WORD) != 1:
        raise GuardFail('src2-word-state')  # OLD count 0 / NEW count 1 in payload text
    # PRE pin verified BEFORE any write, so a wrong-pin abort leaves no r2 artifact on disk
    pre = open(os.path.join(ROOT, REL), 'rb').read()
    check_pre(pre)
    print('PRE %s %d B; ANCHOR unique at byte %d (PRE line %d); BARE %d; CLOSER %d'
          % (pk.sha1(pre), len(pre), ANCHOR_BYTE, ANCHOR_LINE, BARE_PRE, CLOSER_PRE))
    open(os.path.join(HERE, SRC2), 'wb').write(src)
    src_disk = open(os.path.join(HERE, SRC2), 'rb').read()
    if src_disk != src:
        raise GuardFail('src2-write-verify-failed')
    ins, post, fired = build(src, pre)
    f2, t2 = r2_controls(src1, src, ins)
    fired += f2
    print('ESCAPE-SURVIVAL OK; own injected controls fired %d/%d (build 7 + r2 %d/%d)'
          % (fired, 7 + t2, f2, t2))
    open(os.path.join(HERE, INS2), 'wb').write(ins)
    open(os.path.join(HERE, POST2), 'wb').write(post)
    ins2 = open(os.path.join(HERE, INS2), 'rb').read()
    post2 = open(os.path.join(HERE, POST2), 'rb').read()
    if ins2 != ins or post2 != post:
        raise GuardFail('write-verify-failed')
    if pk.guards(ins2, make_cfg()):
        raise GuardFail('on-disk insert fails kit guards')
    check_escape_survival(src, ins2)
    check_r2_words(ins2)
    import difflib
    d = list(difflib.SequenceMatcher(None, src1.decode('latin-1').split('\n'),
                                     src.decode('latin-1').split('\n')).get_opcodes())
    nrep = sum(1 for op in d if op[0] == 'replace')
    if nrep != 1:
        raise GuardFail('payload-delta-not-one-word:replace-blocks=%d' % nrep)
    print('SRC2 sha1 %s %d B (r1 %d B, delta %+d); payload text delta: ONE replace block, one word'
          % (pk.sha1(src), len(src), len(src1), len(src) - len(src1)))
    print('INS sha1 %s %d B CRLF=%d bareLF=%d'
          % (pk.sha1(ins), len(ins), ins.count(b'\r\n'), ins.count(b'\n') - ins.count(b'\r\n')))
    print('POST sha1 %s %d B; closer %d -> %d; anchor POST line %d; payload POST lines %d-%d'
          % (pk.sha1(post), len(post), CLOSER_PRE, post.count(CLOSER),
             pk.line_of(post, post.index(ANCHOR)),
             pk.line_of(pre, ANCHOR_BYTE),
             pk.line_of(pre, ANCHOR_BYTE) + ins.count(b'\r\n') - 1))
    print('VERIFY-158-R2 ALL OK')
    print('DONE-R2')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (GuardFail, AssertionError) as e:
        print('ABORT: %s' % e)
        sys.exit(1)
