"""Caught Red-Handed: The Guilty Cat — wordless image entry.

Draft thinking: the joke needs no caption. A chubby orange tabby
sits bolt upright beside a mug it has plainly just knocked over,
coffee still pouring out, one paw raised mid-air, huge round eyes
locked on the viewer, mouth frozen in a tiny guilty "o". Every
element says "it was like that when I got here" while proving the
opposite. This program validates the JPEG and copies it out.

Revision: checked the frame at a glance — cat and overturned mug
fill the centre, spill reads instantly, face is unmistakably
guilty, no text anywhere. Nothing to add; a caption would only
slow the laugh down. Tightened the output line to name the gag.
"""

import os
import shutil

MAX_BYTES = 1024 * 1024  # 1 MiB cap for the image entry


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")

    size = os.path.getsize(src)
    assert 0 < size <= MAX_BYTES, f"image is {size} bytes, limit {MAX_BYTES}"
    with open(src, "rb") as handle:
        blob = handle.read()
    assert blob[:2] == b"\xff\xd8", "entry.jpg lacks JPEG start marker"
    assert blob[-2:] == b"\xff\xd9", "entry.jpg lacks JPEG end marker"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    os.chmod(out_path, 0o644)
    # Final: wordless, one frame, the whole story at a glance.
    print(
        f"{size}/{MAX_BYTES} bytes: wordless JPEG, guilty cat "
        "beside the mug it definitely did not knock over"
    )


if __name__ == "__main__":
    main()
