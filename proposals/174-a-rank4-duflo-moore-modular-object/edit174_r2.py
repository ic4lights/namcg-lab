# -*- coding: utf-8 -*-
"""Item 174 r2: byte-wise edits of payload_src_r1.tex -> payload_src_r2.tex, and bib174_r2.bib.
Pins the r1 source, applies each replacement exactly once, asserts that the stale r1 text is gone and the new text
present, and fires a stale-text positive control for every edit (the stale check must flag a copy into which the
old text is re-injected).  All TeX literals are raw bytes.  Writes SRC_PIN_r2.txt.  Run from the repo root:
    python proposals/174-a-rank4-duflo-moore-modular-object/edit174_r2.py
Re-running is safe: it always starts from the pinned r1 source and overwrites only the r2 outputs."""
import os, hashlib

D = 'proposals/174-a-rank4-duflo-moore-modular-object'
R1_SHA1, R1_LEN = 'bf002bd6ac5a77a02745b35e814774ac875062b2', 8437

src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == R1_SHA1 and len(src) == R1_LEN, 'r1 source pin'
assert b'\r' not in src
print('payload_src_r1.tex pin OK: sha1 %s %d B' % (R1_SHA1, R1_LEN))

EDITS = [
    ('F7a', rb'For \(\psi,\phi\in\mathcal H\), the Plancherel theorem',
            rb'For \(\psi_1,\psi_2\in\mathcal H\), the Plancherel theorem'),
    ('F7b', rb'\int_{G_\pi}\bigl|\langle\pi(g)\psi,\phi\rangle\bigr|^2\,\mathrm dg=\|\phi\|^2\,\|\mathcal C\psi\|^2,',
            rb'\int_{G_\pi}\bigl|\langle\pi(g)\psi_1,\psi_2\rangle\bigr|^2\,\mathrm dg=\|\psi_2\|^2\,\|\mathcal C\psi_1\|^2,'),
    ('F5', rb'both sides being finite exactly when \(\psi\) lies in the domain of \(\mathcal C\).',
           rb'both sides being finite, for \(\psi_2\neq0\), exactly when \(\psi_1\) lies in the domain of \(\mathcal C\).'),
    ('F6', rb'A positive self-adjoint operator is fixed by its quadratic form, so \(\mathcal C\) is the Duflo--Moore operator of \(\pi\)~\cite{DufloMoore1976} for this normalization of the Haar measure.',
           rb'A positive self-adjoint operator is fixed by its quadratic form, so, in the normalization fixed by this orthogonality relation and this Haar measure, \(\mathcal C\) is the operator called the Duflo--Moore operator of \(\pi\) in~\cite{Aniello2003}, and \(\mathcal C^{-2}\) is what~\cite{DufloMoore1976} call the formal degree of \(\pi\), as stated in~\cite{Aniello2003}.'),
    ('F3', rb'on positive operators is the Plancherel weight carried by \(\pi\).',
           rb'on positive operators is the Plancherel weight carried by \(\pi\); for other \(T\) it denotes the same trace whenever \(\mathcal C^{-1}T\,\mathcal C^{-1}\) is trace class, as it is for \(T=Q_{\alpha,n}(f)\) below.'),
    ('F2', rb'This intrinsic modular object supplies no modular Hamiltonian of a region.',
           rb'As a modular object of the whole irreducible algebra, \(\varphi_{\mathrm P}\) supplies no modular Hamiltonian of a region.'),
    ('F4', rb'No normal state of the irreducible algebra has',
           rb'No faithful normal state of the irreducible algebra has'),
    ('F9a', rb'Let \(\mathcal H_-\) be the spectral subspace of \(X_2\) for \((-\infty,0)\), that is \(\zeta_1>0\);',
            rb'Let \(\mathcal H_-\) be the spectral subspace of \(X_2\) for \((-\infty,0)\), that is \(\zeta_1>0\), which is the range of the projection \(P_{\pi/2}\) of the paragraph on rotation-covariant cuts;'),
    ('F9b', rb'Let \(J_{\mathcal L}\) be complex conjugation of functions of \(\zeta\), and let \(\mathcal L\subset\mathcal H_-\) be',
            rb'Let \(J_{\mathcal L}\) be complex conjugation of functions of \(\zeta\); by irreducibility it is, up to a phase, the only antiunitary with \(J_{\mathcal L}X_kJ_{\mathcal L}=-X_k\) for \(k=0,1\) and \(J_{\mathcal L}X_kJ_{\mathcal L}=X_k\) for \(k=2,3\).' + b'\n' +
            rb'Let \(\mathcal L\subset\mathcal H_-\) be'),
    ('F8', rb'The pair formed by \(\mathcal L\) and the positive-energy translations',
           rb'The pair formed by \(\mathcal L\) and the translations with positive generator'),
    ('F9c', rb'is therefore a standard pair built from the matrices alone.' + b'\n',
            rb'is therefore a standard pair built from the matrices alone; the phase of \(J_{\mathcal L}\) replaces \(\mathcal L\) by a unimodular multiple of itself.' + b'\n'),
]


def stale(buf):
    """Edits whose r1 text is still present (or whose r2 text is missing / duplicated)."""
    return [n for n, old, new in EDITS if old in buf or buf.count(new) != 1]


cur = src
for name, old, new in EDITS:
    assert cur.count(old) == 1, '%s: old text occurs %d times (must be exactly once)' % (name, cur.count(old))
    assert new not in cur, '%s: new text already present' % name
    nxt = cur.replace(old, new, 1)
    assert len(nxt) == len(cur) - len(old) + len(new)
    i = cur.index(old)
    assert nxt == cur[:i] + new + cur[i + len(old):]
    cur = nxt
    print('EDIT %-4s applied exactly once (%+d B)' % (name, len(new) - len(old)))
out = cur
assert not stale(out), stale(out)
print('stale-text check: CLEAN (no r1 text survives; every r2 text occurs once)')
for name, old, new in EDITS:
    bad = out.replace(new, old, 1)
    assert name in stale(bad), 'stale-text control dead for ' + name
    bad2 = out + old
    assert name in stale(bad2), 'stale-text append control dead for ' + name
    print('CTRL-FIRED stale-text %s (r1 text restored / re-injected)' % name)
assert b'\r' not in out and all(c < 128 for c in out)
assert out.count(b'\\') == src.count(b'\\') + sum(new.count(b'\\') - old.count(b'\\') for _, old, new in EDITS)
print('backslash accounting: r1 %d + delta %d = r2 %d' % (src.count(b'\\'), out.count(b'\\') - src.count(b'\\'), out.count(b'\\')))
assert rb'\phi' not in out
print('no \\phi in r2 source (F7)')

open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(out)
pin = '%s %d\n' % (hashlib.sha1(out).hexdigest(), len(out))
open(os.path.join(D, 'SRC_PIN_r2.txt'), 'w', newline='\n').write(pin)
print('wrote payload_src_r2.tex: sha1 %s' % pin.strip())

BIB = (rb'@article{DufloMoore1976,' + b'\r\n' +
       rb'  author  = {Duflo, Michel and Moore, Calvin C.},' + b'\r\n' +
       rb'  title   = {On the regular representation of a nonunimodular locally compact group},' + b'\r\n' +
       rb'  journal = {Journal of Functional Analysis},' + b'\r\n' +
       rb'  volume  = {21},' + b'\r\n' +
       rb'  number  = {2},' + b'\r\n' +
       rb'  pages   = {209--243},' + b'\r\n' +
       rb'  year    = {1976},' + b'\r\n' +
       rb'  doi     = {10.1016/0022-1236(76)90079-3}' + b'\r\n' +
       rb'}' + b'\r\n' + b'\r\n' +
       rb'@misc{Aniello2003,' + b'\r\n' +
       rb'  author  = {Aniello, P.},' + b'\r\n' +
       rb'  title   = {Square integrable projective representations and square integrable' + b'\r\n' +
       rb'             representations modulo a relatively central subgroup ({I}): basic results},' + b'\r\n' +
       rb'  year    = {2003},' + b'\r\n' +
       rb'  eprint  = {quant-ph/0302200},' + b'\r\n' +
       rb'  archivePrefix = {arXiv}' + b'\r\n' +
       rb'}' + b'\r\n')
r1bib = open(os.path.join(D, 'bib174.bib'), 'rb').read().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
assert BIB.startswith(r1bib), 'DufloMoore1976 entry must be byte-identical to r1 (CRLF-normalized)'
assert all(c < 128 for c in BIB)
open(os.path.join(D, 'bib174_r2.bib'), 'wb').write(BIB)
print('wrote bib174_r2.bib: sha1 %s %d B (DufloMoore1976 unchanged from r1; Aniello2003 added)'
      % (hashlib.sha1(BIB).hexdigest(), len(BIB)))
