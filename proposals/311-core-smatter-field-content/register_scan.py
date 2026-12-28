"""Register scan for package 311: every chapter line mentioning matter/fermion/susy/ghost content.
Prints file:line and a +-W char window around each keyword hit. Read-only."""
import re, sys, glob, os
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
W = int(sys.argv[2]) if len(sys.argv) > 2 else 260
pat = re.compile(r"S_\{\\mathrm\{matter\}\}|matter term|IKKT|Majorana|supersymmetr|Grassmann|supertrace|Supertrace|ten-dimensional|d=10|D=10|n_D|Dirac field|fermion|Fermion|\\Gamma\^|\\bar\\Psi|ghost", re.I)
files = sorted(glob.glob(os.path.join(ROOT, 'chapters', '*.tex')))
only = sys.argv[3] if len(sys.argv) > 3 else None
for f in files:
    if only and only not in f: continue
    with open(f, encoding='utf-8') as fh:
        for i, line in enumerate(fh, 1):
            hits = [m.start() for m in pat.finditer(line)]
            if not hits: continue
            # merge windows
            spans = []
            for h in hits:
                a, b = max(0, h - W), min(len(line), h + W)
                if spans and a <= spans[-1][1]: spans[-1][1] = b
                else: spans.append([a, b])
            print(f"== {os.path.basename(f)}:{i}")
            for a, b in spans:
                print("   ..." + line[a:b].strip() + "...")
