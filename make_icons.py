import os, sys, glob
from PIL import Image, ImageDraw
res = sys.argv[1]
NAVY = (11, 29, 58, 255)

def art(px=1024):
    """Nimbus the cloud, drawn on a transparent px x px canvas (supersampled)."""
    n = 4; W = px * n; k = W / 120.0
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    oy = 12
    def c(cx, cy, r, f): d.ellipse([(cx - r) * k, (cy + oy - r) * k, (cx + r) * k, (cy + oy + r) * k], fill=f)
    def poly(pts, f): d.polygon([(x * k, (y + oy) * k) for x, y in pts], fill=f)
    c(60, 20, 9, (255, 194, 51, 255)); poly([(60, -2), (51, 18), (69, 18)], (255, 194, 51, 255))
    c(60, 22, 5, (255, 138, 31, 255)); poly([(60, 10), (56, 22), (64, 22)], (255, 138, 31, 255))
    w = (255, 255, 255, 255)
    c(38, 64, 22, w); c(64, 52, 27, w); c(88, 65, 20, w)
    d.rounded_rectangle([30 * k, (64 + oy) * k, 96 * k, (86 + oy) * k], radius=11 * k, fill=w)
    ink = (20, 33, 61, 255)
    c(50, 60, 4.5, ink); c(76, 60, 4.5, ink)
    d.arc([54 * k, (62 + oy) * k, 72 * k, (80 + oy) * k], 20, 160, fill=ink, width=int(3.5 * k))
    c(40, 72, 5, (255, 179, 193, 255)); c(86, 72, 5, (255, 179, 193, 255))
    return im.resize((px, px), Image.LANCZOS)

def flame(px):
    n = 4; W = px * n; k = W / 24.0
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([6 * k, 10 * k, 18 * k, 22 * k], fill="white")
    d.polygon([(12 * k, 1 * k), (6.5 * k, 14 * k), (17.5 * k, 14 * k)], fill="white")
    return im.resize((px, px), Image.LANCZOS)

big = art(1024)
dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
os.makedirs(os.path.join(res, "values"), exist_ok=True)
open(os.path.join(res, "values", "ic_launcher_background.xml"), "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0B1D3A</color>\n</resources>\n')
for name, m in dens.items():
    mip = os.path.join(res, "mipmap-" + name); os.makedirs(mip, exist_ok=True)
    fg = int(108 * m); lg = int(48 * m)
    f = Image.new("RGBA", (fg, fg), (0, 0, 0, 0))
    a = big.resize((int(fg * .62), int(fg * .62)), Image.LANCZOS)
    f.paste(a, ((fg - a.width) // 2, (fg - a.height) // 2), a); f.save(os.path.join(mip, "ic_launcher_foreground.png"))
    sq = Image.new("RGBA", (lg, lg), NAVY); b = big.resize((int(lg * .82), int(lg * .82)), Image.LANCZOS)
    sq.paste(b, ((lg - b.width) // 2, (lg - b.height) // 2), b); sq.save(os.path.join(mip, "ic_launcher.png"))
    rd = Image.new("RGBA", (lg, lg), (0, 0, 0, 0)); mask = Image.new("L", (lg * 4, lg * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, lg * 4 - 1, lg * 4 - 1], fill=255); mask = mask.resize((lg, lg), Image.LANCZOS)
    rd.paste(sq, (0, 0), mask); rd.save(os.path.join(mip, "ic_launcher_round.png"))
    dr = os.path.join(res, "drawable-" + name); os.makedirs(dr, exist_ok=True)
    flame(int(24 * m)).save(os.path.join(dr, "ic_stat_icon.png"))
# notification avatar: Nimbus in a round badge, shown at the right of each reminder
for name, m in dens.items():
    sz = int(64 * m)
    badge = Image.new("RGBA", (sz * 4, sz * 4), (0, 0, 0, 0)); ImageDraw.Draw(badge).ellipse([0, 0, sz * 4 - 1, sz * 4 - 1], fill=NAVY)
    inner = big.resize((int(sz * 4 * .8), int(sz * 4 * .8)), Image.LANCZOS)
    badge.paste(inner, ((sz * 4 - inner.width) // 2, (sz * 4 - inner.height) // 2), inner)
    dr = os.path.join(res, "drawable-" + name); os.makedirs(dr, exist_ok=True)
    badge.resize((sz, sz), Image.LANCZOS).save(os.path.join(dr, "nimbus_large.png"))
for p in glob.glob(os.path.join(res, "drawable*", "splash.png")):
    w, h = Image.open(p).size
    s = Image.new("RGBA", (w, h), NAVY); side = int(min(w, h) * .45)
    a = big.resize((side, side), Image.LANCZOS); s.paste(a, ((w - side) // 2, (h - side) // 2), a); s.save(p)
print("icons done")
