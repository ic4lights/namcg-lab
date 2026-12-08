# r2 helper: fix the bare-V pattern (two sites) and the back-reference window in make182_r2.py; each edit once.
p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/make182_r2.py'
s = open(p, 'rb').read()
E = [
    (rb"    ('forbid-bare-V', rb'(?<![A-Za-z\\ ])V(?![A-Za-z])|\\\(V\\\)'),",
     rb"    ('forbid-bare-V', rb'(?<!\\mathsf )(?<![A-Za-z\\])V(?![A-Za-z])'),"),
    (rb"assert not re.search(rb'(?<![A-Za-z\\ ])V(?![A-Za-z])|\\\(V\\\)', payload)",
     rb"assert not re.search(rb'(?<!\\mathsf )(?<![A-Za-z\\])V(?![A-Za-z])', payload)"),
    (rb"    assert i179 - 60000 < pre.index(t) < pre.index(ANCHOR)",
     rb"    assert b170 < pre.index(t) < pre.index(ANCHOR)"),
]
for old, new in E:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
    assert old not in s and s.count(new) == 1
open(p, 'wb').write(s)
print('fix_make182_r2a: 3 edits applied once each')
