"""Out-of-repo compile certificate for package 315 r2.

    python -I proposals/315-a-tree-four-leg-reflected-form/cert_r2.py [keep]

Builds a throwaway copy of the manuscript outside the repository (scripts/payload_kit.py
compile_cert: pdflatex; bibtex; pdflatex; pdflatex), first with chapters/appH-microscopic-proofs.tex
untouched (PRE baseline) and then with the spliced payload (POST), and reports
(a) the Overfull \\hbox census PRE vs POST -- the right margin is the thing under test, because the
corrected disconnected-accounting clause is longer than the r1 clause it replaces,
(b) undefined references / citations and multiply-defined labels,
(c) rendered-text probes of the new wording,
(d) the throwaway-repository git diff --check control.
Nothing is written inside the repository; with `keep` the scratch tree is left for inspection and
must then be removed by hand.
"""
import os
import re
import shutil
import sys
import time

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/315-a-tree-four-leg-reflected-form'
APPH = 'chapters/appH-microscopic-proofs.tex'
SCRATCH = os.path.join(os.environ.get('TEMP', '/tmp'), 'namcg-315-r2-scratch')
KEEP = 'keep' in sys.argv
probes = ['exact reduction; not closure',
          'the six choices of the pair',
          'which is not zero',
          'checked by exact enumeration of the Wick pairings',
          'do not restrict the four legs']

spliced = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
print('payload source sha1 %s' % pk.sha1(open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()))
print('spliced file  sha1 %s  %d B' % (pk.sha1(spliced), len(spliced)))
print('scratch: %s (outside the repository: %s)'
      % (SCRATCH, not os.path.normcase(SCRATCH).startswith(os.path.normcase(pk.ROOT))))

if os.path.exists(SCRATCH):
    shutil.rmtree(SCRATCH, onerror=pk._onerr)


def census(tag, replacements):
    ok, lines = pk.compile_cert(SCRATCH, replacements, probes=(), fail_pt=2.0, tag=tag, keep=True)
    log = os.path.join(SCRATCH, tag + '-src', 'namcg-book7.log')
    txt = open(log, 'rb').read().decode('latin-1') if os.path.exists(log) else ''
    boxes = re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*\(lines: [^)]*\)\[\s*(\d+)\]', txt)
    allb = [(float(m.group(1)), m.group(2)) for m in
            re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)(?:.*?\n)*?\[\s*(\d+)\]', txt)]
    print('%s CERT %s' % (tag, 'PASS' if ok else 'FAIL'))
    for l in lines:
        print('  %s: %s' % (tag, l))
    print('%s overfull census: %d boxes, page-sorted %s' % (tag, len(allb), sorted(allb)))
    return ok, lines, allb


t0 = time.time()
okA, la, allA = census('pre315', {})
print('PRE build %.1f s' % (time.time() - t0))
t0 = time.time()
okB, lb, allB = census('post315', {APPH: spliced})
print('POST build %.1f s' % (time.time() - t0))

print('--- right-margin comparison (threshold 2.0pt) ---')
print('Overfull boxes PRE  %d, >2pt %d' % (len(allA), len([x for x in allA if x[0] > 2.0])))
print('Overfull boxes POST %d, >2pt %d' % (len(allB), len([x for x in allB if x[0] > 2.0])))
print('added >2pt boxes: %s' % ([x for x in allB if x[0] > 2.0 and x not in allA],))

# rendered-text probes against the POST pdf
pdftotext = shutil.which('pdftotext')
pdf = os.path.join(SCRATCH, 'post315-src', 'namcg-book7.pdf')
if pdftotext and os.path.exists(pdf):
    import subprocess
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'],
                         capture_output=True).stdout.decode('utf-8', 'replace')
    flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
    for pr in probes:
        print('probe %r: %d' % (pr, flat.count(pr)))
else:
    print('probes SKIPPED (pdftotext=%s, pdf=%s)' % (bool(pdftotext), os.path.exists(pdf)))

verdict = okA and okB
print('CERT-R2 ' + ('PASS' if verdict else 'FAIL'))
if not KEEP:
    for d in ('pre315-src', 'pre315-git', 'post315-src', 'post315-git'):
        p = os.path.join(SCRATCH, d)
        if os.path.exists(p):
            shutil.rmtree(p, onerror=pk._onerr)
    print('scratch trees removed: %s' % (not os.path.exists(os.path.join(SCRATCH, 'post315-src')),))
sys.exit(0 if verdict else 1)