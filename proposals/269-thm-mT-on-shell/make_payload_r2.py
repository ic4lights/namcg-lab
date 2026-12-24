"""Item 269 r2 payload generator: ch07 only, two edits (P1 splice of prop:mT-onshell, P2 Strategy pointer).

Usage (repo root): python proposals/269-thm-mT-on-shell/make_payload_r2.py
Applies review-r1 snippets F1-F3 verbatim to payload_prop_r1.tex -> payload_prop_r2.tex; P2 unchanged.
Writes proposals/269-thm-mT-on-shell/ch07-massless-tensor-spliced-r2.tex. Touches nothing else.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

CH07 = 'chapters/ch07-massless-tensor.tex'
PRE_SHA, PRE_LEN = 'e7f71f3156641e3b8f7573992653303fc8915962', 23116
pre = pk.read(CH07, PRE_SHA, PRE_LEN)
print('PRE   %s sha1 %s %d B (pinned, live)' % (CH07, pk.sha1(pre), len(pre)))
assert b'\r\n' in pre and not re.search(rb'(?<!\r)\n', pre), 'PRE not pure CRLF'

ctrl_fired, ctrl_dead = 0, 0


def ctrl(name, fired):
    global ctrl_fired, ctrl_dead
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name)
    if fired: ctrl_fired += 1
    else: ctrl_dead += 1


labels = pk.chapter_labels() | {b'prop:mT-onshell'}
NEW_LABEL = b'prop:mT-onshell'
assert NEW_LABEL not in pk.chapter_labels(), 'label already defined in chapters/'

HTML_ENT = rb'&(?:amp|lt|gt|quot|#\d+|#x[0-9a-fA-F]+|[a-zA-Z]+);'


def extra_checks(name, src, payload):
    # html-entity guard + control
    bad = re.search(HTML_ENT, payload) is not None
    print('html-entity %s: %s' % (name, 'CLEAN' if not bad else 'FOUND'))
    assert not bad
    ctrl('html-entity %s' % name, re.search(HTML_ENT, payload.replace(b' ', b' &amp; ', 1)) is not None)
    # backslash survival vs source, + control (a backslash eaten)
    diff = pk.escape_survival(src, payload)
    print('escape-survival %s: %s' % (name, 'OK' if not diff else diff))
    assert not diff
    mut = re.sub(rb'\\(?=[A-Za-z])', b'', payload, count=1)
    ctrl('backslash-survival %s' % name, bool(pk.escape_survival(src, mut)))


# ---------------- r2: apply review-r1 corrected snippets F1-F3 verbatim to the r1 payload source
review = open(os.path.join(HERE, 'review-r1.md'), 'rb').read().replace(b'\r\n', b'\n')
fences = re.findall(rb'```latex\n(.*?)```', review, re.S)
assert len(fences) == 6, len(fences)
for n in (1, 2, 3):
    assert review.count(b'**(F%d)** Replace:' % n) == 1
# each fence body ends with the newline that precedes the closing ``` (a fence artefact): the snippets are
# sentence-bounded and continue mid-line in the payload, so that single terminal LF is dropped from OLD and NEW
assert all(f.endswith(b'\n') and not f.endswith(b'\n\n') for f in fences)
pairs = [(fences[2 * i][:-1], fences[2 * i + 1][:-1]) for i in range(3)]
# fences appear in the order F1 old/new, F2 old/new, F3 old/new
assert review.index(b'**(F1)**') < review.index(pairs[0][0]) < review.index(b'**(F2)**') < review.index(pairs[1][0]) \
    < review.index(b'**(F3)**') < review.index(pairs[2][0])
src_r1 = open(os.path.join(HERE, 'payload_prop_r1.tex'), 'rb').read()
assert pk.sha1(src_r1) and b'\r' not in src_r1
src_r2 = src_r1
for i, (old, new) in enumerate(pairs, 1):
    assert src_r2.count(old) == 1, 'F%d OLD count %d' % (i, src_r2.count(old))
    src_r2 = src_r2.replace(old, new, 1)
    print('F%d: OLD %d B found once -> NEW %d B (delta %+d)' % (i, len(old), len(new), len(new) - len(old)))


def verbatim(payload, new):
    return payload.count(new) == 1


for i, (old, new) in enumerate(pairs, 1):
    assert verbatim(src_r2, new) and src_r2.count(old) == 0, 'F%d not verbatim' % i
    print('F%d NEW byte-equal in r2 source: yes' % i)
# one-word drift control: a single changed word in each NEW must break the byte-equality check
for i, (old, new) in enumerate(pairs, 1):
    w = re.search(rb'\b(there|tensor|meets)\b', new)
    drift = new[:w.start()] + b'X' + new[w.end():]
    drifted_src = src_r2.replace(new, drift, 1)
    ctrl('drift F%d (one word %r changed)' % (i, w.group(0).decode()), not verbatim(drifted_src, new))
R1_ONLY = [b'five-dimensional space', b'away\nfrom sources', b'the variations used here are those',
           b'the hypotheses are satisfied by a transverse', b'no variation satisfies them']
for ph in R1_ONLY:
    assert ph in src_r1 and ph not in src_r2, ph
    ctrl('r1-only wording present in r1 (%r)' % ph.decode(), ph in src_r1)
print('r1-only wording absent from r2: %d phrases' % len(R1_ONLY))
outsrc = os.path.join(HERE, 'payload_prop_r2.tex')
open(outsrc, 'wb').write(src_r2)
print('payload_prop_r2.tex sha1 %s %d B (LF source)' % (pk.sha1(src_r2), len(src_r2)))

# ---------------- P1: proposition + proof + scope paragraph, before \section{Two transverse-traceless ...}
src1 = src_r2
p1 = pk.to_crlf_payload(src1)
cfg1 = pk.GuardConfig(start=b'\\begin{proposition}[On-shell form of Theorem~\\ref{thm:mT}]',
                      closer=b'(Section~\\ref{sec:status-B}) remains open.\r\n\r\n',
                      closer_token=b'remains open', labels=labels, allow_new_labels=True,
                      max_inline=60,
                      extra_forbidden=[('status-label', rb'(?i)(CRITICAL PATH|PROGRAMME CONDITIONAL|Status:|Priority:)'),
                                       ('closed-word', rb'(?i)\b(closes|closed|solved)\b')])
pk.check_payload(p1, cfg1)
assert p1.count(b'\\label{') == 1 and p1.count(b'\\label{prop:mT-onshell}') == 1
extra_checks('P1', src1, p1)
for name, mut in (('status-label', p1.replace(b'remains open', b'remains open; CRITICAL PATH', 1)),
                  ('closed-word', p1.replace(b'remains open', b'is closed', 1))):
    ctrl('extra %s' % name, name in pk.guards(mut, cfg1))
ANCHOR = b'\\section{Two transverse-traceless polarizations}\r\n'
mid = pk.splice_before(pre, ANCHOR, p1)
pk.splice_report(pre, p1, mid, ANCHOR)

# ---------------- P2: Strategy pointer (replace-once)
old2 = b'normalisation~\\eqref{eq:Top-norm} posited in Theorem~\\ref{thm:mT}.\r\n'
src2 = (b'normalisation~\\eqref{eq:Top-norm} posited in Theorem~\\ref{thm:mT}.\n'
        b'For variations that solve~\\eqref{eq:FP-eom} near the diamond no\n'
        b'normalisation is needed (Proposition~\\ref{prop:mT-onshell}).\n')
new2 = src2.replace(b'\n', b'\r\n')
cfg2 = pk.GuardConfig(start=b'normalisation~', closer=None, labels=labels, allow_new_labels=False,
                      closure_check=True)
# P2 is a line-level replacement (ends with a single CRLF); check the inserted text as a paragraph-shaped probe
pk.check_payload(new2 + b'\r\n', cfg2)
extra_checks('P2', src2, new2)
assert pre.count(old2) == 1 and mid.count(old2) == 1
post = pk.replace_once(mid, old2, new2)
print('edit P2: OLD count 1; old %d B -> new %d B (delta +%d)' % (len(old2), len(new2), len(new2) - len(old2)))

# ---------------- POST checks
assert not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post)
assert len(post) == len(pre) + len(p1) + len(new2) - len(old2)
defs = re.findall(rb'\\label\{([^}]*)\}', post)
assert defs.count(NEW_LABEL) == 1
allL = pk.chapter_labels() | {NEW_LABEL}
for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', post):
    assert lab in allL, lab
print('POST refs all resolve; prop:mT-onshell defined once; refs to it in POST: %d' % post.count(b'\\ref{prop:mT-onshell}'))
# kept text: theorem, remark, eq:Top-norm untouched
for keep in (b'\\label{thm:mT}', b'\\label{eq:Top-norm}', b'normalisation~\\eqref{eq:Top-norm} posited in Theorem~\\ref{thm:mT}.'):
    assert post.count(keep) == 1, keep
try:
    pk.read(CH07, '0' * 40)
    ctrl('teeth: wrong PRE pin rejected', False)
except AssertionError:
    ctrl('teeth: wrong PRE pin rejected', True)
out = os.path.join(HERE, 'ch07-massless-tensor-spliced-r2.tex')
open(out, 'wb').write(post)
print('INS   P1 %d B + P2 %d B = %d B' % (len(p1), len(new2) - len(old2), len(p1) + len(new2) - len(old2)))
print('POST  %s sha1 %s %d B' % (CH07, pk.sha1(post), len(post)))
print('controls: %d CTRL-FIRED (local), %d CTRL-DEAD' % (ctrl_fired, ctrl_dead))
assert ctrl_dead == 0
print('GENERATOR OK')
