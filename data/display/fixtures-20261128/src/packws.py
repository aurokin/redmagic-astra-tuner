import struct
from pathlib import Path as P

for color in range(2):
    data = bytearray([0xFF]) * 131072
    code = P(f"ws{color}.bin").read_bytes()
    data[65536 : 65536 + len(code)] = code
    data[-16:] = b"\xea\0\0\0\xf0\0" + bytes([0xFF, color, 0, 0, 0, 0, 4, 0, 0, 0])
    data[-2:] = struct.pack("<H", sum(data[:-2]) & 65535)
    P("astra-grid." + ("wsc" if color else "ws")).write_bytes(data)
