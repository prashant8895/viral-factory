"""Sound effects, made in code (no downloads, no licence questions).

Claude picks one per scene in the script ("sfx": "boom"); every cut also gets a
soft whoosh. `build_track` lays them on a timeline under the voice.

2026-12-17 (Prashant: sound must differ from day to day): the random generator is now seeded per
video (job id), and every video gets a "kit" (pitch, brightness, decay) chosen by its date so two
days in a row never share one. Each cue is also nudged a little (pitch, level) so a repeated sound
within one video isn't a copy. A scene with no "sfx" gets an accent picked from the kit's palette.
"""
from __future__ import annotations

import hashlib
import wave
from pathlib import Path

import numpy as np

SR = 48000
rng = np.random.default_rng(7)  # reseeded per video in build_track


def _env(n: int, attack: float, decay: float) -> np.ndarray:
    a = max(1, int(attack * SR))
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a)
    e[a:] = np.exp(-np.linspace(0, 1, n - a) * decay)
    return e


def _bandpass_sweep(noise: np.ndarray, f0: float, f1: float) -> np.ndarray:
    """Cheap moving band-pass: a one-pole low-pass minus a lower one, with sweeping cutoffs."""
    out = np.zeros_like(noise)
    lo = hi = 0.0
    freqs = np.geomspace(f0, f1, len(noise))
    for i, x in enumerate(noise):
        a_hi = 1 - np.exp(-2 * np.pi * freqs[i] * 1.6 / SR)
        a_lo = 1 - np.exp(-2 * np.pi * freqs[i] * 0.6 / SR)
        hi += a_hi * (x - hi)
        lo += a_lo * (x - lo)
        out[i] = hi - lo
    return out


def whoosh(d=0.45):
    n = int(d * SR)
    s = _bandpass_sweep(rng.standard_normal(n), 300, 4000)
    return s * np.sin(np.linspace(0, np.pi, n)) ** 2


def boom(d=1.2):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 30 + 55 * np.exp(-t * 6)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    hit = rng.standard_normal(n) * np.exp(-t * 40) * 0.4
    return np.tanh((tone + hit) * 2.2) * _env(n, 0.004, 4)


def thud(d=0.35):
    n = int(d * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 12) + 40) / SR) * _env(n, 0.002, 9)


def pop(d=0.12):
    n = int(d * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(900 + 700 * np.exp(-t * 60)) / SR) * _env(n, 0.001, 18)


def ding(d=1.4):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((1318, 1), (2637, 0.35), (3951, 0.15)))
    return s * _env(n, 0.002, 5) * 0.6


def riser(d=1.6):
    n = int(d * SR)
    s = _bandpass_sweep(rng.standard_normal(n), 200, 6000)
    return s * np.linspace(0, 1, n) ** 2


def sparkle(d=0.9):
    n = int(d * SR)
    out = np.zeros(n)
    for k in range(9):
        start = int(k * n / 11)
        m = int(0.12 * SR)
        f = 2000 + 400 * k
        seg = np.sin(2 * np.pi * f * np.arange(m) / SR) * _env(m, 0.001, 20) * 0.5
        out[start:start + m] += seg[: max(0, min(m, n - start))]
    return out


def boing(d=0.7):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 220 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4) + 120 * np.exp(-t * 5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.003, 4) * 0.7


def tick(d=1.0):
    n = int(d * SR)
    out = np.zeros(n)
    for k, f in enumerate((1800, 1200, 1800, 1200)):
        start = int(k * 0.25 * SR)
        m = int(0.03 * SR)
        out[start:start + m] += np.sin(2 * np.pi * f * np.arange(m) / SR) * _env(m, 0.0005, 30)
    return out


def crash(d=1.0):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = rng.standard_normal(n) * np.exp(-t * 5)
    return (s + 0.6 * thud(d)) * 0.7


def swish(d=0.35):
    n = int(d * SR)
    s = _bandpass_sweep(rng.standard_normal(n), 1500, 7000)
    return s * np.sin(np.linspace(0, np.pi, n)) ** 3


def click(d=0.08):
    n = int(d * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2600 * t) + 0.5 * rng.standard_normal(n)) * _env(n, 0.0003, 60)


def bubble(d=0.25):
    n = int(d * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(400 + 1600 * t / d) / SR) * _env(n, 0.003, 14)


def zap(d=0.3):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 3500 * np.exp(-t * 9) + 200
    return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 * _env(n, 0.001, 8)


def chime(d=1.3):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((880, 1), (1320, 0.5), (1760, 0.25), (2640, 0.1)))
    return s * _env(n, 0.002, 4.5) * 0.5


def thump(d=0.5):
    n = int(d * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(55 + 80 * np.exp(-t * 18)) / SR) * _env(n, 0.003, 7)


def shimmer(d=1.2):
    n = int(d * SR)
    t = np.arange(n) / SR
    out = sum(np.sin(2 * np.pi * f * t + k) * (0.5 + 0.5 * np.sin(2 * np.pi * (3 + k) * t))
              for k, f in enumerate((1568, 2093, 2637, 3136)))
    return out * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.3


SOUNDS = {"whoosh": whoosh, "boom": boom, "thud": thud, "pop": pop, "ding": ding, "riser": riser,
          "sparkle": sparkle, "boing": boing, "tick": tick, "crash": crash, "swish": swish,
          "click": click, "bubble": bubble, "zap": zap, "chime": chime, "thump": thump, "shimmer": shimmer}
LEVEL = {"whoosh": 0.22, "boom": 0.55, "thud": 0.45, "pop": 0.35, "ding": 0.3, "riser": 0.3,
         "sparkle": 0.3, "boing": 0.4, "tick": 0.35, "crash": 0.45, "swish": 0.2, "click": 0.3,
         "bubble": 0.3, "zap": 0.25, "chime": 0.3, "thump": 0.5, "shimmer": 0.22}
# The cut sound between scenes rotates too (it was always the same whoosh).
CUT_SOUNDS = ["whoosh", "swish", "whoosh", "click", "swish", "whoosh"]
# Accents for a scene that names none: soft, never the loud ones.
ACCENTS = ["pop", "tick", "bubble", "click", "chime", "swish", "ding", "sparkle"]

# pitch: speed multiplier; bright: >1 adds air, <1 darkens; decay: >1 rings longer.
KITS = {
    "clean":   {"pitch": 1.00, "bright": 1.0, "decay": 1.0},
    "warm":    {"pitch": 0.90, "bright": 0.6, "decay": 1.2},
    "bright":  {"pitch": 1.18, "bright": 1.6, "decay": 0.85},
    "deep":    {"pitch": 0.80, "bright": 0.7, "decay": 1.1},
    "glassy":  {"pitch": 1.32, "bright": 1.9, "decay": 1.0},
    "punchy":  {"pitch": 1.06, "bright": 1.2, "decay": 0.7},
}


def kit_for(date: str, seed: str = "") -> str:
    """One kit per day, rotating, so consecutive days never share one."""
    import datetime as dt
    try:
        day = dt.date.fromisoformat(str(date)[:10]).toordinal()
    except ValueError:
        day = int(hashlib.sha256(seed.encode()).hexdigest(), 16) % 10000
    names = list(KITS)
    return names[(day * 5 + 2) % len(names)]  # 5 is coprime with 6: every kit, no neighbours alike


def _shape(s: np.ndarray, kit: dict, r: np.random.Generator) -> np.ndarray:
    pitch = kit["pitch"] * 2 ** (r.uniform(-1.2, 1.2) / 12)  # +/- a bit more than a semitone per cue
    n = max(8, int(len(s) / pitch))
    s = np.interp(np.linspace(0, len(s) - 1, n), np.arange(len(s)), s)
    b = kit["bright"]
    lp = np.zeros_like(s)  # one-pole low-pass at ~2.5 kHz splits low and high
    a, y = 1 - np.exp(-2 * np.pi * 2500 / SR), 0.0
    for i, x in enumerate(s):
        y += a * (x - y)
        lp[i] = y
    s = lp + (s - lp) * b
    if kit["decay"] != 1.0:  # stretch or shorten the tail
        env = np.exp(-np.linspace(0, 1, len(s)) * 1.5 * (1 - 1 / kit["decay"]))
        s = s * env
    return s


def build_track(cues: list[tuple[float, str]], total: float, out: Path, seed: str = "", date: str = "") -> Path:
    """cues = [(time_in_seconds, sound_name)]. Unknown names are an error, so typos get caught.
    seed (the job id) and date pick this video's kit and its random detail."""
    global rng
    rng = np.random.default_rng(int(hashlib.sha256((seed or "x").encode()).hexdigest()[:8], 16))
    r = np.random.default_rng(int(hashlib.sha256((seed or "x").encode()).hexdigest()[8:16], 16))
    kit = KITS[kit_for(date, seed)]
    track = np.zeros(int((total + 3) * SR))
    for at, name in cues:
        if name not in SOUNDS:
            raise ValueError(f"Unknown sound effect '{name}'. Use one of: {', '.join(SOUNDS)}")
        s = _shape(SOUNDS[name](), kit, r)
        s = s / (np.abs(s).max() + 1e-9) * LEVEL[name] * r.uniform(0.88, 1.08)
        if name == "riser":  # a riser should peak on the cue, not start there
            at = max(0.0, at - len(s) / SR)
        i = int(at * SR)
        track[i:i + len(s)] += s[: len(track) - i]
    track = np.clip(track[: int(total * SR)], -1, 1)
    with wave.open(str(out), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((track * 32767).astype(np.int16).tobytes())
    return out
