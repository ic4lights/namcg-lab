#!/usr/bin/env python3
"""Item 158 r2: wrong-pre-pin ABORT demo (review-r1 recommended disposition R2-3).

Copies make_payload_r2.py plus its pinned input payload_src_r1.tex into
scratch/wrongpin158/ (two levels under the repo root, so the copy's own
ROOT = HERE/../.. still resolves chapters/appH), mutates exactly one byte of
PRE_SHA (last hex digit 1->0, a valid-but-wrong 40-hex pin), runs the copy, and
asserts: exit code 1, clean 'ABORT: wrong-pre-pin' message, and NO r2 artifact
written (payload_src_r2.tex / insert-r2.tex / appH-spliced-r2.tex must not exist
in the scratch dir), and the live proposal-folder r2 artifacts are unchanged.
The generator verifies the PRE pin BEFORE its first write, so the abort is
write-free by construction; this demo proves it.

Run from the repo root:
  python -I proposals/158-a-defect-components-matrix-natural-state/demo_wrongpin_r2.py
"""
import hashlib
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GEN = os.path.join(HERE, 'make_payload_r2.py')
SCRATCH = os.path.join(ROOT, 'scratch', 'wrongpin158')
GOOD_PIN = 'b0758af7d08b0fcbb16a76c39fcfa8729378a971'
BAD_PIN = 'b0758af7d08b0fcbb16a76c39fcfa8729378a970'
ART = ('payload_src_r2.tex', 'insert-r2.tex', 'appH-spliced-r2.tex')


def sha1(p):
    d = open(p, 'rb').read()
    return hashlib.sha1(d).hexdigest(), len(d)


def main():
    assert len(BAD_PIN) == 40 and GOOD_PIN != BAD_PIN
    src = open(GEN, encoding='utf-8').read()
    if src.count(GOOD_PIN) < 1:
        print('ABORT: demo-precondition GEN-PIN-NOT-FOUND')
        return 1
    mutated = src.replace(GOOD_PIN, BAD_PIN)
    shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH)
    before = {a: sha1(os.path.join(HERE, a)) for a in ART}
    open(os.path.join(SCRATCH, 'make_payload_r2_wrongpin.py'), 'w',
         encoding='utf-8', newline='\n').write(mutated)
    shutil.copy2(os.path.join(HERE, 'payload_src_r1.tex'), os.path.join(SCRATCH, 'payload_src_r1.tex'))
    r = subprocess.run([sys.executable, '-I', os.path.join(SCRATCH, 'make_payload_r2_wrongpin.py')],
                       capture_output=True, text=True, cwd=ROOT)
    print('rc=%d' % r.returncode)
    print((r.stdout or '').strip())
    if (r.stderr or '').strip():
        print('stderr: %s' % r.stderr.strip()[:400])
    ok = True
    if r.returncode != 1 or 'ABORT: wrong-pre-pin' not in (r.stdout or ''):
        print('FINDING: mutated run did not abort cleanly with wrong-pre-pin')
        ok = False
    if 'VERIFY-158-R2 ALL OK' in (r.stdout or ''):
        print('FINDING: mutated run completed')
        ok = False
    for a in ART:
        if os.path.exists(os.path.join(SCRATCH, a)):
            print('FINDING: mutated run WROTE scratch artifact %s' % a)
            ok = False
    # positive control for the artifact detector: plant one and prove the check catches it
    fake = os.path.join(SCRATCH, 'insert-r2.tex')
    open(fake, 'wb').write(b'X\r\n')
    caught = os.path.exists(fake)
    print(('CTRL-FIRED artifact-detector (planted scratch insert-r2.tex caught)'
           if caught else 'DETECTOR DEAD'))
    if not caught:
        ok = False
    for a in ART:
        cp, cs = sha1(os.path.join(HERE, a))
        if (cp, cs) != before[a]:
            print('FINDING: live artifact %s CHANGED during demo' % a)
            ok = False
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print('LIVE ARTIFACTS UNCHANGED: ' + ', '.join('%s %s %d B' % (a, *before[a]) for a in ART))
    print('DEMO-WRONGPIN-R2 ' + ('OK (mutated pin -> clean abort, zero writes)'
                                 if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
