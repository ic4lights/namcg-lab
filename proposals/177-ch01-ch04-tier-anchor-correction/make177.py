#!/usr/bin/env python3
r"""Item 177 r1 generator: kit guards on each replacement block, backslash survival, \ref resolution,
label-vocabulary invariance, then the byte edits of edit177_r1.py.

Run from the repository root:  python proposals/177-ch01-ch04-tier-anchor-correction/make177.py
Compile certificate (separately, scratch outside the repository):
  python scripts/payload_kit.py cert <scratch> chapters/ch01-geometrogenesis.tex=proposals/177-ch01-ch04-tier-anchor-correction/ch01-spliced-r1.tex chapters/ch04-vierbein-emergence.tex=proposals/177-ch01-ch04-tier-anchor-correction/ch04-spliced-r1.tex
"""
import os
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
sys.path.insert(0, 'proposals/177-ch01-ch04-tier-anchor-correction')
import payload_kit as pk
import edit177_r1 as ed

D = ed.D
LABELS = pk.chapter_labels()
REF_RX = rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}'
# status / priority / completion vocabulary that must not change between PRE and POST
LABEL_WORDS = [rb'OPEN', rb'CLOSED CONDITIONALLY', rb'CRITICAL PATH', rb'OPTIONAL',
               rb'PROGRAMME CONDITIONAL', rb'DERIVED']
# exact \ref targets each new block must carry (pins)
REF_PINS = {
    'new_ch01_r1.tex': Counter({b'ass:EE': 1, b'thm:mT': 1, b'thm:Geff': 1, b'sec:status-F': 1,
                                b'thm:conservation': 1, b'sec:ch17-closed': 1}),
    'new_ch04_r1.tex': Counter({b'ass:lorentzian': 1, b'ass:EE': 1, b'sec:ch17-closed': 1,
                                b'sec:status-F': 1, b'sec:ch17-done': 1, b'app:status': 1}),
}


def unresolved_refs(data):
    return sorted(set(l.decode() for l in re.findall(REF_RX, data) if l not in LABELS))


def vocab(data):
    return [len(re.findall(rb'\b' + w + rb'\b', data)) for w in LABEL_WORDS]


def main():
    ok = True
    for rp, pin, length, old_f, new_f, rng, out_f, stale in ed.EDITS:
        src = open(os.path.join(D, new_f), 'rb').read()
        new = ed.crlf_block(src)
        print('== payload %s' % new_f)
        cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=LABELS)
        pk.check_payload(new, cfg)
        diff = pk.escape_survival(src, new)
        print('backslash survival (src vs payload): ' + ('OK' if not diff else repr(diff)))
        ok &= not diff
        bs = Counter(re.findall(rb'\\[A-Za-z]+', new))
        print('backslash commands: ' + ', '.join('%s x%d' % (k.decode(), v) for k, v in sorted(bs.items())))
        refs = Counter(re.findall(REF_RX, new))
        pin_ok = refs == REF_PINS[new_f]
        print('ref pins: %s  %s' % ('OK' if pin_ok else 'MISMATCH', sorted((k.decode(), v) for k, v in refs.items())))
        ok &= pin_ok
        for lab in refs:
            print('  label %s defined: %s' % (lab.decode(), lab in LABELS))
    res = ed.run()
    for rp, pre, old, new, post, out_f in res:
        u_pre, u_post = unresolved_refs(pre), unresolved_refs(post)
        print('== %s  unresolved \\ref PRE %d POST %d' % (rp, len(u_pre), len(u_post)))
        ok &= not u_post
        ctrl = unresolved_refs(post + b'\\ref{no-such-label-177}\r\n')
        print('CTRL-%s ref-resolution' % ('FIRED' if ctrl == ['no-such-label-177'] else 'DEAD'))
        ok &= ctrl == ['no-such-label-177']
        vp, vq = vocab(pre), vocab(post)
        print('label vocabulary PRE %s POST %s -> %s' % (vp, vq, 'UNCHANGED' if vp == vq else 'CHANGED'))
        ok &= vp == vq
        vc = vocab(post + b'Status: OPEN.\r\n')
        print('CTRL-%s label-vocabulary' % ('FIRED' if vc != vp else 'DEAD'))
        ok &= vc != vp
        nl = re.findall(rb'\\label\{', new)
        print('new \\label in block: %d' % len(nl))
        ok &= not nl
        bom = post.startswith(b'\xef\xbb\xbf')
        bare = len(re.findall(rb'(?<!\r)\n', post))
        print('POST BOM %s, bare LF %d' % (bom, bare))
        ok &= (not bom) and bare == 0
    print('MAKE177 ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
