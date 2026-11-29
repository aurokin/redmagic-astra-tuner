#!/usr/bin/env python3
"""Build one family of emulator test fixtures into a separate directory."""

import argparse
import hashlib
import shutil
import struct
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "family", choices=["simple", "gba", "wonderswan", "n64", "psp", "pcecd"]
)
parser.add_argument("--out", type=Path, required=True)
parser.add_argument(
    "--gb-header", type=Path, help="Optional 48-byte logo field from a GB ROM"
)
parser.add_argument(
    "--gba-header", type=Path, help="Optional 156-byte logo field from a GBA ROM"
)
parser.add_argument("--ipl3", type=Path, help="libdragon ipl3_compat.z64")
parser.add_argument("--cube", type=Path, help="cube.elf from Libretro Cube Test.zip")
parser.add_argument("--pce-source", type=Path, help="Pinned oss-pce-cd-bios checkout")
args = parser.parse_args()
out = args.out.resolve()
out.mkdir(parents=True, exist_ok=True)


def run(*command):
    subprocess.run(command, cwd=out, check=True)


def generate(script, *extras):
    run(sys.executable, SRC / script, *extras)


def checked_input(path, expected, name):
    if path is None:
        parser.error(f"{args.family} requires {name}")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        parser.error(f"Unexpected SHA256 for {path}; see README for the tested input")
    return bytearray(data)


def build_mips(family, target, arch, stem, *defines):
    run(
        "clang",
        "-target",
        target,
        f"-march={arch}",
        "-mno-abicalls",
        "-fno-pic",
        "-fomit-frame-pointer",
        "-G0",
        "-O2",
        "-ffreestanding",
        "-fno-builtin",
        *defines,
        "-c",
        SRC / f"{family}.c",
        "-o",
        f"{stem}.o",
    )
    run(
        "ld.lld",
        "-T",
        SRC / f"{family}.ld",
        "--no-check-sections",
        "--build-id=none",
        "-o",
        f"{stem}.elf",
        f"{stem}.o",
    )
    run(
        "llvm-objcopy",
        "--only-section=.text",
        "-O",
        "binary",
        f"{stem}.elf",
        f"{stem}.bin",
    )
    return (out / f"{stem}.bin").read_bytes()


if args.family == "simple":
    extra = ["--gb-header", args.gb_header.resolve()] if args.gb_header else []
    generate("gb_snes.py", *extra)
    for script in ["nes.py", "gamegear.py", "lynx.py", "makevb.py", "neogeo.py"]:
        generate(script)
elif args.family == "wonderswan":
    for mode in (0, 1):
        stem = f"ws{mode}"
        run(
            "llvm-mc",
            "-triple=i386-none-elf",
            "-filetype=obj",
            f"--defsym=COLOR={mode}",
            SRC / "grid16.s",
            "-o",
            f"{stem}.o",
        )
        run(
            "llvm-objcopy",
            "--only-section=.text",
            "-O",
            "binary",
            f"{stem}.o",
            f"{stem}.bin",
        )
    generate("packws.py")
elif args.family == "pcecd":
    if not args.pce_source:
        parser.error("pcecd requires --pce-source")
    loader = args.pce_source.resolve() / "tests/integration"
    run("ca65", loader / "ipl_loader_rom.s", "-D", "IPL_SEL=0", "-o", "loader.o")
    run("ld65", "-C", loader / "ipl_loader_rom.cfg", "-o", "bank0.bin", "loader.o")
    bank = (out / "bank0.bin").read_bytes()
    if len(bank) != 8192:
        raise ValueError("unexpected diagnostic loader size")
    firmware = out / "firmware"
    firmware.mkdir(exist_ok=True)
    (firmware / "syscard3.pce").write_bytes(bank.ljust(262144, b"\xff"))
    shutil.copyfile(args.pce_source / "LICENSE", firmware / "LICENSE")
    run("ca65", SRC / "scroll.s", "-o", "scroll.o")
    run("ld65", "-C", SRC / "payload.cfg", "-o", "scroll.bin", "scroll.o")
    generate("disc.py")
elif args.family == "gba":
    run(
        "clang",
        "--target=arm-none-eabi",
        "-mcpu=arm7tdmi",
        "-marm",
        "-Os",
        "-ffreestanding",
        "-fno-builtin",
        "-c",
        SRC / "gba.c",
        "-o",
        "gba.o",
    )
    run("ld.lld", "-T", SRC / "gba.ld", "-o", "gba.elf", "gba.o")
    run("llvm-objcopy", "-O", "binary", "gba.elf", "gba.bin")
    logo = args.gba_header.read_bytes() if args.gba_header else bytes(156)
    if len(logo) != 156:
        parser.error("The GBA header field must be exactly 156 bytes")
    header = bytearray(192)
    header[:4] = struct.pack("<I", 0xEA00002E)
    header[4:160] = logo
    header[160:172] = b"ASTRASCROLL "
    header[172:178] = b"ASTR00"
    header[178] = 0x96
    header[189] = (-25 - sum(header[160:189])) & 255
    (out / "astra-grid.gba").write_bytes(
        (header + (out / "gba.bin").read_bytes()).ljust(32768, b"\0")
    )
elif args.family == "n64":
    base = checked_input(
        args.ipl3,
        "f522db2e31a701f82597f399e76d55c9487760d015aff9d90176b463ae39a068",
        "--ipl3",
    )
    base[0x3E] = ord("E")
    for stem, filename, title, defines in [
        ("n64", "astra-grid.z64", "Astra Timing Probe", []),
        ("n64_audio", "astra-audio-grid.z64", "Astra Audio Grid", ["-DNATIVE_AI"]),
    ]:
        payload = build_mips("n64", "mips-none-elf", "mips3", stem, *defines)
        base[0x20:0x34] = title.encode("ascii").ljust(20, b" ")
        (out / filename).write_bytes(base + payload.ljust(1048576, b"\0"))
else:  # PSP
    base = checked_input(
        args.cube,
        "15fa6f30d2fdc70a67b1cae646f82e6a4187d473ca4882c4631dc5b3fb43fc1d",
        "--cube",
    )
    payload = build_mips("psp", "mipsel-none-elf", "mips2", "psp")
    replacement = bytes(8) + payload
    if len(replacement) > 1092:
        raise ValueError("PSP probe exceeds the Cube example's main routine")
    base[0x1368 : 0x1368 + len(replacement)] = replacement
    (out / "astra-grid.elf").write_bytes(base)
