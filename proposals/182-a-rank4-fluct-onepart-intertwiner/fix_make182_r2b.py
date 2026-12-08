# r2 helper: the derived-plane definition in sec:status-A is line-wrapped; anchor the V check on its first line.
p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/make182_r2.py'
s = open(p, 'rb').read()
old = rb"assert nV > 0 and rb'derived plane of the \(A_{4,12}\) brackets' in secA"
new = rb"assert nV > 0 and secA.count(rb'Let \(V=\langle X_2,X_3\rangle\) be the derived plane of the') == 1"
assert s.count(old) == 1
s = s.replace(old, new)
assert old not in s and s.count(new) == 1
open(p, 'wb').write(s)
print('fix_make182_r2b: 1 edit applied once')
