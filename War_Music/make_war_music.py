#!/usr/bin/env python3
"""Procedural 'medieval war landing' cue: ocean + wind + creaking timber, taiko and Indian dhol-style war drums,
male choir (formant synth), conch and metal horn calls, rising orchestral strings. No samples. 84 s, stereo.
Run: PYTHONPATH=/tmp/pilx python3 make_war_music.py [out.wav]"""
import sys, wave
import numpy as np
SR = 44100; DUR = 84.0; N = int(DUR * SR); rng = np.random.default_rng(2024)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
t_all = np.arange(N) / SR
def fft_filter(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); w = np.ones_like(f)
    if lo: w *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4)
    if hi: w *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * w, len(x))
def lp(x, a):
    k = (1 - a) * a ** np.arange(2400); return np.convolve(x, k)[:len(x)]
def stem(): return [np.zeros(N), np.zeros(N)]
def add(S, sig, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[:N - i]; S[0][i:i + len(s)] += s * g * np.cos((pan + 1) * np.pi / 4); S[1][i:i + len(s)] += s * g * np.sin((pan + 1) * np.pi / 4)
def smooth_env(n, a, r): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.minimum(1, (n / SR - t) / r).clip(0)

# ---------- ambience ----------
def ocean():
    n = N; low = fft_filter(rng.standard_normal(n), 25, 500); hiss = fft_filter(rng.standard_normal(n), 1500, 7000)
    wave1 = 0.5 + 0.5 * np.sin(2 * np.pi * t_all / 8.3 - 1.0); wave2 = 0.5 + 0.5 * np.sin(2 * np.pi * t_all / 13.1 + 0.6)
    swell = (wave1 ** 2 * 0.65 + wave2 ** 2 * 0.35); crash = np.clip(np.sin(2 * np.pi * t_all / 8.3 - 1.0 + 0.9), 0, 1) ** 3
    L = low * (0.35 + swell * 1.2) + hiss * crash * 0.45
    R = np.roll(low, 4000) * (0.35 + np.roll(swell, 9000) * 1.2) + np.roll(hiss, 7000) * np.roll(crash, 9000) * 0.45
    fade = np.minimum(1, t_all / 4) * np.minimum(1, (DUR - t_all) / 8).clip(0)
    return [L * fade, R * fade]
def wind():
    x = fft_filter(rng.standard_normal(N), 280, 1400); g = 0.5 + 0.5 * np.sin(2 * np.pi * t_all / 17 + 2) * np.sin(2 * np.pi * t_all / 5.3)
    rise = np.clip(t_all / 60, 0, 1) * 0.8 + 0.2; y = x * g.clip(0) * rise * 0.6; return [y, np.roll(y, 5200)]
def creak(dur, f0):
    n = int(dur * SR); t = np.arange(n) / SR
    walk = fft_filter(rng.standard_normal(n), 0.5, 4); walk = walk / (np.abs(walk).max() + 1e-9); f = f0 * (1 + 0.5 * walk)
    ph = np.cumsum(f) / SR; pulse = (ph % 1 < 0.12).astype(float) - 0.12; pulse = lp(pulse, 0.55)
    am = (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(18, 34) * t + 1)) * np.sin(np.pi * t / dur) ** 0.7
    return (fft_filter(pulse, 120, 1700) * 1.4 + fft_filter(rng.standard_normal(n), 400, 1500) * 0.04) * am
# ---------- drums ----------
def taiko(f0=62, dur=2.6, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = f0 * (1 + 1.8 * np.exp(-t * 16)); ph = 2 * np.pi * np.cumsum(f) / SR
    body = (np.sin(ph) + 0.4 * np.sin(2.3 * ph) * np.exp(-t * 7)) * np.exp(-t * 2.4)
    hit = fft_filter(rng.standard_normal(n), 200, 3200) * np.exp(-t * 55) * 0.9
    return np.tanh((body + hit) * 1.4) * g
def dhol_bass(g=1.0):
    n = int(1.0 * SR); t = np.arange(n) / SR; f = 52 + 70 * np.exp(-t * 22); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh((np.sin(ph) * np.exp(-t * 5) + 0.3 * fft_filter(rng.standard_normal(n), 100, 900) * np.exp(-t * 30)) * 1.8) * g
def dhol_treble(g=1.0):
    n = int(0.28 * SR); t = np.arange(n) / SR
    return (fft_filter(rng.standard_normal(n), 1800, 7500) * np.exp(-t * 70) * 0.8 + np.sin(2 * np.pi * (420 + 140 * np.exp(-t * 40)) * t) * np.exp(-t * 28) * 0.7) * g
def tom(f0, g=1.0): return taiko(f0, 1.4, g)
# ---------- choir ----------
VOW = {"ah": [(700, 130, 1.0), (1100, 160, .55), (2500, 300, .15)], "oh": [(480, 110, 1.0), (850, 130, .5), (2400, 300, .1)], "oo": [(330, 90, 1.0), (700, 110, .3), (2300, 300, .07)]}
def choir(f, dur, vowel="ah", voices=7, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n); fm = VOW[vowel]
    for v in range(voices):
        det = 2 ** (rng.uniform(-14, 14) / 1200); vib = 1 + 0.004 * np.sin(2 * np.pi * rng.uniform(4.6, 5.8) * t + rng.uniform(0, 6)); ph = np.cumsum(f * det * vib) / SR; sig = 0
        for h in range(1, 26):
            fr = f * det * h
            if fr > 5000: break
            w = sum(a * np.exp(-0.5 * ((fr - c) / b) ** 2) for c, b, a in fm) + 0.03 / h
            sig = sig + w / h ** 0.35 * np.sin(2 * np.pi * h * ph + h * 0.7 * v)
        out += sig
    out += fft_filter(rng.standard_normal(n), 400, 2500) * 0.05 * voices ** 0.5
    return out / voices * smooth_env(n, min(0.7, dur / 3), min(1.0, dur / 3)) * g
# ---------- horns / conch / strings ----------
def horn(f, dur, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; fs = f * (1 - 0.06 * np.exp(-t * 6)); ph = np.cumsum(fs) / SR
    saw = 2 * (ph % 1) - 1; sq = np.sign(np.sin(2 * np.pi * ph)); x = 0.7 * saw + 0.5 * sq + 0.25 * np.sin(2 * np.pi * 2.01 * ph * 1.0)
    sweep = lp(x, 0.55) * 0.5 + lp(x, 0.86) * 0.5; m = 0.3 * np.sin(2 * np.pi * 3 * ph * 2.007)  # metallic ring
    return (sweep + m * np.exp(-t * 1.5)) * smooth_env(n, 0.35, 0.9) * g
def conch(f, dur, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; fs = f * (0.86 + 0.14 * (1 - np.exp(-t * 5))) * (1 + 0.012 * np.sin(2 * np.pi * 5.2 * t)); ph = np.cumsum(fs) / SR
    x = np.sin(2 * np.pi * ph) + 0.55 * np.sin(4 * np.pi * ph) + 0.35 * np.sin(6 * np.pi * ph) + 0.2 * np.sin(8 * np.pi * ph)
    br = fft_filter(rng.standard_normal(n), 300, 1800) * 0.25; x = lp(x, 0.7) + br
    return x * (0.75 + 0.25 * np.sin(2 * np.pi * 6.5 * t)) * smooth_env(n, 0.5, 1.4) * g
def string_note(f, dur, g=1.0, trem=0.0):
    n = int(dur * SR); t = np.arange(n) / SR; out = 0
    for d in (-9, -4, 0, 4, 9):
        fr = f * 2 ** (d / 1200); vib = 1 + 0.003 * np.sin(2 * np.pi * 5.1 * t + d); out = out + (2 * ((np.cumsum(fr * vib) / SR) % 1) - 1)
    out = lp(out / 5, 0.72 if f < 300 else 0.55)
    if trem: out = out * (0.55 + 0.45 * np.sin(2 * np.pi * trem * t) ** 2)
    return out * smooth_env(n, min(3.0, dur * .4), min(2.0, dur * .35)) * g
def riser(dur, f0, f1, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; u = t / dur; f = f0 * (f1 / f0) ** u; ph = np.cumsum(f) / SR; out = 0
    for d in (-8, 0, 8): out = out + (2 * ((ph * 2 ** (d / 1200)) % 1) - 1)
    return lp(out / 3, 0.75) * u ** 2.2 * np.minimum(1, (dur - t) / 0.3).clip(0) * g
def impact(g=1.0):
    n = int(5.0 * SR); t = np.arange(n) / SR; sub = np.sin(2 * np.pi * np.cumsum(46 + 70 * np.exp(-t * 2.2)) / SR) * np.exp(-t * 0.9)
    return (sub * 1.5 + fft_filter(rng.standard_normal(n), 30, 1200) * np.exp(-t * 1.6) * 0.8) * g

# ---------- arrangement ----------
D = 38; PH = [0, 1, 5, 7, 8, 10, 12]    # D phrygian: D E♭ F G A B♭ C
def note(m, deg): return m + [0, 1, 3, 5, 7, 8, 10][deg % 7] + 12 * (deg // 7)
dr, ch, br, co, st, wd, ck = stem(), stem(), stem(), stem(), stem(), stem(), stem()
oc = ocean(); wi = wind()
# creaking timber, dense early
tt = 1.5
while tt < 60:
    dd = rng.uniform(0.6, 1.5); c = creak(dd, rng.uniform(90, 230)); add(ck, c, tt, 0.5 if tt < 30 else 0.3, rng.uniform(-0.8, 0.8)); tt += rng.uniform(1.8, 4.5) if tt < 40 else rng.uniform(4, 9)
# --- drums
def hit(tm, f0=62, g=1.0, pan=0.0): add(dr, taiko(f0, 2.6, g), tm, 1.0, pan)
for k, tm in enumerate(np.arange(10, 25, 4.0)): hit(tm, 55, 0.5 + 0.1 * k, 0)          # distant heartbeat
for bar in range(0, 8):                                                                  # slow war march 25–57 s (60 BPM, 4 s bars)
    b0 = 25 + bar * 4.0; g = 0.6 + 0.05 * bar
    hit(b0, 58, g); hit(b0 + 1.0, 70, g * .55, 0.3); hit(b0 + 2.0, 58, g * .9, -0.3); hit(b0 + 3.0, 66, g * .6, 0.3); hit(b0 + 3.5, 76, g * .5, -0.3)
    add(dr, dhol_bass(0.55 * g), b0 + 1.5, 1, -0.2); add(dr, dhol_bass(0.45 * g), b0 + 2.5, 1, 0.2)
    for s_ in (0.75, 1.25, 1.75, 2.25, 2.75, 3.25): add(dr, dhol_treble(0.35 * g), b0 + s_, 1, 0.6 if s_ % 1 else -0.6)
for bar in range(0, 6):                                                                  # 57–81 s: triplet build + full drive
    b0 = 57 + bar * 4.0; g = 0.9 + 0.03 * bar
    for k in range(4): hit(b0 + k, [52, 62, 52, 70][k], g * (1 if k % 2 == 0 else .7), [-.3, .3][k % 2])
    for k in range(12): add(dr, dhol_treble(0.4 * g), b0 + k / 3, 1, [.6, -.6][k % 2]); 
    for k in range(4): add(dr, dhol_bass(0.7 * g), b0 + k + 0.5, 1, [-.2, .2][k % 2])
for k in range(8): hit(54 + k * 0.375, 62 + k * 3, 0.35 + 0.08 * k, 0)                    # accelerating roll before the final march
hit(81, 40, 1.4)                                                                          # final landing hit
add(dr, impact(0.9), 81, 1.0)
# --- choir
add(ch, choir(hz(38), 12, "oo", 9, 0.5), 15, 1, 0); add(ch, choir(hz(45), 12, "oo", 7, 0.35), 15, 1, 0.2)
motif = [(0, .9), (0, .9), (1, 1.4), (0, 1.8), (3, .9), (2, 1.4), (1, 1.4), (0, 2.4)]
def hymn(t0, oct_=0, vowel="oh", g=0.8):
    tm = t0
    for deg, d in motif: add(ch, choir(hz(note(50 + 12 * oct_, deg)), d * 1.1, vowel, 7, g), tm, 1, rng.uniform(-.3, .3)); tm += d + 0.15
for t0 in (27.0, 41.0): hymn(t0, 0, "oh", 0.9)
for t0 in (57.0, 69.0): hymn(t0, 0, "ah", 1.0); hymn(t0 + 0.05, -1, "oh", 0.9)
add(ch, choir(hz(38), 28, "ah", 9, 0.7), 53, 1, 0); add(ch, choir(hz(45), 28, "oh", 9, 0.5), 53, 1, 0.3)
# --- brass / conch
for (tm, f) in [(6, 233), (14, 233), (38, 233), (50, 247), (62, 233), (74, 261)]: add(co, conch(f, 3.8, 0.9), tm, 1, rng.uniform(-.5, .5))
for (tm, m) in [(31, 38), (35, 45), (49, 38), (53, 45), (61, 38), (65, 45), (69, 50), (73, 38), (77, 45)]: add(br, horn(hz(m), 3.0 if tm < 60 else 3.6, 0.9), tm, 1, rng.uniform(-.3, .3))
add(br, horn(hz(50), 4.0, 0.9), 80, 1, 0)
# --- strings
chords = [(12, [38, 45, 50]), (28, [38, 45, 53]), (44, [34, 41, 46, 50]), (52, [36, 43, 48, 52]), (60, [38, 45, 50, 57]), (68, [34, 46, 53, 58]), (76, [38, 50, 57, 62])]
for k, (t0, ms) in enumerate(chords):
    ln = (chords[k + 1][0] if k + 1 < len(chords) else 84) - t0 + 3.0
    for m in ms: add(st, string_note(hz(m), ln, 0.55 + 0.04 * k), t0, 1, rng.uniform(-.5, .5))
add(st, riser(24, hz(50), hz(86), 0.9), 40, 1, 0); add(st, riser(18, hz(38), hz(74), 0.7), 56, 1, 0.3)
for m in (74, 77, 81): add(st, string_note(hz(m), 20, 0.45, 8.0), 62, 1, rng.uniform(-.6, .6))
# --- reverb (dark, big, 'ocean wave' tails)
def reverb_ir(rt=3.8, damp=0.9):
    n = int(rt * SR); t = np.arange(n) / SR; ir = []
    for ch_ in range(2):
        x = rng.standard_normal(n) * np.exp(-t * 6.9 / rt); x = lp(x, damp) ; x[: int(0.03 * SR)] *= 0; ir.append(x / np.sqrt((x ** 2).sum()))
    return ir
IR = reverb_ir()
def reverb(S, wet):
    out = []
    for c in range(2):
        n2 = 1 << int(np.ceil(np.log2(N + len(IR[c])))); y = np.fft.irfft(np.fft.rfft(S[c], n2) * np.fft.rfft(IR[c], n2), n2)[:N]; out.append(S[c] * (1 - wet) + y * wet * 6.0)
    return out
dr_r = reverb(dr, 0.45); ch_r = reverb(ch, 0.5); br_r = reverb(br, 0.55); co_r = reverb(co, 0.65); st_r = reverb(st, 0.35); ck_r = reverb(ck, 0.3)
def norm(S, pk): m = max(np.abs(S[0]).max(), np.abs(S[1]).max()) + 1e-9; return [S[0] / m * pk, S[1] / m * pk]
mix = [norm(dr_r, 1.0), norm(ch_r, 0.55), norm(br_r, 0.5), norm(co_r, 0.45), norm(st_r, 0.55), norm(ck_r, 0.12), norm(oc, 0.38), norm(wi, 0.16)]
L = sum(m[0] for m in mix); R = sum(m[1] for m in mix)
# gentle global swell: quiet start -> huge end
swell = 0.45 + 0.55 * np.clip(t_all / 70, 0, 1) ** 0.8; L *= swell; R *= swell
pk = max(np.abs(L).max(), np.abs(R).max()); L, R = np.tanh(L / pk * 1.7) * 0.93, np.tanh(R / pk * 1.7) * 0.93
tail = np.minimum(1, (DUR - t_all) / 4).clip(0); L *= tail; R *= tail
out = sys.argv[1] if len(sys.argv) > 1 else "war_landing_theme.wav"
pcm = (np.stack([L, R], 1) * 32767).astype("<i2")
with wave.open(out, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote", out, DUR, "s")
