#!/usr/bin/env python3
"""Whiteboard-style animated explainer: JS Objects & Arrays. Strokes and text are drawn progressively with a marker pen.
Run: PYTHONPATH=/tmp/pilx python3 make_video.py [preview]   -> JS_Objects_Arrays_Whiteboard.mp4"""
import sys, subprocess, json
from multiprocessing import Pool
from pathlib import Path
from wb import *
import os, importlib
LANG = os.environ.get("WB_LANG", "en")
SC = importlib.import_module("scenes_ar" if LANG == "ar" else "scenes")

OUT = HERE / ("build_ar" if LANG == "ar" else "build"); OUT.mkdir(exist_ok=True)
FADE = 0.35

def build(i):
    sc = SC.SCENES[i](); return sc

def beat_caption(sc, t):
    cap = ""
    for k, b in enumerate(sc.beats):
        end = sc.beats[k + 1].start if k + 1 < len(sc.beats) else sc.total
        if b.start <= t < end: cap = b.cap
    return cap

def render_scene(i):
    sc = build(i); n = int(sc.total * FPS) + 1
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(OUT / f"seg{i:02d}.mp4")]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); last_sig = None; last = None
    for f in range(n):
        t = f / FPS
        fade = max(0.0, 1 - t / FADE, 1 - (sc.total - t) / FADE) if True else 0
        if i == 0: fade = max(0.0, 1 - (sc.total - t) / FADE)
        if i == len(SC.SCENES) - 1: fade = max(0.0, 1 - t / FADE) if t < FADE else max(0.0, 1 - (sc.total - t) / 0.9)
        cap = beat_caption(sc, t)
        sig = (cap, round(fade, 2), tuple(round(e.prog(t), 3) if 0 < e.prog(t) < 1 else (e.prog(t), e.alive(t)) for e in sc.els), tuple(e.offset(t) for e in sc.els if e.moves))
        if sig != last_sig: last = render(sc, t, cap, fade).tobytes(); last_sig = sig
        p.stdin.write(last)
    p.stdin.close(); p.wait()
    return i, sc.total, [dict(t=round(b.start, 2), cap=b.cap) for b in sc.beats]

if __name__ == "__main__":
    idx = list(range(len(SC.SCENES)))
    if len(sys.argv) > 1 and sys.argv[1] == "preview":  # save mid-scene still frames only
        for i in idx:
            sc = build(i)
            for k, b in enumerate(sc.beats):
                t = (sc.beats[k + 1].start if k + 1 < len(sc.beats) else sc.total) - 0.3
                render(sc, t, b.cap).save(OUT / f"prev_{i:02d}_{k}.png")
        sys.exit()
    with Pool(4) as pool: res = pool.map(render_scene, idx)
    total = sum(r[1] for r in res)
    caps = []; off = 0.0
    for i, tot, bs in res:
        for b in bs: caps.append(dict(t=round(off + b["t"], 2), cap=b["cap"]))
        off += tot
    (OUT / "captions.json").write_text(json.dumps(caps, indent=1, ensure_ascii=False))
    lst = OUT / "list.txt"; lst.write_text("".join(f"file 'seg{i:02d}.mp4'\n" for i in idx))
    music = OUT / "music.wav"
    subprocess.run([sys.executable, "/home/user/Python/HTML_Fundamentals/video/make_music.py", f"{total + 2:.1f}", str(music)], check=True)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(music),
                        "-filter_complex", f"[1:a]volume=0.5,afade=t=in:st=0:d=2,afade=t=out:st={total - 2.5:.2f}:d=2.5,atrim=0:{total:.2f}[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                        str(HERE / ("JS_Objects_Arrays_Whiteboard_AR.mp4" if LANG == "ar" else "JS_Objects_Arrays_Whiteboard.mp4"))], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-2000:])
    print("scenes", len(idx), "duration %.1fs" % total)
