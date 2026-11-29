from pathlib import Path
from struct import pack

# Independent public-domain / CC0 Lynx BLL/BS93 direct-boot RAM program.
# The Lynx LCD reads 80 packed pixel bytes per line. Each pixel stores its
# column mod 8. Once per emulated blanking period we rotate the palette to
# light the next vertical stripe; all other colors remain black.
load = 0x0200


def build(suffix, timer):
    prg = bytearray()
    labs = {}
    fix = []

    def emit(*data):
        prg.extend(data)

    def label(s):
        labs[s] = len(prg)

    def branch(op, s):
        emit(op, 0)
        fix.append((len(prg) - 1, s))

    def write(v, addr):
        emit(0xA9, v, 0x8D, addr & 255, addr >> 8)

    emit(0x78, 0xD8, 0xA2, 0xFF, 0x9A)
    write(0, 0xFD94)
    write(0x30, 0xFD95)
    write(timer, 0xFD00)
    # T2 linked to the horizontal timer; 105 total lines, as in Handy's preset.
    write(104, 0xFD08)
    write(13, 0xFD92)
    emit(0xA2, 15, 0xA9, 0)
    label("clear")
    emit(0x9D, 0xA0, 0xFD, 0x9D, 0xB0, 0xFD, 0xCA)
    branch(0x10, "clear")
    emit(0xA2, 0)
    label("main")
    label("wait_early")
    emit(0xAD, 0x0A, 0xFD, 0xC9, 5)
    branch(0xB0, "wait_early")
    # Turn off the previous palette entry and turn on the next.
    emit(0xA9, 0, 0x9D, 0xA0, 0xFD, 0x9D, 0xB0, 0xFD)
    emit(
        0xE8,
        0x8A,
        0x29,
        7,
        0xAA,
        0xA9,
        0xF,
        0x9D,
        0xA0,
        0xFD,
        0xA9,
        0xFF,
        0x9D,
        0xB0,
        0xFD,
    )
    label("wait_wrap")
    emit(0xAD, 0x0A, 0xFD, 0xC9, 5)
    branch(0x90, "wait_wrap")
    branch(0x80, "main")
    for where, s in fix:
        prg[where] = (labs[s] - (where + 1)) & 255
    out = bytearray(b"\x80\x08" + pack(">H", load + 10) + b"\0\0BS93") + prg
    out.extend(bytes(0x3000 - load - len(out)))
    out.extend(bytes.fromhex("01234567") * (80 * 102 // 4))
    out[4:6] = pack(">H", len(out))
    Path("astra-lynx-" + suffix + ".o").write_bytes(out)


build("75", 126)
build("60", 158)
