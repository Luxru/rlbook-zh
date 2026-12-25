#!/usr/bin/env python3
"""Convert ../figs/*.{pdf,png} into crisp high-DPI WebP images for web/mobile reading."""
from __future__ import annotations

import concurrent.futures
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC_FIGS = ROOT / "figs"
OUT_FIGS = ROOT / "web" / "src" / "public" / "figs"


def convert_one(src: pathlib.Path) -> tuple[str, int, int]:
    OUT_FIGS.mkdir(parents=True, exist_ok=True)
    stem = src.stem
    out_webp = OUT_FIGS / f"{stem}.webp"

    if src.suffix.lower() == ".pdf":
        with tempfile.TemporaryDirectory() as td:
            tmp_png = pathlib.Path(td) / f"{stem}.png"
            # Render PDF with white background & 4x antialiasing for sharp diagrams in all themes
            subprocess.run(
                [
                    "gs",
                    "-q",
                    "-dNOPAUSE",
                    "-dBATCH",
                    "-dSAFER",
                    "-dUseCropBox",
                    "-sDEVICE=png16m",
                    "-r220",
                    "-dTextAlphaBits=4",
                    "-dGraphicsAlphaBits=4",
                    f"-sOutputFile={tmp_png}",
                    str(src),
                ],
                check=True,
            )
            subprocess.run(
                [
                    "magick",
                    str(tmp_png),
                    "-trim",
                    "+repage",
                    "-bordercolor",
                    "white",
                    "-border",
                    "16x16",
                    "-quality",
                    "90",
                    str(out_webp),
                ],
                check=True,
            )
    else:
        subprocess.run(
            [
                "magick",
                str(src),
                "-background",
                "white",
                "-alpha",
                "remove",
                "-alpha",
                "off",
                "-quality",
                "92",
                str(out_webp),
            ],
            check=True,
        )

    return out_webp.name, src.stat().st_size, out_webp.stat().st_size


def main() -> None:
    if not shutil.which("gs") or not shutil.which("magick"):
        print("Error: requires Ghostscript (gs) and ImageMagick (magick).", file=sys.stderr)
        sys.exit(1)

    sources = sorted(
        p for p in SRC_FIGS.iterdir() if p.suffix.lower() in {".pdf", ".png"}
    )
    print(f"Converting {len(sources)} figures from {SRC_FIGS} -> {OUT_FIGS} ...")
    total_in = 0
    total_out = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for name, sz_in, sz_out in ex.map(convert_one, sources):
            total_in += sz_in
            total_out += sz_out
    print(
        f"Done! {len(sources)} figures converted: "
        f"{total_in / 1024 / 1024:.2f} MB -> {total_out / 1024 / 1024:.2f} MB"
    )


if __name__ == "__main__":
    main()
