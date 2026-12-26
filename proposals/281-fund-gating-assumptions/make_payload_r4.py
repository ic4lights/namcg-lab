"""Package 281 r4 - payload generator (mechanics only; never judges mathematics).

Run from anywhere:  python make_payload_r4.py
r4 = r3 plus the scan-pass findings adopted in proposal-r4.md. This script
  1. pins review-r2.md, the five scan attestations (scratch/gk281/scan-attestation-{1..5}-of-5.md) and
     scratch/gk281/manifest-sha1.txt by sha1, and checks every manifest entry (30 chapter files + bib) against
     the live tree (sha1 and bytes); any mismatch aborts;
  2. pins the 38 r3 payload sources (sha1 each) and builds payload_src_r4/: every r3 source copied byte-for-byte,
     except the NEW texts of E01, E03, E04, E07, E12, E16, E17, each changed by literal substring replacements
     (old substring once in the r3 NEW, new substring once in the r4 NEW), plus five new edits E18-E22 whose
     OLD/NEW are literals below; the gatekeeper's verbatim strings for E18 (pass 2), the E03 referent fix
     (pass 5), E19 (pass 4) and E20 (pass 4) are asserted to occur in the pinned attestations;
     drift controls: the r4 tree differs from r3 in exactly the intended files; review/attestation/manifest
     pins, r3 source pins and the attestation strings each have an injected control that must FIRE;
  3. against the pinned r3 POST (*-spliced-r3.tex): every r3 NEW being modified occurs once there, every new
     edit's OLD occurs once there and its NEW 0 times;
  4. keeps every r2/r3 guard: pinned live PREs, OLD once in PRE and before its own splice, NEW absent from PRE,
     label carry-over, scripts/payload_kit.py guards with every kit positive control firing, HTML-entity guard
     with an injected control, backslash survival with an injected control (one backslash dropped);
  5. splices sequentially with payload_kit.replace_once and writes <stem>-spliced-r4.tex.
Exit 0 iff everything passes.
"""
import hashlib
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

GK = os.path.join(ROOT, 'scratch', 'gk281')
REVIEW = (os.path.join(HERE, 'review-r2.md'), 'f6bde62949002034ea954d8563e7e5e495293191')
ATTEST = [(os.path.join(GK, 'scan-attestation-%d-of-5.md' % k), h) for k, h in enumerate([
    '7451959a01884502f084537dc75bafb5c06512f7',
    '869993d8e01651fd286320cf31b2f6985a81b9d7',
    '2c2cee5af346d98d63b9f89e05bb2adfa3101695',
    '95264145a5a63d233cfed2adfeb7c0058c16a7f3',
    '24ff1a68f1758b889547635cccd93fc8b43b4f4f'], start=1)]
MANIFEST = (os.path.join(GK, 'manifest-sha1.txt'), '0d644f7352ef8020aa447a423d332d01349c4480')
SRC3 = os.path.join(HERE, 'payload_src_r3')
SRC4 = os.path.join(HERE, 'payload_src_r4')
PINS = {
    'chapters/ch06-entanglement-equilibrium.tex': ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022),
    'chapters/ch07-massless-tensor.tex': ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725),
    'chapters/ch17-agenda.tex': ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763),
    'chapters/appH-microscopic-proofs.tex': ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367),
}
R3_POST = {
    'chapters/ch06-entanglement-equilibrium.tex': ('b6ce6744a47f4d05aca3404c9f04f8b1b3073706', 25033),
    'chapters/ch07-massless-tensor.tex': ('29c7e4cccddd867fde7362f9345d4ddba4c6136f', 30924),
    'chapters/ch17-agenda.tex': ('3773d61aa0e509f03af413799ed68bb1f9f2ba26', 40396),
    'chapters/appH-microscopic-proofs.tex': ('b55cca05df0c1b7143df7976fef5479ca604ca71', 1578724),
}
C6, C7, C17, AH = list(PINS)
EDITS = [  # (id, file, role) - splice order
    ('E01', C6, 'R1-a def:rhoD Presentation-A clause (r4: "do not all commute", P5-F7)'),
    ('E02', C6, 'R2-a def:allowed Conditions 2-4'),
    ('E03', C6, 'R2-b paragraph after Condition 3 remark (r4: referent P5-F1; family clause, decision R4-D1)'),
    ('E04', C6, 'R2-i ch06 bridge (r4: comma, P5-F7)'),
    ('E22', C6, 'r4 ch06 exercise 4 reads a family of states (decision R4-D1, Q8)'),
    ('E05', C7, 'R2-h ch07 learning outcome'),
    ('E06', C7, 'R2-g ch07 strategy'),
    ('E07', C7, 'R2-c lem:arbitrary statement and proof (r3: m3; r4: fixed-covariance clause, R4-D1)'),
    ('E08', C7, 'thm:mT proof, existence of a nonzero allowed T'),
    ('E09', C7, 'R2-d prop:mT-onshell existence witness (r3: m2 ball radius)'),
    ('E10', C7, 'paragraph after prop:mT-onshell, witness name'),
    ('E11', C7, 'R2-e paragraph after prop:mT-onshell, off-shell equivalence'),
    ('E11b', C7, 'r3 m1: antecedent of "applies to" (review-r2 fence)'),
    ('E12', C7, 'ch07 exercise on decay (r4: "conditions ... fail", P5-F4)'),
    ('E13', C17, 'R2-f ch17 Problem B scope sentence'),
    ('E14', AH, 'R1-b appH Jordan-cut echo'),
    ('E18', AH, 'r4 P2-F1 (MAJOR): H4 directions allowed only conditionally (pass-2 text)'),
    ('E15', AH, 'R2-j appH normalisation paragraph, hypothesis'),
    ('E16', AH, 'R2-j appH normalisation paragraph, on-shell sentence (r4: P3-F2 wording, P3-F1/P4-F4 clause)'),
    ('E19', AH, 'r4 P4-F3: L7769 attribution scoped to allowed deformations (pass-4 text)'),
    ('E20', AH, 'r4 P4-F1: "region of M" in the G replica opening sentence (pass-4 text)'),
    ('E17', AH, 'R1-c appH G replica exit (i) (r4: "single Jordan operator", P4-F2)'),
    ('E17b', AH, 'r3 M1: cover path integral clause (review-r2 fence)'),
    ('E21', AH, 'r4 P4-F2: benchmark cut is the half-spectrum of a single Jordan operator'),
]
R3_SRC_SHA1 = {
    'E01.new.tex': 'c6939eefc140a1b28f13ea40dddd3218b74a6447', 'E01.old.tex': 'f89d8a9c69d19267ce58a3cb67607ad5442680e8',
    'E02.new.tex': 'eb23d2192c773509d6b6f91cda782cdc5477d4a2', 'E02.old.tex': '46df5fd53c1d038c29749ea9cc532303ccbf7241',
    'E03.new.tex': 'a514d374262bba0e4054a30a242a3b2fa87507a7', 'E03.old.tex': 'a735f9db227994042468b0a164701c50f5afcf90',
    'E04.new.tex': 'da83d42a12130ad86971eca45c7b252a5cb8531c', 'E04.old.tex': '8031163a5bbaa621962e5b717d5c70b3f8c02dfc',
    'E05.new.tex': 'd87bbebca28dd4bf91a8caf9e415dad6df23816b', 'E05.old.tex': '0d4b30f1ba8e8eb6c6eeeae8b9bd8dcc88fb1d5c',
    'E06.new.tex': '7b6b58b54b453ef9ab6e92fe57140167a6e2ceb0', 'E06.old.tex': '871276b542a33d6a5936222e977df95c785ffcb7',
    'E07.new.tex': '3f314d56bcaa40185793f5e877285e3f565542d9', 'E07.old.tex': '8ab1d23065aad30f762c54db0c8473a887062e5d',
    'E08.new.tex': 'ec05b2c27ea0c6465a9c0caeb04b83704d391b83', 'E08.old.tex': '883d89876fbbf0a6dd2a8e69270790db12d43290',
    'E09.new.tex': 'c5782acc0747a649fa4d98133b8832b423d9b643', 'E09.old.tex': '0e461dabc0bca496557a85d0cbd167b6e65d2163',
    'E10.new.tex': 'e9dca3dad4824a8f29cbc01399d1836e18095995', 'E10.old.tex': '9b6e4bc801dac0c4a39339499af677d5346c3520',
    'E11.new.tex': 'e5e0da1e7a2abe1ae513fb0c00325fb6a96fd3a1', 'E11.old.tex': '9a26444ac9a658cac35a12c95ef77636ccf6aec7',
    'E11b.new.tex': 'ea61e15f15fd7d43985b61559891f83d9b0bb962', 'E11b.old.tex': 'b6630f55a3fd0f973326ef9117e6ce5b85216b6f',
    'E12.new.tex': 'b65d7a9ccd9bf1819b4b4602437ec935511d9605', 'E12.old.tex': '1354ca384d7c7560370062567e92b212bc8cdb00',
    'E13.new.tex': '64543a6d0e202889f29f65b2803bd282b976c7d1', 'E13.old.tex': 'b7b15092771f64ab30c446218fcb3f1bbb0a4d30',
    'E14.new.tex': '730561640749ea63f20e1cdcfbc85fec28cda839', 'E14.old.tex': 'be85e07d641b82fbf3cb5d4f2b636d1ed2d97f97',
    'E15.new.tex': 'd2433fb984c73411eb34a2fe9cfb25be3cd2e7f2', 'E15.old.tex': '49bc915aa9d4c22a1500cf52d85e44d44a8dacf9',
    'E16.new.tex': '7f372b65269f3b8c45bf0f809fbd3565394864e6', 'E16.old.tex': '4f3a4306599c84938fe9c254c323305ab6cca135',
    'E17.new.tex': '104267e9abbe385198a705a176f8a0691ecc2118', 'E17.old.tex': 'cffb49046d48c040be619e5b5567faca22d6cd87',
    'E17b.new.tex': 'cc94ce071b368c21ce9f9970f9fef41a60b53646', 'E17b.old.tex': '3a845bc96d90ef1a00ab5bdc62ab188eae53bb24',
}

# ---- r4 changes to r3 NEW texts: (file, old substring, new substring, finding) - LF bytes, raw literals
MODS = [
    ('E01.new.tex', rb'backgrounds the \(J_\mu\) do not commute and the algebra is not',
     rb'backgrounds the \(J_\mu\) do not all commute and the algebra is not', 'P5-F7 / pass-1 F3'),
    ('E03.new.tex', rb'''them together with the normalisation~\eqref{eq:Top-norm}.''',
     rb'''the allowed variations together with the
normalisation~\eqref{eq:Top-norm}. Since \(\delta S_D\) depends on
the family of Condition~4 and not only on \(\delta\Phi\), in
Assumption~\ref{ass:EE} it is taken along every such family that
preserves the local vacuum character of \(\rho\).''', 'P5-F1 referent; R4-D1 (P2-F3 / P5-F2 option (a))'),
    ('E04.new.tex', rb'allowed variations compatibility of the two forces',
     rb'allowed variations, compatibility of the two forces', 'P5-F7 comma'),
    ('E07.new.tex', rb'''  Condition~4. Conditions~1 and~2 hold by smoothness and decay. The''',
     rb'''  Condition~4. Along the family only the mean of the field changes,
  not its connected correlation functions, so for a Gaussian \(\rho\)
  the entropy of every region is unchanged along it: the family
  injects no excited-state entropy and preserves the local vacuum
  character of \(\rho\) (Section~\ref{sec:ch6-allowed}). Conditions~1
  and~2 hold by smoothness and decay. The''', 'R4-D1: the witness family is vacuum-character preserving'),
    ('E12.new.tex', rb'''Which condition of Definition~\ref{def:allowed}
    fails, and how''', rb'''Which conditions of Definition~\ref{def:allowed}
    fail, and how''', 'P5-F4'),
    ('E16.new.tex', rb'''On the allowed variations, which solve the field equation of the block, only \(m_T=0\) is required (Section~\ref{sec:ch7-theorem}).''',
     rb'''On the allowed variations, which for such a block solve its field equation, only \(m_T=0\) is required (Section~\ref{sec:ch7-theorem}). With the sign \(\lambda=-2/c\) of the next sentence and \(G_{\mathrm{eff}}=G_A\), the condition \(G_T=G_A\) is the normalisation~\eqref{eq:Top-norm}, which the deformations of the first sentence add to \(m_T=0\), and it has the form of the equality of coefficients in the induced-action reading of Problem~B in Chapter~\ref{ch:agenda}.''',
     'P3-F2 wording; P3-F1 / P4-F4 clause (identity verified: verify T11)'),
    ('E17.new.tex', rb'''the half-spectrum of a single
coordinate operator as their non-geometric variant''', rb'''the half-spectrum of a single
Jordan operator as their non-geometric variant''', 'P4-F2'),
]
# ---- new edits (OLD, NEW), LF bytes, raw literals
NEWEDITS = {
    'E18': (rb'Under Assumption~\ref{ass:EE}, stationarity',
            rb'Under Assumption~\ref{ass:EE}, if these directions are allowed in the sense of Definition~\ref{def:allowed}, which is not shown here, stationarity'),
    'E19': (rb'Whether the algebraic term is cancelled is the content of Assumption~\ref{ass:EE} and is not decided here.',
            rb'Whether the algebraic term is cancelled is the content of Assumption~\ref{ass:EE} on those of these deformations that are allowed in the sense of Definition~\ref{def:allowed}, and is not decided here.'),
    'E20': (rb'nor a branched cover, nor a factorization of the trace over a region.',
            rb'nor a branched cover, nor a factorization of the trace over a region of \(M\).'),
    'E21': (rb'in the sense of exit (i), is the half-spectrum of a single coordinate operator.',
            rb'in the sense of exit (i), is the half-spectrum of a single Jordan operator.'),
    'E22': (rb'''    Give one example of a \(\delta\Phi\) that changes the particle
    content of \(D\) (a one-particle excitation) and explain why
''', rb'''    Give one example of a family of states through \(\rho\) that
    changes the particle content of \(D\) (a one-particle
    excitation) and explain why
'''),
}
# ---- gatekeeper verbatim strings that the r4 texts must carry (attestation index, string)
ATTEST_STRINGS = [
    (2, rb'Under Assumption~\ref{ass:EE}, stationarity'),
    (2, rb'Under Assumption~\ref{ass:EE}, if these directions are allowed in the sense of Definition~\ref{def:allowed}, which is not shown here, stationarity'),
    (5, rb'is equivalent to its restriction to the allowed variations together with the normalisation~\eqref{eq:Top-norm}.'),
    (4, rb'is the content of Assumption~\ref{ass:EE} on those of these deformations that are allowed in the sense of Definition~\ref{def:allowed}, and is not decided here'),
    (4, rb'nor a factorization of the trace over a region of \(M\)'),
]
HTML = rb'&(?:amp|lt|gt|quot|apos|nbsp|#[0-9]+|#x[0-9A-Fa-f]+);'


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def rd(p):
    return open(p, 'rb').read()


def expect_fire(name, fn):
    try:
        fn()
    except AssertionError:
        print('control %s FIRED' % name)
        return
    raise AssertionError('control %s DEAD' % name)


def check_pin(b, h, what):
    assert sha1(b) == h, '%s sha1 drift: %s' % (what, sha1(b))


def check_manifest(man, live_reader):
    n = 0
    for ln in man.decode('utf-8').splitlines():
        p = ln.split()
        if len(p) < 3:
            continue
        b = live_reader(p[1])
        assert sha1(b) == p[0] and len(b) == int(p[2]), 'live file differs from manifest: %s' % p[1]
        n += 1
    assert n == 31, 'manifest has %d entries, expected 31' % n
    return n


def squash(b):
    """Whitespace-normalise (attestations wrap and indent); used only for string-presence checks."""
    return re.sub(rb'\s+', b' ', b)


def check_attest_strings(att, r4text):
    for k, s in ATTEST_STRINGS:
        assert squash(s) in squash(att[k]), 'string not in attestation %d: %r' % (k, s[:50])
        assert squash(s) in squash(r4text), 'attestation string not carried by r4 text: %r' % s[:50]


def build_src4():
    # pins: review, attestations, manifest; live tree vs manifest
    check_pin(rd(REVIEW[0]), REVIEW[1], 'review-r2.md')
    att = {}
    for k, (p, h) in enumerate(ATTEST, start=1):
        att[k] = rd(p)
        check_pin(att[k], h, os.path.basename(p))
    man = rd(MANIFEST[0])
    check_pin(man, MANIFEST[1], 'manifest-sha1.txt')
    live = lambda rel: rd(os.path.join(ROOT, rel))  # noqa: E731
    n = check_manifest(man, live)
    print('manifest: %d live files match (sha1 and bytes)' % n)
    expect_fire('attestation pin', lambda: check_pin(att[2].replace(b'MAJOR', b'major', 1), ATTEST[1][1], 'att2'))
    expect_fire('manifest live drift', lambda: check_manifest(
        man, lambda rel: live(rel) + (b' ' if rel.endswith('ch07-massless-tensor.tex') else b'')))
    # r3 sources
    names3 = sorted(os.listdir(SRC3))
    assert names3 == sorted(R3_SRC_SHA1), 'r3 source set drift'
    pins = {nm: sha1(rd(os.path.join(SRC3, nm))) for nm in names3}
    assert pins == R3_SRC_SHA1, 'r3 source sha1 drift: %r' % [k for k in pins if pins[k] != R3_SRC_SHA1[k]]
    out = {nm: rd(os.path.join(SRC3, nm)) for nm in names3}
    for nm, o, nw, why in MODS:
        assert b'\r' not in o + nw
        assert out[nm].count(o) == 1, 'MOD %s (%s): old substring occurs %d times' % (nm, why, out[nm].count(o))
        assert out[nm].count(nw) == 0, 'MOD %s: new substring already present' % nm
        out[nm] = out[nm].replace(o, nw)
        assert out[nm].count(nw) == 1 and out[nm].count(o) == 0, 'MOD %s not applied once' % nm
    for eid, (o, nw) in NEWEDITS.items():
        assert b'\r' not in o + nw
        out[eid + '.old.tex'], out[eid + '.new.tex'] = o, nw
    r4all = b'\n'.join(out[k] for k in sorted(out))
    check_attest_strings(att, r4all)
    expect_fire('attestation string', lambda: check_attest_strings(
        att, r4all.replace(b'which is not shown here', b'which is not proved here')))
    changed = sorted(nm for nm in out if nm not in pins or sha1(out[nm]) != pins[nm])
    want = sorted([m[0] for m in MODS] + ['%s.%s.tex' % (e, k) for e in NEWEDITS for k in ('old', 'new')])
    assert changed == want, 'r4 vs r3 change set drift: %r' % changed
    def same_set(c):
        assert sorted(c) == want, 'change set drift'
    same_set(changed)
    expect_fire('change-set drift', lambda: same_set(changed + ['E02.new.tex']))
    if os.path.isdir(SRC4):
        shutil.rmtree(SRC4)
    os.makedirs(SRC4)
    for nm, b in out.items():
        open(os.path.join(SRC4, nm), 'wb').write(b)
    print('payload_src_r4 written: %d files; changed vs r3: %r' % (len(out), changed))
    return out


def crlf(b):
    assert b'\r' not in b, 'source must be LF'
    assert not b.startswith(b'\xef\xbb\xbf'), 'BOM in source'
    return b.replace(b'\n', b'\r\n')


def once(hay, needle, what):
    c = hay.count(needle)
    assert c == 1, '%s occurs %d times' % (what, c)


def main():
    out = build_src4()
    # r3 POST: modified r3 NEW once, new-edit OLD once / NEW absent
    r3post = {}
    for f, (h, n) in R3_POST.items():
        b = rd(os.path.join(HERE, os.path.basename(f)[:-4] + '-spliced-r3.tex'))
        assert sha1(b) == h and len(b) == n, 'r3 POST drift ' + f
        r3post[f] = b
    fmap = {e: f for e, f, _ in EDITS}
    for nm, _, _, _ in MODS:
        e = nm.split('.')[0]
        once(r3post[fmap[e]], crlf(rd(os.path.join(SRC3, nm))), e + ' r3 NEW in r3 POST')
    for e, (o, nw) in NEWEDITS.items():
        once(r3post[fmap[e]], crlf(o), e + ' OLD in r3 POST')
        assert r3post[fmap[e]].count(crlf(nw)) == 0, e + ' NEW already in r3 POST'
    expect_fire('OLD-once (duplicated anchor)', lambda: once(r3post[AH] + crlf(NEWEDITS['E18'][0]),
                                                             crlf(NEWEDITS['E18'][0]), 'ctl'))
    expect_fire('OLD-once (absent anchor)', lambda: once(r3post[AH], crlf(NEWEDITS['E21'][0]) + b'x', 'ctl'))

    labels = pk.chapter_labels()
    pre = {f: pk.read(f, sha1=h, length=n) for f, (h, n) in PINS.items()}
    cur = dict(pre)
    for eid, f, role in EDITS:
        new_src = out[eid + '.new.tex']
        old, new = crlf(out[eid + '.old.tex']), crlf(new_src)
        print('--- %s (%s) %s' % (eid, f.split('/')[-1], role))
        assert pre[f].count(old) == 1, '%s OLD occurs %d times in PRE' % (eid, pre[f].count(old))
        assert cur[f].count(old) == 1, '%s OLD occurs %d times before splice' % (eid, cur[f].count(old))
        assert pre[f].count(new) == 0 or new.startswith(old), '%s NEW already in PRE' % eid
        lab_old = re.findall(rb'\\label\{([^}]*)\}', old)
        lab_new = re.findall(rb'\\label\{([^}]*)\}', new)
        assert lab_old == lab_new, '%s label set changed: %r -> %r' % (eid, lab_old, lab_new)
        cfg = pk.GuardConfig(start=None, labels=labels, max_inline=60, allow_new_labels=bool(lab_new),
                             extra_forbidden=[('html-entity', HTML)])
        if lab_new:
            print('existing label(s) carried unchanged: %r (new-label guard off for this edit only)' % lab_new)
        assert pk.guards(new, cfg) == [], '%s guards: %r' % (eid, pk.guards(new, cfg))
        probe = new if b'\r\n' in new else new + b'\r\nz'
        pk.check_payload(probe, cfg, verbose=False)
        assert 'html-entity' in pk.guards(new[:8] + b' &amp; ' + new[8:], cfg), 'html-entity control DEAD'
        surv = pk.escape_survival(new_src, new)
        assert surv == {}, '%s backslash survival: %r' % (eid, surv)
        mcmd = re.search(rb'\\[A-Za-z]', new)
        if mcmd:
            k = mcmd.start()
            bad = new[:k] + new[k + 1:]
            assert pk.escape_survival(new_src, bad) != {}, 'backslash-survival control DEAD'
        print('guards CLEAN; %d kit controls + html-entity%s controls FIRED'
              % (len(pk.positive_controls(new, cfg)), ' + backslash-survival' if mcmd else ''))
        before = len(cur[f])
        cur[f] = pk.replace_once(cur[f], old, new)
        print('OLD %d B -> NEW %d B (delta %+d)' % (len(old), len(new), len(cur[f]) - before))
    for nm, o, nw, _ in MODS:
        f = fmap[nm.split('.')[0]]
        once(cur[f], crlf(nw), nm + ' r4 substring in r4 POST')
    for e, (o, nw) in NEWEDITS.items():
        assert cur[fmap[e]].count(crlf(o)) == 0, e + ' OLD survives in r4 POST'
        once(cur[fmap[e]], crlf(nw), e + ' NEW in r4 POST')
    print('=== files')
    for f in PINS:
        post = cur[f]
        assert not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post), 'EOL damage ' + f
        assert not post.startswith(b'\xef\xbb\xbf')
        post.decode('utf-8')
        stem = os.path.basename(f)[:-4]
        open(os.path.join(HERE, stem + '-spliced-r4.tex'), 'wb').write(post)
        print('%s PRE %s %d B -> POST %s %d B' % (f, pk.sha1(pre[f]), len(pre[f]), pk.sha1(post), len(post)))
    print('MAKE PAYLOAD R4 PASS')


if __name__ == '__main__':
    main()
