"""Independent standard-library oracle for the exact tiny test output only."""
import hashlib
import pathlib
import struct
import sys
import zlib

p = pathlib.Path(sys.argv[1])
assert p.name == "capture-proof.png" and p.is_file() and not p.is_symlink()
assert 0 < p.stat().st_size <= 1024
b = p.read_bytes()
assert b[:8] == b"\x89PNG\r\n\x1a\n"
w, h, depth, color, *_ = struct.unpack(">IIBBBBB", b[16:29])
assert (w, h, depth, color) == (1, 2, 8, 6)
i, parts = 8, []
while i < len(b):
    n = struct.unpack(">I", b[i:i+4])[0]
    tag, data = b[i+4:i+8], b[i+8:i+8+n]
    crc = struct.unpack(">I", b[i+8+n:i+12+n])[0]
    assert zlib.crc32(tag + data) & 0xffffffff == crc
    if tag == b"IDAT":
        parts.append(data)
    i += n + 12
assert i == len(b)
raw = zlib.decompress(b"".join(parts))
assert len(raw) == 10
rows = []
for y in range(2):
    mode = raw[y*5]
    out = bytearray()
    for x, residual in enumerate(raw[y*5+1:y*5+5]):
        left, up, corner = 0, rows[-1][x] if y else 0, 0
        if mode == 0:
            prediction = 0
        elif mode == 1:
            prediction = left
        elif mode == 2:
            prediction = up
        elif mode == 3:
            prediction = (left + up) // 2
        else:
            assert mode == 4
            guess = left + up - corner
            distances = [abs(guess-left), abs(guess-up), abs(guess-corner)]
            prediction = [left, up, corner][distances.index(min(distances))]
        out.append((residual + prediction) % 256)
    rows.append(out)
assert b"".join(rows).hex() == "0a141e2855667788"
digest = hashlib.sha256(b).hexdigest()
assert digest == "a66df038bbf268cf3ab27ef2d08d37a23c97c0bc8d3cdae55d530d81308f53b6"
print("exact PNG 1x2 RGBA and CRC", len(b), digest)
