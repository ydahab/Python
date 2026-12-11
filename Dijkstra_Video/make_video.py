#!/usr/bin/env python3
"""Animated explainer for Dijkstra's algorithm: PIL scenes -> ffmpeg cross-fades + generated music.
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
POS = {"A": (180, 500), "B": (420, 260), "D": (840, 260), "C": (600, 500), "E": (1030, 500), "F": (780, 740)}
EDGES = {("A","B"):7, ("A","C"):9, ("A","F"):14, ("B","C"):10, ("B","D"):15, ("C","D"):11, ("C","F"):2, ("D","E"):6, ("E","F"):9}
W_ = {}
for (a, b), w in EDGES.items(): W_[(a, b)] = W_[(b, a)] = w
NB = {n: sorted([b for (a, b) in W_ if a == n]) for n in POS}
INF = math.inf
ORDER = "ABCDEF"

def simulate():
    dist = {n: INF for n in POS}; prev = {n: None for n in POS}; dist["A"] = 0
    visited = []; steps = []
    while len(visited) < len(POS):
        u = min((n for n in ORDER if n not in visited), key=lambda n: (dist[n], n))
        steps.append(("pick", u, list(visited), dict(dist), dict(prev), None, None))
        for v in NB[u]:
            if v in visited: continue
            alt = dist[u] + W_[(u, v)]
            improved = alt < dist[v]
            old = dist[v]
            if improved: dist[v] = alt; prev[v] = u
            steps.append(("relax", u, list(visited), dict(dist), dict(prev), (u, v, alt, old, improved), v if improved else None))
        visited.append(u)
    return steps, dist, prev
STEPS, FDIST, FPREV = simulate()
assert FDIST == {"A": 0, "B": 7, "C": 9, "D": 20, "E": 20, "F": 11}, FDIST
assert FPREV["E"] == "F" and FPREV["F"] == "C" and FPREV["C"] == "A"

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
    text(d, (60, 44), "Dijkstra’s Algorithm", font(30, "Bold"), C["text"])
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

def draw_graph(d, visited=(), current=None, dist=None, prev=None, hl=None, path=None, show_dist=True, flash=None):
    # edges
    tree = set()
    if prev:
        for v, u in prev.items():
            if u: tree.add(frozenset((u, v)))
    pathset = set(frozenset(x) for x in zip(path, path[1:])) if path else set()
    for (a, b), w in EDGES.items():
        key = frozenset((a, b)); col, wd = C["line"], 6
        if key in tree: col, wd = "3B82A0", 8
        if key in pathset: col, wd = C["green"], 12
        if hl and key == frozenset(hl[:2]): col, wd = (C["teal"] if hl[4] else C["red"]), 12
        d.line([P(*POS[a]), P(*POS[b])], fill=rgb(col), width=wd * S)
    # weights
    for (a, b), w in EDGES.items():
        mx, my = (POS[a][0] + POS[b][0]) / 2, (POS[a][1] + POS[b][1]) / 2
        on = (hl and frozenset((a, b)) == frozenset(hl[:2]))
        rrect(d, (mx - 28, my - 22, mx + 28, my + 22), 14, fill=C["bg2"] if not on else "0B1220", outline=C["amber"] if on else C["line"], width=2)
        text(d, (mx, my), str(w), font(26, "Bold"), C["amber"] if on else C["text"], "mm")
    # nodes
    for n, (x, y) in POS.items():
        r = 46
        if path and n in path: fill, ring, tc = C["green"], "BBF7D0", "062B14"
        elif n == current: fill, ring, tc = C["amber"], "FDE68A", "1F1300"
        elif n in visited: fill, ring, tc = "15803D", "86EFAC", "FFFFFF"
        else: fill, ring, tc = C["node"], C["nodeb"], C["text"]
        if n == flash: ring = C["teal"]
        d.ellipse([(x - r - 6) * S, (y - r - 6) * S, (x + r + 6) * S, (y + r + 6) * S], fill=rgb(ring) if (n == current or n == flash or n in visited or (path and n in path)) else None, outline=None)
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=rgb(fill), outline=rgb(ring), width=4 * S)
        text(d, (x, y), n, font(40, "Bold"), tc, "mm")
        if show_dist and dist is not None:
            ds = "∞" if dist[n] == INF else str(dist[n])
            bx = (x, y + 78)
            rrect(d, (bx[0] - 34, bx[1] - 20, bx[0] + 34, bx[1] + 20), 12, fill="0B1220", outline=C["teal"] if n == flash else C["line"], width=2)
            text(d, bx, ds, font(26, "Bold"), C["teal"] if n == flash else C["text"], "mm")

def draw_table(d, visited, current, dist, prev, flash=None, final=False):
    x0, y0, x1 = 1180, 140, 1860
    rrect(d, (x0, y0, x1, y0 + 80 + 6 * 76 + 20), 24, fill=C["panel"], outline=C["line"], width=2)
    cols = [x0 + 40, x0 + 250, x0 + 470]
    for cx, lab in zip(cols, ["Node", "Distance", "Previous"]):
        text(d, (cx, y0 + 36), lab, font(24, "SemiBold"), C["dim"], "lm")
    d.line([P(x0 + 24, y0 + 70), P(x1 - 24, y0 + 70)], fill=rgb(C["line"]), width=2 * S)
    for i, n in enumerate(ORDER):
        y = y0 + 80 + i * 76
        if n == flash: rrect(d, (x0 + 14, y + 4, x1 - 14, y + 68), 14, fill="134E4A", outline=C["teal"], width=2)
        elif n == current: rrect(d, (x0 + 14, y + 4, x1 - 14, y + 68), 14, fill="3A2A07", outline=C["amber"], width=2)
        col = C["green"] if n in visited else (C["amber"] if n == current else C["text"])
        text(d, (cols[0], y + 36), n, font(34, "Bold"), col, "lm")
        ds = "∞" if dist[n] == INF else str(dist[n])
        text(d, (cols[1], y + 36), ds, font(34, "Bold"), C["teal"] if n == flash else C["text"], "lm")
        text(d, (cols[2], y + 36), prev[n] or "–", font(34, "Medium"), C["dim"] if not prev[n] else C["text"], "lm")
    # legend
    ly = y0 + 80 + 6 * 76 + 52
    for i, (lab, fc) in enumerate([("visited", "15803D"), ("current", C["amber"]), ("unvisited", C["node"])]):
        cx = x0 + 20 + i * 200
        d.ellipse([cx * S, (ly - 12) * S, (cx + 24) * S, (ly + 12) * S], fill=rgb(fc), outline=rgb(C["nodeb"]), width=2 * S)
        text(d, (cx + 36, ly), lab, font(24), C["dim"], "lm")

def finish(img, name):
    img = img.resize((W, H), Image.LANCZOS); img.save(FR / name); return FR / name

# ---------------- scenes ----------------
scenes = []   # (png, caption_for_duration, label)
def add(png, cap, dur=None): scenes.append(dict(png=png, cap=cap, dur=dur))

TOTAL_GUESS = 23
def scene_title():
    img, d = new_canvas()
    # faint graph
    for (a, b) in EDGES: d.line([P(POS[a][0] + 700, POS[a][1] - 120), P(POS[b][0] + 700, POS[b][1] - 120)], fill=rgb("1F3354"), width=6 * S)
    for n, (x, y) in POS.items():
        x += 700; y -= 120
        d.ellipse([(x - 40) * S, (y - 40) * S, (x + 40) * S, (y + 40) * S], fill=rgb("1B2C4D"), outline=rgb("2F4A7A"), width=4 * S)
    rrect(d, (120, 330, 520, 384), 27, fill=C["amber"])
    text(d, (320, 357), "ALGORITHMS EXPLAINED", font(22, "Bold"), "1F1300", "mm")
    text(d, (120, 430), "Dijkstra’s", font(120, "Bold"), C["text"])
    text(d, (120, 570), "Algorithm", font(120, "Bold"), C["teal"])
    text(d, (124, 730), "How to find the shortest path in a weighted graph, step by step", font(36), C["dim"])
    return finish(img, "00_title.png")
def scene_problem():
    img, d = new_canvas(); header(d, 1, TOTAL_GUESS, "The problem")
    draw_graph(d, show_dist=False)
    rrect(d, (1180, 140, 1860, 820), 24, fill=C["panel"], outline=C["line"], width=2)
    text(d, (1220, 190), "The question", font(32, "Bold"), C["teal"])
    for i, ln in enumerate(wrap(d, "Circles are places (nodes). Lines are roads (edges). Each number is a cost: distance, time or price.", font(30), 600)): text(d, (1220, 250 + i * 44), ln, font(30), C["text"])
    for i, ln in enumerate(wrap(d, "Starting at A, what is the cheapest way to reach every other node?", font(34, "SemiBold"), 600)): text(d, (1220, 520 + i * 50), ln, font(34, "SemiBold"), C["amber"])
    return finish(img, "01_problem.png")
def scene_idea():
    img, d = new_canvas(); header(d, 2, TOTAL_GUESS, "The big idea")
    cards = [("1", "Start at the source", "Its distance is 0. Every other node starts at ∞ (unknown)."), ("2", "Visit the closest node", "Pick the unvisited node with the smallest known distance. Its distance is now final."), ("3", "Relax its edges", "For each neighbor, check: is going through this node cheaper? If yes, update the distance.")]
    for i, (n, t1, t2) in enumerate(cards):
        x0 = 60 + i * 610; y0 = 190
        rrect(d, (x0, y0, x0 + 580, y0 + 560), 28, fill=C["panel"], outline=C["line"], width=2)
        d.ellipse([(x0 + 40) * S, (y0 + 40) * S, (x0 + 120) * S, (y0 + 120) * S], fill=rgb([C["teal"], C["indigo"], C["amber"]][i]))
        text(d, (x0 + 80, y0 + 80), n, font(44, "Bold"), "0B1220", "mm")
        for j, ln in enumerate(wrap(d, t1, font(42, "Bold"), 500)): text(d, (x0 + 40, y0 + 160 + j * 56), ln, font(42, "Bold"), C["text"])
        for j, ln in enumerate(wrap(d, t2, font(32), 500)): text(d, (x0 + 40, y0 + 300 + j * 46), ln, font(32), C["dim"])
    text(d, (960, 800), "Repeat steps 2 and 3 until every node has been visited.", font(36, "SemiBold"), C["teal"], "mm")
    return finish(img, "02_idea.png")

def state_frame(name, idx, label, st, cap, final=False, path=None):
    kind, u, vis, dist, prev, edge, flash = st
    img, d = new_canvas(); header(d, idx, TOTAL_GUESS, label)
    draw_graph(d, vis, u, dist, prev, hl=(edge[0], edge[1], edge[2], edge[3], edge[4]) if edge else None, flash=flash)
    draw_table(d, vis, u, dist, prev, flash)
    return finish(img, name)

def scene_init():
    img, d = new_canvas(); header(d, 3, TOTAL_GUESS, "Setup")
    dist = {n: INF for n in POS}; dist["A"] = 0; prev = {n: None for n in POS}
    draw_graph(d, (), None, dist, prev, flash="A"); draw_table(d, (), None, dist, prev, "A")
    return finish(img, "03_init.png")

def scene_done():
    img, d = new_canvas(); header(d, 19, TOTAL_GUESS, "Result")
    draw_graph(d, list(ORDER), None, FDIST, FPREV); draw_table(d, list(ORDER), None, FDIST, FPREV)
    return finish(img, "90_done.png")
def scene_path():
    img, d = new_canvas(); header(d, 20, TOTAL_GUESS, "Reading the path")
    draw_graph(d, list(ORDER), None, FDIST, FPREV, path=["A", "C", "F", "E"]); draw_table(d, list(ORDER), None, FDIST, FPREV)
    # chain
    return finish(img, "91_path.png")
def scene_code():
    img, d = new_canvas(); header(d, 21, TOTAL_GUESS, "In code")
    rrect(d, (60, 150, 1260, 840), 26, fill="0B1220", outline=C["line"], width=2)
    code = ["dist[source] = 0;  all other dist = ∞", "Q = all nodes", "", "while Q is not empty:", "    u = node in Q with smallest dist", "    remove u from Q", "    for each neighbor v of u:", "        alt = dist[u] + weight(u, v)", "        if alt < dist[v]:", "            dist[v] = alt", "            prev[v] = u"]
    kw = ("while", "for", "if", "each", "is", "not", "empty", "remove", "from", "of", "in")
    for i, ln in enumerate(code):
        y = 190 + i * 56
        text(d, (100, y), ln, mono(31), "E2E8F0")
    rrect(d, (1320, 150, 1860, 840), 26, fill=C["panel"], outline=C["line"], width=2)
    text(d, (1360, 196), "Good to know", font(32, "Bold"), C["teal"])
    notes = ["“Relaxing” an edge means testing whether a shorter route exists.", "With a priority queue (min-heap) the running time is about O((V + E) log V).", "prev[] lets us rebuild the actual path, not just the cost."]
    y = 262
    for nt in notes:
        for ln in wrap(d, nt, font(29), 450): text(d, (1360, y), ln, font(29), C["text"]); y += 40
        y += 26
    return finish(img, "92_code.png")
def scene_uses():
    img, d = new_canvas(); header(d, 22, TOTAL_GUESS, "Where it is used, and its limit")
    cols = [("Where it helps", C["teal"], ["Maps and GPS navigation", "Network routing", "Game pathfinding", "Any problem with costs on connections"]),
            ("Important limit", C["red"], ["Edge weights must not be negative", "A node’s distance is final once it is visited, and a negative edge could break that", "Other algorithms handle negative weights"])]
    for i, (t1, colr, items) in enumerate(cols):
        x0 = 60 + i * 930
        rrect(d, (x0, 170, x0 + 900, 800), 28, fill=C["panel"], outline=C["line"], width=2)
        d.rounded_rectangle([x0 * S, 170 * S, (x0 + 14) * S, 800 * S], 6 * S, fill=rgb(colr))
        text(d, (x0 + 50, 215), t1, font(44, "Bold"), colr)
        y = 300
        for it in items:
            d.ellipse([(x0 + 52) * S, (y + 14) * S, (x0 + 68) * S, (y + 30) * S], fill=rgb(colr))
            for ln in wrap(d, it, font(34), 740): text(d, (x0 + 90, y), ln, font(34), C["text"]); y += 48
            y += 28
    return finish(img, "93_uses.png")
def scene_recap():
    img, d = new_canvas(); header(d, 23, TOTAL_GUESS, "Recap")
    items = [("Start", "source = 0, everything else = ∞"), ("Pick", "the closest unvisited node"), ("Relax", "update neighbors if the new route is cheaper"), ("Repeat", "until all nodes are visited, then follow prev[] to read any path")]
    for i, (a, b) in enumerate(items):
        y = 190 + i * 150
        rrect(d, (120, y, 1800, y + 120), 26, fill=C["panel"], outline=C["line"], width=2)
        d.ellipse([160 * S, (y + 24) * S, 232 * S, (y + 96) * S], fill=rgb([C["teal"], C["amber"], C["indigo"], C["green"]][i]))
        text(d, (196, y + 60), str(i + 1), font(38, "Bold"), "0B1220", "mm")
        text(d, (270, y + 60), a, font(46, "Bold"), C["text"], "lm")
        text(d, (520, y + 62), b, font(36), C["dim"], "lm")
    return finish(img, "94_recap.png")

def words(s): return len(s.split())
def dur_for(cap, minimum=4.2): return max(minimum, words(cap) / 2.5 + 1.6)

def build_scenes():
    S_ = []
    def add(p, cap, minimum=4.2): S_.append(dict(png=p, cap=cap, dur=dur_for(cap, minimum)))
    # captions are burned into the frame, so draw them after the base image
    def captioned(path, cap):
        im = Image.open(path).convert("RGB"); big = im.resize((W * S, H * S), Image.LANCZOS); d = ImageDraw.Draw(big); caption(d, cap)
        out = path.with_name(path.stem + "_c.png"); big.resize((W, H), Image.LANCZOS).save(out); return out
    def A(path, cap, minimum=4.2): add(captioned(path, cap), cap, minimum)
    A(scene_title(), "Dijkstra’s algorithm: how to find the shortest path in a weighted graph.", 4.5) if False else add(scene_title(), "title", 5.0)
    A(scene_problem(), "Imagine a map where every road has a cost: distance, time or price. We want the cheapest route from A to every other place.", 6.5)
    A(scene_idea(), "The idea is simple: start at the source, always visit the closest unvisited node, and use it to improve its neighbors.", 7.0)
    A(scene_init(), "Setup: A is our source, so its distance is 0. Every other node is ∞ for now, and nothing is visited yet.", 6.0)
    caps = {
      ("pick", "A"): "Pick the unvisited node with the smallest distance: A, at 0.",
      ("relax", "A", "B"): "Check edge A–B: 0 + 7 = 7. That beats ∞, so B = 7, reached via A.",
      ("relax", "A", "C"): "Check edge A–C: 0 + 9 = 9. Update C = 9.",
      ("relax", "A", "F"): "Check edge A–F: 0 + 14 = 14. Update F = 14.",
      ("pick", "B"): "Next closest unvisited node: B, at 7. Its neighbor A is already visited, so we skip it.",
      ("relax", "B", "C"): "From B, check B–C: 7 + 10 = 17. That is worse than C’s current 9, so we keep 9.",
      ("relax", "B", "D"): "Check B–D: 7 + 15 = 22. D was ∞, so D = 22 for now.",
      ("pick", "C"): "Next: C, at 9. A and B are visited, so only D and F matter.",
      ("relax", "C", "D"): "From C, check C–D: 9 + 11 = 20. That is better than 22, so D = 20, now via C.",
      ("relax", "C", "F"): "Check C–F: 9 + 2 = 11. Better than 14, so F = 11, now via C.",
      ("pick", "F"): "Next: F, at 11. Only E is still unvisited next to it.",
      ("relax", "F", "E"): "From F, check F–E: 11 + 9 = 20. E was ∞, so E = 20, via F.",
      ("pick", "D"): "D and E are tied at 20. We take D.",
      ("relax", "D", "E"): "From D, check D–E: 20 + 6 = 26. Worse than E’s 20, so no change.",
      ("pick", "E"): "Last node: E, at 20. Nothing is left to improve.",
    }
    for k, st in enumerate(STEPS):
        kind, u = st[0], st[1]
        key = (kind, u) if kind == "pick" else ("relax", u, st[5][1])
        nm = f"{10 + k:02d}_{kind}_{u}.png"
        base = state_frame(nm, 4 + k, {"pick": "Pick the closest node", "relax": "Relax its edges"}[kind], st, caps[key])
        A(base, caps[key], 4.4)
    A(scene_done(), "All nodes are visited. Shortest distances from A: B is 7, C is 9, F is 11, and D and E are 20.", 6.5)
    A(scene_path(), "To read a route, follow the Previous column backwards: E, F, C, A. So the best path to E is A → C → F → E, with cost 20, cheaper than A → F → E at 23.", 9.0)
    A(scene_code(), "In code it is a short loop: take the closest node, then relax its edges. A priority queue makes it fast.", 7.0)
    A(scene_uses(), "Dijkstra powers maps and routing, but it needs non-negative edge weights.", 6.0)
    add(scene_recap(), "recap", 7.0)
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
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(HERE / "Dijkstra_Explained.mp4")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-2500:])
    print("scenes", n, "duration %.1fs" % total)
    (B / "captions.json").write_text(json.dumps([dict(i=i, dur=round(s["dur"], 2), cap=s["cap"]) for i, s in enumerate(scenes_)], indent=1, ensure_ascii=False))

main()
