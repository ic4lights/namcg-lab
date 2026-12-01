# Keyword sweep of every chapters/*.tex file (journal for the 3(c) scan record; NOT a full read).
import glob, hashlib, re, io, sys
pats = {
 'dict': r'ass:dictionary|eq:dictionary|eq:dict-again|infrared dictionary',
 'commutative': r'(?<!non-)(?<!non)commutative|commuting (subset|coordinates|base)',
 'condensate-phase': r'condensate phase|commutative condensate|matrix condensate',
 'weyl-map': r'Weyl map|Weyl symbol|quantization map|quantisation map',
 'poisson-limit': r'Poisson limit|semiclassical|semi-classical',
 'spectral': r'spectral projection|eigenvalue data|joint spectrum',
}
out = io.StringIO()
tot = {k:0 for k in pats}
for f in sorted(glob.glob('chapters/*.tex')):
    b = open(f,'rb').read()
    lines = b.decode('utf-8').split('\n')
    out.write('### %s  sha1=%s  %d B  %d lines\n' % (f, hashlib.sha1(b).hexdigest(), len(b), len(lines)))
    for k,p in pats.items():
        hits = [i+1 for i,l in enumerate(lines) if re.search(p,l)]
        tot[k]+=len(hits)
        if hits: out.write('  %-16s %s\n' % (k, ','.join(map(str,hits))))
out.write('TOTALS %s\n' % tot)
open('proposals/147-a-dictionary-semiclassical-hypothesis/scan-S1.txt','w',newline='\n').write(out.getvalue())
print(out.getvalue())
