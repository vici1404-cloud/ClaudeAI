"""Synthesise an original cinematic/electronic bed for the Como video and duck it under the voice."""
import numpy as np, json, subprocess, sys
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
VO_OFF = 0.3          # voice starts this many seconds into the video
DUR = 60.5
BPM = 120; BEAT = 60 / BPM; BAR = 4 * BEAT
N = int(SR * DUR)
rng = np.random.default_rng(7)

def t_(sec): return np.arange(int(sec * SR)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def saw(f, t): return 2 * ((f * t) % 1) - 1
def add(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += g * x[: j - i]

def kick():
    t = t_(0.45); f = 45 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
def clap():
    t = t_(0.25); n = rng.standard_normal(len(t))
    return lp(hp(n, 900), 5000) * np.exp(-t * 18) * 0.6
def hat():
    t = t_(0.06); return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 70) * 0.25
def hit():
    t = t_(2.5); n = rng.standard_normal(len(t))
    boom = np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-t * 6)) / SR) * np.exp(-t * 2.2)
    return boom + lp(n, 1800) * np.exp(-t * 4) * 0.5
def riser(sec):
    t = t_(sec); n = rng.standard_normal(len(t)); out = np.zeros_like(n)
    for k in range(8):  # sweep a noise band upward in chunks
        a, b = int(len(t) * k / 8), int(len(t) * (k + 1) / 8)
        out[a:b] = lp(hp(n[a:b], 200 + 600 * k), 1500 + 1800 * k)
    return out * (t / sec) ** 2 * 0.5

# A minor progression: Am F C G (one bar each)
CH = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
ROOT = [45, 41, 36, 43]
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)

def pad_bar(ch, g=1.0):
    t = t_(BAR); x = sum(saw(mtof(m) * d, t) for m in ch for d in (0.997, 1.003))
    env = np.minimum(1, t / 0.4) * np.minimum(1, (BAR - t) / 0.3)
    return lp(x, 1400) * env * 0.08 * g
def bass_note(m, sec):
    t = t_(sec); return lp(saw(mtof(m - 12), t) + 0.5 * np.sin(2 * np.pi * mtof(m - 12) * t), 380) * np.exp(-t * 3) * 0.35
def arp_note(m):
    t = t_(BEAT / 2); return lp(np.sign(np.sin(2 * np.pi * mtof(m + 12) * t)), 2600) * np.exp(-t * 9) * 0.06

L = np.zeros(N)
V = lambda s: s + VO_OFF   # voice time -> video time

# sections in video time
S_hook = (0, V(7.48)); S_setup = (V(7.48), V(18.91)); S_build = (V(18.91), V(25.5))
S_full1 = (V(25.5), V(37.86)); S_break = (V(37.86), V(39.9)); S_full2 = (V(41.69), V(51.15)); S_out = (V(51.15), DUR)

bars = int(DUR / BAR) + 1
for b in range(bars):
    t0 = b * BAR; ci = b % 4
    inside = lambda S: S[0] - 1e-6 <= t0 < S[1]
    if inside(S_break) or (S_break[1] <= t0 < S_full2[0]): continue
    g_pad = 0.6 if inside(S_hook) else 1.0
    add(L, pad_bar(CH[ci], g_pad), t0)
    for k in range(4):
        tb = t0 + k * BEAT
        if tb >= DUR - 0.8: break
        if S_break[0] <= tb < S_full2[0]: continue
        full = S_full1[0] <= tb < S_full1[1] or S_full2[0] <= tb < S_full2[1]
        build = S_build[0] <= tb < S_build[1]
        if full or build or (S_setup[0] <= tb < S_setup[1] and k in (0, 2)) or (tb < S_hook[1] and k == 0):
            add(L, kick(), tb, 0.9 if full else 0.6)
        if full and k in (1, 3): add(L, clap(), tb)
        if full or build or tb < S_hook[1]:
            for h in range(2): add(L, hat(), tb + h * BEAT / 2, 0.8 if full else 0.5)
        if full or build or S_out[0] <= tb:
            add(L, bass_note(ROOT[ci], BEAT * 0.9), tb, 1.0 if full else 0.6)
        if full or build:
            ch = CH[ci]
            for h in range(2): add(L, arp_note(ch[(k * 2 + h) % 3]), tb + h * BEAT / 2)

# riser into Lens and impacts on "Nine" and "one"
add(L, riser(S_break[1] - S_break[0] + 0.2), S_break[0] - 0.2, 0.9)
add(L, hit(), V(39.9), 0.9); add(L, hit(), V(40.89), 1.0)
add(L, riser(2.0), V(18.91) - 2.0, 0.6)          # into the promotions
add(L, hit(), V(18.91), 0.6); add(L, hit(), V(25.51), 0.5)
add(L, hit(), 0.0, 0.7)                           # cold open hit
add(L, hit(), V(58.93) + 0.15, 0.8)               # end button
# fade out tail
fade = np.ones(N); fl = int(1.2 * SR); fade[-fl:] = np.linspace(1, 0, fl); L *= fade

# stereo widen slightly with a short delay on the right
R = np.concatenate([np.zeros(int(0.012 * SR)), L[:-int(0.012 * SR)]])
mus = np.stack([L, 0.85 * L + 0.15 * R], 1)
mus /= np.max(np.abs(mus)) + 1e-9

# ducking envelope from the voice
vo = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
vo = np.frombuffer(vo, np.float32)
env = np.zeros(N); i = int(VO_OFF * SR); env[i:i + len(vo)] = np.abs(vo[: N - i])
win = int(0.25 * SR); env = np.convolve(env, np.ones(win) / win, 'same')
env = np.clip(env / (np.percentile(env[env > 0], 80) + 1e-9), 0, 1)
duck = 1 - 0.6 * env                               # about -8 dB under speech
smooth = int(0.12 * SR); duck = np.convolve(duck, np.ones(smooth) / smooth, 'same')
mus *= duck[:, None] * 0.5
wavfile.write(sys.argv[2], SR, (mus * 32767).astype(np.int16))
print('wrote', sys.argv[2], DUR, 's')
