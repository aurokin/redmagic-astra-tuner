# SPDX-License-Identifier: CC0-1.0
# Entirely new synthetic Neo Geo cartridge and single-purpose test bootstrap.
# Boot vectors transfer straight to cartridge code. All sprite ROMs and
# auxiliary board-ROM slots unused by the FIX-layer diagnostic contain zeros.
from pathlib import Path
from struct import pack, pack_into
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path.cwd()


def swapped(data):
    copy = bytearray(data)
    copy[::2], copy[1::2] = data[1::2], data[::2]
    return copy


def w(v):
    return pack(">H", v)


def l(v):
    return pack(">I", v)


def set_word(v, addr):
    return w(0x33FC) + w(v) + l(addr)


def set_byte(v, addr):
    return w(0x13FC) + w(v) + l(addr)


def code_at(rom, address, code):
    rom[address : address + len(code)] = code


bios = bytearray(0x20000)
code_at(bios, 0, l(0x10FFFC) + l(0x200))
for level in (1, 2, 3):
    code_at(bios, 4 * (24 + level), l(0x800))
p = bytearray(0x100000)
setup = bytearray(
    set_byte(0, 0x3A001B) + set_word(1, 0x3C0004) + set_word(0x7000, 0x3C0000)
)
# Clear all 40 x 32 fixed-layer tile numbers.
setup += w(0x323C) + w(1279)
loop = len(setup)
setup += set_word(0, 0x3C0002)
setup += w(0x51C9) + w((loop - len(setup) - 2) & 0xFFFF)
for i in range(9):
    setup += set_word(0, 0x400000 + 2 * i)
setup += (
    w(0x207C) + l(0x400002) + set_word(7, 0x3C000C) + w(0x46FC) + w(0x2000) + w(0x60FE)
)
code_at(p, 0x200, setup)
# A0 identifies the stripe lit last VBlank. Cycle through the tile's eight
# palette indices. The following IRQ will advance the stripe one raster pixel.
handler = (
    w(0x4250)
    + w(0x5488)
    + w(0xB1FC)
    + l(0x400012)
    + w(0x6606)
    + w(0x207C)
    + l(0x400002)
    + w(0x30BC)
    + w(0x7FFF)
)
handler += set_byte(0, 0x300001) + set_word(7, 0x3C000C) + w(0x4E73)
code_at(p, 0x800, handler)
s = bytearray(0x20000)
for index, offset in enumerate((0x10, 0x18, 0x00, 0x08)):
    s[offset : offset + 8] = bytes([(2 * index + 1) | ((2 * index + 2) << 4)]) * 8
m = bytearray(0x20000)
m[:4] = bytes.fromhex("f37618fd")
header = bytearray(4096)
header[:4] = b"NEO\1"
v = bytes(0x20000)
c = bytes(0x20000)
pack_into(
    "<10I", header, 4, len(p), len(s), len(m), len(v), 0, len(c), 2026, 0, 0, 0x3E1
)
header[44:54] = b"Phase grid"
rom = header + swapped(p) + s + m + v + c
for mode, zipname, sysname in [
    ("aes", "aes", "neo-epo.bin"),
    ("mvs", "neogeo", "sp-u2.sp1"),
]:
    d = root / mode
    d.mkdir(exist_ok=True)
    (d / (mode + "-grid.neo")).write_bytes(rom)
    with ZipFile(d / (zipname + ".zip"), "w", ZIP_DEFLATED) as z:

        def chip(name, contents):
            z.writestr(ZipInfo(name), contents, compress_type=ZIP_DEFLATED)

        chip(sysname, swapped(bios))
        chip("000-lo.lo", bytes(0x20000))
        if mode == "mvs":
            chip("sfix.sfix", bytes(0x20000))
            chip("sm1.sm1", m)
