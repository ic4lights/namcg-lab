"""Package 281 r4 - independent POST recomputation (does not import payload_kit or make_payload_r4).

Run: python post_check_r4.py
Path 1 (from the live PREs): every manifest entry in scratch/gk281/manifest-sha1.txt equals the live file; each
of the four PREs equals its pin and is unchanged against HEAD; it is converted CRLF -> LF as text and the 24 edits
of payload_src_r4 are applied with str.split (exactly two parts each); re-encoded LF -> CRLF.
Path 2 (from the r3 POST): the pinned *-spliced-r3.tex copies receive (a) for each edit whose NEW changed between
payload_src_r3 and payload_src_r4, the whole r3 NEW replaced by the r4 NEW, and (b) the five new edits E18-E22.
Both paths must agree byte-for-byte with each other, with the *-spliced-r4.tex copies and with the pins below.
Also: OLD absent / NEW once in POST for every edit; byte delta equals the sum of CRLF length differences;
no bare LF / CR, no BOM, valid UTF-8; every \\ref/\\eqref in the four POST files resolves to exactly one label
in chapters/*.tex with the POST files substituted; no label defined twice; the new edits add no label.
Mechanics only.
"""
import glob
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
EXPECT = {  # path: (PRE sha1, PRE bytes, r3 POST sha1, r3 POST bytes, r4 POST sha1, r4 POST bytes)
    'chapters/ch06-entanglement-equilibrium.tex':
        ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022, 'b6ce6744a47f4d05aca3404c9f04f8b1b3073706', 25033,
         '57ec752020f5bde1850c6d49cc81eeec11dd7458', 25292),
    'chapters/ch07-massless-tensor.tex':
        ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725, '29c7e4cccddd867fde7362f9345d4ddba4c6136f', 30924,
         '2cb278563390ee1b80d4188b259c6f7db731bd8c', 31241),
    'chapters/ch17-agenda.tex':
        ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763, '3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396,
         '3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    'chapters/appH-microscopic-proofs.tex':
        ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367, 'b55cca05df0c1b7143df7976fef5479ca604ca71', 1578724,
         '0466aa29afde5b2609222458723229d7d1b9bd2a', 1579262),
}
FILE_OF = {}
for e in ['E01', 'E02', 'E03', 'E04', 'E22']:
    FILE_OF[e] = 0
for e in ['E05', 'E06', 'E07', 'E08', 'E09', 'E10', 'E11', 'E11b', 'E12']:
    FILE_OF[e] = 1
FILE_OF['E13'] = 2
for e in ['E14', 'E15', 'E16', 'E17', 'E17b', 'E18', 'E19', 'E20', 'E21']:
    FILE_OF[e] = 3
NEW_IDS = ['E18', 'E19', 'E20', 'E21', 'E22']
MANIFEST_SHA1 = '0d644f7352ef8020aa447a423d332d01349c4480'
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
src3 = os.path.join(HERE, 'payload_src_r3')
src4 = os.path.join(HERE, 'payload_src_r4')
ids4 = sorted({f.split('.')[0] for f in os.listdir(src4)})
ok('payload_src_r4 holds the 24 edits', ids4 == sorted(FILE_OF), str(ids4))

# ---- manifest vs live tree
man = open(os.path.join(ROOT, 'scratch', 'gk281', 'manifest-sha1.txt'), 'rb').read()
ok('manifest pin', h(man) == MANIFEST_SHA1)
bad = []
for ln in man.decode('utf-8').splitlines():
    p = ln.split()
    if len(p) >= 3:
        b = open(os.path.join(ROOT, p[1]), 'rb').read()
        if h(b) != p[0] or len(b) != int(p[2]):
            bad.append(p[1])
ok('live tree equals manifest (31 entries)', not bad, str(bad))

# ---- path 1: live PRE + 24 edits
post1, edits = {}, {}
for idx, p in enumerate(paths):
    clean = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', p], cwd=ROOT).returncode == 0
    head = subprocess.run(['git', 'show', 'HEAD:' + p], cwd=ROOT, capture_output=True).stdout
    live = open(os.path.join(ROOT, p), 'rb').read()
    ok('%s unchanged against HEAD' % p, clean and head.replace(b'\r\n', b'\n') == live.replace(b'\r\n', b'\n'))
    ok('%s PRE pin' % p, h(live) == EXPECT[p][0] and len(live) == EXPECT[p][1])
    t = live.decode('utf-8').replace('\r\n', '\n')
    delta = 0
    for eid in sorted(e for e in FILE_OF if FILE_OF[e] == idx):
        old = txt(os.path.join(src4, eid + '.old.tex'))
        new = txt(os.path.join(src4, eid + '.new.tex'))
        ok('%s source LF/no BOM' % eid, '\r' not in old + new and not new.startswith('\ufeff'))
        parts = t.split(old)
        ok('%s OLD once (path 1)' % eid, len(parts) == 2)
        t = new.join(parts)
        delta += len(enc(new)) - len(enc(old))
        edits[eid] = (p, old, new)
    post1[p] = enc(t)
    ok('%s byte delta' % p, len(post1[p]) - len(live) == delta, '%+d' % delta)

# ---- path 2: r3 POST + r4 deltas
post2 = {}
for idx, p in enumerate(paths):
    r3 = open(os.path.join(HERE, os.path.basename(p)[:-4] + '-spliced-r3.tex'), 'rb').read()
    ok('%s r3 POST pin' % p, h(r3) == EXPECT[p][2] and len(r3) == EXPECT[p][3])
    t = r3.decode('utf-8').replace('\r\n', '\n')
    for eid in sorted(e for e in FILE_OF if FILE_OF[e] == idx):
        if eid in NEW_IDS:
            o, n = txt(os.path.join(src4, eid + '.old.tex')), txt(os.path.join(src4, eid + '.new.tex'))
        else:
            ok('%s OLD unchanged r3 -> r4' % eid, txt(os.path.join(src3, eid + '.old.tex'))
               == txt(os.path.join(src4, eid + '.old.tex')))
            o, n = txt(os.path.join(src3, eid + '.new.tex')), txt(os.path.join(src4, eid + '.new.tex'))
            if o == n:
                continue
        ok('%s r3-side text once in r3 POST (path 2)' % eid, t.count(o) == 1)
        t = t.replace(o, n)
    post2[p] = enc(t)

for p in paths:
    spl = open(os.path.join(HERE, os.path.basename(p)[:-4] + '-spliced-r4.tex'), 'rb').read()
    ok('%s path1 == path2' % p, post1[p] == post2[p])
    ok('%s POST == spliced-r4 copy' % p, post1[p] == spl)
    ok('%s r4 POST pin' % p, h(post1[p]) == EXPECT[p][4] and len(post1[p]) == EXPECT[p][5],
       '%s %d' % (h(post1[p]), len(post1[p])))
    b = post1[p]
    ok('%s EOL/BOM/UTF-8' % p, not re.search(rb'(?<!\r)\n', b) and not re.search(rb'\r(?!\n)', b)
       and not b.startswith(b'\xef\xbb\xbf') and bool(b.decode('utf-8')))

ptxt = {p: post1[p].decode('utf-8').replace('\r\n', '\n') for p in paths}
for eid, (p, old, new) in sorted(edits.items()):
    body = ptxt[p]
    ok('%s NEW once in POST' % eid, body.count(new) == 1)
    ok('%s OLD absent in POST (or once, as prefix of NEW)' % eid,
       body.count(old) == 0 or (new.startswith(old) and body.count(old) == 1))
for eid in NEW_IDS:
    p, old, new = edits[eid]
    ok('%s adds no label' % eid, re.findall(r'\\label\{', new) == re.findall(r'\\label\{', old) == [])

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
print('POST CHECK R4 ' + ('PASS' if not fails else 'FAIL %r' % fails))
sys.exit(1 if fails else 0)
