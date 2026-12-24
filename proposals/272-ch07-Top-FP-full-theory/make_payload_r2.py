"""Item 272 r2 generator (run from the repo root):

    python proposals/272-ch07-Top-FP-full-theory/make_payload_r2.py

Applies the three replace-once edits of edits_r2.txt (E1, E2: ch07; E3: appH) to the live, pinned PREs.
r2-specific guards, each with an injected positive control:
  * F2/F3 snippet fidelity: the three ```latex fences of the "## Corrected snippet" section of review-r1.md
    are extracted; edits_r2 must equal edits_r1 with exactly the two E2 spans and the first E3 sentence
    replaced by those fences (byte equality), and E1 / all OLDs must be unchanged from r1.
    Drift control: a one-byte mutation of each fence must break the equality.
  * F1 display accounting: the eq:Top-FP display differs PRE->POST only by removal of the trailing comma
    after \\Sigma_{\\rho\\mu\\nu}; eq:Top-improved and eq:Top-norm displays are byte-identical.
    Controls: an extra mutation of the POST display must fire each check.
  * r1-only wording absent from POST (controls: the same strings are present in the r1 spliced files).
  * labels sec:ch7-area and thm:mT (new \\ref of F3) exist in the chapter label set.
Kit guards + every kit positive control on each NEW fragment; extra guards with controls: html-entity,
backslash survival, label multiset. OLD count == 1 in PRE, NEW count == 1 in POST.
Writes ch07-massless-tensor-spliced-r2.tex and appH-microscopic-proofs-spliced-r2.tex in this folder.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/272-ch07-Top-FP-full-theory'
F7 = 'chapters/ch07-massless-tensor.tex'
FH = 'chapters/appH-microscopic-proofs.tex'
PINS = {F7: ('0f94c11d25654e6c1f33da7a9be830f8cb9f31bb', 27976),
        FH: ('c1a420e0758fbd852f11d827b71462e728be3045', 1529435)}
HTML_ENTITY = rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9A-Fa-f]+);'
OUT = {F7: 'ch07-massless-tensor-spliced-r2.tex', FH: 'appH-microscopic-proofs-spliced-r2.tex'}
OUT_R1 = {F7: 'ch07-massless-tensor-spliced-r1.tex', FH: 'appH-microscopic-proofs-spliced-r1.tex'}
nctrl = [0]


def ctrl(name, fired):
    print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name
    nctrl[0] += 1


def parse(src):
    return [(m.group(1), m.group(2), m.group(3)) for m in
            re.finditer(r'@@@ FILE (\S+)\n@@@ OLD\n(.*?)\n@@@ NEW\n(.*?)\n@@@ END', src, re.S)]


def crlf(s):
    b = s.encode('utf-8')
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


def rd(name):
    s = open(os.path.join(HERE, name), 'rb').read().decode('utf-8')
    assert '\r' not in s
    return s


# ---------------- snippet fidelity (F2, F3)
rev = open(os.path.join(HERE, 'review-r1.md'), 'rb').read().decode('utf-8').replace('\r\n', '\n')
print('review-r1.md sha1 %s' % pk.sha1(open(os.path.join(HERE, 'review-r1.md'), 'rb').read()))
assert rev.count('## Corrected snippet') == 1
FENCES = re.findall(r'```latex\n(.*?)\n```', rev[rev.index('## Corrected snippet'):], re.S)
assert len(FENCES) == 3, len(FENCES)
R1_E2A = ('is therefore not a consequence of~\\eqref{eq:T-def} for the full\n'
          'theory. It is a posited form: the Euler--Lagrange expression with unit\n'
          'coefficient, plus the divergence of a superpotential')
R1_E2B = ('The case \\(\\Sigma_{\\rho\\mu\\nu}=0\\), which the\n'
          'second reading gives for \\(c=2\\), is the bulk response')
R1_E3A = ('Here \\(\\delta\\langle T^{\\mathrm{op}}_{\\mu\\nu}\\rangle\\) has the sign of the stress that the '
          'field equation of the block assigns to its sources, \\(\\lambda=-2/c\\) in the remark that follows '
          'Theorem~\\ref{thm:mT}.')
r1 = parse(rd('edits_r1.txt'))
src = rd('edits_r2.txt')
blocks = parse(src)
assert len(blocks) == 3 and src.count('@@@ FILE') == 3
assert [b[0] for b in blocks] == [F7, F7, FH]


def fidelity(fences):
    """True iff edits_r2 == edits_r1 with the reviewed spans replaced by the given fences, byte for byte."""
    f0, f1, f2 = fences
    ok = all(r1[k][0] == blocks[k][0] and r1[k][1] == blocks[k][1] for k in range(3))  # files + OLDs
    ok &= r1[0][2] == blocks[0][2]                                                       # E1 unchanged
    ok &= r1[1][2].count(R1_E2A) == 1 and r1[1][2].count(R1_E2B) == 1
    ok &= r1[1][2].replace(R1_E2A, f0).replace(R1_E2B, f1) == blocks[1][2]
    ok &= r1[2][2].count(R1_E3A) == 1
    ok &= r1[2][2].replace(R1_E3A, f2) == blocks[2][2]
    ok &= ('\n' + f0 + '\n') in ('\n' + blocks[1][2] + '\n')   # fence 1 occupies whole lines
    return ok


assert fidelity(FENCES)
print('snippet fidelity: edits_r2 == edits_r1 with E2 fences 1,2 and E3 fence 3 substituted (byte-equal)')
for k in range(3):
    drift = list(FENCES)
    drift[k] = drift[k][:-1] + chr(ord(drift[k][-1]) ^ 1)
    ctrl('snippet-drift fence %d' % (k + 1), not fidelity(drift))
# second E3 sentence unchanged
E3B = 'With the sign of Equation~\\eqref{eq:T-def}, applied through'
assert r1[2][2][r1[2][2].index(E3B):] == blocks[2][2][blocks[2][2].index(E3B):]
print('E3 second sentence byte-identical to r1')

pre = {f: pk.read(f, sha1=s, length=n) for f, (s, n) in PINS.items()}
for f in pre:
    print('PRE %s %s %d B' % (f, pk.sha1(pre[f]), len(pre[f])))
labels = pk.chapter_labels()
for lab in ('sec:ch7-area', 'thm:mT', 'sec:ch7-stress', 'sec:status-B', 'eq:T-def', 'prop:ward',
            'ch:conservation', 'eq:FP-eom'):
    assert lab.encode() in labels, lab
print('labels present: sec:ch7-area thm:mT sec:ch7-stress sec:status-B eq:T-def prop:ward ch:conservation eq:FP-eom')
ctrl('label-present (no-such-label-kit absent)', b'no-such-label-kit' not in labels)


def extra_guards(new_b, old_b, new_src):
    bad = []
    if re.search(HTML_ENTITY, new_b): bad.append('html-entity')
    if pk.escape_survival(new_src.encode('utf-8'), new_b): bad.append('backslash-survival')
    if sorted(re.findall(rb'\\label\{[^}]*\}', new_b)) != sorted(re.findall(rb'\\label\{[^}]*\}', old_b)):
        bad.append('label-multiset')
    return bad


post = dict(pre)
for k, (f, old, new) in enumerate(blocks, 1):
    ob, nb = crlf(old), crlf(new)
    print('--- E%d %s  OLD %d B, NEW %d B' % (k, f, len(ob), len(nb)))
    print('OLD count in PRE: %d' % pre[f].count(ob))
    assert pre[f].count(ob) == 1
    cfg = pk.GuardConfig(start=None, labels=labels, allow_new_labels=True,
                         cite_keys=pk.bib_keys(open('bib/namcg.bib', 'rb').read()))
    pk.check_payload(nb + b'\r\n', cfg)
    nctrl[0] += len(pk.positive_controls(nb + b'\r\n', cfg))
    bad = extra_guards(nb, ob, new)
    print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
    assert not bad
    ctrls = {'html-entity': nb + b' &amp; ',
             'backslash-survival': nb.replace(b'\\mu', b'\r\nu', 1) if b'\\mu' in nb else nb.replace(b'\\', b'', 1),
             'label-multiset': nb + b'\\label{kit-x}'}
    for name, mut in ctrls.items():
        ctrl(name, name in extra_guards(mut, ob, new))
    post[f] = pk.replace_once(post[f], ob, nb)
    print('NEW count in POST: %d' % post[f].count(nb))
    assert post[f].count(nb) == 1


# ---------------- F1 display accounting
def display(data, label):
    lb = b'\\label{' + label + b'}'
    assert data.count(lb) == 1
    i = data.index(lb)
    a = data.rindex(b'\\begin{equation}', 0, i)
    z = data.index(b'\\end{equation}', i) + len(b'\\end{equation}')
    return data[a:z]


SIG_C, SIG = b'\\Sigma_{\\rho\\mu\\nu},', b'\\Sigma_{\\rho\\mu\\nu}'


def f1_ok(pre7, post7):
    dp, dq = display(pre7, b'eq:Top-FP'), display(post7, b'eq:Top-FP')
    ok = dp.count(SIG_C) == 1 and dq == dp.replace(SIG_C, SIG) and len(dp) - len(dq) == 1
    for lab in (b'eq:Top-improved', b'eq:Top-norm'):
        ok &= display(pre7, lab) == display(post7, lab)
    return ok


assert f1_ok(pre[F7], post[F7])
print('F1: eq:Top-FP display = PRE display minus the trailing comma after \\Sigma_{\\rho\\mu\\nu} (-1 B); '
      'eq:Top-improved, eq:Top-norm byte-identical')
d = display(post[F7], b'eq:Top-FP')
ctrl('F1 extra change in eq:Top-FP', not f1_ok(pre[F7], post[F7].replace(d, d.replace(b'm_T^2', b'm^2'))))
ctrl('F1 comma kept in eq:Top-FP', not f1_ok(pre[F7], post[F7].replace(d, d.replace(SIG, SIG_C))))
d = display(post[F7], b'eq:Top-improved')
ctrl('F1 change in eq:Top-improved', not f1_ok(pre[F7], post[F7].replace(d, d.replace(b'T_{\\mu\\nu}.', b'T_{\\mu\\nu},'))))
d = display(post[F7], b'eq:Top-norm')
ctrl('F1 change in eq:Top-norm', not f1_ok(pre[F7], post[F7].replace(d, d.replace(b'\\end{equation}', b' \\end{equation}'))))

# ---------------- r1-only wording absent
R1_ONLY = {F7: [b'theory. It is a posited form', b'), which the\r\nsecond reading gives for'],
           FH: [b'has the sign of the stress that the field equation']}
R2_ONLY = {F7: [b'except for \\(\\Sigma_{\\rho\\mu\\nu}=0\\) in the second reading',
                b'The case \\(\\Sigma_{\\rho\\mu\\nu}=0\\) is the bulk response'],
           FH: [b'is taken with the sign of the stress', b'with \\(c\\) as in Section~\\ref{sec:ch7-area}.']}
for f in post:
    r1post = open(os.path.join(HERE, OUT_R1[f]), 'rb').read()
    for s in R1_ONLY[f]:
        assert post[f].count(s) == 0
        ctrl('r1-only wording present in r1 POST: %r' % s[:30], r1post.count(s) == 1)
    for s in R2_ONLY[f]:
        assert post[f].count(s) == 1 and pre[f].count(s) == 0
print('r1-only wording absent from POST; r2 wording present once')

for f in post:
    d = post[f]
    assert b'\n' not in d.replace(b'\r\n', b'') and b'\r' not in d.replace(b'\r\n', b''), 'EOL'
    assert not d.startswith(b'\xef\xbb\xbf')
    assert sorted(re.findall(rb'\\label\{([^}]*)\}', d)) == sorted(re.findall(rb'\\label\{([^}]*)\}', pre[f]))
    open(os.path.join(HERE, OUT[f]), 'wb').write(d)
    print('POST %s %s %d B (delta %+d)  CRLF-only, no BOM, labels unchanged' % (f, pk.sha1(d), len(d), len(d) - len(pre[f])))
for k, (f, old, new) in enumerate(blocks, 1):
    print('E%d PRE line %d' % (k, pk.line_of(pre[f], pre[f].index(crlf(old)))))
print('controls fired: %d' % nctrl[0])
print('GENERATOR OK')
