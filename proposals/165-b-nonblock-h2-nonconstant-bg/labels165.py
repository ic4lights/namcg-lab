import re, glob, collections, sys

uses = collections.Counter()
defs = collections.Counter()
for f in glob.glob("chapters/**/*.tex", recursive=True):
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r"\\(?:ref|eqref)\{([^}]*)\}", s):
        uses[m.group(1)] += 1
    for m in re.finditer(r"\\label\{([^}]*)\}", s):
        defs[m.group(1)] += 1

for m in ["ass:dictionary", "ass:emergent-op", "ass:lorentzian", "ass:EE",
          "eq:first-law", "eq:O-eta", "eq:Smatrix", "app:status-B", "sec:status-B"]:
    print("%-18s def %d  uses %d" % (m, defs[m], uses[m]))

alltex = "".join(open(f, encoding="utf-8").read() for f in glob.glob("chapters/**/*.tex", recursive=True))
for s in [r"Problem~B remains open and PROGRAMME CONDITIONAL\.",
          r"close nothing for Problem~B\.",
          r"close nothing in Problem~B\.",
          r"close nothing and change no status label\.",
          r"and the flat-cone term at order"]:
    print(len(re.findall(s, alltex)), repr(s))

# anchor uniqueness in appH
a = open("chapters/appH-microscopic-proofs.tex", encoding="utf-8").read()
anchor = "\\paragraph{Order \\(\\LUV^2\\): the edge integral and the logarithmic-order connection-sector coefficient (conditional; not closure).}"
i = a.find(anchor)
print("anchor count:", a.count(anchor), "offset:", i, "preceded by CRLFCRLF:", a[i-4:i] == "\r\n\r\n")
line = a.count("\r\n", 0, i) + 1
print("anchor line:", line, "file bytes:", len(a.encode("utf-8")))
# the following paragraph boundary after payload 163's paragraph: verify order 163 -> nearest-published
n163 = a.find("\\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}")
print("nearest-published after anchor:", n163 > i)
closer163 = a.find("close nothing in Problem~B.")
print("163 closer offset (before nearest-published):", i < closer163 < n163)
