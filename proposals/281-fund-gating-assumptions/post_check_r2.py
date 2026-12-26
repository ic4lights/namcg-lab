"""Package 281 r2 - independent POST recomputation (does not import payload_kit or make_payload_r2).

Run: python post_check_r2.py
PRE is the working-tree file, which must be unchanged against HEAD (git diff --quiet, and EOL-normalised
bytes of `git show HEAD:<path>` equal), so that an intervening integration is caught. Each file is converted CRLF -> LF as text, every edit is applied with
str.split on the LF OLD (exactly two parts required), the result is re-encoded LF -> CRLF, and its sha1 and
length must equal the spliced copy written by make_payload_r2.py and the expected values below. Also:
every OLD absent and every NEW present exactly once in POST; byte delta equals the sum of CRLF length
differences; no bare LF / CR, no BOM, valid UTF-8; every \\ref/\\eqref target in the four POST files is
defined exactly once across chapters/*.tex with the POST files substituted; no label defined twice.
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
EXPECT = {  # path: (PRE sha1, PRE bytes, POST sha1, POST bytes)
    'chapters/ch06-entanglement-equilibrium.tex':
        ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022, 'b6ce6744a47f4d05aca3404c9f04f8b1b3073706', 25033),
    'chapters/ch07-massless-tensor.tex':
        ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725, '824f21913433c88072bbb66dee5ed28d1eaa3030', 30875),
    'chapters/ch17-agenda.tex':
        ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763, '3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    'chapters/appH-microscopic-proofs.tex':
        ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367, '7efb21adecb967c095e043ff8f3a09503cfed3c9', 1578634),
}
FILE_OF = {'E01': 0, 'E02': 0, 'E03': 0, 'E04': 0, 'E05': 1, 'E06': 1, 'E07': 1, 'E08': 1, 'E09': 1,
           'E10': 1, 'E11': 1, 'E12': 1, 'E13': 2, 'E14': 3, 'E15': 3, 'E16': 3, 'E17': 3}
fails = []


def ok(name, cond, detail=''):
    print(('PASS ' if cond else 'FAIL ') + name + ((' : ' + detail) if detail else ''))
    if not cond:
        fails.append(name)


paths = list(EXPECT)
post_txt = {}
for idx, p in enumerate(paths):
    # the repository stores these files with EOL conversion, so HEAD equality is tested with git itself
    clean = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', p], cwd=ROOT).returncode == 0
    head = subprocess.run(['git', 'show', 'HEAD:' + p], cwd=ROOT, capture_output=True).stdout
    live = open(os.path.join(ROOT, p), 'rb').read()
    ok('%s unchanged against HEAD (git diff --quiet; EOL-normalised bytes equal)' % p,
       clean and head.replace(b'\r\n', b'\n') == live.replace(b'\r\n', b'\n'))
    ok('%s PRE pin' % p, hashlib.sha1(live).hexdigest() == EXPECT[p][0] and len(live) == EXPECT[p][1])
    t = live.decode('utf-8').replace('\r\n', '\n')
    delta = 0
    for eid in sorted(e for e, i in FILE_OF.items() if i == idx):
        old = open(os.path.join(HERE, 'payload_src_r2', eid + '.old.tex'), encoding='utf-8', newline='').read()
        new = open(os.path.join(HERE, 'payload_src_r2', eid + '.new.tex'), encoding='utf-8', newline='').read()
        parts = t.split(old)
        ok('%s OLD once' % eid, len(parts) == 2)
        t = new.join(parts)
        delta += len(new.replace('\n', '\r\n').encode()) - len(old.replace('\n', '\r\n').encode())
        post_txt.setdefault(eid, (idx, old, new))
    post = t.replace('\n', '\r\n').encode('utf-8')
    spliced = open(os.path.join(HERE, os.path.basename(p)[:-4] + '-spliced-r2.tex'), 'rb').read()
    ok('%s POST == spliced copy' % p, post == spliced)
    ok('%s POST pin' % p, hashlib.sha1(post).hexdigest() == EXPECT[p][2] and len(post) == EXPECT[p][3],
       '%s %d' % (hashlib.sha1(post).hexdigest(), len(post)))
    ok('%s byte delta' % p, len(post) - len(live) == delta, '%+d' % delta)
    ok('%s EOL/BOM' % p, not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post)
       and not post.startswith(b'\xef\xbb\xbf'))
    post_txt[p] = post.decode('utf-8').replace('\r\n', '\n')

for eid, (idx, old, new) in [(k, v) for k, v in post_txt.items() if k.startswith('E')]:
    body = post_txt[paths[idx]]
    ok('%s NEW once in POST' % eid, body.count(new) == 1)
    ok('%s OLD absent in POST' % eid, body.count(old) == 0 or new.startswith(old) and body.count(old) == 1)

texts = {}
for f in glob.glob(os.path.join(ROOT, 'chapters', '*.tex')):
    rel = 'chapters/' + os.path.basename(f)
    texts[rel] = post_txt.get(rel) or open(f, 'rb').read().decode('utf-8').replace('\r\n', '\n')
defs = {}
for t in texts.values():
    for m in re.finditer(r'\\label\{([^}]*)\}', t):
        defs[m.group(1)] = defs.get(m.group(1), 0) + 1
ok('no label defined twice (POST tree)', all(v == 1 for v in defs.values()),
   str([k for k, v in defs.items() if v != 1]))
bad = []
for p in paths:
    for m in re.finditer(r'\\(?:eq)?ref\{([^}]*)\}', post_txt[p]):
        if defs.get(m.group(1), 0) != 1:
            bad.append((p, m.group(1)))
ok('every ref in the four POST files resolves once', not bad, str(bad))
print('POST CHECK R2 ' + ('PASS' if not fails else 'FAIL %r' % fails))
sys.exit(1 if fails else 0)
