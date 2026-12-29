# make_payload_320r2.py - round 2 generator. Extracts the recording-paragraph payload from
# proposal-r2.md and writes payload_320r2.tex with this repo's .tex conventions (CRLF,
# UTF-8 without BOM). proposal-r2.md is the single source of the payload; this script only
# normalises EOL. Round 1 files are never written. Read-only over chapters/.
# Run: python -I make_payload_320r2.py
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MD = HERE / "proposal-r2.md"
OUT = HERE / "payload_320r2.tex"

# Round 1 pins: the auditable record must not move while round 2 is produced.
R1_PINS = {
    "proposal-r1.md": (41314, "56222c26f3b2873cd8116de5f5376987e85390a9ad65c3a64f695ce095a3478b"),
    "payload_320.tex": (6491, "c471b64910ecc9c586e1fc5666f255a9c3fb35ed5e28605eabf80f4494a29b1f"),
    "make_payload_320.py": (3770, "0c4aa85e94c2b1d8158005d580ad8bf0686b26d8cdb5b5c645cd2ecb3a258bcc"),
    "check_320.py": (10524, "0a70dd361a2ed6c58e609745120776ed64c9152ec6ac64c5f8efe97364ddb8f5"),
}


class BadPayload(Exception):
    pass


def find_blocks(text):
    """Return the list of fenced ```latex block bodies (list of lines)."""
    blocks, cur = [], None
    for ln in text.split("\n"):
        if cur is None:
            if ln.rstrip() == "```latex":
                cur = []
        elif ln.rstrip() == "```":
            blocks.append(cur)
            cur = None
        else:
            cur.append(ln)
    if cur is not None:
        raise BadPayload("unterminated fenced latex block")
    return blocks


def validate(lines):
    """Shape check: exactly a \\paragraph heading line and a single body line."""
    if len(lines) != 2:
        raise BadPayload("expected 2 lines (heading + body), got %d" % len(lines))
    head, body = lines
    if not head.startswith("\\paragraph{") or not head.endswith("}"):
        raise BadPayload("first line is not a \\paragraph{...} heading: %r" % head[:40])
    if not body.strip():
        raise BadPayload("body line is empty")
    if body != body.strip():
        raise BadPayload("body line has leading or trailing whitespace")
    if "\t" in body or "\t" in head:
        raise BadPayload("tab character in payload")
    return head, body


def check_r1_pins():
    fails = 0
    for name, (n, h) in sorted(R1_PINS.items()):
        f = HERE / name
        if not f.exists():
            print("FAIL round 1 file missing: %s" % name)
            fails += 1
            continue
        b = f.read_bytes()
        ok = (len(b) == n and hashlib.sha256(b).hexdigest() == h)
        print(("PASS " if ok else "FAIL ") + "round 1 pin held: %s (%d bytes)" % (name, len(b)))
        if not ok:
            fails += 1
    return fails


def main():
    fails = check_r1_pins()

    text = MD.read_bytes().decode("utf-8")
    blocks = find_blocks(text)
    if len(blocks) != 1:
        raise BadPayload("expected exactly 1 fenced latex block, got %d" % len(blocks))
    head, body = validate(blocks[0])

    # positive control: the shape check must FIRE on each injected defect.
    controls = [
        (["\\paragraph{x}", "body", "extra"], "extra paragraph line"),
        (["not a heading", "body"], "missing \\paragraph heading"),
        (["\\paragraph{x}", "   "], "blank body"),
        (["\\paragraph{x}", "body "], "trailing whitespace"),
        (["\\paragraph{x}", "bo\tdy"], "tab character"),
    ]
    fired = 0
    for bad, name in controls:
        try:
            validate(bad)
        except BadPayload:
            fired += 1
        else:
            raise BadPayload("positive control did not fire: %s" % name)
    print("PASS positive control: shape check fired on %d/%d injected defects"
          % (fired, len(controls)))

    # round 2 content assertions on the edited payload
    must_have = [
        r"forces \(A(x)=0\)",
        r"realizable only where \(A(x)=0\)",
        "on real data and as a datum, free in sign for every class member",
        "a natural jet-dependent correction at order \\(\\Theta^2\\)",
        "for every smooth Poisson bivector",
        "Both escapes are named",
        "forfeits the product-level matching content of Assumption~\\ref{ass:dictionary}",
        "lies outside the first two cases of (H3)",
    ]
    miss = [s for s in must_have if s not in body]
    print(("PASS " if not miss else "FAIL ") + "round 2 edited clauses present (missing: %s)" % miss)
    if miss:
        fails += 1
    must_not = [r"forces \(A=0\)", r"where \(A=0\),",
                "the real quadratic transfer class",
                "a general natural correction at order"]
    bad = [s for s in must_not if s in body]
    print(("PASS " if not bad else "FAIL ") + "round 1 superseded strings gone (found: %s)" % bad)
    if bad:
        fails += 1

    data = (head + "\r\n" + body + "\r\n" + "\r\n").encode("utf-8")
    OUT.write_bytes(data)

    back = OUT.read_bytes()
    checks = [
        (b"\r\n" not in back.replace(b"\r\n", b""), "payload is CRLF-only"),
        (not back.startswith(b"\xef\xbb\xbf"), "payload has no UTF-8 BOM"),
        (back.endswith(b"\r\n\r\n"), "payload ends with a blank CRLF line"),
        (all(c < 128 for c in back), "payload is pure ASCII"),
        (b"\t" not in back, "payload contains no tab"),
        (back.count(b"\r\n") == 3, "payload has exactly 3 CRLF (heading, body, blank)"),
    ]
    for ok, msg in checks:
        print(("PASS " if ok else "FAIL ") + msg)
        if not ok:
            fails += 1

    print("payload bytes:", len(back))
    print("payload sha256:", hashlib.sha256(back).hexdigest())
    print("heading:", head)
    print("body characters:", len(body))
    print("TOTAL FAILURES:", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BadPayload as exc:
        print("FAIL payload extraction: %s" % exc)
        sys.exit(1)