# fix_in_pin_r2.py -- one-time byte fix (r2): the \in token-count pin was set to
# 1, but the payload carries two non-letter-followed \in (" \in\{3Q..." and the
# r1 "\varphi\in C_c^\infty" usage), and the kit guard counts those. Correct the
# pin to 2 (measured count of rb'\in(?![A-Za-z])'); the tc-in-removed control
# changes only the set-notation one, so it still fires (2 -> 1 != 2).
f = 'make_payload_r2.py'
d = open(f, 'rb').read()
old = rb"b'\\in': 1,"
new = rb"b'\\in': 2,"
if d.count(old) != 1:
    raise SystemExit('old literal count %d (expected 1)' % d.count(old))
open(f, 'wb').write(d.replace(old, new, 1))
assert open(f, 'rb').read().count(new) == 1
print('FIX OK: \\in token-count pin 1 -> 2 (honest count)')
