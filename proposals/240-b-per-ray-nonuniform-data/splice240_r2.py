# splice240_r2.py -- item 240 round r2: canonical splice (kit) + INDEPENDENT R4 accounting.
#
# Convention: item-239 lineage -- trailing blank line EMBEDDED INSIDE the canonical payload
# (file ends \r\n\r\n); splice is a pure byte-string insertion before the unique anchor;
# POST = PRE + len(payload file bytes). All numbers below are recomputed from the live PRE,
# nothing is carried forward from r1.
#
# Run: python -I splice240_r2.py
import sys, os, hashlib

ROOT = r"C:\Users\redgi\Projects\namcg-lab@gpu"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
CRLF = b"\r\n"

# ---- PRE (re-verified live against the dispatch pin)
pre = pk.read(r"chapters/appH-microscopic-proofs.tex",
              sha1="681437c7bbeba54084fc1aef3b8ba6770a17d022", length=1367249)
assert pre.count(CRLF) == 6944
print("PRE   sha1 681437c7bbeba54084fc1aef3b8ba6770a17d022  %d B  %d CRLF pairs" % (len(pre), pre.count(CRLF)))

# ---- canonical r2 payload (pin from gen240_r2.py run)
canon = open(os.path.join(ROOT, "scratch", "payload240_r2_canonical.tex"), "rb").read()
assert hashlib.sha1(canon).hexdigest() == "9e60554611f343c91b3d51ba8162cab6d98d0eb6"
assert len(canon) == 5052 and canon.count(CRLF) == 73 and canon.endswith(b"\r\n\r\n")
print("INS   sha1 9e60554611f343c91b3d51ba8162cab6d98d0eb6  %d B  CRLF=%d" % (len(canon), canon.count(CRLF)))

# ---- anchor
anchor = b"\\paragraph{Which first law is established (conditional; not closure).}"
assert pre.count(anchor) == 1, pre.count(anchor)
i = pre.index(anchor)
assert pre[i - 4:i] == CRLF + CRLF
print("anchor: count==1, PRE line %d, preceded by CRLF blank line" % pk.line_of(pre, i))

# ---- kit splice (asserts: anchor==1, blank before, payload endswith CRLF CRLF, payload not
#      in PRE, replace/slice agreement, len(post)==len(pre)+len(payload), POST counts==1)
post = pk.splice_before(pre, anchor, canon)

# ---- independent accounting (recomputed here, not inherited from the kit)
assert len(post) == len(pre) + len(canon) == 1367249 + 5052 == 1372301
assert post == pre[:i] + canon + pre[i:], "slice identity"
assert post[:i] == pre[:i], "prefix not byte-identical"
assert post[i + len(canon):] == pre[i:], "suffix not byte-identical"
assert post.count(anchor) == 1 and post.count(canon) == 1
assert post.count(CRLF) == pre.count(CRLF) + canon.count(CRLF) == 6944 + 73 == 7017
plines, qlines = pre.split(CRLF), post.split(CRLF)
assert len(qlines) == len(plines) + 73
# Problem B label lines L2202-2205 byte-identical (insertion point is after them)
assert plines[2201:2205] == qlines[2201:2205]
print("Problem B label lines L2202-2205 byte-identical:")
for n in range(2202, 2206):
    print("  L%d %s" % (n, qlines[n - 1].decode("latin-1")[:100]))
# item-239 payload block (stationarity assembly, L2373 through the blank line before the
# anchor) verbatim exactly once, at identical offset inside the byte-identical prefix
s239 = pre.index(b"\\paragraph{The stationarity assembly and its localisation (bounded; not closure).}")
block239 = pre[s239:i]
assert pre.count(block239) == 1 and post.count(block239) == 1
assert post[s239:s239 + len(block239)] == block239
print("item-239 payload block: PRE L%d-%d, %d B, count==1 in PRE and POST, offset-identical"
      % (pk.line_of(pre, s239), pk.line_of(pre, i) - 1, len(block239)))
# anchor line shift
assert pk.line_of(post, post.index(anchor)) == pk.line_of(pre, i) + 73 == 2475
print("anchor: POST line %d (PRE %d + 73); payload occupies POST L%d-%d"
      % (pk.line_of(post, post.index(anchor)), pk.line_of(pre, i),
         pk.line_of(pre, i), pk.line_of(pre, i) + 72))

# ---- save the spliced file for the record (item-235/237 precedent) and the cert
out = os.path.join(HERE, "appH-spliced-r2.tex")
with open(out, "wb") as f:
    f.write(post)
print("POST  sha1 %s  %d B" % (hashlib.sha1(post).hexdigest(), len(post)))
print("written %s" % out)
pk.splice_report(pre, canon, post, anchor)