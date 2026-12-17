"""Quality check for a job's code-drawn animations (run before pushing; fix until it passes).

    python3 tools/anim_qc.py jobs/curious/<job>.json [out_dir]

For every animated scene it renders frames at the length the voice will take (words / 2.7 words a
second) and measures what a "lazy" animation gets wrong:

  STATIC    too few of the half-second steps change the picture (a slideshow, not motion)
  FLAT      the picture has almost no contrast or detail (an empty or plain-fill frame)
  OPENING   scene 1's very first frame is mostly empty: the hook needs the subject on screen from frame 0
  CAPTIONS  bright art sits in the caption band (70-85% height) where the spoken words appear
  TOPZONE   bright art in the top fifth, where the headline / hook title sits
  SAMECAM   the camera/picture barely changes over the whole scene (no push, no reveal)

It also writes one contact sheet per scene plus `sheet_all.jpg` for a human/agent to LOOK at, and
`qc.json`. Exit status 1 when anything is flagged. Numbers catch the lazy cases; the looking
(see prompts/script-v1.md, "Animation direction") catches the ugly ones.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from factory import tts  # noqa: E402

W, H = 1080, 1920
STEP = 0.5          # seconds between measured frames
MIN_MOVING = 0.6    # share of steps that must visibly change
MIN_MOVING_CTA = 0.3  # the like/share/subscribe end card is calmer on purpose once its three beats have landed
MOVE_EPS = 2.2      # mean abs luma change (0-255, on a 135x240 thumbnail) that counts as "changed"


def scene_seconds(s: dict) -> float:
    n = sum(len(tts.caption_text(l["text"]).split()) for l in tts.scene_lines(s))
    return max(2.5, n / 2.7 + 0.35)


def luma(im: Image.Image) -> np.ndarray:
    return np.asarray(im.convert("L").resize((135, 240)), dtype=np.float32)


def qc_scene(page, s: dict, first: bool, out: pathlib.Path, idx: int) -> dict:
    d = scene_seconds(s)
    params = s.get("anim_params", {})
    times = [min(d, i * STEP) for i in range(int(d / STEP) + 1)]
    thumbs, shots = [], []
    for t in times:
        page.evaluate("([t,d,p]) => window.draw(t,d,p)", [t, d, params])
        png = out / f"_f.png"
        page.screenshot(path=str(png))
        im = Image.open(png).convert("RGB")
        thumbs.append(luma(im))
        shots.append(im.copy())
    diffs = [float(np.abs(a - b).mean()) for a, b in zip(thumbs, thumbs[1:])]
    moving = sum(1 for x in diffs if x > MOVE_EPS) / max(1, len(diffs))
    total_change = float(np.abs(thumbs[0] - thumbs[-1]).mean())
    f0 = thumbs[0]
    band = np.asarray(shots[len(shots) // 2].convert("L"), dtype=np.float32)
    mid_all = [np.asarray(im.convert("L"), dtype=np.float32) for im in shots]
    cap_bright = float(np.mean([(m[1344:1632] > 170).mean() for m in mid_all]))
    top_bright = float(np.mean([(m[0:384] > 170).mean() for m in mid_all]))
    flags = []
    need = MIN_MOVING_CTA if s.get("beat") == "cta" else MIN_MOVING
    if moving < need:
        flags.append(f"STATIC: only {moving:.0%} of the half-second steps change (need {need:.0%}+)")
    if s.get("beat") != "cta" and float(f0.std()) < 14:
        flags.append(f"FLAT: first frame has almost no contrast (std {float(f0.std()):.0f})")
    if first:
        mid = f0[60:180, 20:115]  # the centre of the frame, where the subject must be
        if float(mid.std()) < 16:
            flags.append("OPENING: scene 1's first frame is nearly empty in the middle; show the subject from frame 0")
    if cap_bright > 0.03:
        flags.append(f"CAPTIONS: bright art covers {cap_bright:.1%} of the caption band (70-85% height); keep it empty")
    if top_bright > 0.05:
        flags.append(f"TOPZONE: bright art covers {top_bright:.1%} of the top fifth; the title sits there")
    if total_change < 6:
        flags.append("SAMECAM: the picture at the end looks like the start; add a push-in, reveal or change")
    # contact sheet: 6 frames spread over the scene
    pick = [shots[min(len(shots) - 1, round(i * (len(shots) - 1) / 5))] for i in range(6)]
    sheet = Image.new("RGB", (6 * 270, 480))
    for i, im in enumerate(pick):
        sheet.paste(im.resize((270, 480)), (270 * i, 0))
    sheet.save(out / f"scene{idx + 1}.jpg", quality=82)
    return {"scene": idx + 1, "seconds": round(d, 1), "moving": round(moving, 2), "change": round(total_change, 1),
            "caption_band": round(cap_bright, 3), "top_zone": round(top_bright, 3), "flags": flags}


def main() -> int:
    from playwright.sync_api import sync_playwright

    job = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else ROOT / "out" / "qc" / job["id"])
    out.mkdir(parents=True, exist_ok=True)
    results, sheets = [], []
    font = (ROOT / "assets/fonts/Anton-Regular.ttf").resolve().as_uri()
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": W, "height": H})
        cur = None
        for i, s in enumerate(job["scenes"]):
            if not s.get("anim"):
                results.append({"scene": i + 1, "flags": ["PICTURE: not an animation"] if i else []})
                continue
            if cur != s["anim"]:
                page.goto((ROOT / s["anim"]).resolve().as_uri())
                page.wait_for_function("typeof window.draw === 'function'")
                page.add_style_tag(content=f"@font-face{{font-family:Anton;src:url('{font}')}}")
                page.evaluate("document.fonts.load('100px Anton')")
                cur = s["anim"]
            r = qc_scene(page, s, i == 0, out, i)
            results.append(r)
            sheets.append(Image.open(out / f"scene{i + 1}.jpg"))
        b.close()
    (out / "_f.png").unlink(missing_ok=True)
    if sheets:
        allsheet = Image.new("RGB", (sheets[0].width, sum(im.height for im in sheets)))
        y = 0
        for im in sheets:
            allsheet.paste(im, (0, y))
            y += im.height
        allsheet.save(out / "sheet_all.jpg", quality=80)
    (out / "qc.json").write_text(json.dumps(results, indent=1))
    bad = 0
    for r in results:
        line = f"scene {r['scene']}: " + (", ".join(f"{k}={r[k]}" for k in ("seconds", "moving", "change") if k in r))
        print(line)
        for f in r["flags"]:
            bad += 1
            print("   FLAG", f)
    print(f"contact sheets: {out}/sheet_all.jpg ({bad} flag{'s' * (bad != 1)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
