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


from PIL import ImageFilter, ImageChops
S = 1024
GOLD = (255, 196, 40, 255)

def sky(px):
    """Bright blue radial background, light high in the frame."""
    g = Image.radial_gradient("L").resize((S, S), Image.LANCZOS)
    g = ImageChops.offset(g, 0, -int(S * .3)).point(lambda v: min(255, int(v * 1.15)))
    im = Image.composite(Image.new("RGB", (S, S), (14, 40, 120)), Image.new("RGB", (S, S), (70, 160, 255)), g)
    return im.convert("RGBA").resize((px, px), Image.LANCZOS)

def _ss(fn):
    n = 3; l = Image.new("RGBA", (S * n, S * n), (0, 0, 0, 0)); fn(ImageDraw.Draw(l), n)
    return l.resize((S, S), Image.LANCZOS)

def _shadow(l, dy, blur, a):
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); sh.paste((4, 10, 40, a), (0, 0), l.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0)); out.paste(sh, (0, dy), sh); out.alpha_composite(l); return out

def _cloud(d, n):
    k = 7.8 * n; X = 122 * n; Y = 190 * n; w = (255, 255, 255, 255)
    def c(cx, cy, r): d.ellipse([X + (cx - r) * k, Y + (cy - r) * k, X + (cx + r) * k, Y + (cy + r) * k], fill=w)
    c(24, 58, 20); c(50, 42, 27); c(76, 58, 20)
    d.rounded_rectangle([X + 10 * k, Y + 50 * k, X + 90 * k, Y + 78 * k], radius=14 * k, fill=w)

def _bolt(d, n):
    d.polygon([(560*n, 360*n), (380*n, 640*n), (500*n, 640*n), (450*n, 880*n), (670*n, 560*n), (545*n, 560*n), (610*n, 360*n)], fill=GOLD)

# cloud plus bolt on a transparent canvas, S x S
HERO = _shadow(_ss(_cloud), 16, 18, 100)
HERO.alpha_composite(_shadow(_ss(_bolt), 10, 12, 110))

def hero(px, scale):
    a = HERO.resize((int(px * scale), int(px * scale)), Image.LANCZOS)
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0)); out.paste(a, ((px - a.width) // 2, (px - a.height) // 2), a); return out

def icon(px, scale=1.0):
    im = sky(px); im.alpha_composite(hero(px, scale)); return im

big = art(1024)
dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
os.makedirs(os.path.join(res, "values"), exist_ok=True)
open(os.path.join(res, "values", "ic_launcher_background.xml"), "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0B1D3A</color>\n</resources>\n')
for name, m in dens.items():
    mip = os.path.join(res, "mipmap-" + name); os.makedirs(mip, exist_ok=True)
    fg = int(108 * m); lg = int(48 * m)
    f = icon(fg, .64); f.save(os.path.join(mip, "ic_launcher_foreground.png"))
    sq = icon(lg, .92); sq.save(os.path.join(mip, "ic_launcher.png"))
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
    a = hero(side, 1.0); s.paste(a, ((w - side) // 2, (h - side) // 2), a); s.save(p)
print("icons done")
