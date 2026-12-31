# diff_r1_r2_331.py
# Item 331, round 2 -- r1 -> r2 diff guard.
#
# Purpose: machine-check the claim in proposal-r2.md that the round-2 revision changes ONLY the
# two record-accuracy qualifiers M1 and M2, at the thirteen named site blocks S0-S12, and
# changes no numerical
# or structural claim. Everything else in r2 must be a pure insertion.
#
# Guards (each returns a list of violations; empty = pass):
#   G-A  every site anchor occurs exactly once in proposal-r1.md
#   G-B  every r1 line removed or replaced by the diff lies inside a named site range
#   G-C  every site still has its core fragment in proposal-r2.md (no site gutted)
#   G-D  every load-bearing invariant survives (count in r2 >= count in r1)
#   G-E  the claim table keeps 13 rows and the same sequence of class tags
#   G-F  the status / priority / completion strings are unchanged in count
#
# Positive controls CTRL-1..CTRL-5 mutate a copy of r2 and assert the corresponding guard
# FIRES. Exit 0 iff every guard passes and every control fires.
# Run as:  python -I diff_r1_r2_331.py   (from the proposal folder)
import difflib
import re
import sys
import hashlib

# UTF-8 stdout: the proposals carry 1/2, 1/4 and +/-, which cp1252 consoles reject.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

R1 = 'proposal-r1.md'
R2 = 'proposal-r2.md'

def load(p):
    return open(p, 'rb').read().decode('utf-8').replace('\r\n', '\n').split('\n')

r1_lines, r2_lines = load(R1), load(R2)
r1_text, r2_text = '\n'.join(r1_lines), '\n'.join(r2_lines)

# ---- site table ----
# (id, finding, anchor that must occur exactly once in r1, r1 line range 1-based inclusive,
#  core fragment that must occur in r2). The ranges are the only r1 text that may be removed.
SITES = [
    ('S0',  '-',  '# Proposal 331-a-density-branch-identification, round 1', (1, 1),
     '# Proposal 331-a-density-branch-identification, round 2'),
    ('S1',  'M1', '(`F = dA`); it is orbit-invariant.', (16, 17),
     'forward map `det(DT_eps)` and `-` for the'),
    ('S2',  'M2', 'it is orbit-dependent.', (14, 14),
     'a generic shift moves it, while the special shift'),
    ('S3',  'M1', '**Evidence class.**', (42, 43),
     'square-root pairing'),
    ('S4',  'M2', 'Orbit-dependence: under the gauge orbit shift', (113, 114),
     'This is a **non-invariance**'),
    ('S5',  'M1', 'F` (verify C2). Orbit-invariance:', (124, 125),
     'the corpus cut transport realises the'),
    ('S6',  'M1', '- Under (D-2):', (136, 137),
     '**The sign is a convention**'),
    ('S7',  'M1', 'so they are distinguishable', (139, 140),
     'the separation is sign-independent'),
    ('S8',  'M1', '| 2 |', (193, 193),
     'the pullback `det(DT_eps)^{-1}` gives `-½ theta_0 F`'),
    ('S9',  'M1', '| 4 |', (195, 195),
     '(`+` forward, `-` pullback; sign a convention)'),
    ('S10', 'M2', '| 5 |', (196, 196),
     '**generally** orbit-dependent'),
    ('S11', 'M1', '- C5:', (252, 252),
     '**for the forward flow**'),
    ('S12', 'M1', 'The square-root convention `M_e = sqrt(density)`', (328, 329),
     'sign a convention: forward `+`, pullback'),
]

INVARIANTS = [
    'div(theta_0 b) = ½ theta_0 F',
    'div(theta_0 d lambda) = 0',
    '½|grad (theta_0 b)_2|^2',
    'sqrt(1 + |grad eta|^2)',
    'W = d/deps|_0 sqrt(w) = 0',
    'M_e = sqrt(density)',
    'appH L3596-3597',
    'appH L3663-3664',
    'appH L3653-3658',
    'appH L3586',
    'appH L3657',
    'verify C1', 'verify C2', 'verify C3', 'verify C4a', 'verify C4b',
    'verify C5', 'verify C6a', 'verify C6b', 'verify C7',
    '327 row 17', '327 row-10', '327 row 15', '327 rows 11-12, 23',
    '330 proposal-r3 L431',
    'reading (S)',
    '5378c3b1ff1969da', '1ae1229d3748778f',
    'verify_331_r1.py',
    'Status OPEN', 'CRITICAL PATH', 'PROGRAMME CONDITIONAL',
    'A, B, C, D1, E, F, G-derived, N',
]

STATUS = ['Status OPEN', 'Priority CRITICAL PATH', 'PROGRAMME CONDITIONAL',
          'CRITICAL PATH for the matrix-derived label']

CLASS_RE = re.compile(r'\*\*(Established|Conditional|Unresolved|Input)\*\*')


def table_rows(text):
    out = []
    for ln in text.split('\n'):
        s = ln.strip()
        if s.startswith('|') and s.endswith('|') and re.match(r'^\|\s*\d+\s*\|', s):
            out.append(s)
    return out


def gA():
    v = []
    for sid, _, anchor, _, _ in SITES:
        n = r1_text.count(anchor)
        if n != 1:
            v.append('G-A %s: anchor %r occurs %d times in r1 (expected 1)' % (sid, anchor, n))
    return v


def diff_ops():
    sm = difflib.SequenceMatcher(None, r1_lines, r2_lines, autojunk=False)
    return sm.get_opcodes()


def gB():
    v = []
    allowed = set()
    for _, _, _, (a, b), _ in SITES:
        allowed.update(range(a, b + 1))
    for tag, i1, i2, j1, j2 in diff_ops():
        if tag in ('replace', 'delete'):
            for k in range(i1, i2):
                if (k + 1) not in allowed:
                    v.append('G-B r1 L%d removed/replaced outside every site range: %r'
                             % (k + 1, r1_lines[k][:90]))
    return v


def gC():
    v = []
    for sid, _, _, _, core in SITES:
        if core not in r2_text:
            v.append('G-C %s: core fragment %r missing from r2' % (sid, core))
    return v


def gD():
    v = []
    for s in INVARIANTS:
        c1, c2 = r1_text.count(s), r2_text.count(s)
        if c2 < c1:
            v.append('G-D invariant %r: r1 count %d > r2 count %d' % (s, c1, c2))
    return v


def gE():
    v = []
    t1, t2 = table_rows(r1_text), table_rows(r2_text)
    if len(t1) != 13 or len(t2) != 13:
        v.append('G-E claim table rows: r1 %d, r2 %d (expected 13/13)' % (len(t1), len(t2)))
        return v
    tags1 = [CLASS_RE.search(r).group(1) for r in t1 if CLASS_RE.search(r)]
    tags2 = [CLASS_RE.search(r).group(1) for r in t2 if CLASS_RE.search(r)]
    if tags1 != tags2:
        v.append('G-E class tags changed: r1 %s / r2 %s' % (tags1, tags2))
    return v


def gF():
    v = []
    for s in STATUS:
        c1, c2 = r1_text.count(s), r2_text.count(s)
        if c2 != c1:
            v.append('G-F status string %r: r1 %d, r2 %d' % (s, c1, c2))
    return v


GUARDS = [('G-A', gA), ('G-B', gB), ('G-C', gC), ('G-D', gD), ('G-E', gE), ('G-F', gF)]

print('=== proposal-r1.md -> proposal-r2.md ===')
for p in (R1, R2):
    b = open(p, 'rb').read()
    print('%-18s %7d B  sha256(16) %s  lines %d' % (
        p, len(b), hashlib.sha256(b).hexdigest()[:16],
        len(b.decode('utf-8').replace('\r\n', '\n').split('\n'))))

print('\n=== unified diff (context 1) ===')
for ln in difflib.unified_diff(r1_lines, r2_lines, fromfile=R1, tofile=R2, lineterm='', n=1):
    print(ln)

print('\n=== pure-insertion blocks in r2 (new material) ===')
marks = [(i, ln.strip()) for i, ln in enumerate(r2_lines) if ln.startswith('#')]
def section_of(idx):
    sec = '(preamble)'
    for i, s in marks:
        if i <= idx:
            sec = s
        else:
            break
    return sec
for tag, i1, i2, j1, j2 in diff_ops():
    if tag == 'insert' and (j2 - j1) > 0:
        blk = r2_lines[j1:j2]
        sec = section_of(j1)
        first = next((x for x in blk if x.strip()), '')
        print('  r2 L%d-%d  [%s]  %d lines, first: %r'
              % (j1 + 1, j2, sec, len(blk), first[:80]))

print('\n=== guards ===')
allv = []
for name, fn in GUARDS:
    v = fn()
    allv.extend(v)
    print('[%s] %-4s %s' % ('FAIL' if v else 'OK', name,
                            ('%d violation(s)' % len(v)) if v else 'pass'))
    for x in v:
        print('      - ' + x)

print('\n=== positive controls (each must FIRE) ===')


def mutate(old, new):
    assert old in r2_text, 'control setup: %r not found in r2' % old
    return r2_text.replace(old, new, 1)


CTRLS = [
    ('CTRL-1', 'G-B', mutate(
        'invoking it. Neither is achieved.',
        'invoking it. Both are achieved.')),
    ('CTRL-2', 'G-C', mutate('**The sign is a convention**', 'noted')),
    ('CTRL-3', 'G-D', mutate('`div(theta_0 d lambda) = 0` by antisymmetry',
                             'by antisymmetry')),
    ('CTRL-4', 'G-E', mutate(
        '| 9 | The lifted restriction map\'s density factor is the graph-restriction density (D-1) | **Conditional**',
        '| 9 | The lifted restriction map\'s density factor is the graph-restriction density (D-1) | **Established**')),
    ('CTRL-5', 'G-F', mutate('**Status OPEN; Priority CRITICAL PATH for the',
                             '**Status CLOSED; Priority CRITICAL PATH for the')),
]

guard_by_name = dict(GUARDS)
ctrl_missed = 0
for cid, gname, mutated in CTRLS:
    saved_text, saved_lines = r2_text, r2_lines
    globals()['r2_text'] = mutated
    globals()['r2_lines'] = mutated.replace('\r\n', '\n').split('\n')
    fired = bool(guard_by_name[gname]())
    globals()['r2_text'], globals()['r2_lines'] = saved_text, saved_lines
    print('[%s] %-7s %s' % ('FIRED' if fired else 'MISSED', cid, gname))
    if not fired:
        ctrl_missed += 1

ok = (not allv) and ctrl_missed == 0
print('\nTOTAL: %d guards, %d violations; %d controls, %d missed'
      % (len(GUARDS), len(allv), len(CTRLS), ctrl_missed))
print('VERDICT:', 'GUARD PASS' if ok else 'GUARD FAIL')
sys.exit(0 if ok else 1)