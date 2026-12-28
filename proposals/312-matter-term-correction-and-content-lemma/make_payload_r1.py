"""Package 312 r1 generator: PRE pins, unique-occurrence replacements (E1-E6), canonical splice of the
Problem A paragraph, payload_kit guards with positive controls, package-specific guards with their own
positive controls, spliced copies and POST pins. Writes only inside this proposal folder.
Run from the repository root:
    python proposals/312-matter-term-correction-and-content-lemma/make_payload_r1.py
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/312-matter-term-correction-and-content-lemma'
APPH, CH02, BIB = 'chapters/appH-microscopic-proofs.tex', 'chapters/ch02-preliminaries.tex', 'bib/namcg.bib'
PINS = {APPH: ('99bd293b43734dbf8b7f8dcf63206918473fe5f7', 1764521),
        CH02: ('57a64d7e105cf50ea91aa762fb194bd0847c0b22', 23776),
        BIB: ('6a035774a5b604ba35f4a6c2404a026abdbab0d7', 46513)}
ANCHOR = b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\\ref{sec:ch17-done}:'
CLOSER = b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n'

# ---------------------------------------------------------------- PRE
pre = {f: pk.read(f, sha1=s, length=n) for f, (s, n) in PINS.items()}
for f in PINS:
    print('PRE   %s sha1 %s %d B' % (f, pk.sha1(pre[f]), len(pre[f])))
assert b'@article{IKKT1997,' in pre[BIB], 'IKKT1997 missing from bib'
print('bib: IKKT1997 present (no bib edit)')
keys = pk.bib_keys(pre[BIB])

# ---------------------------------------------------------------- edits
src = open(os.path.join(HERE, 'edits_r1.txt'), 'rb').read().replace(b'\r\n', b'\n')
edits = []
for m in re.finditer(rb'@@EDIT (E\d) (\S+)\n@@OLD\n(.*?)\n@@NEW\n(.*?)\n@@END', src, re.S):
    name, f, old, new = m.group(1).decode(), m.group(2).decode(), m.group(3), m.group(4)
    edits.append((name, f, old.replace(b'\n', b'\r\n'), new.replace(b'\n', b'\r\n'), new))
assert [e[0] for e in edits] == ['E1', 'E2', 'E3', 'E4', 'E5', 'E6'], [e[0] for e in edits]

# kit guards on each replacement fragment (fragments are not paragraphs: no start/closer; a CRLF is
# appended so that the bare-LF control has a line end to corrupt)
for name, f, old, new, newsrc in edits:
    print('-- guards %s (%s)' % (name, f))
    cfg = pk.GuardConfig(start=None, cite_keys=keys, closure_check=True)
    pk.check_payload(new + b'\r\n', cfg)
    diff = pk.escape_survival(newsrc, new)
    assert not diff, ('escape survival', name, diff)
    print('escape survival %s: OK (%d backslash commands)' % (name, len(re.findall(rb'\\[A-Za-z]+', new))))

# ---------------------------------------------------------------- paragraph payload
psrc = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(psrc)
print('-- guards P1 (Problem A paragraph)')
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'this paragraph does not close Problem~A', cite_keys=keys)
pk.check_payload(payload, cfg)
diff = pk.escape_survival(psrc, payload)
assert not diff, diff
print('escape survival P1: OK (%d backslash commands)' % len(re.findall(rb'\\[A-Za-z]+', payload)))

# ---------------------------------------------------------------- apply
post = dict(pre)
for name, f, old, new, _ in edits:
    i = post[f].find(old)
    post[f] = pk.replace_once(post[f], old, new)
    print('%s %s PRE-line %d: -%d +%d B' % (name, f, pk.line_of(pre[f], pre[f].find(old)), len(old), len(new)))
appH_mid = post[APPH]
post[APPH] = pk.splice_before(appH_mid, ANCHOR, payload)
pk.splice_report(appH_mid, payload, post[APPH], ANCHOR)

# ---------------------------------------------------------------- package guards (each with a positive control)
STATUS_RX = rb'(?m)^.*(?:Status:|Priority:|Completion:).*$'


def status_lines(b):
    return re.findall(STATUS_RX, b)


def g_status(a, b):
    return status_lines(a) == status_lines(b)


def g_bosonic(b):
    return b.count(b'is bosonic') == 0


def g_crlf(b):
    return re.search(rb'(?<!\r)\n', b) is None and re.search(rb'\r(?!\n)', b) is None


def g_accounting(f):
    exp = len(pre[f]) + sum(len(n) - len(o) for _, ff, o, n, _ in edits if ff == f) + (len(payload) if f == APPH else 0)
    return len(post[f]) == exp


for f in (APPH, CH02):
    ok_s, ok_b, ok_c, ok_a = g_status(pre[f], post[f]), g_bosonic(post[f]), g_crlf(post[f]), g_accounting(f)
    print('GUARD %s status-lines-unchanged=%s (%d lines) no-"is bosonic"=%s CRLF-only=%s byte-accounting=%s'
          % (f, ok_s, len(status_lines(post[f])), ok_b, ok_c, ok_a))
    assert ok_s and ok_b and ok_c and ok_a
    # positive controls
    sl = status_lines(post[f])
    if sl:
        mut = post[f].replace(sl[0], sl[0] + b' X', 1)
        assert not g_status(pre[f], mut); print('CTRL-FIRED status-line (%s)' % f)
    mut = post[f] + b'This action is bosonic.\r\n'
    assert not g_bosonic(mut); print('CTRL-FIRED is-bosonic (%s)' % f)
    mut = post[f].replace(b'\r\n', b'\n', 1)
    assert not g_crlf(mut); print('CTRL-FIRED bare-lf (%s)' % f)
    post_save = post[f]; post[f] = post_save + b'x'
    assert not g_accounting(f); post[f] = post_save; print('CTRL-FIRED byte-accounting (%s)' % f)
if not status_lines(post[CH02]):
    print('note: ch02 has no Status/Priority/Completion lines (control run on appH only)')
# PRE contained the phrase (the guard is not vacuous on this data)
assert pre[APPH].count(b'is bosonic') == 5 and pre[CH02].count(b'is bosonic') == 1
print('PRE "is bosonic": appH %d, ch02 %d; POST: appH %d, ch02 %d'
      % (pre[APPH].count(b'is bosonic'), pre[CH02].count(b'is bosonic'), post[APPH].count(b'is bosonic'),
         post[CH02].count(b'is bosonic')))
# labels and cites in all new text resolve; no new label
labels = pk.chapter_labels()
newtext = payload + b''.join(e[3] for e in edits)
for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', newtext):
    assert lab in labels, lab
print('refs resolved: %s' % sorted(set(x.decode() for x in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', newtext))))
print('cites: %s' % sorted(set(x.decode() for x in re.findall(rb'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', newtext))))

# ---------------------------------------------------------------- write spliced copies + pins
out = {APPH: 'appH-spliced-r1.tex', CH02: 'ch02-spliced-r1.tex'}
for f, fn in out.items():
    open(os.path.join(HERE, fn), 'wb').write(post[f])
    print('POST  %s sha1 %s %d B -> %s/%s' % (f, pk.sha1(post[f]), len(post[f]), HERE, fn))
print('INS   P1 sha1 %s %d B CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('bib unchanged: sha1 %s %d B' % (pk.sha1(pre[BIB]), len(pre[BIB])))
print('GENERATOR OK')
