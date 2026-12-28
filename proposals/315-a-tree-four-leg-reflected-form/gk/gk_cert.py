"""Gatekeeper independent out-of-repo compile certificate for package 315 r2.
Builds PRE (unmodified) and POST (my own spliced bytes) trees outside the repo,
compiles each, and compares the Overfull \\hbox census. Writes nothing in the repo.
"""
import os, re, shutil, subprocess, sys, hashlib

REPO = r'C:\Users\redgi\Projects\namcg-lab@gpu'
SCRATCH = os.path.join(os.environ['TEMP'], 'gk315r2')
APPH = r'chapters\appH-microscopic-proofs.tex'

spliced = open(os.path.join(REPO, r'proposals\315-a-tree-four-leg-reflected-form\gk\my-spliced.tex'), 'rb').read()
print('my spliced sha1', hashlib.sha1(spliced).hexdigest(), len(spliced))

if os.path.exists(SCRATCH):
    shutil.rmtree(SCRATCH, ignore_errors=True)

def build_tree(tag, appH_bytes):
    d = os.path.join(SCRATCH, tag)
    os.makedirs(d)
    for root, dirs, files in os.walk(REPO):
        dirs[:] = [x for x in dirs if x not in ('.git', 'scratch', '__pycache__', '.claude')]
        rel = os.path.relpath(root, REPO)
        if rel.startswith('proposals') or rel.startswith('reports'):
            continue
        for f in files:
            if not f.lower().endswith(('.tex', '.bib', '.bst', '.cls', '.sty', '.png', '.jpg', '.pdf', '.eps')):
                continue
            src = os.path.join(root, f)
            dst = os.path.join(d, os.path.relpath(src, REPO))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
    if appH_bytes is not None:
        open(os.path.join(d, APPH), 'wb').write(appH_bytes)
    return d

def compile_tree(d, tag):
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    for cmd in (['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex'],
                ['bibtex', 'namcg-book7'],
                ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex'],
                ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex']):
        r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, errors='replace',
                           timeout=540, env=env)
        if r.returncode != 0 and not cmd[0].startswith('bibtex'):
            print(tag, 'FAILED', cmd[0], r.returncode)
            print(r.stdout[-2500:])
            return None
    log = open(os.path.join(d, 'namcg-book7.log'), 'rb').read().decode('latin-1')
    return log

def census(log, tag):
    over = [(float(a), b) for a, b in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
    bad = [x for x in over if x[0] > 2.0]
    und = re.findall(r"LaTeX Warning: There were undefined references", log)
    undeff = re.findall(r"LaTeX Warning: Citation `([^']+)'", log)
    mult = re.findall(r"Label `([^']+)' multiply defined", log)
    pages = re.findall(r'Output written on namcg-book7.pdf \((\d+) pages, (\d+) bytes\)', log)
    print(f'--- {tag} ---')
    print(f'  Overfull hbox total: {len(over)}   above 2pt: {len(bad)}   max: {max([o[0] for o in over], default=0.0):.3f}pt')
    print(f'  undefined-citation warnings: {len(undeff)}  multiply-defined: {len(mult)}  "There were undefined references": {len(und)}')
    print(f'  bibtex warnings: {len(re.findall(r"Warning--", log))}')
    print(f'  output: {pages}')
    if bad:
        print('  BAD BOXES:', bad[:20])
    return over, bad

pre_tree = build_tree('pre', None)
post_tree = build_tree('post', spliced)
lp = compile_tree(pre_tree, 'PRE')
lq = compile_tree(post_tree, 'POST')
if lp and lq:
    oa, ba = census(lp, 'PRE baseline')
    ob, bb = census(lq, 'POST (315 r2)')
    print('=== right-margin verdict ===')
    print(f'  PRE  overfull {len(oa)}, >2pt {len(ba)}')
    print(f'  POST overfull {len(ob)}, >2pt {len(bb)}')
    print(f'  NEW boxes above 2pt introduced by POST: {len(bb) - len(ba)}')
