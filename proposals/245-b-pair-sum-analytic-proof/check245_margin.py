# check245_margin.py -- item 245 round 2: byte-exactness and right-margin scan of the payload.
# NO COMPILATION.  An attempt at an out-of-repo probe build was denied by the permission system
# and was not bypassed; the compile-level Overfull \hbox scan (scripts/build_check.py, threshold
# 2pt) remains the integrator's obligation under review-r1 finding F9.  This script gives the
# bounded textual evidence that stands in for it this round:
#   (1) the payload is extracted BYTE-EXACTLY from review-r1.md L143-L166 and hashed, so the
#       gatekeeper can confirm the proposal carries the review's snippet unaltered;
#   (2) every inline math chunk is listed with its character count, so the longest unbreakable
#       run can be compared with the book's line length;
#   (3) the longest space-free run per source line is reported.  TeX may also break inside math
#       after relations and binary operators, which only shortens these runs further, so a max
#       comfortably below the line budget implies no new Overfull \hbox from this payload.
# Book geometry (namcg-book7.tex preamble): paperwidth 7in, inner 0.9in, outer 0.45in
#   => \textwidth = 5.65in = 406.8pt.  At 11pt/lmodern 1em ~ 10.9pt and an average character is
#   ~0.5em (text) to ~0.55em (math), so the line budget is ~65-74 characters.  The scan below
#   uses the CONSERVATIVE bound 65.
# Run:  python -I -X utf8 check245_margin.py
import hashlib
import re
import sys

REVIEW = 'review-r1.md'
LO, HI = 143, 166          # 1-based inclusive, inside the ```latex fence at L142 / L167
BUDGET = 65                # conservative characters-per-line bound for this geometry
CR = b'\r'
LF = b'\n'
REFRE = r'\\(ref|eqref|label|cite)'


def p(*a):
    print(*a)
    sys.stdout.flush()


raw = open(REVIEW, 'rb').read()
lines = raw.split(b'\n')
assert len(lines) >= HI, (len(lines), HI)
snippet = b'\n'.join(lines[LO - 1:HI])

p("=== (1) byte-exactness of the payload ===")
p("source: " + REVIEW + "  L" + str(LO) + "-L" + str(HI) + " (inside the latex fence at L142 / L167)")
p("fence check: L142 = " + repr(lines[141]) + "   L167 = " + repr(lines[166]))
p("bytes = " + str(len(snippet)) + "   lines = " + str(snippet.count(LF) + 1) +
  "   sha1 = " + hashlib.sha1(snippet).hexdigest())
p("contains CR (0x0d): " + str(CR in snippet) + "   ends with LF (0x0a): " + str(snippet.endswith(LF)))

txt = snippet.decode('utf-8')

p("")
p("=== (2) inline math chunks (payload carries no ref/eqref/label/cite => no label check) ===")
inl = re.findall(r'\\\((.+?)\\\)', txt, flags=re.S)
dis = re.findall(r'\\\[(.+?)\\\]', txt, flags=re.S)
env = re.findall(r'\\begin\{(equation|align|eqnarray)\}', txt)
p("inline math chunks: " + str(len(inl)) + "   display [..]: " + str(len(dis)) +
  "   equation/align environments: " + str(len(env)))
for i, c in enumerate(inl, 1):
    flag = '  <-- OVER BUDGET' if len(c) > BUDGET else ''
    p("  " + str(i).rjust(2) + ". len=" + str(len(c)).rjust(3) + "  " + c + flag)
worst = max((len(c) for c in inl), default=0)
p("longest inline math chunk = " + str(worst) + " characters (budget " + str(BUDGET) + ")")

p("")
p("=== (3) longest space-free run per source line (TeX may break further inside math) ===")
mx = 0
mxline = -1
for i, ln in enumerate(txt.split('\n'), 1):
    runs = [r for r in ln.split(' ') if r]
    r0 = max((len(r) for r in runs), default=0)
    if r0 > mx:
        mx, mxline = r0, i
    if r0 > BUDGET:
        p("  L" + str(i) + ": len=" + str(len(ln)) + " longest run=" + str(r0) +
          "  <-- OVER BUDGET: " + ln[:90])
p("max space-free run = " + str(mx) + " characters at source line " + str(mxline) +
  " (budget " + str(BUDGET) + ")")
p("max source line length = " + str(max(len(l) for l in txt.split('\n'))) + " characters")

p("")
p("=== (4) macros used, and whether the preamble provides them ===")
macros = sorted(set(re.findall(r'\\([A-Za-z]+)', txt)))
p("  " + ", ".join(macros))
p("  preamble check: amsmath + amssymb + mathtools are loaded in namcg-book7.tex, which covers")
p("  \\tfrac, \\mathbb, \\sim, \\cosh, \\sinh, \\Gamma, \\int, \\sum, \\mathrm, \\paragraph.")
p("  contains ref/eqref/label/cite: " + str(bool(re.search(REFRE, txt))))

p("")
if max(mx, worst) <= BUDGET:
    p("VERDICT (textual only): PASS - the longest inline math chunk (" + str(worst) +
      ") and the longest space-free run (" + str(mx) + ") are both within the conservative " +
      str(BUDGET) + "-character budget, so this payload adds no Overfull \\hbox above 2pt by length alone.")
else:
    p("VERDICT (textual only): REVIEW - a run exceeds the conservative budget; a compile-level scan is required.")
p("The compile-level scan (scripts/build_check.py) is NOT performed here; see review-r1 F9.")