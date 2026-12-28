"""Re-derive the ordinal-reference collateral set for package 316 r3 from LIVE bytes.

Run from the repository root:
    python -I proposals/316-omega-eps-quasi-free-state/ords_316.py

Why this exists
---------------
`review-r2.md` finding B2 supplies a table of 18 numeral-qualified ordinal references broken
by inserting one `\paragraph` block before appH L2932.  That table is a snapshot: another
chain's integration may have moved those lines, and the review says the affected set must be
re-derived from live bytes.  This script does that twice, independently:

  (A) EMPIRICALLY - actually simulate the insertion, re-parse the POST text, re-resolve
      every reference occurrence, and report the occurrences whose resolved target block
      moved.  No formula is assumed here.
  (B) ANALYTICALLY - the rule derived below, used for the whole-file zero-collateral scan
      (the empirical route is O(n^2) over 10714 candidate lines and is not run there).

(B) is checked against (A) at the actual anchor before it is trusted for the scan; the two
must agree exactly or the script aborts.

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
ANCHOR_LINE = 2932
SRC = os.path.join(HERE, 'payload_316r3_src.tex')


def read_app():
    b = open(APP, 'rb').read()
    sha = hashlib.sha256(b).hexdigest()
    assert sha == APP_SHA, 'appH pin mismatch: %s' % sha
    return b.decode('utf-8')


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
    plines = payload_text.split('\r\n')
    npl = len(plines)
    post = '\r\n'.join(lines[:anchor_line - 1] + plines + lines[anchor_line - 1:])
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


def main():
    text = read_app()
    payload = open(SRC, 'rb').read().decode('utf-8')
    lines, starts = parse(text)
    nsec = sum(1 for l in lines if l.startswith('\\section{'))
    print('PRE sha256 %s  %d lines  %d paragraph blocks  %d section lines'
          % (hashlib.sha256(text.encode()).hexdigest()[:16], len(lines), len(starts), nsec))

    anchor = lines[ANCHOR_LINE - 1]
    print('anchor L%d (%d B, count %d): %s'
          % (ANCHOR_LINE, len(anchor), text.count(anchor), anchor[:86]))

    refs = references(lines)
    nb = sum(1 for r in refs if r['direction'] == 'preceding')
    nf = len(refs) - nb
    print('paragraph references: %d total (%d backward, %d forward); '
          '%d numeral-qualified, %d bare'
          % (len(refs), nb, nf, sum(1 for r in refs if r['kind'] == 'numeral'),
             sum(1 for r in refs if r['kind'] == 'bare')))

    # ---- the seven attestations that settle the counting convention
    print('\n=== counting-convention attestations (paragraph-block vs blank-line-block) ===')
    blank = []
    for i, l in enumerate(lines, 1):
        if l.strip() == '' :
            blank.append(i)
    for ln in (2884, 2888, 2898, 2913, 2914, 2933, 2934):
        rs = [r for r in refs if r['line'] == ln and r['N'] > 1]
        for r in rs:
            b = containing(starts, ln)
            tp = starts[b - r['N']] if 0 <= b - r['N'] < len(starts) else None
            # blank-line-block resolution for contrast
            bb = [i for i in blank if i < ln]
            tb = bb[-r['N']] if len(bb) >= r['N'] else None
            print('  L%-5d N=%-2d  paragraph-block -> L%-6s   blank-line-block -> L%-6s   | %s'
                  % (ln, r['N'], tp, tb, lines[ln - 1][:0] or ''))
            if tp:
                print('          target opens: %s' % lines[tp - 1][:78])

    # ---- (A) empirical
    ch, npl, new_anchor, qlines, qstarts, own = empirical(lines, starts, ANCHOR_LINE, payload)
    h = containing(starts, ANCHOR_LINE)
    an = analytic_refs(lines, starts, h)
    an_keys = sorted((r['line'], r['text'], r['N']) for r in an)
    ch_keys = sorted((c['pre_line'], c['text'], c['N']) for c in ch)
    print('\n=== (A) EMPIRICAL collateral, inserting %d payload lines before L%d ==='
          % (npl, ANCHOR_LINE))
    print('%-9s %-5s %-6s %-30s %-11s %s' % ('PRE line', 'N', 'kind', 'text', 'target PRE', 'target POST'))
    for c in sorted(ch, key=lambda d: d['pre_line']):
        print('%-9d %-5d %-6s %-30s L%-10s L%-10s'
              % (c['pre_line'], c['N'], c['kind'], c['text'][:30], c['target_pre'], c['target_post']))
    print('changed occurrences: %d on %d distinct lines'
          % (len(ch), len(set(c['pre_line'] for c in ch))))
    print('  numeral-qualified %d, bare %d'
          % (sum(1 for c in ch if c['kind'] == 'numeral'), sum(1 for c in ch if c['kind'] == 'bare')))
    print('\nbackward references carried by the payload itself: %d' % len(own))
    for r in own:
        bq = containing(qstarts, r['line'])
        print('   POST L%-6d %-8s %-42s N=%-2d -> block #%d opening L%s'
              % (r['line'], r['kind'], r['text'][:42], r['N'], bq - r['N'],
                 qstarts[bq - r['N']] if 0 <= bq - r['N'] < len(qstarts) else None))
        print('      that block opens: %s'
              % qlines[qstarts[bq - r['N']] - 1][:86])

    print('\n=== (B) analytic rule vs (A) empirical ===')
    print('analytic %d, empirical %d, identical sets: %s'
          % (len(an), len(ch), an_keys == ch_keys))
    assert an_keys == ch_keys, 'analytic rule disagrees with empirical resolution: %r vs %r' % (an_keys, ch_keys)
    print('RULE CONFIRMED: affected <=> at/after insertion point and (b - N) <= h - 1')

    # ---- references inside the block immediately after the insertion point
    print('\n=== references inside block #%d (L%d - L%d), the block the payload precedes ==='
          % (h, starts[h], starts[h + 1] - 1 if h + 1 < len(starts) else len(lines)))
    for r in [r for r in refs if containing(starts, r['line']) == h]:
        print('   L%-6d %-8s %-42s N=%-2d target L%s'
              % (r['line'], r['kind'], r['text'][:42], r['N'],
                 target_line(starts, r['line'], r['N'], r['direction'])))

    # ---- (B) whole-file scan for zero-collateral insertion points
    print('\n=== ZERO-COLLATERAL SCAN: inserting a payload block before each of the %d '
          'paragraph blocks ===' % len(starts))
    counts = [(h2, analytic_collateral_count(lines, starts, h2)) for h2 in range(len(starts))]
    zero = [h2 for h2, c in counts if c == 0]
    print('block indices with zero collateral: %d of %d' % (len(zero), len(starts)))
    print('%-8s %-8s %-10s %s' % ('blk idx', 'opens L', 'collateral', 'first line of block'))
    def show(h2, tag):
        print('%-8d L%-7d %-10d %s%s' % (h2, starts[h2], dict(counts)[h2], lines[starts[h2] - 1][:60], tag))
    show(h, '   <== r2/r3 anchor')
    print('  ... blocks around the anchor:')
    for h2 in range(max(0, h - 6), min(len(starts), h + 8)):
        show(h2, '   <== anchor' if h2 == h else '')
    near = [h2 for h2 in zero if 2600 <= starts[h2] <= 3470]
    print('\nzero-collateral blocks opening inside L2600-L3470: %d' % len(near))
    for h2 in near:
        print('   blk %-4d opens L%-6d %s' % (h2, starts[h2], lines[starts[h2] - 1][:70]))
    if not near:
        print('   NONE - no zero-collateral insertion point exists in the Problem A region')
    allz = [h2 for h2 in zero]
    print('\nall zero-collateral block openings (index, line): %s'
          % [(h2, starts[h2]) for h2 in allz][:40])
    # also: positions that are NOT block openings - mid-block insertions
    print('\nNOTE: only block-opening positions are scanned; a payload inserted mid-block '
          'would split an existing block and is not an option (it would change the '
          'block structure of existing text).')
    return 0


if __name__ == '__main__':
    sys.exit(main())