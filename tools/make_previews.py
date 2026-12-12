#!/usr/bin/env python3
"""Regenerate the README assets (banner.png, preview.png, demo.gif) headlessly.

    python3 tools/make_previews.py

Needs numpy + Pillow. Uses voidbloom's built-in demo track, so no audio device
is required. The palette used here is the Violet Moon theme from the README;
in a real terminal the colors come from your own theme.
"""
import importlib.machinery
import importlib.util
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
loader = importlib.machinery.SourceFileLoader("voidbloom", os.path.join(ROOT, "voidbloom"))
spec = importlib.util.spec_from_loader("voidbloom", loader)
vb = importlib.util.module_from_spec(spec)
loader.exec_module(vb)

OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)
BG = (7, 4, 12)
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def run_mode(mode_cls, W, H, warm, keep, fps=30, step=2):
    """Yield intensity grids: simulate `warm` seconds silently, then record."""
    ring = vb.Ring()
    A = vb.Analyzer(ring)
    cv = vb.Canvas(W, H)
    mode = mode_cls(W, H)
    pos, t, dt = 0, 0.0, 1.0 / fps
    total = int((warm + keep) * fps)
    for i in range(total):
        n = int(dt * vb.RATE)
        ring.push(vb.demo_synth(pos, n))
        pos += n
        t += dt
        A.update(dt, t)
        cv.fade(mode.decay, dt)
        mode.draw(cv, A, dt, t)
        cv.a = np.minimum(cv.a, 1.0)
        if i >= int(warm * fps) and (i % step == 0):
            yield cv.a.copy()


def banner():
    W, H, S = 256, 64, 5
    r = vb.Renderer("palette")
    g = None
    for g in run_mode(vb.Aurora, W, H, 6.2, 0.1, step=1):
        pass
    img = Image.fromarray(r.to_rgb(g)).resize((W * S, H * S), Image.NEAREST).convert("RGB")
    # darken toward the bottom so the title stays readable
    shade = Image.new("RGB", img.size, BG)
    mask = Image.linear_gradient("L").resize(img.size).point(lambda p: int(p * 0.55))
    img = Image.composite(shade, img, mask)
    title, sub = "V O I D B L O O M", "audio-reactive particle visualizer for your terminal"
    f1, f2 = font(FONT_BOLD, 78), font(FONT_REG, 24)
    glow = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(glow)
    w1 = d.textlength(title, font=f1)
    x1, y1 = (img.width - w1) / 2, 118
    d.text((x1, y1), title, font=f1, fill=(192, 112, 240))
    glow = glow.filter(ImageFilter.GaussianBlur(14))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L").point(lambda p: min(255, p * 3))), 0.9)
    d = ImageDraw.Draw(img)
    d.text((x1, y1), title, font=f1, fill=(245, 230, 255))
    w2 = d.textlength(sub, font=f2)
    d.text(((img.width - w2) / 2, y1 + 104), sub, font=f2, fill=(183, 154, 208))
    img.save(os.path.join(OUT, "banner.png"), optimize=True)


def sheet():
    W, H, S = 132, 84, 4
    r = vb.Renderer("palette")
    tiles = []
    for cls, secs in zip(vb.MODES, (7.3, 7.9, 8.4, 7.6, 9.1, 7.4, 8.8, 8.2, 8.6)):
        g = None
        for g in run_mode(cls, W, H, secs, 0.1, step=1):
            pass
        im = Image.fromarray(r.to_rgb(g)).resize((W * S, H * S), Image.NEAREST)
        ImageDraw.Draw(im).text((10, 8), cls.name, font=font(FONT_BOLD, 15), fill=(200, 180, 235))
        tiles.append(im)
    cols, rows, pad = 3, 3, 8
    out = Image.new("RGB", (cols * W * S + (cols + 1) * pad, rows * H * S + (rows + 1) * pad), BG)
    for i, im in enumerate(tiles):
        out.paste(im, (pad + (i % cols) * (W * S + pad), pad + (i // cols) * (H * S + pad)))
    out.save(os.path.join(OUT, "preview.png"), optimize=True)


def gif(seconds_each=2.4, fps=15):
    """One looping GIF cycling through all nine effects, exact-palette (tiny)."""
    W, H, S = 120, 72, 3
    r = vb.Renderer("palette")
    pal = [BG] + r.rgb
    flat = [c for rgb in pal for c in rgb] + [0] * (768 - 3 * len(pal))
    label_idx = len(pal) - 1
    lab = font(FONT_BOLD, 13)
    frames = []
    for cls in vb.MODES:
        for g in run_mode(cls, W, H, 4.0, seconds_each, step=2):
            q = r.quantize(g).astype(np.uint8)
            im = Image.fromarray(q, "P")
            im.putpalette(flat)
            im = im.resize((W * S, H * S), Image.NEAREST)
            ImageDraw.Draw(im).text((10, 8), cls.name, font=lab, fill=label_idx)
            frames.append(im)
    frames[0].save(os.path.join(OUT, "demo.gif"), save_all=True, append_images=frames[1:],
                   duration=int(1000 / fps), loop=0, optimize=True, disposal=1)


if __name__ == "__main__":
    which = sys.argv[1:] or ["banner", "sheet", "gif"]
    for name in which:
        print("rendering", name, "...")
        {"banner": banner, "sheet": sheet, "gif": gif}[name]()
    print("done ->", OUT)
