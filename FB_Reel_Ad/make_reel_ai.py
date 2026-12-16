#!/usr/bin/env python3
"""Vertical (9:16) Arabic reel built from the supplied AI-seminar footage (assets/ai_event_source.mp4):
blurred-fill layout, Ken Burns, neural-network motif, kinetic Arabic captions, flashes, synthesized music.
Run: PYTHONPATH=/tmp/pilx python3 make_reel_ai.py [preview]  ->  Reel_AI_Future_Starts_Now.mp4"""
import math, random, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
import make_reel as M
from make_reel import *   # fonts, text(), put(), pop(), glow, sparks, rays, confetti, ico, pl, shine, star, ...

TOTAL = 19.0; CUTS = [0.0, 3.0, 6.0, 8.5, 12.5, 15.0, TOTAL]
SRC = HERE / "assets" / "ai_event_source.mp4"
_frames = None
def frames():
    global _frames
    if _frames is None:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(SRC), "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "640x360", "-"], capture_output=True).stdout
        sz = 640 * 360 * 3; _frames = [Image.frombytes("RGB", (640, 360), raw[i:i + sz]) for i in range(0, len(raw) - sz + 1, sz)]
    return _frames
def src(ts):
    fr = frames(); i = clamp(ts * 30, 0, len(fr) - 1.001); a = int(i); f = i - a
    return fr[a] if f < 0.02 else Image.blend(fr[a], fr[a + 1], f)

def kb(img, z, cx=0.5, cy=0.5, size=(1080, 608)):
    w, h = 640 / z, 360 / z; x0 = clamp(cx * 640 - w / 2, 0, 640 - w); y0 = clamp(cy * 360 - h / 2, 0, 360 - h)
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize(size, Image.BICUBIC)
def blurred_bg(img, kind=0):
    c = img.crop((219, 0, 421, 360)).resize((135, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC)
    c = Image.blend(c, Image.new("RGB", (W, H), (10, 16, 48)), 0.62); return c

def network(base, t, y0=1230, y1=1700):
    d = ImageDraw.Draw(base, "RGBA"); rnd = random.Random(3); pts = []
    for i in range(18):
        bx, by = rnd.uniform(60, W - 60), rnd.uniform(y0, y1); ph = rnd.uniform(0, 6.28); pts.append((bx + 28 * math.sin(t * .9 + ph), by + 22 * math.cos(t * 1.1 + ph)))
    for i, a in enumerate(pts):
        for j in range(i + 1, len(pts)):
            b = pts[j]; dist = math.hypot(a[0] - b[0], a[1] - b[1])
            if dist < 330:
                al = int(120 * (1 - dist / 330)); d.line([a, b], fill=(90, 200, 255, al), width=3)
                u = (t * 0.6 + i * .13 + j * .07) % 1.0; px, py = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 214, 10, int(220 * (1 - dist / 330))))
    for (x, y) in pts:
        r = 9 + 3 * math.sin(t * 4 + x); d.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], fill=(60, 160, 255, 45)); d.ellipse([x - r, y - r, x + r, y + r], fill=(160, 230, 255, 235))

def frame_box(img, t, accent=GOLD):
    box = img.convert("RGBA"); m = Image.new("L", box.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, box.width - 1, box.height - 1], 40, fill=255); box.putalpha(m)
    pad = 12; out = Image.new("RGBA", (box.width + 2 * pad, box.height + 2 * pad), (0, 0, 0, 0)); ImageDraw.Draw(out).rounded_rectangle([0, 0, out.width - 1, out.height - 1], 52, fill=accent + (255,)); out.alpha_composite(box, (pad, pad)); return out

def scene_bg(t, photo, kind):
    base = blurred_bg(photo)
    r = rays(t, (90, 180, 255) if kind % 2 else (255, 200, 90), n=12, alpha=22, cy=950); base.paste(r.convert("RGB"), (0, 0), r.split()[3])
    for (c, rad, ax, ay, sp) in [((60, 140, 255), 760, .2, .15, .4), ((255, 90, 120), 700, .85, .9, .35)]:
        put(base, glw(c, rad, 110), W * ax + 100 * math.sin(t * sp), H * ay + 80 * math.cos(t * sp * 1.3), 1.0, 0.55)
    network(base, t); sparks(base, t, 0.8); return base

# scene: (t0, t1, mode, src range / frame, zoom params, head, sub, accent)
SCENES = [
    dict(t0=0.0, t1=3.0, mode="clip", s0=0.0, s1=1.9, z=(1.0, 1.28), c=(0.5, 0.5), head="الذكاء الاصطناعي", sub="المستقبل لا ينتظر!", hc=YEL, accent=GOLD),
    dict(t0=3.0, t1=6.0, mode="clip", s0=3.5, s1=5.9, z=(1.05, 1.35), c=(0.62, 0.45), head="لقاء علمي حيّ", sub="تعلّم · ناقش · اكتشف", hc=WHITE, accent=CYAN),
    dict(t0=6.0, t1=8.5, mode="freeze", f=8.6, z=(1.0, 1.9), c=(0.36, 0.34), head="ابتكر مع الذكاء الاصطناعي", sub="أدوات جديدة… فرص جديدة", hc=YEL, accent=GOLD),
    dict(t0=8.5, t1=12.5, mode="clip", s0=9.1, s1=12.5, z=(1.0, 1.22), c=(0.5, 0.55), head="اكتسب مهارات المستقبل", sub="قاعة مليئة بالشغف", hc=WHITE, accent=(255, 90, 110)),
    dict(t0=12.5, t1=15.0, mode="freeze", f=12.3, z=(1.0, 1.55), c=(0.28, 0.5), head="هذه مجرد البداية", sub="والقادم أكبر", hc=YEL, accent=CYAN),
    dict(t0=15.0, t1=19.0, mode="freeze", f=1.0, z=(1.3, 1.0), c=(0.5, 0.45), head="المستقبل يبدأ الآن", sub="كن جزءاً من الرحلة", hc=YEL, accent=GOLD, cta=True),
]
def scene_img(sc, lt):
    u = lt / (sc["t1"] - sc["t0"])
    ts = sc["f"] if sc["mode"] == "freeze" else sc["s0"] + (sc["s1"] - sc["s0"]) * u
    full = src(ts); z = sc["z"][0] + (sc["z"][1] - sc["z"][0]) * ease_io(u)
    return full, kb(full, z, *sc["c"])

def render(f):
    t = f / FPS; i = max(k for k, s in enumerate(SCENES) if t >= s["t0"] - 1e-9); sc = SCENES[i]; lt = t - sc["t0"]
    full, fg = scene_img(sc, lt); base = scene_bg(t, full, i)
    # footage window with slide-in from alternating sides
    inn = ease_out(lt / 0.5); off = (1 - inn) * (700 if i % 2 else -700)
    box = frame_box(fg, t, sc["accent"]); put(base, glw(sc["accent"], 760, 120), W / 2 + off, 900, 1, 0.8 * inn)
    put(base, box, W / 2 + off, 900, 1.0, clamp(inn * 2)); shine(base, (int(W / 2 - 540 + off), 596, int(W / 2 + 540 + off), 1204), lt, 0.9, 0.8)
    # captions
    head = text(sc["head"], LAL, 128 if len(sc["head"]) < 14 else 104, sc["hc"], 9, (20, 10, 60)); put(base, head, W / 2, 380, *pop(lt, 0.15, 0.5), rot=-2 * (1 - ease_out(lt / 0.6)))
    d = ImageDraw.Draw(base); u2 = ease_out((lt - 0.6) / 0.5); d.rounded_rectangle([W / 2 - 330 * u2, 478, W / 2 + 330 * u2, 490], 6, fill=sc["accent"])
    sub = text(sc["sub"], TAJ, 72, WHITE, 5); put(base, sub, W / 2, 1352, *pop(lt, 0.7, 0.45))
    if sc.get("cta"):
        sc_, al = pop(lt, 1.2, 0.5); pu = 1 + 0.05 * math.sin(lt * 7); put(base, pl(820, 190, GOLD, (255, 255, 255)), W / 2, 1560, sc_ * pu, al); put(base, text("انضم إلينا", LAL, 140, (20, 20, 90), 0, shadow=False), W / 2, 1552, sc_ * pu, al)
        shine(base, (W // 2 - 410, 1465, W // 2 + 410, 1655), lt, 1.0, 1.7); M.confetti(base, 0.0, lt)
    # AI chip badge + progress ticks
    put(base, ico("chip", ic_chip, 96, 96), 120, 150, 1.0, 1.0, rot=0)
    for k in range(len(SCENES)):
        on = k <= i; d.rounded_rectangle([200 + k * 120, 142, 200 + k * 120 + 100, 154], 6, fill=(255, 214, 10) if on else (255, 255, 255, 70) if False else (110, 110, 140))
    # transitions
    if lt < 0.3 and i > 0:
        z = 1.0 + 0.10 * (1 - ease_out(lt / 0.3)); w2, h2 = int(W / z), int(H / z); base = base.crop(((W - w2) // 2, (H - h2) // 2, (W + w2) // 2, (H + h2) // 2)).resize((W, H), Image.BILINEAR)
    for c in CUTS[:-1]:
        dd = t - c
        if 0 <= dd < 0.25: base = Image.blend(base, Image.new("RGB", (W, H), (255, 255, 255)), 0.7 * (1 - dd / 0.25) ** 1.5)
    if t < 0.4: base = Image.blend(base, Image.new("RGB", (W, H), (0, 0, 0)), 1 - t / 0.4)
    if t > TOTAL - 0.7: base = Image.blend(base, Image.new("RGB", (W, H), (0, 0, 0)), clamp((t - (TOTAL - 0.7)) / 0.7))
    return Image.composite(base, Image.new("RGB", (W, H), (0, 0, 0)), VIG.point(lambda v: 255 - int((255 - v) * 0.8)))

def chunk(args):
    a, b, n = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(B / f"ai_seg{n:02d}.mp4")]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(render(f).tobytes())
    p.stdin.close(); p.wait(); return n

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        for t in [0.5, 1.5, 2.8, 3.8, 5.2, 6.6, 7.8, 9.2, 11.0, 12.1, 13.2, 14.6, 15.4, 16.5, 18.0]: render(int(t * FPS)).resize((360, 640)).save(B / f"ai_pv_{t:05.1f}.png")
        sys.exit()
    n = int(TOTAL * FPS); chunks = [(i, min(n, i + 60), k) for k, i in enumerate(range(0, n, 60))]
    with Pool(4) as p: p.map(chunk, chunks)
    (B / "ai_list.txt").write_text("".join(f"file 'ai_seg{k:02d}.mp4'\n" for _, _, k in chunks))
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(B / "ai_list.txt"), "-i", str(B / "music_ai.wav"), "-map", "0:v", "-map", "1:a", "-t", str(TOTAL),
                        "-af", "afade=t=out:st=17.6:d=1.4", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(HERE / "Reel_AI_Future_Starts_Now.mp4")], capture_output=True, text=True)
    print(r.stderr[-1500:] or "done")
