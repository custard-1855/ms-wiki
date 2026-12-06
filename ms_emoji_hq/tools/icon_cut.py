"""詳細画面のスクショからアイコン(楕円の枠つき)を透過PNGで切り出す.
使い方: icon.py SRC_DIR OUT_DIR BOX(x0,y0,x1,y1)
"""
import sys, glob, os
import numpy as np
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3].split(","))
os.makedirs(out, exist_ok=True)
for p in sorted(glob.glob(f"{src}/*.png")):
    im = np.asarray(Image.open(p).convert("RGB").crop((x0, y0, x1, y1))).astype(float)
    ring = im.min(axis=2) > 150            # 枠は白〜クリーム色
    ys, xs = np.where(ring)
    bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
    rx, ry = (bx1 - bx0) / 2 + 1, (by1 - by0) / 2 + 1
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    a = np.clip((1.02 - r) / 0.03, 0, 1)     # 枠の外側だけ透明にする
    rgba = np.dstack([im, a * 255]).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").crop((int(bx0) - 2, int(by0) - 2, int(bx1) + 3, int(by1) + 3)).save(f"{out}/{os.path.basename(p)}")
    print(os.path.basename(p), int(bx1 - bx0 + 1), int(by1 - by0 + 1), end=" | ")
