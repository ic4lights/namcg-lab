"""One-shot patch of build246_payload_r2.py section (9): the kit closer guard needs the exact
wrapped bytes of the closing status sentence (it spans two source lines), plus a guard that the
sentence survives the five prescribed edits byte-for-byte."""
import hashlib

P = 'build246_payload_r2.py'
s = open(P, 'rb').read().decode('utf-8')

old = "CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.'\n"
new = ("# the closing status sentence wraps across two source lines in the payload; the\n"
       "# kit closer guard needs the exact wrapped bytes (verified against the r1 tail)\n"
       "CLOSER = b'Problem~B remains open' + pk.CRLF + b'and PROGRAMME CONDITIONAL.'\n")
assert s.count(old) == 1, ('closer const', s.count(old))
s = s.replace(old, new, 1)

old2 = "    cfg = pk.GuardConfig(closer=CLOSER + pk.CRLF * 2, closer_token=CLOSER_TOKEN)\n"
new2 = ("    # the closing status sentence must survive the five edits byte-for-byte (F-B teeth)\n"
        "    r1_tail = pk.to_crlf_payload(body)[-len(CLOSER) - 4:]\n"
        "    assert crlf[-len(CLOSER) - 4:] == r1_tail, 'closing status sentence changed by the edits'\n"
        "    p('closing status sentence byte-identical to r1: %r' % crlf[-len(CLOSER):])\n"
        "    cfg = pk.GuardConfig(closer=CLOSER + pk.CRLF * 2, closer_token=CLOSER_TOKEN)\n")
assert s.count(old2) == 1, ('closer cfg', s.count(old2))
s = s.replace(old2, new2, 1)

open(P, 'wb').write(s.encode('utf-8'))
print('patched closer; sha1', hashlib.sha1(s.encode('utf-8')).hexdigest(), len(s.encode('utf-8')), 'B')