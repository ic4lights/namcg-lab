r"""Item 181 r1 generator checks (run from the repo root):
    python proposals/181-appF-Tent-sign-and-followups/make181.py
1. kit payload guards on every NEW block (+ every positive control must FIRE);
2. raw-string / backslash survival: every OLD/NEW literal in edits181_r1_data.py is an r-string whose source
   text equals its value; positive control: the non-raw reading of the N1 NEW block differs (\f -> formfeed);
   plus kit escape_survival between the LF source and the CRLF payload;
3. every \ref/\eqref/\cite in the POST files resolves (labels over the whole POST chapter set, bib keys);
   positive control: an injected unknown label is detected;
4. status vocabulary counts unchanged PRE -> POST in every edited file; positive control: an injected
   status token is detected;
5. spliced files on disk equal the recomputed POST bytes."""
import ast
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, HERE)
import payload_kit as pk  # noqa: E402
import edit181_r1 as ed  # noqa: E402

pre, post, news = ed.build(write=False, verbose=False)

# ---- 2. raw-string survival
src = open(os.path.join(HERE, 'edits181_r1_data.py'), 'r', encoding='ascii').read()
tree = ast.parse(src)
nodes = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and '\\' in n.value]
assert nodes, 'no backslash literals found'
for n in nodes:
    seg = ast.get_source_segment(src, n)
    assert seg.startswith('r"""') or seg.startswith("r'") or seg.startswith('r"'), 'non-raw literal: ' + seg[:40]
    q = 4 if seg.startswith('r"""') else 2
    assert seg[q:-(q - 1)] == n.value, 'raw literal source != value'
print('RAW-STRING literals checked: %d (all raw, source == value)' % len(nodes))
n1new = [n for n in nodes if '\\delta S_{\\mathrm{ent}}[g]' in n.value][0]
seg = ast.get_source_segment(src, n1new)
nonraw = ast.literal_eval(seg[1:])
assert nonraw != n1new.value and '\x0c' in nonraw
print('CTRL-FIRED raw-string (non-raw reading of N1 NEW corrupts \\frac -> formfeed)')

# ---- 1. kit guards per NEW block
labels = set()
for dp, _, fs in os.walk(os.path.join(ROOT, 'chapters')):
    for f in fs:
        if f.endswith('.tex'):
            rel = os.path.relpath(os.path.join(dp, f), ROOT).replace('\\', '/')
            data = post.get(rel) or open(os.path.join(dp, f), 'rb').read()
            labels.update(re.findall(rb'\\label\{([^}]*)\}', data))
bib = open(os.path.join(ROOT, 'bib', 'namcg.bib'), 'rb').read()
keys = pk.bib_keys(bib)
from edits181_r1_data import EDITS  # noqa: E402
for rel, tag, old, new in EDITS:
    w = ed.crlf(new)
    print('--- %s (%s)' % (tag, rel))
    cfg = pk.GuardConfig(start=None, closer=None, labels=set(labels), cite_keys=set(keys))
    pk.check_payload(w, cfg)
    diff = pk.escape_survival(new.encode('ascii'), w)
    assert not diff, diff
    print('escape_survival: CLEAN')

# ---- 3. reference resolution over POST files
def unresolved(data):
    bad = [l for l in re.findall(rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}', data) if l not in labels]
    for grp in re.findall(rb'\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]*)\}', data):
        bad += [k.strip() for k in grp.split(b',') if k.strip() not in keys]
    return bad


for rel, data in post.items():
    assert not unresolved(data), (rel, unresolved(data))
assert unresolved(post['chapters/appF-field-equation.tex'] + rb'\ref{no-such-label-181}') == [b'no-such-label-181']
assert unresolved(post['chapters/appD-empirical.tex'] + rb'\cite{NoSuchKey181}') == [b'NoSuchKey181']
print(r'REFS/CITES resolved in all POST files; CTRL-FIRED injected unknown \ref and \cite detected')
for need in [b'eq:Tent-var', b'thm:conservation', b'ch:conservation', b'eq:T-def', b'app:status']:
    assert need in labels
    assert sum(len(re.findall(rb'\\label\{' + re.escape(need) + rb'\}',
                              post.get(r) or open(os.path.join(ROOT, r), 'rb').read()))
               for r in ['chapters/' + f for f in os.listdir(os.path.join(ROOT, 'chapters')) if f.endswith('.tex')]) == 1
print('LABELS used by the payloads defined exactly once: eq:Tent-var thm:conservation ch:conservation eq:T-def app:status')
assert b'McGaugh2016' in keys
print('CITE McGaugh2016 present in bib/namcg.bib')

# ---- 4. status vocabulary
VOCAB = [rb'\bOPEN\b', rb'CRITICAL PATH', rb'PROGRAMME[ -]CONDITIONAL', rb'\bCLOSED\b', rb'\bOPTIONAL\b',
         rb'\bSOLVED\b', rb'\bDERIVED\b', rb'\bopen\b', rb'\bclosed\b', rb'\bsolved\b', rb'\bderived\b']


def vocab(b):
    return [len(re.findall(v, b)) for v in VOCAB]


for rel in pre:
    a, b = vocab(pre[rel]), vocab(post[rel])
    assert a == b, 'status vocabulary changed in %s: %r -> %r' % (rel, a, b)
assert vocab(post['chapters/ch16-falsifiers.tex'] + b' OPEN ') != vocab(post['chapters/ch16-falsifiers.tex'])
print('STATUS vocabulary counts unchanged PRE->POST in all %d files; CTRL-FIRED injected OPEN detected' % len(pre))

# ---- 5. spliced files
for rel in post:
    disk = open(ed.spliced_name(rel), 'rb').read()
    assert disk == post[rel], 'spliced file differs: ' + rel
    print('SPLICED %s sha1 %s %d B' % (os.path.basename(ed.spliced_name(rel)), pk.sha1(disk), len(disk)))
print('MAKE181 OK')
