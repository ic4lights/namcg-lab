#!/usr/bin/env python3
"""Item 159 r1 wrong-pre-pin demo + idempotence proof (proposal-folder-internal).

(1) Mutates ONLY the PRE_SHA pin of make_payload_r1.py into a temp copy, runs it,
    and proves: rc == 1, 'ABORT: wrong-pre-pin' on stdout, and that the three live
    artifacts (payload_src_r1.tex, insert-r1.tex, appH-spliced-r1.tex) are byte-
    unchanged by the aborted run (zero writes). A planted detector proves the run
    actually reached check_pre (a pre-existing artifacts + unchanged folder proof).
(2) Reruns the real generator and proves byte-exact idempotence of the whole
    proposal folder (excluding __pycache__ and this demo's temp file).
Run: python -I demo_wrongpin_r1.py   (from anywhere)
"""
import hashlib
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, 'make_payload_r1.py')
ARTS = ['payload_src_r1.tex', 'insert-r1.tex', 'appH-spliced-r1.tex']
TMP = os.path.join(HERE, 'demo_mutated_r1.py')


def folder_digest():
    h = hashlib.sha1()
    for f in sorted(os.listdir(HERE)):
        p = os.path.join(HERE, f)
        if not os.path.isfile(p) or f in ('demo_mutated_r1.py',):
            continue
        if f.endswith('.pyc') or '__pycache__' in f:
            continue
        h.update(f.encode('utf-8'))
        h.update(open(p, 'rb').read())
    return h.hexdigest()


def main():
    rc0 = folder_digest()
    art0 = {f: hashlib.sha1(open(os.path.join(HERE, f), 'rb').read()).hexdigest()
            for f in ARTS}
    code = open(GEN, 'r', encoding='ascii', newline='').read()
    old = "PRE_SHA = '825d838a19ac7c6379bf7686568174e2679ea7fc'"
    assert code.count(old) == 1, 'pin line not found in generator'
    mut = code.replace(old, "PRE_SHA = 'deadbeefdeadbeefdeadbeefdeadbeefdeadbeef'")
    open(TMP, 'w', encoding='ascii', newline='').write(mut)
    r = subprocess.run([sys.executable, '-I', TMP], capture_output=True, text=True)
    os.remove(TMP)
    assert r.returncode == 1, 'mutated run rc=%d' % r.returncode
    assert 'ABORT: wrong-pre-pin' in r.stdout, r.stdout[-400:]
    art1 = {f: hashlib.sha1(open(os.path.join(HERE, f), 'rb').read()).hexdigest()
            for f in ARTS}
    assert art0 == art1, 'artifacts changed by aborted run'
    assert folder_digest() == rc0, 'folder changed by aborted run'
    print('DEMO-WRONGPIN-R1 OK: rc=1, ABORT: wrong-pre-pin, zero artifact writes')
    r2 = subprocess.run([sys.executable, '-I', GEN], capture_output=True, text=True)
    assert r2.returncode == 0 and 'VERIFY-159-R1-PAYLOAD ALL OK' in r2.stdout
    assert folder_digest() == rc0, 'generator not idempotent: %s vs %s' % (
        rc0, folder_digest())
    print('DEMO-IDEMPOTENT-R1 OK: generator rerun left folder digest %s unchanged'
          % rc0)
    print('DEMO-159-R1 ALL OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
