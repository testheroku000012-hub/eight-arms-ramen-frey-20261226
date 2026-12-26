#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot: panic in the kitchen, perfection on the counter.

Copies the bundled 1024x1024 picture to /output/entry.png.
"""
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "ramen.png"
DEST = pathlib.Path("/output/entry.png")


def check_picture(path: pathlib.Path) -> None:
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("ramen.png is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError("ramen.png exceeds 1 MiB")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")


def main() -> None:
    check_picture(SOURCE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    check_picture(DEST)


if __name__ == "__main__":
    main()
