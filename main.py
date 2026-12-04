import os
import sys
import struct
import zlib

MAX_SIZE = 1048576
PNG_SIG = b"\x89PNG\r\n\x1a\n"

def fail(msg):
    sys.stderr.write(f"Error: {msg}\n")
    sys.exit(1)

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(base_dir, "entry.png")
    if not os.path.exists(src_path):
        fail("entry.png not found beside main.py")

    size = os.path.getsize(src_path)
    if size > MAX_SIZE:
        fail(f"entry.png size ({size} bytes) exceeds MAX_SIZE ({MAX_SIZE} bytes)")

    with open(src_path, "rb") as f:
        data = f.read()

    if len(data) < 8 or not data.startswith(PNG_SIG):
        fail("Invalid PNG signature")

    # IEND trailer check
    iend_crc = struct.pack(">I", zlib.crc32(b"IEND") & 0xFFFFFFFF)
    expected_trailer = b"\x00\x00\x00\x00IEND" + iend_crc
    if len(data) < 12 or data[-12:] != expected_trailer:
        fail("Invalid IEND trailer or CRC")

    # Read dimensions from IHDR chunk (bytes 16-24)
    # PNG format: 8-byte sig + 4-byte length ('IHDR') + 4-byte chunk type + 13-byte data + ...
    # Actually, IHDR starts at offset 8 (length=13, type=IHDR), width is at offset 16-20, height at 20-24.
    if len(data) < 24:
        fail("PNG file too short to contain IHDR dimensions")
    width = struct.unpack(">I", data[16:20])[0]
    height = struct.unpack(">I", data[20:24])[0]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    with open(out_path, "wb") as f:
        f.write(data)

    if not os.path.exists(out_path):
        fail("Failed to write entry.png to output directory")

    out_size = os.path.getsize(out_path)
    if out_size != size:
        fail(f"Destination size mismatch: wrote {out_size} bytes, expected {size} bytes")

    print(f"Copied {size} bytes")
    print(f"Dimensions: {width}x{height}")

if __name__ == "__main__":
    main()
