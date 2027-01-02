#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generator for proposal 357 round 1.

Pins the PRE bytes of chapters/appH-microscopic-proofs.tex by sha1 and length,
extracts the fenced latex payload from proposal-r1.md (single source of truth),
normalizes it to a CRLF payload, runs the shared payload_kit guards with every
positive control, splices the payload before the unique anchor with the
canonical splice_before, recomputes POST by slicing, writes the splice report and
the spliced file into this proposal folder, and (with --cert) runs the out-of-repo
compile certificate with a PDF-text probe.

Nothing is written outside this proposal folder except the certificate scratch
directory, which lives in the system temp directory and is removed by the kit.

Usage (from the repository root):
    python -I -B proposals/357-problem-a-slice-algebra-identification/gen_357_r1.py
    python -I -B proposals/357-problem-a-slice-algebra-identification/gen_357_r1.py --cert
"""
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

APP = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '2facdcda4aeea6198a92bbae25f39228d3232d27'
PRE_LEN = 1886101
ANCHOR = ("\\paragraph{The state clause in the affine dressing subclass: "
          "resolvent convergence (derivation within the class; bounded beyond it).}")
PROPOSAL = os.path.join(HERE, 'proposal-r1.md')
REPORT = os.path.join(HERE, 'splice_report_357_r1.txt')
SPLICED = os.path.join(HERE, 'appH-spliced-357-r1.tex')
PROBE = 'Identification of the assembled slice generators'


def extract_payload():
    text = open(PROPOSAL, 'rb').read().decode('utf-8')
    m = re.search(r'```latex\n(.*?)```', text, re.S)
    if not m:
        raise AssertionError('no fenced latex payload block in proposal-r1.md')
    return m.group(1).encode('utf-8')


def main():
    do_cert = '--cert' in sys.argv[1:]

    # 1. pin PRE
    pre = pk.read(APP, sha1=PRE_SHA1, length=PRE_LEN)
    print('PRE   %s %d B (pin verified)' % (pk.sha1(pre), len(pre)))

    # 2. extract + normalize payload
    payload = pk.to_crlf_payload(extract_payload())
    print('PAYLOAD tail: %r' % payload[-90:])

    # 3. guards + every positive control
    cfg = pk.GuardConfig(
        closer=b'PROGRAMME CONDITIONAL.\r\n\r\n',
        closer_token=b'leaves Problem~A OPEN',
    )
    pk.check_payload(payload, cfg)

    # 4. canonical splice
    anchor_b = ANCHOR.encode('utf-8')
    post = pk.splice_before(pre, anchor_b, payload)
    assert len(post) == len(pre) + len(payload)
    assert post.count(anchor_b) == 1
    assert post.count(payload) == 1

    # 5. report + spliced artifact
    lines = pk.splice_report(pre, payload, post, ANCHOR.encode("utf-8"))
    with open(REPORT, 'wb') as f:
        f.write(('\n'.join(lines) + '\n').encode('utf-8'))
    with open(SPLICED, 'wb') as f:
        f.write(post)
    print('wrote %s and %s' % (os.path.relpath(REPORT, ROOT),
                                os.path.relpath(SPLICED, ROOT)))

    # 6. out-of-repo compile certificate
    if do_cert:
        scratch = os.path.join(tempfile.gettempdir(), 'namcg357cert-r1')
        ok, _ = pk.compile_cert(scratch, {APP: post}, probes=[PROBE], tag='cert357')
        print('CERT %s' % ('PASS' if ok else 'FAIL'))
        return 0 if ok else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())