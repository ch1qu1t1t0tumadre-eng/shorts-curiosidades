"""Mezcla: voz + ambiente por tramos (en bucle, con fundidos) + efectos en su fotograma + música muy baja + whoosh en cada corte.
Uso: python3 mix.py cfg.json out.mp3"""
import json, subprocess, sys, numpy as np
sys.path.insert(0, '/home/claude/shorts-curiosidades/pipeline')
import sonido
SR = 44100
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768
def norm(a, peak=0.9): return peak * a / (np.abs(a).max() + 1e-9)
def rms(a): return np.sqrt((a ** 2).mean() + 1e-12)
cfg = json.load(open(sys.argv[1])); FPS = 30
voice = load(cfg["voice"]); n = int(SR * (cfg["frames"] / FPS)); n = max(n, len(voice))
out = np.zeros(n); v = np.zeros(n); v[:len(voice)] = voice
amb = np.zeros(n)
for seg in cfg["amb"]:   # [file, f0, f1, gain]
    a = load(cfg["dir"] + "/" + seg[0] + ".mp3"); a = a / (rms(a) + 1e-9) * 0.1
    i0, i1 = int(seg[1] / FPS * SR), min(n, int(seg[2] / FPS * SR)); L = i1 - i0
    reps = np.tile(a, L // len(a) + 2)[:L] * seg[3]
    fade = int(0.25 * SR); env = np.ones(L); env[:fade] = np.linspace(0, 1, min(fade, L)); env[-fade:] = np.linspace(1, 0, min(fade, L))
    amb[i0:i1] += reps * env
fx = np.zeros(n)
for e in cfg["sfx"]:      # [file, frame, gain]
    a = norm(load(cfg["dir"] + "/" + e[0] + ".mp3")) * e[2]; i = int(e[1] / FPS * SR)
    if i >= n: continue
    m = min(len(a), n - i); fx[i:i + m] += a[:m]
for k, f in enumerate(cfg["cuts"][1:]):
    w = 0.2 * sonido.whoosh(seed=k); i = max(0, int((f - 4) / FPS * SR)); m = min(len(w), n - i); fx[i:i + m] += w[:m]
if cfg.get("music"):
    mus = np.zeros(n)
    for seg in cfg["music"]:   # [file, f0, f1, gain]: looping beds that crossfade
        a = load(cfg["dir"] + "/" + seg[0] + ".mp3"); a = a / (rms(a) + 1e-9) * 0.1
        i0, i1 = int(seg[1] / FPS * SR), min(n, int(seg[2] / FPS * SR)); L = i1 - i0
        reps = np.tile(a, L // len(a) + 2)[:L] * seg[3]
        fade = int(0.6 * SR); env = np.ones(L); env[:fade] = np.linspace(0, 1, min(fade, L)); env[-fade:] = np.linspace(1, 0, min(fade, L))
        mus[i0:i1] += reps * env
else:
    mus = sonido.musica(n / SR, seed=cfg.get("seed", 7)); mus = mus[:n] if len(mus) >= n else np.pad(mus, (0, n - len(mus)))
# ducking under the voice
envv = np.convolve(np.abs(v), np.ones(int(0.08 * SR)) / int(0.08 * SR), mode="same"); duck = 1 - 0.45 * np.clip(envv / 0.08, 0, 1); duckfx = 1 - 0.6 * np.clip(envv / 0.08, 0, 1); duckamb = 1 - 0.65 * np.clip(envv / 0.08, 0, 1)
out = v * 1.0 + amb * cfg.get("amb_gain", 0.2) * duckamb + fx * cfg.get("fx_gain", 0.18) * duckfx + mus * cfg.get("music_gain", 0.05) * duckamb
vr = rms(v[np.abs(v) > 0.01]); fr = rms((fx * cfg.get("fx_gain", 0.18) * duckfx)[np.abs(fx) > 0.01]) if np.any(np.abs(fx) > 0.01) else 0
ar = rms((amb * cfg.get("amb_gain", 0.2) * duckamb)[np.abs(amb) > 0.001]) if np.any(np.abs(amb) > 0.001) else 0
print("voz/ambiente dB:", round(20 * np.log10(vr / (ar + 1e-9)), 1))
mr = rms((mus * cfg.get("music_gain", 0.05) * duckamb)[np.abs(mus) > 0.001]) if np.any(np.abs(mus) > 0.001) else 0
print("voz/música dB:", round(20 * np.log10(vr / (mr + 1e-9)), 1))
print("voz/efectos dB:", round(20 * np.log10(vr / (fr + 1e-9)), 1))
out = out / max(1.0, np.abs(out).max() / 0.97)
pcm = (out * 32767).astype(np.int16).tobytes()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-b:a", "192k", sys.argv[2]], input=pcm, check=True)
print("ok", sys.argv[2], round(n / SR, 2))
