#!/usr/bin/env python3
"""
make_cover.py

Workflow for a LinkedIn cover (1584×396).

stage1:
  - Inputs: assets/meme.png + assets/me.jpeg
  - Attempts character replacement using the API
  - Output: outputs/stage1_replaced.png

stage2_prepare:
  - Input: outputs/stage1_replaced.png
  - Builds canvas and mask deterministically
  - NO AI
  - Outputs:
      outputs/stage2_canvas.png
      outputs/stage2_mask.png

stage2_edit:
  - Input: stage2_canvas.png + stage2_mask.png
  - Calls image edit API
  - Output: outputs/stage2_outpainted.png

finalize:
  - Input: outputs/stage2_outpainted.png
  - Crops center band
  - Pads left and right with solid white
  - Output: assets/cover.png
"""

from __future__ import annotations

import argparse
import base64
import os
import sys
import time
from pathlib import Path
from typing import Tuple

from PIL import Image
from openai import OpenAI


FINAL_W, FINAL_H = 1584, 396

ASSETS_DIR = Path("assets")
DEFAULT_MEME = ASSETS_DIR / "meme.png"
DEFAULT_ME = ASSETS_DIR / "me.jpeg"
DEFAULT_COVER = ASSETS_DIR / "cover.png"
DEFAULT_WORKDIR = Path("outputs")


def log(msg: str) -> None:
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)


def ensure_api_key() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY not set", file=sys.stderr)
        raise SystemExit(2)


def decode_b64(b64_json: str, path: Path) -> None:
    path.write_bytes(base64.b64decode(b64_json))


def parse_size(s: str) -> Tuple[int, int]:
    w, h = s.lower().split("x")
    return int(w), int(h)


def resize_to_height(img: Image.Image, target_h: int) -> Image.Image:
    w, h = img.size
    if h == target_h:
        return img
    new_w = int(round(w * (target_h / h)))
    return img.resize((new_w, target_h), Image.LANCZOS)


def stage1_prompt() -> str:
    return (
        "STRICT IMAGE EDIT. Preserve framing, geometry, colors, "
        "line thickness, desk, monitors, cables, and speech bubble exactly. "
        "Replace ONLY the character with the person from the reference photo. "
        "Same pose and body width. Same cartoon style. "
        "Do not crop, zoom, redraw, or reframe."
    )


def stage2_prompt() -> str:
    return (
        "STRICT OUTPAINT. Edit ONLY transparent mask regions. "
        "Protected areas must remain pixel-identical. "
        "Extend wall subtly. Extend desk briefly then terminate. "
        "No new objects. No zooming. No changes to center band."
    )


def make_canvas_and_mask(
    img: Image.Image,
    canvas_w: int,
    canvas_h: int,
    band_h: int,
    blend_px: int,
) -> tuple[Image.Image, Image.Image]:

    band = resize_to_height(img.convert("RGBA"), band_h)
    bw, bh = band.size

    x0 = (canvas_w - bw) // 2
    y0 = (canvas_h - bh) // 2
    x1, y1 = x0 + bw, y0 + bh

    canvas = Image.new("RGBA", (canvas_w, canvas_h), (255, 255, 255, 255))
    canvas.paste(band, (x0, y0))

    mask = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 255))

    y_edit0 = max(0, y0 - blend_px)
    y_edit1 = min(canvas_h, y1 + blend_px)

    for x in range(0, x0 + blend_px):
        for y in range(y_edit0, y_edit1):
            mask.putpixel((x, y), (0, 0, 0, 0))

    for x in range(x1 - blend_px, canvas_w):
        for y in range(y_edit0, y_edit1):
            mask.putpixel((x, y), (0, 0, 0, 0))

    return canvas, mask


def finalize_cover(
    img: Image.Image,
    band_h: int,
    out_path: Path,
) -> None:
    w, h = img.size
    y0 = (h - band_h) // 2
    band = img.crop((0, y0, w, y0 + band_h))

    if band.size[1] != FINAL_H:
        raise ValueError("Band height mismatch")

    if band.size[0] > FINAL_W:
        raise ValueError("Refusing to rescale content")

    pad = (FINAL_W - band.size[0]) // 2
    final = Image.new("RGB", (FINAL_W, FINAL_H), (255, 255, 255))
    final.paste(band.convert("RGB"), (pad, 0))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    final.save(out_path)
    log(f"Saved final cover {out_path}")


def cmd_stage1(args) -> int:
    ensure_api_key()
    out = Path(args.workdir) / "stage1_replaced.png"
    out.parent.mkdir(parents=True, exist_ok=True)

    client = OpenAI()
    with open(args.meme, "rb") as meme, open(args.me, "rb") as me:
        rsp = client.images.edit(
            model=args.model,
            image=[meme, me],
            prompt=stage1_prompt(),
            size=args.size,
            output_format="png",
        )

    decode_b64(rsp.data[0].b64_json, out)
    log(f"Saved {out}")
    return 0


def cmd_stage2_prepare(args) -> int:
    workdir = Path(args.workdir)
    src = workdir / "stage1_replaced.png"
    if not src.exists():
        raise SystemExit("Run stage1 first")

    img = Image.open(src)
    w, h = parse_size(args.size)
    canvas, mask = make_canvas_and_mask(img, w, h, args.band_h, args.blend_px)

    canvas.save(workdir / "stage2_canvas.png")
    mask.save(workdir / "stage2_mask.png")

    log("Prepared canvas and mask")
    return 0


def cmd_stage2_edit(args) -> int:
    ensure_api_key()
    workdir = Path(args.workdir)

    canvas = workdir / "stage2_canvas.png"
    mask = workdir / "stage2_mask.png"
    out = workdir / "stage2_outpainted.png"

    client = OpenAI()
    with open(canvas, "rb") as c, open(mask, "rb") as m:
        rsp = client.images.edit(
            model=args.model,
            image=c,
            mask=m,
            prompt=stage2_prompt(),
            output_format="png",
        )

    decode_b64(rsp.data[0].b64_json, out)
    log(f"Saved {out}")
    return 0


def cmd_finalize(args) -> int:
    img = Image.open(Path(args.workdir) / args.input).convert("RGBA")
    finalize_cover(img, args.band_h, Path(args.cover))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    s1 = sub.add_parser("stage1")
    s1.add_argument("--meme", default=str(DEFAULT_MEME))
    s1.add_argument("--me", default=str(DEFAULT_ME))
    s1.add_argument("--workdir", default=str(DEFAULT_WORKDIR))
    s1.add_argument("--model", default="gpt-image-1")
    s1.add_argument("--size", default="1536x1024")

    s2p = sub.add_parser("stage2_prepare")
    s2p.add_argument("--workdir", default=str(DEFAULT_WORKDIR))
    s2p.add_argument("--size", default="1536x1024")
    s2p.add_argument("--band_h", type=int, default=396)
    s2p.add_argument("--blend_px", type=int, default=12)

    s2e = sub.add_parser("stage2_edit")
    s2e.add_argument("--workdir", default=str(DEFAULT_WORKDIR))
    s2e.add_argument("--model", default="gpt-image-1")

    sf = sub.add_parser("finalize")
    sf.add_argument("--workdir", default=str(DEFAULT_WORKDIR))
    sf.add_argument("--input", default="stage2_outpainted.png")
    sf.add_argument("--cover", default=str(DEFAULT_COVER))
    sf.add_argument("--band_h", type=int, default=396)

    args = ap.parse_args()

    return {
        "stage1": cmd_stage1,
        "stage2_prepare": cmd_stage2_prepare,
        "stage2_edit": cmd_stage2_edit,
        "finalize": cmd_finalize,
    }[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
