#!/usr/bin/env python3
"""Animated explainer for the Bellman-Ford algorithm: PIL scenes -> ffmpeg cross-fades + generated music.
Run: python3 make_video.py   (writes build/frames/*.png, build/music.wav and Dijkstra_Explained.mp4)"""
import math, subprocess, sys, json, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
B = HERE / "build"; FR = B / "frames"; FR.mkdir(parents=True, exist_ok=True)
W, H, S = 1920, 1080, 2
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
def font(sz, w="Regular"): return ImageFont.truetype(F % w, int(sz * S))
def mono(sz): return ImageFont.truetype(MONO, int(sz * S))

C = dict(bg1="0B1220", bg2="14223D", panel="16233F", line="2B3C5E", text="F1F5F9", dim="94A3B8", teal="2DD4BF", amber="F59E0B",
         green="22C55E", red="F87171", indigo="818CF8", node="1E2B47", nodeb="52668F")
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

# ---------------- graph + algorithm ----------------
POS = {"A": (170, 500), "B": (560, 250), "C": (560, 750), "D": (940, 520), "E": (1060, 250)}
ED = [("D", "E", -2), ("B", "E", 7), ("B", "D", 3), ("C", "D", 6), ("C", "B", -3), ("A", "B", 4), ("A", "C", 5)]  # fixed scan order
INF = math.inf
ORDER = "ABCDE"
def simulate():
    dist = {n: INF for n in POS}; prev = {n: None for n in POS}; dist["A"] = 0
    events = []  # (pass, edge index, u, v, w, improved, dist, prev)
    for p in range(1, 5):
        for k, (u, v, w) in enumerate(ED):
            imp = dist[u] != INF and dist[u] + w < dist[v]
            if imp: dist[v] = dist[u] + w; prev[v] = u
            events.append((p, k, u, v, w, imp, dict(dist), dict(prev)))
    extra = any(dist[u] != INF and dist[u] + w < dist[v] for u, v, w in ED)
    return events, dist, prev, extra
EVENTS, FDIST, FPREV, NEG = simulate()
assert FDIST == {"A": 0, "B": 2, "C": 5, "D": 5, "E": 3}, FDIST
assert FPREV == {"A": None, "B": "C", "C": "A", "D": "B", "E": "D"} and not NEG
IMPROVING = [(e[0], e[2], e[3]) for e in EVENTS if e[5]]
assert IMPROVING == [(1,"A","B"),(1,"A","C"),(2,"B","E"),(2,"B","D"),(2,"C","B"),(3,"D","E"),(3,"B","D"),(4,"D","E")], IMPROVING

# ---------------- drawing helpers ----------------
def new_canvas():
    img = Image.new("RGB", (W * S, H * S), rgb(C["bg1"]))
    px = Image.new("RGB", (1, 256)); 
    top, bot = rgb(C["bg1"]), rgb(C["bg2"])
    for y in range(256): px.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * y / 255) for i in range(3)))
    img = px.resize((W * S, H * S), Image.BILINEAR)
    return img, ImageDraw.Draw(img)

def P(x, y): return (x * S, y * S)
def rrect(d, box, r, fill=None, outline=None, width=2):
    d.rounded_rectangle([box[0]*S, box[1]*S, box[2]*S, box[3]*S], r*S, fill=fill and rgb(fill) if isinstance(fill, str) else fill, outline=outline and rgb(outline) if isinstance(outline, str) else outline, width=width*S)
def text(d, xy, s, f, fill, anchor="la"):
    d.text(P(*xy), s, font=f, fill=rgb(fill), anchor=anchor)
def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw * S: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def header(d, idx, total, label):
    text(d, (60, 44), "Bellman–Ford Algorithm", font(30, "Bold"), C["text"])
    text(d, (60, 86), label, font(22, "Medium"), C["teal"])
    # progress bar
    rrect(d, (1360, 56, 1860, 66), 5, fill=C["line"])
    rrect(d, (1360, 56, 1360 + 500 * idx / max(1, total - 1), 66), 5, fill=C["teal"])

def caption(d, s):
    f = font(36, "Medium")
    lines = wrap(d, s, f, 1700)
    h = 36 + len(lines) * 52
    y0 = 1040 - h
    rrect(d, (60, y0, 1860, 1040), 26, fill="0F1A30", outline=C["line"], width=2)
    for i, ln in enumerate(lines):
        text(d, (100, y0 + 18 + i * 52), ln, f, C["text"])

def arrow_head(d, p, q, color, size=18):
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    pts = [q, (q[0] - size * math.cos(ang - 0.45), q[1] - size * math.sin(ang - 0.45)), (q[0] - size * math.cos(ang + 0.45), q[1] - size * math.sin(ang + 0.45))]
    d.polygon([P(*x) for x in pts], fill=rgb(color))

def draw_graph(d, current=None, dist=None, prev=None, hl=None, path=None, flash=None, edges=ED, pos=POS, show_dist=True, r=46):
    tree = set((u, v) for v, u in (prev or {}).items() if u)
    pathset = set(zip(path, path[1:])) if path else set()
    for (a, b, w) in edges:
        col, wd = C["line"], 6
        if (a, b) in tree: col, wd = "3B82A0", 8
        if (a, b) in pathset: col, wd = C["green"], 12
        if hl and (a, b) == (hl[0], hl[1]): col, wd = (C["teal"] if hl[2] else C["red"]), 12
        p, q = pos[a], pos[b]
        L = math.hypot(q[0] - p[0], q[1] - p[1]); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        p2 = (p[0] + ux * (r + 6), p[1] + uy * (r + 6)); q2 = (q[0] - ux * (r + 22), q[1] - uy * (r + 22))
        d.line([P(*p2), P(*q2)], fill=rgb(col), width=wd * S)
        arrow_head(d, p2, (q[0] - ux * (r + 4), q[1] - uy * (r + 4)), col, 26)
    for (a, b, w) in edges:
        mx, my = (pos[a][0] * 0.45 + pos[b][0] * 0.55), (pos[a][1] * 0.45 + pos[b][1] * 0.55)
        on = hl and (a, b) == (hl[0], hl[1])
        neg = w < 0
        rrect(d, (mx - 34, my - 22, mx + 34, my + 22), 14, fill="0B1220" if on else C["bg2"], outline=C["amber"] if on else (C["red"] if neg else C["line"]), width=2)
        text(d, (mx, my), str(w).replace("-", "−"), font(26, "Bold"), C["amber"] if on else (C["red"] if neg else C["text"]), "mm")
    for n, (x, y) in pos.items():
        if path and n in path: fill, ring, tc = C["green"], "BBF7D0", "062B14"
        elif n == current: fill, ring, tc = C["amber"], "FDE68A", "1F1300"
        else: fill, ring, tc = C["node"], C["nodeb"], C["text"]
        if n == flash: ring = C["teal"]
        if n == current or n == flash or (path and n in path):
            d.ellipse([(x - r - 6) * S, (y - r - 6) * S, (x + r + 6) * S, (y + r + 6) * S], fill=rgb(ring))
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=rgb(fill), outline=rgb(ring), width=4 * S)
        text(d, (x, y), n, font(40, "Bold"), tc, "mm")
        if show_dist and dist is not None:
            ds = "∞" if dist[n] == INF else str(dist[n]).replace("-", "−")
            bx = (x, y - 78 if n in ('B', 'E') and pos is POS else y + 78)
            rrect(d, (bx[0] - 34, bx[1] - 20, bx[0] + 34, bx[1] + 20), 12, fill="0B1220", outline=C["teal"] if n == flash else C["line"], width=2)
            text(d, bx, ds, font(26, "Bold"), C["teal"] if n == flash else C["text"], "mm")

def draw_table(d, current, dist, prev, flash=None, active=None):
    x0, y0, x1 = 1180, 140, 1860
    rrect(d, (x0, y0, x1, y0 + 80 + 5 * 66 + 14), 24, fill=C["panel"], outline=C["line"], width=2)
    cols = [x0 + 40, x0 + 250, x0 + 470]
    for cx, lab in zip(cols, ["Node", "Distance", "Previous"]): text(d, (cx, y0 + 36), lab, font(24, "SemiBold"), C["dim"], "lm")
    d.line([P(x0 + 24, y0 + 70), P(x1 - 24, y0 + 70)], fill=rgb(C["line"]), width=2 * S)
    for i, n in enumerate(ORDER):
        y = y0 + 80 + i * 66
        if n == flash: rrect(d, (x0 + 14, y + 3, x1 - 14, y + 61), 14, fill="134E4A", outline=C["teal"], width=2)
        text(d, (cols[0], y + 32), n, font(32, "Bold"), C["text"], "lm")
        ds = "∞" if dist[n] == INF else str(dist[n]).replace("-", "−")
        text(d, (cols[1], y + 32), ds, font(32, "Bold"), C["teal"] if n == flash else C["text"], "lm")
        text(d, (cols[2], y + 32), prev[n] or "–", font(32, "Medium"), C["dim"] if not prev[n] else C["text"], "lm")
    # edge scan order chips
    ty = y0 + 80 + 5 * 66 + 50
    text(d, (x0, ty), "Edge scan order", font(24, "SemiBold"), C["dim"], "lm")
    for k, (u, v, w) in enumerate(ED):
        cx = x0 + (k % 4) * 172; cy = ty + 30 + (k // 4) * 70
        on = active == k
        rrect(d, (cx, cy, cx + 160, cy + 58), 14, fill="3A2A07" if on else C["panel"], outline=C["amber"] if on else C["line"], width=2)
        text(d, (cx + 80, cy + 29), f"{u}→{v} ({str(w).replace('-', '−')})", font(23, "SemiBold"), C["amber"] if on else C["text"], "mm")

def finish(img, name):
    img = img.resize((W, H), Image.LANCZOS); img.save(FR / name); return FR / name

# ---------------- scenes ----------------
TOTAL_GUESS = 23
def scene_title():
    img, d = new_canvas()
    for (a, b, w) in ED: d.line([P(POS[a][0] + 700, POS[a][1] - 100), P(POS[b][0] + 700, POS[b][1] - 100)], fill=rgb("1F3354"), width=6 * S)
    for n, (x, y) in POS.items():
        x += 700; y -= 100
        d.ellipse([(x - 40) * S, (y - 40) * S, (x + 40) * S, (y + 40) * S], fill=rgb("1B2C4D"), outline=rgb("2F4A7A"), width=4 * S)
    rrect(d, (120, 330, 520, 384), 27, fill=C["amber"])
    text(d, (320, 357), "ALGORITHMS EXPLAINED", font(22, "Bold"), "1F1300", "mm")
    text(d, (120, 430), "Bellman–Ford", font(116, "Bold"), C["text"])
    text(d, (120, 570), "Algorithm", font(116, "Bold"), C["teal"])
    text(d, (124, 730), "Shortest paths that can handle negative edge weights", font(36), C["dim"])
    return finish(img, "00_title.png")
def scene_problem():
    img, d = new_canvas(); header(d, 1, TOTAL_GUESS, "The problem")
    dist = {n: INF for n in POS}; draw_graph(d, show_dist=False)
    rrect(d, (1180, 140, 1860, 820), 24, fill=C["panel"], outline=C["line"], width=2)
    text(d, (1220, 190), "The question", font(32, "Bold"), C["teal"])
    for i, ln in enumerate(wrap(d, "Arrows are one-way roads. Each number is a cost, and a negative number (in red) is a gain, such as a discount or a refund.", font(30), 600)): text(d, (1220, 250 + i * 44), ln, font(30), C["text"])
    for i, ln in enumerate(wrap(d, "From A, what is the cheapest route to every other node, even with negative edges?", font(34, "SemiBold"), 600)): text(d, (1220, 520 + i * 50), ln, font(34, "SemiBold"), C["amber"])
    return finish(img, "01_problem.png")
def scene_idea():
    img, d = new_canvas(); header(d, 2, TOTAL_GUESS, "The big idea")
    cards = [("1", "Start at the source", "Its distance is 0. Every other node starts at ∞ (unknown)."), ("2", "Relax every edge, V − 1 times", "Scan all edges. If dist[u] + w beats dist[v], update v. Repeat for V − 1 passes."), ("3", "Check once more", "If any edge can still be improved, a negative cycle exists and no shortest path is defined.")]
    for i, (n, t1, t2) in enumerate(cards):
        x0 = 60 + i * 610; y0 = 190
        rrect(d, (x0, y0, x0 + 580, y0 + 560), 28, fill=C["panel"], outline=C["line"], width=2)
        d.ellipse([(x0 + 40) * S, (y0 + 40) * S, (x0 + 120) * S, (y0 + 120) * S], fill=rgb([C["teal"], C["indigo"], C["amber"]][i]))
        text(d, (x0 + 80, y0 + 80), n, font(44, "Bold"), "0B1220", "mm")
        for j, ln in enumerate(wrap(d, t1, font(40, "Bold"), 500)): text(d, (x0 + 40, y0 + 160 + j * 54), ln, font(40, "Bold"), C["text"])
        for j, ln in enumerate(wrap(d, t2, font(31), 500)): text(d, (x0 + 40, y0 + 330 + j * 44), ln, font(31), C["dim"])
    text(d, (960, 800), "No “closest first” rule: it simply keeps improving until nothing changes.", font(36, "SemiBold"), C["teal"], "mm")
    return finish(img, "02_idea.png")

def frame(name, idx, label, dist, prev, hl=None, flash=None, active=None, current=None):
    img, d = new_canvas(); header(d, idx, TOTAL_GUESS, label)
    draw_graph(d, current, dist, prev, hl=hl, flash=flash); draw_table(d, current, dist, prev, flash, active)
    return finish(img, name)
def scene_done():
    img, d = new_canvas(); header(d, 17, TOTAL_GUESS, "Result")
    draw_graph(d, None, FDIST, FPREV); draw_table(d, None, FDIST, FPREV)
    return finish(img, "90_done.png")
def scene_path():
    img, d = new_canvas(); header(d, 18, TOTAL_GUESS, "Reading the path")
    draw_graph(d, None, FDIST, FPREV, path=["A", "C", "B", "D", "E"]); draw_table(d, None, FDIST, FPREV)
    return finish(img, "91_path.png")
def scene_negcycle():
    img, d = new_canvas(); header(d, 19, TOTAL_GUESS, "Negative cycles")
    pos = {"X": (360, 330), "Y": (800, 330), "Z": (580, 700)}
    edges = [("X", "Y", 1), ("Y", "Z", -3), ("Z", "X", 1)]
    draw_graph(d, edges=edges, pos=pos, show_dist=False)
    rrect(d, (1180, 140, 1860, 820), 24, fill=C["panel"], outline=C["line"], width=2)
    text(d, (1220, 190), "A cycle that pays you", font(34, "Bold"), C["red"])
    y = 260
    for ln in wrap(d, "Going around X → Y → Z → X costs 1 + (−3) + 1 = −1.", font(32), 600): text(d, (1220, y), ln, font(32), C["text"]); y += 46
    y += 20
    for ln in wrap(d, "Every lap makes the total cheaper, so the “shortest” path never ends.", font(32), 600): text(d, (1220, y), ln, font(32), C["text"]); y += 46
    y += 20
    for ln in wrap(d, "Bellman–Ford spots this: after V − 1 passes, an edge can still be improved.", font(32, "SemiBold"), 600): text(d, (1220, y), ln, font(32, "SemiBold"), C["amber"]); y += 46
    return finish(img, "92_negcycle.png")
def scene_compare():
    img, d = new_canvas(); header(d, 20, TOTAL_GUESS, "Bellman–Ford vs Dijkstra")
    rows = [("", "Bellman–Ford", "Dijkstra"), ("Negative edge weights", "Allowed", "Not allowed"), ("Negative cycles", "Detected", "Not handled"), ("Strategy", "Relax all edges, V − 1 passes", "Visit the closest node first"), ("Time", "O(V · E)", "O((V + E) log V) with a heap")]
    x = [100, 640, 1240]; y0 = 170
    for i, r in enumerate(rows):
        y = y0 + i * 130
        rrect(d, (80, y, 1840, y + 112), 22, fill=C["blue"] if False else (C["panel"] if i else "0F1A30"), outline=C["line"], width=2)
        for j, t in enumerate(r):
            f = font(34 if i else 30, "Bold" if (i == 0 or j == 0) else "Medium")
            col = C["dim"] if i == 0 else (C["text"] if j == 0 else (C["teal"] if j == 1 else C["amber"]))
            text(d, (x[j], y + 56), t, f, col, "lm")
    return finish(img, "93_compare.png")
def scene_code():
    img, d = new_canvas(); header(d, 21, TOTAL_GUESS, "In code")
    rrect(d, (60, 150, 1260, 840), 26, fill="0B1220", outline=C["line"], width=2)
    code = ["dist[source] = 0;  all other dist = ∞", "", "repeat V − 1 times:", "    for each edge (u, v, w):", "        if dist[u] + w < dist[v]:", "            dist[v] = dist[u] + w", "            prev[v] = u", "", "for each edge (u, v, w):", "    if dist[u] + w < dist[v]:", "        report “negative cycle”"]
    for i, ln in enumerate(code): text(d, (100, 190 + i * 56), ln, mono(31), "E2E8F0")
    rrect(d, (1320, 150, 1860, 840), 26, fill=C["panel"], outline=C["line"], width=2)
    text(d, (1360, 196), "Good to know", font(32, "Bold"), C["teal"])
    notes = ["Why V − 1 passes? A shortest path has at most V − 1 edges, and each pass extends correct distances by at least one edge.", "Cost: V − 1 passes over E edges is O(V · E).", "You can stop early if a whole pass changes nothing."]
    y = 262
    for nt in notes:
        for ln in wrap(d, nt, font(28), 450): text(d, (1360, y), ln, font(28), C["text"]); y += 38
        y += 22
    return finish(img, "94_code.png")
def scene_recap():
    img, d = new_canvas(); header(d, 22, TOTAL_GUESS, "Recap")
    items = [("Start", "source = 0, everything else = ∞"), ("Relax", "every edge, and repeat for V − 1 passes"), ("Check", "one more pass: any improvement means a negative cycle"), ("Read", "follow prev[] backwards to rebuild each shortest path")]
    for i, (a, b) in enumerate(items):
        y = 190 + i * 150
        rrect(d, (120, y, 1800, y + 120), 26, fill=C["panel"], outline=C["line"], width=2)
        d.ellipse([160 * S, (y + 24) * S, 232 * S, (y + 96) * S], fill=rgb([C["teal"], C["amber"], C["indigo"], C["green"]][i]))
        text(d, (196, y + 60), str(i + 1), font(38, "Bold"), "0B1220", "mm")
        text(d, (270, y + 60), a, font(46, "Bold"), C["text"], "lm")
        text(d, (520, y + 62), b, font(36), C["dim"], "lm")
    return finish(img, "95_recap.png")

def words(s): return len(s.split())
def dur_for(cap, minimum=4.2): return max(minimum, words(cap) / 2.5 + 1.6)

def build_scenes():
    S_ = []
    def add(p, cap, minimum=4.2): S_.append(dict(png=p, cap=cap, dur=dur_for(cap, minimum)))
    def captioned(path, cap):
        im = Image.open(path).convert("RGB"); big = im.resize((W * S, H * S), Image.LANCZOS); d = ImageDraw.Draw(big); caption(d, cap)
        out = path.with_name(path.stem + "_c.png"); big.resize((W, H), Image.LANCZOS).save(out); return out
    def A(path, cap, minimum=4.2): add(captioned(path, cap), cap, minimum)
    add(scene_title(), "title", 5.0)
    A(scene_problem(), "Some edges have negative costs, like a discount or a refund. We want the cheapest route from A to every node, even then. A greedy “closest first” rule can fail here; Bellman–Ford does not.", 8.0)
    A(scene_idea(), "The idea: set the source to 0, then relax every edge again and again, V minus 1 times. One last check reveals negative cycles.", 7.5)
    inf = {n: INF for n in POS}; inf["A"] = 0; none = {n: None for n in POS}
    A(frame("03_init.png", 3, "Setup", inf, none, flash="A"), "Setup: A is the source at 0, everything else is ∞. The seven edges are scanned in this fixed order, every pass.", 7.0)
    starts = {1: "Pass 1: scan all 7 edges in order. Edges that start at a node still at ∞ cannot help yet.",
              2: "Pass 2: scan every edge again, now that B and C have values.",
              3: "Pass 3: B is now 2, so improvements can travel one edge further.",
              4: "Pass 4, the last of V − 1 = 4 passes. D changed last time, so E may still improve."}
    caps = {(1, "A", "B"): "Edge A→B: 0 + 4 = 4 beats ∞, so B = 4.",
            (1, "A", "C"): "Edge A→C: 0 + 5 = 5 beats ∞, so C = 5. Pass 1 is over.",
            (2, "B", "E"): "Edge B→E: 4 + 7 = 11 beats ∞, so E = 11.",
            (2, "B", "D"): "Edge B→D: 4 + 3 = 7 beats ∞, so D = 7.",
            (2, "C", "B"): "Edge C→B: 5 + (−3) = 2 beats 4, so B improves to 2. The negative edge pays off.",
            (3, "D", "E"): "Edge D→E: 7 + (−2) = 5 beats 11, so E = 5.",
            (3, "B", "D"): "Edge B→D: 2 + 3 = 5 beats 7, so D = 5.",
            (4, "D", "E"): "Edge D→E: 5 + (−2) = 3 beats 5, so E = 3."}
    idx = 4
    first_in_pass = {}
    for e in EVENTS:
        p, k, u, v, w, imp, dist, prev = e
        if p not in first_in_pass:
            first_in_pass[p] = True
            # state at start of pass = state before first event of pass
            before = [x for x in EVENTS if x[0] == p - 1][-1] if p > 1 else None
            ds, pv = (before[6], before[7]) if before else (inf, none)
            A(frame(f"1{p}_start.png", idx, f"Pass {p} of 4", ds, pv), starts[p], 4.6)
        if imp:
            dprev = EVENTS[EVENTS.index(e) - 1][6] if EVENTS.index(e) > 0 else inf
            pprev = EVENTS[EVENTS.index(e) - 1][7] if EVENTS.index(e) > 0 else none
            A(frame(f"1{p}_{k}_{u}{v}.png", idx, f"Pass {p} of 4", dist, prev, hl=(u, v, True), flash=v, active=k), caps[(p, u, v)], 4.4)
        idx = min(idx + 1, 16)
    A(frame("16_check.png", 16, "One extra pass", FDIST, FPREV), "One extra pass: no edge can improve any distance, so there is no negative cycle and these answers are final.", 6.0)
    A(scene_done(), "Final distances from A: B is 2, C is 5, D is 5 and E is 3. The Previous column remembers the best route.", 6.5)
    A(scene_path(), "Follow Previous backwards from E: D, B, C, A. The best route is A → C → B → D → E, costing 5 − 3 + 3 − 2 = 3.", 8.0)
    A(scene_negcycle(), "A negative cycle breaks shortest paths, because looping around it keeps lowering the cost. Bellman–Ford detects it.", 7.5)
    A(scene_compare(), "Compared with Dijkstra, Bellman–Ford is slower, but it allows negative weights and detects negative cycles.", 7.0)
    A(scene_code(), "In code it is two loops: V minus 1 passes over all edges, then one check pass for negative cycles.", 7.0)
    add(scene_recap(), "recap", 7.5)
    return S_

def main():
    scenes_ = build_scenes()
    # ffmpeg: still -> clip, xfade chain, music
    TD = 0.5
    inputs, filt, n = [], [], len(scenes_)
    for i, sc in enumerate(scenes_):
        dur = sc["dur"] + (TD if i < n - 1 else 0)
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", str(sc["png"])]
        filt.append(f"[{i}:v]scale=1920:1080,format=yuv420p,setsar=1,fps=30[v{i}]")
    # xfade chain
    trans = ["fade", "fade", "smoothleft", "fade"]
    cur, offset = "v0", 0.0
    for i in range(1, n):
        offset += scenes_[i - 1]["dur"]
        out = f"x{i}"
        filt.append(f"[{cur}][v{i}]xfade=transition={trans[i % len(trans)]}:duration={TD}:offset={offset:.3f}[{out}]")
        cur = out
    total = offset + scenes_[-1]["dur"]
    # music
    music = B / "music.wav"
    subprocess.run([sys.executable, "/home/user/Python/HTML_Fundamentals/video/make_music.py", f"{total + 2:.1f}", str(music)], check=True)
    cmd = ["ffmpeg", "-y", *inputs, "-i", str(music), "-filter_complex", ";".join(filt) + f";[{cur}]fade=t=out:st={total - 1.2:.2f}:d=1.2[vout];[{n}:a]volume=0.55,afade=t=in:st=0:d=2,afade=t=out:st={total - 2.5:.2f}:d=2.5,atrim=0:{total:.2f}[aout]",
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(HERE / "BellmanFord_Explained.mp4")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-2500:])
    print("scenes", n, "duration %.1fs" % total)
    (B / "captions.json").write_text(json.dumps([dict(i=i, dur=round(s["dur"], 2), cap=s["cap"]) for i, s in enumerate(scenes_)], indent=1, ensure_ascii=False))

main()
