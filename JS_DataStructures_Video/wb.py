"""Tiny whiteboard-animation engine: elements are drawn progressively (strokes, wiped text) with a marker pen."""
import math, random
from PIL import Image, ImageDraw, ImageFont

W, H, SS, FPS = 1280, 720, 2, 24
HERE = __import__("pathlib").Path(__file__).resolve().parent
FONTS = {"hand": str(HERE / "fonts/Intuitive.ttf"), "head": str(HERE / "fonts/AmaticSC-Bold.ttf"),
         "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"}
import os, re
AR_FONTS = {"hand": str(HERE / "fonts/PlaypenAr.ttf"), "head": str(HERE / "fonts/Rakkas-Regular.ttf")}
AR_SCALE = {"hand": 0.82, "head": 0.72}
_AR = re.compile("[\u0600-\u06FF]")
def has_ar(s): return bool(_AR.search(s))
PAPER = (250, 249, 244)
COL = dict(ink="1F2937", blue="2563EB", red="DC2626", green="16A34A", orange="EA580C", purple="7C3AED", teal="0D9488",
           yellow="FDE68A", lblue="DBEAFE", pink="FECACA", lgreen="BBF7D0", grey="9CA3AF", lpurple="E9D5FF")
THEMES = {
 "whiteboard": {},
 "dark": dict(paper=(17, 24, 39), b1=(31, 41, 55), b2=(55, 65, 81), col=dict(ink="F3F4F6", blue="60A5FA", red="F87171", green="4ADE80", orange="FB923C", purple="A78BFA", teal="2DD4BF", yellow="854D0E", lblue="1E3A8A", pink="7F1D1D", lgreen="14532D", lpurple="4C1D95", grey="9CA3AF")),
 "chalk": dict(paper=(30, 58, 50), b1=(120, 85, 50), b2=(150, 110, 70), col=dict(ink="F5F5F0", blue="8EC5FF", red="FF9A9A", green="A8F0B0", orange="FFC48A", purple="D0B4FF", teal="9AF0E0", yellow="6B6A2F", lblue="2F5D7A", pink="6B3A3A", lgreen="2F6B45", lpurple="4B3A6B", grey="B8C4BE")),
 "notebook": dict(paper=(253, 253, 250), b1=(214, 222, 238), b2=(232, 236, 246), grid=(205, 219, 242), col=dict(ink="1E3A8A", blue="2563EB", red="DC2626", green="15803D", orange="C2410C", purple="6D28D9", teal="0F766E")),
 "bold": dict(paper=(255, 214, 10), b1=(17, 24, 39), b2=(17, 24, 39), col=dict(ink="111827", blue="1D4ED8", red="B91C1C", green="166534", orange="C2410C", purple="5B21B6", teal="0F766E", yellow="FFFFFF", lblue="BFDBFE", pink="FCA5A5", lgreen="BBF7D0", lpurple="DDD6FE", grey="6B7280")),
}
import os as _os
THEME = THEMES[_os.environ.get("WB_THEME", "whiteboard")]
if THEME: PAPER = THEME["paper"]; COL.update(THEME["col"])
def rgb(c): return c if isinstance(c, tuple) else tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def lerp(c, a): c = rgb(COL.get(c, c)) if isinstance(c, str) else c; return tuple(int(PAPER[i] + (c[i] - PAPER[i]) * a) for i in range(3))
def ease(p): p = max(0.0, min(1.0, p)); return p * p * (3 - 2 * p)

_fc, _mc = {}, {}
def font(kind, size, ar=False):
    k = (kind, size, ar)
    if k not in _fc:
        if ar and kind in AR_FONTS:
            f = ImageFont.truetype(AR_FONTS[kind], int(size * AR_SCALE[kind] * SS), layout_engine=ImageFont.Layout.RAQM)
            if kind == "hand":
                try: f.set_variation_by_axes([600])
                except Exception: pass
        else: f = ImageFont.truetype(FONTS[kind], int(size * SS))
        _fc[k] = f
    return _fc[k]
def text_mask(s, kind, size):
    k = (s, kind, size)
    if k not in _mc:
        f = font(kind, size, has_ar(s)); l, t, r, b = f.getbbox(s)
        m = Image.new("L", (max(r, 1) + 8 * SS, int(size * 1.5 * SS)), 0)
        ImageDraw.Draw(m).text((2 * SS, int(size * 0.2 * SS)), s, font=f, fill=255)
        _mc[k] = m
    return _mc[k]
def text_width(s, kind, size): return text_mask(s, kind, size).size[0] / SS - 8

def wobble(pts, amp, seed, step=9):
    rnd = random.Random(seed); ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    out, s = [], 0.0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-6; n = max(1, int(L / step)); nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        for i in range(n):
            u = i / n; x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u; s2 = s + u * L
            o = amp * (math.sin(s2 / 23 + ph[0]) + 0.5 * math.sin(s2 / 9 + ph[1]))
            out.append((x + nx * o, y + ny * o))
        s += L
    out.append(pts[-1]); return out
def bez(p0, p1, p2, p3, n=24):
    return [tuple((1 - t) ** 3 * p0[i] + 3 * (1 - t) ** 2 * t * p1[i] + 3 * (1 - t) * t * t * p2[i] + t ** 3 * p3[i] for i in (0, 1)) for t in [k / n for k in range(n + 1)]]
def ellipse_pts(cx, cy, rx, ry, a0=-100, a1=265, n=48):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)) * (1 + 0.012 * k / n), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]

def plen(pl): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pl, pl[1:]))
def prefix(pl, frac):
    tot = plen(pl) * frac; out = [pl[0]]; acc = 0.0
    for a, b in zip(pl, pl[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if acc + L >= tot:
            u = (tot - acc) / L if L else 0; out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)); return out
        out.append(b); acc += L
    return out

class El:
    def __init__(self, kind, **kw):
        self.kind = kind; self.t0 = 0; self.dur = 0.5; self.vanish = None; self.moves = []; self.fade_in = False; self.__dict__.update(kw)
    def offset(s, t):
        ox = oy = 0.0
        for (a, b, dx, dy) in s.moves:
            u = ease((t - a) / max(1e-6, b - a)); ox += dx * u; oy += dy * u
        return ox, oy
    def prog(s, t): return 0.0 if t < s.t0 else (1.0 if t >= s.t0 + s.dur else ease((t - s.t0) / s.dur))
    def alive(s, t): return t >= s.t0 and (s.vanish is None or t < s.vanish)

class Scene:
    def __init__(s, name): s.name = name; s.els = []; s.beats = []; s.t = 0.0; s.seed = 1
    def beat(s, caption, minimum=0.0): return Beat(s, caption, minimum)
    @property
    def total(s): return s.t

class Beat:
    def __init__(s, sc, caption, minimum):
        s.sc = sc; s.cap = caption; s.start = sc.t; s.cur = sc.t; s.last_start = sc.t
        words = len(caption.split()); s.need = max(minimum, words / 2.7 + 0.9) if caption else minimum
        sc.beats.append(s)
    def _add(s, el, dur, par=False, at=None):
        el.dur = dur
        el.t0 = (s.last_start if par else s.cur) if at is None else s.start + at
        s.last_start = el.t0; s.cur = max(s.cur, el.t0 + dur) if not par else max(s.cur, el.t0 + dur)
        s.sc.els.append(el); return el
    def wait(s, sec): s.cur += sec
    def end(s):
        s.sc.t = max(s.cur + 0.25, s.start + s.need); return s
    # ---- element constructors
    def path(s, strokes, color="ink", w=4, amp=1.6, par=False, at=None, dur=None, speed=520):
        s.sc.seed += 1
        st = [wobble(p, amp, s.sc.seed * 7 + i) if amp else p for i, p in enumerate(strokes)]
        L = sum(plen(p) for p in st); return s._add(El("path", strokes=st, color=color, w=w, total=L), dur or max(0.3, L / speed), par, at)
    def line(s, a, b, **k): return s.path([[a, b]], **k)
    def rect(s, x0, y0, x1, y1, **k): return s.path([[(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0 - 2, y0 + 1)]], **k)
    def ellipse(s, cx, cy, rx, ry, **k): return s.path([ellipse_pts(cx, cy, rx, ry)], amp=k.pop("amp", 1.2), **k)
    def curve(s, p0, p1, p2, p3, **k): return s.path([bez(p0, p1, p2, p3)], **k)
    def arrow(s, a, b, head=16, **k):
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); h1 = (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45)); h2 = (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))
        return s.path([[a, b], [h1, b, h2]], **k)
    def carrow(s, p0, p1, p2, p3, head=16, **k):
        pts = bez(p0, p1, p2, p3); a, b = pts[-3], pts[-1]; ang = math.atan2(b[1] - a[1], b[0] - a[0])
        h1 = (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45)); h2 = (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))
        return s.path([pts, [h1, b, h2]], **k)
    def cross(s, x, y, r=18, **k): return s.path([[(x - r, y - r), (x + r, y + r)], [(x + r, y - r), (x - r, y + r)]], color=k.pop("color", "red"), w=k.pop("w", 6), **k)
    def check(s, x, y, r=18, **k): return s.path([[(x - r, y), (x - r / 3, y + r * 0.8), (x + r, y - r * 0.9)]], color=k.pop("color", "green"), w=k.pop("w", 7), **k)
    def under(s, x0, x1, y, **k): return s.path([[(x0, y), ((x0 + x1) / 2, y + 3), (x1, y - 1)]], **k)
    def fill(s, x0, y0, x1, y1, color="yellow", par=False, at=None, dur=0.4):
        return s._add(El("fill", box=(x0, y0, x1, y1), color=color), dur, par, at)
    def text(s, x, y, st, size=40, kind="hand", color="ink", anchor="l", par=False, at=None, dur=None, mirror=True):
        if has_ar(st) and mirror and anchor in ("l", "r"): x = W - x; anchor = "r" if anchor == "l" else "l"
        w = text_width(st, kind, size); x0 = x - w / 2 if anchor == "c" else (x - w if anchor == "r" else x)
        return s._add(El("text", x=x0, y=y, s=st, size=size, fk=kind, color=color, w=w, rtl=has_ar(st)), dur or max(0.35, len(st) * 0.04 * (size / 40) ** 0.5), par, at)
    def pop(s, el, dur=0.01):  # make an element visible instantly (still honours t0)
        return el
    def vanish(s, el, at=None): el.vanish = s.cur if at is None else s.start + at
    def move(s, el, dx, dy, dur=0.6, at=None):
        t0 = s.cur if at is None else s.start + at; el.moves.append((t0, t0 + dur, dx, dy)); s.cur = max(s.cur, t0 + dur)
    def fade_in(s, el): el.fade_in = True; return el

# ---------------- rendering ----------------
def paper_bg():
    im = Image.new("RGB", (W * SS, H * SS), PAPER); d = ImageDraw.Draw(im)
    if THEME.get("grid"):
        for x in range(0, W, 32): d.line([(x * SS, 0), (x * SS, H * SS)], fill=THEME["grid"], width=SS)
        for y in range(0, H, 32): d.line([(0, y * SS), (W * SS, y * SS)], fill=THEME["grid"], width=SS)
        d.line([(70 * SS, 0), (70 * SS, H * SS)], fill=(240, 150, 150), width=2 * SS)
    d.rectangle([0, 0, W * SS - 1, H * SS - 1], outline=THEME.get("b1", (210, 207, 198)), width=10 * SS)
    d.rectangle([0, 0, W * SS - 1, H * SS - 1], outline=THEME.get("b2", (226, 223, 215)), width=4 * SS)
    return im
_BG = None
def render(sc, t, caption=None, fade=0.0, notext=False, size=None):
    global _BG
    if _BG is None: _BG = paper_bg()
    im = _BG.copy(); d = ImageDraw.Draw(im); pen = None
    for el in sorted(sc.els, key=lambda e: 0 if e.kind == "fill" else 1):
        if not el.alive(t): continue
        p = el.prog(t); ox, oy = el.offset(t)
        if p <= 0: continue
        a = ease((t - el.t0) / 0.35) if el.fade_in else 1.0
        if el.kind == "path":
            col = lerp(el.color, a); drawn = 0.0; target = el.total * p
            for st in el.strokes:
                L = plen(st)
                if L <= 0: continue
                if drawn >= target - 1e-6 and p < 1: break
                pl = st if drawn + L <= target + 1e-6 else prefix(st, (target - drawn) / L)
                pts = [((x + ox) * SS, (y + oy) * SS) for x, y in pl]
                if len(pts) > 1: d.line(pts, fill=col, width=int(el.w * SS), joint="curve")
                r = el.w * SS / 2
                for q in (pts[0], pts[-1]): d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=col)
                if drawn + L > target and p < 1: pen = (pts[-1][0] / SS, pts[-1][1] / SS, el.color)
                drawn += L
        elif el.kind == "fill":
            x0, y0, x1, y1 = el.box
            d.rounded_rectangle([(x0 + ox) * SS, (y0 + oy) * SS, (x1 + ox) * SS, (y1 + oy) * SS], 10 * SS, fill=lerp(el.color, ease(p)))
        elif el.kind == "text":
            if notext: continue
            m = text_mask(el.s, el.fk, el.size); full = m.size[0]
            cw = int(full * p) if p < 1 else full
            if cw > 0:
                if el.rtl: piece = m.crop((full - cw, 0, full, m.size[1])); px0 = int((el.x + ox) * SS) - 2 * SS + (full - cw)
                else: piece = m.crop((0, 0, cw, m.size[1])); px0 = int((el.x + ox) * SS) - 2 * SS
                im.paste(Image.new("RGB", piece.size, lerp(el.color, a)), (px0, int((el.y + oy) * SS - el.size * 0.7 * SS)), piece)
            if p < 1: pen = ((el.x + ox) + ((full - cw) if el.rtl else cw) / SS - 6, el.y + oy + el.size * 0.1, el.color)
    if pen:  # marker pen at the drawing point
        x, y, c = pen; x *= SS; y *= SS
        body = [(x + 4 * SS, y - 3 * SS), (x + 20 * SS, y - 36 * SS), (x + 34 * SS, y - 28 * SS), (x + 14 * SS, y + 2 * SS)]
        d.polygon([(px + 3 * SS, py + 4 * SS) for px, py in body], fill=(215, 212, 203))
        d.polygon(body, fill=(55, 65, 81)); d.polygon([(x, y), body[0], body[3]], fill=rgb(lerp(c, 1.0)))
        d.line([body[1], (x + 60 * SS, y - 78 * SS)], fill=(55, 65, 81), width=13 * SS)
    if notext: pen = None
    out = im.resize(size or (W, H), Image.LANCZOS)
    if caption: cap_bar(out, caption)
    if fade > 0: out = Image.blend(out, Image.new("RGB", (W, H), PAPER), min(1.0, fade))
    return out

def cap_bar(img, s):
    d = ImageDraw.Draw(img, "RGBA"); ar = has_ar(s)
    if ar:
        f = ImageFont.truetype(AR_FONTS["hand"], 24, layout_engine=ImageFont.Layout.RAQM)
        try: f.set_variation_by_axes([500])
        except Exception: pass
    else: f = ImageFont.truetype(FONTS["hand"], 27)
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= 1100: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    h = 22 + 36 * len(lines); y0 = H - 26 - h
    d.rounded_rectangle([80, y0, W - 80, H - 26], 18, fill=(31, 41, 55, 232))
    for i, ln in enumerate(lines): d.text((W // 2, y0 + 12 + i * 36 + 17), ln, font=f, fill=(250, 249, 244), anchor="mm")
