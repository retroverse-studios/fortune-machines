"""Cuts the painted machines out of their dark rooms, for the page.

    python3 tools/cut.py

PICKED says which painting of each was chosen. All are cut at the same place, so
the floor runs on from one to the next. It also makes img/card.jpg, the picture
shown when somebody shares a link. Needs Pillow.
"""
import math, os
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICKED = dict(numeron=1, astron=1, arcanon=1, hexon=1, esperon=1, runon=1, sablon=1, bioron=1, **{"sheet-a": 3, "sheet-b": 3, "sheet-c": 3})
BOX = (156, 60, 676, 1150)              # of 832 by 1216
WIDE = (77, 60, 767, 1150)              # the sheets spread more, and cloth does not mind being narrowed


def machine(name):
    im = Image.open(os.path.join(HERE, "art", "raw", f"{name}-{PICKED[name]}.png")).convert("RGB")
    if name.startswith("sheet"):
        return im.crop(WIDE).resize((BOX[2] - BOX[0], BOX[3] - BOX[1]), Image.LANCZOS)
    return (waves(im) if name == "bioron" else im).crop(BOX)


def waves(im):
    """BIORON's screen. The painter could not manage three waves, so these are the real ones: 23, 28 and 33 days, from day 0."""
    a = np.asarray(im).astype(int)
    x0, y0, r = 418, 376, 128
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    far = np.hypot(xx - x0, yy - y0)
    paper = (a.min(2) > 95) & (yy > 425)
    paper = np.asarray(Image.fromarray((paper * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5))) > 0
    dark = (far < r) & (yy < 470) & ~paper
    a[dark] = (np.array([[34, 24, 30]]) * (1.25 - far[dark] / r)[:, None]).astype(int)
    out = Image.fromarray(a.astype("uint8"))
    glow = Image.new("RGB", im.size)
    for days, ink in (23, (255, 60, 70)), (28, (70, 140, 255)), (33, (60, 230, 110)):
        line = [(x0 - 108 + i, y0 - 12 - 46 * math.sin(2 * math.pi * i / 216 * 40 / days)) for i in range(217)]
        one = Image.new("RGB", im.size)
        ImageDraw.Draw(one).line(line, fill=ink, width=6, joint="curve")
        glow = ImageChops.lighter(glow, ImageChops.add(one.filter(ImageFilter.GaussianBlur(1)), one.filter(ImageFilter.GaussianBlur(9))))
    return ImageChops.screen(out, glow)


if __name__ == "__main__":
    img = os.path.join(HERE, "site", "img")
    for n in PICKED:
        machine(n).save(os.path.join(img, n + ".webp"), quality=82, method=6)
    w, h = BOX[2] - BOX[0], BOX[3] - BOX[1]
    row = [machine(n) for n in ("numeron", "astron", "arcanon", "hexon")]
    card = Image.new("RGB", (w * 4, h))
    for i, m in enumerate(row):
        card.paste(m, (w * i, 0))
    k = 1200 / card.width
    card = card.resize((1200, round(h * k)))
    card.crop((0, 0, 1200, 628)).save(os.path.join(img, "card.jpg"), quality=86)
    print(len(PICKED), "cut,", w, "by", h)
