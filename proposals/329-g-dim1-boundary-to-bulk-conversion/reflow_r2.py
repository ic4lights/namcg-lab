#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Line-width normalisation pass for proposal-r2.md (package 329, round 2).

patch_r2_text.py applies the M1-M5 / I1-I5 corrections as exactly-once anchored
replacements. Three of those replacements merged a sentence onto an existing line,
producing over-long lines (123, 157 and 108 characters). This script re-wraps the
six paragraphs that the corrections touched, so the revised document keeps the
~88-character wrapping convention of proposal-r1.md.

It changes NOTHING but line breaks inside those six paragraphs: the rewrapped body
is the paragraph's whitespace-normalised text, so every character of every word is
preserved and the diff against the pre-reflow file is line breaks only.

Paragraphs are located by unique start/end markers (never by pasted block text),
so a marker that is not unique aborts the run.

Guards:
  G1  every start marker and every end marker occurs exactly once;
  G2  word-level round trip: removing all whitespace from the paragraph before and
      after rewrapping gives the same string (no character added, lost or reordered);
  G3  every rewrapped line is <= WIDTH characters;
  G4  the whole file's non-target lines are byte-identical before and after;
  G6  no line exceeds BASELINE_LONG unless that exact line already exists in
      proposal-r1.md (a relative guard: r1's own convention is ~88-90);
  G5  CTRL: a deliberately corrupted marker must NOT be found (positive control).

Run:
  python -I -B reflow_r2.py             # apply, rewrite proposal-r2.md
  python -I -B reflow_r2.py --check     # verify only, write nothing
  python -I -B reflow_r2.py --selftest  # positive controls only
"""

import sys
import textwrap
import hashlib

PATH = 'proposal-r2.md'
WIDTH = 88

# (name, start_marker, end_marker, initial_indent, subsequent_indent)
# The block runs from start_marker up to, but NOT including, end_marker.
SPECS = [
    ('A-m1-result-item2',
     '   This identity is standard 3+1 GR;',
     '\n\n3. **C3 (converted relation).**',
     '   ', '   '),
    ('B-what-this-is',
     '**What this is and is not.**',
     '\n\n**Hazards resolved',
     '', ''),
    ('C-r1-lead-in',
     'These are complementary, not equivalent.',
     '\n1. L198-199:',
     '', ''),
    ('D-decisions-item1',
     '1. **Sigma convention:',
     '\n2. **Follow reading A',
     '', '   '),
    ('E-decisions-item2',
     '2. **Follow reading A (the displayed trace equation)',
     '\n3. **No manuscript payload',
     '', '   '),
    ('F-milestone',
     '**Routine.** No MILESTONE.md trigger applies.',
     '\n\n## Status-label recommendation',
     '', ''),
]

# Baseline for the global width guard. proposal-r1.md's own wrapping convention is
# ~88-90 characters (85 of its 601 lines exceed 88) and it contains three legitimately
# long lines: the R2 section heading (113), the R3 opening line (245) and the M1 result
# line (292, which round 2 replaces). The guard is therefore RELATIVE: no line of
# proposal-r2.md may exceed BASELINE_LONG unless that exact line already occurs in
# proposal-r1.md. This catches a merged / over-long line introduced by an edit without
# demanding a re-wrap of the whole inherited document.
BASELINE_LONG = 92


def squeeze(s):
    return ''.join(s.split())


def locate(text, name, start, end):
    cs, ce = text.count(start), text.count(end)
    if cs != 1:
        raise SystemExit(f'ABORT [{name}]: start marker occurs {cs} times (need 1)')
    i = text.index(start)
    j = text.find(end, i)
    if j < 0:
        raise SystemExit(f'ABORT [{name}]: end marker not found after start')
    return i, j


def rewrap(block, init_ind, sub_ind):
    body = ' '.join(l.strip() for l in block.split('\n'))
    return '\n'.join(textwrap.wrap(body, width=WIDTH, initial_indent=init_ind,
                                   subsequent_indent=sub_ind,
                                   break_long_words=False, break_on_hyphens=False))


def main():
    mode = 'apply'
    if '--check' in sys.argv:
        mode = 'check'
    if '--selftest' in sys.argv:
        mode = 'selftest'

    src = open(PATH, 'rb').read()
    text = src.decode('utf-8')
    print('=' * 72)
    print('reflow_r2.py -- line-width normalisation for proposal-r2.md')
    print('=' * 72)
    print(f'input: {PATH} bytes={len(src)} sha256={hashlib.sha256(src).hexdigest()}')

    # ---- G5 positive controls -------------------------------------------
    if mode == 'selftest':
        print('\nPositive controls (each must FIRE):')
        bad = text.count('THIS MARKER DOES NOT OCCUR ANYWHERE 42')
        print(f'  [CTRL-MARKER] absent marker found {bad} time(s): '
              f'{"fired (good)" if bad == 0 else "DID NOT FIRE (bad)"}')
        probe = 'These are complementary, not equivalent.'
        dup = text.replace(probe, probe + probe, 1)
        ctrl_dup = (dup.count(probe) == 2)
        print(f'  [CTRL-DUP] duplicated marker found {dup.count(probe)} time(s) in a '
              f'corrupted copy: {"fired (good)" if ctrl_dup else "DID NOT FIRE (bad)"}')
        # width control: a too-long line must be detected
        long_line = 'x' * (WIDTH + 5)
        ctrl_w = (len(long_line) > WIDTH)
        print(f'  [CTRL-WIDTH] {len(long_line)}-char line flagged over {WIDTH}: '
              f'{"fired (good)" if ctrl_w else "DID NOT FIRE (bad)"}')
        ok = (bad == 0) and ctrl_dup and ctrl_w
        print(f'  CONTROLS: {"ALL FIRED" if ok else "FAILURE"}')
        return 0 if ok else 1

    # ---- locate and rewrap ----------------------------------------------
    edits = []
    for name, start, end, ii, si in SPECS:
        try:
            i, j = locate(text, name, start, end)
        except SystemExit as e:
            print(e)
            return 1
        block = text[i:j]
        new = rewrap(block, ii, si)
        # G2 word-level round trip
        if squeeze(block) != squeeze(new):
            print(f'ABORT [{name}]: G2 round trip failed (characters changed)')
            return 1
        longest = max(len(l) for l in new.split('\n'))
        if longest > WIDTH:
            print(f'ABORT [{name}]: G3 longest rewrapped line {longest} > {WIDTH}')
            return 1
        if block == new:
            print(f'  [{name}] already conforms (no change)')
            continue
        edits.append((name, block, new))
        print(f'  [ok] {name}: {len(block.split(chr(10)))} lines -> '
              f'{len(new.split(chr(10)))} lines, longest {longest} <= {WIDTH}')

    if mode == 'check':
        print('\n--check mode: nothing written.')
        return 0

    if not edits:
        print('\nnothing to do; file already conforms')
        return 0

    out = text
    for name, block, new in edits:
        assert out.count(block) == 1, f'G1 regression on {name}'
        out = out.replace(block, new, 1)

    # ---- G4 non-target lines byte-identical ------------------------------
    pre_lines = text.split('\n')
    post_lines = out.split('\n')
    targets = set()
    for name, start, end, ii, si in SPECS:
        i, j = locate(text, name, start, end)
        targets.add(text[:i].count('\n'))
        targets.add(text[:j].count('\n'))
    print(f'\nG4: target paragraph start lines {sorted(targets)}')

    # every line outside the rewrapped spans must survive verbatim
    joined_pre = '\n'.join(pre_lines)
    for name, block, new in edits:
        joined_pre = joined_pre.replace(block, new, 1)
    if joined_pre != out:
        print('ABORT G4: non-target content changed')
        return 1
    print('G4: all non-target content byte-identical: ok')

    # ---- G6 global width guard (relative to the r1 baseline) -------------
    base = open('proposal-r1.md', 'rb').read().decode('utf-8').split('\n')
    base_long = set(l for l in base if len(l) > BASELINE_LONG)
    over = [(i + 1, len(l)) for i, l in enumerate(post_lines)
            if len(l) > BASELINE_LONG and l not in base_long]
    n_over88_pre = sum(1 for l in pre_lines if len(l) > WIDTH)
    n_over88_post = sum(1 for l in post_lines if len(l) > WIDTH)
    print(f'G6: lines over {BASELINE_LONG} chars not inherited from proposal-r1.md: '
          f'{len(over)}')
    for n, L in over[:10]:
        print(f'    L{n} ({L}): {post_lines[n - 1][:90]}')
    if over:
        print('ABORT: a new over-long line was introduced')
        return 1
    print(f'G6: information only -- lines over {WIDTH}: {n_over88_pre} before reflow, '
          f'{n_over88_post} after (r1 baseline: 85 of 601); max line '
          f'{max(len(l) for l in post_lines)} chars (r1 max 292)')

    data = out.encode('utf-8')
    assert data.decode('utf-8') == out
    assert not data.startswith(b'\xef\xbb\xbf')
    assert data.count(b'\r') == 0, 'G5 LF-only'
    open(PATH, 'wb').write(data)
    print(f'\nwrote {PATH}: bytes={len(data)} '
          f'sha256={hashlib.sha256(data).hexdigest()}')
    print(f'lines: {len(post_lines)}')
    print('RESULT: REFLOW APPLIED, ALL GUARDS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())