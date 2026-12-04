import hashlib, re

p = "chapters/appH-microscopic-proofs.tex"
b = open(p, "rb").read()
print("PRE sha1:", hashlib.sha1(b).hexdigest(), "bytes:", len(b))
a = b.decode("utf-8")
anchor = "\\paragraph{Order \\(\\LUV^2\\): the edge integral and the logarithmic-order connection-sector coefficient (conditional; not closure).}\r\n"
print("anchor count:", a.count(anchor))
i = a.index(anchor)
print("offset:", i, "preceded by CRLFCRLF:", a[i - 4:i] == "\r\n\r\n")
print("line:", a.count("\r\n", 0, i) + 1)
n163 = a.index("\\paragraph{Nearest published statements")
print("163-closer inside (anchor, nearest):", i < a.index("close nothing in Problem~B.") < n163)
# first line after anchor line and following boundary text
after = a[i + len(anchor):]
firstsent = after[:120]
print("first 120 chars after anchor line:", repr(firstsent))
# boundary sentence before insertion (end of 163 paragraph closer) and after (nearest-published first sentence)
j = a.index("Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n", i)
print("closer-before-end:", j)
print("next paragraph begins:", repr(a[n163:n163 + 90]))
