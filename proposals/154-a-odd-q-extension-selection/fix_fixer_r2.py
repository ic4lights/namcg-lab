# fix_fixer_r2.py -- one-time patch of fix_body_r2.py: insert the C2-A7 (section
# sign) ASCII replacement step with its firing control before the body hygiene
# assert. Raw-byte literals; anchors must match once.
import hashlib

f = 'fix_body_r2.py'
d = open(f, 'rb').read()

old = rb"""# hygiene of the body: LF only, ASCII, placeholder present once, no CR
assert b'\r' not in d and all(c < 128 for c in d)"""
new = rb"""# the section sign U+00A7 (C2 A7) crept into six cross-references; the body must
# be pure ASCII, so replace it with the ASCII form (control: must have been
# present and must be absent afterwards; an all-ASCII body would abort here)
n_sec = d.count(b'\xc2\xa7')
if n_sec == 0:
    raise SystemExit('CONTROL DEAD: no C2 A7 present - fix step vacuous')
d = d.replace(b'\xc2\xa7', b'Sec.')
print('CTRL-FIRED section-sign-ascii %d replacements' % n_sec)
assert d.count(b'\xc2\xa7') == 0

# hygiene of the body: LF only, ASCII, placeholder present once, no CR
assert b'\r' not in d and all(c < 128 for c in d)"""
if d.count(old) != 1:
    raise SystemExit('anchor count %d' % d.count(old))
d = d.replace(old, new, 1)
open(f, 'wb').write(d)
print('PATCH-OK fix_body_r2.py %d B sha1 %s' % (len(d), hashlib.sha1(d).hexdigest()))
