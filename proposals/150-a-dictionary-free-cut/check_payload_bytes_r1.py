# -*- coding: ascii -*-
# Item 150 r1, payload byte hygiene pre-check (same predicates as the kit
# guards, so surprises surface before the generator runs).
# Re-run: python -I proposals/150-a-dictionary-free-cut/check_payload_bytes_r1.py
# Expected: CHECK-PAYLOAD-BYTES PASS
import re

BS = chr(92).encode('ascii')          # one backslash byte
LP = BS + b'('                        # \(
RP = BS + b')'                        # \)
b = open('proposals/150-a-dictionary-free-cut/payload_src_r1.tex', 'rb').read()
fails = []
if b.startswith(b'\xef\xbb\xbf'): fails.append('BOM')
if any(c > 127 for c in b): fails.append('non-ascii')
if re.search(b'(?<!\r)\n', b): fails.append('bare-lf')
if re.search(b'\r(?!\n)', b): fails.append('bare-cr')
if not b.startswith(BS + b'paragraph{'): fails.append('start')
if not b.endswith(b'\r\n\r\n'): fails.append('end')
if re.search(b'\r\n\r\n\r\n', b): fails.append('double-blank')
if any(ln != ln.rstrip() for ln in b.split(b'\r\n')): fails.append('trailing-ws')

bodies = []
rest = b
while True:
    i = rest.find(LP)
    if i < 0:
        break
    j = rest.find(RP, i)
    bodies.append(rest[i + 2:j])
    rest = rest[j + 2:]
if len(bodies) != b.count(LP): fails.append('inline-count')
if rest.count(RP): fails.append('stray-close-paren')
if b.count(LP) != b.count(RP): fails.append('inline-balance')
if b.count(BS + b'[') != b.count(BS + b']'): fails.append('display-balance')
if b.count(b'{') - b.count(BS + b'{') != b.count(b'}') - b.count(BS + b'}'):
    fails.append('brace-balance')
for ln in b.split(b'\r\n'):
    if ln.count(LP) != ln.count(RP):
        fails.append('inline-split: ' + ln[:60].decode('latin-1'))
longs = [len(m) for m in bodies if len(m) > 90]
if longs: fails.append('long-inline x%d (max %d)' % (len(longs), max(longs)))

labpat = BS + BS + b'ref\\{([^}]*)\\}'    # regex: literal \ref{...}
labels = sorted(set(re.findall(labpat, b)))
if not labels: fails.append('no-labels-found')      # guard must not run vacuous
if [l for l in labels if l not in (b'ass:dictionary', b'ass:emergent-op')]:
    fails.append('label: ' + repr(labels))
if BS + b'label{' in b: fails.append('new-label')
for w in (b'researcher', b'proposal', b'round', b'package', b'as proposed'):
    if re.search(b'(?i)\\b' + w + b'\\b', b):
        fails.append('process-word:' + w.decode())
cc = (b'(?i)Problems?~?\\s*[A-Z][0-9A-Za-z-]*\\b[^.]{0,40}\\b(is|are)'
      b'\\s+(now\\s+)?(closed|solved|derived|complete)\\b')
if re.search(cc, b): fails.append('closure-claim')
tok = b'release Problem~B from its dependence'
if b.count(tok) != 1: fails.append('closer-token-count=%d' % b.count(tok))

# control: the label predicate must not run vacuous (inject a bad target)
mc = b.replace(b'ref{ass:emergent-op}', b'ref{ass:bogus-ctrl}', 1)
assert mc != b, 'label control injection failed'
bad_m = [l for l in re.findall(labpat, mc) if l not in (b'ass:dictionary', b'ass:emergent-op')]
if not bad_m:
    fails.append('CTRL-label-150 did not fire (label predicate vacuous)')
print('inline bodies: n=%d, max=%d B, >90B: %d' % (len(bodies), max(len(m) for m in bodies), len(longs)))
print('labels used:', [l.decode() for l in labels])
print('closer token occurrences:', b.count(tok))
if fails:
    print('FAILURES:')
    for f in fails:
        print(' ', f)
    raise SystemExit(1)
print('CHECK-PAYLOAD-BYTES PASS (kit-predicating hygiene on payload_src_r1.tex)')
