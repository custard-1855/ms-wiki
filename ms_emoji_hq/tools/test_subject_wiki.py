"""wiki用の実験体画像 (90x120, 縁取りあり, 全員同倍率, 足元揃え)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, ".")
from batch import cut, ROWS

NAMES = ["魔法使い","天文学者","氷結師","呪術師","ウォーロック","魔道学者","召喚師","ビショップ","神秘術師","ドルイド","火焔術師","ソーサラー","錬金術師","学者","魔女","電荷術師","調律者","大魔法使い","考古学者","魔術師","メイジ","戦闘魔法使い","ウォーロード","黒魔法使い","ジャック・オー・ランタン"]
W, H, PAD = 90, 120, 5

img = Image.open("s2.png").convert("RGB")
items = []
for cy, xs in ROWS:
    for cx in xs:
        items.append(cut(img, (cx - 95, cy - 100, cx + 95, cy + 95)))
f = min((W - 2*PAD) / max(c.shape[1] for c, a in items), (H - 2*PAD) / max(c.shape[0] for c, a in items))
print("scale", round(f, 3))

def outline(rgba, px=2, color=(236, 236, 242)):
    a = np.asarray(rgba)[..., 3] > 127
    ring = ndi.binary_dilation(a, ndi.generate_binary_structure(2, 1), iterations=px)
    soft = ndi.gaussian_filter(ring.astype(float), 0.5)
    base = np.zeros((*a.shape, 4)); base[..., :3] = color; base[..., 3] = soft * 255
    return Image.alpha_composite(Image.fromarray(base.astype(np.uint8), "RGBA"), rgba)

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for n, (C, A) in zip(NAMES, items):
    im = Image.fromarray(np.dstack([C, A * 255]).astype(np.uint8), "RGBA")
    im = im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.paste(im, ((W - im.width) // 2, H - PAD - im.height))
    outline(canvas).save(out / f"{n}.n.png")
print(len(items))
