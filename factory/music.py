"""Background music made in code (no downloads, no licences), different every day.

Prashant 2026-12-17: "the sound effect and music needs to differ and not be exactly the same on a
day-to-day basis". So the bed is composed per video, not picked from a fixed library:

* STYLE rotates daily (marimba / bell pad / lofi keys / pizzicato), so neighbours never match;
* KEY walks the circle of fifths, MODE and CHORD PROGRESSION rotate on their own cycles;
* TEMPO and the melody are seeded by the job id, so even the same style+key sounds new.

It enters softly under the hook, adds layers as the explanation builds, and resolves on the tonic
under the end card. It is quiet by design (the voice always leads); assemble() ducks it further.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import wave
from pathlib import Path

import numpy as np

SR = 48000
STYLES = ["marimba", "bell_pad", "lofi_keys", "pizzicato"]
MODES = {  # semitone offsets of the 7 scale degrees
    "major": [0, 2, 4, 5, 7, 9, 11],
    "lydian": [0, 2, 4, 6, 7, 9, 11],
    "mixolydian": [0, 2, 4, 5, 7, 9, 10],
    "dorian": [0, 2, 3, 5, 7, 9, 10],
}
MODE_NAMES = list(MODES)
PROGRESSIONS = [  # scale degrees (0-based) of the chord roots, one chord per bar, 4 bars
    [0, 5, 3, 4], [0, 3, 5, 4], [5, 3, 0, 4], [0, 4, 5, 3], [0, 2, 3, 4], [3, 0, 4, 5],
]


def _day(date: str, seed: str) -> int:
    try:
        return dt.date.fromisoformat(str(date)[:10]).toordinal()
    except ValueError:
        return int(hashlib.sha256(seed.encode()).hexdigest(), 16) % 10000


def plan(date: str, seed: str) -> dict:
    """The musical choices for this video. Deterministic: same date + id, same music."""
    day = _day(date, seed)
    h = int(hashlib.sha256(seed.encode()).hexdigest(), 16)
    return {
        "style": STYLES[day % len(STYLES)],
        "key": (day * 7) % 12,  # semitones above C; +7 each day = circle of fifths
        "mode": MODE_NAMES[(day // 2 + 1) % len(MODE_NAMES)],
        "progression": PROGRESSIONS[(day * 5 + h) % len(PROGRESSIONS)],
        "bpm": 88 + (h >> 8) % 21,  # 88-108
        "seed": h & 0xFFFFFFFF,
    }


def signature(date: str, seed: str) -> tuple:
    p = plan(date, seed)
    return (p["style"], p["key"], p["mode"])


# ---------------------------------------------------------------- voices
def _t(d: float) -> np.ndarray:
    return np.arange(int(d * SR)) / SR


def _midi(m: float) -> float:
    return 440.0 * 2 ** ((m - 69) / 12)


def _env(n: int, a: float, decay: float) -> np.ndarray:
    a = max(1, int(a * SR))
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a)
    e[a:] = np.exp(-np.linspace(0, 1, n - a) * decay)
    return e


def _marimba(m, d):
    t = _t(d)
    f = _midi(m)
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30)
            + 0.15 * np.sin(2 * np.pi * 10 * f * t) * np.exp(-t * 60)) * _env(len(t), 0.002, 9)


def _pluck(m, d):
    t = _t(d)
    f = _midi(m)
    s = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.3 * np.exp(-t * (5 + 3 * k)) for k in range(1, 7))
    return s * _env(len(t), 0.001, 7) * 0.8


def _ep(m, d):  # soft electric-piano-ish tone
    t = _t(d)
    f = _midi(m)
    s = np.sin(2 * np.pi * f * t + 0.8 * np.sin(2 * np.pi * f * t) * np.exp(-t * 6)) + 0.2 * np.sin(2 * np.pi * 2 * f * t)
    return s * _env(len(t), 0.004, 3.2)


def _pad(m, d):
    t = _t(d)
    f = _midi(m)
    s = sum(np.sin(2 * np.pi * f * k * (1 + det) * t) / k
            for k in (1, 2, 3) for det in (-0.003, 0.0, 0.003))
    n = len(t)
    a = min(int(0.5 * SR), n // 2)
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a)
    e[-a:] = np.linspace(1, 0, a)
    return s * e / 6


def _bell(m, d):
    t = _t(d)
    f = _midi(m)
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dc)
            for r, a, dc in ((1, 1, 2.2), (2.76, 0.45, 3.4), (5.4, 0.25, 5), (8.93, 0.12, 8)))
    return s * _env(len(t), 0.001, 0.5) * 0.7


def _kick(d=0.3):
    t = _t(d)
    return np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t * 28)) / SR) * np.exp(-t * 11)


def _hat(rng, d=0.06):
    n = int(d * SR)
    x = rng.standard_normal(n)
    x = np.diff(x, prepend=0)  # crude high-pass
    return x * np.exp(-np.linspace(0, 1, n) * 40)


def _snap(rng, d=0.14):
    n = int(d * SR)
    t = np.arange(n) / SR
    return (rng.standard_normal(n) * 0.6 + np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 28)


def _reverb(x: np.ndarray, rng, secs=1.1, wet=0.22) -> np.ndarray:
    n = int(secs * SR)
    ir = rng.standard_normal(n) * np.exp(-np.linspace(0, 1, n) * 6)
    ir /= np.abs(ir).sum()
    m = 1 << (len(x) + n).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[: len(x)]
    return x * (1 - wet) + y * wet * 4


# ---------------------------------------------------------------- composition
def generate(date: str, seed: str, total: float, out: Path, rms: float = 0.022) -> tuple[Path, dict]:
    """Compose and write music/bed.wav of `total` seconds; returns (path, the plan used)."""
    p = plan(date, seed)
    rng = np.random.default_rng(p["seed"])
    n = int((total + 1.0) * SR)
    track = np.zeros(n)
    scale = MODES[p["mode"]]
    beat = 60.0 / p["bpm"]
    bar = 4 * beat
    root = 48 + p["key"]  # C3 + key

    def degree(deg, octave=0):
        o, k = divmod(deg, 7)
        return root + scale[k] + 12 * (o + octave)

    def put(sig, at, gain=1.0):
        i = int(at * SR)
        if i >= n:
            return
        seg = sig[: n - i] * gain
        track[i:i + len(seg)] += seg

    bars = int(total / bar) + 2
    style = p["style"]
    for b in range(bars):
        t0 = b * bar
        ch = p["progression"][b % 4]
        tri = [degree(ch), degree(ch + 2), degree(ch + 4)]
        last = t0 + bar >= total - bar  # resolve on the tonic under the end card
        if last:
            tri = [degree(0), degree(2), degree(4)]
        # intensity: soft under the hook, fuller as the explanation builds, full at the payoff
        lvl = 0 if b < 1 else (1 if b < 3 else 2)
        if style in ("bell_pad", "lofi_keys", "marimba"):
            for m in tri:
                put(_pad(m, bar + 0.4), t0, 0.5 if style == "bell_pad" else 0.28)
        if style == "bell_pad":
            for k in range(4):  # slow bell melody, random walk on the scale
                if lvl >= 1 or k == 0:
                    deg = ch + [0, 2, 4, 7, 4, 2][int(rng.integers(0, 6))]
                    put(_bell(degree(deg, 1), 3.0), t0 + k * beat, 0.34)
        elif style == "marimba":
            pat = [0, 2, 4, 2, 7, 4, 2, 4]  # 8th-note arpeggio over the chord
            for k in range(8):
                if lvl == 0 and k % 2:
                    continue
                if rng.random() < 0.1:
                    continue
                put(_marimba(degree(ch + pat[k], 1), 0.5), t0 + k * beat / 2, 0.55)
            if lvl >= 1:
                for k in range(4):
                    put(_hat(rng), t0 + k * beat + beat / 2, 0.18)
            if lvl >= 2:
                put(_kick(), t0, 0.5)
                put(_kick(), t0 + 2 * beat, 0.4)
        elif style == "lofi_keys":
            sw = 0.12 * beat  # swing
            for k, m in enumerate(tri + [degree(ch + 7)]):
                put(_ep(m + 12, 1.6), t0 + (0 if k < 3 else beat * 2 + sw), 0.28)  # chord stabs
            if lvl >= 1:
                put(_kick(), t0, 0.55)
                put(_kick(), t0 + 2.5 * beat, 0.4)
                put(_snap(rng), t0 + beat, 0.3)
                put(_snap(rng), t0 + 3 * beat, 0.3)
                for k in range(8):
                    put(_hat(rng), t0 + k * beat / 2 + (sw if k % 2 else 0), 0.14)
            if lvl >= 2:
                for k in range(2):
                    deg = ch + [2, 4, 7, 9][int(rng.integers(0, 4))]
                    put(_ep(degree(deg, 1), 0.9), t0 + (1.5 + 2 * k) * beat, 0.3)
        elif style == "pizzicato":
            pat = [0, 4, 2, 4, 0, 4, 7, 4]
            for k in range(8):
                if rng.random() < 0.18 or (lvl == 0 and k % 2):
                    continue
                put(_pluck(degree(ch + pat[k]), 0.35), t0 + k * beat / 2, 0.7)
            put(_pluck(degree(ch, -1), 0.6), t0, 0.7)
            if lvl >= 1:
                for k in range(4):
                    put(_hat(rng, 0.04), t0 + k * beat + beat / 2, 0.14)
            if lvl >= 2:
                put(_snap(rng, 0.1), t0 + beat, 0.22)
                put(_snap(rng, 0.1), t0 + 3 * beat, 0.22)

    track = _reverb(track, rng)
    track[:int(0.4 * SR)] *= np.linspace(0, 1, int(0.4 * SR))  # soft entrance
    cur = np.sqrt(np.mean(track[: int(total * SR)] ** 2)) + 1e-9
    track = np.clip(track * (rms / cur), -1, 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((track * 32767).astype(np.int16).tobytes())
    return out, p
