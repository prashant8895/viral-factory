"""Render one job file into a finished video.

    python -m factory.render jobs/curious/2026-11-05-sleep.json

Writes out/<id>/final.mp4, thumb.jpg and meta.json, and state/<id>.json.
"""
from __future__ import annotations

import json
import os
import random
import re
import shutil
import sys
from pathlib import Path

from . import anim, channels, music as music_mod, quiz, sfx, tts, video, visuals

ROOT = Path(__file__).resolve().parent.parent


def check_job(job: dict) -> None:
    need = ["id", "channel", "hook_text", "scenes", "youtube", "instagram", "facebook"]
    missing = [k for k in need if k not in job]
    if missing:
        raise ValueError(f"Job is missing: {missing}")
    words = sum(len(tts.caption_text(l["text"]).split()) for s in job["scenes"] for l in tts.scene_lines(s))
    said = " ".join(tts.caption_text(l["text"]) for s in job["scenes"] for l in tts.scene_lines(s))
    if len(re.findall(r"oh,?\s+that'?s\s+why", said, re.I)) > 1:
        raise ValueError("Say 'oh, that's why' at most once per video")
    for s in job["scenes"]:  # delivery tags must be ones the voice knows, or they get read out
        for l in tts.scene_lines(s):
            bad = [t for t in tts.TAG_RE.findall(l["text"]) if t.lower().strip() not in tts.VOICE_TAGS]
            if bad:
                raise ValueError(f"Unknown voice tag(s) {bad} in: {l['text'][:60]!r}")
            if re.search(r"(^|[.!?]\s+)oh,?\s+that'?s\s+why\s*[!.]", tts.caption_text(l["text"]), re.I):
                raise ValueError("'Oh, that's why!' as a sentence of its own sounds abrupt (Prashant). "
                                 "Weave it into a sentence, e.g. \"that's your little 'oh, that's why' moment\".")
            if len(tts.TAG_RE.findall(l["text"])) > 2:
                raise ValueError(f"Max 2 voice tags per scene: {l['text'][:60]!r}")
    if not 40 <= words <= 210:
        raise ValueError(f"Spoken text is {words} words; playbook says Curious 110–135 from 2026-11-23 (drama 60–110)")
    check_search_text(job)
    check_engagement(job)
    if job.get("format") == "v3":
        check_v3_opener(job)
    elif job.get("format") == "v2":
        check_v2_opener(job)
    elif job.get("hook_style") in ("ever-wondered", "curiosity"):  # Curious house hook since 2026-11-12
        first = tts.caption_text(tts.scene_lines(job["scenes"][0])[0]["text"]).replace("*", "").strip()
        if "?" not in first:
            raise ValueError(f"Line 1 must open a real question the video answers (the 'Ever wondered why...?' idea): {first[:60]!r}")
        opener = " ".join(re.findall(r"[a-z']+", first.lower())[:3])
        for prev in _recent_openers(job):
            if prev == opener:
                raise ValueError(f'Line 1 starts like one of the last 3 videos ("{opener} ..."): vary the opening')


def _engagement(job: dict) -> dict:
    try:
        eng = channels.load(job["channel"]).get("engagement") or {}
    except Exception:
        return {}
    return eng if eng and str(job.get("date") or "") >= eng.get("since", "9999") else {}


def _max_seconds(job: dict, ch: dict) -> float:
    """Whole-video cap (voice + quiz hold). 89.5 s = Facebook Reels limit; engagement.max_seconds
    (from its 'since' date) is the playbook cap. Format v2 (2026-12-09) has its own cap."""
    if job.get("format") == "v3":
        return min(89.5, float((ch.get("v3") or {}).get("max_seconds", 62)))
    if job.get("format") == "v2":
        return min(89.5, float((ch.get("v2") or {}).get("max_seconds", 55)))
    eng = ch.get("engagement") or {}
    cap = eng.get("max_seconds") or {}
    if cap and str(job.get("date") or "") >= cap.get("since", "9999"):
        return min(89.5, float(cap["seconds"]))
    return 89.5


QUESTION_START = {"why", "how", "what", "what's", "whats", "which", "where", "who", "when", "is", "are", "do",
                  "does", "did", "can", "could", "would", "will", "should", "have", "has", "ever", "guess"}


def _first_sentence(text: str) -> str:
    t = tts.caption_text(text).replace("*", "").strip()
    m = re.search(r"[.?!]", t)
    return t[: m.end()] if m else t


def check_v2_opener(job: dict) -> None:
    """Format v2 (Prashant 2026-12-09: "start directly with the question; it should be engaging").
    Data: in 26 of our last 33 videos the question came after 10-14 words of set-up (~5-6 s at our
    pace), while Instagram counts a skip in the first 3 s and YouTube retention falls hardest from
    second 5 to 10. So the FIRST sentence is the question, from its first word, and short."""
    first = _first_sentence(tts.scene_lines(job["scenes"][0])[0]["text"])
    words = re.findall(r"[A-Za-z0-9']+", first.lower())
    if not first.endswith("?"):
        raise ValueError(f"v2: the first sentence must BE the question, ending in '?': {first[:70]!r}")
    if len(words) > 12:
        raise ValueError(f"v2: the opening question is {len(words)} words; keep it to 12 or fewer "
                         f"(said in ~3 s): {first!r}")
    if words and words[0] not in QUESTION_START:
        raise ValueError(f"v2: start with the question itself (Why / How / What / Is / Do / Can ...), "
                         f"not set-up: {first!r}")
    opener = " ".join(words[:3])
    for prev in _recent_openers(job):
        if prev == opener:
            raise ValueError(f'v2: line 1 starts like one of the last 3 videos ("{opener} ..."): vary it')


def check_v2(job: dict) -> None:
    """Format v2 structure: question first, the answer's first piece by ~second 4, a new framing
    every ~2-3 s, payoff in the second half, no quiz/shoutout cards (they ran at the end, after
    most viewers had left: 32% still watching at 30 s)."""
    sc = job["scenes"]
    if any(s.get("quiz") or s.get("shoutout") for s in sc):
        raise ValueError("v2: no quiz or shoutout scenes (the video ends on the payoff)")
    beats = [s.get("beat") for s in sc]
    if beats[:1] != ["hook"]:
        raise ValueError('v2: scene 1 needs "beat": "hook" (the question)')
    if "payoff" not in beats or beats.index("payoff") < len(sc) // 2:
        raise ValueError('v2: a "payoff" scene in the second half')
    for i, s in enumerate(sc):
        n = sum(len(tts.caption_text(l["text"]).split()) for l in tts.scene_lines(s))
        if n > 22:
            raise ValueError(f"v2: scene {i + 1} has {n} words (~8 s on one framing); max 22, split it")
        if s.get("motion") == "zoom":
            if not s.get("focus"):
                raise ValueError(f'v2: scene {i + 1} uses "motion": "zoom" but has no "focus" {{"x","y"}}')
            if any(o.get("type") in ("arrow", "ring", "cross", "tick") for o in s.get("overlays", [])):
                raise ValueError(f"v2: scene {i + 1} zooms, so arrows/rings would miss the object; use the zoom itself")
    words = sum(len(tts.caption_text(l["text"]).split()) for s in sc for l in tts.scene_lines(s))
    if not 70 <= words <= 140:
        raise ValueError(f"v2: {words} spoken words; aim for 85-125 (35-50 s at a natural pace)")

WEAK_OPENERS = ("hey", "hi", "hello", "welcome", "today", "so", "okay", "ok", "well", "um", "in this video",
                "let's", "lets", "did you know", "have you ever wondered", "have you ever noticed",
                "here's a fact", "here is a fact", "fun fact", "quick question")


def _first_line(job: dict) -> str:
    return tts.caption_text(tts.scene_lines(job["scenes"][0])[0]["text"]).replace("*", "").strip()


def check_v3_opener(job: dict) -> None:
    """Format v3 hook (Prashant 2026-12-17: "start with a GOOD hook statement all the time").
    The hook is what the viewer hears in the first ~3 s. It must (1) start on the claim itself, not
    a greeting or a stock phrase, (2) be about the viewer's own thing ("you"/"your"), (3) be short
    enough to say in 3 s, (4) leave a gap only the video closes (a contradiction, an impossible-
    sounding claim, a question, a dare) and (5) not start like the last 3 videos."""
    first = _first_line(job)
    low = first.lower()
    words = re.findall(r"[A-Za-z0-9']+", low)
    if len(words) > 14:
        raise ValueError(f"v3: the hook is {len(words)} words; 14 or fewer so it lands in ~3 s: {first!r}")
    if len(words) < 4:
        raise ValueError(f"v3: the hook is too thin ({len(words)} words); give it a claim or a question: {first!r}")
    for weak in WEAK_OPENERS:
        if low.startswith(weak + " ") or low.startswith(weak + ","):
            raise ValueError(f'v3: the hook starts with a stock opener ("{weak} ..."): start on the claim itself: {first!r}')
    if not re.search(r"\b(you|your|you're|you've|yours|we|our)\b", low):
        raise ValueError(f'v3: the hook must be about the viewer\'s own thing ("you"/"your"): {first!r}')
    if "?" not in first and not re.search(r"\b(lying|wrong|secret|hidden|never|every|always|actually|on purpose|"
                                          r"mistake|trick|lie|fooled|only|bet|can't|cannot|impossible|dangerous)\b", low):
        raise ValueError("v3: the hook must open a gap: a question, or a claim with tension (lying / wrong / hidden / "
                         f"on purpose / you can't ...): {first!r}")
    hook_words = len(re.findall(r"[A-Za-z0-9']+", re.sub(r"\*", "", job.get("hook_text", ""))))
    if not 2 <= hook_words <= 6:
        raise ValueError(f"v3: hook_text (on screen from frame 1) should be 2-6 words, got {hook_words}")
    opener = " ".join(words[:3])
    for prev in _recent_openers(job):
        if prev == opener:
            raise ValueError(f'v3: the hook starts like one of the last 3 videos ("{opener} ..."): vary it')


def _scene_words(s: dict) -> int:
    return sum(len(tts.caption_text(l["text"]).split()) for l in tts.scene_lines(s))


def _recent_v3(job: dict, n: int = 3) -> list[dict]:
    base = re.sub(r"-(en|hi)$", "", job.get("id", ""))
    out = []
    for f in sorted((ROOT / "jobs" / "curious").glob("curious-20*.json"), reverse=True):
        if f.stem == base or len(out) >= n:
            continue
        try:
            j = json.loads(f.read_text())
        except Exception:
            continue
        if j.get("format") == "v3" and str(j.get("date") or "") < str(job.get("date") or "9999"):
            out.append(j)
    return out


def check_v3(job: dict) -> None:
    """Format v3 (2026-12-17): hook-first, animation-only (code-drawn motion graphics), a friendly
    like/share/subscribe close on an animated end card, sound that differs every day."""
    sc = job["scenes"]
    if any(s.get("quiz") or s.get("shoutout") for s in sc):
        raise ValueError("v3: no quiz or shoutout scenes; the video ends on the payoff and the like/share/subscribe card")
    if not 7 <= len(sc) <= 11:
        raise ValueError(f"v3: {len(sc)} scenes; use 7-11 (a new framing every ~3-4 s)")
    beats = [s.get("beat") for s in sc]
    if beats[0] != "hook":
        raise ValueError('v3: scene 1 needs "beat": "hook"')
    if beats[-1] != "cta":
        raise ValueError('v3: the last scene is the like/share/subscribe end card ("beat": "cta")')
    if "payoff" not in beats[:-1] or beats.index("payoff") < len(sc) // 2:
        raise ValueError('v3: a "payoff" scene in the second half, before the end card')
    if "rehook" not in beats[1:-2]:
        raise ValueError('v3: put a "beat": "rehook" in the middle (a twist that leads into the next step)')
    # animation only; Gemini pictures are a last resort: at most one scene, with a stated reason
    pics = [i for i, s in enumerate(sc) if not s.get("anim")]
    if len(pics) > 1:
        raise ValueError(f"v3: {len(pics)} picture scenes; animation only (at most 1 Gemini picture, as a last resort)")
    for i in pics:
        if i == 0 or not sc[i].get("gemini_reason"):
            raise ValueError(f'v3: scene {i + 1} is a picture; only a later scene may be, and it needs "gemini_reason" '
                             "(why code can't draw it). Prashant dislikes the picture look: prefer animation.")
    for i in range(1, len(sc)):
        a, b = sc[i - 1], sc[i]
        if a.get("anim") and a.get("anim") == b.get("anim") and a.get("anim_params") == b.get("anim_params"):
            raise ValueError(f"v3: scenes {i} and {i + 1} are the same animation shot; give each scene its own shot")
    for i, s in enumerate(sc):
        n = _scene_words(s)
        cap = 26 if s.get("beat") == "cta" else 22
        if n > cap:
            raise ValueError(f"v3: scene {i + 1} has {n} words; max {cap}, split it")
    words = sum(_scene_words(s) for s in sc)
    if not 90 <= words <= 150:
        raise ValueError(f"v3: {words} spoken words; aim for 95-140 (40-55 s at a natural pace)")
    # the close: friendly like + share + subscribe, said out loud, different words every day
    cta = " ".join(tts.caption_text(l["text"]) for l in tts.scene_lines(sc[-1])).lower()
    for need, pat in (("like", r"\blike\b"), ("share/send", r"\b(share|send)\b"), ("subscribe", r"\bsubscribe\b")):
        if not re.search(pat, cta):
            raise ValueError(f'v3: the closing line must ask people to {need} (friendly, one sentence or two): {cta!r}')
    if re.search(r"\b(please|beg|i beg|plz|must|have to|or else|you need to)\b", cta):
        raise ValueError("v3: keep the ask friendly, never pushy (no please/beg/must/have to)")
    key = " ".join(re.findall(r"[a-z']+", cta)[:5])
    for prev in _recent_v3(job):
        p = " ".join(tts.caption_text(l["text"]) for l in tts.scene_lines(prev["scenes"][-1])).lower()
        if key == " ".join(re.findall(r"[a-z']+", p)[:5]):
            raise ValueError("v3: the closing line starts like one of the last 3 videos' closing lines; word it differently today")
    if not re.search(r"\bsubscribe\b", (job.get("youtube") or {}).get("description", "").lower()):
        raise ValueError("v3: the YouTube description must ask people to subscribe (and like/share)")
    if not re.search(r"\b(send|share)\b", (job.get("instagram") or {}).get("caption", "").lower()):
        raise ValueError("v3: the Instagram caption needs the share line (\"Send this to the friend who...\")")
    if not re.search(r"\b(follow|subscribe)\b", (job.get("facebook") or {}).get("description", "").lower()):
        raise ValueError("v3: the Facebook description should invite people to follow the page")
    # sound: the picks must not repeat the previous video's palette
    mine = [s.get("sfx") for s in sc]
    for prev in _recent_v3(job, 1):
        if mine == [s.get("sfx") for s in prev["scenes"]] and any(mine):
            raise ValueError("v3: the per-scene sfx picks are identical to the previous video's; change at least a few")
    for i, s in enumerate(sc):
        if s.get("motion") == "zoom" and not s.get("focus"):
            raise ValueError(f'v3: scene {i + 1} uses "zoom" with no "focus"')


def check_engagement(job: dict) -> None:
    """Hook + quiz rules (Prashant, 2026-11-13): grab people in the first second, re-hook in the
    middle, pay off late, end with a light quiz (not about tomorrow's topic since 2026-11-21), and thank yesterday's fastest."""
    if job.get("format") == "v3":
        check_v3(job)
        return
    if job.get("format") == "v2":
        check_v2(job)
        return
    eng = _engagement(job)
    if not eng:
        return
    sc = job["scenes"]
    content = [s for s in sc if not s.get("quiz") and not s.get("shoutout")]
    first = tts.caption_text(tts.scene_lines(sc[0])[0]["text"]).replace("*", "")
    if len(first.split()) > eng.get("hook_max_words", 14):
        raise ValueError(f"Hook line is {len(first.split())} words; the first ~2 seconds must land it "
                         f"(max {eng.get('hook_max_words', 14)}): {first[:70]!r}")
    beats = [s.get("beat") for s in content]
    if beats[:1] != ["hook"]:
        raise ValueError('Scene 1 needs "beat": "hook"')
    if "loop" not in beats[:2]:
        raise ValueError('Scene 1 or 2 must open a loop ("beat": "loop"): a promise the video only pays off near the end')
    if "rehook" not in beats[2:-1]:
        raise ValueError('Put a "beat": "rehook" in the middle (a twist/turn, e.g. "but here\'s the weird part")')
    if "payoff" not in beats or beats.index("payoff") < len(content) // 2:
        raise ValueError('The "payoff" scene must be in the second half: keep people waiting for it')
    for s in content:
        n = sum(len(tts.caption_text(l["text"]).split()) for l in tts.scene_lines(s))
        if n > eng.get("scene_max_words", 30):
            raise ValueError(f"A scene of {n} words sits on one picture too long; split it (max {eng.get('scene_max_words', 30)})")
    q = job.get("quiz")
    if not q:
        raise ValueError('Job needs a "quiz": a light quiz question (see prompts/script.md)')
    opts = q.get("options") or {}
    if not 2 <= len(opts) <= 3 or q.get("answer") not in opts:
        raise ValueError("quiz needs 2-3 options (A, B, C) and an answer that is one of them")
    if set(q.get("keywords") or {}) != set(opts):
        raise ValueError("quiz.keywords needs a word list for every option (to judge comments)")
    for k in ("theme", "question", "next_topic"):
        if not q.get(k):
            raise ValueError(f"quiz.{k} is missing")
    check_quiz_mix(job, eng)
    if not sc[-1].get("quiz"):
        raise ValueError('The last scene must be the quiz scene ("quiz": true)')
    shout = [i for i, s in enumerate(sc) if s.get("shoutout")]
    if len(shout) > 1 or (shout and shout[0] != len(sc) - 2):
        raise ValueError("At most one shoutout scene, right before the quiz scene")
    if shout and not sc[shout[0]].get("narration_none"):
        raise ValueError('The shoutout scene needs "narration_none" (said when nobody got it right)')
    sh = eng.get("share_ask") or {}
    if sh and str(job.get("date") or "") >= sh.get("since", "9999"):
        # 2026-11-23: sends per reach is Instagram's top reach signal and our shares are ~0 per 1k.
        # One explicit, specific "send this to the friend who..." line after the reveal + in captions.
        asks = [i for i, s in enumerate(content) if s.get("share")]
        if len(asks) != 1 or asks[0] < beats.index("payoff"):
            raise ValueError('Exactly one content scene at or after the payoff needs "share": true: a specific '
                             '"send this to the friend who..." line (see playbook "Calls to action")')
        line = " ".join(tts.caption_text(l["text"]) for l in tts.scene_lines(content[asks[0]])).lower()
        if not re.search(r"\b(send|share|show)\b", line):
            raise ValueError('The "share" scene must say "send this to..." / "share this with..." in words')
        if not re.search(r"\b(send|share)\b", (job.get("instagram") or {}).get("caption", "").lower()):
            raise ValueError("Put the share line in the Instagram caption too (line 3)")
    said = " ".join(tts.caption_text(l["text"]) for l in tts.scene_lines(sc[-1])).lower()
    if "comment" not in said:
        raise ValueError("The quiz scene must ask people to comment their guess")
    if "comment" not in (job.get("instagram") or {}).get("caption", "").lower():
        raise ValueError("Put the quiz question in the Instagram caption too (ask them to comment)")


_STOP = set("why how what when where which who does do did your you the this that with from they them there "
             "it's its about tomorrow today into have has make makes made just only really "
             "are and for not one can all our out get got was why".split())


def _recent_quiz_answers(job: dict, n: int = 2) -> list[str]:
    """Answer letters of the latest n earlier Curious videos (one per date, the newest job of that date)."""
    by_date: dict[str, str] = {}
    base = re.sub(r"-(en|hi)$", "", job.get("id", ""))
    for f in sorted((ROOT / "jobs" / "curious").glob("curious-20*.json")):
        if f.stem == base:
            continue
        try:
            j = json.loads(f.read_text())
        except Exception:
            continue
        d, a = str(j.get("date") or ""), (j.get("quiz") or {}).get("answer")
        if a and d and d < str(job.get("date") or "9999"):
            by_date[d] = str(a).upper()  # sorted by name, so a -v2 of the same day wins
    return [by_date[d] for d in sorted(by_date)[-n:]]


def check_quiz_mix(job: dict, eng: dict) -> None:
    """Prashant 2026-11-21: (1) the right answer was B every single day, so the letter must move
    around: never the same letter three videos running; (3) the quiz is a light pop-culture /
    current-affairs / general-knowledge question that anyone could have a go at, NOT a guess
    about tomorrow's topic (tomorrow's topic is still teased, just not quizzed)."""
    q = job["quiz"]
    ans = str(q["answer"]).upper()
    last = _recent_quiz_answers(job, int(eng.get("quiz_max_same_answer", 2)))
    if len(last) >= int(eng.get("quiz_max_same_answer", 2)) and all(a == ans for a in last):
        others = [k for k in q["options"] if k.upper() != ans]
        raise ValueError(f"The quiz answer was {ans} in each of the last {len(last)} videos; viewers will learn "
                         f"to just say {ans}. Reorder the options so the right one is {' or '.join(others)}.")
    kinds = eng.get("quiz_kinds") or ["pop culture", "current affairs", "general knowledge"]
    if q.get("kind") not in kinds:
        raise ValueError(f'quiz.kind must be one of {kinds}: the quiz is a light general question, '
                         f'not about tomorrow\'s topic (prompts/script.md 5c)')
    if len(q.get("sources") or []) < 2:
        raise ValueError("quiz.sources needs 2 sources that confirm the answer")
    words = lambda s: {re.sub(r"(es|s)$", "", w) if len(w) > 4 else w  # noqa: E731
                       for w in re.findall(r"[a-z]+", str(s).lower()) if len(w) >= 3 and w not in _STOP}
    asked = words(q["question"]) | set().union(*(words(v) for v in q["options"].values()))
    shared = asked & (words(q["next_topic"]) | words(q.get("next_title", "")))
    if shared:
        raise ValueError(f"The quiz is about tomorrow's topic again ({', '.join(sorted(shared))}); "
                         f"ask an unrelated pop-culture / current-affairs / general-knowledge question instead")


def _recent_openers(job: dict, n: int = 3) -> list[str]:
    """First 3 words of line 1 of the latest n other Curious jobs, so openings don't repeat."""
    out = []
    files = sorted((ROOT / "jobs" / "curious").glob("curious-20*.json"), reverse=True)
    base = re.sub(r"-(en|hi)$", "", job.get("id", ""))
    for f in files:
        if f.stem == base or len(out) >= n:
            continue
        try:
            j = _pick(json.loads(f.read_text()), "en", {"en", "hi"})
            line = tts.caption_text(tts.scene_lines(j["scenes"][0])[0]["text"]).replace("*", "")
        except Exception:
            continue
        out.append(" ".join(re.findall(r"[a-z']+", line.lower())[:3]))
    return out


def _has(text: str, phrase: str) -> bool:
    """True when every real word of the search phrase is in the text (any order, any case)."""
    have = set(re.findall(r"[\w']+", text.lower()))
    return all(w in have for w in re.findall(r"[\w']+", phrase.lower()) if len(w) > 2)


def check_search_text(job: dict) -> None:
    """Instagram now ranks on caption words and on-screen text, not hashtags (max 5).
    So: the main search phrase must be in the first caption line and the titles,
    every search phrase somewhere in the caption, and never more than 5 hashtags."""
    texts = {
        "instagram caption": (job.get("instagram") or {}).get("caption") or "",
        "facebook description": (job.get("facebook") or {}).get("description") or "",
        "youtube description": (job.get("youtube") or {}).get("description") or "",
    }
    for where, text in texts.items():
        tags = re.findall(r"#\w+", text.replace("#shorts", ""))
        if len(tags) > 5:
            raise ValueError(f"{where} has {len(tags)} hashtags; Instagram allows 5, playbook says 3–5")
    keys = job.get("keywords")
    if not keys:
        return  # older jobs had no keywords
    main, caption = keys[0], texts["instagram caption"]
    firsts = {
        "instagram caption line 1": caption.split("\n", 1)[0],
        "facebook description line 1": texts["facebook description"].split("\n", 1)[0],
        "youtube title": (job.get("youtube") or {}).get("title") or "",
    }
    for where, text in firsts.items():
        if not _has(text, main):
            raise ValueError(f'{where} must contain the main search phrase "{main}": {text!r}')
    for k in keys[1:]:
        if not _has(caption, k):
            raise ValueError(f'instagram caption should mention the search phrase "{k}" in a sentence')


def ensure_cast(ch: dict) -> None:
    """Drama page: make each character's reference picture once, kept in the repo."""
    cast_dir = ch["dir"] / "cast"
    cast_dir.mkdir(exist_ok=True)
    for name, c in ch["cast"].items():
        ref = cast_dir / f"{name.lower()}.png"
        if not ref.exists():
            print(f"[cast] drawing {name} for the first time", flush=True)
            visuals.make_reference(name, c["look"], ch["style"], ref, seed=c.get("seed", 11))


def _pick(obj, lang: str, langs: set):
    """Resolve {"en": ..., "hi": ...} anywhere in the job to the one language."""
    if isinstance(obj, dict):
        if obj and set(obj) <= langs:
            return _pick(obj.get(lang), lang, langs)
        return {k: _pick(v, lang, langs) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_pick(v, lang, langs) for v in obj]
    return obj


def render(job_path: Path) -> list[Path]:
    """Render a job. A job with "languages": ["en", "hi"] becomes one video per language
    (page <channel>-<lang>), all sharing the same pictures, so the second costs nothing extra."""
    job = json.loads(job_path.read_text())
    job.setdefault("channel", job_path.parent.name)
    langs = job.pop("languages", None)
    produced = []
    if not langs:
        cut = youtube_cut(job)
        produced.append(render_one(job))
        if cut:
            render_youtube_cut(cut, None)
    else:
        # Only languages whose page is still live get rendered (Hindi paused 2026-11-12).
        # Old jobs may still carry {"en": ..., "hi": ...} fields; those resolve fine.
        known = set(langs) | {"en", "hi"}
        live = [l for l in langs if not channels.paused(f"{job['channel']}-{l}")]
        if not live:
            raise ValueError(f"Every language page of this job is paused: {langs}")
        shared = ROOT / "out" / job["id"] / "shared"
        for lang in live:
            one = _pick(job, lang, known)
            one["id"], one["channel"], one["language"] = f"{job['id']}-{lang}", f"{job['channel']}-{lang}", lang
            cut = youtube_cut(one)  # built before render_one changes the scenes (shoutout names)
            produced.append(render_one(one, shared))
            if cut:
                render_youtube_cut(cut, shared)
    (ROOT / "out" / "produced.txt").write_text("\n".join(p.parent.name for p in produced) + "\n")
    return produced


def _yt_cut_on(job: dict) -> bool:
    """channel.json "youtube_cut" (owner 2026-11-27): YouTube gets its own shorter cut when it's on."""
    try:
        cfg = channels.load(job["channel"].split("/")[0]).get("youtube_cut") or {}
    except Exception:
        return False
    return bool(cfg.get("on") and str(job.get("date") or "") >= cfg.get("since", "9999"))


def _cut_cfg(job: dict) -> dict:
    """Settings for the short cut. It is made while YouTube posts it (youtube_cut.on) OR Instagram
    posts it (instagram_cut.on): rolling back the YouTube test (2026-12-06) must not end the
    Instagram cut test, which still runs. YouTube posts the cut only while youtube_cut.on."""
    try:
        cfg = channels.load(job["channel"].split("/")[0]).get("youtube_cut") or {}
    except Exception:
        cfg = {}
    if _yt_cut_on(job):
        return cfg
    if _ig_cut_cfg(job):
        return {"max_seconds": cfg.get("max_seconds", 45), "need_loop_line": cfg.get("need_loop_line", True)}
    return {}


def _ig_cut_cfg(job: dict) -> dict:
    """channel.json "instagram_cut" (Prashant 2026-11-28, test 2026-11-28-ig-no-quiz): Instagram reach
    went flat the day the quiz started (13 Nov: "Comment A or B, first 3 right get a shoutout"), which
    Meta treats as engagement bait. While on, Instagram gets the short cut (no quiz card, no shoutout)
    and a caption without the quiz or any ask to comment. Facebook keeps the full video."""
    try:
        cfg = channels.load(job["channel"].split("/")[0]).get("instagram_cut") or {}
    except Exception:
        return {}
    return cfg if cfg.get("on") and str(job.get("date") or "") >= cfg.get("since", "9999") else {}


def ig_caption(caption: str) -> str:
    """The Instagram caption without the quiz block and without any 'comment ...' ask."""
    keep = []
    for line in caption.split("\n"):
        low = line.lower()
        if "quiz" in low or "comment" in low:
            continue
        keep.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()


def youtube_cut(job: dict) -> dict | None:
    """The YouTube-only version of a job (owner 2026-11-27: judge and tune each platform on its own).

    Why: YouTube viewers watch ~22-25 s whatever the length, and YouTube ranks Shorts on how much of
    the video is watched and replayed. Our 40-45 s videos got 54-105% viewed there, the 60-88 s ones
    26-40%, and the 7 s quiz card at the end is dead air few YouTube viewers reach. So the cut keeps
    the same pictures, animations and (cached) voice, drops the shoutout and quiz card, drops scenes
    marked "yt": false, swaps in a scene's "yt_narration" where given, and ends on a line that runs
    straight back into the opening so the Short loops. Instagram and Facebook keep the full video."""
    if job.get("format") in ("v2", "v3"):
        return None  # v2/v3 are already short and has no quiz card: every platform gets the same video
    cfg = _cut_cfg(job)
    if not cfg:
        return None
    scenes = []
    for i, s in enumerate(job["scenes"]):
        if s.get("quiz") or s.get("shoutout") or s.get("yt") is False:
            continue
        s = json.loads(json.dumps(s))
        s["_img"] = i  # pictures are stored by their index in the full video
        if s.get("yt_narration"):
            s["narration"] = s["yt_narration"]
        if s.get("yt_delivery"):
            s["delivery"] = s["yt_delivery"]
        scenes.append(s)
    if len(scenes) < 3:
        raise ValueError("The YouTube cut needs at least 3 scenes; don't mark that many scenes \"yt\": false")
    if not scenes[-1].get("yt_narration") and cfg.get("need_loop_line", True):
        raise ValueError('The last scene of the YouTube cut needs a "yt_narration": a closing line that runs '
                         'straight back into the opening question so the Short loops (playbook "YouTube cut")')
    end = tts.caption_text(scenes[-1].get("narration", "")).replace("*", "").strip()
    if not re.search(r"[.!?]['\"’”)]*$", end):
        # Prashant 2026-11-28: ending mid-sentence ("...that's why, when you") sounds like the video
        # broke. The closing line is a complete sentence; the replay into line 1 does the looping.
        raise ValueError(f'The YouTube cut must end on a complete sentence, never mid-sentence: {end[-50:]!r}')
    if _ig_cut_cfg(job):
        said = " ".join(tts.caption_text(s.get("narration", "")) for s in scenes).lower()
        if not re.search(r"\b(send|share)\b", said):
            raise ValueError('Instagram posts the short cut now (test 2026-11-28-ig-no-quiz): keep the share '
                             'line in it ("Send this to the friend who...") in the share scene or the last yt_narration')
    cut = {**json.loads(json.dumps(job)), "scenes": scenes, "cut": "youtube"}
    cut.pop("quiz", None)
    return cut


def render_youtube_cut(cut: dict, img_dir: Path | None) -> None:
    """Render the YouTube cut next to the full video: out/<id>/youtube.mp4, recorded in meta.json and
    the state file so the publisher posts it to YouTube and the numbers review knows its length.
    If the cut fails to render, the full video still goes out everywhere (YouTube included)."""
    main_dir = ROOT / "out" / cut["id"]
    try:
        final = render_one(cut, img_dir or main_dir / "work")
    except Exception as e:  # never lose the day's video over the extra cut
        print(f"YouTube cut failed, YouTube gets the full video: {type(e).__name__}: {e}", flush=True)
        try:
            from . import notify
            notify.main("fail", f"YouTube cut failed: {cut['id']}", f"YouTube gets the full video instead. {type(e).__name__}: {e}"[:400])
        except Exception:
            pass
        return
    shutil.copyfile(final, main_dir / "youtube.mp4")
    dur = json.loads((final.parent / "meta.json").read_text())["duration"]
    meta = json.loads((main_dir / "meta.json").read_text())
    yt = _yt_cut_on(cut)
    if yt:  # YouTube posts the cut only while its own test is on (rolled back 2026-12-06)
        meta["youtube_video"], meta["youtube_duration"] = "youtube.mp4", dur
    ig = _ig_cut_cfg(cut)
    if ig:  # test 2026-11-28-ig-no-quiz: Instagram posts the same short cut, quiz-free caption
        meta["instagram_video"] = "youtube.mp4"
        meta["instagram"]["caption_full"] = meta["instagram"]["caption"]
        meta["instagram"]["caption"] = ig_caption(meta["instagram"]["caption"])
    (main_dir / "meta.json").write_text(json.dumps(meta, indent=2))
    sf = ROOT / "state" / f"{cut['id']}.json"
    st = json.loads(sf.read_text())
    if yt:
        st["youtube_cut"] = {"duration": dur, "scenes": len(cut["scenes"])}
    if ig:
        st["instagram_cut"] = {"duration": dur, "test": ig.get("test")}
    sf.write_text(json.dumps(st, indent=2))
    print(f"YouTube cut: {main_dir / 'youtube.mp4'} ({dur} s)")


def render_one(job: dict, img_dir: Path | None = None) -> Path:
    is_cut = job.get("cut") == "youtube"
    if is_cut:
        return _render_cut(job, img_dir)
    check_job(job)
    ch = channels.load(job["channel"])
    shout = quiz.apply(job)  # yesterday's fastest right answers (or the scene is dropped)
    return _render(job, ch, img_dir, shout)


def _render_cut(job: dict, img_dir: Path | None) -> Path:
    ch = channels.load(job["channel"])
    cap = float(_cut_cfg(job).get("max_seconds", 45))
    words = sum(len(tts.caption_text(s["narration"]).split()) for s in job["scenes"])
    if words > cap * 2.5:
        raise ValueError(f"YouTube cut has {words} spoken words; at our pace that's over {cap:.0f} s. Mark a "
                         f'tease or aside scene "yt": false or give it a shorter "yt_narration"')
    job = {**job, "id": f"{job['id']}/youtube"}
    return _render(job, ch, img_dir, None, cap=cap)


def _last_sentence_start(sa) -> float:
    """Seconds into a scene's audio where its last sentence starts (the punchline), else 0."""
    ws = sa.words
    for k in range(len(ws) - 2, -1, -1):
        if re.search(r"[.!?]$", ws[k].text.strip()):
            return ws[k + 1].start
    return 0.0


def _spoken_end(sa) -> float:
    """Seconds into a scene's audio where the last word ends (the whole clip if no timings)."""
    return max((w.end for w in sa.words), default=sa.duration)


def _render(job: dict, ch: dict, img_dir: Path | None, shout, cap: float | None = None) -> Path:
    is_cut = cap is not None
    if job.get("quiz") and job["scenes"][-1].get("quiz"):
        q, eng = job["quiz"], ch.get("engagement") or {}
        job["scenes"][-1].setdefault("anim", "anims/quiz.html")
        job["scenes"][-1]["anim_params"] = {"theme": q["theme"], "question": q["question"],
                                            "options": q["options"], "next": q.get("next_title", ""),
                                            "footer": eng.get("quiz_footer", "FIRST 3 RIGHT = SHOUTOUT TOMORROW"),
                                            **job["scenes"][-1].get("anim_params", {})}
    if ch.get("video_model") and not os.environ.get("VIDEO_MODEL"):
        os.environ["VIDEO_MODEL"] = ch["video_model"]  # a repo variable can still override it
    job.setdefault("style", ch["style"])
    cast = ch["cast"]
    if cast:
        ensure_cast(ch)

    out_dir = ROOT / "out" / job["id"]
    work = out_dir / "work"
    work.mkdir(parents=True, exist_ok=True)

    voices = {**ch["voices"], **{n: c["voice"] for n, c in cast.items() if c.get("voice")}}
    styles = {**ch.get("styles", {}), **{n: c["voice_style"] for n, c in cast.items() if c.get("voice_style")}}
    engine = ch.get("tts", "kokoro")
    if job.get("voice"):
        voices["narrator"] = job["voice"]
    elif engine == "gemini":
        trial = ch.get("voice_trial") or {}
        own = (channels.secret(ch, "VOICE_ID") or "").strip().removeprefix("voices/")
        pick = trial.get("voice") if trial.get("status") in ("running", "kept") else None
        pick = pick or (own if own.startswith("voice_") else None)  # ignore a secret that isn't a voice id
        if pick:
            voices["_fallback"] = voices["narrator"]  # stock voice if the clone ever fails
            voices["narrator"] = pick
    speed = float(job.get("speed", ch.get("speed", 1.0)))
    n_anim = len(job["scenes"]) if ch.get("animate_scenes") == "all" else int(ch.get("animate_scenes", 0))

    scene_audio, shots = [], []
    for i, scene in enumerate(job["scenes"]):
        print(f"[scene {i + 1}/{len(job['scenes'])}] voice", flush=True)
        scene_audio.append(tts.synthesize(scene, work / f"voice_{i}.wav", voices, speed, engine, styles))
    if engine == "gemini":  # a scene that came out whispered/murmured gets one fresh, full-voice take
        for i in tts.quiet_scenes(scene_audio, 4.0):
            print(f"[scene {i + 1}] voice came out much quieter than the rest: re-recording at full voice", flush=True)
            redo = {**job["scenes"][i], "delivery": "full clear voice at normal speaking volume, not whispering"}
            scene_audio[i] = tts.synthesize(redo, work / f"voice_{i}.wav", voices, speed, engine, styles)
    # 2026-12-09 (Prashant: "the voice should be natural, not elongated"): bring a slow read up to a
    # natural talking pace. Data: our pace fell from 2.6-3.1 words/s (6-11 Nov) to ~1.9 words/s, and
    # YouTube retention drops hardest between second 5 and 10 (median 102% -> 67%, 32 Shorts).
    # atempo keeps the pitch; capped so it never sounds sped up.
    target_wps = float(ch.get("pace_wps", 0) or 0)
    spoken = [i for i, sc in enumerate(job["scenes"]) if not sc.get("quiz")]
    if target_wps and spoken:
        n_words = sum(len(tts.caption_text(l["text"]).split()) for i in spoken for l in tts.scene_lines(job["scenes"][i]))
        secs = sum(scene_audio[i].duration for i in spoken)
        wps = n_words / max(secs, 0.1)
        factor = min(float(ch.get("pace_max_tempo", 1.15)), target_wps / wps) if wps < target_wps else 1.0
        top = float(ch.get("pace_max_wps", 0) or 0)  # and never rushed: the first v2 read came out at 3.3
        if top and wps > top:
            factor = max(0.88, top / wps)
        print(f"[pace] {wps:.2f} words/s (target {target_wps}-{top or '-'})"
              + (f": tempo x{factor:.3f}" if abs(factor - 1) > 0.001 else ""), flush=True)
        if abs(factor - 1) > 0.001:
            for i in spoken:
                scene_audio[i] = tts.tempo(scene_audio[i], factor)
    if job["scenes"] and job["scenes"][-1].get("quiz"):
        # Prashant 2026-11-21: the quiz card was gone before anyone could read it. Hold it on
        # screen (silence after the voice, music keeps going) for at least quiz_min_seconds,
        # as far as the 90 s Facebook limit allows.
        # Prashant 2026-11-28: the receipt video stopped 0.3 s after "Comment your guess": the
        # question took ~10 s to read, so the 7 s minimum added nothing. Now the card ALWAYS stays
        # up for quiz_tail_seconds after the last spoken word, however long the reading is.
        eng = ch.get("engagement") or {}
        want = float(eng.get("quiz_min_seconds", 9))
        q_a = scene_audio[-1]
        rest = sum(a.duration for a in scene_audio[:-1])
        tail = float(eng.get("quiz_tail_seconds", 3.0))
        target = max(min(want, _max_seconds(job, ch) - rest), _spoken_end(q_a) + tail)
        if target > q_a.duration:
            scene_audio[-1] = tts.pad_to(q_a, target)
        floor = float(eng.get("quiz_floor_seconds", 7))
        if scene_audio[-1].duration < floor:
            raise ValueError(f"The quiz would only stay on screen {scene_audio[-1].duration:.1f} s (needs "
                             f"{floor:.0f}+, ideally {want:.0f}); the rest runs {rest:.1f} s. Trim the "
                             f"content scenes by ~{(floor - scene_audio[-1].duration) * 2.6:.0f} words.")
        print(f"[quiz] on screen {scene_audio[-1].duration:.1f} s", flush=True)
    if scene_audio and not job["scenes"][-1].get("quiz"):
        # Every video ends with a beat of picture and music after the last word, never on the word
        # itself (Prashant 2026-11-28: "the video ended abruptly"). The YouTube cut ends here too.
        hold = float(ch.get("end_hold_seconds", 1.5))
        last = scene_audio[-1]
        if last.duration < _spoken_end(last) + hold:
            scene_audio[-1] = tts.pad_to(last, _spoken_end(last) + hold)
    total = sum(a.duration for a in scene_audio)
    # 2026-11-30: the 29 Nov video failed three renders at 66.5 / 66.2 / 65.7 s against the 65 s
    # cap (trimming words barely moves the Gemini voice), so nothing posted. A small overshoot is
    # now fixed here: the spoken scenes play up to max_auto_tighten (4%) faster, pitch unchanged.
    # The quiz card keeps its full hold. A bigger overshoot still fails below and needs a cut.
    limit = cap if is_cut else _max_seconds(job, ch)
    over = total - (limit - 0.1)
    if total > limit and scene_audio:
        body_idx = list(range(len(scene_audio)))
        if job["scenes"][-1].get("quiz"):
            body_idx = body_idx[:-1]
        body = sum(scene_audio[i].duration for i in body_idx)
        factor = body / (body - over) if body > over else 99.0
        if factor <= 1.0 + float(ch.get("max_auto_tighten", 0.04)):
            print(f"[length] {total:.1f} s > {limit:.0f} s cap: speeding the voice up {(factor - 1) * 100:.1f}% "
                  f"to fit", flush=True)
            for i in body_idx:
                scene_audio[i] = tts.tempo(scene_audio[i], factor)
            total = sum(a.duration for a in scene_audio)
    if is_cut and total > cap + 0.5:
        raise ValueError(f"YouTube cut runs {total:.1f} s; it is capped at {cap:.0f} s (YouTube viewers watch "
                         f"~23 s, so shorter = more of it seen). Cut about {(total - cap) * 2.4:.0f} words with "
                         f'"yt": false on a tease scene or a shorter "yt_narration"')
    if not is_cut and total > _max_seconds(job, ch) + 0.5:
        raise ValueError(f"Video runs {total:.1f} s; the playbook caps it at {_max_seconds(job, ch):.0f} s "
                         f"(test 2026-11-23-short-share: our only Instagram breakouts were 43-54 s). Cut about "
                         f"{(total - _max_seconds(job, ch)) * 2.4:.0f} words from tease/aside lines, never a how-it-works step.")
    if total > 89.5:  # Facebook Reels (video_reels API) take 3-90 s; longer would post nowhere on Facebook
        raise ValueError(f"Voice runs {total:.1f} s; Facebook Reels allow max 90 s. Trim the script "
                         f"(drop a tease or the quiz recap, never the how-it-works steps).")
    for i, scene in enumerate(job["scenes"]):
        sa = scene_audio[i]

        if scene.get("anim"):  # 2D animation drawn in code (free)
            print(f"[scene {i + 1}] 2D animation", flush=True)
            params = {**scene.get("anim_params", {}), "language": job.get("language")}
            shots.append(anim.render(ROOT / scene["anim"], sa.duration, work / f"s{i}_anim.mp4", params))
            continue

        print(f"[scene {i + 1}] picture", flush=True)
        (img_dir or work).mkdir(parents=True, exist_ok=True)
        img = (img_dir or work) / f"img_{scene.get('_img', i)}.jpg"
        if not img.exists():
            visuals.make_image(job, scene, i, img, cast, ch["dir"] / "cast")

        clip = None
        if i < n_anim:
            print(f"[scene {i + 1}] animation", flush=True)
            action = scene.get("action") or visuals.build_prompt(job, scene, cast)
            clip = visuals.video_clip(img, action, sa.duration, work / f"clip_{i}.mp4")
        shots += video.scene_shots(img, sa.duration, scene.get("motion", "push"),
                                   int(job.get("seed", 1)) + i, work, f"s{i}", clip, focus=scene.get("focus"))

    ass = video.captions_ass(scene_audio, job["hook_text"], work / "captions.ass", job["scenes"],
                             poster=ch.get("look") == "poster",
                             handle=(ch.get("handles") or {}).get("instagram"))

    # Sound effects: a soft cut sound between scenes, plus the effect Claude picked per scene.
    # 2026-12-17 (Prashant: sound must differ day to day): the cut sound rotates, a scene with no
    # "sfx" gets a soft accent, and build_track seeds its kit/pitch from the job id and date.
    vary = job.get("format") == "v3"
    day = music_mod._day(job.get("date", ""), job["id"])
    cues, punches, t = [], [], 0.0
    for i, (scene, sa) in enumerate(zip(job["scenes"], scene_audio)):
        pick = scene.get("sfx") or ("boom" if i == 0 else None)
        at = float(scene.get("sfx_at", 0))
        if vary:
            # Families rotate their design daily (factory/sfx.py): the opening hit, the build-up before
            # the twist, and the REVEAL, which lands on the punchline sentence (Prashant 2026-12-17:
            # the reveal sound was the same every day).
            beat = scene.get("beat")
            if i == 0:
                pick = "hit"
            elif beat == "payoff":
                pick = "reveal"
                at = max(0.0, _last_sentence_start(sa) - 0.1)
            elif beat == "rehook" and (not pick or pick in ("riser", "boom")):
                pick = "rise"
            elif not pick and i % 2 == 1:
                pick = sfx.ACCENTS[(day + i * 3) % len(sfx.ACCENTS)]
        if i > 0 and pick not in ("riser", "rise"):
            cues.append((max(0.0, t - 0.12), sfx.CUT_SOUNDS[(day + i) % len(sfx.CUT_SOUNDS)] if vary else "whoosh"))
        if pick:
            cues.append((t + at, pick))
        if i == 0 or scene.get("punch") or pick in ("boom", "thud", "crash", "hit", "reveal"):
            punches.append(t + at)
        t += sa.duration
    fx = (sfx.build_track(cues, t, work / "sfx.wav", seed=job["id"], date=str(job.get("date", "")))
          if job.get("sfx", True) else None)
    if fx and vary:
        d_ = str(job.get("date", ""))
        print("[sfx] kit " + sfx.kit_for(d_, job["id"]) + ", " + ", ".join(
            f"{f}={sfx.FAMILIES[f][sfx.variant(f, d_, job['id'])].__name__}" for f in sfx.FAMILIES), flush=True)

    # Music bed: a library track from assets/music/<mood>-*.mp3 if there is one, otherwise composed
    # in code for this video (factory/music.py: style, key, mode and tempo rotate daily).
    use_music = job.get("music", ch.get("music", False))
    music, music_gain, music_plan = None, 0.12, None
    if use_music:
        lib = ROOT / "assets" / "music"
        mood = job.get("music_mood") or ch.get("music_mood", "")
        tracks = sorted(lib.glob(f"{mood}-*.mp3")) or sorted(lib.glob("*.mp3"))
        if tracks:
            music = random.Random(job["id"]).choice(tracks)
        else:
            music, music_plan = music_mod.generate(str(job.get("date", "")), job["id"], t, work / "music.wav")
            music_gain = 1.0
            print(f"[music] {music_plan['style']} in key {music_plan['key']} {music_plan['mode']} "
                  f"at {music_plan['bpm']} bpm, sfx kit {sfx.kit_for(str(job.get('date', '')), job['id'])}", flush=True)

    final = out_dir / "final.mp4"
    print("[assemble]", flush=True)
    video.assemble(shots, scene_audio, ass, music, final, fx, punches, music_gain)
    video.thumbnail(final, out_dir / "thumb.jpg")

    yt = job["youtube"]  # the search phrases double as YouTube tags
    yt["tags"] = list(dict.fromkeys(list(job.get("keywords") or []) + list(yt.get("tags") or [])))[:15]
    meta = {k: job[k] for k in ("id", "channel", "youtube", "instagram", "facebook", "hook_text")}
    meta["language"] = job.get("language")
    meta["duration"] = round(sum(s.duration for s in scene_audio), 2)
    meta["bucket"] = job.get("bucket")
    meta["audio"] = {"sfx_kit": sfx.kit_for(str(job.get("date", "")), job["id"]),
                     "designs": {f: sfx.FAMILIES[f][sfx.variant(f, str(job.get("date", "")), job["id"])].__name__
                                 for f in sfx.FAMILIES}}
    if music_plan:
        meta["audio"]["music"] = {k: music_plan[k] for k in ("style", "key", "mode", "bpm")}
    ta = ch.get("instagram_trend_audio") or {}
    if ta.get("on") and str(job.get("date") or "") >= ta.get("since", "9999"):
        meta["instagram"]["trend_audio"] = {"audio_volume": int(ta.get("audio_volume", 0))}
    (out_dir / "meta.json").write_text(json.dumps(meta, indent=2))
    if is_cut:  # the full video's state file and meta.json describe this cut (render_youtube_cut)
        print(f"done: {final} ({meta['duration']} s)")
        return final

    # State file: tells the publisher when and where this video goes.
    state_dir = ROOT / "state"
    state_dir.mkdir(exist_ok=True)
    state_file = state_dir / f"{job['id']}.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    state.update({"id": job["id"], "channel": job["channel"], "date": job.get("date"),
                  "slot": (ch["slot"] if ch.get("slot_since") and str(job.get("date") or "") >= ch["slot_since"]
                           else job.get("slot", ch.get("slot", "19:00"))), "publish": bool(job.get("publish", False)),
                  "bucket": job.get("bucket"), "episode": job.get("episode"), "hook_text": job["hook_text"], "hook_style": job.get("hook_style"),
                  "release": f"job-{job['id']}", "duration": meta["duration"],
                  "quiz": job.get("quiz"), "shoutouts": shout or None,
                  # approved Morning Slate changes this video carries (data/tests.json ids)
                  "tests": job.get("tests") or [],
                  "trend_audio": bool(meta["instagram"].get("trend_audio")),
                  # for the numbers review: which look and voice this video used
                  "picture_style": job.get("picture_style") or (
                      ("illustration-bold" if "saturated" in job["style"].lower() else "illustration")
                      if "illustration" in job["style"].lower() else "photo"),
                  "voice": ("clone" if voices["narrator"].startswith("voice_")
                            and voices["narrator"] not in tts._BAD_VOICES else engine)})
    state_file.write_text(json.dumps(state, indent=2))
    print(f"done: {final} ({meta['duration']} s)")
    return final


if __name__ == "__main__":
    render(Path(sys.argv[1]))
