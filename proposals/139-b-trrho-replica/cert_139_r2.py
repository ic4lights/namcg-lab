#!/usr/bin/env python
"""Out-of-repo compile certificate and build_check-form whitespace check for item 139 r2.

Run from the repo root:  python proposals/139-b-trrho-replica/cert_139.py <scratch_dir>
Copies the manuscript sources to <scratch_dir>/c139 (outside the repository), replaces appH and the bib by the
spliced files of this folder, runs pdflatex/bibtex/pdflatex/pdflatex, scans the log, probes the PDF text, runs
git diff --check in a throwaway repository with core.autocrlf=input, and deletes both scratch trees.
"""
import hashlib, os, re, shutil, stat, subprocess, sys

def _onerr(func, path, exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SCR = os.path.abspath(sys.argv[1])
assert not SCR.lower().startswith(ROOT.lower()), 'scratch dir must be outside the repository'
sha1 = lambda b: hashlib.sha1(b).hexdigest()
D = os.path.join(SCR, 'c139')
G = os.path.join(SCR, 'dc139')
for d in (D, G):
    if os.path.exists(d):
        shutil.rmtree(d, onerror=_onerr)
os.makedirs(D)
for f in ['namcg-book7.tex', 'namcg-book.jpg', 'namcg-cover2.pdf'] + [x for x in os.listdir(ROOT) if x.startswith('graphic-') and x.endswith('.png')]:
    if os.path.exists(os.path.join(ROOT, f)):
        shutil.copy2(os.path.join(ROOT, f), D)
for sub in ['chapters', 'bib', 'figs', 'frontmatter']:
    if os.path.isdir(os.path.join(ROOT, sub)):
        shutil.copytree(os.path.join(ROOT, sub), os.path.join(D, sub))
post = open(os.path.join(HERE, 'appH-spliced-139-r2.tex'), 'rb').read()
bibpost = open(os.path.join(HERE, 'namcg-spliced-139-r2.bib'), 'rb').read()
open(os.path.join(D, 'chapters', 'appH-microscopic-proofs.tex'), 'wb').write(post)
open(os.path.join(D, 'bib', 'namcg.bib'), 'wb').write(bibpost)
print('Item 139 r2 out-of-repo compile certificate')
print('dir: session scratchpad c139 (copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphic-*.png, namcg-book.jpg, namcg-cover2.pdf)')
print('%s chapters/appH-microscopic-proofs.tex (%d B)' % (sha1(post), len(post)))
print('%s bib/namcg.bib (%d B)' % (sha1(bibpost), len(bibpost)))
run = lambda cmd: subprocess.run(cmd, cwd=D, capture_output=True, text=True, errors='replace')
rcs = []
for cmd in (['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex'], ['bibtex', 'namcg-book7'],
            ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex'],
            ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex']):
    rcs.append(run(cmd).returncode)
print('sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=%s' % rcs)
log = open(os.path.join(D, 'namcg-book7.log'), 'rb').read().decode('latin-1')
blg = open(os.path.join(D, 'namcg-book7.blg'), 'rb').read().decode('latin-1')
ucit = len(re.findall(r"Citation `.*' on page .* undefined", log))
uref = len(re.findall(r"Reference `.*' on page .* undefined", log))
mult = len(re.findall(r'multiply[- ]defined', log))
print('undefined citations: %d, undefined references: %d, multiply defined: %d, "There were undefined": %d'
      % (ucit, uref, mult, log.count('There were undefined')))
print('bibtex Warning--: %d' % blg.count('Warning--'))
lines = log.splitlines()
boxes = []
for l in lines:
    m = re.search(r'Overfull \\hbox \(([\d.]+)pt too wide\) .*?lines (\d+)--(\d+)', l)
    if m:
        boxes.append((float(m.group(1)), int(m.group(2)), int(m.group(3)), l.strip()))
for b in boxes:
    print('Overfull %.3fpt lines %d--%d' % b[:3])
big = [b for b in boxes if b[0] > 2.0]
print('Overfull > 2pt: %d ; boxes total %d' % (len(big), len(boxes)))
m = re.search(r'Output written on .*?\((\d+) pages, (\d+) bytes\)', log)
print('Output written: %s pages, %s bytes' % (m.group(1), m.group(2)) if m else 'NO OUTPUT')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'], capture_output=True).stdout.decode('utf-8', 'replace')
flat = re.sub(r'-\s*\n\s*', '', txt)
flat = re.sub(r'\s+', ' ', flat)
probes = ['trace of the constant', 'Selected coordinate matrix', 'the flat-cone term without the tip term',
          'no bound state and no zero-energy resonance', 'Bisognano', 'no unitary S-matrix',
          'Problem B remains open and PROGRAMME CONDITIONAL', 'Nearest published statements and the reduced-action charge mechanism',
          'Gomis', '??',
          'in each of its n columns', 'realises (Tr', 'is absent from this value', 'decrease at rates consistent with',
          'Within these checks each twisted sector', 'the conditions of the paragraph on fermion replica gluing',
          'without sources', 'at most on the first n states', 'perturbatively unitary', 'differs from it by', 'with multiplicity n. This requires']
for pr in probes:
    print('probe %r: %d' % (pr, flat.count(pr)))
# build_check-form whitespace check in a throwaway repo
os.makedirs(G)
g = lambda *a: subprocess.run(['git'] + list(a), cwd=G, capture_output=True, text=True)
g('init', '-q'); g('config', 'core.autocrlf', 'input'); g('config', 'user.email', 'x@y'); g('config', 'user.name', 'x')
pre = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
bibpre = open(os.path.join(ROOT, 'bib', 'namcg.bib'), 'rb').read()
open(os.path.join(G, 'appH.tex'), 'wb').write(pre)
open(os.path.join(G, 'namcg.bib'), 'wb').write(bibpre)
g('add', '.'); g('commit', '-qm', 'pre')
open(os.path.join(G, 'appH.tex'), 'wb').write(post)
open(os.path.join(G, 'namcg.bib'), 'wb').write(bibpost)
r = g('diff', '--check')
print('throwaway repo (core.autocrlf=input): git diff --check rc=%d, %d lines' % (r.returncode, len(r.stdout.splitlines())))
# control: a trailing space in the payload must make it fail
bad = post.replace(b'Selected coordinate matrix.}', b'Selected coordinate matrix.} \r\nX', 1)
open(os.path.join(G, 'appH.tex'), 'wb').write(bad)
r2 = g('diff', '--check')
print('control (trailing space injected): git diff --check rc=%d, first line %r' % (r2.returncode, (r2.stdout.splitlines() or [''])[0]))
shutil.rmtree(D, onerror=_onerr)
shutil.rmtree(G, onerror=_onerr)
print('scratch trees removed: %s' % (not os.path.exists(D) and not os.path.exists(G)))
