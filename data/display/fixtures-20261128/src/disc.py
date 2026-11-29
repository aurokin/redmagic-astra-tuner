import struct
from pathlib import Path as P

sector = 2048
payload = P("scroll.bin").read_bytes().ljust(sector, b"\x00")
info = bytearray(sector)
info[:4] = bytes([0, 0, 2, 1])
struct.pack_into("<HH", info, 4, 0x3000, 0x3000)
info[8:13] = bytes(range(0x80, 0x85))
struct.pack_into("<H", info, 14, sum(payload) & 65535)
info[32:55] = b"PC Engine CD-ROM SYSTEM"
image = bytearray(300 * sector)
image[sector : 2 * sector] = info
image[2 * sector : 3 * sector] = payload
for case in ["positive", "negative"]:
    P(case).mkdir(exist_ok=True)
    if case == "negative":
        image[2 * sector + 9] ^= 1
    (P(case) / "astra-disc.iso").write_bytes(image)
    (P(case) / "astra-disc.cue").write_text(
        'FILE "astra-disc.iso" BINARY\n  TRACK 01 MODE1/2048\n    INDEX 01 00:00:00\n'
    )
