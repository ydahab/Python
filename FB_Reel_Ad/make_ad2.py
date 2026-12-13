#!/usr/bin/env python3
"""Reel ad (1080x1920, 77 s): pastel explainer style (after the supplied reference reel), PPT narration, light music + modern SFX.
Run: PYTHONPATH=/tmp/pilx python3 make_ad2.py [preview]  ->  Reel_Academy_Programs_Ad.mp4"""
import math, random, json, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
import make_reel as M
from make_reel import *

TOTAL = 77.0
CUTS = [0.0, 6.8, 12.8, 16.8, 22.8, 27.2, 34.2, 42.2, 51.8, 57.0, 62.0, 66.0, 69.4, TOTAL]
VOICE = json.load(open(B / "voice_env.json"))
TXB = str(A / "Tajawal-ExtraBold.ttf"); TXM = str(A / "Tajawal-Bold.ttf")
INK = (26, 38, 92); BLUE = (36, 112, 235); ORG = (238, 122, 22); TEAL = (18, 168, 148); PURP = (118, 90, 230); PINK = (232, 72, 120); GRY = (120, 130, 160)
CARD = (255, 255, 255)

def tx(s, size, fill=INK, path=None): return text(s, path or TXB, size, fill, 0, (0, 0, 0), False)
def sp(lt, t0, d=0.5): return pop(lt, t0, d)   # (scale, alpha)

# ---------- background ----------
def blob(c, r):
    m = Image.new("L", (r * 2, r * 2), 0); ImageDraw.Draw(m).ellipse([r * .4, r * .4, r * 1.6, r * 1.6], fill=255); m = m.filter(ImageFilter.GaussianBlur(r * .22))
    im = Image.new("RGBA", (r * 2, r * 2), c + (255,)); im.putalpha(m); return im
BLOBS = {}
def bl(c, r):
    if (c, r) not in BLOBS: BLOBS[(c, r)] = blob(c, r)
    return BLOBS[(c, r)]
def bg(t):
    base = Image.new("RGB", (W, H), (251, 248, 244))
    for (c, r, ax, ay, s_) in [((255, 208, 220), 560, .95, .06, .22), ((196, 218, 255), 640, .0, .88, .18), ((222, 206, 255), 520, .5, .45, .15), ((255, 226, 200), 440, .9, .82, .25)]:
        put(base, bl(c, r), W * ax + 70 * math.sin(t * s_), H * ay + 60 * math.cos(t * s_ * 1.2), 1.0, 0.8)
    return base

# ---------- cards / icons ----------
CARDS = {}
def card(w, h, border=BLUE, dashed=True, fill=CARD, r=34):
    k = (w, h, border, dashed, fill, r)
    if k in CARDS: return CARDS[k]
    pad = 36; im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 14, pad + w, pad + h + 14], r, fill=(60, 70, 130, 60)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=fill + (255,))
    if dashed:
        S3 = 3; big = Image.new("RGBA", (im.width * S3, im.height * S3), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
        x0, y0, x1, y1 = pad * S3, pad * S3, (pad + w) * S3, (pad + h) * S3; per = []
        # dashed rounded border via many short arcs along the outline
        steps = int(2 * (w + h) / 18)
        for i in range(steps):
            if i % 2: continue
            u0, u1 = i / steps, (i + 1) / steps
            def pt(u):
                L = 2 * (w + h); s_ = u * L
                if s_ < w: return (pad + s_, pad)
                s_ -= w
                if s_ < h: return (pad + w, pad + s_)
                s_ -= h
                if s_ < w: return (pad + w - s_, pad + h)
                s_ -= w; return (pad, pad + h - s_)
            a, b = pt(u0), pt(u1); bd.line([(a[0] * S3, a[1] * S3), (b[0] * S3, b[1] * S3)], fill=border + (255,), width=7 * S3)
        im.alpha_composite(big.resize(im.size, Image.LANCZOS))
    else: d.rounded_rectangle([pad, pad, pad + w, pad + h], r, outline=border + (255,), width=5)
    CARDS[k] = im; return im
def N_(c=INK): return c + (255,)
def ic_tv(d, w, h):
    d.line([(w * .38, h * .1), (w * .5, h * .26), (w * .62, h * .1)], fill=N_(), width=int(w * .03)); d.rounded_rectangle([w * .06, h * .26, w * .94, h * .8], w * .07, fill=(220, 236, 255, 255), outline=N_(), width=int(w * .035))
    d.rounded_rectangle([w * .14, h * .34, w * .64, h * .72], w * .03, fill=(120, 170, 255, 255)); d.ellipse([w * .74, h * .4, w * .84, h * .5], fill=N_(ORG)); d.ellipse([w * .74, h * .58, w * .84, h * .68], fill=N_(TEAL)); d.line([(w * .26, h * .88), (w * .74, h * .88)], fill=N_(), width=int(w * .04))
def ic_radio(d, w, h):
    d.line([(w * .78, h * .2), (w * .5, h * .06)], fill=N_(), width=int(w * .03)); d.rounded_rectangle([w * .06, h * .22, w * .94, h * .88], w * .08, fill=(255, 226, 200, 255), outline=N_(), width=int(w * .035))
    d.ellipse([w * .14, h * .34, w * .52, h * .76], fill=(255, 255, 255, 255), outline=N_(), width=int(w * .03))
    for k in range(4): d.line([(w * .2, h * (.42 + k * .08)), (w * .46, h * (.42 + k * .08))], fill=N_(GRY), width=int(w * .02))
    d.ellipse([w * .62, h * .34, w * .76, h * .5], fill=N_(ORG)); d.ellipse([w * .62, h * .58, w * .76, h * .74], fill=N_(BLUE)); d.line([(w * .6, h * .54), (w * .86, h * .54)], fill=N_(), width=int(w * .02))
def ic_paper(d, w, h):
    d.rounded_rectangle([w * .14, h * .06, w * .86, h * .94], w * .05, fill=(255, 255, 255, 255), outline=N_(), width=int(w * .035)); d.rectangle([w * .22, h * .14, w * .78, h * .26], fill=N_(INK))
    d.rectangle([w * .22, h * .32, w * .5, h * .56], fill=(150, 190, 255, 255))
    for k in range(3): d.line([(w * .56, h * (.34 + k * .08)), (w * .78, h * (.34 + k * .08))], fill=N_(GRY), width=int(w * .025))
    for k in range(5): d.line([(w * .22, h * (.62 + k * .06)), (w * .78, h * (.62 + k * .06))], fill=N_(GRY), width=int(w * .025))
def ic_phone(d, w, h):
    d.rounded_rectangle([w * .22, h * .04, w * .78, h * .96], w * .1, fill=(255, 255, 255, 255), outline=N_(), width=int(w * .04)); d.rectangle([w * .32, h * .12, w * .68, h * .2], fill=N_(INK)); d.rectangle([w * .32, h * .26, w * .68, h * .46], fill=(150, 190, 255, 255))
    for k in range(5): d.line([(w * .32, h * (.54 + k * .07)), (w * .68, h * (.54 + k * .07))], fill=N_(GRY), width=int(w * .025))
    d.ellipse([w * .44, h * .9, w * .56, h * .94], fill=N_(GRY))
def ic_browser(d, w, h):
    d.rounded_rectangle([w * .04, h * .08, w * .96, h * .92], w * .05, fill=(255, 255, 255, 255), outline=N_(), width=int(w * .03)); d.rounded_rectangle([w * .04, h * .08, w * .96, h * .22], w * .05, fill=N_(INK))
    for k, c in enumerate((PINK, ORG, TEAL)): d.ellipse([w * (.1 + k * .06), h * .12, w * (.14 + k * .06), h * .18], fill=N_(c))
    d.rounded_rectangle([w * .36, h * .12, w * .9, h * .18], w * .02, fill=(255, 255, 255, 255))
def ic_person(d, w, h, c=BLUE):
    d.ellipse([w * .3, h * .08, w * .7, h * .48], fill=N_(c)); d.pieslice([w * .12, h * .5, w * .88, h * 1.3], 180, 360, fill=N_(c))
def ic_text(d, w, h):
    d.rounded_rectangle([w * .06, h * .06, w * .94, h * .94], w * .1, fill=N_(BLUE));
    for k, ww in enumerate((.7, .5, .6)): d.line([(w * .2, h * (.3 + k * .2)), (w * (.2 + ww * .6), h * (.3 + k * .2))], fill=(255, 255, 255, 255), width=int(w * .07))
def ic_image(d, w, h):
    d.rounded_rectangle([w * .06, h * .06, w * .94, h * .94], w * .1, fill=N_(TEAL)); d.ellipse([w * .6, h * .2, w * .8, h * .4], fill=(255, 255, 255, 255)); d.polygon([(w * .12, h * .84), (w * .4, h * .44), (w * .62, h * .7), (w * .74, h * .58), (w * .9, h * .84)], fill=(255, 255, 255, 255))
def ic_play(d, w, h): d.rounded_rectangle([w * .06, h * .06, w * .94, h * .94], w * .1, fill=N_(PINK)); d.polygon([(w * .38, h * .28), (w * .38, h * .72), (w * .74, h * .5)], fill=(255, 255, 255, 255))
def ic_form(d, w, h):
    d.rounded_rectangle([w * .06, h * .06, w * .94, h * .94], w * .1, fill=N_(PURP)); d.rounded_rectangle([w * .18, h * .22, w * .82, h * .42], w * .04, fill=(255, 255, 255, 255)); d.rounded_rectangle([w * .18, h * .52, w * .58, h * .64], w * .03, fill=(255, 255, 255, 255)); d.rounded_rectangle([w * .18, h * .72, w * .5, h * .84], w * .04, fill=N_(ORG))
def ic_clock(d, w, h): d.ellipse([w * .06, h * .06, w * .94, h * .94], fill=N_(ORG)); d.ellipse([w * .16, h * .16, w * .84, h * .84], fill=(255, 255, 255, 255)); d.line([(w * .5, h * .5), (w * .5, h * .28)], fill=N_(), width=int(w * .06)); d.line([(w * .5, h * .5), (w * .68, h * .58)], fill=N_(), width=int(w * .06))
def ic_wifi(d, w, h):
    for k, r in enumerate((.42, .3, .18)): d.arc([w * (.5 - r), h * (.78 - r * 1.2), w * (.5 + r), h * (.78 + r * .8)], 215, 325, fill=N_(BLUE), width=int(w * .07))
    d.ellipse([w * .44, h * .74, w * .56, h * .86], fill=N_(BLUE))
def ic_chip(d, w, h):
    d.rounded_rectangle([w * .2, h * .2, w * .8, h * .8], w * .08, fill=N_(INK)); d.rounded_rectangle([w * .3, h * .3, w * .7, h * .7], w * .04, fill=N_(BLUE))
    for i in range(4):
        o = w * (.3 + i * .13)
        for (a, b, c_, e) in ((o, h * .06, o, h * .2), (o, h * .8, o, h * .94), (w * .06, o, w * .2, o), (w * .8, o, w * .94, o)): d.line([(a, b), (c_, e)], fill=N_(INK), width=int(w * .035))
def ic_pin(d, w, h): d.ellipse([w * .12, h * .05, w * .88, h * .62], fill=N_(PINK)); d.polygon([(w * .2, h * .46), (w * .8, h * .46), (w * .5, h * .98)], fill=N_(PINK)); d.ellipse([w * .34, h * .2, w * .66, h * .44], fill=(255, 255, 255, 255))
def ic_globe(d, w, h):
    c = N_(BLUE); d.ellipse([w * .08, h * .08, w * .92, h * .92], outline=c, width=int(w * .06)); d.ellipse([w * .32, h * .08, w * .68, h * .92], outline=c, width=int(w * .045)); d.line([(w * .08, h * .5), (w * .92, h * .5)], fill=c, width=int(w * .045))
    d.arc([w * .08, h * .22, w * .92, h * .78], 0, 180, fill=c, width=int(w * .04)); d.arc([w * .08, h * .22, w * .92, h * .78], 180, 360, fill=c, width=int(w * .04))
def ic_check(d, w, h): d.ellipse([w * .04, h * .04, w * .96, h * .96], fill=N_(TEAL)); d.line([(w * .26, h * .52), (w * .44, h * .7), (w * .76, h * .32)], fill=(255, 255, 255, 255), width=int(w * .1), joint="curve")
def ic_cross(d, w, h): d.ellipse([w * .04, h * .04, w * .96, h * .96], fill=N_(PINK)); d.line([(w * .3, h * .3), (w * .7, h * .7)], fill=(255, 255, 255, 255), width=int(w * .1)); d.line([(w * .7, h * .3), (w * .3, h * .7)], fill=(255, 255, 255, 255), width=int(w * .1))
def ic_speaker(d, w, h):
    d.polygon([(w * .1, h * .38), (w * .3, h * .38), (w * .52, h * .18), (w * .52, h * .82), (w * .3, h * .62), (w * .1, h * .62)], fill=N_(ORG))
    for k, r in enumerate((.2, .32)): d.arc([w * (.52 - r * .2), h * (.5 - r * 1.1), w * (.52 + r * 1.4), h * (.5 + r * 1.1)], -50, 50, fill=N_(ORG), width=int(w * .06))
def ic_rocket(d, w, h):
    d.polygon([(w * .5, h * .04), (w * .7, h * .3), (w * .66, h * .7), (w * .34, h * .7), (w * .3, h * .3)], fill=N_(INK)); d.ellipse([w * .42, h * .28, w * .58, h * .44], fill=N_(BLUE)); d.polygon([(w * .3, h * .5), (w * .12, h * .74), (w * .34, h * .68)], fill=N_(PINK)); d.polygon([(w * .7, h * .5), (w * .88, h * .74), (w * .66, h * .68)], fill=N_(PINK)); d.polygon([(w * .4, h * .72), (w * .5, h * .96), (w * .6, h * .72)], fill=N_(ORG))
ICONS = dict(tv=ic_tv, radio=ic_radio, paper=ic_paper, phone=ic_phone, browser=ic_browser, text=ic_text, image=ic_image, play=ic_play, form=ic_form, clock=ic_clock, wifi=ic_wifi, chip=ic_chip, pin=ic_pin, globe=ic_globe, check=ic_check, cross=ic_cross, speaker=ic_speaker, rocket=ic_rocket)
def I(name, w, h=None): return M.ico("L_" + name + str(w), ICONS[name], w, h or w)
def person(c, s=64): return M.ico(f"P{c}{s}", lambda d, w, h: ic_person(d, w, h, c), s, s)

def put_c(base, im, cx, cy, lt, t0, d=0.5, extra=1.0, rot=0.0):
    sc, al = pop(lt, t0, d); put(base, im, cx, cy, sc * extra, al, rot)

# ---------- presenter (user photo) ----------
PH = Image.open(A / "presenter.jpg").convert("RGB")
FACE_BOX = (290, 60, 620, 390)
def pres_card(base, cx, cy, w, h, box, r=44, ring=10, alpha=1.0, scale=1.0):
    w, h = int(w), int(h); im = PH.crop(tuple(int(v) for v in box)).resize((w, h), Image.BICUBIC).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255); im.putalpha(m)
    out = Image.new("RGBA", (w + 2 * ring + 40, h + 2 * ring + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 34, 20 + w + 2 * ring, 34 + h + 2 * ring], r + ring, fill=(60, 70, 130, 90)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    ImageDraw.Draw(out).rounded_rectangle([20, 20, 20 + w + 2 * ring, 20 + h + 2 * ring], r + ring, fill=(255, 255, 255, 255)); out.alpha_composite(im, (20 + ring, 20 + ring))
    put(base, out, cx, cy, scale, alpha)
def lerp(a, b, u): return a + (b - a) * u
def pip(base, lt, i):
    f = int(M.T_ABS * FPS); lv = VOICE[min(len(VOICE) - 1, f)]
    u = 1.0 if i > 0 else ease_io((lt - 2.6) / 0.8)
    cx, cy = lerp(540, W - 60 - 150, u), lerp(1110, 270, u); w, h = lerp(1020, 300, u), lerp(574, 300, u)
    box = tuple(lerp(a, b, u) for a, b in zip((0, 0, 960, 540), FACE_BOX))
    sc, al = (1.0, 1.0) if i > 0 else pop(lt, 0.05, 0.5)
    pres_card(base, cx, cy, w, h, box, 40 if u < 1 else 44, 10, al, sc * (1 + 0.018 * lv))
    bx, by = cx, cy + h / 2 - 34; d = ImageDraw.Draw(base)
    for k in range(9):
        hh = 8 + 40 * lv * (0.45 + 0.55 * abs(math.sin(M.T_ABS * 9 + k * 1.7))) * (0.6 + 0.4 * u)
        d.rounded_rectangle([bx - 100 * (0.6 + 0.4 * u) + k * 22 * (0.6 + 0.4 * u), by - hh / 2, bx - 100 * (0.6 + 0.4 * u) + k * 22 * (0.6 + 0.4 * u) + 12, by + hh / 2], 6, fill=(255, 255, 255) if k % 2 else (255, 214, 10))
    lg = art("logo.png", 86, "circle", (255, 255, 255)); put(base, lg, cx - w / 2 + 40, cy - h / 2 + 40, clamp(u * 1.4 + 0.3), 1.0)

# ---------- scene layout ----------
def header(base, lt, tag, l1, l2, i):
    pip(base, lt, i)
    # tag + headline (right aligned)
    tg = tx(tag, 50, (255, 255, 255)); wdt = tg.width + 50; sc, al = sp(lt, 0.1, 0.45)
    put(base, card(wdt - 40, 84, BLUE, False, BLUE, 20), W - 60 - (wdt - 40) / 2 - 330, 230 + 0, sc, al); put(base, tg, W - 60 - (wdt - 40) / 2 - 330, 226, sc, al)
    a = tx(l1, 84 if len(l1) < 22 else 68, INK); b = tx(l2, 84 if len(l2) < 22 else 66, ORG)
    sc, al = sp(lt, 0.3, 0.5); put(base, a, W - 60 - a.width / 2 + 24, 560 + 20 * (1 - sc if sc < 1 else 0), 1, al)
    sc, al = sp(lt, 0.6, 0.5); put(base, b, W - 60 - b.width / 2 + 24, 680 + 20 * (1 - sc if sc < 1 else 0), 1, al)
def caption(base, lt, s):
    if not s: return
    sc, al = sp(lt, 0.9, 0.5); im = tx(s, 50, INK, TXM)
    if im.width > 960: im = im.resize((960, int(im.height * 960 / im.width)), Image.LANCZOS)
    cw = min(1000, im.width + 90); put(base, card(cw, 130, BLUE, False, CARD, 36), W / 2, 1560, sc, al); put(base, im, W / 2, 1560, sc, al)

# ---------- diagrams ----------
def d_browser_q(base, lt):
    put_c(base, card(740, 520, BLUE, True), 540, 1080, lt, 2.8); put_c(base, I("browser", 640, 440), 540, 1075, lt, 2.9)
    qs = tx("؟", 280, ORG); sc, al = sp(lt, 3.5, 0.6); put(base, qs, 540, 1110, sc * (1 + 0.04 * math.sin(lt * 5)), al)
    for k, nm in enumerate(("tv", "radio", "paper", "phone")):
        ang = lt * 0.9 + k * math.pi / 2; put_c(base, I(nm, 140), 540 + 440 * math.cos(ang), 1080 + 255 * math.sin(ang), lt, 3.2 + k * 0.2, 0.4)
def d_news_phone(base, lt):
    put_c(base, card(380, 520, ORG, True), 310, 1080, lt, 0.4); put_c(base, I("paper", 300, 360), 310, 1070, lt, 0.5)
    put_c(base, card(380, 520, BLUE, True), 770, 1080, lt, 0.7); put_c(base, I("phone", 300, 400), 770, 1070, lt, 0.8)
    sc, al = sp(lt, 1.2, 0.5); put(base, tx("=", 150, TEAL), 540, 1060, sc * (1 + .05 * math.sin(lt * 6)), al)
    put_c(base, tx("ورق", 56, ORG), 310, 1420, lt, 1.0); put_c(base, tx("موبايل", 56, BLUE), 770, 1420, lt, 1.2)
def d_tv(base, lt):
    put_c(base, card(960, 600, BLUE, True), 540, 1090, lt, 0.4); put_c(base, I("tv", 330), 270, 1090, lt, 0.5)
    rnd = random.Random(4); k = 0
    for row in range(3):
        for col in range(5):
            x = 540 + col * 88 + (28 if row % 2 else 0); y = 930 + row * 150; t0 = 1.0 + (row * 5 + col) * 0.05
            put_c(base, person([BLUE, ORG, TEAL, PURP, PINK][(row + col) % 5], 80), x, y, lt, t0, 0.35)
    for k in range(3):   # one-way beams
        u = (lt * 0.8 + k * 0.33) % 1.0
        x = 450 + 420 * u; ImageDraw.Draw(base).ellipse([x - 14, 1090 - 14 + 6 * math.sin(k + lt * 5), x + 14, 1090 + 14 + 6 * math.sin(k + lt * 5)], fill=ORG if k % 2 else YEL)
    sc, al = sp(lt, 1.8, 0.5); put(base, I("cross", 90), 330, 1360, sc, al); put(base, tx("لا رد", 46, PINK), 470, 1360, 1, al)
def d_radio(base, lt):
    put_c(base, card(960, 600, ORG, True), 540, 1090, lt, 0.4); put_c(base, I("radio", 330, 300), 540, 1100, lt, 0.5)
    d = ImageDraw.Draw(base, "RGBA")
    for k in range(4):
        u = (lt * 0.7 + k * .25) % 1.0; r = 190 + 300 * u; al = int(150 * (1 - u)); d.ellipse([540 - r, 1100 - r * .8, 540 + r, 1100 + r * .8], outline=(238, 122, 22, al), width=6)
    for k, (x, y) in enumerate([(170, 860), (910, 880), (190, 1340), (890, 1330)]): put_c(base, I("pin", 90, 110), x, y + 8 * math.sin(lt * 3 + k), lt, 1.0 + k * .2, 0.4)
    sc, al = sp(lt, 2.0, 0.5); put(base, I("speaker", 100), 480, 1340, sc, al); put(base, tx("صوت فقط", 52, ORG), 650, 1342, 1, al)
def d_paper(base, lt):
    put_c(base, card(960, 600, TEAL, True), 540, 1090, lt, 0.4); put_c(base, I("paper", 330, 410), 360, 1090, lt, 0.5)
    sc, al = sp(lt, 1.2, 0.5); put(base, I("wifi", 300), 760, 1080, sc, al); put(base, I("cross", 130), 840, 1160 + 6 * math.sin(lt * 5), sc, al)
    put_c(base, tx("بلا إنترنت", 60, TEAL), 760, 1300, lt, 1.6)
def d_website(base, lt):
    put_c(base, card(960, 640, PURP, True), 540, 1090, lt, 0.4); put_c(base, I("browser", 780, 560), 540, 1090, lt, 0.5)
    for nm, x, y, t0, lab in (("text", 330, 1010, 0.9, "نص"), ("image", 540, 1010, 1.7, "صور"), ("play", 750, 1010, 2.5, "فيديو"), ("clock", 400, 1250, 3.6, "تحديث دائم"), ("form", 700, 1250, 5.0, "تفاعل")):
        put_c(base, card(190, 190, BLUE, False, CARD, 30), x, y, lt, t0, 0.45); put_c(base, I(nm, 120), x, y - 8, lt, t0 + .05, 0.45); put_c(base, tx(lab, 32 if len(lab) > 5 else 38, INK), x, y + 72, lt, t0 + .15, 0.4)
def d_social(base, lt):
    put_c(base, card(960, 640, PINK, True), 540, 1090, lt, 0.4)
    rnd = random.Random(8); nodes = [(540, 1090)] + [(540 + rnd.uniform(-400, 400), 1090 + rnd.uniform(-240, 240)) for _ in range(16)]
    d = ImageDraw.Draw(base, "RGBA")
    for i, (x, y) in enumerate(nodes[1:], 1):
        dist = math.hypot(x - 540, y - 1090); t_on = 0.9 + dist / 420 * 1.6
        if lt > t_on:
            d.line([(540, 1090), (x, y)], fill=(232, 72, 120, 90), width=4); u = clamp((lt - t_on) / 0.4); r = 22 * ease_back(u)
            d.ellipse([x - r, y - r, x + r, y + r], fill=[(36, 112, 235), (238, 122, 22), (18, 168, 148), (118, 90, 230)][i % 4] + (255,))
    for k in range(3):
        u = (lt * .8 + k * .33) % 1.0; r = 40 + 420 * u; d.ellipse([540 - r, 1090 - r * .6, 540 + r, 1090 + r * .6], outline=(232, 72, 120, int(170 * (1 - u))), width=6)
    put_c(base, I("phone", 200, 270), 540, 1090, lt, 0.5, 0.5); put_c(base, I("rocket", 130), 880, 830, lt, 2.2, 0.5, 1.0, rot=-20 + 10 * math.sin(lt * 4))
def d_decide(base, lt):
    put_c(base, card(960, 620, BLUE, True), 540, 1090, lt, 0.4)
    d = ImageDraw.Draw(base, "RGBA"); sc, al = sp(lt, 0.8, 0.6)
    for (cx, col, lab) in ((410, (36, 112, 235, 90), "الرسالة"), (670, (238, 122, 22, 90), "الجمهور")):
        r = 220 * sc; d.ellipse([cx - r, 1060 - r, cx + r, 1060 + r], fill=col, outline=col[:3] + (255,), width=6)
    put_c(base, tx("الرسالة", 56, BLUE), 340, 960, lt, 1.2); put_c(base, tx("الجمهور", 56, ORG), 740, 960, lt, 1.4)
    sc, al = sp(lt, 2.4, 0.5); put(base, I("check", 120), 540, 1060, sc, al); put(base, tx("الوسيلة المناسبة", 56, INK), 540, 1330, 1, al)
def d_logo(base, lt):
    put(base, glw((255, 255, 255), 700, 220), 540, 1090, 1, clamp(lt * 3))
    sc, al = sp(lt, 0.3, 0.6); pres_card(base, 540, 1040, 880, 495, (0, 0, 960, 540), 44, 10, al, sc * (1 + .01 * math.sin(lt * 3)))
    put_c(base, art("logo.png", 170, "circle", (230, 236, 255)), 170, 1310, lt, 0.9, 0.5)
    put_c(base, card(660, 120, BLUE, False, BLUE, 40), 600, 1400, lt, 1.2); put_c(base, tx("طلبة البكالوريا · السنة الثانية", 48, (255, 255, 255)), 600, 1398, lt, 1.25)

def d_prog(base, lt):
    put_c(base, card(900, 560, PURP, True), 540, 1030, lt, 0.4)
    put_c(base, I("chip", 230), 300, 960, lt, 0.6, 0.5); put_c(base, art("robot.png", 250, "round", (255, 255, 255)), 780, 960, lt, 0.9, 0.6, 1.0, rot=3 * math.sin(lt * 2))
    put_c(base, tx("مادة واحدة", 44, ORG, TXM), 540, 1130, lt, 1.5); put_c(base, tx("البرمجة والذكاء الاصطناعي", 58, PURP), 540, 1205, lt, 1.8)
    put_c(base, card(560, 100, BLUE, False, BLUE, 40), 540, 1400, lt, 2.3); put_c(base, tx("لطلبة السنة الثانية", 52, (255, 255, 255)), 540, 1398, lt, 2.35)

def d_aswan(base, lt):
    aw = art("aswan.png", 900, "round", (255, 255, 255)); put_c(base, aw, 540, 1010, lt, 0.4, 0.6)
    put_c(base, I("pin", 120, 150), 540, 1270 + 8 * math.sin(lt * 4), lt, 1.2, 0.5); put_c(base, tx("الأكاديمية العربية · أسوان", 56, INK), 540, 1400, lt, 1.5)
def d_online(base, lt):
    put_c(base, card(900, 520, BLUE, True), 540, 1060, lt, 0.4); put(base, I("globe", 340), 540, 1060, ease_back((lt - 0.5) / 0.6), clamp((lt - 0.5) * 4), rot=lt * 25)
    put_c(base, tx("من أي مكان", 60, BLUE), 540, 1410, lt, 1.2)

def s_end(base, lt, t):
    put(base, glw((255, 214, 10), 700, 200), 540, 900, 1, clamp(lt * 2))
    sc, al = sp(lt, 0.2, 0.6); pres_card(base, 540, 400, 820, 462, (0, 0, 960, 540), 44, 10, al, sc); put(base, art("logo.png", 170, "circle", (230, 236, 255)), 190, 640, sc, al)
    put_c(base, tx("في إجازة نصف السنة", 96, INK), 540, 790, lt, 0.5); put_c(base, tx("استغل وقتك!", 128, ORG), 540, 930, lt, 0.9)
    put_c(base, tx("برامج الأكاديمية العربية", 62, INK, TXM), 540, 1075, lt, 1.4); put_c(base, tx("لطلبة البكالوريا · السنة الثانية", 46, INK, TXM), 540, 1150, lt, 1.7); put_c(base, tx("مادة البرمجة والذكاء الاصطناعي", 46, PURP, TXM), 540, 1215, lt, 1.9)
    sc, al = sp(lt, 2.2, 0.5); pu = 1 + 0.05 * math.sin(lt * 7); put(base, card(780, 190, BLUE, False, BLUE, 95), 540, 1420, sc * pu, al); put(base, tx("سجّل الآن!", 130, (255, 255, 255)), 540, 1412, sc * pu, al)
    shine(base, (150, 1325, 930, 1515), lt, 1.0, 3.0); M.confetti(base, 0.0, lt)

SCENES = [
    dict(tag="برمجة", l1="قبل ما تبني موقع…", l2="اسأل: ليه موقع أصلاً؟", cap="قبل بناء أي موقع، اسأل: لماذا موقع أصلاً؟", fn=d_browser_q),
    dict(tag="الإعلام", l1="نفس الخبر…", l2="على الورق وعلى الموبايل", cap="الخبر نفسه على الورق وعلى الهاتف", fn=d_news_phone),
    dict(tag="التلفزيون", l1="بيوصل لملايين…", l2="بس في اتجاه واحد", cap="التلفزيون يصل للملايين دفعة واحدة، لكن باتجاه واحد", fn=d_tv),
    dict(tag="الراديو", l1="بتسمعه في أي مكان…", l2="بس صوت فقط", cap="الراديو يُستقبل تقريباً في أي مكان، لكنه ينقل الصوت فقط", fn=d_radio),
    dict(tag="الجريدة", l1="بتفضل على الورق…", l2="ومش محتاجة إنترنت", cap="الجريدة تبقى مطبوعة ولا تحتاج إلى إنترنت", fn=d_paper),
    dict(tag="الموقع", l1="نص + صور + فيديو…", l2="وبيتحدّث ويتفاعل", cap="الموقع يجمع النص والصور والفيديو ويتحدّث في أي وقت ويتفاعل", fn=d_website),
    dict(tag="السوشيال ميديا", l1="أسرع وسيلة", l2="لانتشار الأخبار", cap="شبكات التواصل (SNS) تنشر الأخبار أسرع من غيرها", fn=d_social),
    dict(tag="القرار الذكي", l1="لكل وسيلة مميزاتها وقيودها…", l2="والاختيار حسب الرسالة والجمهور", cap="الاختيار الذكي يعتمد على الرسالة والجمهور", fn=d_decide),
    dict(tag="الأكاديمية العربية", l1="وعشان تبني صح…", l2="ابدأ مع الأكاديمية العربية", cap="برامج الأكاديمية العربية لطلبة البكالوريا", fn=d_logo),
    dict(tag="معسكر تدريبي", l1="للتدريب على امتحان مادة", l2="البرمجة والذكاء الاصطناعي", cap="معسكر تدريبي لمادة البرمجة والذكاء الاصطناعي لطلبة السنة الثانية", fn=d_prog),
    dict(tag="حضوري", l1="في الأكاديمية العربية", l2="بأسوان", cap="حضورياً في الأكاديمية العربية بأسوان", fn=d_aswan),
    dict(tag="أونلاين", l1="أو أونلاين…", l2="اختار اللي يناسبك", cap="أو أونلاين، اختر ما يناسبك", fn=d_online),
]
def scene_index(t): return max(k for k in range(len(CUTS) - 1) if t >= CUTS[k] - 1e-9)

def frame(f):
    t = f / FPS; M.T_ABS = t; i = scene_index(t); lt = t - CUTS[i]; base = bg(t)
    if i < len(SCENES):
        sc = SCENES[i]; sc["fn"](base, lt); header(base, lt, sc["tag"], sc["l1"], sc["l2"], i); caption(base, lt, sc["cap"])
    else: s_end(base, lt, t)
    if lt < 0.28 and i > 0:
        z = 1.0 + 0.06 * (1 - ease_out(lt / 0.28)); w2, h2 = int(W / z), int(H / z); base = base.crop(((W - w2) // 2, (H - h2) // 2, (W + w2) // 2, (H + h2) // 2)).resize((W, H), Image.BILINEAR)
    for c in CUTS[:-1]:
        dd = t - c
        if 0 <= dd < 0.18: base = Image.blend(base, Image.new("RGB", (W, H), (255, 255, 255)), 0.55 * (1 - dd / 0.18))
    if t < 0.3: base = Image.blend(base, Image.new("RGB", (W, H), (255, 255, 255)), 1 - t / 0.3)
    if t > TOTAL - 1.0: base = Image.blend(base, Image.new("RGB", (W, H), (255, 255, 255)), clamp((t - (TOTAL - 1.0)) / 1.0))
    return base

def chunk(args):
    a, b, n = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(B / f"ad2_seg{n:02d}.mp4")]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); return n

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        for t in [1.5, 3.5, 9.0, 11.5, 14.5, 19.0, 24.5, 29.0, 31.0, 33.5, 37.0, 46.0, 53.0, 59.0, 64.0, 67.5, 71.0, 74.0]: frame(int(t * FPS)).resize((360, 640)).save(B / f"ad2_pv_{t:05.1f}.png")
        sys.exit()
    n = int(TOTAL * FPS); chunks = [(i, min(n, i + 90), k) for k, i in enumerate(range(0, n, 90))]
    import os
    redo = os.environ.get("REDO")
    todo = [c for c in chunks if (not redo or str(c[2]) in redo.split(","))]
    with Pool(4) as p: p.map(chunk, todo)
    (B / "ad2_list.txt").write_text("".join(f"file 'ad2_seg{k:02d}.mp4'\n" for _, _, k in chunks))
    voice = "[1:a]adelay=800|800,highpass=f=80,acompressor=threshold=-24dB:ratio=3:attack=5:release=80:makeup=7,loudnorm=I=-15:TP=-1.5:LRA=7,volume=1.0[v];[2:a]volume=1.0[m];[v][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95,atrim=0:77,afade=t=out:st=75.5:d=1.5[a]"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(B / "ad2_list.txt"), "-i", str(A / "pptx_narration.mp3"), "-i", str(B / "ad_bed.wav"),
                        "-filter_complex", voice, "-map", "0:v", "-map", "[a]", "-t", str(TOTAL), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(HERE / "Reel_Academy_Programs_Ad.mp4")], capture_output=True, text=True)
    print(r.stderr[-1500:] or "done")
