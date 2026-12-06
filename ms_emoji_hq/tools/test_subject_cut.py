"""一覧スクショから実験体を一括で切り抜く (縁取りなし/あり).

使い方: uv run --with pillow --with numpy --with scipy batch.py SRC OUTDIR
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROWS = [  # (中心y, [中心x...]) 一覧のグリッド (1080x2412 のスクショ)
    (400, [236, 439, 642, 845]),
    (660, [135, 338, 540, 743, 946]),
    (915, [236, 439, 642, 845]),
    (1180, [135, 338, 540, 743, 946]),
    (1440, [236, 439, 642, 845]),
    (1700, [338, 540, 743]),
]


def cut(img, box):
    im = np.asarray(img.crop(box)).astype(float)
    h, w, _ = im.shape
    ring = np.concatenate([im[0], im[:, 0], im[:, -1]])
    bg = np.median(ring, axis=0)
    core = np.linalg.norm(im - bg, axis=2) > 70
    # 選択中の個体は足元の影が白く、背景との差が大きいので除く
    yy = np.arange(h)[:, None]
    core &= ~((yy > h * 0.78) & (im.min(axis=2) > 200))
    core = ndi.binary_fill_holes(core)
    lab, n = ndi.label(core)
    if n:  # 浮遊する飾りも残す: 極小のゴミだけ除く
        sizes = ndi.sum(core, lab, range(1, n + 1))
        keep = [i + 1 for i, s in enumerate(sizes) if s >= 12]
        core = np.isin(lab, keep)
    inner = ndi.binary_erosion(core, iterations=2)
    outer = ~ndi.binary_dilation(core, iterations=3)

    def nearest(mask):
        idx = ndi.distance_transform_edt(~mask, return_indices=True)[1]
        return im[idx[0], idx[1]]

    K, B = nearest(inner), nearest(outer)
    d = K - B
    a = np.einsum("ijk,ijk->ij", im - B, d) / np.maximum(np.einsum("ijk,ijk->ij", d, d), 1e-6)
    alpha = np.where(inner, 1.0, np.where(outer, 0.0, np.clip(a, 0, 1)))
    rgb = np.where(inner[..., None], im, K)

    S = 4.0  # 先に大きく補間してからアルファを急峻にする
    nw, nh = round(w * S), round(h * S)
    pm = np.dstack([rgb * alpha[..., None], alpha])
    big = np.stack([np.asarray(Image.fromarray(pm[..., c].astype(np.float32), "F")
                               .resize((nw, nh), Image.BICUBIC)) for c in range(4)], -1)
    A = np.clip((np.clip(big[..., 3], 0, 1) - 0.35) / 0.3, 0, 1)
    A = A * A * (3 - 2 * A)
    C = np.clip(big[..., :3] / np.maximum(big[..., 3:4], 1e-3), 0, 255)
    ys, xs = np.where(A > 0.02)
    sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    return C[sl], A[sl]


def place(C, A, size=512, margin=56):
    """縦横比を保って size の中央に置く (全員同じ倍率ではなく、枠に収める)."""
    arr = Image.fromarray(np.dstack([C, A * 255]).astype(np.uint8), "RGBA")
    f = (size - 2 * margin) / max(arr.size)
    arr = arr.resize((max(1, round(arr.width * f)), max(1, round(arr.height * f))), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(arr, ((size - arr.width) // 2, (size - arr.height) // 2))
    return out


def outline(img, px=6, color=(236, 236, 242)):
    a = np.asarray(img)[..., 3] > 127
    st = ndi.generate_binary_structure(2, 1)
    ring = ndi.binary_dilation(a, st, iterations=px)
    soft = ndi.gaussian_filter(ring.astype(float), 1.0)
    base = np.zeros((*a.shape, 4))
    base[..., :3] = color
    base[..., 3] = soft * 255
    base = Image.fromarray(base.astype(np.uint8), "RGBA")
    return Image.alpha_composite(base, img)


if __name__ == "__main__":
    src, outdir = sys.argv[1], Path(sys.argv[2])
    (outdir / "plain").mkdir(parents=True, exist_ok=True)
    (outdir / "outline").mkdir(parents=True, exist_ok=True)
    img = Image.open(src).convert("RGB")
    n = 0
    for cy, xs in ROWS:
        for cx in xs:
            n += 1
            C, A = cut(img, (cx - 95, cy - 100, cx + 95, cy + 95))
            p = place(C, A)
            p.save(outdir / "plain" / f"{n:02d}.png")
            outline(p).save(outdir / "outline" / f"{n:02d}.png")
    print(n, "体 ->", outdir)
