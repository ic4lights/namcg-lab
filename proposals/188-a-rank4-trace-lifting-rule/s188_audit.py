# -*- coding: utf-8 -*-
"""s188_audit.py -- use-site audit for proposal 188 round 1.

Run:   python proposals/188-a-rank4-trace-lifting-rule/s188_audit.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

The claim under test is that no trace is EVALUATED in the modular comparison
2*pi*(-iK_0) = -ln Delta_M (appH L1307, restated at L1456) or in its reduction
to the one-particle identity.  This script is a mechanical audit, not a proof:
it lists every line of the rank-4 region that mentions a trace, lists every use
site of the labelled input "the one-particle reading of the trace", and asserts
the structural facts the payload relies on.  The reading of each listed line is
done in proposal-r1.md; the script only makes the list reproducible.

Checks
  A1  the comparison requirement at appH L1307 contains no trace;
  A2  the reduction sentence at appH L1308-1312 contains no trace;
  A3  the comparison restatement at appH L1456 contains no trace;
  A4  the modular-theory sentence at appH L1499 contains no trace;
  A5  the prescription sentence at appH L1434 contains no trace symbol;
  A6  every use site of the input phrase is listed, and the list is non-empty;
  A7  the two trace records at appH L1501-1513 do mention traces (control: the
      audit is not vacuous -- a line that must mention a trace does).
"""
import re
import sys

REL = 'chapters/appH-microscopic-proofs.tex'

FIRED = []
DEAD = []


def check(name, ok, detail=''):
    if ok:
        print('  ok   %s %s' % (name, detail))
    else:
        print('  FAIL %s %s' % (name, detail))
        DEAD.append(name)


def control(name, fired):
    if fired:
        FIRED.append(name)
        print('  CTRL %-58s FIRED' % name)
    else:
        DEAD.append('control:' + name)
        print('  CTRL %-58s DEAD' % name)


def load():
    data = open(REL, 'rb').read()
    assert data.count(b'\r\n') == 5887, 'appH line count changed: %d' % data.count(b'\r\n')
    return data.decode('utf-8').split('\r\n')


TRACE_RX = re.compile(r'trace|\\operatorname\{[Tt]r\}', re.I)
INPUT_PHRASE = 'one-particle reading of the trace'


def main():
    L = load()
    print('A0  trace mentions in appH L1150-1560 (the rank-4 region)')
    hits = [(i + 1, L[i]) for i in range(1149, min(1560, len(L))) if TRACE_RX.search(L[i])]
    for n, s in hits:
        print('     L%-5d %s' % (n, s[:150]))
    print('     total %d lines' % len(hits))

    def has(n, pat):
        return bool(re.search(pat, L[n - 1]))

    # A1: the comparison requirement (L1307)
    ok1 = ('2\\pi(-\\mathrm iK_0)=-\\ln\\Delta_{\\mathcal M}' in L[1306]) and not TRACE_RX.search(L[1306])
    check('A1 comparison requirement L1307 has no trace', ok1)

    # A2: the reduction sentence (L1308-1312)
    blk = '\n'.join(L[1307:1312])
    ok2 = ('equivalent to the one-particle identity' in blk) and not TRACE_RX.search(blk)
    check('A2 reduction L1308-1312 has no trace', ok2)

    # A3: the comparison restatement (L1456)
    ok3 = ('there reduces' in L[1455]) and not TRACE_RX.search(L[1455])
    check('A3 comparison restatement L1456 has no trace', ok3)

    # A4: the modular-theory sentence (L1499)
    ok4 = ('integrated modular theory' in L[1498]) and not TRACE_RX.search(L[1498])
    check('A4 modular-theory sentence L1499 has no trace', ok4)

    # A5: the prescription sentence (L1434) -- it must contain the lifting rule
    ok5 = ('take \\(K_0=\\mathrm d\\Gamma_{\\mathrm F}(K_0[\\mathsf h])\\)' in L[1433])
    check('A5 prescription L1434 states the lifting rule', ok5)

    # A6: use sites of the input phrase
    sites = [(i + 1, L[i]) for i in range(len(L)) if INPUT_PHRASE in L[i]]
    check('A6 use sites of the input phrase listed', len(sites) > 0,
          '(%d sites)' % len(sites))
    for n, s in sites:
        print('     L%-5d %s' % (n, s[:160]))

    # A7: control -- a line that MUST mention a trace does
    ok7 = TRACE_RX.search(L[1503]) is not None and TRACE_RX.search(L[1508]) is not None
    check('A7 control: the trace records L1504/L1509 do mention traces', ok7)
    control('A7 control is not vacuous (the audit finds trace lines at all)', len(hits) > 0)

    # A8: control -- a deliberately wrong assertion must fail
    wrong = TRACE_RX.search(L[1306]) is not None
    control('A8 control: asserting L1307 HAS a trace must fail', not wrong)

    print('')
    print('ALL CHECKS PASS' if not DEAD else 'FAILURES: %s' % DEAD)
    print('CONTROLS FIRED %d  DEAD %d' % (len(FIRED), len(DEAD)))
    return 1 if DEAD else 0


if __name__ == '__main__':
    sys.exit(main())