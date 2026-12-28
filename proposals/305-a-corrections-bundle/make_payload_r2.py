#!/usr/bin/env python3
"""Package 305 r2 (corrections bundle): apply six exact Replace/with edits from edits_src_r2.txt to pinned copies of
chapters/appH-microscopic-proofs.tex (5 edits: Part 1 A4, Part 2 A1/A2a/A2b/A3) and chapters/ch03-matrix-action.tex
(1 edit: Part 3 C1). Guards: unique occurrence of each OLD in PRE and of each NEW in POST; kit payload guards with
positive controls on each NEW fragment; backslash survival src->payload; CRLF preservation; keep-text guard (OLD
minus its declared DROP is a contiguous prefix+suffix of NEW at word level); status-line guard (every
Status:/Priority:/Completion: line identical PRE vs POST) with positive controls; Problem-A ledger-label block
byte-identical. Writes the spliced copies and nothing else.
r2 changes vs r1: A4 NEW = the review-r1 'Corrected snippet' (eq:Phi-transform clause dropped, F1); C1 takes F2
('constant non-degenerate background'). New guards: r1-identity guard (A1, A2a, A2b, A3 byte-identical to r1;
C1 differs from r1 only by the F2 word), A4 exact-snippet keep-text guard, forbidden-phrase guard on A4, each
with positive controls.
Run from the repository root:  python proposals/305-a-corrections-bundle/make_payload_r2.py"""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/305-a-corrections-bundle'
APPH, CH03 = 'chapters/appH-microscopic-proofs.tex', 'chapters/ch03-matrix-action.tex'
PINS = {APPH: ('8cab784b302aa18d09cf4d3a52c5c3744088bac3', 1735660),
        CH03: ('97f4fd9c3ea626606767870ccb8d7a672147d0ac', 38011)}
OUT = {APPH: os.path.join(D, 'appH-microscopic-proofs-spliced-r2.tex'),
       CH03: os.path.join(D, 'ch03-matrix-action-spliced-r2.tex')}
FILEMAP = {b'appH': APPH, b'ch03': CH03}

pre = {}
for f, (h, n) in PINS.items():
    pre[f] = pk.read(f, sha1=h, length=n)
    print('PRE re-hash OK %s %s / %d' % (f, h, n))

src = open(os.path.join(D, 'edits_src_r2.txt'), 'rb').read()
assert b'\r' not in src and not src.startswith(b'\xef\xbb\xbf'), 'source must be LF, no BOM'

def parse(src):
    out = []
    for blk in src.split(b'=== EDIT ')[1:]:
        head, rest = blk.split(b'\n', 1)
        name, fkey, part = head.split()
        old = rest.split(b'--- OLD\n')[1].split(b'\n--- NEW\n')[0]
        new = rest.split(b'\n--- NEW\n')[1].split(b'\n--- DROP\n')[0]
        out.append((name.decode(), fkey, old, new))
    return out
edits = []
for blk in src.split(b'=== EDIT ')[1:]:
    head, rest = blk.split(b'\n', 1)
    name, fkey, part = head.split()
    old = rest.split(b'--- OLD\n')[1].split(b'\n--- NEW\n')[0]
    new = rest.split(b'\n--- NEW\n')[1].split(b'\n--- DROP\n')[0]
    drop = rest.split(b'\n--- DROP\n')[1].strip()
    crlf = lambda s: s.replace(b'\n', b'\r\n')
    edits.append(dict(name=name.decode(), file=FILEMAP[fkey], part=part.decode(),
                      old=crlf(old), new=crlf(new), drop=drop, src_new=new))
print('edits parsed: %d (%s)' % (len(edits), ', '.join(e['name'] for e in edits)))
assert len(edits) == 6

# ---- r2: r1-identity guard (A1, A2a, A2b, A3 byte-identical to r1; C1 differs only by F2) with positive controls
r1 = {n: (k, o, w) for n, k, o, w in parse(open(os.path.join(D, 'edits_src_r1.txt'), 'rb').read())}
r2 = {n: (k, o, w) for n, k, o, w in parse(src)}
F2_OLD, F2_NEW = b'term on a constant background is', b'term on a constant non-degenerate background is'
def r1_identity_ok(r1, r2):
    if set(r1) != set(r2): return False
    for n in ('A1', 'A2a', 'A2b', 'A3'):
        if r1[n] != r2[n]: return False
    for n in r1:
        if r1[n][1] != r2[n][1]: return False          # every OLD unchanged
    k, o, w = r1['C1']
    return w.count(F2_OLD) == 1 and w.replace(F2_OLD, F2_NEW) == r2['C1'][2]
assert r1_identity_ok(r1, r2), 'r1-identity guard failed'
bad = dict(r2); bad['A3'] = (r2['A3'][0], r2['A3'][1], r2['A3'][2].replace(b'An exception', b'The exception', 1))
assert not r1_identity_ok(r1, bad), 'r1-identity control DEAD (A3)'
bad = dict(r2); bad['C1'] = (r2['C1'][0], r2['C1'][1], r2['C1'][2].replace(b'IKKT-type', b'IKKT', 1))
assert not r1_identity_ok(r1, bad), 'r1-identity control DEAD (C1)'
print('r1-identity guard: A1 A2a A2b A3 byte-identical to r1, all OLD unchanged, C1 = r1 + F2 only; CTRL-FIRED r1-identity x2')

# ---- r2: A4 exact snippet (review-r1 "Corrected snippet") + forbidden-phrase guard, with positive controls
A4_SNIPPET = (b'limit and the error at each order in \\(\\Theta\\), and that supplies the\n'
              b'Presentation-A carrier, that is the origin in the matrix model, of the\n'
              b'field \\(\\Phi^I{}_A\\) whose existence that assumption asserts, with its\n'
              b'left action in Equation~\\eqref{eq:Dmu-Phi}; or (b)~a')
A4_OLD = b'limit and the error at each order in \\(\\Theta\\); or (b)~a'
FORBID = (b'eq:Phi-transform', b'transformation law', b'by\nhand', b'by hand', b'Presentation~B')
def a4_ok(old, new):
    nz = lambda b: b' '.join(b.split())
    head, tail = A4_OLD[:-len(b'; or (b)~a')], b'; or (b)~a'
    return (old == A4_OLD and new == A4_SNIPPET and nz(new).startswith(nz(head)) and nz(new).endswith(tail)
            and not any(f in nz(new) or f in new for f in FORBID))
a4src = r2['A4']
assert a4_ok(a4src[1], a4src[2]), 'A4 exact-snippet / forbidden-phrase guard failed'
assert not a4_ok(a4src[1], r1['A4'][2]), 'A4 control DEAD (r1 A4 text must be rejected)'
inj = a4src[2].replace(b'eq:Dmu-Phi}', b'eq:Dmu-Phi} and Equation~\\eqref{eq:Phi-transform}', 1)
assert inj != a4src[2] and not a4_ok(a4src[1], inj), 'forbidden-phrase control DEAD'
def forbid_hits(b): return [f for f in FORBID if f in b or f in b' '.join(b.split())]
assert forbid_hits(a4src[2]) == [] and forbid_hits(r1['A4'][2]) == [b'eq:Phi-transform', b'transformation law', b'by\nhand', b'by hand', b'Presentation~B']
print('A4 guard: NEW == review-r1 Corrected snippet; pure insertion before "; or (b)~a"; forbidden phrases absent '
      '(eq:Phi-transform, transformation law, by hand, Presentation~B); CTRL-FIRED A4 x2 (r1 text rejected, injected eq:Phi-transform rejected)')

# ---- keep-text guard (word level) with positive control
def keep_ok(old, new, drop):
    """Whitespace-normalised, character level: OLD = P + DROP + S and NEW = P + X + S (DROP may be empty)."""
    nz = lambda b: b' '.join(b.split())
    o, n, d = nz(old), nz(new), nz(drop)
    if d:
        if o.count(d) != 1: return False
        i = o.index(d)
        P, S = o[:i], o[i + len(d):].lstrip()
    else:
        k = 0
        while k < min(len(o), len(n)) and o[k] == n[k]: k += 1
        P, S = o[:k], o[k:]
    return n.startswith(P) and n.endswith(S) and len(P) + len(S) <= len(n)

for e in edits:
    assert keep_ok(e['old'], e['new'], e['drop']), 'keep-text guard failed: ' + e['name']
    ctrl = e['new'].replace(e['old'].split()[-1], b'XXctrlXX', 1) if not e['drop'] else e['new'].replace(b'On a', b'On', 1)
    assert not keep_ok(e['old'], ctrl, e['drop']), 'keep-text control DEAD: ' + e['name']
print('keep-text guard (OLD = P+DROP+S, NEW = P+X+S): all 6 OK; CTRL-FIRED keep-text x6')

# ---- kit guards on each NEW fragment (no paragraph start/closer: in-line corrections)
labels = pk.chapter_labels()
for e in edits:
    cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels, cite_keys=set(),
                         token_counts={b'\\mathrm': e['new'].count(b'\\mathrm')} if b'\\mathrm' in e['new'] else None)
    print('-- %s (%s, %s)' % (e['name'], e['file'], e['part']))
    pk.check_payload(e['new'], cfg)
    diff = pk.escape_survival(e['src_new'], e['new'])
    assert not diff, 'backslash survival failed: %r' % diff
    assert pk.escape_survival(e['src_new'], e['new'].replace(b'\\Theta', b'\rTheta', 1) if b'\\Theta' in e['new']
                              else e['new'].replace(b'\\mathrm', b'\rmathrm', 1)), 'survival control DEAD'
    print('backslash survival: OK (%d commands); CTRL-FIRED survival' % len(re.findall(rb'\\[A-Za-z]+', e['new'])))

# ---- apply
post = dict(pre)
for e in edits:
    post[e['file']] = pk.replace_once(post[e['file']], e['old'], e['new'])
for e in edits:
    assert post[e['file']].count(e['new']) == 1, 'NEW not unique in POST: ' + e['name']
print('replace_once x6 OK; each NEW occurs exactly once in POST')

# ---- CRLF preservation
for f in PINS:
    for tag, b in (('PRE', pre[f]), ('POST', post[f])):
        assert not re.search(rb'(?<!\r)\n', b) and not re.search(rb'\r(?!\n)', b), '%s %s EOL' % (tag, f)
    assert post[f].count(b'\r\n') - pre[f].count(b'\r\n') == sum(
        e['new'].count(b'\r\n') - e['old'].count(b'\r\n') for e in edits if e['file'] == f)
print('CRLF preservation: PRE and POST pure CRLF; CRLF delta accounted')

# ---- status-line guard with positive controls
STAT = rb'(?m)^.*(?:Status:|Priority:|Completion:|CRITICAL PATH|PROGRAMME CONDITIONAL).*$'
def stat_lines(b): return re.findall(STAT, b)
def stat_ok(a, b): return stat_lines(a) == stat_lines(b)
for f in PINS:
    assert stat_ok(pre[f], post[f]), 'status lines changed in ' + f
    print('status guard %s: %d status-bearing lines identical' % (f, len(stat_lines(pre[f]))))
c1 = post[APPH].replace(b'Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.',
                        b'Status: OPEN. Priority: CRITICAL PATH.', 1)
c2 = post[APPH].replace(b'Completion: PROGRAMME CONDITIONAL.', b'Completion: DERIVED.', 1)
assert c1 != post[APPH] and c2 != post[APPH] and not stat_ok(pre[APPH], c1) and not stat_ok(pre[APPH], c2)
print('CTRL-FIRED status-guard x2')
LL = rb'\\paragraph\{Ledger label\.\}\r\nStatus: OPEN\. Priority: CRITICAL PATH for the matrix-derived label\.[\s\S]*?\r\n\r\n'
la, lb = re.search(LL, pre[APPH]).group(0), re.search(LL, post[APPH]).group(0)
assert la == lb and pre[APPH].index(la) == post[APPH].index(lb)
print('Problem-A ledger-label block byte-identical at same offset (%d B)' % len(la))

# ---- part placement checks
ia = post[APPH].index(b'\\section{Problem A: infrared dictionary}')
ib = post[APPH].index(b'\\section{Problem B: replica Ward identity}')
for e in edits:
    if e['file'] == APPH:
        k = post[APPH].index(e['new'])
        assert ia < k < ib, e['name'] + ' not inside Problem A section'
ims = post[APPH].index(b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item')
assert ims < post[APPH].index(edits[0]['new']) < ib
print('placement: all appH edits inside the Problem A section; A4 inside A\'s Missing step')

for f in PINS:
    open(OUT[f], 'wb').write(post[f])
    print('%s PRE  %s %d B' % (f, pk.sha1(pre[f]), len(pre[f])))
    print('%s POST %s %d B  (delta %+d)  -> %s' % (f, pk.sha1(post[f]), len(post[f]), len(post[f]) - len(pre[f]), OUT[f]))
for e in edits:
    print('%s %s line %d: OLD %d B -> NEW %d B' % (e['name'], e['file'].split('/')[-1],
          pk.line_of(post[e['file']], post[e['file']].index(e['new'])), len(e['old']), len(e['new'])))
print('ALL GUARDS PASS')
