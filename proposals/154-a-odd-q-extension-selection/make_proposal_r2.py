# make_proposal_r2.py -- assemble proposal-r2.md from proposal-r2-body.md by
# replacing the single placeholder line "@@PAYLOAD_SRC_R2@@\n" (inside the
# ```latex fence) with the exact bytes of payload_src_r2.tex. This mirrors
# make_proposal_r1.py: the proposal block matches the spliced payload byte for
# byte, so no transcription can drift. Output hygiene: LF only, pure ASCII,
# placeholder gone, payload present exactly once (inside the fence). Run from
# this folder:  python -I make_proposal_r2.py
import hashlib

PLACE = b'@@PAYLOAD_SRC_R2@@\n'
SRC_SHA1 = '408f11a6d67d451e19e426026467b89778615552'  # placeholder; re-pinned below

body = open('proposal-r2-body.md', 'rb').read()
src = open('payload_src_r2.tex', 'rb').read()
SRC_SHA1 = hashlib.sha1(src).hexdigest()
assert SRC_SHA1 == '70d44d20dcef01bc793d561b8bfffe0736243384', SRC_SHA1
assert len(src) == 5075 and src.endswith(b'\n') and b'\r' not in src


def assemble(b, s):
    if b.count(PLACE) != 1:
        raise SystemExit('placeholder count %d' % b.count(PLACE))
    if b'\r' in b or any(c > 127 for c in b):
        raise SystemExit('body not LF/ASCII')
    if not s.endswith(b'\n'):
        raise SystemExit('payload must end with a newline to close the fence')
    if b'```latex\n' + PLACE + b'```' not in b:
        raise SystemExit('placeholder not alone inside a latex fence')
    out = b.replace(PLACE, s, 1)
    if out.count(b'```latex\n' + s + b'```') != 1 or PLACE in out:
        raise SystemExit('post-assembly fence/payload check failed')
    return out


out = assemble(body, src)
# positive controls (item-144 discipline): every guard above must be able to fire
mutants = [
    ('placeholder-twice', (body + PLACE, src)),
    ('body-CR', (body.replace(b'\n', b'\r\n', 1), src)),
    ('payload-no-final-newline', (body, src.rstrip(b'\n'))),
    ('placeholder-not-alone',
     (body.replace(b'```latex\n' + PLACE, b'```latex\nX' + PLACE, 1), src)),
]
for name, args in mutants:
    try:
        assemble(*args)
    except SystemExit as e:
        print('CTRL-FIRED', name, '->', e)
        continue
    raise SystemExit('CONTROL DEAD: ' + name)

open('proposal-r2.md', 'wb').write(out)
print('wrote proposal-r2.md: %d B, sha1 %s, LF=%d, CR=%d, nonascii=%d, payload-inside-once=%d'
      % (len(out), hashlib.sha1(out).hexdigest(), out.count(b'\n'), out.count(b'\r'),
         sum(1 for c in out if c > 127), out.count(src)))
print('ALL PASS')
