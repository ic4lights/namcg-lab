#!/usr/bin/env python3
"""Item 205 r1: out-of-repo compile certificate of the spliced appH. Run from repo root:
    python -B proposals/205-a-trace-class-correction/cert205_r1.py <scratch-dir-outside-repo>
Presence probes via payload_kit; absence probes (old phrase) by pdftotext on the kept PDF; trees removed after."""
import os, re, subprocess, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

scratch = os.path.abspath(sys.argv[1])
spl = open('proposals/205-a-trace-class-correction/appH-spliced-r1.tex', 'rb').read()
assert pk.sha1(spl) == '4d65cdfa1000ea3c888b2863c7e5e9cd53739d12' and len(spl) == 1224169
PRESENT = ['are integrable functions', 'no nonzero multiplication operator on',
           'are not even integrable functions', 'with their integrability, trace-class and involution behaviour']
ABSENT = ['are trace class, because', 'are not trace class;', 'with their trace-class and involution']
ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': spl}, probes=PRESENT, tag='c205', keep=True)
D = os.path.join(scratch, 'c205-src')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'],
                     capture_output=True).stdout.decode('utf-8', 'replace')
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
absent_ok = True
for a in ABSENT:
    n = flat.count(a); print('absent-probe %r: %d' % (a, n)); absent_ok = absent_ok and n == 0
ctl = flat.count('trace class'); print('CTRL absent-probe machinery: "trace class" occurs %d times (>0 required)' % ctl)
pages = re.search(r'Output written: (\d+) pages', '\n'.join(lines))
print('pages %s (baseline 541)' % (pages.group(1) if pages else '?'))
pk._rm(D); pk._rm(os.path.join(scratch, 'c205-git'))
print('scratch trees removed: %s' % (not os.path.exists(D)))
big = re.search(r'> 2.0pt (\d+)', '\n'.join(lines)).group(1)
und = re.search(r'undefined references: (\d+)', '\n'.join(lines)).group(1)
good = ok and absent_ok and ctl > 0 and big == '0' and und == '0' and pages and pages.group(1) == '541'
print('CERT205 %s' % ('PASS' if good else 'FAIL'))
