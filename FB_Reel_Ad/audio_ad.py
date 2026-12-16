#!/usr/bin/env python3
"""Light uplifting background music + modern UI sound effects, ducked under the PPT narration. No samples.
Outputs build/ad_bed.wav (music+sfx, stereo) and build/voice_env.json (per-frame voice level for the visual waveform)."""
import sys, json, subprocess, wave
import numpy as np
SR = 44100; TOTAL = 77.0; VOICE_AT = 0.8; N = int((TOTAL + 1.0) * SR)
# scene cut times (absolute seconds): narration time + 0.8
CUTS = [0.0, 6.8, 12.8, 16.8, 22.8, 27.2, 34.2, 42.2, 51.8, 57.0, 62.0, 66.0, 69.4]
rng = np.random.default_rng(77)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, a): return np.convolve(x, (1 - a) * a ** np.arange(1200))[:len(x)]
def hp(x, a): return x - lp(x, a)
L = np.zeros(N); R = np.zeros(N)
def put(sig, t, g=1.0, pan=0.0, bus=None):
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[:N - i]; (L if bus is None else bus[0])[i:i + len(s)] += s * g * (1 - max(0, pan)); (R if bus is None else bus[1])[i:i + len(s)] += s * g * (1 + min(0, pan))
def tone(f, dur, kind="sine"):
    n = int(dur * SR); t = np.arange(n) / SR; ph = 2 * np.pi * f * t
    return np.sin(ph) if kind == "sine" else (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph))
def pluck(f, dur=0.7, br=0.5):
    n = int(dur * SR); t = np.arange(n) / SR; x = 0.6 * (2 * ((f * t) % 1) - 1) + 0.4 * np.sin(2 * np.pi * f * t)
    return lp(x, br) * np.exp(-t * 5.5) * np.minimum(1, t / 0.003)
def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = 0
    for f in freqs:
        for d in (-0.003, 0.0, 0.003): x = x + np.sin(2 * np.pi * f * (1 + d) * t) + 0.3 * np.sin(4 * np.pi * f * (1 + d) * t)
    return lp(x, 0.8) * np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.0).clip(0) * 0.12
def soft_kick():
    n = int(0.3 * SR); t = np.arange(n) / SR; f = 50 + 90 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)
def tick(g=1.0):
    n = int(0.05 * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 0.8) * np.exp(-t * 90) * g
def shaker():
    n = int(0.12 * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 0.85) * np.exp(-t * 40) * np.minimum(1, t / 0.01)
def whoosh(dur=0.45, up=True):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); y = hp(lp(x, 0.8), 0.93) * (np.sin(np.pi * (t / dur) ** (0.8 if up else 1.4)) ** 1.6) * 2.6
    return y
def pop():
    n = int(0.14 * SR); t = np.arange(n) / SR; f = 520 + 380 * np.exp(-t * 40); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 26) * 0.9
def ding(f=1318, dur=0.9):
    n = int(dur * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t)) * np.exp(-t * 5.5) * np.minimum(1, t / 0.002) * 0.5
def sparkle():
    out = np.zeros(int(0.9 * SR))
    for k in range(6):
        s = ding(1568 * (1 + k * 0.26), 0.3) * 0.5; i = int(k * 0.06 * SR); out[i:i + len(s)] += s[:len(out) - i]
    return out
def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR; u = t / dur
    return (hp(rng.standard_normal(n), 0.75) * 0.5 + np.sin(2 * np.pi * np.cumsum(260 + 2400 * u ** 2) / SR) * 0.3) * u ** 2.2
def boom():
    n = int(2.2 * SR); t = np.arange(n) / SR; sub = np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-t * 4) ) / SR) * np.exp(-t * 2.2)
    return sub * 1.1 + lp(rng.standard_normal(n), 0.85) * np.exp(-t * 4) * 0.4 + hp(rng.standard_normal(n), 0.7) * np.exp(-t * 10) * 0.3
def typing(n_ticks, step=0.055):
    return [(k * step, tick(0.5)) for k in range(n_ticks)]

# --- voice
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(sys.argv[1]), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
voice = np.frombuffer(raw, dtype="<f4").astype(float); vn = len(voice)
venv = np.zeros(N); i0 = int(VOICE_AT * SR); w = int(0.05 * SR)
a = np.abs(voice); k = np.ones(w) / w; e = np.convolve(a, k, "same"); e = np.convolve(e, np.ones(int(0.12 * SR)) / int(0.12 * SR), "same"); venv[i0:i0 + vn] = e[:N - i0]
active = np.clip((venv - 0.012) / 0.03, 0, 1)                      # voice-activity (0..1)
active = np.convolve(active, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
# per-frame level for visual waveform
FPS = 30; lv = []
for f in range(int(TOTAL * FPS)):
    s = int(f / FPS * SR); seg = venv[s:s + int(SR / FPS)]; lv.append(float(seg.mean()) if len(seg) else 0.0)
m = max(lv) + 1e-9; json.dump([round(v / m, 3) for v in lv], open("build/voice_env.json", "w"))

# --- music bed (light, warm, 92 BPM, major-pentatonic with a lydian lift)
BPM = 92; BEAT = 60 / BPM; M = np.zeros(N), np.zeros(N)
prog = [[48, 55, 64], [45, 52, 60, 64], [41, 53, 60, 65], [43, 50, 59, 62]]   # C, Am, F, G colour chords
bars = int(TOTAL / (BEAT * 4)) + 1
for b in range(bars):
    t0 = b * BEAT * 4; ch = prog[b % 4]; lift = 1.0 if (t0 > 51.0) else 0.8
    put(pad([hz(m_) for m_ in ch], BEAT * 4.1), t0, 0.7 * lift, 0, M)
    arp = [0, 1, 2, 1, 2, 1, 0, 1] if b % 2 == 0 else [2, 1, 0, 1, 2, 1, 2, 1]
    for k, idx in enumerate(arp):
        m_ = ch[idx % len(ch)] + 12 + (12 if (k % 4 == 2) else 0); put(pluck(hz(m_), 0.6), t0 + k * BEAT / 2, 0.18 * lift, 0.35 * (1 if k % 2 else -1), M)
    if t0 > 6.0:                                                   # gentle pulse after the intro
        for q in range(4):
            if q % 2 == 0 or t0 > 51.0: put(soft_kick(), t0 + q * BEAT, 0.35 if t0 < 51.0 else 0.5, 0, M)
            put(shaker(), t0 + q * BEAT + BEAT / 2, 0.10, 0.3, M)
    put(pluck(hz(ch[0] - 12), 1.2, 0.3), t0, 0.35, 0, M)
# duck music under voice, bring it up in the ad reveal + end card
t_all = np.arange(N) / SR
gain = 1 - 0.62 * active
gain = np.where((t_all > 51.8) & (t_all < 69.4), 1 - 0.50 * active, gain)
gain = np.where(t_all >= 69.4, 1.0, gain) * np.minimum(1, t_all / 1.2) * np.minimum(1, (TOTAL + 1.0 - t_all) / 2.0).clip(0)
ML, MR = M[0] * gain * 0.85, M[1] * gain * 0.85

# --- sfx
def sfx(sig, t, g=0.6, pan=0.0): put(sig, t, g, pan)
sfx(boom(), 0.0, 0.45); sfx(whoosh(0.5), 0.0, 0.5); sfx(sparkle(), 0.35, 0.35)
for c in CUTS[1:]:
    sfx(whoosh(0.4), c - 0.32, 0.45, rng.uniform(-.4, .4)); sfx(pop(), c + 0.06, 0.5, rng.uniform(-.3, .3))
for c in CUTS[:-1]:                                                    # headline typing ticks + keyword dings
    for dt, s_ in typing(9, 0.05): sfx(s_, c + 0.25 + dt, 0.35, -0.2)
    sfx(ding(1175 + 140 * (int(c) % 3), 0.7), c + 0.95, 0.4, 0.2)
for t_ in (28.0, 30.5, 32.1, 35.5, 37.5, 39.5, 44.5, 46.5, 48.5, 53.5, 58.5, 60.5, 63.5, 67.0): sfx(pop(), t_, 0.45, rng.uniform(-.5, .5)); sfx(ding(1568, 0.5), t_ + 0.03, 0.25, 0.3)
sfx(riser(3.2), 66.2, 0.55); sfx(whoosh(0.5), 68.9, 0.6); sfx(boom(), 69.4, 0.8); sfx(sparkle(), 69.45, 0.55); sfx(ding(1568, 1.4), 71.0, 0.4); sfx(sparkle(), 72.4, 0.4); sfx(pop(), 70.2, 0.6)
sfx(sparkle(), 75.5, 0.3)
L = L * 0.9 + ML; R = R * 0.9 + MR
pk = max(np.abs(L).max(), np.abs(R).max()); L, R = np.tanh(L / pk * 1.5) * 0.9, np.tanh(R / pk * 1.5) * 0.9
out = sys.argv[2]
pcm = (np.stack([L, R], 1) * 32767).astype("<i2")
with wave.open(out, "wb") as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(pcm.tobytes())
print("wrote", out)
