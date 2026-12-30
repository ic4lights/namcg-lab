# -*- coding: utf-8 -*-
"""Package 321 ROUND 5: pin and byte-identity check (record-only round).

Round 5 is a record-only round (review-r4.md: ACCEPT WITH REQUIRED REVISIONS,
MILESTONE none, FLAGS RESEARCHER-DECISION, PROGRESS improving, OPEN 0/0).  No
payload byte, no script byte and no manuscript byte changes.  The round-5
verification scope is the two record notes (m-A, m-B) plus byte identity of
every prior artifact; the compile certificate does not need re-running because
PRE, ANCHOR, INS and POST are all pinned and byte-verified here.

This script:
  (1) hashes every file in this proposal folder and asserts each one against
      the pin recorded in proposal-r4.md's supersession table (42 files,
      including proposal-r4.md itself, whose full hash is pinned by
      review-r4.md at 36093e8646abd2bb... / 69,567 B) plus the manuscript PRE
      pin; files with no prior pin (review-r4.md, this script) are reported,
      not asserted;
  (2) recomputes the canonical CRLF INS from payload_src_r3.tex through the
      kit's own to_crlf_payload and the POST through splice_before, and
      asserts both against the certified pins and against the bytes on disk;
  (3) checks the splice invariants: anchor unique at byte 469775 and preceded
      by a CRLF blank line; PRE + INS = POST bytes; CRLF 10795 + 41 = 10836;
      bare LF 0 / bare CR 0 / no BOM in PRE; payload source ASCII; backslash
      delta POST - PRE = 468 (item-144 escape guard); the payload occurs
      verbatim exactly once in POST and the anchor moves to 469775 + 6893.

Writes nothing outside this folder (the capture out-pins-r5.txt, made by
shell redirection of stdout).  Run from the repository root:

    python -I -B proposals/321-a-c2-spectral-bound/pin_check_321r5.py

Exit 0 with the final line "ALL PIN CHECKS PASS" on success; AssertionError
on any mismatch.  (-B so no .pyc is written next to scripts/payload_kit.py.)
"""
import hashlib
import os
import sys

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

# ---------------------------------------------------------------- pins
# Recorded in proposal-r4.md's supersession tables (re-verified by the
# gatekeeper at r4 against live bytes) and, for proposal-r4.md itself, by
# review-r4.md.  Live re-hash must equal the recorded value for all of these.
PINS = {
    # round-4 files
    'check_321r4_m1.py': (18967, '4ffaeec0f296a52b74b823dd08e4d3cbd44e0325258abd5415a1b0bad18c8993'),
    'out-check-r4.txt': (16996, '02036f946389b089cdd3b2374f9bdd8903ae7f4be9a73a7cbcc4122d37e524c1'),
    'proposal-r4.md': (69567, '36093e8646abd2bb1e367a9f96dcdce1555d25aa930576959ace593ff00a7f81'),
    # round-3 files
    'proposal-r3.md': (57121, '1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c'),
    'payload_src_r3.tex': (6850, '8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22'),
    'appH-spliced-r3.tex': (1811292, '21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083'),
    'review-r3.md': (38959, '983f42b12dc14fa6761d0a1a50083ab86b861ff22f32c49a9128fcc884269ab6'),
    'make_payload_src_r3.py': (7467, 'e2444b00199b8a53b547af18e877cc6e334860178a8cf2da16652d2c7f36efa7'),
    'make_payload_r3.py': (10303, '323483c1c827f2048e7a1ddb8c3a621649be126cb5cd8b354aaaccebe2ca1020'),
    'mc_321r3.py': (20333, '37c37728aa6488e7f662d28fde034a0ca27a49df3ef9d4200c3223b9f270c667'),
    'ma_321r3.py': (5312, 'c60ece140144ae002311d48a29af8969f8544f6d8167ffa64af9fb2a78d3a1b2'),
    'bound_321r3.py': (33084, '4da2addd283097fee12137dea04689adc3304f3f8d495ed256f8d413acce95a8'),
    'verify_321r3.py': (28186, '22d42ce8f3efebbb7812abb6cf2ff26e59d74144c59fc85f8ad03d0fddcd2f7f'),
    'out-mc-r3.txt': (8787, '78a772c34a2f5aec47cfa488d4a8f4692877e102ab03ae1fb98ed8c99f46fecd'),
    'out-ma-r3.txt': (2707, 'e955ce01827707e21f329ebb99bd90669b23cc90ad2d2c9f2e01d540cf5ca372'),
    'out-bound-r3.txt': (26057, '7d9a35face3aff002e901bb8b5af2471e7e7d61c61f64841dd9873fd578d1e6d'),
    'out-verify-r3.txt': (11039, 'd32bdf7ece73c503a3b54414cdd52cbaf53a728cbd34bfa448a6471aa43f1276'),
    'out-verify-r3-offdefault.txt': (10933, '0dff399e8d3bbdf09c53e1eea7f6df304cf20921d9d3e66bdda8cf67459ace17'),
    'out-explore-r3.txt': (9116, '3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b'),
    'out-investigate-r3.txt': (3896, '726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc'),
    'out-payload-r3.txt': (3841, '3d21aea6bc033d18e9d711e0ef162d949d5c09c21969b1f8eff76a68394812c6'),
    # round-2 files (live values; the stale r2-recorded hash of verify_321r2.py,
    # a735f6ad... / 21,950 B, is superseded - M-D closed at r3 - and carried in
    # proposal-r5.md's supersession table, not asserted here)
    'verify_321r2.py': (22027, 'ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e'),
    'bound_321r2.py': (29826, 'ede6bf3c73d4fd41709afe13cffe95752d72fdd75bbbacb697a3a15eca9d1672'),
    'payload_src_r2.tex': (6076, '50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5'),
    'make_payload_r2.py': (3041, '73cc7f33d09940802cc06afefe35fa3e42af80ef4695e49bc25909338ab1b0b4'),
    'explore_321r2.py': (14976, '3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c'),
    'investigate_321r2.py': (8940, 'ff636171c9f5a343301d34bbfc5da2d52996996910eef534c5bd418dc6c6bd33'),
    'appH-spliced-r2.tex': (1810518, 'c7ccd143142fb61518a92744aeb4463e247f6a9e0e4fbac182a43673289d3367'),
    'proposal-r2.md': (59293, '091de3e9535128a7db28c2a6eb045cd81cfb55dcdbe137f2bd28d90d3ba3b24a'),
    'review-r2.md': (39152, '944821cd3e6aebdc2fd24926965525095cbe4544a75056628acd61c6f2941f8b'),
    'out-bound-r2.txt': (23380, '822d3f66bbd6586e2cca9a0845bc91e9455c3b649c7277dd4e25ea9e838d3cec'),
    'out-verify-r2.txt': (9225, '4f526274e224af7695ca95a5dcec581e2a936387f3ac7d9fe20bc8e1d7856c27'),
    'out-verify-r2-offdefault.txt': (9117, '2e20df1d442ab4c1935a47116156e879e8436081d5174ed777d1dcc9a5e2379b'),
    'out-explore-r2.txt': (9116, '3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b'),
    'out-investigate-r2.txt': (3896, '726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc'),
    # round-1 files
    'proposal-r1.md': (31061, 'e2efcd533fbc87a3d01c8de55b65d9b412e54ac6e3bb25eb493cc96f2e26392b'),
    'review-r1.md': (36100, '94f3de3b5236d5be4606725454c09b5a2433acb1ba81bb4fbc4e67ad1f9c4b76'),
    'review-r1-provisional.md': (30464, 'a734b20662bc930529efc21f5b20002e7b64827a01b657ed0442524f43b1a1de'),
    'sme-consult-r1.md': (26728, 'ccdc19bf6bb2115714abd53ca9f150554dccbe84bb74228330adbdc91e275e58'),
    'explore_321.py': (7190, 'cca2f1c072a0fc2c28abbc7f652778e7b00fd2473ca0f356ae58abb07228b264'),
    'investigate_321.py': (5617, '592f4acdb40003050cc649cb0c8e3d99ea1c664d6b3f45062938b0e5f5bbd6bb'),
    'verify_321.py': (12050, '52dc0d98d1e24f97cea290fcc61f69e60b0edcd810db8bcbb1e49e19b6a6e89b'),
}

PRE_REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA = 'ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4'
PRE_LEN = 1804399
ANCHOR = (r'\paragraph{Overall sign of the tree-level transfer of the quartic term '
          r'on a constant background (not closure).}').encode('ascii')

# the capture file, excluded from the folder listing; made by shell redirection
OUT = os.path.join(HERE, 'out-pins-r5.txt')
_lines = []


def W(s=''):
    _lines.append(s)
    print(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    W('Package 321 round 5: pin and byte-identity check (record-only round)')
    W('=' * 74)

    # ---- (1) folder listing against the r4-recorded pins ------------------
    W('')
    W('(1) folder files vs pins recorded in proposal-r4.md / review-r4.md')
    names = sorted(f for f in os.listdir(HERE)
                   if os.path.isfile(os.path.join(HERE, f)) and f != os.path.basename(OUT))
    self_name = os.path.basename(__file__)
    n_match = n_none = 0
    for f in names:
        data = open(os.path.join(HERE, f), 'rb').read()
        h, ln = sha(data), len(data)
        if f in PINS:
            exp_ln, exp_h = PINS[f]
            assert (ln, h) == (exp_ln, exp_h), (
                'PIN MISMATCH for %s: %d B %s (recorded %d B %s)' % (f, ln, h, exp_ln, exp_h))
            W('    MATCH       %-34s %9d B  %s' % (f, ln, h))
            n_match += 1
        else:
            W('    PIN-NONE    %-34s %9d B  %s%s'
              % (f, ln, h, '   (this script; hash recorded in proposal-r5.md)'
                 if f == self_name else '   (not in the r4 pin table; hash recorded in proposal-r5.md)'))
            n_none += 1
    W('    => %d files listed: %d pins asserted, all MATCH; %d reported without prior pins.'
      % (len(names), n_match, n_none))
    assert n_match == len(PINS), 'expected %d pinned files, matched %d' % (len(PINS), n_match)
    # every pinned file must actually be present
    present = set(names)
    for f in PINS:
        assert f in present, 'pinned file missing from folder: %s' % f

    # ---- (2) PRE and the payload pins --------------------------------------
    W('')
    W('(2) manuscript PRE and the four certified payload pins')
    pre = open(os.path.join(ROOT, PRE_REL), 'rb').read()
    assert sha(pre) == PRE_SHA and len(pre) == PRE_LEN, 'PRE pin mismatch'
    crlf, fl, fc = pre.count(b'\r\n'), pre.count(b'\n') - pre.count(b'\r\n'), pre.count(b'\r') - pre.count(b'\r\n')
    assert (crlf, fl, fc, pre[:3] == b'\xef\xbb\xbf') == (10795, 0, 0, False), (crlf, fl, fc)
    W('    PRE   %d B  %s' % (len(pre), PRE_SHA))
    W('          sha1 %s  CRLF %d  bareLF %d  bareCR %d  BOM False' % (pk.sha1(pre), crlf, fl, fc))
    assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert i == 469775 and pre[i - 4:i] == b'\r\n\r\n', (i, pre[i - 4:i])
    W('          anchor occurs once at byte %d (line %d), preceded by a CRLF blank line'
      % (i, pre[:i].count(b'\r\n') + 1))

    src = open(os.path.join(HERE, 'payload_src_r3.tex'), 'rb').read()
    assert sha(src) == PINS['payload_src_r3.tex'][1] and len(src) == 6850
    assert all(b < 128 for b in src), 'payload source must be ASCII'
    W('    SRC   %d B  %s' % (len(src), sha(src)))
    W('          LF %d  content fragments %d  ASCII True  (no trailing LF)'
      % (src.count(b'\n'), len([x for x in src.split(b'\n') if x.strip(b'\r')])))

    ins = pk.to_crlf_payload(src)
    assert sha(ins) == 'ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd'
    assert len(ins) == 6893 and pk.sha1(ins) == '4282fc053025101d23db92e15f7aa8102fb353cb'
    assert ins.count(pk.CRLF) == 41 and ins.endswith(b'\r\n\r\n')
    W('    INS   %d B  %s  (recomputed via kit to_crlf_payload)' % (len(ins), sha(ins)))
    W('          sha1 %s  CRLF %d' % (pk.sha1(ins), ins.count(pk.CRLF)))

    post = pk.splice_before(pre, ANCHOR, ins)
    assert sha(post) == '21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083'
    assert len(post) == 1811292 == len(pre) + len(ins)
    assert pk.sha1(post) == 'f4f130e1afbcb35ac0be1d6b03c934ebee9630f4'
    disk = open(os.path.join(HERE, 'appH-spliced-r3.tex'), 'rb').read()
    assert post == disk, 'recomputed POST differs from appH-spliced-r3.tex on disk'
    W('    POST  %d B  %s  (recomputed via kit splice_before)' % (len(post), sha(post)))
    W('          sha1 %s  byte-identical to appH-spliced-r3.tex on disk: True' % pk.sha1(post))
    W('          PRE + INS = POST bytes: %d + %d = %d  True' % (len(pre), len(ins), len(post)))

    # ---- (3) splice invariants ---------------------------------------------
    W('')
    W('(3) splice invariants')
    assert post.count(b'\r\n') == 10795 + 41 == 10836, post.count(b'\r\n')
    assert post.count(b'\n') - post.count(b'\r\n') == 0
    assert post.count(b'\r') - post.count(b'\r\n') == 0
    W('    CRLF %d + %d = %d == POST CRLF;  bare LF 0;  bare CR 0'
      % (crlf, ins.count(pk.CRLF), post.count(b'\r\n')))
    d = post.count(b'\\') - pre.count(b'\\')
    assert d == 468, 'backslash delta %d != 468 (item-144 escape guard)' % d
    W('    backslash delta POST - PRE = %d - %d = %d  (item-144 escape guard)'
      % (post.count(b'\\'), pre.count(b'\\'), d))
    assert post.count(ins) == 1 and post.index(ins) == i
    j = post.index(ANCHOR)
    assert j == i + len(ins)
    W('    payload occurs verbatim exactly once in POST at byte %d (lines %d-%d);'
      % (i, pre[:i].count(b'\r\n') + 1, pre[:i].count(b'\r\n') + ins.count(pk.CRLF)))
    W('    anchor moves to byte %d (line %d)' % (j, post[:j].count(b'\r\n') + 1))
    # payload-level invariants (gatekeeper r4 check F), asserted on INS, not on
    # the whole POST: the manuscript around the splice legitimately carries its
    # own labels, cites and status lines.
    assert ins.count(b'PROGRAMME CONDITIONAL') == 1
    assert ins.count(b'\\label') == 0 and ins.count(b'\\cite') == 0
    W('    payload: PROGRAMME CONDITIONAL %d (the single scoped closer);  \\label %d;  \\cite %d'
      % (ins.count(b'PROGRAMME CONDITIONAL'), ins.count(b'\\label'), ins.count(b'\\cite')))
    # PRE/POST label census: the splice adds the payload's one closer and no
    # status/priority/completion/CRITICAL-PATH marker (gatekeeper r3/r4 census).
    for tok in (b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH'):
        d = post.count(tok) - pre.count(tok)
        assert d == 0, 'census delta %d for %r' % (d, tok)
        W('    census  %-16s PRE %3d  POST %3d  delta %d' % (tok.decode(), pre.count(tok), post.count(tok), d))
    d = post.count(b'PROGRAMME CONDITIONAL') - pre.count(b'PROGRAMME CONDITIONAL')
    assert d == 1, 'PROGRAMME CONDITIONAL census delta %d' % d
    W('    census  %-16s PRE %3d  POST %3d  delta %d  (the payload closer)'
      % ('PROGRAMME COND.', pre.count(b'PROGRAMME CONDITIONAL'), post.count(b'PROGRAMME CONDITIONAL'), d))

    # ---- summary ------------------------------------------------------------
    W('')
    W('    this script:  %s' % self_name)
    W('    this capture: out-pins-r5.txt (hash recorded in proposal-r5.md after the run)')
    W('')
    W('ALL PIN CHECKS PASS  (%d folder files listed: %d pins asserted + PRE; 0 mismatches;'
      % (len(names), n_match))
    W('                     INS and POST recomputed through the kit and byte-identical to the')
    W('                     certified pins and to the bytes on disk; certificate inputs pinned,')
    W('                     so no re-certification is needed for the round-5 record notes)')


if __name__ == '__main__':
    # stdout only; the capture out-pins-r5.txt is made by shell redirection, the
    # same convention as check_321r4_m1.py -> out-check-r4.txt.
    main()