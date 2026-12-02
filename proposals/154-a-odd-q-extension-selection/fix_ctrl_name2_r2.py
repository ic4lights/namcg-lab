# fix_ctrl_name2_r2.py -- one-time byte fix (r2), part 2: the corrected sheet-token
# guard-name literal still lacked the plain ')' between "sigma" and the escaped
# close. Kit guard name = 'token-count:' + tok.decode(), where tok is the
# token_counts key bytes. Replace bytes, then prove equality of the resulting
# runtime literal with the guard name computed from the key bytes.
f = 'make_payload_r2.py'
d = open(f, 'rb').read()
old = rb"'token-count:\\((s,\\sigma\\)'"
new = rb"'token-count:\\((s,\\sigma)\\)'"
if d.count(old) != 1:
    raise SystemExit('old literal count %d (expected 1)' % d.count(old))
open(f, 'wb').write(d.replace(old, new, 1))
d2 = open(f, 'rb').read()
assert d2.count(old) == 0 and d2.count(new) == 1, 'fix did not land'
key = b"\\((s,\\sigma)\\)"           # backslash ( ( s comma backslash sigma ) backslash )
lit = eval(new.decode('ascii'))                      # noqa: S307 -- fixed literal in own file
assert lit == 'token-count:' + key.decode('latin-1'), (repr(lit), repr(key))
print('FIX2 OK: sheet-token guard-name literal equals the kit guard name')
