# r2 edits applied to the copied files (asserted byte surgery, then compile-check).
import os, py_compile
here = os.path.dirname(os.path.abspath(__file__))

def ed(fn, pairs):
    p = os.path.join(here, fn)
    d = open(p, 'r', encoding='utf-8', newline='').read()
    for old, new, cnt in pairs:
        assert d.count(old) == cnt, (fn, old[:70], d.count(old))
        d = d.replace(old, new)
    open(p, 'w', encoding='utf-8', newline='').write(d)
    print('EDITED', fn)

# ---- payload_src_r2.tex: gatekeeper Corrected snippet verbatim ----
ed('payload_src_r2.tex', [(
'''relative ratio \\(s^2(4t^2+Q_W^2+\\ell^2)/(2r_*^2t^2)\\): at \\(t=s\\) the recorded regime
\\(\\ell\\ll s\\ll r_*\\) with \\(s^2\\gg\\ell r_*\\) suppresses it below
\\(2s^2/r_*^2 + O(\\ell^2/r_*^2 + s^4/r_*^4)\\). For general \\(y_*\\) the same bound holds''',
'''relative ratio \\(s^2(4t^2+Q_W^2+\\ell^2)/(2r_*^2)\\): at \\(t=s\\) this equals
\\(2s^4/r_*^2 + O(\\ell^2s^2/r_*^2 + s^6/r_*^4)\\), suppressed when \\(s\\ll r_*\\). For
general \\(y_*\\) the same bound holds''', 1)])

# ---- make_payload_r2.py: file names, header, ratio-text pin + CTRL-S5 ----
ed('make_payload_r2.py', [
('# make_payload_r1.py -- item 167 r1 payload generator (run from repo root):\n'
 '#   python -I proposals/167-a-rank4-products-remainder-bound/make_payload_r1.py\n',
 '# make_payload_r2.py -- item 167 r2 payload generator (run from repo root):\n'
 '#   python -I proposals/167-a-rank4-products-remainder-bound/make_payload_r2.py\n'
 '# r2: corrects the relative N-ratio sentence (review-r1 finding 1) and adds a text-pinning\n'
 '# guard for it with positive control CTRL-S5 (review-r1 finding 2).\n', 1),
("    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()",
 "    src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()", 1),
("    fire('CTRL-S4 closer guard fires on truncation', 'closer' in pk.guards(payload[:-3], cfg))\n",
 "    fire('CTRL-S4 closer guard fires on truncation', 'closer' in pk.guards(payload[:-3], cfg))\n"
 "\n"
 "    # r2 ratio-text pin (review-r1 finding 2): corrected ratio present, stale 1/t^2 absent\n"
 "    if CORRECT_RATIO not in payload:\n"
 "        raise AssertionError('ratio-text pin: corrected ratio substring missing')\n"
 "    if BAD_RATIO in payload:\n"
 "        raise AssertionError('ratio-text pin: stale (2r_*^2t^2) present')\n"
 "    print('  ok   ratio-text pin: corrected ratio present; stale (2r_*^2t^2) absent')\n"
 "    bad = payload.replace(CORRECT_RATIO, STALE_RATIO, 1)\n"
 "    assert bad != payload, 'ratio-text pin: CORRECT_RATIO not injectable'\n"
 "    fire('CTRL-S5 ratio-text pin detects injected 1/t^2 variant',\n"
 "         (CORRECT_RATIO not in bad) and (BAD_RATIO in bad))\n", 1),
("PRE_SHA1 = 'db4ea3286cc37f0630ecaad74741e53521058c73'\n",
 "PRE_SHA1 = 'db4ea3286cc37f0630ecaad74741e53521058c73'\n"
 "CORRECT_RATIO = rb'relative ratio \\(s^2(4t^2+Q_W^2+\\ell^2)/(2r_*^2)\\)'\n"
 "STALE_RATIO   = rb'relative ratio \\(s^2(4t^2+Q_W^2+\\ell^2)/(2r_*^2t^2)\\)'\n"
 "BAD_RATIO     = b'(2r_*^2t^2)'\n", 1),
("    open(os.path.join(HERE, 'payload-r1.tex'), 'wb').write(payload)\n"
 "    open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)\n"
 "    print('wrote payload-r1.tex and appH-spliced-r1.tex')\n",
 "    open(os.path.join(HERE, 'payload-r2.tex'), 'wb').write(payload)\n"
 "    open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)\n"
 "    print('wrote payload-r2.tex and appH-spliced-r2.tex')\n", 1)])
py_compile.compile(os.path.join(here, 'make_payload_r2.py'), doraise=True)

# ---- pins167_r2.py: r2 pins + r1 audit pins ----
ed('pins167_r2.py', [
('# pins167_r1.py -- item 167 r1 byte/anchor pins (run from repo root):\n'
 '#   python -I proposals/167-a-rank4-products-remainder-bound/pins167_r1.py\n',
 '# pins167_r2.py -- item 167 r2 byte/anchor pins (run from repo root):\n'
 '#   python -I proposals/167-a-rank4-products-remainder-bound/pins167_r2.py\n'
 '# Pins the r2 generation and audits that the superseded r1 artifacts are byte-identical.\n', 1),
("PAY = read(os.path.join(HERE, 'payload-r1.tex'))\nPOST = read(os.path.join(HERE, 'appH-spliced-r1.tex'))",
 "PAY = read(os.path.join(HERE, 'payload-r2.tex'))\nPOST = read(os.path.join(HERE, 'appH-spliced-r2.tex'))", 1),
("sys.exit(0 if (ok_pre and ok_acct and ok_pay and PRE.count(ANCHOR) == 1 and i > 0\n"
 "               and PRE[i-4:i] == b'\\r\\n\\r\\n') else 1)",
 "# r2 text pins: corrected ratio present, stale ratio absent in payload AND spliced file\n"
 "ok_txt = (b'(2r_*^2t^2)' not in PAY and b'(2r_*^2t^2)' not in POST\n"
 "          and PAY.count(rb'relative ratio \\(s^2(4t^2+Q_W^2+\\ell^2)/(2r_*^2)\\)') == 1)\n"
 "print('PIN RATIO corrected=1 stale_absent=True -> %s' % ('OK' if ok_txt else 'MISMATCH'))\n"
 "# r1 audit: superseded artifacts unchanged (kept for audit)\n"
 "PAY1 = read(os.path.join(HERE, 'payload-r1.tex'))\n"
 "POST1 = read(os.path.join(HERE, 'appH-spliced-r1.tex'))\n"
 "ok_r1 = (sha1(PAY1) == '7279a02037b7c77dbd767e41ce3fef017d1a0510' and len(PAY1) == 4061\n"
 "         and sha1(POST1) == '2912cc74c302b832391c00b084a2149e8231c041' and len(POST1) == 1043217)\n"
 "print('PIN R1-AUDIT payload-r1.tex %s/4061 spliced %s/1043217 -> %s'\n"
 "      % (sha1(PAY1)[:8], sha1(POST1)[:8], 'OK (kept for audit)' if ok_r1 else 'MISMATCH'))\n"
 "sys.exit(0 if (ok_pre and ok_acct and ok_pay and ok_txt and ok_r1\n"
 "               and PRE.count(ANCHOR) == 1 and i > 0\n"
 "               and PRE[i-4:i] == b'\\r\\n\\r\\n') else 1)", 1)])
py_compile.compile(os.path.join(here, 'pins167_r2.py'), doraise=True)
print('ALL R2 EDITS OK, COMPILES')
