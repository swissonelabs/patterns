#!/usr/bin/env python3
"""Regenerate the EF type-icon set from disc-color/ (the colour source discs).
Extraction = pure-white symbol lift. Rock uses a lower threshold (~238 brightness).
Usage:  python extract.py
"""
import glob, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(HERE, "disc-color")
for sub in ("symbol-white", "symbol-black", "symbol-white-512"):
    os.makedirs(os.path.join(HERE, sub), exist_ok=True)

TYPES = [os.path.basename(f)[:-4] for f in sorted(glob.glob(SRC + "/*.png"))]
THR = {t: 245 for t in TYPES}
THR["Rock"] = 232            # Rock symbol is ~238, not pure white

def extract(path, thr):
    a = np.array(Image.open(path).convert("RGBA")).astype(int)
    al, r, g, b = a[..., 3], a[..., 0], a[..., 1], a[..., 2]
    mask = ((r >= thr) & (g >= thr) & (b >= thr) & (al > 150)).astype("uint8") * 255
    return Image.fromarray(mask, "L")

for t in TYPES:
    m = extract(f"{SRC}/{t}.png", THR[t])
    w = Image.new("RGBA", m.size, (255, 255, 255, 0)); w.putalpha(m)
    w.save(f"{HERE}/symbol-white/{t}.png")
    bk = Image.new("RGBA", m.size, (20, 24, 40, 0)); bk.putalpha(m)
    bk.save(f"{HERE}/symbol-black/{t}.png")
    m2 = m.resize((512, 512), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    w2 = Image.new("RGBA", (512, 512), (255, 255, 255, 0)); w2.putalpha(m2)
    w2.save(f"{HERE}/symbol-white-512/{t}.png")
    print(f"  {t:10} thr={THR[t]} cov={(np.asarray(m)>0).mean()*100:4.1f}%")

print(f"regenerated {len(TYPES)} type symbols")
