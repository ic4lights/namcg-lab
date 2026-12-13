# -*- coding: utf-8 -*-
"""Test that all pins for proposal 202 round 1 are correct.

Verifies:
- PRE pin: chapters/appH-microscopic-proofs.tex matches expected sha1 and length
- Payload source pin: payload_src_r1.tex matches expected sha1 and length
- CRLF payload pin: converted payload matches expected sha1 and length
- POST pin: spliced file matches expected sha1 and length
- Anchor uniqueness: two-line anchor occurs exactly once, heading-only occurs 9 times
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

def sha1(data):
    return hashlib.sha1(data).hexdigest()

def test_pin(label, path, expected_sha1, expected_len):
    """Test that a file matches the expected pin."""
    if not os.path.exists(path):
        print(f"FAIL {label}: file not found: {path}")
        return False

    with open(path, 'rb') as f:
        data = f.read()

    actual_sha1 = sha1(data)
    actual_len = len(data)

    if actual_sha1 != expected_sha1:
        print(f"FAIL {label}: sha1 mismatch")
        print(f"  expected: {expected_sha1}")
        print(f"  actual:   {actual_sha1}")
        return False

    if actual_len != expected_len:
        print(f"FAIL {label}: length mismatch")
        print(f"  expected: {expected_len}")
        print(f"  actual:   {actual_len}")
        return False

    print(f"PASS {label}: sha1 {actual_sha1}, {actual_len} B")
    return True

def test_anchor(path):
    """Test that the anchor is unique and heading-only occurs 9 times."""
    if not os.path.exists(path):
        print(f"FAIL anchor: file not found: {path}")
        return False

    with open(path, 'rb') as f:
        data = f.read()

    BS = bytes([92])
    CRLF = bytes([13, 10])

    ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
              + b'An error-controlled identification of the algebraic inclusion generated')
    HEADING = BS + b'paragraph{Missing step.}'

    anchor_count = data.count(ANCHOR)
    heading_count = data.count(HEADING)

    if anchor_count != 1:
        print(f"FAIL anchor: two-line anchor occurs {anchor_count} times (must be exactly 1)")
        return False

    if heading_count != 9:
        print(f"FAIL anchor: heading-only occurs {heading_count} times (must be 9)")
        return False

    print(f"PASS anchor: two-line anchor unique, heading-only occurs 9 times")
    return True

def main():
    print("=" * 70)
    print("Testing pins for proposal 202 round 1")
    print("=" * 70)

    all_pass = True

    # PRE pin
    pre_path = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
    all_pass &= test_pin(
        'PRE',
        pre_path,
        '1ef012cd604c93d2ace131e1ed60128f3cc11e93',
        1210202
    )

    # Payload source pin
    payload_path = os.path.join(HERE, 'payload_src_r1.tex')
    all_pass &= test_pin(
        'Payload source',
        payload_path,
        '2ec47c6aac89efc006ceef7d7d00bde19af71aca',
        1740
    )

    # CRLF payload pin
    if os.path.exists(payload_path):
        with open(payload_path, 'rb') as f:
            raw = f.read()
        crlf_payload = raw.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n\n'
        crlf_payload = crlf_payload.replace(b'\n', b'\r\n')

        actual_sha1 = sha1(crlf_payload)
        actual_len = len(crlf_payload)
        expected_sha1 = '4325bac4f9db76a10d565397dd3619c1e6838f7c'
        expected_len = 1770

        if actual_sha1 != expected_sha1:
            print(f"FAIL CRLF payload: sha1 mismatch")
            print(f"  expected: {expected_sha1}")
            print(f"  actual:   {actual_sha1}")
            all_pass = False
        elif actual_len != expected_len:
            print(f"FAIL CRLF payload: length mismatch")
            print(f"  expected: {expected_len}")
            print(f"  actual:   {actual_len}")
            all_pass = False
        else:
            print(f"PASS CRLF payload: sha1 {actual_sha1}, {actual_len} B")

    # POST pin
    post_path = os.path.join(HERE, 'appH-spliced-r1.tex')
    all_pass &= test_pin(
        'POST',
        post_path,
        '78f0267fcc20229662f52e7f2ab9a8cde0c07626',
        1211972
    )

    # Anchor uniqueness (test on PRE)
    all_pass &= test_anchor(pre_path)

    print("=" * 70)
    if all_pass:
        print("ALL PINS VERIFIED")
        return 0
    else:
        print("SOME PINS FAILED")
        return 1

if __name__ == '__main__':
    sys.exit(main())