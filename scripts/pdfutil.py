#!/usr/bin/env python3
"""Utilities: render pages, dump text, extract figures as vector PDF / PNG."""
import re
import sys
import json
import pathlib
import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT.parent / "Book-all-in-one.pdf"
BUILD = ROOT / "build"
FIGS = ROOT / "figs"
BUILD.mkdir(exist_ok=True)
FIGS.mkdir(exist_ok=True)

CAP_RE = re.compile(r"^Figure\s+([0-9A-Z]+(?:\.[0-9]+)?):")
HEAD_RE = re.compile(r"^\d+(?:\.\d+)+\.?\s+[A-Z]")


def doc():
    return pymupdf.open(BOOK)


def render(pages, dpi=150, prefix="page"):
    d = doc()
    out = []
    for n in pages:
        p = d[n - 1]
        pix = p.get_pixmap(dpi=dpi)
        fp = BUILD / f"{prefix}_{n:03d}.png"
        pix.save(fp)
        out.append(fp)
    return out


def dump_text(start, end, outfile):
    d = doc()
    chunks = []
    for n in range(start, end + 1):
        chunks.append(f"\n===== PDF PAGE {n} =====\n" + d[n - 1].get_text("text"))
    pathlib.Path(outfile).write_text("\n".join(chunks), encoding="utf-8")
    return outfile


def find_fig_rects(page):
    blocks = [b for b in page.get_text("blocks") if b[3] - b[1] > 0]
    blocks.sort(key=lambda b: (b[1], b[0]))
    text_w = page.rect.width - 144  # text area is 72..523
    results = []
    for bi, b in enumerate(blocks):
        txt = b[4].strip().replace("\n", " ")
        m = CAP_RE.match(txt)
        if not m:
            continue
        cap_top = b[1]
        prev_bottom = 0.0
        for pb in blocks:
            if pb[3] < cap_top - 2:
                wide = (pb[2] - pb[0]) > 0.55 * text_w
                heading = bool(HEAD_RE.match(pb[4].strip()))
                subfig = bool(re.match(r"^\([a-zA-Z]\)", pb[4].strip()))
                if subfig:
                    heading = False
                    wide = False
                if wide or heading:
                    prev_bottom = max(prev_bottom, pb[3])
        band = pymupdf.Rect(0, prev_bottom + 2, page.rect.x1, cap_top - 1)
        pieces = []
        for r in page.cluster_drawings():
            if r.intersects(band) and r.width > 1 and r.height > 1:
                pieces.append(r)
        for img in page.get_images(full=True):
            try:
                for r in page.get_image_rects(img[0]):
                    if r.intersects(band) and r.width > 1 and r.height > 1:
                        pieces.append(r)
            except Exception:
                pass
        if not pieces:
            continue
        u = pymupdf.Rect(pieces[0])
        for r in pieces[1:]:
            u |= r
        u = pymupdf.Rect(u.x0 - 2, u.y0 - 2, u.x1 + 2, cap_top - 2)
        results.append({
            "page": page.number + 1,
            "number": m.group(1),
            "caption": txt,
            "rect": [round(v, 2) for v in u],
        })
    return results


def extract_figures():
    d = doc()
    manifest = []
    for i, page in enumerate(d):
        for fr in find_fig_rects(page):
            num = fr["number"].replace(".", "_")
            name = f"fig_{num}"
            u = pymupdf.Rect(fr["rect"])
            w, h = u.width, u.height
            # vector clip
            out = pymupdf.open()
            pg = out.new_page(width=w, height=h)
            pg.show_pdf_page(pymupdf.Rect(0, 0, w, h), d, i, clip=u)
            try:
                out.subset_fonts()
            except Exception:
                pass
            pdf_path = FIGS / f"{name}.pdf"
            out.save(pdf_path)
            size = pdf_path.stat().st_size
            # fallback raster for very heavy clips
            if size > 2_000_000:
                pix = page.get_pixmap(dpi=300, clip=u)
                png_path = FIGS / f"{name}.png"
                pix.save(png_path)
                pdf_path.unlink()
                fr["file"] = str(png_path.relative_to(ROOT))
                fr["format"] = "png"
            else:
                fr["file"] = str(pdf_path.relative_to(ROOT))
                fr["format"] = "pdf"
            fr["size"] = size
            manifest.append(fr)
    (ROOT / "figures.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    return manifest


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render":
        start, end = int(sys.argv[2]), int(sys.argv[3])
        dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 150
        for p in render(range(start, end + 1), dpi):
            print(p)
    elif cmd == "text":
        print(dump_text(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
    elif cmd == "figs":
        m = extract_figures()
        print(f"extracted {len(m)} figures")
        for f in m:
            print(f["number"], f["page"], f["format"], f.get("size"), f["file"])
