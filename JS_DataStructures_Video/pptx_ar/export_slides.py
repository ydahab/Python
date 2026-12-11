#!/usr/bin/env python3
"""Export Arabic whiteboard slides: background art (no text) as PNG + text-box spec as JSON for make_pptx.js.
Run from the project folder:  WB_LANG=ar PYTHONPATH=/tmp/pilx python3 pptx_ar/export_slides.py"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from wb import *
import scenes_ar as SC
OUT = Path(__file__).resolve().parent / "build"; OUT.mkdir(exist_ok=True)
K = 13.3333 / W   # px -> inches
slides = []
for i, fn in enumerate(SC.SCENES):
    sc = fn()
    for k, b in enumerate(sc.beats):
        t = (sc.beats[k + 1].start if k + 1 < len(sc.beats) else sc.total) - 0.05
        name = f"s{len(slides) + 1:02d}.png"
        render(sc, t, None, 0.0, notext=True, size=(1920, 1080)).save(OUT / name)
        texts = []
        for el in sc.els:
            if el.kind != "text" or not el.alive(t) or el.prog(t) < 1: continue
            ox, oy = el.offset(t); ar = has_ar(el.s)
            scale = (AR_SCALE.get(el.fk, 1.0) if ar else 1.0)
            texts.append(dict(s=el.s, x=(el.x + ox) * K, y=(el.y + oy) * K, w=el.w * K, size=el.size * scale * 0.75,
                              fk=el.fk, ar=ar, color=COL.get(el.color, el.color)))
        slides.append(dict(img=name, cap=b.cap, texts=texts, scene=sc.name))
(OUT / "spec.json").write_text(json.dumps(slides, ensure_ascii=False, indent=1))
print(len(slides), "slides")
