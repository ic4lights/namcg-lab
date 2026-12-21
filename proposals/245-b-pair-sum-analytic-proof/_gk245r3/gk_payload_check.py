import hashlib

BASE = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\245-b-pair-sum-analytic-proof"

def rd_bytes(p):
    with open(BASE + "\\" + p, "rb") as f:
        return f.read()

def rd_lines(p):
    with open(BASE + "\\" + p, "r", encoding="utf-8") as f:
        return f.read().split("\n")

FENCE_OPEN = "`" * 3 + "latex"
FENCE_CLOSE = "`" * 3

# --- 1. payload_r3.tex pin ---
pb = rd_bytes("payload_r3.tex")
print("== payload_r3.tex ==")
print("sha1:", hashlib.sha1(pb).hexdigest())
print("bytes:", len(pb), "CR:", pb.count(b"\r"), "LF:", pb.count(b"\n"),
      "endsLF:", pb.endswith(b"\n"), "BOM:", pb[:3] == b"\xef\xbb\xbf")
plines = pb.decode("utf-8").split("\n")
print("lines:", len(plines))
print("CLAIM sha1 e9c291b83adff55d90a2d7d4ea2b26944117719a / 1710 B / 24 lines / CR0 / no trailing LF")

# --- 2. fenced block in proposal-r3.md ---
p3 = rd_lines("proposal-r3.md")
fo = None
for i, l in enumerate(p3):
    if l.strip() == FENCE_OPEN:
        fo = i
        break
fc = None
for j in range(fo + 1, len(p3)):
    if p3[j].strip() == FENCE_CLOSE:
        fc = j
        break
print("== proposal-r3.md fence ==")
print("open line:", fo + 1, "close line:", fc + 1)
block = "\n".join(p3[fo + 1:fc]).encode("utf-8")
print("block bytes:", len(block), "sha1:", hashlib.sha1(block).hexdigest())
print("block == payload_r3.tex:", block == pb)
# also verify the fence lines are at L394/L419 as claimed
print("claimed L394 open:", repr(p3[393]), "claimed L419 close:", repr(p3[418]))

# --- 3. independent reassembly from proposal-r2.md L372-395 + review-r2.md L232-235 ---
p2 = rd_lines("proposal-r2.md")
r2 = rd_lines("review-r2.md")
old_block = p2[371:395]   # L372..L395 inclusive
print("== reassembly inputs ==")
print("proposal-r2 L371 (fence?):", repr(p2[370]))
print("proposal-r2 L396 (fence?):", repr(p2[395]))
oldb = "\n".join(old_block).encode("utf-8")
print("old block bytes:", len(oldb), "sha1:", hashlib.sha1(oldb).hexdigest())
print("old block == round-2 pin 7bdbaa89.../1688:",
      hashlib.sha1(oldb).hexdigest() == "7bdbaa896ed8da2c6e03e6c34233933f7f4c3592", len(oldb) == 1688)
new_lines = r2[231:235]   # L232..L235 inclusive
print("review-r2 L231 (fence?):", repr(r2[230]))
print("review-r2 L236:", repr(r2[235]))
reasm = old_block[:17] + new_lines + old_block[21:]
rb = "\n".join(reasm).encode("utf-8")
print("reassembly bytes:", len(rb), "sha1:", hashlib.sha1(rb).hexdigest())
print("reassembly == payload_r3.tex:", rb == pb)

# --- 4. line-level diff old vs new ---
print("== changed lines (1-based payload line numbers) ==")
for idx in range(24):
    a = old_block[idx]
    b = reasm[idx]
    if a != b:
        print("line", idx + 1, "CHANGED")
    else:
        pass
unchanged = sum(1 for idx in range(24) if old_block[idx] == reasm[idx])
print("unchanged lines:", unchanged, "(claim: 21 unchanged, lines 19,20,21 changed)")

# --- 5. the M1 insertion itself ---
print("== M1 insertion ==")
# old lines 18-21 joined vs new lines 18-21 joined
o18_21 = " ".join(old_block[17:21])
n18_21 = " ".join(reasm[17:21])
print("delta bytes total:", len(rb) - len(oldb), "(claim +22)")
INS = "for non-integer \\(a\\) "
print("INS bytes:", len(INS.encode()))
print("INS present in new block once:", n18_21.count(INS) == 1)
# check exact placement: after "not available: "
i = n18_21.find("not available: ")
print("text around insertion:", repr(n18_21[i:i+70]))
# backslash counts
bs_old = oldb.count(b"\\")
bs_new = rb.count(b"\\")
print("backslashes old:", bs_old, "new:", bs_new, "delta:", bs_new - bs_old, "(claim 90->92, delta 2)")
# enrichment absent
ENR = "the reflection coefficient"
enr_count = rb.decode("utf-8").count(ENR) + rb.decode("utf-8").count("At \\(a=0,1\\)")
print("enrichment fragment occurrences:", enr_count, "(claim 0)")

# --- 6. machine audit of payload ---
t = rb.decode("utf-8")
print("== payload machine audit ==")
for tok in ["\\label", "\\ref", "\\eqref", "\\cite", "\\begin{equation}", "\\end{equation}", "\\[", "\\]"]:
    print(repr(tok), t.count(tok))
print("inline-open \\( count:", t.count("\\("), " inline-close \\) count:", t.count("\\)"))
# brace balance
depth = 0
bad = False
for ch in t:
    if ch == "{":
        depth += 1
    elif ch == "}":
        depth -= 1
        if depth < 0:
            bad = True
print("brace balance:", depth, "negative excursion:", bad)
# process language
for phrase in ["as proposed", "the researcher", "researcher", "proposed above", "Round 3", "round-3", "gatekeeper", "review"]:
    c = t.lower().count(phrase.lower())
    if c:
        print("PROCESS-LANGUAGE?", repr(phrase), c)
print("done audit")
