"""consistency_354_r1.py - final cross-check of proposal-r1.md against the outputs.

Every number, sha1 and byte count the proposal quotes is re-measured here from the
live files and compared.  Nothing is transcribed.  Also records the EOL convention of
the proposal relative to other proposal .md files in the repository.
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
FAIL = []


def sha(b: bytes) -> str:
    return hashlib.sha1(b).hexdigest()


def chk(name, cond, detail=""):
    print(f"  [{'OK ' if cond else 'FAIL'}] {name}{(' :: ' + detail) if detail else ''}")
    if not cond:
        FAIL.append(name)


prop = (HERE / "proposal-r1.md").read_text(encoding="utf-8")

print("=== 1. PRE pin of chapters/ch17-agenda.tex ===")
pre = (ROOT / "chapters" / "ch17-agenda.tex").read_bytes()
chk("PRE bytes == 40850", len(pre) == 40850, str(len(pre)))
chk("PRE sha1 == 6da033e1...", sha(pre) == "6da033e1db39ac3b0a5363af4c6d7b52ae972359", sha(pre))
chk("PRE CRLF == 810", pre.count(b"\r\n") == 810, str(pre.count(b"\r\n")))
chk("PRE bare LF == 0", pre.count(b"\n") - pre.count(b"\r\n") == 0)
chk("proposal quotes the PRE sha1", "6da033e1db39ac3b0a5363af4c6d7b52ae972359" in prop)

print("=== 2. POST candidate pin ===")
post = (HERE / "ch17-spliced-r1.tex").read_bytes()
chk("POST bytes == 40957", len(post) == 40957, str(len(post)))
chk("POST sha1 == 6437b15a...", sha(post) == "6437b15a88b238c3d1fd60528e7f54d7524be3c5", sha(post))
chk("delta == +107", len(post) - len(pre) == 107, str(len(post) - len(pre)))
chk("POST lines == 812", post.count(b"\r\n") + 1 == 812, str(post.count(b"\r\n") + 1))
chk("POST bare LF == 0", post.count(b"\n") - post.count(b"\r\n") == 0)
chk("proposal quotes the POST sha1", "6437b15a88b238c3d1fd60528e7f54d7524be3c5" in prop)

print("=== 3. quoted edit anchors occur exactly once in PRE ===")
OLD1 = (b"The values \\(c_\\star=1\\) and\r\n\\(c_\\star=1/(2\\pi)\\) both appear in this manuscript; neither is\r\nadopted, and a scaling")
OLD2 = (b"None of the appendices\r\nintroduces a new physical hypothesis.")
NEW1 = (b"Appendix~\\ref{app:rar-bridge} states\r\n\\(g_s\\sim\\kappa_{\\mathrm{IR}}/(2\\pi)\\) and calls its order-one factor\r\na working convention that it does not fix; no value of\r\n\\(c_\\star\\) is fixed in the book, and a scaling")
NEW2 = (b"None of the appendices named above\r\nintroduces a new physical hypothesis.")
chk("OLD1 in PRE exactly once", pre.count(OLD1) == 1, str(pre.count(OLD1)))
chk("OLD2 in PRE exactly once", pre.count(OLD2) == 1, str(pre.count(OLD2)))
chk("POST == PRE with both edits", post == pre.replace(OLD1, NEW1).replace(OLD2, NEW2))
chk("OLD1 gone from POST", OLD1 not in post)
chk("OLD2 gone from POST", OLD2 not in post)
chk("NEW1 in POST once", post.count(NEW1) == 1)
chk("NEW2 in POST once", post.count(NEW2) == 1)
chk("len(OLD1)==117", len(OLD1) == 117, str(len(OLD1)))
chk("len(NEW1)==212", len(NEW1) == 212, str(len(NEW1)))
chk("len(OLD2)==61", len(OLD2) == 61, str(len(OLD2)))
chk("len(NEW2)==73", len(NEW2) == 73, str(len(NEW2)))
chk("the proposal quotes OLD1 verbatim", OLD1.decode().replace("\r\n", "\n") in prop)
chk("the proposal quotes OLD2 verbatim", OLD2.decode().replace("\r\n", "\n") in prop)
chk("the proposal quotes NEW1 verbatim", NEW1.decode().replace("\r\n", "\n") in prop)
chk("the proposal quotes NEW2 verbatim", NEW2.decode().replace("\r\n", "\n") in prop)

print("=== 4. the criterion equation is untouched ===")
m = re.search(rb"\\label\{eq:gap-H\}", post)
chk("eq:gap-H label present in POST", m is not None)
blk_pre = pre[pre.index(b"\\begin{equation}") if False else 0:0]
def eq_block(buf):
    i = buf.index(b"\\label{eq:gap-H}")
    s = buf.rfind(b"\\begin{equation}", 0, i)
    e = buf.index(b"\\end{equation}", i) + len(b"\\end{equation}")
    return buf[s:e]
chk("eq:gap-H block byte-identical", eq_block(pre) == eq_block(post),
    f"{len(eq_block(pre))} B sha1={sha(eq_block(pre))}")
chk("eq:gap-H sha1 == 9f13fe9f...", sha(eq_block(pre)) == "9f13fe9fe8109240e7bc98da548175d2c3c7fe42",
    sha(eq_block(pre)))
chk("proposal quotes that sha1", "9f13fe9fe8109240e7bc98da548175d2c3c7fe42" in prop)

print("=== 5. no status / priority / completion token changed ===")
for tok in (b"CRITICAL PATH", b"PROGRAMME CONDITIONAL", b"OPEN", b"Status:", b"Priority:",
            b"Completion:", b"COMPLETION"):
    chk(f"count({tok.decode()!r}) PRE == POST", pre.count(tok) == post.count(tok),
        f"PRE {pre.count(tok)} POST {post.count(tok)}")

print("=== 6. quoted output-file lines are present in the outputs ===")
outs = {p.name: p.read_text(encoding="utf-8", errors="replace") for p in HERE.glob("output_*.txt")}
needles = {
    "output_needle_354_r1.txt": ["compiled-book file set: 33 files",
                                 "c_\\star=1  (naive substring)                   -> 2 hit(s)",
                                 "(not followed by digit, / or ()     -> 1 hit(s)",
                                 "(>=1 space each side)              -> 0 hit(s)",
                                 "g_s=\\kappa with no factor                      -> 0 hit(s)",
                                 "phrase 'None of the appendices'                -> 1 hit(s)"],
    "output_cites_354_r1.txt": ["citations checked: 43   OK: 43   BAD: 0", "ALL CITATIONS OK"],
    "output_cites2_354_r1.txt": ["part-2 citations checked: 18   OK: 18   BAD: 0",
                                 "ALL PART-2 CITATIONS OK"],
    "output_cert_354_r1.txt": ["rc=[0, 0, 0, 0]", "Overfull hbox: total 1, > 2.0pt 0, max 0.245pt",
                               "734 pages, 5075316 bytes", "CERT PASS",
                               "None of the appendices named above': 1",
                               "is fixed in the book, and a scaling': 1"],
    "output_cert_354_r1_baseline.txt": ["734 pages, 5075022 bytes", "CERT PASS"],
    "output_postcheck_354_r1.txt": ["files outside chapters/ that differ: NONE",
                                    "ALL POST CHECKS PASS",
                                    "9f13fe9fe8109240e7bc98da548175d2c3c7fe42"],
    "output_gen_354_r1.txt": ["POST recomputed independently by slicing: MATCH",
                              "POST bytes=40957", "delta=+107 bytes"],
}
for fn, lines in needles.items():
    chk(f"{fn} exists", fn in outs)
    if fn not in outs:
        continue
    for ln in lines:
        chk(f"  {fn}: {ln[:52]!r}", ln in outs[fn])

print("=== 7. the long-line claim patch4 added ===")
gen = outs.get("output_gen_354_r1.txt", "")
chk("gen reports lines>72=17 for POST", "lines>72=17" in gen,
    str([l for l in gen.splitlines() if "lines>72" in l][:2]))
longset = {l.rstrip(b"\r") for l in pre.split(b"\r\n") if len(l.rstrip(b"\r")) > 72}
chk("PRE long lines == 16", len(longset) == 16, str(len(longset)))
newlong = [(i + 1, len(l)) for i, l in enumerate(post.split(b"\r\n"))
           if len(l.rstrip(b"\r")) > 72 and l.rstrip(b"\r") not in longset]
chk("exactly one new long line, POST L809 at 74 B", newlong == [(809, 74)], str(newlong))
chk("PRE L808 is 62 B", len(pre.split(b"\r\n")[807].rstrip(b"\r")) == 62,
    str(len(pre.split(b"\r\n")[807].rstrip(b"\r"))))
for a, b in ((695, 696), (697, 698), (769, 770)):
    chk(f"PRE L{a} == POST L{b}", pre.split(b"\r\n")[a - 1] == post.split(b"\r\n")[b - 1])
chk("proposal states 74 B and 62 B", "74 B" in prop and "62 B" in prop)

print("=== 8. proposal file hygiene ===")
praw = (HERE / "proposal-r1.md").read_bytes()
chk("no BOM", praw[:3] != b"\xef\xbb\xbf")
chk("no CR at all (matches earlier rounds)", praw.count(b"\r") == 0, str(praw.count(b"\r")))
chk("no tabs", b"\t" not in praw)
others = sorted(ROOT.glob("proposals/*/proposal-r*.md"))[-6:]
eols = [(p.parent.name, p.read_bytes().count(b"\r\n") > 0) for p in others]
print("  EOL of the 6 most recent other proposals (name, has-CRLF):")
for n, c in eols:
    print(f"    {n}: {c}")

print("=== 9. section completeness ===")
for s in ["## Result", "## Target and status", "## Source reading", "## Research and reasoning",
          "## Claim classification", "## Proposed changes", "## Verification scripts",
          "## Decisions Taken", "## Milestone assessment", "## Status-label recommendation",
          "## Author decision needed", "## Remaining open step", "## Special instructions"]:
    chk(s, s in prop)

print()
print(f"CONSISTENCY FAILURES: {len(FAIL)}")
for f in FAIL:
    print("  -", f)
print("CONSISTENCY", "PASS" if not FAIL else "FAIL")
