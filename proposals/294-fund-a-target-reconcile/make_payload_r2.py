#!/usr/bin/env python3
"""Package 294 r2 payload generator (STRUCTURAL - author only).  Run from the repository root:
    python proposals/294-fund-a-target-reconcile/make_payload_r2.py
1. Reverse-diff: rebuilds the r2 edit source from the pinned r1 source (edits_src_r1.tex) plus the listed
   revision edits, whose text is extracted from the pinned review-r1.md (fenced snippets byte-verbatim; inline
   snippets O2-G and O3 compared modulo source line wrapping), and asserts byte equality with edits_src_r2.tex;
   positive control: dropping any one revision edit must break equality.
2. Pins every PRE file (appH, ch17, ch18 changed; ch06 pinned, unchanged), converts blocks to CRLF, runs
   backslash survival (with control), payload_kit guards with every positive control plus a hard-coded
   chapter guard (with control), per-edit status-token invariance, then applies each edit with
   payload_kit.replace_once and recomputes POST independently by slicing.
3. File invariants, each with a positive control that must FIRE: status-token counts; the verbatim
   Status/Priority/Completion clauses; \\label multisets; ch17 bytes from \\label{sec:ch17-done} to EOF.
Writes only <stem>-spliced-r2.tex into this folder.
"""
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/294-fund-a-target-reconcile'
APPH, CH06, CH17, CH18 = ('chapters/appH-microscopic-proofs.tex', 'chapters/ch06-entanglement-equilibrium.tex',
                          'chapters/ch17-agenda.tex', 'chapters/ch18-epilogue.tex')
PINS = {
    APPH: ('915c9a1ba6dd4171393c8b89073193aaff40638f', 1655209),
    CH06: ('ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611', 26809),
    CH17: ('3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    CH18: ('989de164f20b5fba5d19cb40c75893e443a29a2a', 4472),
}
SRC_PINS = {
    'edits_src_r1.tex': ('9cab634a5aa0b4ff57432e45548ad4ee58ec9bf3', 3719),
    'review-r1.md': ('f0a80340dcb5f5ef0487519c32350a7e776cbee3', 15709),
}
ORDER = ['H1', 'H2', 'H3', 'H4', 'H5', 'C1', 'E1', 'E2']
STATUS_TOKENS = [b'OPEN', b'CRITICAL PATH for the matrix-derived label', b'PROGRAMME CONDITIONAL',
                 b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH', b'DERIVED', b'OPTIONAL']
STATUS_CLAUSE = rb'(?:Status|Priority|Completion):[^.]*\.'
HARDCODED_CH = rb'(?:Chapter|Appendix)~[0-9A-Z](?![a-z\\])'
CRIT = b'\\label{sec:ch17-done}'


def h(b):
    return hashlib.sha1(b).hexdigest()


def ws(b):
    return re.sub(rb'\s+', b' ', b).strip()


def crlf(b):
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


def pinned(name):
    b = open(os.path.join(HERE, name), 'rb').read()
    s, n = SRC_PINS[name]
    assert (h(b), len(b)) == (s, n), 'pin mismatch ' + name
    return b


def parse(src):
    """-> ordered dict id -> [path, old, new] (LF bytes)."""
    blocks, cur = collections.OrderedDict(), None
    for line in src.split(b'\n'):
        if line.startswith(b'@@@ '):
            f = line[4:].split(b' ')
            if f[0] == b'END':
                cur = None
                continue
            eid = f[0].decode()
            if f[-1] == b'OLD':
                blocks[eid] = [f[1].decode(), [], []]
                cur = (eid, 1)
            else:
                cur = (eid, 2)
            continue
        assert cur is not None or line == b'', 'text outside a block: %r' % line
        if cur is not None:
            blocks[cur[0]][cur[1]].append(line)
    for eid in blocks:
        blocks[eid][1] = b'\n'.join(blocks[eid][1])
        blocks[eid][2] = b'\n'.join(blocks[eid][2])
    return blocks


def serialize(blocks):
    out = b''
    for eid, (path, old, new) in blocks.items():
        out += b'@@@ %s %s OLD\n%s\n@@@ %s NEW\n%s\n' % (eid.encode(), path.encode(), old, eid.encode(), new)
    return out + b'@@@ END\n'


def sub1(b, old, new, what):
    assert b.count(old) == 1, (what, b.count(old))
    return b.replace(old, new)


def reverse_diff(r1, review, r2):
    fences = [m.group(1) for m in re.finditer(rb'```latex\n(.*?)\n```', review, re.S)]
    assert len(fences) == 11, len(fences)
    R1o, R1n, R2o, R2n, R3o, R3n, R4n, O1o, O1n, O2o, O2n = fences
    assert R2o.startswith(b'the matrix algebra is the missing') and R3o.startswith(b'the identification demanded')
    assert R4n.startswith(b'Hilbert space') and O1o.startswith(b'matrix-to-modular map') and O2o.startswith(b'and the two')
    g_inline = (b'; and the chain of Problem~G requires an identification of a Presentation-A cut with '
                b'\\(\\partial M\\) without Assumption~\\ref{ass:dictionary} (Section~\\ref{sec:status-G})')
    assert review.count(g_inline) == 1, 'O2-G clause not verbatim in review'
    o3_old, o3_new = b'or the critical-path chains re-derived without it', b'or the other critical-path chains re-derived without it'
    assert review.count(b'`' + o3_old + b'`') == 1 and review.count(b'`' + o3_new + b'`') == 1
    g_src = (b'; and the chain of\nProblem~G requires an identification of a Presentation-A cut with\n'
             b'\\(\\partial M\\) without Assumption~\\ref{ass:dictionary}\n(Section~\\ref{sec:status-G})')
    assert ws(g_src) == ws(g_inline)
    o3_old_src, o3_new_src = b'or the\n        critical-path chains', b'or the\n        other critical-path chains'
    assert ws(o3_old_src + b' re-derived without it') == o3_old and ws(o3_new_src + b' re-derived without it') == o3_new

    def r1_R1(b): b['H3'][2] = sub1(b['H3'][2], R1o, R1n, 'R1')
    def r1_G(b): b['H3'][2] = sub1(b['H3'][2], b'to Presentation~A.\nChapter~\\ref{ch:heat-kernel} computes',
                                   b'to Presentation~A' + g_src + b'.\nChapter~\\ref{ch:heat-kernel} computes', 'O2-G')
    def r1_O2(b): b['H3'][2] = sub1(b['H3'][2], O2o, O2n, 'O2')
    def r1_O1(b): b['H2'][2] = sub1(b['H2'][2], O1o, O1n, 'O1')
    def r1_R4(b): b['C1'][2] = R4n
    def r1_O3(b): b['E1'][2] = sub1(b['E1'][2], o3_old_src, o3_new_src, 'O3')
    def r1_R2(b): b['H4'] = ['chapters/appH-microscopic-proofs.tex', R2o, R2n]
    def r1_R3(b): b['H5'] = ['chapters/appH-microscopic-proofs.tex', R3o, R3n]
    deltas = [('R1', r1_R1), ('O2-G', r1_G), ('O2', r1_O2), ('O1', r1_O1), ('R4', r1_R4), ('O3', r1_O3),
              ('R2/H4', r1_R2), ('R3/H5', r1_R3)]

    def build(skip=None):
        b = parse(r1)
        for name, fn in deltas:
            if name != skip:
                fn(b)
        return serialize(collections.OrderedDict((k, b[k]) for k in ORDER if k in b))

    assert serialize(parse(r1)) == r1, 'serializer does not round-trip r1'
    assert build() == r2, 'r1 + listed edits does NOT reproduce edits_src_r2.tex'
    print('REVERSE-DIFF OK: edits_src_r1.tex + [%s] == edits_src_r2.tex (byte-equal; serializer round-trips r1)'
          % ', '.join(n for n, _ in deltas))
    for name, _ in deltas:
        try:
            alt = build(skip=name)
        except AssertionError:   # a dependent edit no longer applies (O2-G needs R1): also a failure to reproduce
            alt = None
        assert alt != r2, 'reverse-diff control dead for ' + name
    print('REVERSE-DIFF controls: dropping any one of the %d edits breaks equality -> all FIRED' % len(deltas))


def survival(eid, src, pay):
    diff = pk.escape_survival(src, pay)
    assert not diff, (eid, diff)
    m = re.search(rb'\\[A-Za-z]+', pay)
    if m is None:
        assert not re.search(rb'\\[A-Za-z]+', src)
        print('%s backslash-survival CLEAN; control N/A (no control sequence in block)' % eid)
        return
    ctrl = pay[:m.start()] + pay[m.start() + 1:]
    assert pk.escape_survival(src, ctrl), eid + ' survival control dead'
    print('%s backslash-survival CLEAN; CTRL-FIRED (%s)' % (eid, m.group(0).decode()))


def status_counts(b):
    return [b.count(t) for t in STATUS_TOKENS]


def status_clauses(b):
    return re.findall(STATUS_CLAUSE, b)


def labels(b):
    return collections.Counter(re.findall(rb'\\label\{([^}]*)\}', b))


def tail(b):
    assert b.count(CRIT) == 1
    return b[b.index(CRIT):]


def main():
    r1, review = pinned('edits_src_r1.tex'), pinned('review-r1.md')
    r2 = open(os.path.join(HERE, 'edits_src_r2.tex'), 'rb').read()
    assert b'\r' not in r2 and not r2.startswith(b'\xef\xbb\xbf')
    print('source edits_src_r2.tex sha1 %s %d B' % (h(r2), len(r2)))
    reverse_diff(r1, review, r2)
    edits = parse(r2)
    assert list(edits) == ORDER, list(edits)
    pre = {p: pk.read(p, sha1=s, length=n) for p, (s, n) in PINS.items()}
    for p in PINS:
        print('PRE  %s %d B  %s' % (h(pre[p]), len(pre[p]), p))
    post, indep = dict(pre), dict(pre)
    all_labels = pk.chapter_labels()
    for eid, (path, old_lf, new_lf) in edits.items():
        old, new = crlf(old_lf), crlf(new_lf)
        survival(eid + '-OLD', old_lf, old)
        survival(eid + '-NEW', new_lf, new)
        cfg = pk.GuardConfig(start=None, labels=set(all_labels),
                             extra_forbidden=[('hardcoded-chapter', HARDCODED_CH)])
        pk.check_payload(new + b'\r\n', cfg, verbose=False)
        assert 'hardcoded-chapter' in pk.guards(new + b' Chapter~8 \r\n', cfg)
        print('%s guards CLEAN, all positive controls FIRED (incl. hardcoded-chapter)' % eid)
        assert status_counts(old) == status_counts(new), (eid, status_counts(old), status_counts(new))
        n0 = pre[path].count(old)
        post[path] = pk.replace_once(post[path], old, new)
        i = indep[path].find(old)
        assert i >= 0 and indep[path].find(old, i + 1) < 0
        indep[path] = indep[path][:i] + new + indep[path][i + len(old):]
        print('%s %s: OLD occurs %d in PRE; %+d B' % (eid, path, n0, len(new) - len(old)))
    for p in PINS:
        assert post[p] == indep[p], 'independent slicing POST differs for ' + p
        a, b = pre[p], post[p]
        assert status_counts(a) == status_counts(b), p
        assert status_clauses(a) == status_clauses(b), p
        assert labels(a) == labels(b), p
        c1 = b.replace(b'PROGRAMME CONDITIONAL', b'PROGRAMME-CONDITIONAL', 1) if b'PROGRAMME CONDITIONAL' in b else b + b' OPEN'
        assert status_counts(a) != status_counts(c1), 'status-count control dead ' + p
        c2 = b + b'\r\nStatus: DERIVED.\r\n'
        assert status_clauses(a) != status_clauses(c2), 'status-clause control dead ' + p
        lab = next(iter(labels(b)), None)
        c3 = b + (b'\\label{' + lab + b'}' if lab else b'\\label{ctrl-294}')
        assert labels(a) != labels(c3), 'label-multiset control dead ' + p
        print('%s: status counts %s, %d Status/Priority/Completion clauses, %d labels (multiset) unchanged; '
              '3 controls FIRED' % (os.path.basename(p), status_counts(b), len(status_clauses(b)), sum(labels(b).values())))
    t0, t1 = tail(pre[CH17]), tail(post[CH17])
    assert t0 == t1, 'ch17 criterion block changed'
    ctrl = post[CH17][:-3] + b'X' + post[CH17][-2:]
    assert tail(ctrl) != t0, 'criterion control dead'
    print('ch17 from \\label{sec:ch17-done} to EOF byte-identical (%d B, sha1 %s); control FIRED' % (len(t0), h(t0)))
    assert post[CH06] == pre[CH06]
    A = post[APPH]
    for gone in [b'matrix-to-modular map}', b'Until that\r\nidentification is a lemma', b'Until one route is',
                 b'is the missing step of Problem~A', b'the identification demanded in']:
        assert gone not in A, gone
    assert b'dictionary map into the modular Hamiltonian' not in post[CH18]
    assert b'Re-deriving without' not in post[CH17]
    for p in [APPH, CH17, CH18]:
        stem = os.path.basename(p)[:-4]
        out = os.path.join(HERE, stem + '-spliced-r2.tex')
        open(out, 'wb').write(post[p])
        assert not re.search(rb'(?<!\r)\n', post[p]), 'bare LF in POST ' + p
        print('POST %s %d B  %s  (PRE %s %d B, delta %+d)' % (h(post[p]), len(post[p]), p, h(pre[p]), len(pre[p]),
                                                         len(post[p]) - len(pre[p])))
    print('ch06 unchanged: %s %d B' % (h(pre[CH06]), len(pre[CH06])))
    print('GENERATOR OK')


if __name__ == '__main__':
    main()
