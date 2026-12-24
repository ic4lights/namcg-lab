"""Item 272 r1 generator (run from the repo root):

    python proposals/272-ch07-Top-FP-full-theory/make_payload_r1.py

Applies the three replace-once edits of edits_r1.txt (E1, E2: ch07; E3: appH) to the live, pinned PREs.
Kit guards + every kit positive control on each NEW fragment; extra guards with their own controls:
html-entity, backslash survival (escape_survival src vs payload), label-multiset preservation (E2 moves the
eq:Top-FP / eq:Top-improved labels, creates none), OLD-count == 1 in PRE and NEW-count == 1 in POST.
Writes ch07-massless-tensor-spliced-r1.tex and appH-microscopic-proofs-spliced-r1.tex in this folder.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/272-ch07-Top-FP-full-theory'
F7 = 'chapters/ch07-massless-tensor.tex'
FH = 'chapters/appH-microscopic-proofs.tex'
PINS = {F7: ('0f94c11d25654e6c1f33da7a9be830f8cb9f31bb', 27976),
        FH: ('c1a420e0758fbd852f11d827b71462e728be3045', 1529435)}
HTML_ENTITY = rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9A-Fa-f]+);'
OUT = {F7: 'ch07-massless-tensor-spliced-r1.tex', FH: 'appH-microscopic-proofs-spliced-r1.tex'}


def parse(src):
    return [(m.group(1), m.group(2), m.group(3)) for m in
            re.finditer(r'@@@ FILE (\S+)\n@@@ OLD\n(.*?)\n@@@ NEW\n(.*?)\n@@@ END', src, re.S)]


def crlf(s):
    b = s.encode('utf-8')
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


src_raw = open(os.path.join(HERE, 'edits_r1.txt'), 'rb').read()
src = src_raw.decode('utf-8')
assert '\r' not in src
blocks = parse(src)
assert len(blocks) == 3 and src.count('@@@ FILE') == 3
assert [b[0] for b in blocks] == [F7, F7, FH]

pre = {f: pk.read(f, sha1=s, length=n) for f, (s, n) in PINS.items()}
for f in pre:
    print('PRE %s %s %d B' % (f, pk.sha1(pre[f]), len(pre[f])))
labels = pk.chapter_labels()


def extra_guards(new_b, old_b, new_src):
    bad = []
    if re.search(HTML_ENTITY, new_b): bad.append('html-entity')
    if pk.escape_survival(new_src.encode('utf-8'), new_b): bad.append('backslash-survival')
    if sorted(re.findall(rb'\\label\{[^}]*\}', new_b)) != sorted(re.findall(rb'\\label\{[^}]*\}', old_b)):
        bad.append('label-multiset')
    return bad


post = dict(pre)
for k, (f, old, new) in enumerate(blocks, 1):
    ob, nb = crlf(old), crlf(new)
    print('--- E%d %s  OLD %d B, NEW %d B' % (k, f, len(ob), len(nb)))
    print('OLD count in PRE: %d' % pre[f].count(ob))
    assert pre[f].count(ob) == 1
    cfg = pk.GuardConfig(start=None, labels=labels, allow_new_labels=True,
                         cite_keys=pk.bib_keys(open('bib/namcg.bib', 'rb').read()))
    pk.check_payload(nb + b'\r\n', cfg)  # fragment + its line end (E3 is one line; keeps bare-lf control live)
    bad = extra_guards(nb, ob, new)
    print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
    assert not bad
    ctrls = {'html-entity': nb + b' &amp; ',
             'backslash-survival': nb.replace(b'\\mu', b'\r\nu', 1) if b'\\mu' in nb else nb.replace(b'\\', b'', 1),
             'label-multiset': nb + b'\\label{kit-x}'}
    for name, mut in ctrls.items():
        fired = name in extra_guards(mut, ob, new)
        print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
        assert fired
    post[f] = pk.replace_once(post[f], ob, nb)
    assert post[f].count(nb) == 1

for f in post:
    d = post[f]
    assert b'\n' not in d.replace(b'\r\n', b'') and b'\r' not in d.replace(b'\r\n', b''), 'EOL'
    assert not d.startswith(b'\xef\xbb\xbf')
    labs = re.findall(rb'\\label\{([^}]*)\}', d)
    assert sorted(labs) == sorted(re.findall(rb'\\label\{([^}]*)\}', pre[f])), 'label set changed'
    open(os.path.join(HERE, OUT[f]), 'wb').write(d)
    print('POST %s %s %d B (delta %+d)  CRLF-only, no BOM, labels unchanged' % (f, pk.sha1(d), len(d), len(d) - len(pre[f])))
for k, (f, old, new) in enumerate(blocks, 1):
    print('E%d PRE line %d' % (k, pk.line_of(pre[f], pre[f].index(crlf(old)))))
print('GENERATOR OK')
