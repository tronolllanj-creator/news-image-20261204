import os
import struct
import sys

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = "entry.png"

    if not os.path.exists(src):
        sys.exit(1)

    size = os.path.getsize(src)
    if size > 1048576:
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)
    dst = os.path.join(output_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    with open(dst, "wb") as f:
        f.write(data)

    # Read PNG dimensions from IHDR chunk
    # PNG signature: 8 bytes, then 4 bytes length, 4 bytes type ('IHDR'), then width/height
    if len(data) >= 24 and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
    else:
        width, height = 0, 0

    print(f"Copied {size} bytes")
    print(f"Dimensions: {width}x{height}")

if __name__ == "__main__":
    main()
