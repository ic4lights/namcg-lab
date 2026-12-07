#!/usr/bin/env python3
r"""Item 180 r2 generator/verifier (make180.py of r1 with the edit module switched to edit180_r2 and S4 added):
kit guards (with positive controls) on every new block, backslash survival with pinned per-edit deltas,
\ref resolution and single-definition pins, status-vocabulary invariance, the residual Problem~\ref scan over
every non-ledger chapter, a line-locality diff check, a source probe for the S4 phrases, the r1-reuse pins for
the 10 unchanged files, then the byte edit of edit180_r2.py (writes ch13-cores-galaxies-spliced-r2.tex only).

Run from the repository root:
    python proposals/180-conserved-stress-and-problem-ref-housekeeping/make180_r2.py
Compile certificate: see proposal-r2.md (Reproduction pack).
"""
import difflib
import glob
import os
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, 'scripts')
sys.path.insert(0, 'proposals/180-conserved-stress-and-problem-ref-housekeeping')
import payload_kit as pk
import edit180_r2 as ed

BS = b'\\'
LABELS = pk.chapter_labels()
REF_RX = rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}'
CMD_RX = rb'\\[A-Za-z]+'
LABEL_WORDS = [rb'OPEN', rb'CLOSED CONDITIONALLY', rb'CRITICAL PATH', rb'OPTIONAL',
               rb'PROGRAMME CONDITIONAL', rb'DERIVED', rb'CLOSED', rb'SOLVED']
BAD_PROBREF = rb'Problems?~?\s*\\ref\{sec:status-'
DELTA = {t: Counter() for t, *_ in ed.REFS}
DELTA['S1-appE'] = Counter({b'\\ref': 1})
DELTA['S2-appJ'] = Counter({b'\\ref': 1})
DELTA['S3-ch18'] = Counter({b'\\ref': 1})
DELTA['P07-ch11'] = Counter({b'\\ref': -1})
DELTA['S4-ch13'] = Counter({b'\\ref': 1})
# S4 source probes (CRLF line breaks as in the POST file)
S4_PROBES = [rb'NAMCG obtains an extra tensor from' + b'\r\n' + rb'entanglement, conserved only jointly with the matter and tensor' + b'\r\n' + rb'stresses (Theorem~\ref{thm:conservation}).',
             rb'or an extra density' + b'\r\n' + rb'outside a conserved total stress, would not support the framework.']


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
    # 1. kit guards with every positive control on each new block
    for tag, path, o, nw in applied:
        cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=set(LABELS))
        print('--', tag)
        pk.check_payload(nw + b'\r\n', cfg)
    # 2. backslash survival: command multiset delta equals the pinned delta; controls mutate one backslash
    for tag, path, o, nw in applied:
        d = cmd_delta(o, nw)
        good = d == DELTA[tag]
        ok &= good
        print('backslash-survival %s delta %s -> %s' % (tag, dict((k.decode(), v) for k, v in d.items()), 'OK' if good else 'FAIL'))
    for idx, needle in ((0, b'Theorem~\\ref{thm:conservation} that'), (-1, b'Theorem~\\ref{thm:conservation}). If')):
        tag, path, o, nw = [a for a in applied if a[0] == ('S1-appE' if idx == 0 else 'S4-ch13')][0]
        assert nw.count(needle) == 1, tag + ': control needle not found'
        mut = nw.replace(needle, needle.replace(b'\\ref', b'ref'), 1)
        fired = cmd_delta(o, mut) != DELTA[tag] and mut != nw
        ok &= fired
        print('CTRL-%s backslash-survival %s (one eaten backslash detected)' % ('FIRED' if fired else 'DEAD', tag))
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
    # 7. S4 source probes: each new phrase exactly once in ch13 POST, absent in PRE (+ control)
    pre13, post13 = res[ed.CH13]
    for pr in S4_PROBES:
        n_post, n_pre = post13.count(pr), pre13.count(pr)
        ok &= n_post == 1 and n_pre == 0
        print('S4 probe %r: PRE %d POST %d -> %s' % (pr[:40].decode(), n_pre, n_post, 'OK' if (n_post, n_pre) == (1, 0) else 'FAIL'))
    fired = post13.replace(S4_PROBES[0], b'', 1).count(S4_PROBES[0]) == 0
    print('CTRL-%s S4 probe (removed phrase not found)' % ('FIRED' if fired else 'DEAD'))
    ok &= fired
    # 8. r1-reuse pins (10 files byte-identical to r1 spliced files; ch13 r1->r2 = S4 only)
    ed.check_pins(res)
    print('MAKE180-R2 ' + ('PASS' if ok else 'FAIL'))
    if ok:
        ed.main()
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
