# 9:00 AM and 12:00 noon IST: write the script and send it to the factory (FORMAT v3)

> 2026-12-17 (Prashant): "Someone watching the video should LOVE the kind of videos getting generated."
> Rework: (1) hook-first, (2) every scene is a hand-built motion-graphics animation, never a lazy
> diagram and never a Gemini picture (last resort only), (3) the sound effects are different every day (no music),
> (4) every video closes with a friendly like / share / subscribe on an animated end card.
> `prompts/script-v1.md` and the v2 text that used to be here are history; do not follow them.
> Reference job (copy its FORMAT and its quality): `jobs/curious/curious-2026-12-17-side-mirror.json`
> with its animation page `anims/side-mirror-v2.html`, built on `anims/kit.js`; end card `anims/cta.html`.

English only (the Hindi page is paused everywhere: never write Hindi, never post there). Work
unattended, never ask questions, never print a key. Only the Curious page is active; Drama is
paused. The run before 10:00 IST is "the 9:00 run", the run after 11:00 IST is "the 12:00 run".

## 0. Setup and checks
- Pull the repo (`git checkout main && git pull`). Read `channels/curious/playbook.md` section 0,
  `channels/curious-en/channel.json`, `metrics/insights.json` (follow its `rules`) and the reference job.
- `voice_trial` in `metrics/insights.json` / `channel.json`: it is "kept" (Prashant's clone is the
  voice); never revert it. `data/tests.json`: for a test with `status` "kept"/"reverted" and no
  `told: true`, push-notify Prashant once with its `result`, set `told: true`. Don't start new tests;
  put no format-v2 test id in `tests`.

## 1. Today's doc on the Morning Slate
Morning Slate database: ArtifactData, url https://claude.ai/artifact/ENWN3tiRkTz9y3qU2iFjqT,
collection `pitches`, doc `curious-<YYYY-MM-DD>` (IST).
- `status` "scripting", "made" or "posted", or `approved.skip` true: stop, nothing to do.
- `approved` null: at the 9:00 run stop. At the 12:00 run write `approved: {n: recommended, auto: true, at}`
  and push-notify Prashant once: "No pick by noon, so tomorrow's video will be <topic>. Reply to change it
  before 23:30 IST."
- Doc missing at the 12:00 run: write 3 pitches yourself (quick version of `prompts/scout.md` step 3, no paid
  calls), `approved: {n: 1, auto: true, at, note: "ideas run missing, made at noon"}`, and carry on. Never
  let a day go without a video.
- Set `status: "scripting"` (pin `if_version`).
- If today's job file already exists as a draft (`publish: false`) from an earlier session with
  Prashant, use it as the day's video: do steps 0-2 and 6-7, check it passes `render.check_job` and
  `tools/anim_qc.py`, then set `publish: true` and push.

## 2. Which topic
- TODAY's topic: `data/topic_override.json` → today's date if present; otherwise the previous Curious
  job's `next.topic`. Viewers were told about it. Only if its facts can't be verified, make the approved
  pitch instead. TOMORROW's topic = today's doc's approved pitch, written into the job as
  `"next": {"topic", "title", "pitch": "curious-<date>#<n>"}`; it is named in captions as "Next video: ...",
  shown on the end card, and NOT spoken.

## 3. Facts first
Write the how-it-works chain in 3-5 cause→effect steps, then verify every fact against 2 independent sources
(web search + read the pages). Drop anything you can't verify; never round a claim up to make it punchier.
A 12-year-old must be able to explain the WHY back after one watch.

## 4. The script: HOOK FIRST (the first 3 seconds decide everything)
The first line of scene 1 (`beat: "hook"`) is checked by the render (`check_v3_opener`):
- **14 words or fewer**, spoken in ~3 s, starts ON the claim: no greeting, no "so", no "today", no "did you
  know", no "have you ever wondered", no "quick question".
- **About the viewer's own thing**: it has "you" or "your" in it ("your side mirror", "your fridge").
- **It opens a gap only the video closes**: a question, or a claim with tension (lying, wrong, hidden, on
  purpose, you can't, never, always). Pick ONE pattern and vary it day to day:
  1. *Accusation / impossible claim:* "Your side mirror is lying to you. On purpose."
  2. *Contradiction question:* "Why does the lid of your can go IN, not out?"
  3. *Hidden detail they've seen 1,000 times:* "Look at your charger cable. See that lump? It's not an accident."
  4. *Stakes:* "That tiny hole in your plane window is the only thing between you and a very bad day."
  5. *Dare:* "Bet you can't say why your phone charger gets hot."
- It doesn't start with the same 3 words as any of the last 3 videos.
- `hook_text` (on screen from frame 1): the same idea in 2-6 words with one `*key word*` ("YOUR MIRROR IS *LYING*").
- Scene 1's animation shows the real object the line is about, BIG, from the very first frame, already moving.
- Read the hook aloud in your head. If a friend wouldn't stop scrolling for it, rewrite it.

## 4b. The rest of the script
- Scene 2 starts answering by ~second 5. No tease-only scenes, no "stick with me", no "you won't believe".
- A chain, not a list: each line follows from the last (because... so... which means...).
- ONE everyday comparison, said in a few words ("like the back of a spoon").
- 7-11 scenes, max 22 words each (a new framing every ~3-4 s), 95-140 spoken words in all (the render
  checks: 90-150 incl. the closing line). One twist in the middle (`beat: "rehook"`): "But there's a catch...".
  `beat: "payoff"` in the second half: one clean sentence that answers the hook, before the end card.
- **How it sounds:** a friend who just found this out. Contractions, short sentences, numbers as words, nothing
  you'd stumble on. 1-2 `*stressed*` words per scene (the captions highlight them). No `<short pause>` tags
  (Prashant: pauses sounded wrong; write short sentences and let the full stops do the pausing). One `delivery` per scene from: warm, curious, lean-in, build,
  reveal, light, serious. Read the whole script aloud in your head; fix every trip and double meaning.
- **The close (last scene, `beat: "cta"`, `"share": true`, anim `anims/cta.html`):** one or two friendly
  sentences, 26 words max, that ask for a LIKE, a SHARE (to a named person-type tied to THIS topic) and a
  SUBSCRIBE, in that order (the end card's three beats land in that order). Worded differently every day, never
  pushy (no please / must / have to / beg): "Did that click? Like it, send it to the friend who changes lanes too
  close, and subscribe for a new *why* every day." The render refuses a close that starts like the last 3.
- `sfx` per scene (accents only; the factory handles the big moments): the opening hit, the build before the
  twist and the REVEAL are sound FAMILIES with several different designs that rotate daily, so never pick the
  reveal sound yourself (the payoff always gets today's reveal, timed to its punchline sentence). Pick soft
  accents for the middle scenes, different from the video before: pop tick click bubble swish chime ding
  shimmer thump zap boing. NO MUSIC (Prashant 2026-12-17: it was bad; music is off).

## 5. The animations: make it the kind of video people love
Prashant: "no lazy animations, no boring cartoon pictures". Every scene, scene 1 and the end card included, is
a code-drawn motion-graphics shot. Gemini pictures are a LAST RESORT: at most one, never scene 1, only when
code truly can't draw the thing (a real texture), with `"gemini_reason"` in that scene. Never run the "Picture
candidates" workflow otherwise.

**Storyboard first** (write it in your notes before any code), one row per scene: what the line says → the ONE
thing the shot shows → the camera move → what moves/changes (the part that IS the explanation) → the one
number or bar → the label that pops. A shot where nothing but a label changes is a lazy shot: redo it.

**Build one page per topic**: `anims/<topic>-v2.html`, `<script src="kit.js"></script>`, a `SHOTS` table with
one function per scene, selected by `anim_params.shot`. Copy `anims/side-mirror-v2.html`'s structure.
Use the kit (`K.frame`, `K.glow`, `K.shadow`, `K.label`, `K.counter`, `K.drawArrow`, `K.pulseRing`, `K.carTop`,
easing, seeded dust). Add new generally useful helpers to `kit.js`, not to one page.

**The quality bar (every shot):**
1. Depth: shaded objects with a light side and a dark side, soft shadow, a lit background with drifting dust.
   Never flat shapes on a plain fill.
2. A camera that always moves: eased keyframes (push in on the part the line is about; pull out for the reveal).
3. The explanation is shown MOVING: a lever tilting, light rays bending, a cone opening, a car sliding into
   a blind spot, a part shrinking into place. Show the mechanism, not a poster of it.
4. One moving number or bar where it explains a step (a counter ticking, a bar draining).
5. The key part glows warm orange; everything else is calmer. Cool blue for "what you think", orange for "what is real".
6. Something new every ~2 s (a label pop, a ring pulse, an arrow drawing on, a second object entering).
7. Labels big and short (2-4 words, Anton). Keep the top fifth (0-384 px) and the caption band (1344-1632 px,
   70-85% height) free of key art and labels; the headline and the spoken-word captions sit there. Don't
   repeat the scene's `headline` inside the animation.
8. The same shot never twice in a row; every scene has its own `anim_params.shot`.

**Check, look, review (all three, before pushing):**
- `python3 tools/anim_qc.py jobs/curious/<job>.json /tmp/qc`: flags STATIC / FLAT / OPENING / CAPTIONS / TOPZONE
  / SAMECAM shots. Fix every flag.
- LOOK at `sheet_all.jpg` yourself (Read it): overlaps, text off-screen, things leaving the frame, empty
  areas, a small subject. Fix and rerun.
- Fresh eyes: start an Agent (general-purpose) that has not seen your work. Give it ONLY the path to `sheet_all.jpg`
  and the script lines, and ask for a score 1-10 on: first-frame hook, motion and polish, does each shot show the
  step it's narrating, would you watch to the end. Anything under 8 average or any item under 7: fix those
  shots and review once more (max 2 rounds), then ship the best version.

## 6. Sound (automatic; know what it does)
Voice plus sound effects only. NO music (Prashant 2026-12-17). `factory/sfx.py` builds the effects fresh for
every video: a daily kit (pitch / brightness / decay), a rotating between-scene sound, soft accents, and three
FAMILIES with several real designs each: `hit` (scene 1, 5 designs), `rise` (the build before the twist, 4) and
`reveal` (the payoff, 7: bell arpeggio, swell + hit, glass shimmer, chord stab, magic wand run, drop + ding,
marimba run). The day picks the design (never the same two days running) and the notes are drawn from the
video's seed. The render prints `[sfx] kit ..., reveal=...` and writes `meta.json -> audio`.

## 7. Search, captions, job
`keywords`: 2-3 phrases people type (main first). The main phrase goes in the YouTube title (under 60
characters, ends `#shorts`), the first line of the Instagram caption and of the Facebook description.
Instagram caption: line 1 the hook question/claim, line 2 the answer in one or two sentences using the other
phrases, line 3 the share line ("Send this to the friend who...") plus "Like and follow for a new 'why' every
day", then sources, "Animation made in code", 5 hashtags (#ohthatswhy + 2 topic + 2 of #didyouknow
#howitworks #sciencefacts #everydayscience #engineering). Never #viral #fyp #foryou. YouTube description: the
answer, "Like, share and subscribe for a new 'why' every day.", "Next video: ...", sources, "Animation made in
code", 3 hashtags. Facebook the same without hashtags, and it invites a follow.

Job fields: `id` (= file name), `channel: "curious"`, `"format": "v3"`, `languages: ["en"]`, `publish: false`,
`date`, `slot` (from the doc), `bucket`, `hook_style`, `picture_style: "motion-graphics"`, `seed`, `tests`,
`hook_text`, `keywords`, `sources`, `scenes` (each with `beat`, `delivery`, `narration`, `anim`, `anim_params`,
`headline` where useful, `sfx`), `youtube`, `instagram`, `facebook`, `next`. No `quiz`, no `image`. Write it to
`jobs/curious/curious-<date>-<slug>.json` and check it:
`python3 -c "import json,sys;sys.path.insert(0,'.');from factory import render;j=json.load(open('<job>'));j['channel']='curious-en';render.check_job(j)"`

## 8. Publish and render check
Set `publish: true`, commit, push; GitHub Actions renders (~10 min). Watch the "Render video" run. On failure
read the log, fix the job, push again (max 2 fixes). If the audio check fails on a cached voice, change that
scene's words slightly so it is spoken fresh. A Gemini 402 "credits depleted" is NOT fixable by you: set the slate
`status: "failed"` and push-notify Prashant "Gemini credits are out; top up at aistudio.google.com/billing". When
it succeeds, download the release, make a contact sheet (one frame every 4 s) and look at it: the hook is on screen
and spoken from second 0, nothing overlaps the captions, the end card reads. Then set the doc's `status: "made"`.
The "Publish timer" posts at the slot. After 2 failed fixes set `status: "failed"` and push-notify Prashant with
the reason.
