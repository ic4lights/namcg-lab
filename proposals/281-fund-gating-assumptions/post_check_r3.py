"""Package 281 r3 - independent POST recomputation (does not import payload_kit or make_payload_r3).

Run: python post_check_r3.py
Path 1 (from the live PREs): each PRE must equal its pin and be unchanged against HEAD (git diff --quiet and
EOL-normalised `git show HEAD:<path>`); it is converted CRLF -> LF as text and the 19 edits of payload_src_r3
are applied with str.split (exactly two parts each); re-encoded LF -> CRLF.
Path 2 (from the reviewed r2 POST): the r2 spliced copies (pinned) receive only the four r3 changes, taken from
review-r2.md's fences (re-extracted here with an independent parser) and the m3 string; re-encoded.
Both paths must agree byte-for-byte with each other, with the *-spliced-r3.tex copies, and with the pins below.
Also: OLD absent / NEW once in POST for every edit; byte delta equals the sum of CRLF length differences;
no bare LF / CR, no BOM, valid UTF-8; every \\ref/\\eqref in the four POST files resolves to exactly one label
in chapters/*.tex with the POST files substituted; no label defined twice. Mechanics only.
"""
import glob
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
EXPECT = {  # path: (PRE sha1, PRE bytes, r2 POST sha1, r2 POST bytes, r3 POST sha1, r3 POST bytes)
    'chapters/ch06-entanglement-equilibrium.tex':
        ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022, 'b6ce6744a47f4d05aca3404c9f04f8b1b3073706', 25033,
         'b6ce6744a47f4d05aca3404c9f04f8b1b3073706', 25033),
    'chapters/ch07-massless-tensor.tex':
        ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725, '824f21913433c88072bbb66dee5ed28d1eaa3030', 30875,
         '29c7e4cccddd867fde7362f9345d4ddba4c6136f', 30924),
    'chapters/ch17-agenda.tex':
        ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763, '3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396,
         '3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    'chapters/appH-microscopic-proofs.tex':
        ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367, '7efb21adecb967c095e043ff8f3a09503cfed3c9', 1578634,
         'b55cca05df0c1b7143df7976fef5479ca604ca71', 1578724),
}
ORDER = [('E01', 0), ('E02', 0), ('E03', 0), ('E04', 0), ('E05', 1), ('E06', 1), ('E07', 1), ('E08', 1),
         ('E09', 1), ('E10', 1), ('E11', 1), ('E11b', 1), ('E12', 1), ('E13', 2), ('E14', 3), ('E15', 3),
         ('E16', 3), ('E17', 3), ('E17b', 3)]
REVIEW_SHA1 = 'f6bde62949002034ea954d8563e7e5e495293191'
fails = []


def ok(name, cond, detail=''):
    print(('PASS ' if cond else 'FAIL ') + name + ((' : ' + detail) if detail else ''))
    if not cond:
        fails.append(name)


def h(b):
    return hashlib.sha1(b).hexdigest()


def txt(path):
    return open(path, encoding='utf-8', newline='').read()


def enc(t):
    return t.replace('\n', '\r\n').encode('utf-8')


paths = list(EXPECT)
# ---- independent fence parser for review-r2.md (line based, not regex)
rv = open(os.path.join(HERE, 'review-r2.md'), 'rb').read()
ok('review-r2.md pin', h(rv) == REVIEW_SHA1)
lines, blocks, cur = rv.decode('utf-8').split('\n'), [], None
for ln in lines:
    if cur is None and ln == '```latex':
        cur = []
    elif cur is not None and ln == '```':
        blocks.append('\n'.join(cur)); cur = None
    elif cur is not None:
        cur.append(ln)
ok('review-r2.md has 6 latex fences', len(blocks) == 6, str(len(blocks)))
f17o, f17n, f11o, f11n, f09o, f09n = blocks
M3 = ('decoupled from the other components.', 'decoupled from the other components in the action.')
for eid, (o, n) in {'E11b': (f11o, f11n), 'E17b': (f17o, f17n)}.items():
    ok('%s payload_src_r3 == review fence' % eid,
       txt(os.path.join(HERE, 'payload_src_r3', eid + '.old.tex')) == o
       and txt(os.path.join(HERE, 'payload_src_r3', eid + '.new.tex')) == n)

# ---- path 1: live PRE + 19 edits
post1, edits = {}, {}
for idx, p in enumerate(paths):
    clean = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', p], cwd=ROOT).returncode == 0
    head = subprocess.run(['git', 'show', 'HEAD:' + p], cwd=ROOT, capture_output=True).stdout
    live = open(os.path.join(ROOT, p), 'rb').read()
    ok('%s unchanged against HEAD' % p, clean and head.replace(b'\r\n', b'\n') == live.replace(b'\r\n', b'\n'))
    ok('%s PRE pin' % p, h(live) == EXPECT[p][0] and len(live) == EXPECT[p][1])
    t = live.decode('utf-8').replace('\r\n', '\n')
    delta = 0
    for eid, i in ORDER:
        if i != idx:
            continue
        old = txt(os.path.join(HERE, 'payload_src_r3', eid + '.old.tex'))
        new = txt(os.path.join(HERE, 'payload_src_r3', eid + '.new.tex'))
        parts = t.split(old)
        ok('%s OLD once' % eid, len(parts) == 2)
        t = new.join(parts)
        delta += len(enc(new)) - len(enc(old))
        edits[eid] = (p, old, new)
    post1[p] = enc(t)
    ok('%s byte delta' % p, len(post1[p]) - len(live) == delta, '%+d' % delta)

# ---- path 2: r2 POST + the four r3 changes
post2 = {}
for p in paths:
    r2 = open(os.path.join(HERE, os.path.basename(p)[:-4] + '-spliced-r2.tex'), 'rb').read()
    ok('%s r2 POST pin' % p, h(r2) == EXPECT[p][2] and len(r2) == EXPECT[p][3])
    t = r2.decode('utf-8').replace('\r\n', '\n')
    for o, n in ([(M3[0], M3[1]), (f09o, f09n), (f11o, f11n)] if 'ch07' in p else
                 [(f17o, f17n)] if 'appH' in p else []):
        ok('%s r3 change OLD once in r2 POST: %r' % (os.path.basename(p), o[:40]), t.count(o) == 1)
        t = t.replace(o, n)
    post2[p] = enc(t)

for p in paths:
    spl = open(os.path.join(HERE, os.path.basename(p)[:-4] + '-spliced-r3.tex'), 'rb').read()
    ok('%s path1 == path2' % p, post1[p] == post2[p])
    ok('%s POST == spliced-r3 copy' % p, post1[p] == spl)
    ok('%s r3 POST pin' % p, h(post1[p]) == EXPECT[p][4] and len(post1[p]) == EXPECT[p][5],
       '%s %d' % (h(post1[p]), len(post1[p])))
    b = post1[p]
    ok('%s EOL/BOM/UTF-8' % p, not re.search(rb'(?<!\r)\n', b) and not re.search(rb'\r(?!\n)', b)
       and not b.startswith(b'\xef\xbb\xbf') and bool(b.decode('utf-8')))

ptxt = {p: post1[p].decode('utf-8').replace('\r\n', '\n') for p in paths}
for eid, (p, old, new) in edits.items():
    body = ptxt[p]
    ok('%s NEW once in POST' % eid, body.count(new) == 1)
    # E03 and E16 append to their OLD (NEW starts with OLD): there OLD must occur once, inside NEW
    ok('%s OLD absent in POST (or once, as prefix of NEW)' % eid,
       body.count(old) == 0 or (new.startswith(old) and body.count(old) == 1))
ok('m3 NEW once in ch07 POST', ptxt[paths[1]].count(M3[1]) == 1)
ok('m2 NEW once in ch07 POST', ptxt[paths[1]].count(f09n) == 1)

texts = {}
for f in glob.glob(os.path.join(ROOT, 'chapters', '*.tex')):
    rel = 'chapters/' + os.path.basename(f)
    texts[rel] = ptxt.get(rel) or open(f, 'rb').read().decode('utf-8').replace('\r\n', '\n')
defs = {}
for t in texts.values():
    for m in re.finditer(r'\\label\{([^}]*)\}', t):
        defs[m.group(1)] = defs.get(m.group(1), 0) + 1
ok('no label defined twice (POST tree)', all(v == 1 for v in defs.values()),
   str([k for k, v in defs.items() if v != 1]))
bad = [(p, m.group(1)) for p in paths for m in re.finditer(r'\\(?:eq)?ref\{([^}]*)\}', ptxt[p])
       if defs.get(m.group(1), 0) != 1]
ok('every ref in the four POST files resolves once', not bad, str(bad))
print('POST CHECK R3 ' + ('PASS' if not fails else 'FAIL %r' % fails))
sys.exit(1 if fails else 0)
