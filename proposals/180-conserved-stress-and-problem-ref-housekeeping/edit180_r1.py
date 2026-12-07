#!/usr/bin/env python3
r"""Item 180 r1: byte-level replace-once corrections.

(1) Stress wording (appE, appJ, ch18): "conserved extra tensor" / "divergenceless entanglement stress"
    re-worded to the joint-conservation content of thm:conservation (item-178 precedent).
(2) Problem~\ref{sec:status-I} sites outside the problem-ledger appendix: the \ref prints a section number,
    so each becomes "Problem~I (Section~\ref{sec:status-I})", "Problem~I" (repeat in the same section) or
    "Section~\ref{sec:status-I}" (inside the agenda paragraph that is itself Problem I).

Run from the repository root:
    python proposals/180-conserved-stress-and-problem-ref-housekeeping/edit180_r1.py
Writes only <stem>-spliced-r1.tex files inside the proposal folder. All old/new texts are raw strings.
"""
import os
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/180-conserved-stress-and-problem-ref-housekeeping'
CRLF = b'\r\n'

# repo path -> (PRE sha1, PRE bytes)
FILES = {
    'chapters/appE-rar-bridge.tex': ('610044a67f19d5c1f5c40121b7b21698ed9137e6', 13921),
    'chapters/appJ-summary.tex': ('97d712d72c0ffeebd16a357b4421065ce8b4be4e', 5721),
    'chapters/ch18-epilogue.tex': ('f529a3690c924011463c8966791580a3f5c2b2f2', 4319),
    'chapters/appC-integrator.tex': ('223e0c4694449e2dd152143c4c284d8e8e3b3e22', 7889),
    'chapters/ch02-preliminaries.tex': ('a3526d1fc2b9b617d2560d5c7ff68221b5c7e895', 23615),
    'chapters/ch06-entanglement-equilibrium.tex': ('fa2221221e0c3ba7c8c1e1c22e38d11ac87af029', 20170),
    'chapters/ch10-lorentz-locking.tex': ('cc39a5baa3d692fd97b01bb8ba81b061c57cc2c4', 18486),
    'chapters/ch11-conservation.tex': ('eaba42f96af5dfef63604da73c0d8622d8d46708', 18360),
    'chapters/ch13-cores-galaxies.tex': ('f305038a11bd66ccca103867375ad4567e5f5e04', 17258),
    'chapters/ch14-dissipation.tex': ('b01bd8322474cda0ccc6297fa4ce1b00ea1bce81', 17372),
    'chapters/ch17-agenda.tex': ('1a5fb39b47ff9e8eec0f7da349b1e048b1f764db', 39763),
}

FULL = r'Problem~I (Section~\ref{sec:status-I})'
OLDREF = r'Problem~\ref{sec:status-I}'

# (tag, repo path, first PRE line, old lines, new lines, stale phrases that must vanish from the file)
EDITS = [
    ('S1-appE', 'chapters/appE-rar-bridge.tex', 15,
     [r'NAMCG, after Theorems~\ref{thm:mT}--\ref{thm:conservation}, is',
      r'Einstein gravity plus a conserved extra tensor obtained by',
      r'varying an entanglement functional of baryonic regions. In a'],
     [r'NAMCG, after Theorems~\ref{thm:mT}--\ref{thm:conservation}, is',
      r'Einstein gravity plus an extra tensor obtained by varying an',
      r'entanglement functional of baryonic regions; under the hypotheses',
      r'of Theorem~\ref{thm:conservation} that tensor is conserved only',
      r'jointly with the matter and tensor stresses. In a'],
     [rb'conserved extra tensor']),
    ('S2-appJ', 'chapters/appJ-summary.tex', 117,
     [r'gravity with a structural \(G_{\mathrm{eff}}\), a massless spin-2',
      r'sector, a divergenceless entanglement stress, and a consistent'],
     [r'gravity with a structural \(G_{\mathrm{eff}}\), a massless spin-2',
      r'sector, an entanglement stress that is divergenceless only jointly',
      r'with the matter and tensor stresses (Theorem~\ref{thm:conservation}),',
      r'and a consistent'],
     [rb'divergenceless entanglement stress']),
    ('S3-ch18', 'chapters/ch18-epilogue.tex', 5,
     [r'matrix order parameter to an infrared equation that is Einstein gravity',
      r'plus a divergenceless entanglement stress, with a structural heat-kernel'],
     [r'matrix order parameter to an infrared equation that is Einstein gravity',
      r'plus an entanglement stress, conserved only jointly with the matter',
      r'and tensor stresses (Theorem~\ref{thm:conservation}), with a structural heat-kernel'],
     [rb'divergenceless entanglement stress']),
]

# Problem-reference sites: (tag, path, PRE line, old line, new line)
REFS = [
    ('P01-appC', 'chapters/appC-integrator.tex', 168,
     r'requires the response calculation of Problem~\ref{sec:status-I},',
     r'requires the response calculation of Problem~I (Section~\ref{sec:status-I}),'),
    ('P02-ch02', 'chapters/ch02-preliminaries.tex', 486,
     r'in Problem~\ref{sec:status-I}. Because \(I(A:B)\) is built from',
     r'in Problem~I (Section~\ref{sec:status-I}). Because \(I(A:B)\) is built from'),
    ('P03-ch06', 'chapters/ch06-entanglement-equilibrium.tex', 343,
     r'origin is Problem~\ref{sec:status-I}. It is flagged here so that',
     r'origin is Problem~I (Section~\ref{sec:status-I}). It is flagged here so that'),
    ('P04-ch10', 'chapters/ch10-lorentz-locking.tex', 415,
     r'connection remains Problem~\ref{sec:status-I}.',
     r'connection remains Problem~I (Section~\ref{sec:status-I}).'),
    ('P05-ch11', 'chapters/ch11-conservation.tex', 227,
     r'in Problem~\ref{sec:status-I}.' + '\r\n\r\n' + r'\begin{proposition}',
     r'in Problem~I (Section~\ref{sec:status-I}).' + '\r\n\r\n' + r'\begin{proposition}'),
    ('P06-ch11', 'chapters/ch11-conservation.tex', 326,
     r'Problem~\ref{sec:status-I}.' + '\r\n\r\n' + r'This is still not a model',
     r'Problem~I (Section~\ref{sec:status-I}).' + '\r\n\r\n' + r'This is still not a model'),
    ('P07-ch11', 'chapters/ch11-conservation.tex', 332,
     r'calculation of Problem~\ref{sec:status-I}.',
     r'calculation of Problem~I.'),
    ('P08-ch11', 'chapters/ch11-conservation.tex', 368,
     r'remains Problem~\ref{sec:status-I}.',
     r'remains Problem~I (Section~\ref{sec:status-I}).'),
    ('P09-ch13', 'chapters/ch13-cores-galaxies.tex', 408,
     r'part of Problem~\ref{sec:status-I}. Chapter~15 integrates a',
     r'part of Problem~I (Section~\ref{sec:status-I}). Chapter~15 integrates a'),
    ('P10-ch14', 'chapters/ch14-dissipation.tex', 29,
     r'dynamics, as required by Problem~\ref{sec:status-I}.',
     r'dynamics, as required by Problem~I (Section~\ref{sec:status-I}).'),
    ('P11-ch14', 'chapters/ch14-dissipation.tex', 150,
     r'nor the sign of \(\Gamma\); Problem~\ref{sec:status-I} states the',
     r'nor the sign of \(\Gamma\); Problem~I (Section~\ref{sec:status-I}) states the'),
    ('P12-ch14', 'chapters/ch14-dissipation.tex', 199,
     r'dynamical calculation in Problem~\ref{sec:status-I} is supplied.',
     r'dynamical calculation in Problem~I (Section~\ref{sec:status-I}) is supplied.'),
    ('P13-ch14', 'chapters/ch14-dissipation.tex', 313,
     r'Problem~\ref{sec:status-I}. Observable consequences such as',
     r'Problem~I (Section~\ref{sec:status-I}). Observable consequences such as'),
    ('P14-ch14', 'chapters/ch14-dissipation.tex', 363,
     r'    Problem~\ref{sec:status-I}, state the passivity condition.',
     r'    Problem~I (Section~\ref{sec:status-I}), state the passivity condition.'),
    ('P15-ch17', 'chapters/ch17-agenda.tex', 593,
     r'assumptions are recorded in Problem~\ref{sec:status-I}; no static-tail',
     r'assumptions are recorded in Section~\ref{sec:status-I}; no static-tail'),
]


def b(lines_or_str):
    if isinstance(lines_or_str, list):
        return CRLF.join(x.encode('ascii') for x in lines_or_str)
    return lines_or_str.encode('ascii')


def stem(path):
    return os.path.basename(path)[:-4]


def build(verbose=True):
    """Return {path: (pre, post)} and the list of (tag, path, old, new) edits applied."""
    pre = {p: pk.read(p, sha1=s, length=n) for p, (s, n) in FILES.items()}
    cur = dict(pre)
    applied = []
    for tag, path, line, old, new, stale in EDITS:
        o, nw = b(old), b(new)
        i = cur[path].find(o)
        assert pre[path].count(o) == 1, tag + ': old text not unique in PRE'
        assert pk.line_of(pre[path], pre[path].index(o)) == line, tag + ': PRE line mismatch'
        for s in stale:
            assert pre[path].count(s) == 1, tag + ': stale phrase count in PRE != 1'
        cur[path] = pk.replace_once(cur[path], o, nw)
        for s in stale:
            assert cur[path].count(s) == 0, tag + ': stale phrase survives'
        applied.append((tag, path, o, nw))
        if verbose:
            print('%s %s L%d: replaced %d B -> %d B; stale phrases gone: %d' % (tag, path, line, len(o), len(nw), len(stale)))
    for tag, path, line, old, new in REFS:
        o, nw = b(old), b(new)
        assert OLDREF.encode() in o and OLDREF.encode() not in nw, tag + ': ref form'
        assert pre[path].count(o) == 1, tag + ': old text not unique in PRE'
        assert pk.line_of(pre[path], pre[path].index(o)) == line, tag + ': PRE line mismatch'
        cur[path] = pk.replace_once(cur[path], o, nw)
        applied.append((tag, path, o, nw))
        if verbose:
            print('%s %s L%d: replaced %d B -> %d B' % (tag, path, line, len(o), len(nw)))
    for p in FILES:
        assert cur[p].count(OLDREF.encode()) == 0, p + ': Problem~ref sec:status-I survives'
    # stale-text control: re-applying any edit to POST must fail (old text gone)
    for tag, path, o, nw in applied:
        try:
            pk.replace_once(cur[path], o, nw)
            raise SystemExit('CTRL-DEAD stale ' + tag)
        except AssertionError:
            pass
    if verbose:
        print('CTRL-FIRED stale-text re-application refused for all %d edits' % len(applied))
    return {p: (pre[p], cur[p]) for p in FILES}, applied


def main():
    res, _ = build()
    for p, (pre, post) in res.items():
        out = os.path.join(D, stem(p) + '-spliced-r1.tex')
        open(out, 'wb').write(post)
        print('%s PRE %s %d B -> POST %s %d B (%+d) -> %s' % (p, pk.sha1(pre), len(pre), pk.sha1(post), len(post),
                                                           len(post) - len(pre), out))


if __name__ == '__main__':
    main()
