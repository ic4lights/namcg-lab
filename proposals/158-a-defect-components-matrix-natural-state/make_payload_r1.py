#!/usr/bin/env python3
"""Item 158 r1 payload generator. Deterministic; ABORTS on any PRE drift.

Pins live PRE sha1/size, the unique two-line anchor, bare-heading and closer counts;
runs the shared payload_kit guards (max inline body 53 B) plus this package's own
withdrawn-form, status-word and escape-survival guards; every guard is proven to fire
by an injected control (the kit's built-in controls plus the WITHDRAWN/STATUS/ESCAPE
controls exercised here and counted by verify_158_r1.py). Writes insert-r1.tex (CRLF),
payload_src stays LF on disk, and appH-spliced-r1.tex = pre[:66016] + ins + pre[66016:].

Run: python -I make_payload_r1.py
"""
import importlib.util
import os
import sys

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


def main():
    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    pre = open(os.path.join(ROOT, REL), 'rb').read()
    print('PRE %s %d B; ANCHOR unique at byte %d (PRE line %d); BARE %d; CLOSER %d'
          % (pk.sha1(pre), len(pre), ANCHOR_BYTE, ANCHOR_LINE, BARE_PRE, CLOSER_PRE))
    ins, post, fired = build(src, pre)
    print('ESCAPE-SURVIVAL OK; own injected controls fired %d' % fired)
    open(os.path.join(HERE, 'insert-r1.tex'), 'wb').write(ins)
    open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)
    ins2 = open(os.path.join(HERE, 'insert-r1.tex'), 'rb').read()
    post2 = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
    if ins2 != ins or post2 != post:
        raise GuardFail('write-verify-failed')
    if pk.guards(ins2, make_cfg()):
        raise GuardFail('on-disk insert fails kit guards')
    check_escape_survival(src, ins2)
    print('INS sha1 %s %d B CRLF=%d bareLF=%d'
          % (pk.sha1(ins), len(ins), ins.count(b'\r\n'), ins.count(b'\n') - ins.count(b'\r\n')))
    print('POST sha1 %s %d B; closer %d -> %d; anchor POST line %d; payload POST lines %d-%d'
          % (pk.sha1(post), len(post), CLOSER_PRE, post.count(CLOSER),
             pk.line_of(post, post.index(ANCHOR)),
             pk.line_of(pre, ANCHOR_BYTE),
             pk.line_of(pre, ANCHOR_BYTE) + ins.count(b'\r\n') - 1))
    print('DONE')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (GuardFail, AssertionError) as e:
        print('ABORT: %s' % e)
        sys.exit(1)
