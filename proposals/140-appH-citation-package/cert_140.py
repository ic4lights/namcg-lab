# Item 140 r1 out-of-repo compile certificate.
# Run: python proposals/140-appH-citation-package/cert_140.py <scratch_dir_outside_repo>
# Builds PRE (live appH + live bib) and POST (spliced appH + spliced bib) copies with
# pdflatex, bibtex, pdflatex, pdflatex; scans logs; probes the PDF text; runs a throwaway-repo
# git diff --check with core.autocrlf=input and a positive control. Writes cert-140-r1.txt here.
import hashlib, os, re, shutil, subprocess, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..'))
S = os.path.abspath(sys.argv[1]); assert not S.lower().startswith(ROOT.lower())
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
def run(cmd, cwd, err=True):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=(subprocess.STDOUT if err else subprocess.DEVNULL))
    return r.returncode, r.stdout.decode('utf-8', 'replace')
def setup(tag, apph, bib):
    W = os.path.join(S, tag)
    if os.path.exists(W): shutil.rmtree(W)
    os.makedirs(W)
    shutil.copy2(os.path.join(ROOT, 'namcg-book7.tex'), W)
    for d in ('chapters', 'bib', 'figs', 'frontmatter'): shutil.copytree(os.path.join(ROOT, d), os.path.join(W, d))
    for p in glob.glob(os.path.join(ROOT, 'graphic-*.png')) + [os.path.join(ROOT, 'namcg-book.jpg'), os.path.join(ROOT, 'namcg-cover2.pdf')]:
        shutil.copy2(p, W)
    shutil.copyfile(apph, os.path.join(W, 'chapters', 'appH-microscopic-proofs.tex'))
    shutil.copyfile(bib, os.path.join(W, 'bib', 'namcg.bib'))
    return W
def build(W):
    rcs = []
    for cmd in (['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex'], ['bibtex', 'namcg-book7'],
                ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex'],
                ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex']):
        rc, out = run(cmd, W); rcs.append(rc)
    log = open(os.path.join(W, 'namcg-book7.log'), encoding='latin-1').read()
    blg = open(os.path.join(W, 'namcg-book7.blg'), encoding='latin-1').read()
    return rcs, log, blg
def overfull(log):
    return re.findall(r'Overfull \\hbox \(([0-9.]+)pt too wide\) (in paragraph at lines \d+--\d+|detected at line \d+)', log)
res = {}
for tag, apph, bib in (('pre', os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), os.path.join(ROOT, 'bib', 'namcg.bib')),
                       ('post', os.path.join(D, 'appH-spliced-140-r1.tex'), os.path.join(D, 'namcg-spliced-140-r1.bib'))):
    say(f'== {tag}: appH {sha(apph)}  bib {sha(bib)}')
    W = setup(tag, apph, bib); rcs, log, blg = build(W)
    und = len(re.findall(r'undefined', log, re.I)); mul = len(re.findall(r'multiply defined', log, re.I))
    bw = len(re.findall(r'Warning--', blg))
    ov = overfull(log); m = re.search(r'Output written on namcg-book7.pdf \((\d+) pages', log)
    say(f'{tag} rc (pdflatex,bibtex,pdflatex,pdflatex) = {rcs}; undefined {und}; multiply defined {mul}; bibtex Warning-- {bw}; pages {m.group(1) if m else None}')
    for w, where in ov: say(f'{tag} Overfull {w}pt {where}')
    rc, _ = run(['pdftotext', 'namcg-book7.pdf', 'out.txt'], W)
    t = open(os.path.join(W, 'out.txt'), encoding='utf-8', errors='replace').read()
    t = re.sub(r'-\n', '', t); t = re.sub(r'\s+', ' ', t)
    bbl = open(os.path.join(W, 'namcg-book7.bbl'), encoding='latin-1').read()
    res[tag] = dict(rcs=rcs, und=und, mul=mul, bw=bw, ov=ov, t=t, bbl=bbl)
P = [('NEW s1', 'presentation calculus of Kuriki and Numata ['), ('NEW s1b', 'times a noncentral chi-square variable with two degrees of freedom'),
     ('OLD s1', 'Kuriki and Numata specialised'),
     ('NEW s2', 'Zuber integral ['), ('OLD s2', 'Zuber integral 2 det'),
     ('NEW s3', 'uniqueness of the Laplace transform yields the density formula from the integral'),
     ('NEW s3b', 'Heckman density formula ['),
     ('OLD s3', 'not independently verified. For D > 3'), ('OLD s3b', 'Kostant density formula'),
     ('NEW s4', 'Exact conditional diagonal law at D = 3.'), ('OLD s4', 'Exact conditional diagonal law at D=3.'),
     ('NEW s5', 'these exact D = 3 numbers'), ('OLD s5', 'these exact D=3 numbers')]
say('PDF probes (pdftotext, hyphen-joined, whitespace-collapsed): POST | PRE')
for k, p in P:
    say(f'{k:8s} POST {res["post"]["t"].count(p)}  PRE {res["pre"]["t"].count(p)}  {p!r}')
for key in ('KurikiNumata2010', 'HarishChandra1957', 'ItzyksonZuber1980', 'DuistermaatHeckman1982', 'Heckman1982'):
    say(f'bbl \\bibitem key {key}: POST {res["post"]["bbl"].count("{" + key + "}")}  PRE {res["pre"]["bbl"].count("{" + key + "}")}')
pre_ov = set((w, x) for w, x in res['pre']['ov']); post_ov = res['post']['ov']
big = [o for o in post_ov if float(o[0]) > 2.0]
say(f'POST Overfull > 2pt: {len(big)}; POST boxes {len(post_ov)}; PRE boxes {len(pre_ov)}')
# whitespace test in a throwaway repo
import stat, time
def _rw(f, path, exc): os.chmod(path, stat.S_IWRITE); f(path)
G = os.path.join(S, 'dc140-%d' % int(time.time()))
os.makedirs(G)
def g(*a): return run(['git', '-c', 'core.autocrlf=input', '-c', 'user.name=t', '-c', 'user.email=t@t', *a], G, err=False)  # stdout only: CRLF advisories on stderr are not diff-check findings
g('init', '-q'); g('config', 'core.autocrlf', 'input')
for src, dst in ((os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'appH.tex'), (os.path.join(ROOT, 'bib', 'namcg.bib'), 'namcg.bib')):
    shutil.copyfile(src, os.path.join(G, dst))
g('add', '.'); g('commit', '-q', '-m', 'pre')
shutil.copyfile(os.path.join(D, 'appH-spliced-140-r1.tex'), os.path.join(G, 'appH.tex'))
shutil.copyfile(os.path.join(D, 'namcg-spliced-140-r1.bib'), os.path.join(G, 'namcg.bib'))
rc, out = g('diff', '--check'); n = len([l for l in out.splitlines() if l.strip()])
_, st = g('diff', '--stat')
say(f'throwaway repo (core.autocrlf=input): git diff --check rc={rc}, {n} lines; diffstat: {st.strip().splitlines()[-1] if st.strip() else ""}')
with open(os.path.join(G, 'namcg.bib'), 'ab') as f: f.write(b'x \r\n')
rc2, out2 = g('diff', '--check')
say(f'positive control (POST bib + appended "x \\r\\n"): rc={rc2}, {out2.strip().splitlines()[0] if out2.strip() else "SILENT"}')
shutil.copyfile(os.path.join(D, 'namcg-spliced-140-r1.bib'), os.path.join(G, 'namcg.bib'))
rc3, _ = g('diff', '--check'); say(f'restore POST: rc={rc3}')
ok = (res['post']['rcs'] == [0, 0, 0, 0] and res['post']['und'] == 0 and res['post']['mul'] == 0 and not big and rc == 0 and rc2 != 0 and rc3 == 0
      and res['post']['bw'] == res['pre']['bw'])
say('CERT', 'PASS' if ok else 'FAIL')
open(os.path.join(D, 'cert-140-r1.txt'), 'w', encoding='ascii', newline='\n').write('\n'.join(lines) + '\n')
