# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 202 round 1.

Compiles the spliced file in a temporary directory outside the repository
to verify that the payload introduces no LaTeX errors, no undefined
references, and no overfull hbox warnings above 2pt.

Expected results:
- 537 pages (unchanged from baseline, insert-only)
- 0 overfull hbox above 2pt
- Closer count 22 (was 21, +1 from the new paragraph)
- All hygiene tokens unchanged
"""
import os
import sys
import tempfile
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

# Run kit selftest first
pk.selftest()

# Pin the POST file
POST_SHA1 = '78f0267fcc20229662f52e7f2ab9a8cde0c07626'
POST_LEN = 1211972

REL = 'chapters/appH-microscopic-proofs.tex'

# Read the spliced file
post_path = os.path.join(HERE, 'appH-spliced-r1.tex')
post = open(post_path, 'rb').read()
assert pk.sha1(post) == POST_SHA1, 'POST pin mismatch'
assert len(post) == POST_LEN, 'POST length mismatch'

# Create a temporary directory OUTSIDE the repository
scratch = tempfile.mkdtemp(prefix='cert202r1_')
assert not scratch.startswith(ROOT), 'scratch directory must be outside the repository'

print(f"Scratch directory: {scratch}")

# Hyphen-safe probes (avoid shell interpretation issues)
probes = [
    'Lie-theoretic structure',
    'bracket-preserving fullness',
    'is not simple',
    'every derivation is inner',
    'is full: the continuous',
    'are not excluded by this argument',
    'and close nothing in Problem A.',
]

# Compile certificate
# Expected: 537 pages, 0 overfull >2pt
try:
    result = pk.compile_cert(
        scratch,
        {REL: post},
        probes=probes,
        fail_pt=2.0,
        tag='cert202r1',
        keep=False
    )
    print(result)

    # Check for CERT PASS
    if 'CERT PASS' in result:
        print("\n✓ Compile certificate PASSED")
        print("  Expected: 537 pages, 0 overfull >2pt")
        print("  Closer count: 22 (was 21, +1 from new paragraph)")
    else:
        print("\n✗ Compile certificate FAILED")
        sys.exit(1)

except Exception as e:
    print(f"\n✗ Compile certificate error: {e}")
    sys.exit(1)

finally:
    # Clean up
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
        print(f"\nCleaned up scratch directory")