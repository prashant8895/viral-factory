# 9:00 AM and 12:00 noon IST: write the script and send it to the factory

> 2026-12-14: FORMAT v2 ROLLED BACK (test `2026-12-09-format-v2`, harm stop: YouTube 24 h views 42% of
> before). Follow `prompts/script-v1.md` again (quiz card, share line, illustration pictures, no
> "format": "v2"); reference job `jobs/curious/curious-2026-12-14-side-mirror.json`. Leave
> `2026-12-09-format-v2` out of job `tests`. The v2 text below is kept for the record only.

> 2026-12-09 (Prashant): "Not satisfied with the quality. Not hook enough, not engaging; it starts
> with what/why that comes later; start directly with an engaging question; the voice shouldn't
> elongate words. Rethink the entire process; every change backed by data." This file was rewritten
> for FORMAT v2. The old process (quiz card, shoutouts, share scene, Instagram short cut, small
> per-platform tests) is kept in `prompts/script-v1.md` for reference only; do not follow it.
> The data behind every rule below is in `channels/curious/playbook.md` section 0.

English only (the Hindi page is paused everywhere: never write Hindi, never post there). Work
unattended, never ask questions, never print a key. Only the Curious page is active; Drama is paused.
The run before 10:00 IST is "the 9:00 run", the run after 11:00 IST is "the 12:00 run".

## 0. Setup and the running format test
- Pull the repo. Read `channels/curious/playbook.md` section 0 (format v2) first, then
  `channels/curious-en/channel.json`, and the reference job `jobs/curious/curious-2026-12-09-can-tab.json`
  (copy its FORMAT exactly).
- `data/tests.json`: `2026-12-09-format-v2` is the only test that matters. `factory/experiments.py`
  judges it per platform after the metrics pulls. If it has `needs_undo: true` or status "reverted" and
  no `told: true`, push-notify Prashant once with its `result` line, set `told: true`, commit, and
  follow its `rollback` from then on. Don't start other tests: one big change, measured cleanly.
  Put `"tests": ["2026-12-09-format-v2"]` in every job while it runs.

## 1. Today's doc on the Morning Slate
Morning Slate database: ArtifactData, url https://claude.ai/artifact/ENWN3tiRkTz9y3qU2iFjqT,
collection `pitches`, doc `curious-<YYYY-MM-DD>` (IST).
- `status` "scripting", "made" or "posted", or `approved.skip` true: stop, nothing to do.
- `approved` null: at the 9:00 run stop. At the 12:00 run write
  `approved: {n: recommended, auto: true, at}` and push-notify Prashant once: "No pick by noon, so
  tomorrow's video will be <topic>. Reply to change it before 23:30 IST."
- Doc missing at the 12:00 run: write 3 pitches yourself (quick version of `prompts/scout.md`
  step 3, v2 hook rules, no paid calls), `approved: {n: 1, auto: true, at, note: "ideas run missing,
  made at noon"}`, and carry on. Never let a day go without a video.
- Set `status: "scripting"` (pin `if_version`).

## 2. Which topic
- TODAY's topic: `data/topic_override.json` → today's date if present; otherwise the previous
  Curious job's `next.topic` (v2 jobs) or `quiz.next_topic` (older jobs). Viewers were told about it.
  Only if its facts can't be verified, make the approved pitch instead.
- TOMORROW's topic = today's doc's approved pitch. Write it into the job as
  `"next": {"topic", "title", "pitch": "curious-<date>#<n>"}`. It is named in the YouTube
  description and Instagram/Facebook captions as "Next video: ...". It is NOT spoken and there is
  no card for it.

## 3. Facts first
Write the how-it-works chain in 3–5 cause→effect steps, then verify every fact against 2
independent sources (web search + read the pages). Drop anything you can't verify; never round a
claim up to make it punchier. A 12-year-old must be able to explain the WHY back after one watch.

## 4. Write the script (the v2 rules; render-checked where marked ✓)
**Opening (the first 3 seconds decide everything):**
- ✓ The FIRST sentence IS the question, from its first word (Why / How / What / Is / Do / Can ...),
  ending in "?", 12 words or fewer. No set-up before it, no "...Why?" tacked on at the end.
- It's about the viewer's own thing ("your can", "your fairy lights") and it sounds wrong or
  impossible: a contradiction the video then proves ("Why does the lid of your can go IN, not out?").
- ✓ It doesn't start with the same 3 words as any of the last 3 videos.
- Scene 1's picture shows exactly what the question is about, huge, from the very first frame.
- `hook_text` (on screen from frame 1): the same question in 3–6 words, one `*key word*`.

**Body: answer fast, keep moving.**
- Scene 2 starts answering by ~second 4 ("Because that tab isn't pulling anything. It's a lever.").
  No tease-only scenes, no "stick with me", no "you won't believe".
- A chain, not a list: each line follows from the last (because... so... which means...).
- One everyday comparison, said in a few words ("like a see-saw").
- ✓ Max 22 words per scene (a new framing every ~2–3 s); 7–9 scenes.
- One twist in the middle (`beat: "rehook"`): a wrong-sounding fact that leads into the next step,
  never filler.
- ✓ `beat: "payoff"` in the second half: one clean sentence that answers the opening question.
  END THERE. The payoff is the last or second-to-last line; nothing after it but at most one short
  closing line (8 words max). No quiz, no shoutout, no spoken "send this to...", no "follow for more".
- ✓ 85–125 spoken words in total (35–50 s at a natural pace).

**How it sounds (Prashant: natural, never elongated):**
- Write for the ear: contractions, short sentences, numbers as words, nothing you'd stumble over.
- Talk like a friend who just found this out: a little brisk, not a teacher, not a narrator.
- `*stars*` only mark the 1 key word per scene for the captions (they are NOT sent to the voice as
  stress any more). Use `<short pause>` at most once, right before the payoff, or not at all.
- `delivery` per scene from: curious, explain, build, light, reveal, warm, serious. The render
  brings a slow read up to ~2.7 words/s automatically (pitch unchanged).
- Read the whole script aloud in your head; fix anything you'd trip on and any accidental double
  meaning (hole, show, come, hard, do it, get in, next to you...).

**Pictures and motion:**
- Pictures are stylised 3D renders (channel style; never "photo", "photorealistic", "8k"): one
  subject, huge, the part that matters glowing warm orange, plain dark background, cutaway or x-ray
  view when the inside matters, no text, logos or brands. Hands where they fit.
- Most picture scenes use `"motion": "zoom"` with `"focus": {"x", "y"}` (0–1 of the picture) on the
  exact part the line is about: the camera cuts wide → closer → close on it every ~2 s. ✓ A zoom
  scene has no arrows/rings (they'd miss); the zoom IS the pointer. Other motions: push, pull,
  drift_left, drift_right.
- Use a 2D animation (`anims/`, copy the `window.draw(t, dur, params)` pattern; keep the top fifth and
  70–85% height empty; check 4 frames with Playwright) only where a moving diagram explains a step
  better than a picture (a lever turning, a flap swinging, a number changing). 1–3 per video. Never
  two in a row. Scene 1 is always a picture.

**Search and captions:** `keywords`: 2–3 phrases people type (main first). The main phrase goes in
the YouTube title (the question, under 60 characters, ends `#shorts`), the first line of the
Instagram caption and of the Facebook description. Caption: line 1 the question; line 2 the answer
in one or two sentences using the other phrases; line 3 one specific share line ("Send this to the
friend who..."); then sources, "AI visuals", 5 hashtags (#ohthatswhy + 2 topic + 2 of #didyouknow
#howitworks #sciencefacts #everydayscience #engineering). Never #viral #fyp #foryou. YouTube
description ends with "Next video: ...", sources, "AI visuals", 3 hashtags. Facebook the same
without hashtags.

Job fields: `id` (= file name), `channel: "curious"`, `"format": "v2"`, `languages: ["en"]`,
`publish: false`, `date`, `slot` (from the doc), `bucket`, `hook_style: "question-first"`,
`picture_style: "3d-render"`, `seed`, `tests`, `hook_text`, `keywords`, `sources`, `scenes`,
`youtube`, `instagram`, `facebook`, `next`. Write it to `jobs/curious/curious-<date>-<slug>.json`.
Check it locally before pushing:
`python3 -c "import json,sys;sys.path.insert(0,'.');from factory import render;j=json.load(open('<job>'));j['channel']='curious-en';render.check_job(j)"`

## 5. Pictures (paid, about Rs 3 each)
- Push the draft, then dispatch the "Picture candidates" workflow: `job=<path>`,
  `scenes=<picture scene numbers>`, `models=gemini:gemini-nano-banana-2.1`, `max_paid=<that count>`
  (never above 7).
- Download release `pics-<id>`, draw a 0.1 grid on each, LOOK at every one. Reject only for a real
  fault (wrong object, broken hands, text/logos, doesn't show the step, flat/cartoon instead of 3D,
  photo-real instead of stylised). Fix that `visual` and redo that scene once (`max_paid=1`); if
  still wrong, make it a 2D animation (unless it's scene 1: then keep the better of the two).
- Copy the chosen ones to `jobs/curious/pics/<id>/s<n>.jpg` with `factory.visuals._fit`, set each
  `"image"`, and set every zoom scene's `focus` on the real position of the part in THAT picture.
- Set `publish: true`, commit, push. GitHub Actions renders (~10 min).

## 6. Render check
Watch the "Render video" run. On failure read the log, fix the job, push again (max 2 fixes). If the
audio check fails on a cached voice, change that scene's words slightly so it's spoken fresh. When
it succeeds, download the release, make a contact sheet (one frame every 4 s) and look at it: the
question is on screen and spoken from second 0, zooms land on the right part, captions are clear of
the picture's key part. Then set the doc's `status: "made"`. The "Publish timer" posts at the slot.
After 2 failed fixes set `status: "failed"` and push-notify Prashant with the reason.
