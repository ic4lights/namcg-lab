# make_proposal_r1.py -- writes proposal-r1.md with the payload block embedded
# byte-exactly from insert-r1.tex (LF form) and computed sha1 pins. Run from the folder:
#   python -I make_proposal_r1.py
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def sha1(p):
    return hashlib.sha1(open(os.path.join(HERE, p), 'rb').read()).hexdigest()


def body(p):
    b = open(os.path.join(HERE, p), 'rb').read().replace(b'\r\n', b'\n')
    return b.decode('ascii').rstrip('\n')


PINS = {
    '@@PAYLOAD@@': body('insert-r1.tex'),
    '@@SRC_SHA@@': sha1('payload_src_r1.tex'),
    '@@GEN_SHA@@': sha1('make_payload_r1.py'),
    '@@PROPGEN_SHA@@': sha1('make_proposal_r1.py'),
    '@@E1PY@@': sha1('check_154_E1_symbol.py'),
    '@@E1OUT@@': sha1('check_154_E1_symbol.out'),
    '@@REPY@@': sha1('check_154_reality.py'),
    '@@REPOUT@@': sha1('check_154_reality.out'),
    '@@DILPY@@': sha1('check_154_dilation.py'),
    '@@DILOUT@@': sha1('check_154_dilation.out'),
    '@@INS_SHA@@': sha1('insert-r1.tex'),
    '@@POST_SHA@@': sha1('appH-spliced-r1.tex'),
}

tpl = open(os.path.join(HERE, 'proposal_r1_template.md'), 'rb').read().decode('ascii')
for k, v in PINS.items():
    n = tpl.count(k)
    if n != 1:
        raise SystemExit('token %s count %d (want 1)' % (k, n))
    tpl = tpl.replace(k, v)
open(os.path.join(HERE, 'proposal-r1.md'), 'wb').write(tpl.encode('ascii'))
print('proposal-r1.md written, %d B' % len(tpl.encode('ascii')))
print('pins: src %s ins %s post %s' % (PINS['@@SRC_SHA@@'], PINS['@@INS_SHA@@'], PINS['@@POST_SHA@@']))
