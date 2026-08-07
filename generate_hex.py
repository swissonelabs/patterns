#!/usr/bin/env python3
"""Generate EF royal hex-grid wallpapers (TCG card-back pattern) at 3 zoom levels,
using the type-icon symbols as faint per-cell motifs.
  card       = large hexes  (card-back look)
  wallpaper  = medium hexes (phone/desktop)
  website-bg = small hexes  (subtle, sits behind content)
Usage: python generate_hex.py
"""
import glob, os, math, numpy as np
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__))
GLYPHS=[Image.open(f).convert("RGBA") for f in sorted(glob.glob(HERE+"/type-icons/symbol-white-512/*.png"))]
TOP=(34,84,158); BOT=(12,30,72); TINTS=[(46,120,210),(66,146,232),(28,74,140)]

def grad(W,H):
    t=np.linspace(0,1,H)[:,None]
    arr=np.zeros((H,W,3),np.uint8)
    for i in range(3): arr[:,:,i]=(TOP[i]+(BOT[i]-TOP[i])*t).astype(np.uint8)
    return Image.fromarray(arr,"RGB").convert("RGBA")

def render(W,H,R,glyph_alpha,rot,seed=7):
    import random; rnd=random.Random(seed)
    OW,OH=int(W*1.5),int(H*1.5)
    img=grad(OW,OH); d=ImageDraw.Draw(img)
    dx=1.5*R; dy=math.sqrt(3)*R; col=0; x=0; k=0
    gs=int(R*1.1)
    gl=[g.resize((gs,gs),Image.LANCZOS) for g in GLYPHS]
    while x<OW+R:
        yoff=0 if col%2==0 else dy/2; y=0.0+yoff
        while y<OH+R:
            pts=[(x+R*math.cos(math.radians(a)),y+R*math.sin(math.radians(a))) for a in range(0,360,60)]
            d.polygon(pts,fill=rnd.choice(TINTS)+(70,),outline=(150,190,240,55))
            g=gl[k%len(gl)]
            gg=Image.new("RGBA",g.size,(160,196,244,0)); gg.putalpha(g.split()[3].point(lambda v:int(v*glyph_alpha)))
            img.alpha_composite(gg,(int(x-gs/2),int(y-gs/2))); k+=1
            y+=dy
        x+=dx; col+=1
    if rot: img=img.rotate(rot,resample=Image.BICUBIC,center=(OW/2,OH/2))
    l=(OW-W)//2; t=(OH-H)//2
    return img.crop((l,t,l+W,t+H)).convert("RGB")

JOBS={
 "card":       [(R:=95, 0.85, 9.5), [("card-1050x1432.png",1050,1432),("card-phone-1440x3120.png",1440,3120)]],
 "wallpaper":  [(70, 0.7, 9.5),     [("desktop-2560x1440.png",2560,1440),("phone-1170x2532.png",1170,2532)]],
 "website-bg": [(46, 0.5, 9.5),     [("web-1920x1080.png",1920,1080),("web-2560x1440.png",2560,1440)]],
}
for folder,(params,outs) in JOBS.items():
    R,ga,rot=params; os.makedirs(f"{HERE}/hex-wallpaper/{folder}",exist_ok=True)
    for name,W,H in outs:
        render(W,H,R,ga,rot).save(f"{HERE}/hex-wallpaper/{folder}/{name}")
        print(f"  {folder}/{name}  ({W}x{H}, R={R})")
print("hex wallpapers generated")
