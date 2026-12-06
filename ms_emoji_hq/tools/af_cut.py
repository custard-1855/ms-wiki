import glob, os, sys
import numpy as np
from PIL import Image
os.makedirs("af_trim", exist_ok=True)
K = 0.30  # この明るさ以上は不透明。暗い画素は黒との合成で元の見た目になる半透明にする
info = []
for p in sorted(glob.glob("af_icon/*.png"))[:182]:
    im = np.asarray(Image.open(p).convert("RGB").crop((90, 70, 860, 590))).astype(float) / 255
    mx = im.max(axis=2)
    mask = mx > 0.06                       # パネルの黒 (ほぼ0) より明るい画素
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    a = np.clip(mx / K, 0, 1)
    c = np.where(a[..., None] > 0, im / np.maximum(a[..., None], 1e-6), 0)
    c = np.clip(c, 0, 1)
    rgba = np.dstack([c, a]) * 255
    Image.fromarray(rgba.astype(np.uint8), "RGBA").crop((x0, y0, x1, y1)).save(f"af_trim/{os.path.basename(p)}")
    info.append((os.path.basename(p), x1 - x0, y1 - y0, x0, y0, x1, y1))
w = [i[1] for i in info]; h = [i[2] for i in info]
print("w", min(w), max(w), "h", min(h), max(h))
edge = [i for i in info if i[3] <= 1 or i[4] <= 1 or i[5] >= 769 or i[6] >= 519]
print("touch edge:", [e[0] for e in edge])
