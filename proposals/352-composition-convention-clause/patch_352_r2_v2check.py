"""patch_352_r2_v2check.py -- correct the V2 (MINOR-4) check in verify_352_r2.py.

Round 2 found that the review's "130 on a word-boundary regex" and this pack's
"215" are BOTH correct and measure DIFFERENT predicates:

    Python's word-boundary operator treats the underscore as a WORD character,
    so the regex nabla-with-boundary does NOT match the 85 occurrences of
    nabla-underscore (as in nabla_mu); a negative lookahead on letters does
    match them.

    measured: substring 215, boundary 130, nabla-underscore 85, 215 - 85 = 130.

The old V2 printed the lookahead count under the label "word-boundary" and
compared it to neither 102 nor 130, so a reader could not tell which predicate
the review meant.  The new V2 prints all four counts, states the identity, and
asserts it.

Idempotent.  RUN:
  python -I scripts/run_capped.py --timeout 120 -- python -I proposals/352-composition-convention-clause/patch_352_r2_v2check.py
"""
import hashlib
import os
import sys

HERE = os.path.join("proposals", "352-composition-convention-clause")
P = os.path.join(HERE, "verify_352_r2.py")
FAILS = []

BS = chr(92)          # one backslash
Q = chr(39)           # one single quote


def say(cond, name, detail=""):
    if not cond:
        FAILS.append(name)
    print(("  OK    " if cond else "  FAIL  ") + name + (("  | " + detail) if detail else ""))


b = open(P, "rb").read()
print("pre-edit sha1 %s  %d B" % (hashlib.sha1(b).hexdigest(), len(b)))

OLD = (
    'nv_word = sum(len(re.findall(r"' + BS * 2 + 'nabla(?![A-Za-z])", t)) for t in texts.values())\n'
    'nv_k = sum(len(re.findall(r"' + BS * 2 + 'nabla_k(?![A-Za-z])", t)) for t in texts.values())\n'
    'nv_y = sum(len(re.findall(r"' + BS * 2 + 'nabla_y(?![A-Za-z])", t)) for t in texts.values())\n'
    'print("  ' + BS * 2 + 'nabla substring: %d total (%d in appH); word-boundary %d; "\n'
    '      "' + BS * 2 + 'nabla_k %d; ' + BS * 2 + 'nabla_y %d" % (nv_sub, nv_appH, nv_word, nv_k, nv_y))\n'
    'ok("V2 MINOR-4: round 1 recorded 102 hits for the nabla macro.  Measured: %d "\n'
    '   "substring occurrences (%d in appH) and %d on a word-boundary regex.  The 102 "\n'
    '   "was wrong and is corrected in proposal-r2.md" % (nv_sub, nv_appH, nv_word),\n'
    '   nv_sub != 102)\n'
)

NEW = (
    '# TWO "word-boundary" predicates give two different numbers, and the difference is\n'
    "# itself the content of review-r1.md MINOR-4.  Python's word-boundary operator\n"
    "# treats the underscore as a WORD character, so nabla-boundary does NOT match the\n"
    '# 85 occurrences of nabla-underscore (as in nabla-mu); a negative lookahead on\n'
    "# letters does match them.\n"
    'nv_b = sum(len(re.findall(r"' + BS * 2 + 'nabla' + BS * 2 + 'b", t)) for t in texts.values())\n'
    'nv_la = sum(len(re.findall(r"' + BS * 2 + 'nabla(?![A-Za-z])", t)) for t in texts.values())\n'
    'nv_us = sum(len(re.findall(r"' + BS * 2 + 'nabla_", t)) for t in texts.values())\n'
    'nv_k = sum(len(re.findall(r"' + BS * 2 + 'nabla_k(?![A-Za-z])", t)) for t in texts.values())\n'
    'nv_y = sum(len(re.findall(r"' + BS * 2 + 'nabla_y(?![A-Za-z])", t)) for t in texts.values())\n'
    'print("  ' + BS * 2 + 'nabla substring %d (%d in appH); boundary %d; nabla_ %d; "\n'
    '      "lookahead %d; ' + BS * 2 + 'nabla_k %d; ' + BS * 2 + 'nabla_y %d"\n'
    '      % (nv_sub, nv_appH, nv_b, nv_us, nv_la, nv_k, nv_y))\n'
    'ok("V2 MINOR-4: round 1 recorded 102 hits for the nabla macro and that number is "\n'
    '   "wrong.  Measured %d substring occurrences (%d in appH).  The review ' + Q + 's 130 '
    'and "\n'
    '   "the 215 are BOTH right and measure different predicates: the word-boundary "\n'
    '   "operator treats the underscore as a word character, so it misses the %d "\n'
    '   "nabla-underscore occurrences, while a letter lookahead counts them.  %d - %d = "\n'
    '   "%d.  The substantive claim is unaffected: nabla_k has 0 prior hits under "\n'
    '   "either predicate"\n'
    '   % (nv_sub, nv_appH, nv_us, nv_sub, nv_b, nv_sub - nv_b),\n'
    '   nv_sub != 102 and nv_b == 130 and nv_la == nv_sub and nv_us == nv_sub - nv_b)\n'
)

if NEW.encode("utf-8") in b:
    say(True, "V2 already corrected (idempotent)", "no write")
else:
    ob = OLD.encode("utf-8")
    say(b.count(ob) == 1, "the old V2 block occurs exactly once", "count=%d" % b.count(ob))
    if b.count(ob) == 1:
        b2 = b.replace(ob, NEW.encode("utf-8"), 1)
        say(b2 != b, "the V2 block changed")
        open(P, "wb").write(b2)
        post = open(P, "rb").read()
        print("post-edit sha1 %s  %d B" % (hashlib.sha1(post).hexdigest(), len(post)))
        say(b"nv_b" in post and b"nv_us" in post, "both predicates are computed")
        say(post.count(b"nv_word") == 0, "the ambiguous nv_word label is gone")

print("")
print("FAILURES: %d" % len(FAILS))
for f in FAILS:
    print("   " + f)
print("VERDICT   : " + ("ALL OK" if not FAILS else "FAILURES PRESENT"))
sys.exit(1 if FAILS else 0)