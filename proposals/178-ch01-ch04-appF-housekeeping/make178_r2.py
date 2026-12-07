#!/usr/bin/env python3
r"""Item 178 r2 generator: kit guards on each replacement block, backslash survival, \ref pins (incl. the new
eq:Tent-var pin and its single-definition check), status-vocabulary invariance, then the byte edits of
edit178_r2.py.

Run from the repository root:
    python proposals/178-ch01-ch04-appF-housekeeping/mkblocks_r2.py
    python proposals/178-ch01-ch04-appF-housekeeping/make178_r2.py
Compile certificate (separately, scratch outside the repository):
    python scripts/payload_kit.py cert <scratch> \
      chapters/ch01-geometrogenesis.tex=proposals/178-ch01-ch04-appF-housekeeping/ch01-spliced-r2.tex \
      chapters/ch04-vierbein-emergence.tex=proposals/178-ch01-ch04-appF-housekeeping/ch04-spliced-r2.tex \
      chapters/appF-field-equation.tex=proposals/178-ch01-ch04-appF-housekeeping/appF-spliced-r2.tex
"""
import os
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
sys.path.insert(0, 'proposals/178-ch01-ch04-appF-housekeeping')
import payload_kit as pk
import edit178_r2 as ed

D = ed.D
LABELS = pk.chapter_labels()
REF_RX = rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}'
LABEL_WORDS = [rb'OPEN', rb'CLOSED CONDITIONALLY', rb'CRITICAL PATH', rb'OPTIONAL',
               rb'PROGRAMME CONDITIONAL', rb'DERIVED', rb'CLOSED', rb'SOLVED']
REF_PINS = {
    'new_ch04_A_r2.tex': Counter({b'thm:Geff': 1, b'ch:heat-kernel': 1, b'sec:status-F': 1,
                                  b'ch:conservation': 1, b'eq:Tent-var': 1, b'thm:conservation': 1}),
    'new_ch01_E_r1.tex': Counter({b'sec:status-B': 1}),
    'new_ch01_I_r1.tex': Counter({b'sec:status-I': 1}),
    'new_ch01_B_r2.tex': Counter({b'eq:conservation-preview': 1, b'thm:conservation': 1}),
    'new_ch01_F_r1.tex': Counter({b'ch:falsifiers': 1, b'ch:agenda': 2}),
    'new_appF_C_r1.tex': Counter(),
    'new_appF_D_r1.tex': Counter({b'thm:conservation': 1}),
}
HARD_CH = rb'Chapters?~\d'
BAD_PROBREF = rb'Problem~\\ref\{'


def label_defs(name):
    """(file, line) of every \\label{name} in chapters/**.tex."""
    out = []
    pat = rb'\\label\{' + re.escape(name) + rb'\}'
    for dp, _, fs in os.walk('chapters'):
        for f in sorted(fs):
            if f.endswith('.tex'):
                data = open(os.path.join(dp, f), 'rb').read()
                for m in re.finditer(pat, data):
                    out.append((os.path.join(dp, f).replace('\\', '/'), data[:m.start()].count(b'\n') + 1))
    return out


def unresolved_refs(data):
    return sorted(set(l.decode() for l in re.findall(REF_RX, data) if l not in LABELS))


def vocab(data):
    return [len(re.findall(rb'\b' + w + rb'\b', data)) for w in LABEL_WORDS]


def main():
    ok = True
    # Finding 1: new ch04 block must equal the review-r1 "Corrected snippet" byte for byte
    rv = open(os.path.join(D, 'review-r1.md'), 'rb').read().replace(b'\r\n', b'\n')
    snip = re.search(rb'```latex\n(.*?)```', rv.split(b'## Corrected snippet')[1], re.S).group(1)
    blk = ed.readpin('new_ch04_A_r2.tex')
    print('VERBATIM review-r1 snippet == new_ch04_A_r2.tex: %s (%d B / %d B)' % (snip == blk, len(snip), len(blk)))
    ok &= snip == blk
    ctrl_v = snip == blk.replace(b'without evaluating it', b'without evaluating them')
    print('CTRL-%s verbatim (one-word mutation detected)' % ('FIRED' if not ctrl_v else 'DEAD'))
    ok &= not ctrl_v
    # new ref pin eq:Tent-var: defined exactly once, in ch11
    defs = label_defs(b'eq:Tent-var')
    print('eq:Tent-var definitions: %s' % defs)
    ok &= len(defs) == 1 and defs[0][0].endswith('ch11-conservation.tex')
    ctrl = label_defs(b'no-such-label-178')
    print('CTRL-%s label-definition count (absent label -> 0 defs)' % ('FIRED' if not ctrl else 'DEAD'))
    ok &= not ctrl
    # all pinned labels: exactly one definition each
    allpins = sorted(set(k for c in REF_PINS.values() for k in c))
    for lab in allpins:
        n = len(label_defs(lab))
        print('  pin %s: %d definition(s)' % (lab.decode(), n))
        ok &= n == 1
    for rp, tag, old_f, new_f, rng, stale in ed.EDITS:
        src = ed.readpin(new_f)
        new = ed.crlf_block(src)
        print('== payload %s (%s)' % (new_f, tag))
        cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=LABELS)
        pk.check_payload(new, cfg)
        diff = pk.escape_survival(src, new)
        print('backslash survival (src vs payload): ' + ('OK' if not diff else repr(diff)))
        ok &= not diff
        nbs_src = src.count(b'\\')
        nbs_new = new.count(b'\\')
        print('backslash count src %d payload %d -> %s' % (nbs_src, nbs_new, 'OK' if nbs_src == nbs_new else 'LOST'))
        ok &= nbs_src == nbs_new
        refs = Counter(re.findall(REF_RX, new))
        pin_ok = refs == REF_PINS[new_f]
        print('ref pins: %s  %s' % ('OK' if pin_ok else 'MISMATCH', sorted((k.decode(), v) for k, v in refs.items())))
        ok &= pin_ok
        for lab in refs:
            print('  label %s defined: %s' % (lab.decode(), lab in LABELS))
            ok &= lab in LABELS
        hc = re.findall(HARD_CH, new)
        bp = re.findall(BAD_PROBREF, new)
        print('hard-coded chapter numbers: %d; Problem~\\ref: %d' % (len(hc), len(bp)))
        ok &= not hc and not bp
        ctrl_h = re.findall(HARD_CH, new + b' Chapter~8 ')
        ctrl_p = re.findall(BAD_PROBREF, new + b' Problem~\\ref{sec:status-B} ')
        print('CTRL-%s hard-coded-chapter  CTRL-%s problem-ref'
              % ('FIRED' if ctrl_h else 'DEAD', 'FIRED' if ctrl_p else 'DEAD'))
        ok &= bool(ctrl_h) and bool(ctrl_p)
        nl = re.findall(rb'\\label\{', new)
        ok &= not nl
    res = ed.run()
    for rp, pre, post, out_f in res:
        u_pre, u_post = unresolved_refs(pre), unresolved_refs(post)
        print('== %s  unresolved \\ref PRE %d POST %d' % (rp, len(u_pre), len(u_post)))
        ok &= not u_post
        ctrl = unresolved_refs(post + b'\\ref{no-such-label-178}\r\n')
        print('CTRL-%s ref-resolution' % ('FIRED' if ctrl == ['no-such-label-178'] else 'DEAD'))
        ok &= ctrl == ['no-such-label-178']
        vp, vq = vocab(pre), vocab(post)
        print('status vocabulary PRE %s POST %s -> %s' % (vp, vq, 'UNCHANGED' if vp == vq else 'CHANGED'))
        ok &= vp == vq
        vc = vocab(post + b'Status: OPEN.\r\n')
        print('CTRL-%s status-vocabulary' % ('FIRED' if vc != vp else 'DEAD'))
        ok &= vc != vp
        lp = re.findall(rb'\\label\{([^}]*)\}', pre)
        lq = re.findall(rb'\\label\{([^}]*)\}', post)
        print('labels PRE %d POST %d -> %s' % (len(lp), len(lq), 'UNCHANGED' if lp == lq else 'CHANGED'))
        ok &= lp == lq
        bom = post.startswith(b'\xef\xbb\xbf')
        bare = len(re.findall(rb'(?<!\r)\n', post))
        nonascii_new = sum(1 for c in post if c > 127) - sum(1 for c in pre if c > 127)
        print('POST BOM %s, bare LF %d, non-ASCII delta %d, final-CRLF PRE %s POST %s'
              % (bom, bare, nonascii_new, pre.endswith(b'\r\n'), post.endswith(b'\r\n')))
        ok &= (not bom) and bare == 0 and nonascii_new == 0 and pre.endswith(b'\r\n') == post.endswith(b'\r\n')
    # appF must be byte-identical to the r1 POST accepted as pinned
    r1_appF = open(os.path.join(D, 'appF-spliced-r1.tex'), 'rb').read()
    r2_appF = open(os.path.join(D, 'appF-spliced-r2.tex'), 'rb').read()
    same = r1_appF == r2_appF and pk.sha1(r1_appF) == 'ccbc82a191eb9d8798be13390f9cb631c7e58624'
    print('appF POST r2 == r1 (ccbc82a1...): %s' % same)
    ok &= same
    print('MAKE178-R2 ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
