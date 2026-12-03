#!/usr/bin/env python3
"""Publish the front-page image for make.fun bounty news-image-20261203.

The entry is a single 1024x1024 JPEG ("The World Today - Thursday,
3 December 2026") stored next to this script as ``entry.png``. This
program does one job: copy that file, byte for byte, into the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable --
but only after proving the file really is the entry it claims to be:

* it starts with the JPEG SOI marker and ends with the EOI marker;
* its size is at most 1 MiB and neither side is larger than 1024 px;
* walking its marker segments finds a valid frame header (SOF) with
  positive width and height;
* one of its COM segments holds, byte for byte, the alt text below
  (1429 characters: the date plus the six verified news stories and
  their sources).

After writing, the output is read back and compared with the source,
and the sha256 of the image is printed together with confirmation
that the alt text was verified. Anything that fails a check aborts
with a ``ValueError`` and a non-zero exit status; nothing is written.

Standard library only. No network, no subprocesses, no timestamps,
no randomness -- the output is identical on every run.
"""

import hashlib
import os
import sys

ALT_TEXT = (
    "Alt text: The World Today - Thursday, 3 December 2026. One image "
    "summing up the day's world news. 1. Australia - Victoria Cross for "
    "Afghan hero: David Hore receives Australia's highest bravery honour "
    "in Canberra for gallantry in Afghanistan on 13 August 2010, running "
    "through enemy fire to a wounded comrade. Sources: AAP, PM.gov.au. "
    "2. India - Upper house votes on delimitation bills: after a 16-hour "
    "debate running past 2 a.m., the Rajya Sabha votes today on bills "
    "tying 33 percent women's reservation to redrawing parliamentary "
    "seats; the Lok Sabha passed them 363-166 on 1 December. Sources: "
    "Reuters, JagranJosh. 3. USA - Nvidia chief faces Senate on chip "
    "controls: CEO Jensen Huang testifies publicly to the Senate Banking "
    "Committee at 10 a.m. ET on export controls and chip smuggling. "
    "Sources: Semafor, U.S. Senate. 4. New Zealand - Lost family of five "
    "found safe in bush: a woman and four children aged 4-9 are found "
    "safe in Te Urewera after two nights lost, winched out by helicopter "
    "about 3:45 p.m.; the two youngest had mild hypothermia. Sources: "
    "RNZ, NZ Herald. 5. Culture - 'Aqua Splash' opens in Miami: "
    "Pantone's Color of the Year 2027 exhibition opens at the Rubell "
    "Museum during Art Basel. Sources: PR Newswire, Pantone. 6. Japan - "
    "Finance chiefs talk yen: Satsuki Katayama and Scott Bessent meet "
    "online at 11 p.m. JST as the yen slides past 160 per dollar, "
    "hitting 161.47 on Wednesday. Sources: Reuters, TV Asahi."
)

MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024

# SOF markers that carry a frame header (baseline / extended / progressive).
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
# Markers with no length field after them.
STANDALONE = {0xD8, 0xD9} | set(range(0xD0, 0xD8))


def _segment(data, pos):
    """Return (marker, payload_start, payload_end) for the segment at pos.

    ``pos`` must point at the 0xFF that starts the marker. Raises
    ValueError on a malformed stream.
    """
    if pos + 1 >= len(data) or data[pos] != 0xFF:
        raise ValueError(f"expected marker at offset {pos}")
    marker = data[pos + 1]
    if marker in STANDALONE:
        return marker, pos + 2, pos + 2
    if pos + 4 > len(data):
        raise ValueError("truncated segment header")
    length = int.from_bytes(data[pos + 2:pos + 4], "big")
    if length < 2 or pos + 2 + length > len(data):
        raise ValueError(f"bad segment length {length} at offset {pos}")
    return marker, pos + 4, pos + 2 + length


def validate_jpeg(data):
    """Check SOI/EOI, size, frame dimensions, and the COM alt text.

    Returns (width, height, alt_chars). Raises ValueError on any failure.
    """
    if len(data) < 4:
        raise ValueError("file too small to be a JPEG")
    if data[:2] != b"\xff\xd8":
        raise ValueError("missing JPEG SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("missing JPEG EOI marker")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")

    width = height = None
    alt_found = False
    pos = 2
    while pos < len(data) - 1:
        marker, start, end = _segment(data, pos)
        if marker == 0xD9:  # EOI
            break
        if marker == 0xDA:  # SOS: entropy-coded scan data follows; the
            # SOF frame header and COM segments all precede it.
            break
        if marker == 0xFE:  # COM
            payload = data[start:end]
            if payload == ALT_TEXT.encode("ascii"):
                alt_found = True
        elif marker in SOF_MARKERS:
            if end - start < 5:
                raise ValueError("short SOF segment")
            height = int.from_bytes(data[start + 1:start + 3], "big")
            width = int.from_bytes(data[start + 3:start + 5], "big")
        pos = end
    if width is None or height is None:
        raise ValueError("no SOF frame header found")
    if width <= 0 or height <= 0:
        raise ValueError(f"invalid dimensions {width}x{height}")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"dimensions {width}x{height} exceed 1024x1024")
    if not alt_found:
        raise ValueError("missing embedded alt text: no COM segment "
                         "matching ALT_TEXT")
    return width, height, len(ALT_TEXT)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(here, "entry.png")
    try:
        with open(src_path, "rb") as f:
            data = f.read()
    except OSError as exc:
        print(f"error: cannot read {src_path}: {exc}", file=sys.stderr)
        return 1
    try:
        width, height, alt_chars = validate_jpeg(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: output differs from source", file=sys.stderr)
        return 1
    sha = hashlib.sha256(data).hexdigest()
    print(f"wrote {out_path}: {width}x{height}, {len(data)} bytes")
    print(f"sha256: {sha}")
    print(f"alt text verified: COM segment, {alt_chars} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
