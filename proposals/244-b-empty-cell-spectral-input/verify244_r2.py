r"""Item 244 round 2 -- verification pack.

Run from anywhere:  python -I proposals/244-b-empty-cell-spectral-input/verify244_r2.py
(exit 0 = every check PASS and every control fired)

PART A  re-runs the round-1 numeric pack in full (verify244_r1.py, unchanged on
        disk, 92 checks and 12 controls).  Its budget clock is reset here so the
        two parts do not share one deadline.
PART B  checks the corrected payload TEXT surface: right margin and inline-math
        byte length on the new snippet lines, the review's required/forbidden
        needles, the surviving closer and display, the reference surface, the
        absence of any closure or status string, and the mechanical fact that no
        check anywhere depends on the identification sentence correction 2 deleted.
PART C  adds numeric teeth for the two corrected sentences (review F4 and F5):
        the uniform-cone bulk/atom split that puts the finite mass n on the bulk
        lattice, the strict positivity and mirror symmetry of the smallest
        certified offset, the theta mass one carried by the parabolic pair, and
        the decay rate the pair-sum lemma's correction actually resolves to.

No check asserts anything the corrected payload does not assert.  PART C supports
the two corrected sentences only; it introduces no new manuscript claim.
"""
import importlib.util
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes((13, 10))
NL = bytes((10,))
BS = bytes((92,))

spec = importlib.util.spec_from_file_location(
    'payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

spec = importlib.util.spec_from_file_location(
    'edit244_payload_r2', os.path.join(HERE, 'edit244_payload_r2.py'))
ed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ed)

spec = importlib.util.spec_from_file_location(
    'verify244_r1', os.path.join(HERE, 'verify244_r1.py'))
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)

ive = v1.ive
CANON = os.path.join(HERE, 'payload_244_r2_canonical.tex')
SRC1 = os.path.join(HERE, 'payload_src_r1.tex')
V1SRC = os.path.join(HERE, 'verify244_r1.py')
LABEL = b'eq:per-ray-bessel-sum'
CLOSER = b'Problem~B remains open and' + CRLF + b'PROGRAMME CONDITIONAL.' + CRLF + CRLF
LIMIT_LINE = 100
LIMIT_INLINE = 90

# the sentences correction 2 deleted (review F4) and correction 1 rewrote (F3, F11)
DELETED = [b'The identity is what the computation establishes',
           b'The mechanism',
           b'the Schl',
           b'the endpoint',
           b'redistributed by the shear',
           b'that is the same',
           b'whose pair sum is one half']


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


# ===================================================================== PART B
def h1_margin(canon, enforce=None):
    """Right-margin hygiene on the payload source.

    enforce is the list of byte lines whose LENGTH must stay within LIMIT_LINE: the
    new snippet lines, the surface correction 1 owns.  Payload-wide, the limits that
    can actually produce an Overfull hbox are enforced -- the longest unbreakable
    word and the longest inline-math body -- because LaTeX breaks a prose line at
    spaces, so a long source line that still breaks is not a margin breach.  The
    payload-wide maximum line length is reported as information only.
    Returns (failures, max line, max word, max inline body, n inline spans)."""
    bad = []
    lines = canon.split(CRLF)
    ml = max(len(x) for x in lines)
    mw = max((len(y) for x in lines for y in x.split(b' ')), default=0)
    inl = re.findall(re.escape(BS + b'(') + rb'(.*?)' + re.escape(BS + b')'), canon)
    mi = max((len(s) for s in inl), default=0)
    if enforce:
        for t in enforce:
            if len(t) > LIMIT_LINE:
                bad.append('new-line-len=%d>%d' % (len(t), LIMIT_LINE))
    if mw > LIMIT_LINE:
        bad.append('word-len=%d>%d' % (mw, LIMIT_LINE))
    if mi > LIMIT_INLINE:
        bad.append('inline-len=%d>%d' % (mi, LIMIT_INLINE))
    return bad, ml, mw, mi, len(inl)


def h2_needles(canon):
    """The review's corrections are present exactly once; the r1 defects are gone."""
    return ed.g_forbidden_required(canon.replace(CRLF, NL))


def h3_closer(canon, r1_closer):
    """The scoped closer survives byte-identically and PROGRAMME CONDITIONAL occurs
    exactly once, at the end of the payload."""
    bad = []
    if canon.count(CLOSER) != 1:
        bad.append('closer-count=%d' % canon.count(CLOSER))
    if not canon.endswith(CLOSER):
        bad.append('does-not-end-with-closer')
    if canon.count(b'PROGRAMME CONDITIONAL') != 1:
        bad.append('pc-count')
    if r1_closer is not None and CLOSER not in r1_closer:
        bad.append('closer-not-in-r1-payload')
    return bad


def display_block(t):
    """The pair-sum display: the equation environment enclosing S(a,x)."""
    key = b'S(a,x)'
    if key not in t:
        return None
    i = t.index(key)
    s = t.rindex(bS_begin(), 0, i)
    e = t.index(bS_end(), i) + len(bS_end())
    return t[s:e]


def h4_display(canon, r1_canon):
    """The pair-sum display is byte-identical between r1 and r2: correction 1
    rewrote only the prose around it (review: the display L28-32 is unchanged)."""
    bad = []
    da = display_block(canon.replace(CRLF, NL))
    db = display_block(r1_canon.replace(CRLF, NL))
    if da is None or db is None:
        bad.append('display-not-found')
    elif da != db:
        bad.append('display-differs-from-r1')
    if da is not None and da.count(bS_frac12()) != 1:
        bad.append('frac-count=%d' % da.count(bS_frac12()))
    return bad

def bS_frac12():
    return BS + b'tfrac12'


def bS_begin():
    return BS + b'begin{equation}'


def bS_end():
    return BS + b'end{equation}'


def h5_refs(canon):
    """The only cross-reference surface is three eqref to one label defined exactly
    once in chapters/; no new label, ref or cite."""
    bad = []
    if BS + b'label{' in canon:
        bad.append('payload-defines-a-label')
    if BS + b'ref{' in canon:
        bad.append('payload-uses-ref')
    if BS + b'cite' in canon:
        bad.append('payload-uses-cite')
    eqs = re.findall(re.escape(BS + b'eqref{') + rb'([^}]*)\}', canon)
    if len(eqs) != 3:
        bad.append('eqref-count=%d' % len(eqs))
    if any(t != LABEL for t in eqs):
        bad.append('eqref-target')
    n = 0
    chap = os.path.join(ROOT, 'chapters')
    for dp, _, fs in os.walk(chap):
        for f in fs:
            if f.endswith('.tex'):
                n += rd(os.path.join(dp, f)).count(BS + b'label{' + LABEL + b'}')
    if n != 1:
        bad.append('label-defined-%d-times' % n)
    return bad


def h6_no_closure(canon):
    """No closure claim and no status, priority or completion classification."""
    bad = []
    for tok in (b'is now established', b'is closed', b'closes Problem',
                b'Problem~B is solved', b'fully established',
                b'Status:', b'Priority:', b'Completion:'):
        if tok in canon:
            bad.append('claim:' + tok.decode())
    return bad


def h7_no_dependency(blob, phrases):
    """The deleted identification sentence appears in neither the payload nor the
    round-1 verification source, so no check in this pack depends on it."""
    return [p.decode() for p in phrases if p in blob]


# ===================================================================== PART C
# Each check below is a predicate applied to measured data; each control applies
# the SAME predicate to a mutated input and requires it to return False.  No
# control is a standalone arithmetic assertion of its own (the r1 F6/F2 defect).

def pred_n1(ws, n):
    """theta mass of the certified set is n and the parabolic pair carries exactly 1."""
    mass = float(np.sum(ws * 0.5))
    par = float((ws[0] + ws[n]) * 0.5)
    return abs(mass - n) < 1e-12 and abs(par - 1.0) < 1e-12


def pred_n2(bulk, atom, n):
    """bulk lattice + mu=0 atom = n, while the bulk lattice alone is not n."""
    return abs(bulk + atom - n) < 1e-9 and abs(bulk - n) > 0.05


def pred_n2b(ratio, law):
    """the atom's tail integral grows like sqrt, not like a convergent integral."""
    return ratio > 1.9 and abs(ratio - law) / law < 0.03


def pred_n3(us):
    """u_k strictly increasing (so u_0 is the smallest offset and is positive
    for eta > 0) and mirror-symmetric, u_n = 1 - u_0."""
    return (bool(np.all(np.diff(us) > 0.0)) and bool(us[0] > 0.0)
            and abs(us[-1] - (1.0 - us[0])) < 1e-12)


def pred_n4(s1, s2, rate, floor):
    """both corrections sit above the double-precision floor and the resolved rate is 2."""
    return bool(s1 > floor and s2 > floor and abs(rate - 2.0) < 0.01)


def n1_parabolic_pair():
    """The corrected F4 sentence: the two split parabolic shears sit at the mirror
    offsets u_0 and 1-u_0 = u_n, each of weight one, so together they carry theta
    mass one, and the whole certified set carries n."""
    for n in (1, 2, 3, 5):
        for eta in (0.3, 0.8):
            us = v1.u_k(np.arange(n + 1), n, eta)
            ws = np.array([1.0 if k in (0, n) else 2.0 for k in range(n + 1)])
            mass = float(np.sum(ws * 0.5))
            par = float((ws[0] + ws[n]) * 0.5)
            mir = float(abs(us[n] - (1.0 - us[0])))
            v1.check('N1 n=%d eta=%.2f  theta mass %.12f = n; parabolic pair %.12f = 1; '
                     '|u_n-(1-u_0)| %.1e' % (n, eta, mass, par, mir),
                     pred_n1(ws, n) and mir < 1e-12)


def n2_uniform_split():
    """The corrected F4 sentence, measured at x=20: on the uniform cone the bulk
    lattice 2 sum_{m>=1} e^{-x} I_{m/n}(x) carries n minus the mu=0 atom, the atom
    is e^{-x} I_0(x) ~ (2 pi x)^{-1/2}, and only the sum of the two is n."""
    x = 20.0
    tail = (2.0 * np.pi * x) ** -0.5
    for n in (1, 2, 3):
        m = np.arange(1, 200)
        bulk = 2.0 * float(np.sum(ive(m / n, x)))
        atom = float(ive(0.0, x))
        v1.check('N2 n=%d x=%g  bulk %.9f + atom %.9f = %.12f (dev %.1e from n); '
                 'bulk alone deviates by %.4f; atom vs (2pi x)^-1/2 = %.9f (%.2f%%)'
                 % (n, x, bulk, atom, bulk + atom, abs(bulk + atom - n),
                    abs(bulk - n), tail, 100 * abs(atom - tail) / tail),
                 pred_n2(bulk, atom, n) and abs(atom - tail) / tail < 0.02)


def n2b_divergence():
    """The atom is the non-integrable deficit: its tail integral grows like sqrt,
    so it cannot be part of a finite theta mass."""
    from scipy.integrate import quad
    f = lambda t: float(ive(0.0, t))
    i100 = quad(f, 1.0, 100.0, limit=400)[0]
    i400 = quad(f, 1.0, 400.0, limit=800)[0]
    ratio = i400 / i100
    law = (np.sqrt(400.0) - 1.0) / (np.sqrt(100.0) - 1.0)
    v1.check('N2b atom tail: I(400)/I(100) = %.6f vs sqrt-law %.6f (%.2f%%); '
             'I(100)=%.6f, I(400)=%.6f' % (ratio, law, 100 * abs(ratio - law) / law,
                                           i100, i400),
             pred_n2b(ratio, law))


def n3_smallest_offset():
    """The corrected F4 sentence: u_0 = pi^-1 arccos(sech eta) is strictly positive
    for every eta > 0, is the smallest certified offset, mirrors u_n, and degenerates
    to 0 at eta = 0 where the parabolic pair collides."""
    for n in (1, 2, 3, 4):
        for eta in (0.05, 0.3, 1.0):
            us = v1.u_k(np.arange(n + 1), n, eta)
            mir = float(abs(us[n] - (1.0 - us[0])))
            v1.check('N3 n=%d eta=%.2f  u_0=%.12f > 0; u_k increasing; u_n-(1-u_0) %.1e'
                     % (n, eta, us[0], mir), pred_n3(us))
    # small-eta law.  sech eta = 1 - eta^2/2 + O(eta^4) and arccos(1-d) = sqrt(2d)(1+O(d)),
    # so u_0 = (eta/pi)(1 + O(eta^2)); the leading deviation is quadratic in eta.
    for eta in (0.01, 0.05):
        u0 = float(v1.u_k(np.array([0]), 4, eta)[0])
        dev = abs(u0 / (eta / np.pi) - 1.0)
        v1.check('N3b eta=%.2f  u_0/(eta/pi) = %.8f, deviation %.2e (leading law eta/pi)'
                 % (eta, u0 / (eta / np.pi), dev), dev < 0.002)
    u0 = float(v1.u_k(np.array([0]), 4, 0.0)[0])
    v1.check('N3c eta=0  u_0 = %.1e (the parabolic pair collides; strict positivity fails)'
             % u0, u0 < 1e-15)


def n4_rate():
    """The corrected F5 sentence: what the computation establishes is the density
    statement together with a numerically resolved decay rate.  At a=0.25 the
    correction S-1/2 falls with rate 2 to within the subleading terms, at x values
    still far above the double-precision floor."""
    a = 0.25
    x1, x2 = 10.0, 14.0
    s1 = v1.pair_sum(a, x1) - 0.5
    s2 = v1.pair_sum(a, x2) - 0.5
    rate = float(np.log(s1 / s2) / (x2 - x1))
    floor = 1e2 * np.finfo(float).eps
    v1.check('N4 a=%.2f  S-1/2: %.4e at x=%g, %.4e at x=%g (floor %.1e, margin %.0fx); '
             'rate %.6f, |rate-2| %.4f' % (a, s1, x1, s2, x2, floor, s2 / floor,
                                           rate, abs(rate - 2.0)),
             pred_n4(s1, s2, rate, floor))
    return s1, s2, rate, x1, x2, floor


def main():
    print('=' * 100)
    print('PART A   round-1 numeric pack, re-run in full (verify244_r1.py, unchanged)')
    print('=' * 100)
    v1.START = time.time()
    rcA = v1.main()

    canon = rd(CANON)
    r1_canon = kit.to_crlf_payload(rd(SRC1))
    r1_closer = r1_canon[r1_canon.index(CLOSER):] if CLOSER in r1_canon else None

    print('')
    print('=' * 100)
    print('PART B   corrected payload text surface (right margin, needles, closer, refs)')
    print('=' * 100)
    # NEW_A and NEW_B do not end in a newline, so splitting the concatenation
    # would glue the last line of A to the first line of B
    newlines = ed.NEW_A.split(NL) + ed.NEW_B.split(NL)
    bad, ml, mw, mi, ni = h1_margin(canon, enforce=newlines)
    r1ml = max(len(x) for x in r1_canon.split(CRLF))
    clines = canon.split(CRLF)
    missing = [t for t in newlines if t not in clines]
    det = ('H1 right margin: %d new snippet lines, longest %d B (limit %d), all '
           'present in the payload: %s; payload-wide longest unbreakable word %d B '
           'and longest inline-math body %d B over %d spans (limits %d/%d); '
           'payload-wide longest source line %d B vs r1 %d B (informational: '
           'LaTeX breaks prose at spaces)')
    det = det % (len(newlines), max(len(x) for x in newlines), LIMIT_LINE, not missing,
                 mw, mi, ni, LIMIT_LINE, LIMIT_INLINE, ml, r1ml)
    v1.check(det, not bad and not missing,
             '%s missing=%d' % (repr(bad), len(missing)))
    inj = canon + CRLF + BS + b'noindent' + BS + b'(' + b'x' * 300 + BS + b')' + CRLF
    v1.control('H1 ctrl (a 300-char unbreakable inline-math run must breach the margin)',
               bool(h1_margin(inj)[0]))
    v1.control('H1 ctrl (a 120-char unbreakable word must breach the margin)',
               bool(h1_margin(canon.replace(b'equation}', b'y' * 120 + b'equation}'))[0]))
    v1.control('H1 ctrl (an over-long new snippet line must breach the enforced surface)',
               bool(h1_margin(canon, enforce=[b'x' * 150])[0]))

    bad2 = h2_needles(canon)
    v1.check('H2 review needles present once, r1 defects absent (%d required, %d forbidden)'
             % (len(ed.REQUIRED), len(ed.FORBIDDEN)), not bad2, repr(bad2))
    v1.control('H2 ctrl (an inserted r1 forbidden string must be caught)',
               bool(h2_needles(canon + b' redistributed by the shear.' + CRLF)))
    v1.control('H2 ctrl (a deleted r2 required string must be caught)',
               bool(h2_needles(canon.replace(ed.REQUIRED[3][1], b'', 1))))

    bad3 = h3_closer(canon, r1_closer)
    v1.check('H3 scoped closer byte-identical to the r1 payload, PROGRAMME CONDITIONAL once',
             not bad3, repr(bad3))
    v1.control('H3 ctrl (a mutated closer must be caught)',
               bool(h3_closer(canon.replace(b'PROGRAMME CONDITIONAL.',
                                            b'PROGRAMME CONDITIONAL, closed.'), r1_closer)))
    v1.control('H3 ctrl (a deleted closer must be caught)',
               bool(h3_closer(canon.replace(CLOSER, b'', 1), r1_closer)))

    bad4 = h4_display(canon, r1_canon)
    v1.check('H4 pair-sum display byte-identical to r1', not bad4, repr(bad4))
    v1.control('H4 ctrl (a mutated display coefficient must be caught)',
               bool(h4_display(canon.replace(b'I_{a+2j}', b'I_{a+3j}', 1), r1_canon)))

    bad5 = h5_refs(canon)
    v1.check('H5 reference surface: 3 eqref to %s, no new label/ref/cite' % LABEL.decode(),
             not bad5, repr(bad5))
    v1.control('H5 ctrl (an appended duplicate label must be caught -- the r1 no-op mutation)',
               bool(h5_refs(canon + NL + BS + b'label{' + LABEL + b'}' + NL)))
    v1.control('H5 ctrl (an eqref to another label must be caught)',
               bool(h5_refs(canon.replace(BS + b'eqref{' + LABEL + b'}',
                                          BS + b'eqref{eq:other}', 1))))
    v1.control('H5 ctrl (an inserted ref command must be caught)',
               bool(h5_refs(canon + NL + BS + b'ref{' + LABEL + b'}' + NL)))
    v1.control('H5 ctrl (an inserted cite command must be caught)',
               bool(h5_refs(canon + NL + BS + b'cite{key}' + NL)))

    bad6 = h6_no_closure(canon)
    v1.check('H6 no closure claim, no Status:/Priority:/Completion: string', not bad6, repr(bad6))
    v1.control('H6 ctrl (an inserted closure claim must be caught)',
               bool(h6_no_closure(canon + b'Problem~B is now established.' + CRLF)))

    bad7a = h7_no_dependency(canon, DELETED)
    bad7b = h7_no_dependency(rd(V1SRC), DELETED)
    v1.check('H7 the sentence correction 2 deleted appears in neither the payload nor the '
             'round-1 verification source (%d phrases tested)' % len(DELETED),
             not bad7a and not bad7b, repr(bad7a + bad7b))
    v1.control('H7 ctrl (the deleted phrase injected into the r1 source must be caught)',
               bool(h7_no_dependency(rd(V1SRC) + b' ' + DELETED[1], DELETED)))

    print('')
    print('=' * 100)
    print('PART C   numeric teeth for the two corrected sentences (F4, F5)')
    print('=' * 100)
    n1_parabolic_pair()
    n2_uniform_split()
    n2b_divergence()
    n3_smallest_offset()
    s1, s2, rate, x1, x2, floor = n4_rate()

    n = 4
    ws = np.array([1.0 if k in (0, n) else 2.0 for k in range(n + 1)])
    ws_bad = ws.copy(); ws_bad[0] = 2.0
    ws_drop = np.array([0.0] + [2.0] * (n - 1) + [0.0])
    v1.control('N1 ctrl (a parabolic weight of 2 must break theta mass = n)',
               not pred_n1(ws_bad, n))
    v1.control('N1 ctrl (dropping the parabolic pair must break theta mass = n)',
               not pred_n1(ws_drop, n))

    x = 20.0
    m = np.arange(1, 200)
    bulk2 = 2.0 * float(np.sum(ive(m / 2, x)))
    v1.control('N2 ctrl (the bulk lattice alone must NOT equal n)',
               not pred_n2(bulk2, 0.0, 2))
    v1.control('N2 ctrl (the atom alone must NOT equal n)',
               not pred_n2(0.0, float(ive(0.0, x)), 2))

    from scipy.integrate import quad
    e100 = quad(lambda t: np.exp(-t), 1.0, 100.0)[0]
    e400 = quad(lambda t: np.exp(-t), 1.0, 400.0)[0]
    law = (np.sqrt(400.0) - 1.0) / (np.sqrt(100.0) - 1.0)
    v1.control('N2b ctrl (an integrable kernel must not show the sqrt growth)',
               not pred_n2b(e400 / e100, law))

    us0 = v1.u_k(np.arange(5), 4, 0.3)
    us_bad = us0.copy(); us_bad[-1] = 1.0 + us_bad[0]
    v1.control('N3 ctrl (strict positivity must fail at eta = 0)',
               not pred_n3(v1.u_k(np.arange(5), 4, 0.0)))
    v1.control('N3 ctrl (a broken mirror u_n = 1-u_0 must be caught)',
               not pred_n3(us_bad))
    v1.control('N3 ctrl (a reversed offset order must break "increasing")',
               not pred_n3(us0[::-1].copy()))

    s2b = v1.pair_sum(0.25, 18.0) - 0.5
    v1.control('N4 ctrl (x=18 falls below the precision floor, so the rate must break)',
               not pred_n4(s1, s2b, float(np.log(s1 / s2b) / (18.0 - x1)), floor))
    v1.control('N4 ctrl (a wrong denominator must break rate = 2)',
               not pred_n4(s1, s2, float(np.log(s1 / s2) / (2.0 * (x2 - x1))), floor))

    print('')
    print('=' * 100)
    tot = len(v1.RESULTS)
    npass = sum(1 for _, o, _ in v1.RESULTS if o)
    nctl = len(v1.CONTROLS)
    nfire = sum(1 for _, f, _ in v1.CONTROLS if f)
    print('SUMMARY-R2  checks %d/%d PASS   controls %d/%d FIRED   elapsed %.1fs   PART A rc=%d'
          % (npass, tot, nfire, nctl, time.time() - v1.START, rcA))
    if npass != tot:
        print('  failing:', [t for t, o, _ in v1.RESULTS if not o])
    if nfire != nctl:
        print('  silent controls:', [t for t, f, _ in v1.CONTROLS if not f])
    return 0 if (npass == tot and nfire == nctl and rcA == 0) else 1


if __name__ == '__main__':
    sys.exit(main())
