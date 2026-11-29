import struct
from pathlib import Path


class Program:
    def __init__(self):
        self.raw = bytearray()
        self.labels = {}
        self.fix = []

    def op(self, s):
        self.raw.extend(bytes.fromhex(s))

    def label(self, n):
        self.labels[n] = len(self.raw)

    def branch(self, op, n):
        self.op(op)
        self.fix.append((len(self.raw), n))
        self.raw.append(0)

    def finish(self):
        for pc, n in self.fix:
            disp = self.labels[n] - pc - 1
            assert -128 <= disp <= 127
            self.raw[pc] = disp % 256
        return self.raw


def gb(color, logo):
    c = Program()
    op = c.op
    label = c.label
    branch = c.branch
    # Disable interrupts and wait for VBlank before switching the LCD off.
    op("f3 f0 40 cb 7f")
    branch("28", "off")
    label("blank")
    op("f0 44 fe 90")
    branch("38", "blank")
    label("off")
    op("af e0 40 e0 42 e0 43 e0 4f")
    # Point every background cell at tile zero, then fill its two bitplanes.
    op("21 00 98 06 04 0e 00")
    label("clear")
    op("af 22 0d")
    branch("20", "clear")
    op("05")
    branch("20", "clear")
    op("21 00 80 06 10 3e 80")
    label("tile")
    op("22 05")
    branch("20", "tile")
    if color:
        op("3e 80 e0 68 3e ff e0 69 3e 7f e0 69 af e0 69 e0 69 e0 69 e0 69 e0 69 e0 69")
    op("3e e4 e0 47 3e 91 e0 40")
    # One write to SCX per VBlank moves the stripe exactly one pixel.
    label("vblank")
    op("f0 44 fe 90")
    branch("38", "vblank")
    op("f0 43 3c e0 43")
    label("active")
    op("f0 44 fe 90")
    branch("30", "active")
    branch("18", "vblank")
    img = bytearray(32768)
    img[0x100:0x104] = bytes.fromhex("00 c3 50 01")
    img[0x104:0x134] = logo
    img[0x134:0x13E] = b"ASTRA GRID"
    img[0x143] = 192 if color else 0
    img[0x14A] = 1
    img[0x14D] = (-sum(img[0x134:0x14D]) - 25) & 255
    prog = c.finish()
    img[0x150 : 0x150 + len(prog)] = prog
    img[0x14E:0x150] = struct.pack(">H", sum(img) & 65535)
    Path("grid." + ("gbc" if color else "gb")).write_bytes(img)


def snes():
    c = Program()
    op = c.op
    label = c.label
    branch = c.branch
    # Native 65816 mode, 8-bit accumulator, 16-bit indices.
    op("78 18 fb c2 10 a2 ff 1f 9a e2 20")

    def store(register, value):
        c.raw.extend([0xA9, value, 0x8D, register & 255, register >> 8])

    store(0x2100, 0x80)
    store(0x4200, 0)
    store(0x2105, 0)
    store(0x2106, 0)
    store(0x2107, 4)
    store(0x210B, 0)
    store(0x2115, 0x80)
    store(0x2116, 0)
    store(0x2117, 0)
    op("a2 08 00 a9 80")
    label("tile")
    op("8d 18 21 8d 19 21 ca")
    branch("d0", "tile")
    store(0x2116, 0)
    store(0x2117, 4)
    op("a2 00 04 a9 00")
    label("map")
    op("8d 18 21 8d 19 21 ca")
    branch("d0", "map")
    store(0x2121, 0)
    for value in [255, 127, 0, 0, 0, 0, 0, 0]:
        store(0x2122, value)
    for reg in (0x210D, 0x210D, 0x210E, 0x210E, 0x212D, 0x2130, 0x2131, 0x2133):
        store(reg, 0)
    store(0x212C, 1)
    store(0x2100, 15)
    op("a9 00 85 00")
    label("vblank")
    op("ad 12 42")
    branch("10", "vblank")
    op("e6 00 a5 00 8d 0d 21 9c 0d 21")
    label("active")
    op("ad 12 42")
    branch("30", "active")
    branch("80", "vblank")
    img = bytearray([0xFF]) * 32768
    code = c.finish()
    img[: len(code)] = code
    img[0x7FC0:0x7FD5] = b"ASTRA NTSC GRID      "
    img[0x7FD5:0x7FDC] = bytes([0x20, 0, 5, 0, 1, 0x33, 0])
    img[0x7FFC:0x7FFE] = struct.pack("<H", 0x8000)
    img[0x7FDC:0x7FE0] = bytes([255, 255, 0, 0])
    chk = sum(img) & 65535
    img[0x7FDC:0x7FE0] = struct.pack("<HH", chk ^ 65535, chk)
    Path("grid.sfc").write_bytes(img)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--gb-header", type=Path, help="48-byte logo field from a cartridge header"
    )
    args = parser.parse_args()
    logo = args.gb_header.read_bytes() if args.gb_header else bytes(48)
    if len(logo) != 48:
        parser.error("The GB header field must be exactly 48 bytes")
    gb(False, logo)
    gb(True, logo)
    snes()
