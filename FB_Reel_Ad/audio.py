#!/usr/bin/env python3
"""Synthesize an energetic ~124-style Arabic-flavoured (Hijaz scale) reel track with whooshes and impacts. No samples."""
import sys, wave
import numpy as np
SR = 44100; BPM = 120; BEAT = 60 / BPM
CUTS = [3.0, 6.0, 10.5, 16.0, 22.0, 26.0]; TOTAL = 30.0
rng = np.random.default_rng(11)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, a):  # one-pole lowpass via truncated exponential convolution
    k = (1 - a) * a ** np.arange(1500); return np.convolve(x, k)[:len(x)]
def hp(x, a): return x - lp(x, a)
N = int((TOTAL + 2.5) * SR); L = np.zeros(N); R = np.zeros(N)
def put(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    s = sig[:N - i]; L[i:i + len(s)] += s * gain * (1 - max(0, pan)); R[i:i + len(s)] += s * gain * (1 + min(0, pan))
def env(n, a=0.002, d=0.2): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def kick(g=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR; f = 45 + 110 * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 9) + 0.25 * hp(rng.standard_normal(n), 0.8) * np.exp(-t * 90)) * g
def clap():
    n = int(0.22 * SR); t = np.arange(n) / SR; x = hp(rng.standard_normal(n), 0.6)
    e = sum(np.exp(-np.maximum(t - o, 0) * 38) * (t >= o) for o in (0, 0.012, 0.024)) * 0.5 + np.exp(-t * 18) * 0.5
    return x * e * 0.9
def hat(op=False):
    n = int((0.25 if op else 0.06) * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 0.9) * np.exp(-t * (14 if op else 70)) * 0.3
def pluck(f, dur=0.28, bright=0.55):
    n = int(dur * SR); t = np.arange(n) / SR; ph = (t * f) % 1
    saw = 2 * ph - 1; sq = np.sign(np.sin(2 * np.pi * f * t)); x = 0.6 * saw + 0.4 * sq
    return lp(x, bright) * np.exp(-t * 9) * np.minimum(1, t / 0.003)
def bass(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sign(np.sin(2 * np.pi * f * t))
    return lp(x, 0.8) * np.minimum(1, t / 0.005) * np.minimum(1, (dur - t) / 0.03).clip(0)
def lead(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; vib = 1 + 0.006 * np.sin(2 * np.pi * 5.5 * t)
    x = sum(np.sin(2 * np.pi * f * vib * t * m + k) / m for m, k in ((1, 0), (2, 1), (3, 2), (4, 3)))
    return lp(x, 0.55) * np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.05).clip(0) * 0.8
def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = 0
    for f in freqs:
        for d in (-0.004, 0, 0.004): x = x + np.sign(np.sin(2 * np.pi * f * (1 + d) * t)) * 0.12
    return lp(x, 0.9) * np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 0.3).clip(0)
def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    sw = lp(x, 0.97) * 0 + hp(x, 0.6 + 0.35 * (t / dur).mean()); amp = (t / dur) ** 2.2
    tone = np.sin(2 * np.pi * np.cumsum(200 + 1800 * (t / dur) ** 2) / SR) * 0.35
    return (hp(x, 0.7) * 0.6 + tone) * amp
def whoosh(dur=0.55):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); a = 0.5 + 0.45 * np.sin(np.pi * (t / dur)) ** 1
    y = hp(lp(x, 0.7), 0.97); return y * np.sin(np.pi * t / dur) ** 1.5 * 2.2
def impact(g=1.0):
    n = int(1.6 * SR); t = np.arange(n) / SR; sub = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 2.5) + 28) / SR) * np.exp(-t * 2.2)
    return (sub * 1.4 + lp(rng.standard_normal(n), 0.85) * np.exp(-t * 3) * 0.7 + hp(rng.standard_normal(n), 0.6) * np.exp(-t * 8) * 0.5) * g
def bell(f, dur=0.9):
    n = int(dur * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) + 0.3 * np.sin(2 * np.pi * f * 5.4 * t)) * np.exp(-t * 4.5) * 0.35

HIJAZ = [0, 1, 4, 5, 7, 8, 10]    # D E-flat F# G A B-flat C
def scale_note(root, deg, octv=0): return root + HIJAZ[deg % 7] + 12 * (deg // 7) + 12 * octv
roots = [50, 51, 50, 55]          # D3, Eb3, D3, G3  per bar
beats = int(TOTAL / BEAT)
# --- drums
for b in range(beats):
    t = b * BEAT
    put(kick(1.0 if b >= 6 else 0.8), t, 0.9)
    if b >= 6 or b < 6: put(hat(True), t + BEAT / 2, 0.16, 0.2)
    if b >= 6 and b % 2 == 1: put(clap(), t, 0.55)
    for s in range(4):
        if b >= 2: put(hat(), t + s * BEAT / 4, 0.07 if s % 2 == 0 else 0.04, -0.2)
# build snare roll 24-26 and 14.5-16
def roll(t0, t1, g):
    t = t0; step = 0.25
    while t < t1 - 1e-6:
        put(clap(), t, g * (0.3 + 0.7 * (t - t0) / (t1 - t0))); step = max(0.0625, step * 0.88); t += step
roll(24.0, 26.0, 0.6); roll(14.5, 16.0, 0.4); roll(1.8, 3.0, 0.4)
# --- bass + arp + lead + pad
for b in range(beats):
    t = b * BEAT; bar = b // 4; root = roots[bar % 4]
    if b >= 6:
        put(bass(hz(root - 12), BEAT * 0.5), t, 0.55); put(bass(hz(root), BEAT * 0.4), t + BEAT / 2, 0.38)
    pat = [0, 2, 4, 2, 0, 2, 4, 6]
    if b >= 6:
        for k in range(2):
            m = scale_note(root + 12, pat[(b % 4) * 2 % 8 + k] if False else pat[((b % 4) * 2 + k) % 8])
            put(pluck(hz(m), 0.3), t + k * BEAT / 2, 0.30, 0.3 if k else -0.3)
    if b >= 12 and b % 4 == 0 and not (b in range(24, 32)):  # pad on bar starts from 6s
        put(pad([hz(root), hz(root + 4), hz(root + 7)], BEAT * 4), t, 0.5)
# lead melody phrases (hijaz) on bars from 10.5s and the CTA
mel = [(0, 4, .5), (1, 5, .5), (2, 4, .5), (3, 2, .5), (4, 4, 1), (5, 6, .5), (6, 4, .5)]
def phrase(t0, root=62):
    t = t0
    for (i, deg, d) in [(0, 4, .5), (1, 5, .5), (2, 4, .5), (3, 3, .5), (4, 2, 1.0), (5, 1, .5), (6, 0, .5)]:
        put(lead(hz(scale_note(root, deg)), d * BEAT * 2 * 0.9), t, 0.45); t += d * BEAT * 2
for t0 in (10.5, 14.5, 18.5, 22.5, 26.0, 28.0): phrase(t0)
# --- risers, impacts, whooshes, bells
for c in CUTS:
    put(riser(1.0), c - 1.0, 0.45); put(whoosh(0.5), c - 0.45, 0.5); put(impact(0.8), c, 0.8)
put(impact(1.2), 0.0, 0.9); put(riser(1.0), 2.0, 0.45)
put(impact(1.3), TOTAL - 0.02, 0.9)
for t in (4.0, 7.0, 8.0, 12.0, 14.0, 19.0, 20.5, 24.0, 27.0): put(bell(hz(81 + HIJAZ[int(t) % 7])), t, 0.5)
# sidechain pump + master
t = np.arange(N) / SR; kt = (t % BEAT); duck = 1 - 0.35 * np.exp(-kt * 9) * (t > 3.0)
L *= (0.65 + 0.35 * duck); R *= (0.65 + 0.35 * duck)
mx = max(np.abs(L).max(), np.abs(R).max()); L, R = np.tanh(L / mx * 1.6) * 0.92, np.tanh(R / mx * 1.6) * 0.92
fade = np.minimum(1, (TOTAL + 2.2 - t) / 1.6).clip(0); L *= fade; R *= fade
out = sys.argv[1] if len(sys.argv) > 1 else "reel_music.wav"
pcm = (np.stack([L, R], 1) * 32767).astype("<i2")
with wave.open(out, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote", out, round(N / SR, 1), "s")
