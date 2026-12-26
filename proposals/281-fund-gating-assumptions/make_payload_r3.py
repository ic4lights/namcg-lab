"""Package 281 r3 - payload generator (mechanics only; never judges mathematics).

Run from anywhere:  python make_payload_r3.py
r3 is text-only against r2. This script
  1. pins review-r2.md (sha1) and the 34 r2 payload sources (sha1 each), and extracts the six ```latex fences of
     review-r2.md in order: E17b OLD/NEW, E11b OLD/NEW, E09-ball OLD/NEW (fence bytes, final LF stripped);
  2. builds payload_src_r3/: every r2 source copied byte-for-byte, except
       E07.new: m3 wording "decoupled from the other components." -> "... in the action." (no backslash);
       E09.new: the review's ball-radius fence pair applied (OLD once in r2 E09.new, NEW once in r3 E09.new);
     plus new edits E11b (ch07) and E17b (appH) whose OLD/NEW are the review fences;
     drift controls: the r3 tree differs from r2 in exactly E07.new, E09.new and the four new files; the
     review pin, the r2 source pins, the fence count and the fence lead-ins are asserted, each with an
     injected control that must FIRE;
  3. for E11b and E17b: OLD occurs once in the r2 POST (the *-spliced-r2.tex copy) and NEW 0 times there;
     after the r3 splice OLD is absent and NEW occurs once in the r3 POST;
  4. keeps every r2 guard: pinned live PREs, OLD once in PRE and before its own splice, NEW absent from PRE,
     label carry-over, scripts/payload_kit.py guards with every kit positive control firing, HTML-entity
     guard with an injected control, backslash survival with an injected control (one backslash dropped);
  5. splices sequentially with payload_kit.replace_once and writes <stem>-spliced-r3.tex.
Exit 0 iff everything passes.
"""
import hashlib
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

REVIEW = os.path.join(HERE, 'review-r2.md')
REVIEW_SHA1 = 'f6bde62949002034ea954d8563e7e5e495293191'
SRC2 = os.path.join(HERE, 'payload_src_r2')
SRC3 = os.path.join(HERE, 'payload_src_r3')
PINS = {
    'chapters/ch06-entanglement-equilibrium.tex': ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022),
    'chapters/ch07-massless-tensor.tex': ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725),
    'chapters/ch17-agenda.tex': ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763),
    'chapters/appH-microscopic-proofs.tex': ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367),
}
R2_POST = {  # r2 POST pins (review-r2.md, reproduced by the gatekeeper)
    'chapters/ch06-entanglement-equilibrium.tex': ('b6ce6744a47f4d05aca3404c9f04f8b1b3073706', 25033),
    'chapters/ch07-massless-tensor.tex': ('824f21913433c88072bbb66dee5ed28d1eaa3030', 30875),
    'chapters/ch17-agenda.tex': ('3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    'chapters/appH-microscopic-proofs.tex': ('7efb21adecb967c095e043ff8f3a09503cfed3c9', 1578634),
}
C6, C7, C17, AH = list(PINS)
EDITS = [  # (id, file, role)
    ('E01', C6, 'R1-a def:rhoD Presentation-A clause'),
    ('E02', C6, 'R2-a def:allowed Conditions 2-4'),
    ('E03', C6, 'R2-b paragraph after Condition 3 remark'),
    ('E04', C6, 'R2-i ch06 bridge'),
    ('E05', C7, 'R2-h ch07 learning outcome'),
    ('E06', C7, 'R2-g ch07 strategy'),
    ('E07', C7, 'R2-c lem:arbitrary statement and proof (r3: m3 wording)'),
    ('E08', C7, 'thm:mT proof, existence of a nonzero allowed T'),
    ('E09', C7, 'R2-d prop:mT-onshell existence witness (r3: m2 ball radius)'),
    ('E10', C7, 'paragraph after prop:mT-onshell, witness name'),
    ('E11', C7, 'R2-e paragraph after prop:mT-onshell, off-shell equivalence'),
    ('E11b', C7, 'r3 m1: antecedent of "applies to" (review-r2 fence)'),
    ('E12', C7, 'ch07 exercise on decay'),
    ('E13', C17, 'R2-f ch17 Problem B scope sentence'),
    ('E14', AH, 'R1-b appH Jordan-cut echo'),
    ('E15', AH, 'R2-j appH normalisation paragraph, hypothesis'),
    ('E16', AH, 'R2-j appH normalisation paragraph, on-shell sentence'),
    ('E17', AH, 'R1-c appH G replica exit (i)'),
    ('E17b', AH, 'r3 M1: cover path integral clause (review-r2 fence)'),
]
R2_IDS = ['E%02d' % k for k in range(1, 18)]
R2_SRC_SHA1 = {  # the r2 sources as reviewed (review-r2: fences == payload_src_r2, 0 mismatches)
    'E01.new.tex': 'c6939eefc140a1b28f13ea40dddd3218b74a6447',
    'E01.old.tex': 'f89d8a9c69d19267ce58a3cb67607ad5442680e8',
    'E02.new.tex': 'eb23d2192c773509d6b6f91cda782cdc5477d4a2',
    'E02.old.tex': '46df5fd53c1d038c29749ea9cc532303ccbf7241',
    'E03.new.tex': 'a514d374262bba0e4054a30a242a3b2fa87507a7',
    'E03.old.tex': 'a735f9db227994042468b0a164701c50f5afcf90',
    'E04.new.tex': 'da83d42a12130ad86971eca45c7b252a5cb8531c',
    'E04.old.tex': '8031163a5bbaa621962e5b717d5c70b3f8c02dfc',
    'E05.new.tex': 'd87bbebca28dd4bf91a8caf9e415dad6df23816b',
    'E05.old.tex': '0d4b30f1ba8e8eb6c6eeeae8b9bd8dcc88fb1d5c',
    'E06.new.tex': '7b6b58b54b453ef9ab6e92fe57140167a6e2ceb0',
    'E06.old.tex': '871276b542a33d6a5936222e977df95c785ffcb7',
    'E07.new.tex': '5a640ade16c52236ded41c5e820a7a2a82c49758',
    'E07.old.tex': '8ab1d23065aad30f762c54db0c8473a887062e5d',
    'E08.new.tex': 'ec05b2c27ea0c6465a9c0caeb04b83704d391b83',
    'E08.old.tex': '883d89876fbbf0a6dd2a8e69270790db12d43290',
    'E09.new.tex': '02e4e21b653ca091d12aaf92c7384c63b2d28d95',
    'E09.old.tex': '0e461dabc0bca496557a85d0cbd167b6e65d2163',
    'E10.new.tex': 'e9dca3dad4824a8f29cbc01399d1836e18095995',
    'E10.old.tex': '9b6e4bc801dac0c4a39339499af677d5346c3520',
    'E11.new.tex': 'e5e0da1e7a2abe1ae513fb0c00325fb6a96fd3a1',
    'E11.old.tex': '9a26444ac9a658cac35a12c95ef77636ccf6aec7',
    'E12.new.tex': 'b65d7a9ccd9bf1819b4b4602437ec935511d9605',
    'E12.old.tex': '1354ca384d7c7560370062567e92b212bc8cdb00',
    'E13.new.tex': '64543a6d0e202889f29f65b2803bd282b976c7d1',
    'E13.old.tex': 'b7b15092771f64ab30c446218fcb3f1bbb0a4d30',
    'E14.new.tex': '730561640749ea63f20e1cdcfbc85fec28cda839',
    'E14.old.tex': 'be85e07d641b82fbf3cb5d4f2b636d1ed2d97f97',
    'E15.new.tex': 'd2433fb984c73411eb34a2fe9cfb25be3cd2e7f2',
    'E15.old.tex': '49bc915aa9d4c22a1500cf52d85e44d44a8dacf9',
    'E16.new.tex': '7f372b65269f3b8c45bf0f809fbd3565394864e6',
    'E16.old.tex': '4f3a4306599c84938fe9c254c323305ab6cca135',
    'E17.new.tex': '104267e9abbe385198a705a176f8a0691ecc2118',
    'E17.old.tex': 'cffb49046d48c040be619e5b5567faca22d6cd87',
}
M3_OLD = b'decoupled from the other components.'
M3_NEW = b'decoupled from the other components in the action.'
FENCE_LEADS = [b'**E17b**', b'NEW:', b'**E11b**', b'NEW:', b'**E09, recommended.**', b'with']
HTML = rb'&(?:amp|lt|gt|quot|apos|nbsp|#[0-9]+|#x[0-9A-Fa-f]+);'


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def rd(p):
    return open(p, 'rb').read()


def fences(md):
    """Return [(lead-in line, body)] for each ```latex fence; body is LF bytes without the closing newline."""
    out = []
    for m in re.finditer(rb'```latex\n(.*?)\n```', md, re.S):
        lead = [ln for ln in md[:m.start()].split(b'\n') if ln.strip()][-1]
        out.append((lead, m.group(1)))
    return out


def expect_fire(name, fn):
    try:
        fn()
    except AssertionError:
        print('control %s FIRED' % name)
        return
    raise AssertionError('control %s DEAD' % name)


def check_review(md, pin=True):
    if pin:
        assert sha1(md) == REVIEW_SHA1, 'review-r2.md sha1 drift: %s' % sha1(md)
    fs = fences(md)
    assert len(fs) == 6, 'expected 6 latex fences, got %d' % len(fs)
    for (lead, _), want in zip(fs, FENCE_LEADS):
        assert lead.startswith(want), 'fence lead-in drift: %r (want %r)' % (lead[:40], want)
    for _, body in fs:
        assert b'\r' not in body and not body.startswith(b'\xef\xbb\xbf'), 'fence EOL/BOM'
    return [b for _, b in fs]


def build_src3():
    md = rd(REVIEW)
    f17o, f17n, f11o, f11n, f09o, f09n = check_review(md)
    # drift controls on the review pin and the fence structure
    expect_fire('review-sha1', lambda: check_review(md.replace(b'radius less than', b'radius below', 1)))
    expect_fire('fence-count', lambda: check_review(md + b'\nNEW:\n```latex\nx\n```\n', pin=False))
    expect_fire('fence-lead-in', lambda: check_review(md.replace(b'**E11b**', b'**E11c**', 1), pin=False))
    # r2 sources: pinned set, LF, untouched
    names2 = sorted(os.listdir(SRC2))
    assert names2 == sorted('%s.%s.tex' % (e, k) for e in R2_IDS for k in ('old', 'new')), 'r2 source set drift'
    pins = {n: sha1(rd(os.path.join(SRC2, n))) for n in names2}
    assert pins == R2_SRC_SHA1, 'r2 source sha1 drift'
    out = {n: rd(os.path.join(SRC2, n)) for n in names2}
    # E09 ball radius (m2)
    e09 = out['E09.new.tex']
    assert e09.count(f09o) == 1, 'E09 fence OLD occurs %d times in r2 E09.new' % e09.count(f09o)
    assert e09.count(f09n) == 0
    out['E09.new.tex'] = e09.replace(f09o, f09n)
    assert out['E09.new.tex'].count(f09n) == 1 and out['E09.new.tex'].count(f09o) == 0
    # E07 wording (m3)
    e07 = out['E07.new.tex']
    assert e07.count(M3_OLD) == 1 and e07.count(M3_NEW) == 0, 'm3 OLD not once in r2 E07.new'
    out['E07.new.tex'] = e07.replace(M3_OLD, M3_NEW)
    assert out['E07.new.tex'].count(M3_NEW) == 1 and out['E07.new.tex'].count(M3_OLD) == 0
    out['E11b.old.tex'], out['E11b.new.tex'] = f11o, f11n
    out['E17b.old.tex'], out['E17b.new.tex'] = f17o, f17n
    # drift control: exactly the intended files differ from r2
    changed = sorted(n for n in out if n not in pins or sha1(out[n]) != pins[n])
    want = sorted(['E07.new.tex', 'E09.new.tex', 'E11b.old.tex', 'E11b.new.tex', 'E17b.old.tex', 'E17b.new.tex'])
    assert changed == want, 'r3 vs r2 change set drift: %r' % changed
    if os.path.isdir(SRC3):
        shutil.rmtree(SRC3)
    os.makedirs(SRC3)
    for n, b in out.items():
        open(os.path.join(SRC3, n), 'wb').write(b)
    print('payload_src_r3 written: %d files; changed vs r2: %r' % (len(out), changed))
    return f11o, f11n, f17o, f17n


def src(eid, kind):
    return rd(os.path.join(SRC3, '%s.%s.tex' % (eid, kind)))


def crlf(b):
    assert b'\r' not in b, 'source must be LF'
    assert not b.startswith(b'\xef\xbb\xbf'), 'BOM in source'
    return b.replace(b'\n', b'\r\n')


def once(hay, needle, what):
    n = hay.count(needle)
    assert n == 1, '%s occurs %d times' % (what, n)


def main():
    f11o, f11n, f17o, f17n = build_src3()
    # r2 POST copies: pinned, then the review-fence OLD once / NEW absent there
    r2post = {}
    for f, (h, n) in R2_POST.items():
        b = rd(os.path.join(HERE, os.path.basename(f)[:-4] + '-spliced-r2.tex'))
        assert sha1(b) == h and len(b) == n, 'r2 POST drift ' + f
        r2post[f] = b
    for (o, nw, f, tag) in [(f11o, f11n, C7, 'E11b'), (f17o, f17n, AH, 'E17b')]:
        once(r2post[f], crlf(o), tag + ' OLD in r2 POST')
        assert r2post[f].count(crlf(nw)) == 0, tag + ' NEW already in r2 POST'
    expect_fire('OLD-once (duplicated anchor)', lambda: once(r2post[AH] + crlf(f17o), crlf(f17o), 'ctl'))
    expect_fire('OLD-once (absent anchor)', lambda: once(r2post[AH], crlf(f17o) + b'x', 'ctl'))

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
        print('guards CLEAN; %d kit controls + html-entity%s controls FIRED'
              % (len(pk.positive_controls(new, cfg)), ' + backslash-survival' if mcmd else ''))
        before = len(cur[f])
        cur[f] = pk.replace_once(cur[f], old, new)
        print('OLD %d B -> NEW %d B (delta %+d)' % (len(old), len(new), len(cur[f]) - before))
    # review-fence edits: OLD absent, NEW once in r3 POST; m2/m3 NEW once in r3 POST
    for (o, nw, f, tag) in [(f11o, f11n, C7, 'E11b'), (f17o, f17n, AH, 'E17b')]:
        assert cur[f].count(crlf(o)) == 0, tag + ' OLD survives in r3 POST'
        once(cur[f], crlf(nw), tag + ' NEW in r3 POST')
    once(cur[C7], M3_NEW, 'm3 NEW in r3 POST')
    once(cur[C7], b'of radius less than \\(q\\), on which', 'm2 NEW in r3 POST')
    print('=== files')
    for f in PINS:
        post = cur[f]
        assert not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post), 'EOL damage ' + f
        assert not post.startswith(b'\xef\xbb\xbf')
        post.decode('utf-8')
        stem = os.path.basename(f)[:-4]
        open(os.path.join(HERE, stem + '-spliced-r3.tex'), 'wb').write(post)
        print('%s PRE %s %d B -> POST %s %d B' % (f, pk.sha1(pre[f]), len(pre[f]), pk.sha1(post), len(post)))
    print('MAKE PAYLOAD R3 PASS')


if __name__ == '__main__':
    main()
