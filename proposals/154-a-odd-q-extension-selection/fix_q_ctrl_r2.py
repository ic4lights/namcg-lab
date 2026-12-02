# fix_q_ctrl_r2.py -- one-time byte fix (r2), part 3: the q-witness control
# replaced '\(2Q)' by '2Q', which removes BOTH inline delimiters, so the kit
# inline-balance guard (a \(/\\) pairing check) cannot see it: the control was
# dead. Retarget it: pin the exact inline group '\(2Q\)' via token_counts = 1 and
# aim the control at the kit guard 'token-count:\(2Q\)'. Patterns built from
# double-backslash byte literals (no raw-string ambiguity, item-144 lesson);
# after the edit the corrected guard-name literal is eval-proved equal to the
# kit guard name for the key bytes.
f = 'make_payload_r2.py'
d = open(f, 'rb').read()

old_a = b"rb'\\((s,\\sigma)\\)': 1},"
new_a = b"rb'\\((s,\\sigma)\\)': 1, rb'\\(2Q\\)': 1},"
if d.count(old_a) != 1:
    raise SystemExit('cfg anchor count %d (expected 1)' % d.count(old_a))
d = d.replace(old_a, new_a, 1)

old_b = b"'inline-balance', 'p')"
new_b = b"'token-count:\\\\(2Q\\\\)', 'p')"
if d.count(old_b) != 1:
    raise SystemExit('control anchor count %d (expected 1)' % d.count(old_b))
d = d.replace(old_b, new_b, 1)
open(f, 'wb').write(d)

# proofs: literal in the file == kit guard name; token key present once
lit = eval(new_b.decode('ascii').split(',')[0])            # noqa: S307 -- fixed literal
key = b'\\(2Q\\)'                                          # file key rb'\(2Q\)' -> these bytes at runtime
assert lit == 'token-count:' + key.decode('latin-1'), repr(lit)
d2 = open(f, 'rb').read()
assert d2.count(b"rb'\\(2Q\\)': 1") == 1 and d2.count(old_b) == 0
print('FIX3 OK: q-witness control retargeted to token-count guard %r' % lit)
