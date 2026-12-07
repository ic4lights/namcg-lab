#!/usr/bin/env python3
r"""Item 180 r1 generator/verifier: kit guards (with positive controls) on every new block, backslash survival,
\ref resolution and single-definition pins, status-vocabulary invariance, the residual Problem~\ref scan over
every non-ledger chapter, a line-locality diff check, then the byte edits of edit180_r1.py.

Run from the repository root:
    python proposals/180-conserved-stress-and-problem-ref-housekeeping/make180.py
Compile certificate: see proposal-r1.md (Reproduction pack).
"""
import difflib
import glob
import os
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
sys.path.insert(0, 'proposals/180-conserved-stress-and-problem-ref-housekeeping')
import payload_kit as pk
import edit180_r1 as ed

BS = b'\\'
LABELS = pk.chapter_labels()
REF_RX = rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}'
CMD_RX = rb'\\[A-Za-z]+'
LABEL_WORDS = [rb'OPEN', rb'CLOSED CONDITIONALLY', rb'CRITICAL PATH', rb'OPTIONAL',
               rb'PROGRAMME CONDITIONAL', rb'DERIVED', rb'CLOSED', rb'SOLVED']
BAD_PROBREF = rb'Problems?~?\s*\\ref\{sec:status-'
# expected backslash-command delta (new minus old) per edit: the only added command is \ref, removed only at P07
DELTA = {t: Counter() for t, *_ in ed.REFS}
DELTA['S1-appE'] = Counter({b'\\ref': 1})
DELTA['S2-appJ'] = Counter({b'\\ref': 1})
DELTA['S3-ch18'] = Counter({b'\\ref': 1})
DELTA['P07-ch11'] = Counter({b'\\ref': -1})


def vocab(data):
    return [len(re.findall(rb'\b' + w + rb'\b', data)) for w in LABEL_WORDS]


def label_defs(name):
    out = []
    pat = rb'\\label\{' + re.escape(name) + rb'\}'
    for f in sorted(glob.glob('chapters/**/*.tex', recursive=True)):
        data = open(f, 'rb').read()
        for m in re.finditer(pat, data):
            out.append((f.replace('\\', '/'), data[:m.start()].count(b'\n') + 1))
    return out


def cmd_delta(old, new):
    d = Counter(re.findall(CMD_RX, new))
    d.subtract(Counter(re.findall(CMD_RX, old)))
    return Counter({k: v for k, v in d.items() if v})


def main():
    ok = True
    res, applied = ed.build(verbose=True)
    # 1. kit guards with every positive control on each new block (start/closer off: in-line corrections)
    for tag, path, o, nw in applied:
        cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=set(LABELS))
        print('--', tag)
        pk.check_payload(nw + b'\r\n', cfg)  # guarded with its line ending so the bare-LF control has a CRLF to break
    # 2. backslash survival: command multiset delta equals the pinned delta; control mutates one backslash
    for tag, path, o, nw in applied:
        d = cmd_delta(o, nw)
        good = d == DELTA[tag]
        ok &= good
        print('backslash-survival %s delta %s -> %s' % (tag, dict((k.decode(), v) for k, v in d.items()), 'OK' if good else 'FAIL'))
    tag, path, o, nw = applied[0]
    mut = nw.replace(b'Theorem~\\ref{thm:conservation} that', b'Theorem~ref{thm:conservation} that', 1)
    fired = cmd_delta(o, mut) != DELTA[tag] and mut != nw
    ok &= fired
    print('CTRL-%s backslash-survival (one eaten backslash detected)' % ('FIRED' if fired else 'DEAD'))
    # 3. \ref resolution in every POST file + single-definition pins
    for p, (pre, post) in res.items():
        unres = sorted(set(l.decode() for l in re.findall(REF_RX, post) if l not in LABELS))
        ok &= not unres
        print('refs %s: %d, unresolved %s' % (p, len(re.findall(REF_RX, post)), unres))
    for lab in (b'sec:status-I', b'thm:conservation', b'thm:mT'):
        defs = label_defs(lab)
        ok &= len(defs) == 1
        print('label %s defined at %s' % (lab.decode(), defs))
    c = label_defs(b'no-such-label-180')
    print('CTRL-%s label-definition (missing label yields 0 definitions)' % ('FIRED' if not c else 'DEAD'))
    ok &= not c
    # 4. status vocabulary invariance per file (+ control)
    for p, (pre, post) in res.items():
        vp, vq = vocab(pre), vocab(post)
        ok &= vp == vq
        print('status vocabulary %s PRE %s POST %s -> %s' % (p, vp, vq, 'UNCHANGED' if vp == vq else 'CHANGED'))
    pre0, post0 = next(iter(res.values()))
    vc = vocab(post0 + b'Status: OPEN.\r\n')
    print('CTRL-%s status-vocabulary' % ('FIRED' if vc != vocab(pre0) else 'DEAD'))
    ok &= vc != vocab(pre0)
    # 5. residual Problem~\ref{sec:status-*} scan over every chapter except the ledger appendix (POST view)
    resid = []
    ledger = []
    for f in sorted(glob.glob('chapters/**/*.tex', recursive=True)):
        rp = f.replace('\\', '/')
        data = res[rp][1] if rp in res else open(f, 'rb').read()
        for m in re.finditer(BAD_PROBREF, data):
            (ledger if rp.endswith('appH-microscopic-proofs.tex') else resid).append((rp, pk.line_of(data, m.start())))
    print('residual Problem~ref sites outside the ledger appendix (POST): %s' % resid)
    print('Problem~ref sites inside the ledger appendix (untouched, listed only): %s' % ledger)
    ok &= not resid
    pre_hits = sum(len(re.findall(BAD_PROBREF, pre)) for pre, _ in res.values())
    print('CTRL-%s residual scan (PRE view finds %d sites)' % ('FIRED' if pre_hits == 15 else 'DEAD', pre_hits))
    ok &= pre_hits == 15
    # 6. line locality: changed PRE lines are exactly the edited ones; CRLF/BOM hygiene of POST files
    for p, (pre, post) in res.items():
        a, b_ = pre.split(b'\r\n'), post.split(b'\r\n')
        ch = [(i1 + 1, i2) for tg, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b_, autojunk=False).get_opcodes() if tg != 'equal']
        bare = len(re.findall(rb'(?<!\r)\n', post))
        ok &= bare == 0 and not post.startswith(b'\xef\xbb\xbf')
        print('diff %s PRE line ranges %s; bare LF %d; BOM %s' % (p, ch, bare, post.startswith(b'\xef\xbb\xbf')))
    print('MAKE180 ' + ('PASS' if ok else 'FAIL'))
    if ok:
        ed.main()
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
