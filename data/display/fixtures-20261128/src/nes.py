from pathlib import Path
from struct import pack

# iNES 16 KiB PRG mirrored at C000, 8 KiB CHR. Single repeated grid tile.
b = bytearray()


def emit(s):
    b.extend(bytes.fromhex(s))


def addr():
    return 0xC000 + len(b)


emit("78 d8 a2 ff 9a a9 00 8d 00 20 8d 01 20 85 00")
emit("2c 02 20 10 fb 2c 02 20 10 fb")  # wait two vblanks
emit("a9 3f 8d 06 20 a9 00 8d 06 20 a9 0f 8d 07 20 a9 30 8d 07 20")
emit("a9 20 8d 06 20 a9 00 8d 06 20 a2 08 a0 00")  # clear both nametables
emit("8d 07 20 c8 d0 fa ca d0 f7")
emit("a9 00 8d 05 20 8d 05 20 a9 0a 8d 01 20 a9 80 8d 00 20")
a = addr()
emit("4c")
b.extend(pack("<H", a))
nmi = addr()
emit("e6 00 2c 02 20 a5 00 8d 05 20 a9 00 8d 05 20 40")
b.extend(bytes(16384 - 6 - len(b)))
b.extend(pack("<3H", nmi, 0xC000, nmi))
chrrom = bytearray(8192)
chrrom[:8] = bytes([255] + [128] * 7)
header = bytearray(b"NES\x1a\x01\x01\x01" + bytes(9))
Path("astra-grid.nes").write_bytes(header + b + chrrom)
# NES 2.0 identifies the PAL console timing in byte 12.
header[7] = 0x08
header[12] = 0x01
Path("astra-pal.nes").write_bytes(header + b + chrrom)
