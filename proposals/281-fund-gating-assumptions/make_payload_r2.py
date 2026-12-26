"""Package 281 r2 - payload generator (mechanics only; never judges mathematics).

Run from anywhere:  python make_payload_r2.py
Reads the pinned live PREs, the OLD/NEW sources in payload_src_r2/ (LF, UTF-8, written as files so that no
backslash passes through a string literal), converts OLD and NEW to CRLF, and for every edit:
  * OLD occurs exactly once in the PRE and in the file state just before the edit; NEW is absent from PRE;
  * scripts/payload_kit.py guards on NEW (CRLF, ASCII, BOM, control bytes, trailing whitespace, labels,
    process language, closure claims, inline-math length <= 60 bytes, escape-eating guards, balance) and
    every kit positive control FIRES;
  * extra guard: HTML entities (&amp; &lt; ... ), with an injected positive control that must FIRE;
  * backslash survival: the backslash-command multiset of the NEW source equals that of the CRLF payload,
    with an injected positive control (one backslash dropped) that must be detected.
Then splices sequentially with payload_kit.replace_once and writes <stem>-spliced-r2.tex next to this file,
printing PRE/POST sha1 and bytes. Exit 0 iff everything passes.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

PINS = {
    'chapters/ch06-entanglement-equilibrium.tex': ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022),
    'chapters/ch07-massless-tensor.tex': ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725),
    'chapters/ch17-agenda.tex': ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763),
    'chapters/appH-microscopic-proofs.tex': ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367),
}
C6, C7, C17, AH = list(PINS)
EDITS = [  # (id, file, role)
    ('E01', C6, 'R1-a def:rhoD Presentation-A clause'),
    ('E02', C6, 'R2-a def:allowed Conditions 2-4'),
    ('E03', C6, 'R2-b paragraph after Condition 3 remark'),
    ('E04', C6, 'R2-i ch06 bridge'),
    ('E05', C7, 'R2-h ch07 learning outcome'),
    ('E06', C7, 'R2-g ch07 strategy'),
    ('E07', C7, 'R2-c lem:arbitrary statement and proof'),
    ('E08', C7, 'thm:mT proof, existence of a nonzero allowed T'),
    ('E09', C7, 'R2-d prop:mT-onshell existence witness'),
    ('E10', C7, 'paragraph after prop:mT-onshell, witness name'),
    ('E11', C7, 'R2-e paragraph after prop:mT-onshell, off-shell equivalence'),
    ('E12', C7, 'ch07 exercise on decay'),
    ('E13', C17, 'R2-f ch17 Problem B scope sentence'),
    ('E14', AH, 'R1-b appH Jordan-cut echo'),
    ('E15', AH, 'R2-j appH normalisation paragraph, hypothesis'),
    ('E16', AH, 'R2-j appH normalisation paragraph, on-shell sentence'),
    ('E17', AH, 'R1-c appH G replica exit (i)'),
]
HTML = rb'&(?:amp|lt|gt|quot|apos|nbsp|#[0-9]+|#x[0-9A-Fa-f]+);'


def src(eid, kind):
    return open(os.path.join(HERE, 'payload_src_r2', '%s.%s.tex' % (eid, kind)), 'rb').read()


def crlf(b):
    assert b'\r' not in b, 'source must be LF'
    assert not b.startswith(b'\xef\xbb\xbf'), 'BOM in source'
    return b.replace(b'\n', b'\r\n')


def main():
    labels = pk.chapter_labels()
    pre = {f: pk.read(f, sha1=h, length=n) for f, (h, n) in PINS.items()}
    cur = dict(pre)
    for eid, f, role in EDITS:
        old, new_src = crlf(src(eid, 'old')), src(eid, 'new')
        new = crlf(new_src)
        print('--- %s (%s) %s' % (eid, f.split('/')[-1], role))
        assert pre[f].count(old) == 1, '%s OLD occurs %d times in PRE' % (eid, pre[f].count(old))
        assert cur[f].count(old) == 1, '%s OLD occurs %d times before splice' % (eid, cur[f].count(old))
        assert pre[f].count(new) == 0 or new.startswith(old), '%s NEW already in PRE' % eid
        lab_old = re.findall(rb'\\label\{([^}]*)\}', old)
        lab_new = re.findall(rb'\\label\{([^}]*)\}', new)
        assert lab_old == lab_new, '%s label set changed: %r -> %r' % (eid, lab_old, lab_new)
        cfg = pk.GuardConfig(start=None, labels=labels, max_inline=60, allow_new_labels=bool(lab_new),
                             extra_forbidden=[('html-entity', HTML)])
        if lab_new:
            print('existing label(s) carried unchanged: %r (new-label guard off for this edit only)' % lab_new)
        assert pk.guards(new, cfg) == [], '%s guards: %r' % (eid, pk.guards(new, cfg))
        # single-line fragments carry no CRLF, so the kit's bare-lf control could not mutate them:
        # the controls then run on the fragment followed by one CRLF line (the splice context)
        probe = new if b'\r\n' in new else new + b'\r\nz'
        pk.check_payload(probe, cfg, verbose=False)
        assert 'html-entity' in pk.guards(new[:8] + b' &amp; ' + new[8:], cfg), 'html-entity control DEAD'
        surv = pk.escape_survival(new_src, new)
        assert surv == {}, '%s backslash survival: %r' % (eid, surv)
        mcmd = re.search(rb'\\[A-Za-z]', new)
        if mcmd:
            k = mcmd.start()
            bad = new[:k] + new[k + 1:]
            assert pk.escape_survival(new_src, bad) != {}, 'backslash-survival control DEAD'
        print('guards CLEAN; %d kit controls + html-entity + backslash-survival controls FIRED'
              % len(pk.positive_controls(new, cfg)))
        before = len(cur[f])
        cur[f] = pk.replace_once(cur[f], old, new)
        print('OLD %d B -> NEW %d B (delta %+d)' % (len(old), len(new), len(cur[f]) - before))
    print('=== files')
    for f in PINS:
        post = cur[f]
        assert not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post), 'EOL damage ' + f
        assert not post.startswith(b'\xef\xbb\xbf')
        post.decode('utf-8')
        stem = os.path.basename(f)[:-4]
        open(os.path.join(HERE, stem + '-spliced-r2.tex'), 'wb').write(post)
        print('%s PRE %s %d B -> POST %s %d B' % (f, pk.sha1(pre[f]), len(pre[f]), pk.sha1(post), len(post)))
    print('MAKE PAYLOAD R2 PASS')


if __name__ == '__main__':
    main()
