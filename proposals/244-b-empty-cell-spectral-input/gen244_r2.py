r"""Item 244 round 2 -- generator: pins, guards, splice accounting, byte report.

Run from the repository root:
    python -I proposals/244-b-empty-cell-spectral-input/gen244_r2.py

Fixes relative to gen244_r1.py (review findings F2, F6, F8):
  F2  the r1 dead control `(splice_before(...) is None if False else True)` never
      called splice_before; it is gone.  Every control below calls the predicate it
      counts, by construction: each predicate is a pure function of bytes and each
      control passes a mutated byte string to that same function.
  F6  the r1 label control mutated `payload.replace(b'\\label{', b'\\label{')`, a
      no-op that could not fire.  The r2 mutation appends a real duplicate label.
  F8  the payload source sha1 is pinned here and re-checked live, the canonical
      payload is shipped, and the "byte report" the r1 docstring promised is now
      actually written (gen244_r2_byte_report.txt).

Writes only gen244_r2_byte_report.txt inside this folder.  In particular it does
NOT write a 1.4 MB spliced copy of appH (the item-243 r2 convention): the splice
is rebuilt in memory here and again, independently, in cert244_r2.py.
"""
import hashlib
import importlib.util
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes((13, 10))
NL = bytes((10,))
BS = bytes((92,))

spec = importlib.util.spec_from_file_location(
    'payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

# the round-2 editor: its needle tables and delta helper are reused, not retyped
espec = importlib.util.spec_from_file_location(
    'edit244_payload_r2', os.path.join(HERE, 'edit244_payload_r2.py'))
ed = importlib.util.module_from_spec(espec)
espec.loader.exec_module(ed)

APP_REL = 'chapters/appH-microscopic-proofs.tex'
AUTHORED = os.path.join(HERE, 'payload_src_r2.tex')
CANON = os.path.join(HERE, 'payload_244_r2_canonical.tex')
P243 = os.path.join(ROOT, 'proposals', '243-b-zero-cell-occupation-generic',
                    'payload_243_r2_canonical.tex')
REPORT = os.path.join(HERE, 'gen244_r2_byte_report.txt')

PRE_SHA1 = '364b0faf9b23d14f388f11ed2260f54c6f015d30'
PRE_LEN = 1384625
SRC_SHA1 = '3a676771a39865fdbbea49fe300d106c1d4417ca'
SRC_LEN = 4802
CANON_SHA1 = 'a9d39b03dbeb4df0433290a2e347fb8b83c9f72f'
CANON_LEN = 4871
R1_CANON_LEN = 4399

ANCHOR = BS + b'paragraph{Which first law is established (conditional; not closure).}'
CLOSER = b'Problem~B remains open and' + CRLF + b'PROGRAMME CONDITIONAL.' + CRLF + CRLF
CLOSER_TOKEN = b'Problem~B remains open'
LABEL = b'eq:per-ray-bessel-sum'

FAILS = []
FIRED = []
NCTRL = [0]
LINES = []


def say(s=''):
    LINES.append(s)
    print(s)


def guard(name, ok, detail=''):
    say(('  OK    ' if ok else '  GUARD-FAIL ') + name + ('  ' + detail if detail else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def control(name, fired):
    NCTRL[0] += 1
    say(('  CTRL-FIRED  ' if fired else '  CTRL-SILENT ') + name)
    if fired:
        FIRED.append(name)
    else:
        FAILS.append('ctrl:' + name)
    return bool(fired)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


cmds = ed.cmds
cdelta = ed.cdelta
dcount = ed.dcount


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


# ------------------------------------------------------------ guard predicates
def q_pins(src, canon):
    """G1: both payload artifacts match their pinned sha1 and length."""
    bad = []
    if sha1(src) != SRC_SHA1:
        bad.append('src-sha1=%s' % sha1(src))
    if len(src) != SRC_LEN:
        bad.append('src-len=%d' % len(src))
    if sha1(canon) != CANON_SHA1:
        bad.append('canon-sha1=%s' % sha1(canon))
    if len(canon) != CANON_LEN:
        bad.append('canon-len=%d' % len(canon))
    return bad


def q_bytes(src, canon):
    """G1b: authored is LF-only ASCII without BOM or trailing newline; canonical is
    exactly kit.to_crlf_payload(authored) and ends in one blank line."""
    bad = []
    if bytes((13,)) in src:
        bad.append('src-has-CR')
    if src.startswith(codecs_bom()):
        bad.append('src-bom')
    if src.endswith(NL):
        bad.append('src-trailing-newline')
    if any(c > 127 for c in src) or any(c > 127 for c in canon):
        bad.append('non-ascii')
    if canon != kit.to_crlf_payload(src):
        bad.append('canon!=to_crlf_payload(src)')
    if not canon.endswith(CRLF + CRLF):
        bad.append('canon-no-blank-join')
    if re.search(rb'(?<!\r)\n', canon):
        bad.append('canon-bare-lf')
    return bad


def codecs_bom():
    return bytes((0xEF, 0xBB, 0xBF))


def q_start(p):
    """G3a: the payload opens with the single paragraph token that splice_before
    anchors on, and that token occurs exactly once."""
    bad = []
    if not p.startswith(BS + b'paragraph{'):
        bad.append('no-leading-paragraph')
    if p.count(BS + b'paragraph{') != 1:
        bad.append('paragraph-count=%d' % p.count(BS + b'paragraph{'))
    return bad


def q_closer(p):
    """G3b: the scoped closer survives byte-identically and PROGRAMME CONDITIONAL
    occurs exactly once, at the end."""
    bad = []
    if p.count(CLOSER) != 1:
        bad.append('closer-count=%d' % p.count(CLOSER))
    if p.count(CLOSER_TOKEN) != 1:
        bad.append('closer-token-count=%d' % p.count(CLOSER_TOKEN))
    if p.count(b'PROGRAMME CONDITIONAL') != 1:
        bad.append('pc-count=%d' % p.count(b'PROGRAMME CONDITIONAL'))
    if not p.endswith(CLOSER):
        bad.append('does-not-end-with-closer')
    return bad


def q_no_status(p):
    """G3c: no status, priority or completion classification string is introduced."""
    bad = []
    for tok in (b'Status:', b'Priority:', b'Completion:', b'CLOSED', b'Resolved'):
        if tok in p:
            bad.append('label-string:' + tok.decode())
    return bad


def q_no_closure(p):
    """G3d: no closure claim.  The payload may say what is NOT established; it may
    not say Problem B is closed, solved or now proved."""
    bad = []
    for tok in (b'is now established', b'is closed', b'closes Problem', b'closes the problem',
                b'Problem~B is solved', b'is now proved', b'we have proved Problem',
                b'fully established', b'complete proof of'):
        if tok in p:
            bad.append('closure-claim:' + tok.decode())
    return bad


def q_refs(p, labels, label_counts):
    """G3e: the only cross-reference surface is the three eqref to one label that
    is defined exactly once in chapters/; no new label, ref or cite is introduced."""
    bad = []
    if BS + b'label{' in p:
        bad.append('payload-defines-a-label')
    if BS + b'ref{' in p:
        bad.append('payload-uses-ref')
    if BS + b'cite' in p:
        bad.append('payload-uses-cite')
    eqs = re.findall(re.escape(BS + b'eqref{') + rb'([^}]*)\}', p)
    if len(eqs) != 3:
        bad.append('eqref-count=%d' % len(eqs))
    for t in eqs:
        if t != LABEL:
            bad.append('eqref-target:' + t.decode())
    if LABEL not in labels:
        bad.append('label-not-defined-in-chapters')
    if label_counts.get(LABEL, 0) != 1:
        bad.append('label-defined-%d-times' % label_counts.get(LABEL, 0))
    return bad


def q_corrections(p):
    """G3f: the review's corrections are present and the r1 defects are gone."""
    return ed.g_forbidden_required(p.replace(CRLF, NL))


def q_escape(p, p1):
    """G4: item-144 escape survival and "nothing else changed".  The command-token
    delta of the r2 canonical payload against the r1 canonical payload is exactly
    the hand-predicted set; the inline-math delimiters gain exactly three each."""
    bad = []
    d = cdelta(cmds(p), cmds(p1))
    want = {BS + b'theta': -1, BS + b'arccos': 1, BS + b'operatorname': 1, BS + b'eta': 2}
    if d != want:
        bad.append('cmd-delta=%r' % ({k.decode(): v for k, v in d.items()}))
    for tok, n in ((BS + b'(', 3), (BS + b')', 3)):
        if dcount(p, tok) - dcount(p1, tok) != n:
            bad.append('delim-delta:%s' % tok.decode())
    if dcount(p, BS + b'(') != dcount(p, BS + b')'):
        bad.append('inline-math-unbalanced')
    if bytes((13, 10)) not in p:
        bad.append('not-crlf')
    return bad


def q_splice(pre, canon, anchor, p243):
    """G5: live PRE pin, unique anchor preceded by a CRLF blank line, payload absent
    from PRE, item-243 payload strictly before the anchor, and a round-trip splice
    whose length accounting is recomputed independently by slicing."""
    bad = []
    if sha1(pre) != PRE_SHA1:
        bad.append('pre-sha1=%s' % sha1(pre))
    if len(pre) != PRE_LEN:
        bad.append('pre-len=%d' % len(pre))
    if pre.count(anchor) != 1:
        bad.append('anchor-count=%d' % pre.count(anchor))
        return bad
    i = pre.index(anchor)
    if pre[i - 4:i] != CRLF + CRLF:
        bad.append('anchor-not-preceded-by-blank')
    if pre.count(canon) != 0:
        bad.append('payload-already-in-pre')
    if not p243 or pre.count(p243) != 1:
        bad.append('item243-payload-count=%d' % (pre.count(p243) if p243 else -1))
        return bad
    j = pre.index(p243)
    if j + len(p243) > i:
        bad.append('item243-not-before-anchor')
    post = pre[:i] + canon + pre[i:]
    if post[:i] + post[i + len(canon):] != pre:
        bad.append('round-trip-failed')
    if len(post) != PRE_LEN + CANON_LEN:
        bad.append('post-len=%d' % len(post))
    if post.count(anchor) != 1 or post.count(canon) != 1:
        bad.append('post-counts')
    return bad
def label_counts(root):
    out = {}
    chap = os.path.join(root, 'chapters')
    for dp, _, fs in os.walk(chap):
        for f in fs:
            if f.endswith('.tex'):
                b = rd(os.path.join(dp, f))
                for m in re.findall(rb'\\label\{([^}]*)\}', b):
                    out[m] = out.get(m, 0) + 1
    return out


def main():
    src = rd(AUTHORED)
    canon = rd(CANON)
    pre = rd(os.path.join(ROOT, APP_REL))
    p243 = rd(P243) if os.path.exists(P243) else b''
    src1 = rd(os.path.join(HERE, 'payload_src_r1.tex'))
    p1 = kit.to_crlf_payload(src1)          # r1 canonical, recomputed live

    say('== live pins ==')
    guard('payload_src_r2.tex pinned', sha1(src) == SRC_SHA1 and len(src) == SRC_LEN,
          'sha1 %s  %d B' % (sha1(src), len(src)))
    guard('payload_244_r2_canonical.tex pinned', sha1(canon) == CANON_SHA1 and len(canon) == CANON_LEN,
          'sha1 %s  %d B  %d CRLF' % (sha1(canon), len(canon), canon.count(CRLF)))
    guard('appH PRE pinned live', sha1(pre) == PRE_SHA1 and len(pre) == PRE_LEN,
          'sha1 %s  %d B  %d CRLF' % (sha1(pre), len(pre), pre.count(CRLF)))
    guard('r1 canonical recomputed live', len(p1) == R1_CANON_LEN, '%d B' % len(p1))
    guard('item-243 canonical payload readable', len(p243) > 0, '%d B' % len(p243))

    say('== guards ==')
    guard('G1 payload pins', not q_pins(src, canon))
    guard('G1b byte invariants', not q_bytes(src, canon))
    guard('G3a leading paragraph token', not q_start(canon))
    guard('G3b scoped closer intact', not q_closer(canon))
    guard('G3c no status/priority/completion string', not q_no_status(canon))
    guard('G3d no closure claim', not q_no_closure(canon))
    labels = kit.chapter_labels(ROOT)
    lc = label_counts(ROOT)
    guard('G3e reference surface', not q_refs(canon, labels, lc),
          'label %s defined %d time(s)' % (LABEL.decode(), lc.get(LABEL, 0)))
    guard('G3f review corrections present', not q_corrections(canon))
    guard('G4 escape survival / nothing else changed', not q_escape(canon, p1))
    guard('G5 splice accounting', not q_splice(pre, canon, ANCHOR, p243))

    say('== kit guards (fail-closed) ==')
    cfg = kit.GuardConfig(start=BS + b'paragraph{', closer=CLOSER, closer_token=CLOSER_TOKEN,
                          labels=labels, cite_keys=None, ascii_only=True,
                          allow_new_labels=False, max_inline=90, closure_check=True,
                          escape_checks=True, allow_inline_split=False)
    bad = kit.guards(canon, cfg)
    guard('kit guards clean', not bad, repr(bad))
    kctrl = kit.positive_controls(canon, cfg)
    dead = [nm for nm, mut in kctrl.items() if nm not in kit.guards(mut, cfg)]
    guard('kit positive controls all fire', not dead, repr(dead))

    say('== injected positive controls (each calls the counted predicate) ==')
    control('ctrl G1 a one-byte payload mutation is caught',
            bool(q_pins(src, canon + b' ')))
    control('ctrl G1b an injected CR in the source is caught',
            bool(q_bytes(src.replace(b'empty.', b'empty.' + bytes((13,))), canon)))
    control('ctrl G3a a mutated opening token is caught',
            bool(q_start(canon.replace(BS + b'paragraph{', BS + b'chapter{', 1))))
    control('ctrl G3b a mutated closer is caught',
            bool(q_closer(canon.replace(b'PROGRAMME CONDITIONAL.', b'PROGRAMME CONDITIONAL, closed.'))))
    control('ctrl G3b a deleted closer is caught',
            bool(q_closer(canon.replace(CLOSER, b'', 1))))
    control('ctrl G3c an inserted Status: string is caught',
            bool(q_no_status(canon + b'Status: OPEN' + CRLF)))
    control('ctrl G3d an inserted closure claim is caught',
            bool(q_no_closure(canon + b'Problem~B is now established.' + CRLF)))
    control('ctrl G3e an appended duplicate label is caught (the r6 no-op mutation replaced)',
            bool(q_refs(canon + NL + BS + b'label{' + LABEL + b'}' + NL, labels, lc)))
    control('ctrl G3e an eqref to a different label is caught',
            bool(q_refs(canon.replace(BS + b'eqref{' + LABEL + b'}', BS + b'eqref{eq:other}', 1),
                        labels, lc)))
    control('ctrl G3e a deleted eqref is caught',
            bool(q_refs(canon.replace(BS + b'eqref{' + LABEL + b'}', b'', 1), labels, lc)))
    control('ctrl G3e an inserted ref command is caught (r1 left this guard-only)',
            bool(q_refs(canon + NL + BS + b'ref{' + LABEL + b'}' + NL, labels, lc)))
    control('ctrl G3e an inserted cite command is caught (r1 left this guard-only)',
            bool(q_refs(canon + NL + BS + b'cite{key}' + NL, labels, lc)))
    control('ctrl G3f an inserted r1 forbidden string is caught',
            bool(q_corrections(canon + b' redistributed by the shear.' + CRLF)))
    control('ctrl G3f a deleted r2 required string is caught',
            bool(q_corrections(canon.replace(ed.REQUIRED[3][1], b'', 1))))
    control('ctrl G4 a dropped backslash is caught',
            bool(q_escape(canon.replace(BS + b'operatorname{sech}', b'operatorname{sech}'), p1)))
    # a no-op mutation would be a silent control (the r1 F6 defect): the r2
    # payload no longer contains \theta, so the mutation substitutes a
    # command that is present, changing two tokens of the delta at once.
    control('ctrl G4 a substituted command is caught',
            bool(q_escape(canon.replace(BS + b'operatorname{sech}',
                                          BS + b'mathrm{sech}'), p1)))
    control('ctrl G5 a duplicated anchor is caught',
            bool(q_splice(pre + ANCHOR, canon, ANCHOR, p243)))
    control('ctrl G5 a missing anchor is caught',
            bool(q_splice(pre.replace(ANCHOR, b'', 1), canon, ANCHOR, p243)))
    control('ctrl G5 an item-243 payload placed after the anchor is caught',
            bool(q_splice(pre[:pre.index(ANCHOR)] + p243 + pre[pre.index(ANCHOR):],
                          canon, ANCHOR, p243)))

    say('== splice accounting (recomputed by slicing) ==')
    i = pre.index(ANCHOR)
    post = pre[:i] + canon + pre[i:]
    post_len_independent = len(pre[:i]) + len(canon) + len(pre[i:])
    anchor_line = pre[:i].count(NL) + 1
    post_sha1 = sha1(post)
    guard('round-trip splice', post[:i] + post[i + len(canon):] == pre)
    guard('POST length accounting', len(post) == post_len_independent == PRE_LEN + CANON_LEN,
          'POST %d = PRE %d + payload %d' % (len(post), PRE_LEN, CANON_LEN))
    guard('anchor placement', anchor_line == 2528 and pre[i - 4:i] == CRLF + CRLF,
          'anchor at byte %d, line %d' % (i, anchor_line))

    say('== byte report (the r1 docstring promised this; F8) ==')
    rows = [
        ('appH PRE  (chapters/appH-microscopic-proofs.tex)', len(pre), sha1(pre), 'CRLF %d' % pre.count(CRLF)),
        ('payload_src_r2.tex (authored, LF)', len(src), sha1(src), 'LF %d' % src.count(NL)),
        ('payload_244_r2_canonical.tex', len(canon), sha1(canon), 'CRLF %d' % canon.count(CRLF)),
        ('payload canonical, r1 (superseded)', len(p1), sha1(p1), 'CRLF %d' % p1.count(CRLF)),
        ('appH POST (predicted, in memory)', len(post), post_sha1, 'not written to disk'),
    ]
    for name, n, h, extra in rows:
        say('  %-46s %8d B  sha1 %s  %s' % (name, n, h, extra))
    say('  POST - PRE = %+d B = payload bytes; anchor line %d; POST sha1 %s'
        % (len(post) - PRE_LEN, anchor_line, post_sha1))
    with open(REPORT, 'wb') as f:
        f.write((chr(10).join(LINES) + chr(10)).encode('ascii'))

    say('')
    say('RESULT  guards failed: %d   controls fired: %d of %d injected   kit controls: %d'
        % (len(FAILS), len(FIRED), NCTRL[0], len(kctrl)))
    if FAILS:
        say('  failures: ' + repr(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
