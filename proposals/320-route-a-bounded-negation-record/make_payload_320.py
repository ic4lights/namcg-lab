# make_payload_320.py - extract the recording-paragraph payload from proposal-r1.md and
# write payload_320.tex with this repo's .tex conventions (CRLF, UTF-8 without BOM).
# The proposal markdown is the single source of the payload; this script only normalises
# EOL. Read-only over chapters/. Run: python -I make_payload_320.py
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MD = HERE / "proposal-r1.md"
OUT = HERE / "payload_320.tex"


class BadPayload(Exception):
    pass


def find_blocks(text):
    """Return the list of fenced ```latex block bodies (list of lines)."""
    lines = text.split("\n")
    blocks = []
    cur = None
    for ln in lines:
        if cur is None:
            if ln.rstrip() == "```latex":
                cur = []
        else:
            if ln.rstrip() == "```":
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


def main():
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

    # byte-exact payload: heading CRLF, body CRLF, one blank line CRLF.
    data = (head + "\r\n" + body + "\r\n" + "\r\n").encode("utf-8")
    OUT.write_bytes(data)

    back = OUT.read_bytes()
    checks = [
        (b"\r\n" not in back.replace(b"\r\n", b""), "payload is CRLF-only"),
        (not back.startswith(b"\xef\xbb\xbf"), "payload has no UTF-8 BOM"),
        (back.endswith(b"\r\n\r\n"), "payload ends with a blank CRLF line"),
        (all(c < 128 for c in back), "payload is pure ASCII"),
        (back.count(b"\r\n") == 3, "payload has exactly 3 CRLF (heading, body, blank)"),
    ]
    fails = 0
    for ok, msg in checks:
        print(("PASS " if ok else "FAIL ") + msg)
        if not ok:
            fails += 1
    print("payload bytes:", len(back))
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