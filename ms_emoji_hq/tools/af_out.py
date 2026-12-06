import json, os
import numpy as np
from PIL import Image
m = json.load(open("af_map_fixed.json"))
m["ms_af_181.png"] = "181.png"
m["ms_af_182.png"] = "182.png"
D = "/Users/takehonshion/dev/ms_wiki/ms_emoji_hq/AF_v2"
for sub in ("transparent", "black_bg", "discord_128"):
    os.makedirs(f"{D}/{sub}", exist_ok=True)

def fit(im, size):
    """縦横比を保って size 角の枠いっぱいに収める (事前乗算で縮拡大し縁の黒にじみを防ぐ)."""
    a = np.asarray(im).astype(np.float32) / 255
    pm = a.copy(); pm[..., :3] *= a[..., 3:4]
    s = size / max(im.size)
    nw, nh = max(1, round(im.width * s)), max(1, round(im.height * s))
    ch = [np.asarray(Image.fromarray(pm[..., c], "F").resize((nw, nh), Image.LANCZOS)) for c in range(4)]
    out = np.stack(ch, -1)
    al = np.clip(out[..., 3:4], 0, 1)
    rgb = np.where(al > 1e-4, out[..., :3] / np.maximum(al, 1e-4), 0)
    res = np.dstack([np.clip(rgb, 0, 1), al]) * 255
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(Image.fromarray(res.astype(np.uint8), "RGBA"), ((size - nw) // 2, (size - nh) // 2))
    return canvas

for o, n in sorted(m.items()):
    im = Image.open(f"af_trim/{n}").convert("RGBA")
    big = fit(im, 512)
    big.save(f"{D}/transparent/{o}")
    Image.alpha_composite(Image.new("RGBA", big.size, (0, 0, 0, 255)), big).convert("RGB").save(f"{D}/black_bg/{o}")
    fit(im, 128).save(f"{D}/discord_128/{o}")
print(len(m))
