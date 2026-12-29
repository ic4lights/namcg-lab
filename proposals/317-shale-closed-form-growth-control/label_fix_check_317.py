"""Review-r1 F6: verify that the L92 label fix in scaling_317.py changes no number.

The round-1 review (F6) found the printed label of the d=2 table inaccurate: it said
"m=round(0.1n)=1 here" while round(0.1*16)=2, so the d=2 sequence n=6,8,12,16 uses
m=1,1,1,2 and the alpha=1.673 fit spans mixed separations.  The fix is a label
(corrupting nothing mathematical) plus the same correction in the module docstring.

This script runs BOTH the pre-fix copy kept as scaling_317_r1_orig.py and the fixed
scaling_317.py, and requires:

  (1) the two outputs differ in exactly ONE line, and that line is the d=2 table label;
  (2) every numeric field of the two outputs is identical (byte-for-byte on the
      numeric tokens), so no number moved;
  (3) the m sequence actually printed is [1,1,1,2] for d=2 and [1,1,1,1] for d=3,
      which is the fact the corrected label asserts (a control with teeth: the
      pre-fix label would contradict it);
  (4) the fixed run's output is byte-identical to the saved scaling_317_output_r2.txt.

Run from the repository root:
    python -I proposals/317-shale-closed-form-growth-control/label_fix_check_317.py
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

OLD_LAB = 'm=round(0.1n)=1 here: FIXED LATTICE sep (caveat)'
NEW_LAB = 'm=round(0.1n): 1 at n=6,8,12, 2 at n=16 (mixed; caveat)'


def run(script):
    """Run a script and return its stdout as raw text (Windows: CRLF), with no newline
    translation, so that comparison against the saved output files is exact."""
    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, script)],
                       capture_output=True, cwd=ROOT, timeout=1800)
    assert r.returncode == 0, '%s failed rc=%d: %s' % (
        script, r.returncode, r.stderr.decode('utf-8', 'replace')[-2000:])
    return r.stdout.decode('utf-8', 'replace')


def nums(text):
    """Every numeric token, in order: the full multiset must be unchanged."""
    return re.findall(r'-?\d+\.\d+(?:e[+-]\d+)?|-?\d+', text)


def mseq(text, d):
    """The m values printed in the table block headed by a line ' d=<d>'."""
    ls = text.splitlines()
    out, on = [], False
    for l in ls:
        if l.startswith('  [') and re.search(r'd=%d\s*$' % d, l):
            on = True
            continue
        if on and l.startswith('    n='):
            out.append(int(re.search(r'm=(\d+)', l).group(1)))
        elif on and l.startswith('    fitted'):
            on = False
    return out


def main():
    print('F6 label-fix verification (review-r1 of package 317)')
    for f in ('scaling_317_r1_orig.py', 'scaling_317.py',
              'scaling_317_output.txt', 'scaling_317_output_r2.txt'):
        b = open(os.path.join(HERE, f), 'rb').read()
        print('  %-30s %s  %d B' % (f, hashlib.sha256(b).hexdigest()[:16], len(b)))

    old = run('scaling_317_r1_orig.py')
    new = run('scaling_317.py')
    saved = open(os.path.join(HERE, 'scaling_317_output.txt'), 'rb').read().decode('utf-8')
    out = open(os.path.join(HERE, 'scaling_317_output_r2.txt'), 'rb').read().decode('utf-8')

    # (0) the pre-fix copy reproduces the saved round-1 output exactly.
    assert old == saved, 'scaling_317_r1_orig.py does not reproduce the saved r1 output'
    print('  pre-fix copy reproduces scaling_317_output.txt byte-for-byte: OK')

    lo, ln = old.splitlines(), new.splitlines()
    assert len(lo) == len(ln), 'line count changed: %d -> %d' % (len(lo), len(ln))
    diff = [(i + 1, a, b) for i, (a, b) in enumerate(zip(lo, ln)) if a != b]
    assert len(diff) == 1, 'expected exactly one changed line, got %d' % len(diff)
    i, a, b = diff[0]
    print('  changed line %d:' % i)
    print('    - %s' % a.strip())
    print('    + %s' % b.strip())
    assert OLD_LAB in a and NEW_LAB in b, 'the changed line is not the d=2 label'
    assert a.replace(OLD_LAB, '') == b.replace(NEW_LAB, ''), 'the change is not label-only'

    # (2) the fixed output equals the round-1 output with ONLY that label substituted,
    # and every numeric field is then identical (the label itself carries digits, so the
    # comparison is made after the substitution, not on the raw strings).
    norm = new.replace(NEW_LAB, OLD_LAB, 1)
    assert norm == old, 'the fixed output differs from the r1 output beyond the label'
    no, nn = nums(old), nums(norm)
    assert no == nn, 'numeric fields changed: %d -> %d tokens' % (len(no), len(nn))
    print('  fixed output == r1 output with the single label substituted; numeric tokens '
          '%d, identical in order and value: OK' % len(no))

    # (3) the m sequences the corrected label asserts
    m2, m3 = mseq(new, 2), mseq(new, 3)
    assert m2 == [1, 1, 1, 2], 'd=2 m sequence is %r, expected [1,1,1,2]' % m2
    assert m3 == [1, 1, 1, 1], 'd=3 m sequence is %r, expected [1,1,1,1]' % m3
    print('  printed m sequences: d=2 %r (mixed, as the new label says), d=3 %r: OK' % (m2, m3))
    # teeth: a label claiming m=1 throughout contradicts a table containing m=2.
    # The predicate fires on the old label (which is the point of the fix) and is
    # silent on the new one, so it is not vacuous in either direction.
    def claims_all_m1(label):
        return '=1 here' in label
    assert claims_all_m1(OLD_LAB) and 2 in m2, 'the old label should contradict m=%r' % m2
    assert not claims_all_m1(NEW_LAB), 'the new label must not claim m=1 throughout'
    print('  control: the old label claims m=1 throughout d=2 and is contradicted by '
          'm=%r: FIRED; the new label makes no such claim: OK' % m2)

    # (4) saved outputs
    assert out == new, 'scaling_317_output_r2.txt is not the fixed script output'
    assert new != saved, 'the fixed output should differ from the r1 output (the label line)'
    d_lines = [l for l in saved.splitlines() if OLD_LAB in l]
    assert len(d_lines) == 2, 'expected the old label on the d=2 and d=3 lines, got %d' % len(d_lines)
    print('  the old label still appears on the d=3 line (d=3 is genuinely all m=1): OK')

    print('\nALL CHECKS PASS.  The F6 label fix changes one printed label line and no number.')


if __name__ == '__main__':
    main()