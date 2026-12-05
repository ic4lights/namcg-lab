# make_payload_r2.py -- item 168 r2 payload generator (run from repo root):
#   python -I scripts/run_capped.py --timeout 300 -- python -I proposals/168-a-rank4-window-norm-comparison/make_payload_r2.py
# r2 applies the single review-r1 finding-1 correction: the unsourced regime factor
# "3.7" -> the sourced "3.66" (probe_regime_ratios.log 3.664962; proposal D8). The
# source is payload_src_r2.tex (supersession-by-copy from the byte-frozen
# payload_src_r1.tex, single-site asserted surgery). All r1 controls are kept
# (22 kit controls + CTRL-S1..S4 + P1-P5 with CTRL-S5 fires) and a new text pin P6
# with positive control CTRL-S6 pins the corrected factor and the absence of "3.7".
# Splices before the unique two-line Missing-step anchor in
# chapters/appH-microscopic-proofs.tex, prints the kit byte-accounting lines, and
# writes payload-r2.tex + appH-spliced-r2.tex into this folder. The r1 artifacts
# (payload-r1.tex, payload_src_r1.tex, appH-spliced-r1.tex) are NOT touched.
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
# r2 pin (review-r1 finding 1): sourced regime factor present, unsourced "3.7" absent
CORRECT_REGIME     = rb'factor \(3.66\) at \(s^2/(\ell r_*)=25\)'
STALE_REGIME       = rb'factor \(3.7\) at \(s^2/(\ell r_*)=25\)'

def fire(name, cond):
    print(('  FIRE ' if cond else '  DEAD ') + name)
    if not cond:
        raise AssertionError('positive control did not fire: ' + name)

def main():
    pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
    src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
    assert len(src) == 5989 and src.count(b'3.7') == 0 and src.count(b'3.66') == 1
    payload = pk.to_crlf_payload(src)   # ends in exactly one blank line (closer CRLF CRLF)
    # r1->r2 payload byte diff: exactly the single regime-factor fix (review-r1 finding 1), nothing else
    r1 = open(os.path.join(HERE, 'payload-r1.tex'), 'rb').read()
    _bs = chr(92).encode()
    _old = _bs + b'(3.7' + _bs + b') at'
    _new = _bs + b'(3.66' + _bs + b') at'
    assert len(_old) == 10 and len(_new) == 11
    assert r1.count(_old) == 1, r1.count(_old)
    assert payload == r1.replace(_old, _new, 1), 'r1->r2 payload diff is not exactly the single regime-factor fix'
    assert len(payload) == len(r1) + 1
    print('  ok   r1->r2 payload byte diff == single fix 3.7 -> 3.66: %d -> %d B (+1)' % (len(r1), len(payload)))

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

    # r2 regime-factor pin (review-r1 finding 1): "3.66" present once, "3.7" absent
    ok6 = (payload.count(CORRECT_REGIME) == 1) and (STALE_REGIME not in payload) \
          and (b'3.7' not in payload)
    print(('  ok   ' if ok6 else '  FAIL ') +
          'P6 regime factor corrected to sourced 3.66; unsourced 3.7 absent')
    if not ok6:
        raise AssertionError('r2 regime pin failed')
    mut6 = payload.replace(CORRECT_REGIME, STALE_REGIME, 1)
    assert mut6 != payload, 'P6 pin not injectable'
    fire('CTRL-S6 P6 regime-factor pin detects injected unsourced 3.7',
         (CORRECT_REGIME not in mut6) or (b'3.7' in mut6))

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
    open(os.path.join(HERE, 'payload-r2.tex'), 'wb').write(payload)
    open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
    print('wrote payload-r2.tex and appH-spliced-r2.tex')
    return 0

if __name__ == '__main__':
    sys.exit(main())
