# probe_vocab2_348_r1.py -- contexts for the uncertain words and replacements.
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

txt = open('chapters/appH-microscopic-proofs.tex', encoding='utf-8', errors='replace').read()

def ctx(w, limit=4, back=70, fwd=90):
    print('=== %r ===' % w)
    n = 0
    for m in re.finditer(re.escape(w), txt):
        s = max(0, m.start() - back)
        e = min(len(txt), m.end() + fwd)
        ln = txt[:m.start()].count('\n') + 1
        print('  L%d: ...%s...' % (ln, txt[s:e].replace('\r', '').replace('\n', ' | ')))
        n += 1
        if n >= limit:
            break
    if n == 0:
        print('  (none)')
    print()

for w in ['Schwartz', 'correction', 'pursue', 'left open', 'Schwartz symbols',
          'test symbols', 'sequence', 'normalized', 'bounded derivatives',
          'higher order', 'Moyal term', 'Moyal correction', 'norms',
          'grows linearly', 'linear growth', 'unbounded operator',
          'not constructed', 'recorded, not', 'without pursuit',
          'recorded here and', 'left as', 'named relaxation',
          'relaxation is', 'hypothesis,', 'wave packet', 'Gaussian packet']:
    ctx(w, limit=3)