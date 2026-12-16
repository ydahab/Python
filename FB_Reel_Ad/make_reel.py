#!/usr/bin/env python3
"""Facebook Reel ad (1080x1920, 30 fps) for the Arab Academy (Aswan) exam-prep camp. Motion graphics + synthesized music.
Run:  PYTHONPATH=/tmp/pilx python3 make_reel.py [preview]    ->  Reel_Ad_Training_Camp.mp4"""
import math, random, subprocess, sys
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = Path(__file__).resolve().parent; A = HERE / "assets"; B = HERE / "build"; B.mkdir(exist_ok=True)
W, H, FPS, TOTAL = 1080, 1920, 30, 30.0
CUTS = [0.0, 3.0, 6.0, 10.5, 16.0, 22.0, 26.0, TOTAL]
LAL, TAJ = str(A / "Lalezar-Regular.ttf"), str(A / "Tajawal-Bold.ttf")
GOLD, YEL, WHITE, RED, NAVY, CYAN = (255, 214, 10), (255, 232, 70), (255, 255, 255), (230, 30, 40), (12, 20, 60), (60, 200, 255)

_fc = {}
def F(path, size):
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(p): return 1 - (1 - clamp(p)) ** 3
def ease_back(p, s=1.9): p = clamp(p); return 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2
def ease_io(p): p = clamp(p); return p * p * (3 - 2 * p)

_tc = {}
def text(s, path, size, fill=WHITE, stroke=0, sfill=(0, 0, 0), shadow=True):
    k = (s, path, size, fill, stroke, sfill, shadow)
    if k in _tc: return _tc[k]
    f = F(path, size); l, t, r, b = f.getbbox(s, stroke_width=stroke); pad = 24 + stroke
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l + 4, pad - t + 10), s, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d.text((pad - l, pad - t), s, font=f, fill=fill + (255,), stroke_width=stroke, stroke_fill=sfill + (255,))
    _tc[k] = im; return im

def put(base, im, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.01 or scale <= 0.01: return
    if scale != 1.0: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    m = im.split()[3]
    if alpha < 1: m = m.point(lambda v: int(v * alpha))
    base.paste(im.convert("RGB"), (int(cx - im.width / 2), int(cy - im.height / 2)), m)

def pop(t, t0, d=0.45): p = (t - t0) / d; return (ease_back(p), clamp(p * 4)) if p > 0 else (0, 0)
def shake(t, amp=8, f=38): return (math.sin(t * f) * amp, math.cos(t * f * 1.3) * amp)
def tinted(c, a): return tuple(int(c[i] * a) for i in range(3))

# ---------------- cached art ----------------
def gradient(top, mid, bot):
    col = Image.new("RGB", (1, 256))
    for y in range(256):
        u = y / 255; a, b, v = (top, mid, u * 2) if u < .5 else (mid, bot, (u - .5) * 2)
        col.putpixel((0, y), tuple(int(a[i] + (b[i] - a[i]) * v) for i in range(3)))
    return col.resize((W, H), Image.BILINEAR)
BG = {"dark": gradient((20, 4, 14), (120, 8, 22), (14, 8, 40)), "red": gradient((90, 6, 20), (190, 20, 30), (20, 12, 70)), "blue": gradient((12, 18, 70), (150, 20, 40), (24, 8, 60))}
def vignette():
    m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
    for i in range(40): d.ellipse([-i * 3 - 40 + i * 2, -200 + i * 6, W // 4 + 40 - i * 2 + i * 3, H // 4 + 200 - i * 6], fill=0)
    m = Image.new("L", (W // 4, H // 4), 255); d = ImageDraw.Draw(m)
    for i in range(30): d.rectangle([i * 2, i * 3, W // 4 - i * 2, H // 4 - i * 3], outline=int(255 - 130 * (1 - i / 30)), width=2)
    m = m.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BICUBIC)
    return m
VIG = vignette()

def rays(t, c=(255, 200, 60), n=14, alpha=34, cy=H // 2, speed=0.25):
    im = Image.new("RGBA", (W // 2, H // 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy2 = W // 4, cy // 2; R = 1400
    for i in range(n):
        a0 = t * speed + i * 2 * math.pi / n; a1 = a0 + math.pi / n * 0.8
        d.polygon([(cx, cy2), (cx + R * math.cos(a0), cy2 + R * math.sin(a0)), (cx + R * math.cos(a1), cy2 + R * math.sin(a1))], fill=c + (alpha,))
    return im.resize((W, H), Image.BILINEAR)
def glow(c, r, a=170):
    im = Image.new("RGBA", (r * 2, r * 2), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse([r * .3, r * .3, r * 1.7, r * 1.7], fill=c + (a,)); return im.filter(ImageFilter.GaussianBlur(r * .28))
GLOWS = {}
def glw(c, r, a=170):
    k = (c, r, a)
    if k not in GLOWS: GLOWS[k] = glow(c, r, a)
    return GLOWS[k]
rnd = random.Random(5); SPARK = [(rnd.random(), rnd.random(), rnd.uniform(.4, 1.6), rnd.uniform(3, 9)) for _ in range(70)]
def sparks(base, t, mul=1.0):
    d = ImageDraw.Draw(base, "RGBA")
    for (x, y0, sp, r) in SPARK:
        y = (y0 - t * 0.07 * sp) % 1.0; xx = (x + 0.02 * math.sin(t * sp + x * 9)) % 1.0; tw = 0.5 + 0.5 * math.sin(t * 5 * sp + y0 * 30)
        rr = r * (0.6 + 0.6 * tw) * mul; a = int(200 * tw)
        d.ellipse([xx * W - rr, y * H - rr, xx * W + rr, y * H + rr], fill=(255, 220, 90, a))
def star(c, r):
    im = Image.new("RGBA", (r * 2 + 4, r * 2 + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = []
    for i in range(8): a = i * math.pi / 4 - math.pi / 2; rr = r if i % 2 == 0 else r * .28; pts.append((r + 2 + rr * math.cos(a), r + 2 + rr * math.sin(a)))
    d.polygon(pts, fill=c + (255,)); return im

SC = 3
def icon(draw_fn, w, h):
    im = Image.new("RGBA", (w * SC, h * SC), (0, 0, 0, 0)); d = ImageDraw.Draw(im); draw_fn(d, w * SC, h * SC)
    return im.resize((w, h), Image.LANCZOS)
def ic_megaphone(d, w, h):
    d.polygon([(w * .12, h * .38), (w * .52, h * .38), (w * .86, h * .12), (w * .86, h * .88), (w * .52, h * .62), (w * .12, h * .62)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([w * .18, h * .6, w * .36, h * .92], w * .04, fill=(255, 255, 255, 255))
    d.polygon([(w * .86, h * .12), (w * .98, h * .2), (w * .98, h * .8), (w * .86, h * .88)], fill=(255, 214, 10, 255))
    for k, a in enumerate((-.12, 0, .12)): d.line([(w * .02, h * .5 + a * h * 1.2), (w * (.0 + .06 * (k % 2)), h * .5 + a * h * 1.7)], fill=(255, 214, 10, 255), width=int(h * .05))
def ic_pin(d, w, h):
    d.ellipse([w * .12, h * .05, w * .88, h * .62], fill=(255, 70, 60, 255)); d.polygon([(w * .2, h * .46), (w * .8, h * .46), (w * .5, h * .98)], fill=(255, 70, 60, 255)); d.ellipse([w * .34, h * .2, w * .66, h * .44], fill=(255, 255, 255, 255))
def ic_globe(d, w, h):
    d.ellipse([w * .08, h * .08, w * .92, h * .92], outline=(255, 255, 255, 255), width=int(w * .06)); d.ellipse([w * .32, h * .08, w * .68, h * .92], outline=(255, 255, 255, 255), width=int(w * .045))
    d.line([(w * .08, h * .5), (w * .92, h * .5)], fill=(255, 255, 255, 255), width=int(w * .045)); d.arc([w * .08, h * .22, w * .92, h * .78], 0, 180, fill=(255, 255, 255, 255), width=int(w * .04)); d.arc([w * .08, h * .22, w * .92, h * .78], 180, 360, fill=(255, 255, 255, 255), width=int(w * .04))
def ic_check(d, w, h): d.line([(w * .15, h * .55), (w * .4, h * .8), (w * .86, h * .2)], fill=(255, 255, 255, 255), width=int(w * .16), joint="curve")
def ic_chip(d, w, h):
    d.rounded_rectangle([w * .2, h * .2, w * .8, h * .8], w * .08, fill=(20, 30, 80, 255), outline=(60, 200, 255, 255), width=int(w * .04))
    for i in range(4):
        o = w * (.3 + i * .13); d.line([(o, h * .06), (o, h * .2)], fill=(60, 200, 255, 255), width=int(w * .035)); d.line([(o, h * .8), (o, h * .94)], fill=(60, 200, 255, 255), width=int(w * .035))
        d.line([(w * .06, o), (w * .2, o)], fill=(60, 200, 255, 255), width=int(w * .035)); d.line([(w * .8, o), (w * .94, o)], fill=(60, 200, 255, 255), width=int(w * .035))
ICON = {}
def ico(name, fn, w, h):
    if name not in ICON: ICON[name] = icon(fn, w, h)
    return ICON[name]

def load(name, w, mask=None, ring=None):
    im = Image.open(A / name).convert("RGB"); h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2)).convert("RGBA")
    m = Image.new("L", im.size, 0)
    if mask == "round": ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=255)
    elif mask == "circle": ImageDraw.Draw(m).ellipse([0, 0, w - 1, h - 1], fill=255)
    else: m = Image.new("L", im.size, 255)
    im.putalpha(m)
    if ring:
        pad = 14; out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
        if mask == "circle": d.ellipse([0, 0, w + 2 * pad - 1, h + 2 * pad - 1], fill=ring + (255,))
        else: d.rounded_rectangle([0, 0, w + 2 * pad - 1, h + 2 * pad - 1], 52, fill=ring + (255,))
        out.alpha_composite(im, (pad, pad)); return out
    return im
ART = {}
def art(name, *a, **k):
    key = (name, a, tuple(sorted(k.items())))
    if key not in ART: ART[key] = load(name, *a, **k)
    return ART[key]

def pill(w, h, c, outline=None, r=None):
    im = Image.new("RGBA", (w + 20, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([10, 24, w + 10, h + 24], r or h // 2, fill=(0, 0, 0, 160)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).rounded_rectangle([10, 10, w + 10, h + 10], r or h // 2, fill=c + (255,), outline=(outline + (255,)) if outline else None, width=5); return im
PILL = {}
def pl(w, h, c, outline=None, r=None):
    k = (w, h, c, outline, r)
    if k not in PILL: PILL[k] = pill(*k)
    return PILL[k]
def shine(base, box, t, speed=1.2, t0=0):
    x0, y0, x1, y1 = box; u = ((t - t0) * speed) % 2.0
    if u > 1: return
    x = x0 + (x1 - x0 + 160) * u - 80; sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.polygon([(x, y0), (x + 70, y0), (x + 10, y1), (x - 60, y1)], fill=(255, 255, 255, 120)); mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).rounded_rectangle(list(box), (y1 - y0) // 2, fill=255)
    sh.putalpha(ImageChops.multiply(sh.split()[3], mask)); base.paste(sh.convert("RGB"), (0, 0), sh.split()[3])

def background(t, scene_t, kind="red", rays_on=True, rc=(255, 200, 60), rcy=H // 2, pulse=0.0):
    base = BG[kind].copy()
    if pulse: base = Image.blend(base, Image.new("RGB", (W, H), (255, 40, 40)), pulse * 0.12)
    if rays_on: r = rays(t, rc, cy=rcy); base.paste(r.convert("RGB"), (0, 0), r.split()[3])
    for (c, r, ax, ay, sp) in [((255, 120, 40), 700, .2, .25, .4), ((60, 140, 255), 760, .85, .78, .3), ((255, 60, 90), 600, .5, .55, .5)]:
        g = glw(c, r, 110); put(base, g, W * ax + 120 * math.sin(t * sp), H * ay + 90 * math.cos(t * sp * 1.3), 1.0, 0.55)
    sparks(base, t); return base

# ---------------- scenes ----------------
def block(lines, path, size, fill, stroke=0, sfill=(0, 0, 0), gap=1.05):
    ims = [text(s, path, size, f, stroke, sfill) for s, f in lines]; return ims
def stack(base, items, cy, t, t0, step=0.25, anim=True, shake_amp=0, dy=0):
    """items: list of (img, extra_scale). Stacked vertically centered at cy with pop animation."""
    hs = [im.height * k for im, k in items]; tot = sum(hs) * 0.88; y = cy - tot / 2
    for i, (im, k) in enumerate(items):
        h = im.height * k * 0.88; sc, al = pop(t, t0 + i * step) if anim else (1, 1); sx, sy = shake(t, shake_amp) if shake_amp else (0, 0)
        put(base, im, W / 2 + sx, y + h / 2 + sy + dy, sc * k, al); y += h

def s_hook(t):
    base = background(t, t, "dark", True, (255, 60, 40), pulse=0.5 + 0.5 * math.sin(t * 12))
    z = 1 + 0.03 * math.sin(t * 20) if t < 0.5 else 1
    a = text("امتحانات", LAL, 230, YEL, 10); b = text("البرمجة والذكاء الاصطناعي", LAL, 90, WHITE, 7); c = text("قربت؟!", LAL, 330, (255, 60, 60), 14, WHITE)
    stack(base, [(a, 1), (b, 1), (c, 1)], 880, t, 0.15, 0.42, shake_amp=6 if t < 1.6 else 2)
    # glitch / RGB split flash at start
    if t < 0.35:
        r, g, bch = base.split(); off = int((0.35 - t) * 60); base = Image.merge("RGB", (ImageChops.offset(r, off, 0), g, ImageChops.offset(bch, -off, 0)))
    if t > 1.9:  # warning bars sweeping
        d = ImageDraw.Draw(base, "RGBA"); u = (t - 1.9) / 1.1; d.rectangle([0, 360 - 140 * (1 - ease_out(u)), W, 360 + 6], fill=(255, 214, 10, int(230 * ease_out(u)))); d.rectangle([0, 1560 - 6, W, 1560 + 140 * (1 - ease_out(u))], fill=(255, 214, 10, int(230 * ease_out(u))))
    return base

def s_vacation(t):
    base = background(t, t, "red", True, (255, 214, 10), rcy=760)
    sun = glw((255, 214, 10), 520, 230); put(base, sun, W / 2, 560, 1 + 0.05 * math.sin(t * 4), 0.95)
    put(base, ico("sunstar", lambda d, w, h: d.polygon([(w / 2 + math.cos(i * math.pi / 8) * (w * (.5 if i % 2 == 0 else .32)), h / 2 + math.sin(i * math.pi / 8) * (h * (.5 if i % 2 == 0 else .32))) for i in range(16)], fill=(255, 214, 10, 255)), 520, 520), W / 2, 560, ease_back((t) / 0.6), clamp(t * 5), rot=t * 25)
    put(base, text("في إجازة", LAL, 150, (255, 255, 255), 8), W / 2, 960, *pop(t, 0.3, 0.45)); put(base, text("نصف السنة", LAL, 190, (255, 255, 255), 8), W / 2, 1130, *pop(t, 0.6, 0.45))
    sc, al = pop(t, 1.3, 0.55); put(base, text("استغل وقتك!", LAL, 200, YEL, 12, (140, 20, 20)), W / 2, 1390, sc, al, rot=-3 * (1 - ease_out((t - 1.3) / .6)))
    u = ease_out((t - 1.9) / 0.5); d = ImageDraw.Draw(base); d.rounded_rectangle([W / 2 - 400 * u, 1500, W / 2 + 400 * u, 1514], 7, fill=RED)
    return base

def s_register(t):
    base = background(t, t, "blue", True, (255, 214, 10), rcy=620)
    mg = ico("mega", ic_megaphone, 340, 300); sx, sy = shake(t, 5, 30)
    put(base, glw((255, 214, 10), 380, 220), W / 2, 520, 1 + .08 * math.sin(t * 8), 0.9); put(base, mg, W / 2 + sx, 520 + sy, ease_back(t / 0.5), clamp(t * 5), rot=-8 + 4 * math.sin(t * 9))
    sc, al = pop(t, 0.5, 0.5); ban = pl(900, 190, RED, (255, 255, 255)); put(base, ban, W / 2, 900, sc, al, rot=-2);
    put(base, text("بدء التسجيل", LAL, 160, WHITE, 6, (120, 0, 0)), W / 2, 892, sc, al, rot=-2)
    if t > 0.9: shine(base, (W / 2 - 450, 805, W / 2 + 450, 995), t, 0.9, 0.9)
    put(base, text("للمعسكر التدريبي", LAL, 150, YEL, 9, (30, 10, 60)), W / 2, 1180, *pop(t, 1.3, 0.45))
    put(base, text("للتدريب على الامتحانات", TAJ, 74, WHITE, 5), W / 2, 1340, *pop(t, 1.9, 0.45))
    put(base, star(YEL, 46), 130, 330 + 20 * math.sin(t * 3), 1 + .2 * math.sin(t * 6), clamp(t * 3)); put(base, star(WHITE, 34), 950, 700 + 20 * math.cos(t * 3), 1 + .2 * math.sin(t * 5 + 1), clamp(t * 3))
    return base

def s_who(t):
    base = background(t, t, "red", True, (120, 190, 255), rcy=540)
    put(base, text("طلبة البكالوريا", LAL, 150, WHITE, 8), W / 2, 330, *pop(t, 0.1, 0.45))
    sc, al = pop(t, 0.5, 0.5); put(base, pl(760, 200, GOLD, (255, 255, 255)), W / 2, 540, sc, al); put(base, text("السنة الثانية", LAL, 150, (120, 10, 20), 0), W / 2, 532, sc, al)
    shine(base, (W / 2 - 380, 440, W / 2 + 380, 640), t, 0.9, 1.0)
    put(base, text("امتحانات مادة", TAJ, 78, WHITE, 5), W / 2, 760, *pop(t, 1.1, 0.4))
    sc, al = pop(t, 1.5, 0.5); put(base, pl(900, 150, (20, 30, 90), CYAN), W / 2, 960, sc, al); put(base, text("البرمجة  </>", LAL, 120, CYAN, 0), W / 2, 955, sc, al)
    sc, al = pop(t, 2.2, 0.5); put(base, pl(900, 150, (20, 30, 90), YEL), W / 2, 1150, sc, al); put(base, text("الذكاء الاصطناعي", LAL, 100, YEL, 0), W / 2 - 70, 1145, sc, al)
    put(base, ico("chip", ic_chip, 100, 100), W / 2 + 370, 1150, sc, al)
    rb = art("robot.png", 400, "round", (255, 255, 255)); bob = 14 * math.sin(t * 3); put(base, glw((60, 160, 255), 420, 200), 820, 1560, 1, 0.9)
    put(base, rb, 820, 1560 + bob, ease_back((t - 2.6) / 0.6), clamp((t - 2.6) * 4), rot=4 * math.sin(t * 2))
    return base

def s_how(t):
    base = background(t, t, "dark", True, (255, 120, 60), rcy=700)
    put(base, text("اختر طريقتك", LAL, 150, YEL, 8), W / 2, 300, *pop(t, 0.05, 0.4))
    # card 1: in-person
    u = ease_out((t - 0.4) / 0.6); x1 = W / 2 - (1 - u) * 1200; put(base, pl(960, 690, (255, 255, 255), RED, 60), x1, 820, 1, clamp(u * 3))
    aw = art("aswan.png", 880, "round", (230, 30, 40)); put(base, aw, x1, 600, 1, clamp(u * 3))
    put(base, ico("pin", ic_pin, 110, 130), x1 + 380, 880, ease_back((t - 0.9) / 0.5), clamp((t - 0.9) * 4) * clamp(u * 3), rot=6 * math.sin(t * 5))
    put(base, text("حضوريًا", LAL, 120, (200, 20, 30), 0, shadow=False), x1 + 90, 880, 1, clamp(u * 3)); put(base, text("في الأكاديمية العربية بأسوان", TAJ, 62, (20, 20, 60), 0, shadow=False), x1, 1030, 1, clamp(u * 3))
    shine(base, (int(x1 - 480), 480, int(x1 + 480), 1165), t, 0.6, 1.4)
    # card 2: online
    u2 = ease_out((t - 2.3) / 0.6); x2 = W / 2 + (1 - u2) * 1200; put(base, pl(960, 330, (20, 30, 90), CYAN, 60), x2, 1450, 1, clamp(u2 * 3))
    put(base, ico("globe", ic_globe, 160, 160), x2 + 330, 1450, ease_back((t - 2.8) / 0.6), clamp((t - 2.8) * 4) * clamp(u2 * 3), rot=t * 40)
    put(base, text("أو", LAL, 90, GOLD, 0, shadow=False), x2 + 140, 1385, 1, clamp(u2 * 3)); put(base, text("أونلاين", LAL, 170, WHITE, 0, shadow=False), x2 - 20, 1460, 1, clamp(u2 * 3))
    return base

def s_benefit(t):
    base = background(t, t, "blue", True, (255, 214, 10), rcy=760)
    mn = art("man.png", 560, "round", GOLD); put(base, glw((255, 200, 60), 600, 200), W / 2, 760, 1.0, 0.9)
    sc, al = pop(t, 0.1, 0.6); put(base, mn, W / 2, 770, sc * (1 + 0.012 * math.sin(t * 2)), al, rot=-2 * (1 - ease_out(t / .7)))
    put(base, text("في إجازة نصف السنة", TAJ, 74, WHITE, 5), W / 2, 1180, *pop(t, 0.8, 0.4))
    put(base, text("استغل وقتك", LAL, 170, YEL, 10, (110, 10, 20)), W / 2, 1340, *pop(t, 1.3, 0.45)); put(base, text("في الاستعداد المتميز", LAL, 116, WHITE, 8, (110, 10, 20)), W / 2, 1500, *pop(t, 1.8, 0.45))
    for i, (x, y, r) in enumerate([(110, 1010, 44), (970, 1050, 36), (90, 1640, 40), (985, 1620, 46)]):
        sc, al = pop(t, 2.3 + i * 0.2, 0.4); put(base, star(YEL if i % 2 == 0 else WHITE, r), x, y + 18 * math.sin(t * 3 + i), sc * (1 + .15 * math.sin(t * 6 + i)), al)
    return base

CONF = [(random.Random(i).random(), random.Random(i + 99).random(), random.Random(i + 7).uniform(.5, 1.6), random.Random(i + 3).choice([GOLD, WHITE, (255, 70, 90), CYAN])) for i in range(90)]
def confetti(base, t0, t):
    if t < t0: return
    d = ImageDraw.Draw(base, "RGBA"); u = t - t0
    for (a, b, sp, c) in CONF:
        ang = a * 2 * math.pi; v = 900 * sp; x = W / 2 + math.cos(ang) * v * u * (1 - u * 0.15); y = 1000 + math.sin(ang) * v * u * 0.9 + 500 * u * u
        s = 10 + 8 * b; al = int(255 * clamp(1 - u / 3.2)); d.rectangle([x - s, y - s / 2, x + s, y + s / 2], fill=c + (al,))
def s_cta(t):
    base = background(t, t, "red", True, (255, 214, 10), rcy=800)
    lg = art("logo.png", 300, "circle", (255, 255, 255)); put(base, glw((255, 255, 255), 460, 200), W / 2, 380, 1, 0.8)
    put(base, lg, W / 2, 380, ease_back(t / 0.6) * (1 + 0.02 * math.sin(t * 4)), clamp(t * 4))
    put(base, text("معسكر الامتحانات", LAL, 130, WHITE, 8), W / 2, 640, *pop(t, 0.3, 0.45)); put(base, text("برمجة + ذكاء اصطناعي", LAL, 100, YEL, 8), W / 2, 780, *pop(t, 0.6, 0.45))
    put(base, text("الأكاديمية العربية • أسوان", TAJ, 66, WHITE, 4), W / 2, 920, *pop(t, 0.9, 0.45))
    pu = 1 + 0.06 * math.sin(t * 7); sc, al = pop(t, 1.2, 0.5); put(base, glw((255, 214, 10), 560, 240), W / 2, 1180, pu, al * 0.9)
    put(base, pl(860, 230, GOLD, (255, 255, 255)), W / 2, 1180, sc * pu, al); put(base, text("سجّل الآن!", LAL, 190, (170, 10, 20), 0, shadow=False), W / 2, 1170, sc * pu, al)
    shine(base, (W / 2 - 430, 1065, W / 2 + 430, 1295), t, 1.0, 1.6)
    put(base, text("التسجيل مفتوح الآن", TAJ, 62, WHITE, 4), W / 2, 1400, *pop(t, 1.8, 0.4))
    by = 14 * abs(math.sin(t * 5)); put(base, text("⬇", TAJ, 90, YEL, 0), W / 2, 1480 + by, *pop(t, 2.1, 0.4)) if False else None
    confetti(base, 0.0, t); return base

SCENES = [s_hook, s_vacation, s_register, s_who, s_how, s_benefit, s_cta]
def frame(f):
    t = f / FPS; i = max(k for k in range(len(SCENES)) if t >= CUTS[k] - 1e-9); lt = t - CUTS[i]
    img = SCENES[i](lt)
    if lt < 0.30 and i > 0:  # punch-in zoom out of each cut
        z = 1.0 + 0.10 * (1 - ease_out(lt / 0.30)); w2, h2 = int(W / z), int(H / z); img = img.crop(((W - w2) // 2, (H - h2) // 2, (W + w2) // 2, (H + h2) // 2)).resize((W, H), Image.BILINEAR)
    for c in CUTS[:-1]:  # white flash on cuts
        d = t - c
        if 0 <= d < 0.28: img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.75 * (1 - d / 0.28) ** 1.5)
    if t > TOTAL - 0.6: img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), clamp((t - (TOTAL - 0.6)) / 0.6))
    img = Image.composite(img, Image.new("RGB", (W, H), (0, 0, 0)), VIG.point(lambda v: 255 - int((255 - v) * 0.8)))
    return img

def render_chunk(args):
    a, b, n = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(B / f"seg{n:02d}.mp4")]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); return n

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        for t in [0.1, 0.8, 1.6, 2.6, 3.9, 5.0, 6.3, 7.3, 8.6, 10.2, 11.5, 13.0, 14.8, 16.2, 17.5, 19.5, 21.5, 22.8, 24.2, 25.5, 26.4, 27.5, 29.0]: frame(int(t * FPS)).resize((360, 640)).save(B / f"pv_{t:05.1f}.png")
        sys.exit()
    n = int(TOTAL * FPS); chunks = [(i, min(n, i + 90), k) for k, i in enumerate(range(0, n, 90))]
    with Pool(4) as p: p.map(render_chunk, chunks)
    (B / "list.txt").write_text("".join(f"file 'seg{k:02d}.mp4'\n" for _, _, k in chunks))
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(B / "list.txt"), "-i", str(B / "music.wav"),
                        "-map", "0:v", "-map", "1:a", "-t", str(TOTAL), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(HERE / "Reel_Ad_Training_Camp.mp4")], capture_output=True, text=True)
    print(r.stderr[-1500:] or "done")
