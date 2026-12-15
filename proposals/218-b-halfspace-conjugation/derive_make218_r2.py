# -*- coding: utf-8 -*-
"""Derives make218_r2.py from make218_r1.py by exactly-once byte replacements (r1 file untouched; CRLF kept).
In this file a backtick stands for a regex backslash inside replacement texts ('@' is passed through to the T() convention); converted with bytes([92])."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
B = lambda s: s.encode('ascii').replace(bytes([96]), BS)
src = open(os.path.join(HERE, 'make218_r1.py'), 'rb').read().replace(b'\r\n', b'\n')
assert b'\r' not in src
n_bs0 = src.count(BS)
R = [
    ("Generator for proposal 218 round 1 (insert-only", "Generator for proposal 218 round 2 (insert-only"),
    ("Pins PRE, loads payload_src_r1.tex (LF)", "Pins PRE, loads payload_src_r2.tex (LF)"),
    ("writes appH-spliced-r1.tex and splice-r1.txt.",
     "writes appH-spliced-r2.tex and splice-r2.txt.\nRound 2 adds replaced-wording guards (r1 wordings absent) and the two-key OS cite guard."),
    ("make218_r1.py   (first run writes pins_r1.txt", "make218_r2.py   (first run writes pins_r2.txt"),
    ("PINS_FILE = os.path.join(HERE, 'pins_r1.txt')", "PINS_FILE = os.path.join(HERE, 'pins_r2.txt')"),
    ("raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()",
     "raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()"),
    ("print('PINS written to pins_r1.txt;", "print('PINS written to pins_r2.txt;"),
    ("COUNTS = {b'Theta': 28,", "COUNTS = {b'Sigma': 2, b'Theta': 28,"),
    ("assert raw.count(BS) == payload.count(BS) == 409, raw.count(BS)",
     "assert raw.count(BS) == payload.count(BS) == 412, raw.count(BS)"),
    ("(total 409)", "(total 412)"),
    ("(T('Suppose that the state space of the slice is the reconstruction of~@cite{OsterwalderSchrader1973}'), 'OS-input'),",
     "(T('Suppose that the state space of the slice is the reconstruction of~@cite{OsterwalderSchrader1973,OsterwalderSchrader1975}'), 'OS-input'),\n"
     "    (b'from the Euclidean Gaussian measure of the background with a pairing', 'N3-background-measure'),\n"
     "    (T('for the whole content, in the sense of the doubled integral with the fields identified across the slice used in the preceding paragraphs.'), 'N1-qualifier'),\n"
     "    (T('The factorisation of the connection sector at @(@Sigma@), its edge modes and the measure of the matrix integral are not treated.'), 'N1-scope'),\n"
     "    (b'it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra.', 'N4-clause'),\n"
     "    (T('the positivity of~@cite{OsterwalderSchrader1973,OsterwalderSchrader1975}'), 'N2-positivity-cite'),"),
    ("assert re.findall(re.escape(BS) + rb'cite`{([^}]*)`}', payload) == [b'OsterwalderSchrader1973'] * 2\n"
     "print('GUARD  no label, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer; cites = OsterwalderSchrader1973 x2')",
     "CITES = [b'OsterwalderSchrader1973,OsterwalderSchrader1975'] * 2\n"
     "_cite = lambda p: re.findall(re.escape(BS) + rb'cite`{([^}]*)`}', p)\n"
     "assert _cite(payload) == CITES\n"
     "assert _cite(payload.replace(BS + b'cite{OsterwalderSchrader1973,OsterwalderSchrader1975}', BS + b'cite{OsterwalderSchrader1973}', 1)) != CITES, 'cite guard vacuous'\n"
     "print('GUARD  no label, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer; cites = {OsterwalderSchrader1973,OsterwalderSchrader1975} x2; CTRL fires on a one-key cite')\n"
     "REPLACED = [T('for the whole content. '), T('for the whole content.') + CRLF, b'Gaussian measure with a pairing',\n"
     "            T('@cite{OsterwalderSchrader1973}'), b'beyond its two-point function. The statement']\n"
     "for tok in REPLACED:\n"
     "    assert payload.count(tok) == 0, ('r1 wording still present', tok)\n"
     "_r1 = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())\n"
     "assert all(_r1.count(t) >= 1 for t in REPLACED[:1] + REPLACED[2:]), 'replaced-wording guard vacuous on the r1 payload'\n"
     "assert payload.count(b'whole content') == 1\n"
     "print('GUARD  replaced r1 wordings absent (%d); CTRL fires on the r1 payload; whole content only with the N1 qualifier' % len(REPLACED))"),
    ("assert b'OsterwalderSchrader1973' in keys or 'OsterwalderSchrader1973' in keys, 'cite key not in bib'",
     "for _k in ('OsterwalderSchrader1973', 'OsterwalderSchrader1975'):\n    assert _k.encode() in keys or _k in keys, ('cite key not in bib', _k)"),
    ("out = os.path.join(HERE, 'appH-spliced-r1.tex')", "out = os.path.join(HERE, 'appH-spliced-r2.tex')"),
    ("lines += ['payload_src_r1.tex LF source:", "lines += ['payload_src_r2.tex LF source:"),
    ("generator CTRLs: escape-survival (rho, bar, theta, Theta), overclaim, label,",
     "generator CTRLs: escape-survival (rho, bar, theta, Theta), overclaim, label, two-key cite, replaced-wording,"),
    ("open(os.path.join(HERE, 'splice-r1.txt'),", "open(os.path.join(HERE, 'splice-r2.txt'),"),
    ("print('report -> splice-r1.txt; spliced -> appH-spliced-r1.tex')",
     "print('report -> splice-r2.txt; spliced -> appH-spliced-r2.tex')"),
]
for o, n in R:
    o, n = B(o), B(n)
    assert src.count(o) == 1, (o[:70], src.count(o))
    src = src.replace(o, n)
left = [l for l in src.split(b'\n') if b'_r1' in l or b'-r1' in l]
print('lines still mentioning r1 (_r1/-r1 tokens; expected: only the two replaced-wording CTRL lines):')
for l in left:
    print('  ', l.decode()[:110])
assert len(left) == 2
out = src.replace(b'\n', b'\r\n')
open(os.path.join(HERE, 'make218_r2.py'), 'wb').write(out)
print('make218_r2.py written: %d B, backslashes %d -> %d' % (len(out), n_bs0, src.count(BS)))
