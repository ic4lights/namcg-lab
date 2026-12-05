# make_payload_r1.py -- item 168 r1 payload generator (run from repo root):
#   python -I proposals/168-a-rank4-window-norm-comparison/make_payload_r1.py
# Builds the CRLF payload from payload_src_r1.tex (the corrected round-1 source: the draft's
# false "(0,2) window-independence" claim replaced by the exact drift excess and ratio, the
# corrected W(r02) B-term and ratio leading coefficient, the weight leading-order qualifier,
# and the regime-corrected W(r00) failure-mode wording), runs the shared kit guards with every
# positive control, adds proposal-specific controls (backslash-survival with injected item-144
# corruption; forbidden status tokens with injected fires; five corrected-claim text pins each
# with an injected fire), splices before the unique two-line anchor in
# chapters/appH-microscopic-proofs.tex, prints the kit byte-accounting lines, and writes
# payload-r1.tex + appH-spliced-r1.tex into this folder.
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, 'scripts')
import payload_kit as pk

PRE_SHA1 = '75492d2df57f50283819a254824396b7111a352e'
PRE_LEN = 1043174
ANCHOR = ('\\paragraph{Missing step.}\r\n'
          'An error-controlled identification of the algebraic inclusion generated\r\n').encode('ascii')

# corrected-claim text pins (draft -> r1 corrections), each with an injected positive control
CORRECT_R02_B      = rb'\bigl(s^2t^2-2r_*^2t^2-\ell^2s^2-4\ell^2r_*^2\bigr)'
STALE_R02_B        = rb'\bigl(\ell^2s^2-2r_*^2t^2+s^2t^2\bigr)'
EXCESS_PIN         = rb'\frac{r_*^2t^2}{16}\Bigl(\Lambda_s-\lambda-\frac{\lambda^2}{2}\Bigr)'
EXCESS_VARIANT     = rb'\frac{r_*^2t^2}{16}\Bigl(\Lambda_s-\lambda-\frac{\lambda^2}{4}\Bigr)'
CORRECT_DRIFT      = rb'does not keep its recorded value'
STALE_IDENT        = rb'identical on the two windows'
R02R_C1            = rb'\frac{4\ell^{2}}{3(\ell^{2}+2t^{2})}'
STALE_R02R         = rb'\frac{t^{2}}{2(\ell^{2}+2t^{2})}'
WEIGHT_QUAL        = rb'being the leading order in \(s/r_*\) of this'
STALE_WEIGHT       = rb'against the recorded model value'

def fire(name, cond):
    print(('  FIRE ' if cond else '  DEAD ') + name)
    if not cond:
        raise AssertionError('positive control did not fire: ' + name)

def main():
    pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    payload = pk.to_crlf_payload(src)   # ends in exactly one blank line (closer CRLF CRLF)

    cfg = pk.GuardConfig(start=b'\\paragraph{',
                         closer=b'closes nothing in Problem~A.\r\n\r\n',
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

    # corrected-claim text pins: corrected string present exactly once, stale draft
    # string absent; positive control injects the stale variant into the payload
    pins = [
        ('P1 r02 B-term corrected; draft B-term absent', CORRECT_R02_B, STALE_R02_B),
        ('P2 drift excess present; lambda^2/4 variant absent', EXCESS_PIN, EXCESS_VARIANT),
        ('P3 corrected drift phrasing present; false window-independence absent',
         CORRECT_DRIFT, STALE_IDENT),
        ('P4 r02 ratio leading coefficient corrected; draft second-order form absent',
         R02R_C1, STALE_R02R),
        ('P5 weight leading-order qualifier present; draft phrasing absent',
         WEIGHT_QUAL, STALE_WEIGHT),
    ]
    for name, needle, stale in pins:
        ok = (payload.count(needle) == 1) and (stale not in payload)
        print(('  ok   ' if ok else '  FAIL ') + name)
        if not ok:
            raise AssertionError('text pin failed: ' + name)
        mut = payload.replace(needle, stale, 1)
        assert mut != payload, 'pin not injectable: ' + name
        fire('CTRL-S5 ' + name + ' pin detects injected stale variant',
             (mut.count(needle) != 1) or (stale in mut))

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

    pk.splice_report(pre, payload, post, ANCHOR)
    open(os.path.join(HERE, 'payload-r1.tex'), 'wb').write(payload)
    open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)
    print('wrote payload-r1.tex and appH-spliced-r1.tex')
    return 0

if __name__ == '__main__':
    sys.exit(main())