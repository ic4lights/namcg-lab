#!/usr/bin/env python3
"""Item 251 generator: refine the Problem-B allowed-class statement to its exact codimension.

Minimal inline change to chapters/appH-microscopic-proofs.tex via payload_kit.replace_once:
  old: "the allowed class is then a proper subspace on which the linear functional"
  new: "the allowed class is then a codimension-one subspace of dimension \\(N(N+1)/2-2\\)
        on which the linear functional"

This records the sub-lemma: for non-scalar H_D^(0) the stationarity kernel
{delta rho : Tr(delta rho H_D^(0)) = 0} in the traceless symmetric sector has codimension
one, i.e. dimension N(N+1)/2 - 2 (the sector itself has N(N+1)/2 - 1). PRE pin re-verified
live. The new inline-math delimiters \\( \\) are checked for backslash survival with a fired
positive control (item-144 escape-eating lesson); escape_survival() only tracks \\command,
so the delimiter check is done directly here.
"""
import hashlib
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

PRE_SHA1 = 'ed05c448cbe81952e2105e6a27f358747f6a4420'
PRE_LEN = 1403707
OUT = 'proposals/251-b-stationarity-allowed-class/appH-spliced.tex'

OLD = b'the allowed class is then a proper subspace on which the linear functional'
NEW = (b'the allowed class is then a codimension-one subspace of dimension '
       b'\\(N(N+1)/2-2\\) on which the linear functional')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

# --- anchor uniqueness (replace_once also asserts this) ---
assert pre.count(OLD) == 1, 'old text occurs %d times' % pre.count(OLD)

# --- backslash-survival of the new inline-math delimiters \( and \) ---
assert NEW.count(b'\\(') == 1 and NEW.count(b'\\)') == 1, 'inline-math delimiters missing in NEW'
# positive control: the item-144 corruption (delimiters stripped of backslashes) MUST be caught
corrupt = NEW.replace(b'\\(', b'(').replace(b'\\)', b')')
assert corrupt.count(b'\\(') == 0 and corrupt.count(b'\\)') == 0, 'control not corrupted'
assert (corrupt.count(b'\\(') != 1) == True, 'positive control did not fire'
print('CTRL backslash-survival FIRED (delimiter-stripped copy flagged); clean NEW has 1 \\( and 1 \\)')

post = pk.replace_once(pre, OLD, NEW)
print('INS   old %d B -> new %d B  (delta %+d B)' % (len(OLD), len(NEW), len(NEW) - len(OLD)))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
assert len(post) == len(pre) - len(OLD) + len(NEW)

# independent POST recomputation by slicing
i = pre.index(OLD)
slice_post = pre[:i] + NEW + pre[i + len(OLD):]
assert slice_post == post, 'replace/slice disagreement'
print('POST recomputed by slicing: MATCH')

# hygiene on the changed region
assert all(c < 128 for c in NEW), 'non-ascii in NEW'
assert NEW.count(b'\\(') == NEW.count(b'\\)'), 'inline-math imbalance in NEW'
assert re.search(rb'(?<!\r)\n', NEW) is None, 'bare LF in NEW'
assert re.search(rb'\r(?!\n)', NEW) is None, 'bare CR in NEW'

open(OUT, 'wb').write(post)
print('wrote %s (%d B)' % (OUT, len(post)))
print('GEN OK')