"""Patch proposal-r1.md: clarify the anchor-count statement and record that
chapters/appH-microscopic-proofs.tex was already modified in the working tree at
session start (pre-existing item-183 work) and is byte-identical to the pin.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, 'proposal-r1.md')
s = io.open(p, encoding='utf-8').read()

OLD = """The single-line sentence `An error-controlled identification of the algebraic inclusion generated`
occurs **once** as a sentence but the string `\\paragraph{Missing step.}` occurs **9** times in the
file, so the one-line anchor is unsafe; the two-line form above is the unique anchor and is the one
used. Confirmed by search: two-line count = 1.
"""

NEW = """Counts verified by search on the pinned file: the heading `\\paragraph{Missing step.}` occurs
**9** times (nine "Missing step" paragraphs in the file), so the heading alone is not an anchor;
the sentence `An error-controlled identification of the algebraic inclusion generated` occurs
**1** time; the two-line form above occurs **1** time. The two-line form is used because it is the
most specific of the two unique candidates.

**Working-tree note.** `chapters/appH-microscopic-proofs.tex` was already modified relative to
`HEAD` when this session started (pre-existing, uncommitted item-183 work: 85 insertions,
7 deletions). It is **byte-identical to the pin** `1dbd2a67bee8e43e82f7d1898491659d78e2a50b`,
1138995 B, both before and after this package; the generator's `pk.read(..., sha1=..., length=...)`
asserts it. This package wrote nothing to `chapters/`.
"""

assert s.count(OLD) == 1, 'anchor paragraph not found exactly once'
s = s.replace(OLD, NEW)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched proposal-r1.md')