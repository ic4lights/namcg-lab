import io
p = r'proposals/223-b-pstar-smooth-class-claim8/splice223_r1.py'
lines = io.open(p, encoding='utf-8', newline='').read().split('\n')
assert lines[35].startswith('ANCHOR_PREFIX'), lines[35]
assert lines[41].lstrip().startswith('cand ='), lines[41]
lines[35] = "ANCHOR_PREFIX = b'locality of the coupling on the replica cover'"
lines[41] = "cand = [i for i, ln in enumerate(lines) if ANCHOR_PREFIX in ln and ln.startswith(b'\\\\paragraph{')]"
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
import py_compile
py_compile.compile(p, doraise=True)
print('fixed; line36:', lines[35])
print('fixed; line42:', lines[41])