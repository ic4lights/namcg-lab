# diag_overfull_322.py - locate every Overfull \hbox in an out-of-repo build of the
# spliced candidate vs the unspliced baseline, and report the source line/page of each.
# Usage: python -I proposals/322-a-smooth-cut-c2-subpoly-bound/diag_overfull_322.py
# Writes nothing outside the proposal folder; builds entirely in a temp dir outside the repo.
import os, re, sys, shutil, subprocess, tempfile

ROOT = r'C:\Users\redgi\Projects\namcg-lab@gpu'
PROPOSAL = os.path.join(ROOT, 'proposals', '322-a-smooth-cut-c2-subpoly-bound')
SPLICED = os.path.join(PROPOSAL, 'appH-spliced-r1.tex')  # POST candidate (CRLF)
TARGET_REL = 'chapters/appH-microscopic-proofs.tex'

def build(tag, appH_bytes):
    D = tempfile.mkdtemp(prefix='diag322-%s-' % tag)
    for f in ['namcg-book7.tex', 'namcg-book.jpg', 'namcg-cover2.pdf'] + [
            x for x in os.listdir(ROOT) if x.startswith('graphic-') and x.endswith('.png')]:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            shutil.copy2(p, D)
    for sub in ['chapters', 'bib', 'figs', 'frontmatter']:
        s = os.path.join(ROOT, sub)
        if os.path.isdir(s):
            shutil.copytree(s, os.path.join(D, sub))
    # overwrite the target chapter
    open(os.path.join(D, TARGET_REL), 'wb').write(appH_bytes)
    tex = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex']
    run = lambda cmd: subprocess.run(cmd, cwd=D, capture_output=True, text=True, errors='replace', timeout=900)
    rcs = [run(c).returncode for c in (tex, ['bibtex', 'namcg-book7'], tex, tex)]
    log = open(os.path.join(D, 'namcg-book7.log'), 'rb').read().decode('latin-1') if os.path.exists(os.path.join(D, 'namcg-book7.log')) else ''
    return D, rcs, log

def overfull_locations(log):
    """Return list of (pt, page_hint, context_lines) for each Overfull \\hbox."""
    res = []
    # split log into lines; find each Overfull occurrence and grab surrounding context
    lines = log.splitlines()
    page = 0
    for i, ln in enumerate(lines):
        # track page markers in log: "[1]" style appears as output pages; also "Output written"
        m = re.match(r'\[(\d+)', ln.strip())
        if m:
            page = max(page, int(m.group(1)))
        mm = re.search(r'Overfull \\hbox \(([\d.]+)pt too wide\)', ln)
        if mm:
            pt = float(mm.group(1))
            ctx = lines[max(0, i-2):i+6]
            res.append((pt, page, ctx))
    return res

def main():
    baseline = open(os.path.join(ROOT, TARGET_REL), 'rb').read()
    spliced = open(SPLICED, 'rb').read()
    print('baseline bytes %d, spliced bytes %d' % (len(baseline), len(spliced)))
    for tag, data in [('base', baseline), ('splice', spliced)]:
        D, rcs, log = build(tag, data)
        locs = overfull_locations(log)
        big = [x for x in locs if x[0] > 2.0]
        print('=== %s: rc=%s, overfull total %d, >2pt %d ===' % (tag, rcs, len(locs), len(big)))
        for pt, pg, ctx in locs:
            flag = 'BIG' if pt > 2.0 else 'ok'
            print('  [%s] %.3fpt near page %d' % (flag, pt, pg))
            for c in ctx:
                print('      | ' + c[:160])
        # also print any line mentioning the spliced payload region (appH 3200-3230)
        for i, ln in enumerate(log.splitlines()):
            if 'appH-microscopic-proofs' in ln and re.search(r':32[0-2]\d', ln):
                print('  appH-32xx ref: ' + ln[:160])
        shutil.rmtree(D, ignore_errors=True)

if __name__ == '__main__':
    main()