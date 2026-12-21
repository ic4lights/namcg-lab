"""Item 243 r2 -- assemble verify243_r2_symbolic.py and verify243_r2.py from the
pinned r1 scripts plus the r2 fragments.

Why an assembler instead of hand-editing: the r1 verify scripts are pinned in
proposal-r1.md (symbolic sha1 64aecb80891f811e..., numeric sha1 ddd74574f255d14e...).
Editing them in place would break those pins; the r2 scripts must instead be
supersets so that one command reproduces every r1 number AND the new r2 checks.
The assembler therefore splices, asserts every marker occurs EXACTLY ONCE, and
verifies that the inherited r1 text survives verbatim in the r2 output.

Every splice has an injected positive control that must abort the build.

Run: python -I build243_r2_verify.py
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FAIL = []


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def read(name):
    with open(os.path.join(HERE, name), 'rb') as fh:
        return fh.read()


def write(name, data):
    with open(os.path.join(HERE, name), 'wb') as fh:
        fh.write(data)
    print('  wrote %-30s %7d B  sha1 %s  lf %d' % (name, len(data), sha1(data),
                                                    data.count(b'\n')))


def block(text, name, marker, report=True):
    """Extract a block delimited by `# ==== NAME ====` ... `# ==== END NAME ====`."""
    open_m = ('# ==== %s ====' % marker).encode()
    close_m = ('# ==== END %s ====' % marker).encode()
    if text.count(open_m) != 1 or text.count(close_m) != 1:
        if report:
            FAIL.append('%s: markers not unique (%d/%d)' % (name, text.count(open_m),
                                                            text.count(close_m)))
        return None
    i = text.index(open_m) + len(open_m)
    j = text.index(close_m)
    return text[i:j].strip(b'\n') + b'\n'


def splice_once(data, marker, replacement, name, what):
    if data.count(marker) != 1:
        FAIL.append('%s: %s marker count %d (need 1)' % (name, what, data.count(marker)))
        return None
    return data.replace(marker, replacement, 1)


SYM_SRC = 'verify243_r1_symbolic.py'
NUM_SRC = 'verify243_r1.py'
SYM_FRAG = 'frag243_r2_symbolic.py'
NUM_FRAG = 'frag243_r2_numeric.py'
SYM_OUT = 'verify243_r2_symbolic.py'
NUM_OUT = 'verify243_r2.py'

SUMMARY_MARK = (b"print()\n"
                b"print('=' * 78)\n"
                b"print(f'SUMMARY: {len(PASS)} PASS, {len(FAIL)} FAIL')\n")

W4_START = b"ok4 = True\n"
W4_END = b"      'and no positive certified root below the first free lattice point', ok4)\n"

print('=' * 78)
print('build243_r2_verify')
print('=' * 78)

print()
print('-- inputs --')
sym_src = read(SYM_SRC)
num_src = read(NUM_SRC)
sym_frag = read(SYM_FRAG)
num_frag = read(NUM_FRAG)
for nm, dat in ((SYM_SRC, sym_src), (NUM_SRC, num_src),
                (SYM_FRAG, sym_frag), (NUM_FRAG, num_frag)):
    print('  %-28s %7d B  sha1 %s' % (nm, len(dat), sha1(dat)))

print()
print('-- positive controls (each must FIRE) --')
ctrl = sym_src.replace(SUMMARY_MARK, SUMMARY_MARK + SUMMARY_MARK, 1)
print('  CTRL-SUMMARY-duplicated:  %s' % ('FIRED' if ctrl.count(SUMMARY_MARK) != 1
                                          else 'DEAD'))
if ctrl.count(SUMMARY_MARK) == 1:
    FAIL.append('CTRL-SUMMARY-duplicated is DEAD')
ctrl2 = num_src.replace(W4_START, b'ok4 = False\n', 1)
print('  CTRL-W4-marker-moved:     %s' % ('FIRED' if ctrl2.count(W4_START) != 1
                                          else 'DEAD'))
if ctrl2.count(W4_START) == 1:
    FAIL.append('CTRL-W4-marker-moved is DEAD')
ctrl3 = num_src.replace(W4_END, b'', 1)
print('  CTRL-W4end-marker-lost:   %s' % ('FIRED' if ctrl3.count(W4_END) != 1
                                          else 'DEAD'))
if ctrl3.count(W4_END) == 1:
    FAIL.append('CTRL-W4end-marker-lost is DEAD')
ctrl4 = block(num_frag, NUM_FRAG, 'NO-SUCH-BLOCK', report=False)
print('  CTRL-FRAG-markers:        %s' % ('FIRED' if ctrl4 is None else 'DEAD'))
if ctrl4 is not None:
    FAIL.append('CTRL-FRAG-markers is DEAD')
ctrl5 = num_frag.replace(b'# ==== APPEND CHECKS ====', b'', 1)
ctrl5b = block(ctrl5, NUM_FRAG, 'APPEND CHECKS', report=False)
print('  CTRL-FRAG-append-lost:    %s' % ('FIRED' if ctrl5b is None else 'DEAD'))
if ctrl5b is not None:
    FAIL.append('CTRL-FRAG-append-lost is DEAD')

print()
print('-- %s --' % SYM_OUT)
head_old = b'"""Item 243 r1 - symbolic verification (sympy).\n'
head_new = (b'"""Item 243 r2 - symbolic verification (sympy).\n'
            b'\n'
            b'V1-V9   unchanged from verify243_r1_symbolic.py (review-r1 verified them\n'
            b'        sound; re-run here so that one command reproduces every r1 number).\n'
            b'V10-V13 ADDED in r2 for review-r1 Finding 1 (correction S1: the corrected\n'
            b'        coefficient identities, the mu=1/2 endpoint, the monotonicity chain)\n'
            b'        and Finding 3 (correction S3: the eta != 0 occupancy equivalence,\n'
            b'        the eta = 0 free-lattice exception, the threshold series).\n'
            b'Teeth: V10c, V10d, V11d, V13c and V13f are positive controls that FAIL if\n'
            b'the corresponding r1 statement were true.\n')
out = sym_src.replace(head_old, head_new, 1)
if out == sym_src:
    FAIL.append('SYMBOLIC: docstring marker not found')
body = block(sym_frag, SYM_FRAG, 'APPEND CHECKS')
if body is not None:
    out = splice_once(out, SUMMARY_MARK, body + b'\n' + SUMMARY_MARK, SYM_OUT, 'SUMMARY')
if out is not None:
    inherited = sym_src[:sym_src.index(SUMMARY_MARK)].replace(head_old, head_new, 1)
    if inherited not in out:
        FAIL.append('SYMBOLIC: inherited r1 text (V1-V9) not verbatim in the output')
    else:
        print('  inherited r1 text (V1-V9) present verbatim: yes')
    write(SYM_OUT, out)

print()
print('-- %s --' % NUM_OUT)
nhead_old = (b'"""Item 243 r1 -- numerical verification of every claim in '
             b'payload_243_r1_canonical.tex.\n')
nhead_new = (b'"""Item 243 r2 -- numerical verification of every claim in '
             b'payload_243_r2_canonical.tex.\n'
             b'\n'
             b'W1-W7   unchanged from verify243_r1.py, EXCEPT W4, whose evidence was\n'
             b'        VACUOUS and is replaced: at eta = 0 every certified root is\n'
             b'        TANGENTIAL (tr M - 2 touches zero without a sign change), so the\n'
             b'        sign-change scan returns the empty set and r1\'s "no positive root\n'
             b'        below 1/n" passed on an empty set.  W4 now verifies the analytic\n'
             b'        form and recovers the free lattice, and records the vacuity.\n'
             b'W8-W11  ADDED in r2 for review-r1 Finding 3 (S3: the eta = 0 exception and\n'
             b'        the eta != 0 biconditional against a root scan) and Finding 1\n'
             b'        (S1: the corrected coefficient identities and endpoint), with the\n'
             b'        S2 mixed-sign teeth (W10).\n'
             b'Teeth: W8c, W10a-W10f and W11c/W11d are positive controls that FAIL if\n'
             b'the corresponding r1 statement were true.\n')
out = num_src.replace(nhead_old, nhead_new, 1)
if out == num_src:
    FAIL.append('NUMERIC: docstring marker not found')
w4new = block(num_frag, NUM_FRAG, 'REPLACE W4 BODY')
append = block(num_frag, NUM_FRAG, 'APPEND CHECKS')
if w4new is not None:
    if out.count(W4_START) != 1 or out.count(W4_END) != 1:
        FAIL.append('NUMERIC: W4 span markers not unique')
    else:
        i = out.index(W4_START)
        j = out.index(W4_END)
        if j < i:
            FAIL.append('NUMERIC: W4 span markers out of order')
        else:
            out = out[:i] + w4new + out[j + len(W4_END):]
if append is not None and out is not None:
    out = splice_once(out, SUMMARY_MARK, append + b'\n' + SUMMARY_MARK, NUM_OUT,
                      'SUMMARY')
if out is not None:
    tail = num_src[num_src.index(b"print('W6  TEETH"):num_src.index(SUMMARY_MARK)]
    if tail not in out:
        FAIL.append('NUMERIC: inherited r1 text (W6/W7) not verbatim in the output')
    else:
        print('  inherited r1 text (W6/W7 block) present verbatim: yes')
    write(NUM_OUT, out)

print()
print('=' * 78)
if FAIL:
    print('BUILD FAIL:')
    for f in FAIL:
        print('  ' + f)
    sys.exit(1)
print('BUILD PASS: both r2 verify scripts assembled; every marker unique; '
      'every control fired.')