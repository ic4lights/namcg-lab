"""Item 184 r1 generator / checker. Run from the repository root:

    python proposals/184-varying-Uent-and-ecg-overstatement/make184.py

Pins PRE (via edit184_r1), writes the three spliced files into the proposal folder, and runs:
kit payload guards with positive controls, backslash survival (src vs payload, pinned token counts,
whole-file backslash accounting, control-byte scan) with injected controls, \\ref/\\eqref resolution
on the spliced tree with a control, status-vocabulary invariance with a control, and a sign check.
"""
import os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, HERE)
import payload_kit as pk
import edit184_r1 as ed

CRLF = b'\r\n'
CMD = rb'\\[A-Za-z]+'

# expected backslash-command multisets of each NEW block (pinned by hand from payload_src_r1.tex)
EXPECTED_NEW = {
    'chapters/ch11-conservation.tex': Counter({b'\\item': 1, b'\\Tent': 1, b'\\mu': 1, b'\\nu': 1,
                                               b'\\mathrm': 3, b'\\int': 1}),
    'chapters/ch10-lorentz-locking.tex': Counter({b'\\Tent': 1, b'\\mu': 1, b'\\nu': 1, b'\\mathrm': 3,
                                                  b'\\int': 1, b'\\eqref': 1}),
    'chapters/ch08-heat-kernel.tex': Counter({b'\\ref': 1}),
}

STATUS_VOCAB = [rb'\bOPEN\b', rb'CRITICAL\s+PATH', rb'PROGRAMME\s+CONDITIONAL', rb'\bDERIVED\b',
                rb'\bOPTIONAL\b', rb'\bCLOSED\b', rb'\bSOLVED\b', rb'\bCOMPLETE\b', rb'Status:',
                rb'Priority:', rb'Completion:', rb'(?i)\bclosed\b', rb'(?i)\bsolved\b']


def ctrl_bytes(b):
    return sum(1 for c in b if (c < 32 and c not in (10, 13)) or c == 127)


def status_counts(b):
    return [len(re.findall(rx, b)) for rx in STATUS_VOCAB]


def raw_new_blocks():
    raw = open(ed.SRC, 'rb').read().replace(CRLF, b'\n')
    return re.findall(rb'@@ FILE ([^\n]+)\n@@ OLD\n.*?\n@@ NEW\n(.*?)\n@@ END', raw, re.S)


def main():
    res = ed.run(write=True)
    labels_pre = pk.chapter_labels()
    ok = True

    # 1. kit payload guards (+ every positive control) on each NEW block
    for rel, (pre, post, old, new, name) in res.items():
        print('== kit guards: %s' % rel)
        cfg = pk.GuardConfig(start=None, labels=set(labels_pre))
        pk.check_payload(new, cfg)

    # 2. backslash survival
    raw = {f.decode(): blk for f, blk in raw_new_blocks()}
    assert set(raw) == set(res)
    for rel, (pre, post, old, new, name) in res.items():
        diff = pk.escape_survival(raw[rel], new)
        assert not diff, (rel, diff)
        got = Counter(re.findall(CMD, new))
        assert got == EXPECTED_NEW[rel], (rel, got)
        # whole-file accounting: every backslash command outside the span survives
        exp = Counter(re.findall(CMD, pre)) - Counter(re.findall(CMD, old)) + Counter(re.findall(CMD, new))
        assert Counter(re.findall(CMD, post)) == exp, rel
        assert post.count(b'\\') == pre.count(b'\\') - old.count(b'\\') + new.count(b'\\')
        assert ctrl_bytes(post) == ctrl_bytes(pre) == 0, rel
        # positive controls: an escape-eaten \int (-> TAB 'nt') must break survival, counts and control-byte scan
        bad = new.replace(b'\\int', b'\tnt') if b'\\int' in new else new.replace(b'\\ref', b'\r' + b'ef')
        assert pk.escape_survival(raw[rel], bad), 'CTRL-DEAD escape-survival'
        assert Counter(re.findall(CMD, bad)) != EXPECTED_NEW[rel], 'CTRL-DEAD token-pin'
        if b'\\int' in new:
            assert ctrl_bytes(bad) > 0, 'CTRL-DEAD control-byte'
        print('backslash survival %s: OK (src==payload, pinned %d cmds, file accounting, ctrl-bytes 0); '
              'CTRL-FIRED escape-survival token-pin%s' % (rel, sum(got.values()),
                                                         ' control-byte' if b'\\int' in new else ''))

    # 3. \ref / \eqref resolution on the spliced tree
    labels_post = set(labels_pre)
    for rel, (pre, post, old, new, name) in res.items():
        labels_post -= set(re.findall(rb'\\label\{([^}]*)\}', pre))
        labels_post |= set(re.findall(rb'\\label\{([^}]*)\}', post))
    assert labels_post == labels_pre, 'label set changed'
    REFRX = rb'\\(?:ref|eqref|autoref|cref|pageref)\{([^}]*)\}'
    for rel, (pre, post, old, new, name) in res.items():
        missing = [r for r in re.findall(REFRX, post) if r not in labels_post]
        assert not missing, (rel, missing)
        ctrl = post + b'\\ref{no-such-label-184}'
        assert [r for r in re.findall(REFRX, ctrl) if r not in labels_post], 'CTRL-DEAD ref'
        print('refs %s: all %d resolve; new refs %r; CTRL-FIRED unresolved-ref' % (
            rel, len(re.findall(REFRX, post)), [r.decode() for r in re.findall(REFRX, new)]))
    for lab in (b'ass:ECG', b'eq:Tent-var'):
        assert lab in labels_pre
        print('label %s defined: yes' % lab.decode())

    # 4. status vocabulary unchanged
    for rel, (pre, post, old, new, name) in res.items():
        assert status_counts(pre) == status_counts(post), rel
        assert status_counts(post + b' OPEN ') != status_counts(pre), 'CTRL-DEAD status'
        print('status vocabulary %s: unchanged %r; CTRL-FIRED status' % (rel, status_counts(post)))

    # 5. sign check: T = -2/sqrt(-g) dS/dg^{mu nu} with S = -int dt U  versus the same rule applied to U
    import sympy as sp
    dU = sp.Symbol('dU_dg')                 # (1/sqrt(-g)) * delta(int dt U)/delta g^{mu nu}
    T_S = -2 * (-dU)                        # eq:Tent-var
    T_U = -2 * dU                           # eq:T-def applied literally to U_ent
    print('sign check: T[S_ent]=%s, T[U_ent literal]=%s, ratio=%s' % (T_S, T_U, sp.simplify(T_U / T_S)))
    assert sp.simplify(T_U / T_S) == -1
    print('MAKE184 ALL CHECKS PASS')


if __name__ == '__main__':
    main()
