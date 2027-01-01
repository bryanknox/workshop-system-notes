"""Remove metadata, such as GPS positions, from the JPEG and PNG images in the repo.

Usage, from any folder:

    python scripts/strip-image-metadata.py           Clean the images in the repo
    python scripts/strip-image-metadata.py --check   Change nothing. Exit with 1 if metadata exists
    python scripts/strip-image-metadata.py PATH ...  Use these files, not the full repo

Without a path, the script uses the files that git tracks or can add. It does not see ignored files.
It removes EXIF, GPS, XMP, IPTC, comments, PNG text, and data after the end of the image.
It keeps the color profile. It does not compress the image again, so the pixels do not change.
"""

import argparse
import struct
import subprocess
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
SUPPORTED = {".jpg", ".jpeg", ".png"}
# These formats can contain metadata, but this script cannot clean them.
UNSUPPORTED = {".heic", ".heif", ".avif", ".webp", ".tif", ".tiff", ".gif", ".dng"}

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
# PNG chunks that change how the image looks. All other chunks are metadata.
PNG_KEEP = {b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"gAMA", b"cHRM", b"sRGB", b"iCCP",
            b"cICP", b"sBIT", b"bKGD", b"pHYs", b"acTL", b"fcTL", b"fdAT"}


class ImageError(Exception):
    """The script cannot clean this image safely."""


def exif_orientation(payload):
    """Return the orientation in an EXIF segment. 1 is normal."""
    tiff = payload[6:]
    order = {b"II": "<", b"MM": ">"}.get(tiff[:2])
    if order is None:
        return 1
    try:
        offset = struct.unpack_from(order + "I", tiff, 4)[0]
        count = struct.unpack_from(order + "H", tiff, offset)[0]
        for index in range(count):
            entry = offset + 2 + index * 12
            if struct.unpack_from(order + "H", tiff, entry)[0] == 0x0112:
                return struct.unpack_from(order + "H", tiff, entry + 8)[0]
    except struct.error:
        pass
    return 1


def keep_jpeg_segment(marker, payload):
    if marker == 0xE0:
        return payload.startswith(b"JFIF\0")
    if marker == 0xE2:
        return payload.startswith(b"ICC_PROFILE\0")
    if marker == 0xEE:
        return payload.startswith(b"Adobe")
    return not (0xE0 <= marker <= 0xEF or marker == 0xFE)


def clean_jpeg(data):
    if data[:2] != b"\xff\xd8":
        raise ImageError("not a JPEG file")
    output = bytearray(data[:2])
    position = 2
    while True:
        if position + 2 > len(data) or data[position] != 0xFF:
            raise ImageError("damaged JPEG file")
        marker = data[position + 1]
        if marker == 0xFF:  # Fill byte
            position += 1
            continue
        if marker == 0xD9:  # End of image. Data after it is not part of the image.
            return bytes(output + b"\xff\xd9")
        if position + 4 > len(data):
            raise ImageError("damaged JPEG file")
        end = position + 2 + struct.unpack_from(">H", data, position + 2)[0]
        payload = data[position + 4:end]
        if marker == 0xE1 and payload.startswith(b"Exif\0\0") and exif_orientation(payload) != 1:
            raise ImageError("an EXIF tag rotates this image. Rotate the pixels first, then try again")
        if keep_jpeg_segment(marker, payload):
            output += data[position:end]
        position = end
        if marker == 0xDA:  # Compressed data follows, up to the next marker.
            start = position
            while True:
                position = data.find(b"\xff", position)
                if position < 0 or position + 1 >= len(data):
                    raise ImageError("the JPEG file has no end marker")
                if data[position + 1] == 0 or 0xD0 <= data[position + 1] <= 0xD7:
                    position += 2
                else:
                    break
            output += data[start:position]


def clean_png(data):
    if not data.startswith(PNG_SIGNATURE):
        raise ImageError("not a PNG file")
    output = bytearray(PNG_SIGNATURE)
    position = len(PNG_SIGNATURE)
    while position + 12 <= len(data):
        length, kind = struct.unpack_from(">I4s", data, position)
        end = position + 12 + length
        if end > len(data):
            break
        if kind == b"eXIf" and exif_orientation(b"Exif\0\0" + data[position + 8:end - 4]) != 1:
            raise ImageError("an EXIF tag rotates this image. Rotate the pixels first, then try again")
        if kind in PNG_KEEP:
            output += data[position:end]
        position = end
        if kind == b"IEND":
            return bytes(output)
    raise ImageError("damaged PNG file")


def repo_files():
    result = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=REPO_DIR, capture_output=True, check=True)
    names = result.stdout.decode("utf-8").split("\0")
    return [REPO_DIR / name for name in names if name and (REPO_DIR / name).is_file()]


def main():
    parser = argparse.ArgumentParser(description="Remove metadata from JPEG and PNG images.")
    parser.add_argument("--check", action="store_true",
                        help="change nothing, and exit with 1 if an image has metadata")
    parser.add_argument("paths", nargs="*", type=Path, help="files to use, not the full repo")
    options = parser.parse_args()

    found = errors = images = 0
    for path in options.paths or repo_files():
        suffix = path.suffix.lower()
        if suffix not in SUPPORTED:
            if options.paths or suffix in UNSUPPORTED:
                print(f"ERROR {path}: this script cannot clean this format", file=sys.stderr)
                errors += 1
            continue
        images += 1
        try:
            data = path.read_bytes()
            cleaned = clean_png(data) if suffix == ".png" else clean_jpeg(data)
        except (ImageError, OSError) as error:
            print(f"ERROR {path}: {error}", file=sys.stderr)
            errors += 1
            continue
        if cleaned != data:
            found += 1
            if options.check:
                print(f"HAS METADATA {path}")
            else:
                path.write_bytes(cleaned)
                print(f"CLEANED {path}: {len(data) - len(cleaned)} bytes removed")

    action = "with metadata" if options.check else "cleaned"
    print(f"{images} images examined, {found} {action}, {errors} errors")
    return 1 if errors or (options.check and found) else 0


if __name__ == "__main__":
    sys.exit(main())
