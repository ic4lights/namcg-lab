"""Re-derive the ordinal-reference collateral set for package 316 r3 from LIVE bytes.

Run from the repository root:
    python -I proposals/316-omega-eps-quasi-free-state/ords_316.py

Why this exists
---------------
`review-r2.md` finding B2 supplies a table of 18 numeral-qualified ordinal references broken
by inserting one `\paragraph` block before appH L2932.  That table is a snapshot: another
chain's integration may have moved those lines, and the review says the affected set must be
re-derived from live bytes.  This script does that twice, independently, at TWO anchors:

  anchor L2932  the r2 anchor.  Kept as a POSITIVE CONTROL: the simulation must report a
                non-zero casualty set there, which proves the zero-collateral test below can
                fail and is not vacuous.
  anchor L3089  the r3 anchor chosen in proposal-r3.md (review finding B2, option (b)).
                The simulation must report ZERO casualties.

For each anchor the collateral set is computed two ways:

  (A) EMPIRICALLY - actually simulate the insertion, re-parse the POST text, re-resolve
      every reference occurrence, and report the occurrences whose resolved target block
      moved.  No formula is assumed here.
  (B) ANALYTICALLY - the rule derived below, used for the whole-file zero-collateral scan
      (the empirical route is O(n^2) over 10714 candidate lines and is not run there).

(B) is checked against (A) at both anchors before it is trusted for the scan; the two must
agree exactly or the script aborts.

Counting convention (settled by review-r2 finding B1, re-verified here at L2884, L2888,
L2898, L2913, L2914, L2933, L2934): a reference counts `\paragraph`-opening blocks, not
blank-line blocks.

The derivation used by (B).  Let h be the index of the `\paragraph` block that the payload
is inserted before (so the new block takes index h and every old block >= h shifts to +1).
A block at old index x occupies new index x if x < h, the NEW block if x = h, and x + 1 if
x > h.  A reference sitting at old block b >= h moves to new position b + 1; its N-th
backward target is new position b + 1 - N, which denotes

    old block b + 1 - N   if b + 1 - N < h,
    the NEW block         if b + 1 - N = h,
    old block b - N       if b + 1 - N > h.

so the target is unchanged exactly when b - N >= h.  Hence

    A BACKWARD reference is affected  <=>  (it sits at or after the insertion point)
                                           and (b - N) <= h - 1,

i.e. its target block opens at or before the last block preceding the insertion point.
A FORWARD reference is affected iff it sits before the insertion point and its window
reaches block h or beyond.  References before the insertion point and backward are never
affected, since b - N < b < h there.

Writes nothing outside the proposal folder.  Read-only on the repository.
"""
import hashlib
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
APP = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')

APP_SHA = '95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2'
ANCHOR_R3 = 3089          # chosen anchor: block 80, "Overall sign of the tree-level ..."
ANCHOR_R2 = 2932          # r2 anchor: block 77, "The points where b is tangent ..." (control)
SRC = os.path.join(HERE, 'payload_316r3_src.tex')


def read_app():
    b = open(APP, 'rb').read()
    sha = hashlib.sha256(b).hexdigest()
    assert sha == APP_SHA, 'appH pin mismatch: %s' % sha
    return b.decode('utf-8')


def payload_crlf():
    """Exactly the bytes build_316r3.py integrates (same normalisation as payload_kit)."""
    s = open(SRC, 'rb').read()
    assert b'\r' not in s, 'source must be LF'
    s = s.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n\n'
    return s.replace(b'\n', b'\r\n').decode('utf-8')


WORD = {
    'first': 1, 'second': 2, 'third': 3, 'fourth': 4, 'fifth': 5,
    'sixth': 6, 'seventh': 7, 'eighth': 8, 'ninth': 9, 'tenth': 10,
    'eleventh': 11, 'twelfth': 12,
    'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6,
    'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10,
}

REF_RE = re.compile(
    r'\b(the|a|an)?\s*'
    r'(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth'
    r'|one|two|three|four|five|six|seven|eight|nine|ten'
    r'|[0-9]+)?\s*'
    r'(preceding|following)\s+paragraph(s)?')


def parse(text):
    lines = text.split('\r\n')
    starts = [i for i, l in enumerate(lines, 1) if l.startswith('\\paragraph{')]
    return lines, starts


def references(lines):
    out = []
    for i, l in enumerate(lines, 1):
        for m in REF_RE.finditer(l):
            w = m.group(2)
            if w is None:
                n, kind = 1, 'bare'
            elif w.isdigit():
                n, kind = int(w), 'numeral'
            else:
                n, kind = WORD[w], 'numeral'
            out.append(dict(line=i, N=n, kind=kind, text=m.group(0).strip(),
                            direction=m.group(3)))
    return out


def containing(starts, line):
    k = -1
    for j, s in enumerate(starts):
        if s <= line:
            k = j
        else:
            break
    return k


def target_line(starts, line, N, direction):
    """PRE line number of the block a reference points at, or None if out of range."""
    b = containing(starts, line)
    if b < 0:
        return None
    t = b - N if direction == 'preceding' else b + N
    if t < 0 or t >= len(starts):
        return None
    return starts[t]


# ---------------------------------------------------------------- (A) empirical

def empirical(lines, starts, anchor_line, payload_text):
    # payload.split gives the content lines plus one empty string per trailing CRLF;
    # the join supplies the separator CRLF itself, so drop the last element or the
    # blank line after the payload is duplicated and the line count is off by one.
    plines = payload_text.split('\r\n')
    npl = len(plines) - 1                      # CRLF-terminated lines actually inserted
    post = '\r\n'.join(lines[:anchor_line - 1] + plines[:-1] + lines[anchor_line - 1:])
    assert len(post.split('\r\n')) == len(lines) + npl
    qlines, qstarts = parse(post)
    new_anchor = anchor_line + npl

    dp, dq = defaultdict(list), defaultdict(list)
    for r in references(lines):
        dp[(r['line'], r['text'], r['direction'])].append(r)
    # POST references: the payload is itself inserted text and may carry its own
    # backward reference; those are NEW occurrences, not casualties, so they are
    # excluded from the casualty comparison and reported separately.
    own = []
    for r in references(qlines):
        if anchor_line <= r['line'] < anchor_line + npl:
            own.append(r)
        else:
            dq[(r['line'], r['text'], r['direction'])].append(r)
    keymap = {}
    for k in dp:
        l = k[0]
        keymap[(l if l < anchor_line else l + npl, k[1], k[2])] = k
    assert set(keymap) == set(dq), (
        'reference occurrence multiset differs PRE vs POST beyond the payload: %r'
        % (set(keymap) ^ set(dq),))

    changed = []
    for pk in sorted(dp):
        l = pk[0]
        qk = (l if l < anchor_line else l + npl, pk[1], pk[2])
        for rp, rq in zip(dp[pk], dq[qk]):
            tp = target_line(starts, l, rp['N'], rp['direction'])
            tq = target_line(qstarts, qk[0], rq['N'], rq['direction'])
            if tq is None:
                t_back = None
            elif anchor_line <= tq < new_anchor:
                t_back = 'PAYLOAD'
            else:
                t_back = tq - npl if tq >= new_anchor else tq
            if tp != t_back:
                changed.append(dict(pre_line=l, N=rp['N'], kind=rp['kind'],
                                    text=rp['text'], direction=rp['direction'],
                                    target_pre=tp, target_post=t_back))
    return changed, npl, new_anchor, qlines, qstarts, own


# ---------------------------------------------------------------- (B) analytic

def analytic_refs(lines, starts, h):
    """All references affected by inserting a block before block index h (derivation above)."""
    ins = starts[h]
    out = []
    for r in references(lines):
        b = containing(starts, r['line'])
        if r['direction'] == 'preceding':
            if r['line'] < ins:
                continue
            t = b - r['N']
            if t < 0:
                continue
            if t <= h - 1:
                out.append(r)
        else:
            if r['line'] >= ins:
                continue
            t = b + r['N']
            if t >= h:
                out.append(r)
    return out


def analytic_collateral_count(lines, starts, h):
    return len(analytic_refs(lines, starts, h))


# ---------------------------------------------------------------- driver

def run_anchor(tag, anchor_line, lines, starts, payload, refs):
    print('\n' + '=' * 78)
    print('ANCHOR %s: insert before L%d' % (tag, anchor_line))
    print('=' * 78)
    anchor = lines[anchor_line - 1]
    nocc = sum(1 for l in lines if l == anchor)
    print('anchor line L%d, %d B, occurs %d time(s) among the %d PRE lines:'
          % (anchor_line, len(anchor), nocc, len(lines)))
    print('  %s' % anchor[:96])
    assert nocc == 1, 'anchor line is not unique'
    h = containing(starts, anchor_line)
    assert starts[h] == anchor_line, 'anchor line is not a block opening'

    ch, npl, new_anchor, qlines, qstarts, own = empirical(lines, starts, anchor_line, payload)
    an = analytic_refs(lines, starts, h)
    an_keys = sorted((r['line'], r['text'], r['N']) for r in an)
    ch_keys = sorted((c['pre_line'], c['text'], c['N']) for c in ch)
    print('\n(A) EMPIRICAL collateral, inserting %d CRLF lines before L%d:' % (npl, anchor_line))
    print('    %-9s %-5s %-6s %-32s %-11s %s'
          % ('PRE line', 'N', 'kind', 'text', 'target PRE', 'target POST'))
    for c in sorted(ch, key=lambda d: d['pre_line']):
        print('    %-9d %-5d %-6s %-32s L%-10s L%-10s'
              % (c['pre_line'], c['N'], c['kind'], c['text'][:32],
                 c['target_pre'], c['target_post']))
    print('    changed occurrences: %d on %d distinct lines  (numeral %d, bare %d)'
          % (len(ch), len(set(c['pre_line'] for c in ch)),
             sum(1 for c in ch if c['kind'] == 'numeral'),
             sum(1 for c in ch if c['kind'] == 'bare')))
    print('    backward references carried by the payload itself: %d' % len(own))

    print('\n(B) analytic rule: %d affected' % len(an))
    print('    analytic and empirical sets identical: %s' % (an_keys == ch_keys))
    assert an_keys == ch_keys, (
        'analytic rule disagrees with empirical resolution: %r vs %r' % (an_keys, ch_keys))
    print('    RULE CONFIRMED at this anchor: affected <=> at/after insertion point '
          'and (b - N) <= h - 1')

    print('\n    block #%d opens L%d; the block the payload would precede is L%d-L%d'
          % (h, starts[h], starts[h], starts[h + 1] - 1 if h + 1 < len(starts) else len(lines)))
    return dict(tag=tag, h=h, npl=npl, changed=ch, analytic=an, own=own,
                qlines=qlines, qstarts=qstarts, new_anchor=new_anchor)


def main():
    text = read_app()
    payload = payload_crlf()
    lines, starts = parse(text)
    nsec = sum(1 for l in lines if l.startswith('\\section{'))
    print('PRE sha256 %s  %d B  %d lines  %d paragraph blocks  %d section lines'
          % (hashlib.sha256(text.encode()).hexdigest(), len(open(APP, 'rb').read()),
             len(lines), len(starts), nsec))

    refs = references(lines)
    nb = sum(1 for r in refs if r['direction'] == 'preceding')
    nf = len(refs) - nb
    print('paragraph references: %d total (%d backward, %d forward); '
          '%d numeral-qualified, %d bare'
          % (len(refs), nb, nf, sum(1 for r in refs if r['kind'] == 'numeral'),
             sum(1 for r in refs if r['kind'] == 'bare')))

    # the payload itself must carry no ordinal reference, so that no FUTURE insertion
    # can break it and so that this payload cannot be a casualty of anything it does not say
    pown = references(payload.split('\r\n'))
    print('ordinal references inside the payload: %d  %s'
          % (len(pown), [r['text'] for r in pown]))
    assert not pown, 'the payload carries an ordinal reference: %r' % pown

    # ---- the seven attestations that settle the counting convention
    print('\n=== counting-convention attestations (paragraph-block vs blank-line-block) ===')
    blank = [i for i, l in enumerate(lines, 1) if l.strip() == '']
    for ln in (2884, 2888, 2898, 2913, 2914, 2933, 2934):
        for r in [r for r in refs if r['line'] == ln and r['N'] > 1]:
            b = containing(starts, ln)
            tp = starts[b - r['N']] if 0 <= b - r['N'] < len(starts) else None
            bb = [i for i in blank if i < ln]
            tb = bb[-r['N']] if len(bb) >= r['N'] else None
            print('  L%-5d N=%-2d  paragraph-block -> L%-6s   blank-line-block -> L%-6s'
                  % (ln, r['N'], tp, tb))
            if tp:
                print('          target opens: %s' % lines[tp - 1][:78])

    # ---- both anchors
    ctrl = run_anchor('R2 (positive control, rejected)', ANCHOR_R2, lines, starts, payload, refs)
    pick = run_anchor('R3 (chosen)', ANCHOR_R3, lines, starts, payload, refs)

    print('\n=== THE DECISIVE ASSERTIONS ===')
    n_ctrl = len(ctrl['changed'])
    n_pick = len(pick['changed'])
    print('r2 anchor L%d: %d casualties  -> positive control %s'
          % (ANCHOR_R2, n_ctrl, 'FIRES' if n_ctrl > 0 else 'DEAD'))
    assert n_ctrl > 0, 'positive control dead: the zero-collateral test cannot fail'
    print('r3 anchor L%d: %d casualties  -> zero-collateral claim %s'
          % (ANCHOR_R3, n_pick, 'HOLDS' if n_pick == 0 else 'FAILS'))
    assert n_pick == 0, 'r3 anchor is not zero-collateral: %r' % (pick['changed'],)
    print('both anchors: analytic rule agrees with empirical resolution')

    # what the r2 anchor would have cost, spelled out (the review counted only the
    # numeral-qualified ones)
    print('\n=== the r2 anchor\'s casualty set, by kind (the review-r2 table counted only '
          'numeral-qualified references) ===')
    num = [c for c in ctrl['changed'] if c['kind'] == 'numeral']
    bare = [c for c in ctrl['changed'] if c['kind'] == 'bare']
    print('  numeral-qualified: %d occurrences on %d distinct lines %s'
          % (len(num), len(set(c['pre_line'] for c in num)),
             sorted(set(c['pre_line'] for c in num))))
    print('  bare (no numeral to increment): %d occurrences on %d lines'
          % (len(bare), len(set(c['pre_line'] for c in bare))))
    for c in bare:
        print('    L%-6d %-40s target PRE L%s -> POST %s'
              % (c['pre_line'], c['text'], c['target_pre'], c['target_post']))
        print('           that line reads: %s' % lines[c['pre_line'] - 1][:150])

    # ---- references inside the block the r3 payload would precede
    h = pick['h']
    lo, hi = starts[h], (starts[h + 1] - 1 if h + 1 < len(starts) else len(lines))
    print('\n=== references inside the block the r3 payload precedes (L%d-L%d) ===' % (lo, hi))
    inside = [r for r in refs if containing(starts, r['line']) == h]
    if not inside:
        print('    none: that block carries no ordinal reference at all')
    for r in inside:
        print('    L%-6d %-8s %-42s N=%-2d target L%s'
              % (r['line'], r['kind'], r['text'][:42], r['N'],
                 target_line(starts, r['line'], r['N'], r['direction'])))
    print('    references anywhere at or after L%d pointing back to block #%d or earlier: %d'
          % (lo, h - 1, len(analytic_refs(lines, starts, h))))

    # ---- (B) whole-file scan for zero-collateral insertion points
    print('\n=== ZERO-COLLATERAL SCAN: inserting a payload block before each of the %d '
          'paragraph blocks ===' % len(starts))
    counts = [(h2, analytic_collateral_count(lines, starts, h2)) for h2 in range(len(starts))]
    cmap = dict(counts)
    zero = [h2 for h2, c in counts if c == 0]
    print('block indices with zero collateral: %d of %d' % (len(zero), len(starts)))

    def show(h2, tag):
        print('  %-8d L%-7d collateral %-4d %s%s'
              % (h2, starts[h2], cmap[h2], lines[starts[h2] - 1][:62], tag))

    print('\n  blocks around the r2 anchor (the chain L2883-L3088):')
    for h2 in range(72, 84):
        show(h2, '   <== r2 anchor' if h2 == containing(starts, ANCHOR_R2) else
             ('   <== r3 anchor' if h2 == containing(starts, ANCHOR_R3) else ''))

    near = [h2 for h2 in zero if 2600 <= starts[h2] <= 3470]
    print('\n  zero-collateral block openings inside L2600-L3470: %d' % len(near))
    for h2 in near:
        show(h2, '')
    print('\n  nearest zero-collateral position at or after the r2 anchor: %s'
          % ([(h2, starts[h2]) for h2 in zero if starts[h2] >= ANCHOR_R2][:1],))
    print('  zero-collateral block openings: %d of %d' % (len(zero), len(starts)))
    print('  all zero-collateral block openings (index, line), first 40: %s'
          % [(h2, starts[h2]) for h2 in zero][:40])
    print('\nNOTE: only block-opening positions are scanned; a payload inserted mid-block '
          'would split an existing block and is not an option (it would change the '
          'block structure of existing text).')
    return 0


if __name__ == '__main__':
    sys.exit(main())