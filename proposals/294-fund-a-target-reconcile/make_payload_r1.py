#!/usr/bin/env python3
"""Package 294 r1 payload generator (STRUCTURAL - author only).  Run from the repository root:
    python proposals/294-fund-a-target-reconcile/make_payload_r1.py
Reads the LF source edits_src_r1.tex (blocks '@@@ <id> <file> OLD' / '@@@ <id> NEW'), pins every PRE file
(appH, ch17, ch18 changed; ch06 pinned and left unchanged), converts each block to CRLF, runs the payload_kit
guards with every positive control on each NEW block, a backslash-survival guard per block (with a positive
control), a hard-coded-chapter-number guard, a status-label invariance guard and a label-set invariance guard
(each with a positive control), applies every edit with payload_kit.replace_once (OLD must occur exactly once),
and writes the spliced copies <stem>-spliced-r1.tex into this folder.  Writes nothing outside this folder.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/294-fund-a-target-reconcile'
PINS = {
    'chapters/appH-microscopic-proofs.tex': ('915c9a1ba6dd4171393c8b89073193aaff40638f', 1655209),
    'chapters/ch06-entanglement-equilibrium.tex': ('ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611', 26809),
    'chapters/ch17-agenda.tex': ('3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    'chapters/ch18-epilogue.tex': ('989de164f20b5fba5d19cb40c75893e443a29a2a', 4472),
}
STATUS_TOKENS = [b'OPEN', b'CRITICAL PATH for the matrix-derived label', b'PROGRAMME CONDITIONAL',
                 b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH', b'DERIVED']
HARDCODED_CH = rb'(?:Chapter|Appendix)~[0-9A-Z](?![a-z\\])'


def h(b):
    return hashlib.sha1(b).hexdigest()


def crlf(b):
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


def parse(src):
    blocks, order, cur = {}, [], None
    for line in src.split(b'\n'):
        if line.startswith(b'@@@ '):
            f = line[4:].split(b' ')
            if f[0] == b'END':
                cur = None
                continue
            if f[-1] == b'OLD':
                cur = (f[0].decode(), 'OLD')
                blocks[cur] = []
                order.append((f[0].decode(), f[1].decode()))
            else:
                cur = (f[0].decode(), 'NEW')
                blocks[cur] = []
            continue
        assert cur is not None or line == b'', 'text outside a block: %r' % line
        if cur is not None:
            blocks[cur].append(line)
    out = []
    for eid, path in order:
        old = b'\n'.join(blocks[(eid, 'OLD')])
        new = b'\n'.join(blocks[(eid, 'NEW')])
        out.append((eid, path, old, new))
    return out


def survival(eid, src, pay):
    diff = pk.escape_survival(src, pay)
    print('%s backslash-survival: %s' % (eid, 'CLEAN' if not diff else repr(diff)))
    assert not diff
    m = re.search(rb'\\[A-Za-z]+', pay)
    if m is None:
        assert not re.search(rb'\\[A-Za-z]+', src)
        print('%s backslash-survival control N/A (block has no control sequence)' % eid)
        return
    ctrl = pay[:m.start()] + pay[m.start() + 1:]
    fired = bool(pk.escape_survival(src, ctrl))
    print('%s CTRL-%s backslash-survival (%s)' % (eid, 'FIRED' if fired else 'DEAD', m.group(0).decode()))
    assert fired


def status_counts(b):
    return [b.count(t) for t in STATUS_TOKENS]


def labels(b):
    return sorted(re.findall(rb'\\label\{([^}]*)\}', b))


def main():
    src = open(os.path.join(HERE, 'edits_src_r1.tex'), 'rb').read()
    assert b'\r' not in src and not src.startswith(b'\xef\xbb\xbf')
    print('source edits_src_r1.tex sha1 %s %d B' % (h(src), len(src)))
    edits = parse(src)
    assert [e[0] for e in edits] == ['H1', 'H2', 'H3', 'C1', 'E1', 'E2'], [e[0] for e in edits]
    pre = {p: pk.read(p, sha1=s, length=n) for p, (s, n) in PINS.items()}
    for p in PINS:
        print('PRE  %s %s %d B' % (h(pre[p]), p, len(pre[p])))
    post = dict(pre)
    all_labels = pk.chapter_labels()
    for eid, path, old_lf, new_lf in edits:
        old, new = crlf(old_lf), crlf(new_lf)
        survival(eid + '-OLD', old_lf, old)
        survival(eid + '-NEW', new_lf, new)
        cfg = pk.GuardConfig(start=None, labels=set(all_labels),
                             extra_forbidden=[('hardcoded-chapter', HARDCODED_CH)])
        pk.check_payload(new + b'\r\n', cfg, verbose=False)
        # positive control for the extra guard
        assert 'hardcoded-chapter' in pk.guards(new + b' Chapter~8 \r\n', cfg)
        print('%s guards CLEAN, all positive controls FIRED (incl. hardcoded-chapter)' % eid)
        # the edit must not touch status/priority/completion tokens
        assert status_counts(old) == status_counts(new), (eid, status_counts(old), status_counts(new))
        n0 = pre[path].count(old)
        post[path] = pk.replace_once(post[path], old, new)
        print('%s %s: OLD occurs %d in PRE; %+d B' % (eid, path, n0, len(new) - len(old)))
    # status-token and label invariance per file, with positive controls
    for p in PINS:
        assert status_counts(pre[p]) == status_counts(post[p]), p
        assert labels(pre[p]) == labels(post[p]), p
        ctrl = post[p].replace(b'PROGRAMME CONDITIONAL', b'PROGRAMME-CONDITIONAL', 1) if b'PROGRAMME CONDITIONAL' in post[p] \
            else post[p] + b'OPEN'
        assert status_counts(pre[p]) != status_counts(ctrl), 'status guard dead for ' + p
        lctrl = post[p] + b'\\label{ctrl-294}'
        assert labels(pre[p]) != labels(lctrl), 'label guard dead for ' + p
    print('status-token counts and label sets unchanged in every file; both positive controls FIRED')
    assert post['chapters/ch06-entanglement-equilibrium.tex'] == pre['chapters/ch06-entanglement-equilibrium.tex']
    # the obsolete phrasing is gone from every changed surface
    assert b'matrix-to-modular map}' not in post['chapters/appH-microscopic-proofs.tex']
    assert b'dictionary map into the modular Hamiltonian' not in post['chapters/ch18-epilogue.tex']
    assert b'Until that\r\nidentification is a lemma' not in post['chapters/appH-microscopic-proofs.tex']
    for p in ['chapters/appH-microscopic-proofs.tex', 'chapters/ch17-agenda.tex', 'chapters/ch18-epilogue.tex']:
        stem = os.path.basename(p)[:-4]
        out = os.path.join(HERE, stem + '-spliced-r1.tex')
        open(out, 'wb').write(post[p])
        assert not re.search(rb'(?<!\r)\n', post[p]), 'bare LF in POST ' + p
        print('POST %s %d B  %s  (PRE %s %d B, delta %+d)' % (h(post[p]), len(post[p]), p, h(pre[p]), len(pre[p]),
                                                         len(post[p]) - len(pre[p])))
    print('ch06 unchanged: %s %d B' % (h(pre['chapters/ch06-entanglement-equilibrium.tex']),
                                       len(pre['chapters/ch06-entanglement-equilibrium.tex'])))
    print('GENERATOR OK')


if __name__ == '__main__':
    main()
