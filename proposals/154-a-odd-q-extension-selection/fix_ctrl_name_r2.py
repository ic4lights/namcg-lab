# fix_ctrl_name_r2.py -- one-time byte fix (r2): the sheet-token control's
# guard-name literal in make_payload_r2.py was missing one '(' and could never
# match the kit guard name. File bytes carry two backslashes ("\\(" in source);
# replace the exact old source literal by the exact new one and prove it.
f = 'make_payload_r2.py'
d = open(f, 'rb').read()
old = rb"'token-count:\\(s,\\sigma\\)'"
new = rb"'token-count:\\((s,\\sigma\\)'"
if d.count(old) != 1:
    print('old count %d; file bytes near site:' % d.count(old))
    i = d.find(b'tc-sheet-token-removed')
    print(repr(d[i:i + 150]))
    raise SystemExit('old literal not found exactly once')
d = d.replace(old, new, 1)
open(f, 'wb').write(d)
d2 = open(f, 'rb').read()
assert d2.count(old) == 0 and d2.count(new) == 1, 'fix did not land'
print('FIX OK: sheet-token guard-name literal corrected')
