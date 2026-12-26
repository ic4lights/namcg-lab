"""Package 281 r2 - consistency-sweep extractor (mechanics only).

Lists every \\ref/\\eqref use of the swept labels in chapters/*.tex with file, line and a context window
(sentence-ish, +-W chars), numbered, so that each use can be classified in proposal-r2.md.
Run: python sweep_281.py [W]  > sweep-r2.txt
"""
import glob, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LABELS = ['ass:EE', 'def:allowed', 'def:rhoD', 'lem:arbitrary', 'prop:mT-onshell', 'eq:ward', 'eq:Top-norm']
W = int(sys.argv[1]) if len(sys.argv) > 1 else 300
n = 0
tot = {l: 0 for l in LABELS}
for p in sorted(glob.glob(os.path.join(ROOT, 'chapters', '*.tex'))):
    t = open(p, 'rb').read().decode('utf-8').replace('\r\n', '\n')
    for m in re.finditer(r'\\(?:eq)?ref\{(' + '|'.join(re.escape(l) for l in LABELS) + r')\}', t):
        n += 1
        tot[m.group(1)] += 1
        a, b = max(0, m.start() - W), min(len(t), m.end() + W)
        ln = t[:m.start()].count('\n') + 1
        ctx = t[a:b].replace('\n', ' ')
        print('#%03d %s L%d %s\n    ...%s...\n' % (n, os.path.basename(p), ln, m.group(1), ctx))
print('TOTAL', n, tot)
