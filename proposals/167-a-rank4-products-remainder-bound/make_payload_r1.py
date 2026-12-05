# make_payload_r1.py -- item 167 r1 payload generator (run from repo root):
#   python -I proposals/167-a-rank4-products-remainder-bound/make_payload_r1.py
# Builds the CRLF payload from payload_src_r1.tex, runs the shared kit guards with
# every positive control, adds proposal-specific controls (backslash-survival with an
# injected item-144-style corruption; forbidden status tokens with injected fires),
# splices before the unique anchor in chapters/appH-microscopic-proofs.tex, prints the
# byte-accounting lines, and writes payload-r1.tex + appH-spliced-r1.tex into this folder.
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, 'scripts')
import payload_kit as pk

PRE_SHA1 = 'db4ea3286cc37f0630ecaad74741e53521058c73'
PRE_LEN = 1039156
ANCHOR = ('\\paragraph{Products of the frozen local model at the stationary point.} '
          'Fix \\(y_*=(\\zeta_*,p_*)\\) with\r\n').encode('ascii')

def fire(name, cond):
    print(('  FIRE ' if cond else '  DEAD ') + name)
    if not cond:
        raise AssertionError('positive control did not fire: ' + name)

def main():
    pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    payload = pk.to_crlf_payload(src)   # already ends in exactly one blank line (closer)

    cfg = pk.GuardConfig(start=b'\\paragraph{',
                         closer=b'closes nothing in\r\nProblem~A.\r\n\r\n',
                         closer_token=b'Problem~A.')
    cfg.extra_forbidden = [
        (b'no-status-token', rb'Status\s*:'),
        (b'no-priority-token', rb'Priority\s*:'),
        (b'no-completion-token', rb'Completion\s*:'),
    ]
    pk.check_payload(payload, cfg)   # guards + every kit positive control

    # proposal-specific controls -------------------------------------------------
    d = pk.escape_survival(src, payload)
    if d:
        raise AssertionError('backslash-survival failed: %r' % d)
    print('  ok   backslash-survival: command multiset src == payload')
    corrupt = src.replace(b'\\ell', b'\rell', 1)          # item-144 corruption: \ell -> CR + "ell"
    fire('CTRL-S1 backslash-survival detects injected \\ell corruption',
         bool(pk.escape_survival(corrupt, payload)))
    corrupt2 = src.replace(b'\\star', b'star', 1)
    fire('CTRL-S2 backslash-survival detects injected backslash loss',
         bool(pk.escape_survival(corrupt2, payload)))
    for name, rx in cfg.extra_forbidden:
        tok = {b'no-status-token': b'Status: X ', b'no-priority-token': b'Priority: X ',
               b'no-completion-token': b'Completion: X '}[name]
        inj = payload[:300] + tok + payload[300:]
        fire('CTRL-S3 ' + name.decode() + ' guard fires on injection',
             name in pk.guards(inj, cfg))
    fire('CTRL-S4 closer guard fires on truncation', 'closer' in pk.guards(payload[:-3], cfg))

    # splice --------------------------------------------------------------------
    i = pre.find(ANCHOR)
    assert i >= 0 and pre.count(ANCHOR) == 1, 'anchor not unique'
    assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not blank-line preceded'

    print('  ok   anchor byte %d (line %d), unique, blank-line preceded' % (i, pk.line_of(pre, i)))
    post = pk.splice_before(pre, ANCHOR, payload)
    assert len(post) == len(pre) + len(payload), 'byte accounting failed'
    assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:], 'splice content failed'
    j = post.index(ANCHOR)
    assert post[j - 4:j] == b'\r\n\r\n', 'blank line before anchor lost'

    lines = pk.splice_report(pre, payload, post, ANCHOR)
    open(os.path.join(HERE, 'payload-r1.tex'), 'wb').write(payload)
    open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)
    print('wrote payload-r1.tex and appH-spliced-r1.tex')
    print('expected POST sha1 check: %s %d B (PRE %d + INS %d)' %
          (pk.sha1(post), len(post), len(pre), len(payload)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
