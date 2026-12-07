# Troca "CHECKS / how it is scored" por "TESTS / how it is tested" nas figuras do harness (sem gerador).
import numpy as np
from PIL import Image, ImageDraw, ImageFont
YAN = "/Users/ghlp/Library/Fonts/YanoneKaffeesatz-VariableFont_wght.ttf"
HEL = "/System/Library/Fonts/Helvetica.ttc"
ORIG = "_gen/orig-checks"

def fit_font(path, text, target_h, bold=False, top_char=None):
    for size in range(10, 120):
        f = ImageFont.truetype(path, size)
        if bold:
            f.set_variation_by_name("Bold")
        b = f.getbbox(text, anchor="ls")
        if -b[1] >= target_h:
            return f
    return f

def patch(name, s=1.0, ox=0.0, oy=0.0):
    im = Image.open(f"{ORIG}/{name}.jpg").convert("RGB"); a = np.array(im)
    M = lambda x, y: (round(x * s + ox), round(y * s + oy))
    T = (685, 854, 790, 890); S = (686, 913, 878, 932)
    tx0, ty0 = M(*T[:2]); tx1, ty1 = M(*T[2:]); sx0, sy0 = M(*S[:2]); sx1, sy1 = M(*S[2:])
    reg = a[ty0:ty1, tx0:tx1].astype(int).sum(2)
    bgp = a[M(672, 905)[1], M(672, 905)[0]]
    if reg.min() > bgp.astype(int).sum() - 40:
        print(name, "sem CHECKS"); return
    def ink(x0, y0, x1, y1):
        r = a[y0:y1, x0:x1].reshape(-1, 3); return tuple(r[r.astype(int).sum(1).argmin()])
    tc, sc = ink(tx0, ty0, tx1, ty1), ink(sx0, sy0, sx1, sy1)
    d = ImageDraw.Draw(im); bg = tuple(int(v) for v in bgp)
    d.rectangle([tx0 - 4, ty0 - 4, tx1 + 6, ty1 + 4], fill=bg)
    d.rectangle([sx0 - 4, sy0 - 4, sx1 + 6, sy1 + 9], fill=bg)
    ft = fit_font(YAN, "TESTS", ty1 - ty0, bold=True)
    d.text((tx0, ty1), "TESTS", font=ft, fill=tc, anchor="ls")
    fs = fit_font(HEL, "how it is tested", sy1 - sy0)
    d.text((sx0, sy1), "how it is tested", font=fs, fill=sc, anchor="ls")
    im.save(f"img/{name}.jpg", quality=92); print(name, "ok", tc, sc, bg)

for n in ["harness-1", "harness-2", "harness-3", "harness-4", "harness-5"]:
    patch(n)
for n in ["study-1", "study-2", "study-3"]:
    patch(n, 0.894, -0.7, 1.4)
