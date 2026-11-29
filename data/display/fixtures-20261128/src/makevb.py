# SPDX-License-Identifier: CC0-1.0
# Generate a bare-metal V810 display probe without an external assembler or SDK.
from pathlib import Path
from struct import pack_into

rom = bytearray(65536)
pc = 0
labels, fixups = {}, []


def half(x):
    global pc
    pack_into("<H", rom, pc, x & 0xFFFF)
    pc += 2


def op(opcode, r1, r2):
    half(opcode << 10 | r2 << 5 | (r1 & 31))


def ext(opcode, r1, r2, imm):
    op(opcode, r1, r2)
    half(imm)


def li(r, n):
    ext(0x2F, 0, r, n >> 16)
    ext(0x2C, r, r, n)


def writeh(base, val, disp):
    ext(0x35, base, val, disp)


def mark(name):
    labels[name] = pc


def branch(cond, label):
    fixups.append((pc, cond, label))
    half(0)


# The VIP has an independent left and right framebuffer, column-major 2 bpp.
# Keep its hardware drawing engine off and draw the center band identically in both eyes.
li(1, 0x5F800)
li(2, 2)
writeh(1, 2, 0x22)
li(2, 100)
for d in (0x24, 0x26, 0x28):
    writeh(1, 2, d)
li(2, 0)
writeh(1, 2, 0x2E)
writeh(1, 2, 0x42)
li(3, 16)
li(4, 0)  # Phase
mark("frame")
ext(0x31, 1, 2, 0)
ext(0x2D, 2, 2, 16)
branch(2, "frame")  # BEQ
writeh(1, 3, 4)  # Acknowledge frame-start
li(5, 0)
li(6, 0x10000)
li(7, 384)
op(0, 4, 8)  # first column's phase
mark("column")
ext(0x2D, 8, 9, 4)
branch(2, "bright")
op(0x10, 0, 9)
branch(5, "fill")
mark("bright")
op(0x10, -1, 9)
mark("fill")
for off in range(16, 48, 4):
    ext(0x37, 5, 9, off)
    ext(0x37, 6, 9, off)
ext(0x29, 5, 5, 64)
ext(0x29, 6, 6, 64)
op(0x11, 1, 8)
op(0x11, -1, 7)
branch(10, "column")
op(0x11, 1, 4)
branch(5, "frame")
for at, cond, label in fixups:
    disp = labels[label] - at
    assert -256 <= disp <= 254
    pack_into("<H", rom, at, 0x8000 | (cond << 9) | (disp & 0x1FF))
rom[-0x220:-0x20C] = b"Astra Timing Probe  "
pc = 0xFFF0
li(10, 0x07000000)
op(6, 10, 0)
Path("astra-grid.vb").write_bytes(rom)
