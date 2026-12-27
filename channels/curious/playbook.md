# Curious page playbook

This file is the rulebook Claude follows every morning for the Curious page.
Claude may edit the "Learnings" section at the bottom as the numbers come in.
Everything else changes only when Prashant agrees.

## 0. ~~FORMAT v2 (2026-12-09)~~ ROLLED BACK 2026-12-14 (test 2026-12-09-format-v2: YouTube 24 h views 42% of before, harm stop). Kept below for the record only; follow sections 1-7 (pre-v2 rules) again.

Prashant, 2026-12-09: "Not hook enough, not engaging. It starts with set-up and the question comes
later. Start directly with an engaging question. The voice elongates words; it should be natural.
The metric feedback isn't working; nothing has blown up. Rethink the whole process; every change
backed by data." What the data says, and what changed:

**Where we lose people (our own numbers, 33 English videos, 6 Nov to 8 Dec):**
- YouTube audience retention (32 Shorts, `data/benchmark.json` → `ours`): viewers who start stay
  through second 5 (median 102%), then a third leave between second 5 and 10 (67%), and by 20 s only
  42% are left. YouTube's own relative-retention score puts us at a median 0.355, i.e. below about
  two thirds of Shorts of the same length.
- In 25 of 33 videos the question mark came after 9 or more words of set-up (median 11: "Untangling
  your fairy lights, one bulb's dead... but the rest still glow. How?"), so it landed around second
  4–6, right where the drop starts. Instagram counts a skip in the first 3 s; our Instagram skip rate
  is 28–71% (median 40%).
- Pace fell from 2.6–3.1 words/s (6–11 Nov) to 1.8–2.1 words/s (Dec), after "slow and clear like a
  teacher" delivery styles. The *stressed* words were sent to the voice in CAPITALS, which Gemini
  reads as heavy, drawn-out stress: the "elongated words" Prashant hears. The fastest video
  (tyre black, 2.6 words/s, 43 s) is our only Short with retention above 100% at 10 s (126%).
- Endings: by 30 s only 32% are still watching, so the 7–11 s quiz card (an unrelated question)
  played to almost nobody, and Instagram reach rose x2.78 when its version dropped the quiz.
- Shares: median 0 per 1,000 views before and after the spoken share line (it didn't move Instagram,
  x0.93). Likes ~0.5% of views. Follows: none recorded.
- The small-test machinery couldn't work: ~120–1,200 views per platform per video, two to three tests
  overlapping on the same videos, 5 videos per verdict. The noise is bigger than the effects.

**What gets big views in our niche right now (`data/benchmark.json`, 1,100 English Shorts from the
last 60 days found by 16 explainer and puzzle searches in the US and India):**
- Length is not the problem: explainer Shorts at 60–90 s had median 500k views and 48% passed 1M;
  15–25 s had 417k and 43%. No length band wins clearly.
- Small channels DO break out in exactly our niche: "Why Do Phantom Traffic Jams Happen?" 15.4M at
  13k subscribers; "Your Fingers Never Actually Touch (3D Zoom to Atoms)" 14.8M at 17k; "How Do Bike
  Gears Work?" 10.6M at 9k; "How a USB-C Cable Really Works" 8.5M at 31k; Zack D. Films' "How
  Electrical Outlets Work" 79M and "How Pencil Sharpeners Work" 27M. Their titles are the plain
  question or a wrong-sounding claim, and the leaders show the mechanism itself in 3D.
- Explainer titles with "you/your" had median 1.68M views vs 367k without (n=112 vs 418).
- Puzzle niche (Prashant's friend's 80k Reel): on YouTube the 1M+ "puzzle" Shorts are mostly kids'
  paper-craft puzzles, not riddles; on Instagram the top brain-teaser posts are images/carousels
  with huge comment counts (median 459 comments vs 55 for #didyouknow). Comments, not reach, is what
  that format buys, and Mosseri says sends and watch time matter more for reaching non-followers.
  So we keep the explainer niche and borrow the participation: the opening question is one the
  viewer wants to answer for themselves.
- Platform rules (Instagram/Mosseri): watch time, likes per reach and sends per reach drive reach;
  sends matter most for non-followers. From 2 Dec 2026 UNLABELED realistic AI content is not
  recommended: our pictures are stylised CG (not photo-real) and captions say "AI visuals".

**What changed (all in one package, test `2026-12-09-format-v2`, 7 videos, judged per platform
against each platform's last 7 videos by `factory/experiments.py`):**
1. The first sentence IS the question, from word one, ≤12 words, about the viewer's own thing, and
   it sounds wrong ("Why does the lid of your can go IN, not out?"). Render-checked.
2. The answer starts by ~second 4. Chain, one comparison, one twist, payoff, END. 85–125 words,
   35–50 s. Max 22 words per scene (new framing every 2–3 s).
3. Voice: no CAPS stress, natural brisk styles, gaps between scenes 0.15–0.3 s (were 0.3–0.5), and
   the render speeds a slow read up to ~2.7 words/s (max x1.15, pitch kept).
4. Pictures: stylised 3D-render cutaways (was flat editorial illustration), the key part glowing
   orange on a dark background. Motion: "zoom" cuts wide → closer → close on the exact part being
   explained, every ~2 s (free, in code).
5. No quiz card, no shoutout, no spoken share line. The share line stays in the captions. Every
   platform gets the same video (no separate Instagram cut).
6. One test at a time. Small per-platform tests are retired until v2 has its verdict.

**Not done yet, needs Prashant:** moving AI video clips for scene 1 (an image-to-video key such as
xAI's is not set up: `XAI_API_KEY` secret + `VIDEO_MODEL` variable; roughly a few rupees per second
of video), and Instagram Trial Reels (the API supports `trial_params`: two different openings of
the same video shown to non-followers, the better one goes to everyone): the next step once v2's
first numbers are in.

## 1. What the pages are

**English only since 2026-11-12 (Prashant).** One page, one topic a day:

- **curious-en**: English, Gemini voice (~₹1 a video), clear neutral accent anyone can follow.
  A cloned voice can replace it later (secret `CURIOUS_EN_VOICE_ID`, see `tools/clone_voice.py`).
- **curious-hi**: PAUSED everywhere (YouTube, Instagram, Facebook). Old posts stay up; nothing
  new is rendered, posted or replied to. In 7 videos it got 858 views vs 8,324 for English.

**Global audience (owner, 2026-11-23):** the page is for English speakers anywhere (US, UK,
Europe, India, Australia), not an Indian page. Topics, pictures, examples, units and quizzes must
make sense worldwide; Indian-only details (rupees, IST, local brands, Hindi signs, cricket-only
quizzes) only when the topic itself needs them.

**The idea:** things everyone sees every day but never questions. Anyone should get
it, whatever their education. The test: "I've seen this a hundred times and never
knew!" Example: the brushes on escalators aren't shoe cleaners; they keep feet and
clothes away from a dangerous gap.

**The name is the promise:** every video opens with a curiosity question about an everyday thing (the "Ever wondered why...?" idea, in varied words) and pays off so
the viewer thinks "Oh, that's why!"

**The look:**
- A poster-style opening title: huge, two lines, one key word in red ("WHY ARE TYRES *BLACK*?")
- Friendly ILLUSTRATIONS (clean hand-drawn explainer style, flat soft colours, outlines), not
  glossy photo-real AI pictures: they read as "explainer", feel less AI-ey, and match the 2D
  animation scenes. Top third kept clear for titles
- A short headline at the top of every scene, key word in yellow
- Code-made motion timed to the words: arrows, rings, crosses, ticks, labels, counters
- Steady camera moves, sound effects, word-by-word captions in the lower third

## 2. What makes a topic

**Main lane (Prashant, 2026-11-14): "seen it a thousand times, never thought how it works."**
Everyday objects and systems people use or walk past daily, where the hidden WORKING is the
payoff: the anti-theft tag and the gates at a shop door, the card machine beeping, the lift
knowing which floor, the traffic signal timer, the escalator handrail, the metro card tap, the
fuel pump stopping by itself. At least 2 of the 3 daily pitches come from this lane (bucket
`how it works`), and it gets `recommended` unless the numbers clearly say otherwise. The
other buckets below fill the third slot.

| Bucket | Example | Why it works |
|---|---|---|
| How it works (main lane) | Anti-theft tags, contactless card tap, lift floor sensor, fuel nozzle auto-stop, automatic doors | Seen daily, mechanism is hidden: "oh, THAT's how" + share |
| Seen but never noticed | Escalator brushes, the tiny hole in a padlock, the dimples on a golf ball, why pen caps have a hole | "I always wondered!" + tag a friend |
| Everyday myth busted | "Cracking knuckles causes arthritis", "Shaving makes hair thicker" | People love being corrected, comment wars |
| Why does it happen | Why onions make you cry, why you get goosebumps, why bread goes stale | Relatable, visual |
| Body & health, carefully | Why your stomach growls, what happens if you hold a sneeze | Proven by big pages in this niche; facts only |
| ~~India everyday~~ (retired 2026-11-23, global page; worst bucket: 441 views) | | |

Rules for picking:
- It must be **seen in daily life** by most people anywhere in the world (the test: would a
  viewer in London, Chicago and Mumbai all have touched or seen it this week?)
- Lead with a strange VISIBLE detail of the object ("two buttons", "only YOUR key", "brushes on
  the escalator"), not an invisible mechanism (pressure, radio waves): data 2026-11-22
- One surprising fact at the core, explainable in under a minute
- It must be **visual**: every line can become a strong picture
- Facts checked against 2 sources; put the sources in the caption
- Health topics: facts only, no advice beyond basic safety, no scary claims without a source

Length (owner, 2026-11-23, overrides Prashant's 2026-11-18 note on the data): the whole video is
55–65 s including the quiz card, test `2026-11-23-short-share`. Instagram shows every Reel to
~100–230 people and only pushes further when skip is ~34% or less and people watch ~17 s+; the only
two that did were 43 s and 54 s, and no 80 s+ video has. Earlier note (Prashant, 2026-11-18): 60–89 s is fine whenever the topic
needs it. The levers are the TOPIC and the PITCH: what we pick, and how hard its hook pulls.

### Pitching like the best hook writers (Prashant, 2026-11-18)

Write every pitch the way the best short-video and headline writers do (MrBeast's team,
Veritasium, Zack D. Films, the great tabloid and ad headline writers). Their shared method:
- **Open a curiosity gap, don't just name a topic.** People stay when they know just enough to
  feel what they DON'T know (the "information gap"). "How does a pressure cooker work?" names a
  topic; "Your dal cooks in water hotter than boiling" opens a gap.
- **Specific beats general.** A number, a named part, a visible detail: "two buttons", "zero
  electronics", "a hole the size of a grain of rice". Vague words ("amazing", "secret") don't pull.
- **Wrong-sounding but true.** The best hooks sound impossible for a second ("This tag is a tiny
  bell"). The payoff must prove it, honestly: never a claim the video can't back.
- **The viewer is in it.** "you / your" + something in their hand, pocket, kitchen or street.
- **Stakes or a twist.** What breaks, leaks, burns or costs money if this thing weren't there.
- **Open loops, closed late.** Promise a reveal, pay small rewards on the way (one fact per
  scene), close the big loop near the end. Every scene leaves one question open.
- **The sharer's line.** A good pitch has a sentence a viewer would say when sending it:
  "Did you know your key is a code written in heights?"
For every pitch, write 3 different hooks, keep the strongest, and check: would a stranger
scrolling fast stop within 1 second? If it reads like a school chapter title, rewrite it.
A topic with no gap (nothing surprising once you know it) is dropped, however searched it is.

### Pictures and colours that stop the thumb (Prashant, 2026-11-18)

Use the attention principles that phone apps and social feeds are built on, so every frame
pulls the eye and every few seconds gives a small new reward:
- **Pop-out colour.** Bold, saturated colours with high contrast. The part that matters is the
  brightest, warmest thing in the frame (red-orange, yellow or hot pink) against a plainer,
  cooler or darker background. One accent colour per frame, so the eye knows where to land.
- **Big and close.** The subject fills most of the frame on a phone; close-ups and cutaways over
  wide scenes. Nothing small in the middle of empty space.
- **Faces and hands.** A face reacting or a hand touching the object holds the eye and points it
  where we want (gaze cueing). Use them where they fit (no real or lookalike people).
- **Something new every 2–3 s.** A new picture, a zoom, an arrow, a highlight popping in: small,
  frequent visual rewards (the feed's "variable reward"). No frame sits still.
- **Progress you can see.** In how-it-works videos, headlines count the steps ("STEP 1/3",
  "2/3", "LAST ONE") so viewers feel close to the end and stay to finish it (goal gradient).
- **Frame 1 is a thumbnail.** The first picture alone, with the hook text, must make someone
  stop: the odd detail, huge, in the accent colour.
- **The on-screen text pops too:** white Anton with the key word in yellow or red (already the
  look); keep it to 3–6 words.
Honest pull only: everything that hooks is paid off in the video (hard no's still apply).

## 3. The daily trend check (6:40 AM IST)

Claude looks at, in this order:

1. Google Trends daily searches: India, US, UK
2. YouTube Shorts and Instagram Reels trending topics and sounds (vidIQ if connected)
3. Reddit: r/todayilearned, r/explainlikeimfive, r/NoStupidQuestions, r/askscience
4. Big news of the day that is safe to explain (launches, sport, space, weather events)
5. Upcoming dates in the next 3 days (festivals, matches, holidays) worldwide

Every idea gets a score out of 25. Only ideas scoring 17+ get pitched.

| Score (1–5 each) | Question |
|---|---|
| Trend heat | Are lots of people searching or posting about this right now? |
| Curiosity gap | Does the hook make you need the answer? |
| Visual payoff | Is there one shot that looks amazing in 3D? |
| Share trigger | Would someone send this to a friend or tag someone? |
| Evergreen tail | Will it still get views next month? |

## 4. Script rules

One job file, English only: `"languages": ["en"]`, plain strings in every field.
Copy the format from `jobs/curious/sample-ever-wondered.json`.

- **Line 1 opens a real question about something the viewer has seen a hundred times**, so the
  video ends with them thinking "Oh, that's why!". "Ever wondered why car tyres are black?" is the
  idea, not a fixed phrase: vary it ("You know that brush on every escalator? What's it for?",
  "Why is every car tyre black? Rubber isn't.", "Here's something you've seen a thousand times...").
  `"hook_style": "curiosity"`. The render refuses a line 1 with no question, or one that starts
  with the same 3 words as any of the last 3 videos.
- Scene 2 gives the first surprising fact within ~5 seconds: one real piece of the answer
  (the first step of the chain), then the tease. Never a tease-only scene 2 (approved test
  `2026-11-19-scene2-answer`). No slow setup.
- Near the end, the reveal lands in one clean sentence ("So those bristles? They're a guard, not a
  cleaner.").
- **"Oh, that's why" at most once, woven in smoothly** (Prashant, 2026-11-12). Never as a
  shouted sentence of its own ("Oh, that's why!" sounded abrupt; the render refuses it). Good:
  near the end, as part of a calm sentence that hands it to the viewer: "So next time you spot it,
  that's your little 'oh, that's why' moment." / "And that's the 'oh, that's why' bit: ...".
  If it doesn't fit naturally, leave it out.
- `hook_text`: 3–6 words, a short question with one `*key word*` (shown red): "WHY ARE TYRES *BLACK*?"
- 6–8 scenes, one idea each, 115–135 words (whole video 55–65 s incl. the 7 s quiz card; the render refuses over 65 s since 2026-11-23). One share line after the reveal, the quiz last.

### EXPLAIN IT PROPERLY (feedback 2026-11-15, the most important rule)

The shop-tag video named the parts ("a strip oscillates") but never said *why the alarm goes
off*, so the viewer was left confused. A hook is worthless if the explanation doesn't land.
Every video must leave a viewer able to explain the "how" back to a friend in two sentences.

- **Write the mechanism first, then the hooks.** Before the script, write the cause-and-effect
  chain in 3–5 plain steps (this happens → which causes this → so this happens). Every step must
  be in the narration; none skipped as "obvious". Shop tag example: (1) the gates send out a short
  radio "ping"; (2) the strip inside the tag is cut to exactly the size that makes it ring at that
  one pitch, like a glass that hums at one note; (3) after the ping stops, the gates go quiet and
  listen; (4) only a tag rings on after the ping, so hearing that ring = a tag is walking out → beep;
  (5) at the till, a magnet "mutes" the strip so it can't ring any more.
- **Answer every "why?" a viewer would ask.** If a line states a fact, the next line says why it
  matters. Name things in plain words (a "ring", a "ping", an "echo"), never jargon left unexplained.
- **One simple everyday analogy, carried through the whole explanation**, not dropped after one
  line (the shop tag = a wine glass that sings when you hum its note; the gate = someone who hums
  and then listens for the glass). Pick something every viewer, anywhere, has felt or seen.
- **At least half the scenes explain how it works** (the steps above). Teases and re-hooks must never take the place of a step: a re-hook is a question that leads INTO the
  next step ("So why would a ringing strip set off a beep?"), not a promise about later.
- **Don't rush the concept.** It's fine if the video runs longer (up to ~88 s). Give the key step
  its own scene and a short pause after it. One idea per scene, said slowly.
- **Yesterday's quiz answer goes in the shoutout scene**, never in the opener (since 2026-11-21 the quiz is a general question, not about today's topic).
- **Show each step.** Every how-it-works step gets a visual that shows THAT step: a clean cutaway or
  close-up illustration, or a 2D animation that moves step by step (ping going out, strip ringing,
  gate listening). Labels go in overlays, never as text inside the picture.
- **Clear voice:** short sentences, simple words, numbers said simply ("fifty-eight thousand times a
  second" only if it helps; otherwise "thousands of times a second"). Pick `explain` delivery for
  every how-it-works scene.
- **Self-check before pushing:** read only the narration and ask "would a 12-year-old now know
  *why* it happens, not just *what* happens?" If not, rewrite.

### How we talk (the delivery) — Prashant's reference: Neil deGrasse Tyson's clouds Short

The model is a real person explaining something they love to a friend, not a narrator reading
facts. Every script must pass these:
- **Start from what the viewer already knows or has felt** ("You've seen your breath on a cold
  morning, right?"), then lead them one step at a time to the answer.
- **A chain, not a list.** Each line follows from the last: because... so... which means...
  If a line could be moved anywhere in the script, it isn't part of the chain: rewrite it.
- **One everyday comparison** that makes the idea click ("a cloud is basically fog that didn't
  touch the ground", "like a sieve that lets the light out but not the waves").
- **Talk like a person:** contractions, "you", small asides and reactions ("Honestly, I did too.",
  "Now here's the cool part.", "Wild, right?", "That's it. That's the whole trick."). At most one
  "I" moment per video. Never textbook words ("is composed of", "utilised", "phenomenon").
- **Rhythm:** mix very short lines with longer ones; a pause ("...") right before the reveal.
- **Land it:** the reveal is one clean, calm sentence (not a shout), then tie back to the opening
  image ("Next time you see that brush, you'll know.").
- Give every scene a `delivery` word for the voice (see "The narrator's voice" below).
- Read it out loud in your head: if it sounds like a documentary, rewrite it.

#### The narrator's voice: idiolect, spoken dialect, articulation, pauses (2026-11-12)

**Idiolect: one recognisable person, every video.** The narrator is Prashant: a curious
guy (his own Indian-English voice is fine; the examples he uses are global) who just found out something cool and can't wait to tell you. Same habits every time:
- Connectors he uses (pick 2–3 per video, never all): "Okay, so...", "Here's the thing.",
  "Now watch.", "See,", "And that's it.", "Simple, right?", "Wait, it gets better."
- He admits what he used to think ("Honestly, I thought that too.") once per video at most.
- He closes by handing it back to the viewer's life: "Next time you see one, you'll know."
- Never: "Did you know", "In this video", "Let's dive in", "fascinating", "phenomenon",
  "utilise", "approximately" (say "about"), "however" (say "but").

**Spoken dialect: write for the ear, not the eye.**
- Contractions always (it's, don't, you'll). Fragments are fine ("A hole. In a window.").
- Max ~14 words per sentence; one idea per sentence. Start sentences with "And", "So", "But".
- Say numbers the way people say them: "thirty-five thousand feet", "about a quarter",
  never "35,000 ft" or "25%". Units in full words.
- Globally clear English: no slang that needs a translation, no American-only idioms.

**Articulation: easy to say, easy to hear.**
- Avoid tongue-twisters and pile-ups of s/sh/th sounds ("six thick sheets slide") and long
  words back to back. Read it aloud in your head; if you'd stumble, rewrite.
- Mark 1–2 stressed words per scene with `*stars*`: the voice says them in CAPS-style emphasis
  and the captions show them bigger. Stress the word that carries the surprise, not "very".

**Expressions follow the meaning, never random.** Pick each scene's delivery from what the line
does: the opening question = `curious`; a joke or mock-worry = `light`; explaining how it works =
`explain`; the tension just before the answer = `build`; the answer = `reveal`; a safety fact =
`serious`; the friendly close = `warm`. Never whisper or go soft/intimate: always a full, clear,
normal speaking voice (the old "lean-in" note made the voice whisper; it now means `explain`).

**No double meanings.** Read every line, especially the ending, for anything that could be heard
as innuendo ("find the hole and show whoever's next to you" did). Words like hole, show, next to
you, do it, come, hard, get in: if a line could raise an eyebrow, rewrite it. The page is
family-friendly and the joke should never be accidental.

**Not everything confident.** A real person explaining isn't certain and punchy on every line.
Mix it: some lines wondering or soft ("which is kind of wild, when you think about it"), honest
small hedges where true ("turns out", "mostly", "about"), and save the firm, sure tone for the one
fact that matters. No line should sound like a slogan or an announcement; no exclamation marks
except at most one, where real surprise fits. If a line would sound odd said out loud to a friend,
cut it.

**Pauses: placed on purpose.** The voice obeys punctuation and two inline tags:
- `,` short breath · `—` micro-pause mid-thought · `...` a trailing beat (max 1 per scene).
- `<short pause>` right before a reveal or a punchline (about one per video, two max).
- `<long pause>` at most once per video, for the single biggest "wait for it" moment.
- `<breath>` before a long sentence, `<chuckles>` once if something is genuinely funny.
- Tags are performed, never shown in captions. Only these work (the render refuses others):
  short pause, long pause, breath, exhales, chuckles, laughs, sigh, gasp, phew, tsk.
- Between scenes the factory adds the gap itself: 0.3 s normally, 0.45 s after a question,
  0.5 s after a trailing "...". A scene can set `"pause_after": 0.6` for a bigger beat.

**Delivery per scene** is ONE word from this list (Google: long or line-specific style text
makes the voice drift, and quoted script words in a note can get read aloud):
`curious` · `light` · `explain` · `build` · `reveal` · `serious` · `warm`.

#### What the reference actually does (studied frame by frame, 2026-11-12)
The clouds Short (2 min, StarTalk podcast clip) works like this:
1. **Second 0–2: the subject word lands immediately** ("...Clouds"), mid-conversation, no intro.
2. **A layman voices the viewer's half-knowledge** ("Clouds are basically water droplets, yeah?"),
   then the expert takes it from there. We do this with the narrator: say what the viewer thinks
   ("Most of us think it's a shoe cleaner. Honestly, I did too.") before correcting it.
3. **ONE concept carries the whole explanation** (relative humidity), built on ONE mental model
   ("a pocket of air"). The key number is repeated 3 times ("50%... that 50%... 50% relative").
4. **The animation is dead simple**: dark navy background, one dashed outline object, one big
   orange number that moves with the words (50% → 60% → ... → 100%), and at 100% the outline
   turns into a solid cloud: "Bada boom. Cloud." Copy this: one object, one changing number, a
   visible transformation at the reveal (see `anims/plane-window.html`).
5. **Casual connective words** keep it human: "Alright", "Okay", "Right?", "Watch.", "Boom."
6. **It ends by handing the idea back to daily life**: "That's why it's foggy on cold mornings.
   Notice next time." Our last line should do the same: something to notice or show someone.
7. Captions are one word at a time, big, yellow, numbers in orange (ours already match).
- Every scene after the first has a `headline` (2–4 words, one `*key word*`).
- Every picture scene has a `visual` ("illustration of ...", one clear subject in the lower two-thirds, simple background, no text). The look is a friendly explainer illustration (flat soft colours, clean outlines, gentle grain), never glossy photo-real AI.
  and ideally one overlay timed to a spoken word (`"on"`): arrow at the thing, ring around
  the detail, cross on the myth, tick on the right way, counter on any number.
- `motion`: push (default), pull (reveal), drift_left / drift_right.
- `sfx`: boom on the hook; then one of thud, ding, riser, sparkle, pop, tick, boing, crash, whoosh.
- Mark 1–2 key words per line with `*stars*` (shown bigger, in orange).

### RULE: every video mixes AI pictures and 2D animation

- **AI pictures** where people must *recognise the real thing* (the escalator, the shoe,
  the person doing it). Make them with the pictures step: candidates from several free
  models, Claude looks and picks the best, then places arrows/rings on what is really there.
- **2D animation** (`"anim": "anims/<name>.html"`) where something must be *explained*:
  a mechanism, a cross-section, a number or comparison, a before/after.
- At least **2 animated scenes** per video, never 2 animated scenes in a row, and the
  first scene (hook) is always a picture.
- Reuse animations from `anims/` when they fit (with `anim_params`); write a new one when
  the topic needs it. Keep the top fifth and the lower third calm (titles and captions).

### Hook and hold (Prashant, 2026-11-13): grab them in 2 seconds, keep them to the end

Attention is gone in about two seconds, so every video is built as a chain of reasons to stay.
Each content scene carries a `"beat"`, and the render refuses a job that skips one:

| beat | where | what it does | example |
|---|---|---|---|
| `hook` | scene 1, max 14 words, picture | a surprising claim or a sharp question about something they've SEEN, plus the on-screen `hook_text` from frame 1 | "Those thin lines on a car's back window? They're NOT decoration." |
| `loop` | scene 1 or 2 | a promise that's only paid off near the end, so leaving = never knowing | "Stick with me, the button at the end surprises everyone." |
| `explain` / `build` | middle | the chain: one step per scene, max 30 words per scene (~9 s), so the picture keeps changing | |
| `rehook` | middle (not first 2, not last) | a turn that resets attention: "But here's the weird part...", "Now this is where it gets strange...", a number that sounds wrong | "But here's the weird part. Push electricity through a thin wire..." |
| `payoff` | second half | the reveal the loop promised, one clean line | "The back window? It gets its own heater, built right into the glass." |

More rules for the hold (Prashant, 2026-11-14: "keep the script full of hooks"):
- A hook in EVERY scene, not just scene 1: each scene ends on a small question, tease or
  "but..." that makes the next scene necessary (a micro-cliffhanger, ~every 6–9 s). Nothing
  flat like "So that's step one."
- At least 1 `rehook` beat (2 if they fit in the 55–65 s cap; around 15 s and 30 s), each a real
  surprise or a wrong-sounding fact, never filler.
- For how-it-works topics, reveal the mechanism in steps, each step raising the next question
  ("So the gate is listening... but listening for WHAT?").
- Never give the WHOLE answer away in the first half: pay one real step early (scene 2), keep
  the full reveal late. Hint, tease, compare.
- Hook lines that work: a contradiction ("It's NOT for..."), a wrong-sounding number ("Your
  phone screen has 2 million tiny lights"), "you've seen this a thousand times" + why-question,
  a stake ("If this hole wasn't here, the window could crack"). Still vary the opener.
- On-screen: `hook_text` is up from the first frame; every scene has a `headline` that is a
  tease, not a summary when possible ("WAIT, WHAT?", "THE WEIRD PART").
- The shoutout scene (if anyone answered yesterday) is itself a reason to stay to the end:
  regulars watch through to see their name.

### Daily quiz and shoutouts (Prashant, 2026-11-13; quiz reworked 2026-11-21)

Every video ends with a quick, light quiz and a "NEXT VIDEO" tease of tomorrow's topic. Prashant
picks tomorrow's topic on the Morning Slate (the slate is always for tomorrow; today's topic is
locked by yesterday's tease). Claude never chooses a teased topic on its own. The first people
(max **3**, across YouTube, Instagram and Facebook together) who answer right get their names on
screen in the next video, together with the answer.

**2026-11-21 changes (Prashant):** the answer was B every single day, the card was gone before
anyone could read it, and questions about tomorrow's topic were too specific to know. So:
- **The quiz is NOT about tomorrow's topic** (experiment, compare comments per video with
  13–20 Nov). It's a light question most people can have a go at: `kind` "pop culture" (films,
  cricket and sport, music, famous shows, viral moments, landmarks), "current affairs" (this
  week's big happy-or-neutral news: launches, records, sport results, space, festivals; never
  politics, elections, war, crime, deaths or disasters, nothing that could flip overnight) or
  "general knowledge". Rotate kinds. GLOBAL (2026-11-23): equal shot for a viewer in the US, UK, India or
  Australia (world films/music/shows, Olympics/World Cup-level sport, space, landmarks, animals). No word of the quiz
  may come from tomorrow's topic (render-checked).
- **The right letter moves around**: A, B (and C) win about equally; the render refuses the
  same letter three videos running. Both options believable.
- **Readable**: the narration reads the question and options out, and the card stays on
  screen at least 7 s (render pads it; refuses under 6 s; was 9 s until 2026-11-23). So scripts are 115–135 words.

- `quiz` in the job: `theme` (the day's theme from `channels/curious-en/channel.json` →
  `engagement.quiz_days`, by the day the video posts), `kind`, `question` (short, ~8 words),
  `options` {A, B} or {A, B, C} (short), `answer`, `keywords` (words per option, used to judge
  comments that don't say a letter), `next_topic` and `next_title` (tomorrow's video, shown as
  "NEXT VIDEO" on the card), `sources` (2 for the answer).
- Theme days (fun, recognisable; change the format, not the idea):
  MYTH OR FACT MONDAY, GUESS THE NUMBER TUESDAY (options are ranges), THIS OR THAT WEDNESDAY,
  ODD ONE OUT THURSDAY, FINISH THE FACT FRIDAY, SHOWBIZ SATURDAY (films, music, shows, sport
  stars), SUNDAY BRAIN TEASER.
- The last scene is the quiz scene (`"quiz": true`, `anims/quiz.html`, 14–20 words): read the
  question and options, ask them to comment, mention the shoutout if it fits. Add a share nudge
  only if it fits ("ask your friend first"). Never say the right answer.
- Right before it: the shoutout scene (`"shoutout": true`, `anims/shoutout.html`, ~8–14 words)
  whenever yesterday's video asked a quiz. It says yesterday's answer in a few words (the card
  shows it too). Names are SHOWN, never spoken (the voice mangles handles), and the count isn't
  known when you write it, so never say "three": "Yesterday's answer: A, Dangal. These legends
  got it first". Always also write `narration_none` for when nobody got it right ("It was A,
  Dangal... nobody cracked it. Let's see you beat today's."). The render reads the comments,
  picks the names (factory/quiz.py) and drops the scene if yesterday had no quiz.
- Fair: earliest right comment wins (by the platform's timestamp), one spot per person, names
  that look like spam/links/slurs are skipped. YouTube and Instagram show the @handle, Facebook
  shows "First L." only.
- Put the quiz in the Instagram caption (and the YouTube/Facebook description) too: "Today's
  quiz: ...? A) ... B) ... Comment your guess 👇", then "Next video: <next_title>". It's a real
  question with a real answer, which is fine; never "comment YES if..." style bait.
- The reply run congratulates the winners under their comment once the video is out.

### Calls to action (smart, never greedy)

- Two asks, no more (owner, 2026-11-23): the quiz (comment your guess) and ONE share line.
- **Share line** (`"share": true` on one content scene at or right after the payoff; render-checked):
  sends per reach is one of Instagram's most important ranking signals (Mosseri) and our median is
  0 shares per 1k. Make it specific to the topic and a person-type: "Send this to the friend who
  still thinks it's a shoe cleaner." Same idea as caption line 3. Never "please share", never
  generic "share this video".
- Never "like and subscribe", never begging, never fake urgency.

### Hook A/B test (CLOSED 2026-11-12: every video opens with a varied curiosity question, hook_style `curiosity`)

Two hook styles alternate by date, and the job records `"hook_style"`:
- **Even dates → `myth`**: break a belief head-on. "It's NOT a shoe cleaner." / "Shoe cleaner NAHI hai."
- **Odd dates → `question`**: an open question about the thing. "Why does every escalator have this brush?" /
  "Har escalator pe ye brush kyun hota hai?"
The Sunday review compares them (views at 24 h, average watch, shares). Once each style has
5+ videos and one leads by 25%+, write `Hook winner: <style>` in Learnings and use it 5 days out
of 7 (keep the other 2 as a check).

### Hook formulas that work

- "This is what happens if you…"
- "Nobody tells you this about…"
- "There's a reason you've never seen…"
- "In 40 seconds you'll understand…"
- "This [thing] should not exist."
- "Watch what happens when…"

## 5. Posting

| Item | Rule |
|---|---|
| Frequency | 1 topic a day. Facebook Reels get the full video (unchanged). YouTube Shorts got its own shorter cut 2026-11-27 to 2026-12-06 (test rolled back: YouTube gets the full video again), and Instagram posts the short cut since 2026-11-28 (test `2026-11-28-ig-no-quiz`: no quiz card, no shoutout, no ask to comment in the caption, share line kept). Two versions per topic are fine (owner 2026-11-27) |
| Judging | Each platform on its own numbers (`metrics/report.md` → "Each platform on its own"; test verdicts per platform). Never change a platform's version because another platform liked something: Facebook's two hits came from 55–65 s videos while YouTube and Instagram did best at 40–50 s |
| YouTube cut | ~~Test `2026-11-27-youtube-cut` (YouTube only).~~ ROLLED BACK 2026-12-06: YouTube posts the full video again. The short cut is still built from the job the same way (rules below) because Instagram posts it while test `2026-11-28-ig-no-quiz` runs; when that test ends too, the `yt`/`yt_narration` fields stop mattering. Same pictures, animations and voice as the full video, 30–45 s (render refuses over 45 s), so no extra picture cost. Why: YouTube viewers watch ~23 s whatever the length and YouTube ranks Shorts on how much of the video is watched and replayed; our 40–45 s videos got 54–105% viewed there, the 60–88 s ones 26–40%, and the 7 s quiz card at the end is dead air on YouTube. The render builds it from the job: shoutout and quiz scenes are left out; a scene with `"yt": false` is left out (use it on a tease/aside or the share-line scene if the cut is too long, never on a how-it-works step); a scene's `"yt_narration"` (and optional `"yt_delivery"`) replaces its line in the YouTube cut only. The LAST kept scene MUST have a `yt_narration`: the clean reveal as a complete, calm closing sentence that echoes the opening question, so the replay into line 1 feels natural. Never a half-sentence (Prashant 2026-11-28: "...that's why, when you" made the video sound cut off; render-checked). Every video, full or cut, ends with a hold after the last word (1.5 s; the quiz card 3 s), added by the render. The YouTube title, description and tags stay the same; the description still carries the quiz in writing |
| Time | 23:30 IST since 2026-11-23 (owner) = 18:00 UTC: 6 PM UK, 7 PM Central Europe, 1 PM US East, 10 AM US West, India late night. Was 7:00 PM IST (8:30 AM US East). Set in `channels/curious-en/channel.json` → `slot`; the render applies it |
| Search phrases | Every job has `keywords`: 2–3 plain English phrases people actually type into search ("microwave door mesh", "why microwave door has holes"). Main one first. Instagram and YouTube now rank on these words, not on hashtags |
| Title (YouTube) | The curiosity question, under 60 characters, ends with #shorts, and contains the main search phrase |
| Caption (IG/FB) | Line 1 = the hook as a question that contains the main search phrase in plain words. Line 2 = the short answer in one sentence, using the other search phrases naturally. Line 3 = the share line ("Send this to the friend who..."). Then sources, "AI visuals", the 5 hashtags, then the quiz. No "comment X to get Y" DM bait |
| On-screen text | The hook headline names the topic in plain words (MICROWAVE MESH, not just THIS THING) so Instagram can read what the video is about |
| Hashtags | Instagram: exactly 5 (its hard cap since Dec 2025): `#ohthatswhy` + 2 topic tags (#escalator #elevator) + 2 big niche discovery tags from this set: #didyouknow #sciencefacts #howitworks #everydayscience #themoreyouknow (swap one for a `data/trends.json → hashtags` tag only if it fits). YouTube: title ends #shorts, description ends with 3 (#shorts #didyouknow + topic), tags = search phrases + topic + the niche set. Never #viral #fyp #foryou #explore #trending: Instagram says generic tags don't add reach (Mosseri 2025), and the 5 slots are worth more on niche tags people browse |
| Trending audio (Instagram) | Test `2026-11-23-trend-audio`: at posting time `factory/platforms.py` attaches the top trending licensed track from the Instagram Audio API, muted (volume 0) under our voice, so the Reel also lists under that sound. Licensed for third-party use by Meta, so no copyright issue. Nothing for the script to do. YouTube/Facebook have no such API and stay as the control |
| Tagging | Only accounts that are genuinely in or about the video (a brand whose product it is, a source). Never random or famous accounts for reach: that is spam and gets pages restricted |
| Stories | Not used: Instagram Story sharing removed 2026-11-15 (Prashant). Reels only |
| AI label | Always on where the platform lets us set it. Caption always says "AI visuals" |

## 6. Hard no's

- No real people's faces or voices. No celebrity lookalikes.
- No copyrighted characters, logos, songs or film clips.
- No medical or money advice. Facts only, no "do this".
- No tragedy-baiting (disasters, deaths in the news) for views.
- No made-up facts. If it can't be verified, it doesn't go in.
- No kids-targeted content (keeps us out of "Made for Kids" limits).

## 7. If Prashant doesn't approve

Pitches go out at 7:00 AM IST. If there's no approval by 12:00 noon IST,
Claude makes the top-scored pitch so the day is not missed.

## 8. Learnings

- 2026-12-14: Format v2 ROLLED BACK (test 2026-12-09-format-v2, harm stop: YouTube 24 h views 42% of the previous 7). Back to the pre-v2 job format: no "format": "v2", quiz card, illustration pictures (channel.json style restored), voice pace speed-up off. Section 0 is history only.
- 2026-12-09: Rethink after 33 videos with no breakout (Prashant). Format v2, see section 0 for the data and the changes. Sections 4 (script rules: quiz, share line, hook-and-hold beats, YouTube cut) and 5's cut rows are superseded where they clash with section 0.

Claude updates this every Sunday from the metrics. Format: date, what we
saw, what we change.

- 2026-11-08: Week 1 (escalator, mesh; fireworks went live tonight, no numbers yet). English 4,945 views vs Hinglish 175 on the same pictures and topics, so the gap is the language/account, not the topic. Keep both until 10 videos each, then decide.
- 2026-11-08: Hinglish YouTube shows 0 views on both videos while public (escalator-hi fell 1 → 0). Change: check the HI YouTube channel settings (audience/"made for kids", restrictions, Shorts eligibility) before the next HI upload.
- 2026-11-08: Instagram carried escalator-en (2,128 views, 8 shares, 18.0 s avg watch = 42% of 43 s); its YouTube woke up late (198 views at 32 h → 1,052 at 44 h). Change: judge YouTube at 72 h, not 24 h.
- 2026-11-08: Mesh-en (question hook) had our fastest YouTube start (1,166 views in 15 h, 28 likes) but weaker Instagram hold (11.7 s avg, 29%). Hook A/B: 1 myth vs 1 question with data, far from 5 each; no winner. Fireworks (myth, Diwali-timed search topic) is our first search-driven pick to compare against our own picks.
- 2026-11-08: Data gaps: Facebook returns no metrics for any video, HI Instagram comments fail (400), posting times drifted (16:32, 20:52, 18:53 vs 19:00). Change: fix the Facebook metrics read and post closer to 19:00 so slot comparisons hold.
- 2026-11-10: Winter smog went out with ~3 s of voice missing in every scene after the first (both languages). Cause: GitHub's `ubuntu-latest` switched from 24.04 to 26.04 that day, and the new ffmpeg left holes in the finished audio (only 20.6 of 41.4 s of sound). Change: render is pinned to ubuntu-24.04, the voice is joined in Python, and every video now has an audio check after assembly (full-length sound, no holes, every word audible); a video that fails it is never released. Re-posted as `winter-smog-v2`; YouTube and Facebook copies of the broken one removed by the new "Take down a video" workflow. Instagram won't let the API delete posts, so the two broken Reels had to be removed by hand.
- 2026-11-12: Prashant's reset after 7 English videos. Hindi paused (858 views in 7 videos vs 8,324 English; Hindi YouTube near 0 every time). English moves to: Gemini voice with a clear neutral accent (Kokoro's accent was too strong for a wide audience), illustrated pictures instead of photo-real ones, and an "Ever wondered why ...?" opening on every video. The numbers review (`metrics/report.md`, `metrics/insights.json`) now runs after every metrics pull and feeds the morning ideas. Baseline to beat: median watch 24% of the video, seen-but-missed bucket 1,890 median views.
- 2026-11-12: Voice trial agreed with Prashant: the next 5 videos use his cloned voice (`voice_trial` in `channels/curious-en/channel.json`). Once all 5 are 72 h old, the numbers review compares them with every other English video (views at 72 h, watch %, Instagram skip rate). Keep his voice if at least 2 of the 3 are within 10% of the others; otherwise go back to the stock Gemini voice. The script run applies the verdict and tells Prashant.
- 2026-11-12: Prashant: "Ever wondered why car tyres are black?" is the idea, not a fixed opener: vary the first line, keep the curiosity question. Delivery reference = Neil deGrasse Tyson's clouds Short (youtube.com/shorts/BJfVpwvL8qc): a very human, friend-to-friend explanation. Added "How we talk" rules, per-scene `delivery` notes for the voice, and 100–150 words (45–60 s).
- 2026-11-13: Prashant: no real hook and no reason to comment or come back. Added "Hook and hold" (beats: hook in max 14 words, open loop, mid re-hook, late payoff, max 30 words per scene) and the daily quiz about tomorrow's topic with themed days; the first 3 right answers get their names on screen the next day. Checked by the render; names picked from live comments at render time. Note: this lands during the voice trial, so the trial's numbers now mix two changes.
- 2026-11-13: Fuel-arrow failed the audio check 6 times (two runs, ~1 h). Root cause, not the voice or the quiz: ffmpeg's loudnorm flushes its 3 s buffer at the end with a timestamp jump, which the AAC encoder turned into a real 0.06–0.12 s dropout ~2.9 s before the end of EVERY video; this one just crossed the 0.1 s limit. Fixed in `factory/video.py` (asetpts after loudnorm), the audio check now catches gaps over 0.03 s, and the render no longer retries failures that can't change on a retry (audio/job checks).
- 2026-11-14: Prashant: he never chose the green-dot topic teased in the wrinkly-fingers video (the script run had picked it from its own slate). Now the Morning Slate is always for TOMORROW's topic: his tap sets what today's video teases; today's topic is locked by yesterday's quiz or `data/topic_override.json`. Auto-picks at noon still happen but are push-notified.
- 2026-11-14: Prashant: keep scripts full of hooks (a hook or tease ending every scene, 2+ rehooks) and recommend "seen it a thousand times, never thought how it works" topics going forward. First one: anti-theft tags on clothes (15 Nov). Added the `how it works` main lane: 2 of 3 daily pitches from it.
- 2026-11-15: Week 2 (English only, 9–15 Nov): 9 videos, 9,428 views on them; page total 15,932 (YouTube 8,124, Instagram 5,154, Facebook 2,654). Top 2: back-window lines (1,792 at 72 h) and tyres black (1,681); bottom 2: winter haze (438) and yawn (647). The top two are both "seen-but-missed" objects with the lowest Instagram skip (31%, 55%) and the best Instagram hold (37–42% of the video); the bottom two are not objects you can point at (weather, a body reflex) and had 50–71% skip. Change: keep the morning pitches on visible everyday objects (`how it works` / seen-but-missed); body and weather topics only with a strong object angle. All 12 YouTube videos are public.
- 2026-11-15: Old vs new (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Prashant's cloned Gemini voice, illustrations, "Ever wondered why" curiosity opening, ~59 s, 5 videos). Median views at 24 h 808 → 1,295 (+60%, 4 videos), at 72 h 980 → 1,585 (only 3 videos old enough), Instagram skip 55% → 46%, likes per 1k 11 → 14, shares per 1k still 0 median (mean 0.4 → 1.0, all from back-window lines). But the average at 72 h is flat (1,388 vs 1,389): the new style lifted the floor, not the ceiling. Inside our best bucket (seen-but-missed) the new ones are lower at 72 h (median 1,585 vs 1,891). And 3 of 4 judged new videos are seen-but-missed, so topic mix explains part of the gain. Change: no verdict on the reset yet; re-check with 7+ new videos at 72 h next Sunday.
- 2026-11-15: Longer videos did not buy more watching. Watch % fell (Instagram 24% → 18%, Facebook 14% → 7%, YouTube 54% → 40%) because videos went from ~41 s to ~59 s, while seconds actually watched stayed the same (Instagram ~10 s, YouTube ~23–24 s). "Explain it properly" now pushes scripts to 150–200 words (up to ~89 s), which will push watch % down further. Change: from this week judge hold by seconds watched and Instagram skip rate, not watch %, and make sure the first real answer lands inside those first ~10 s.
- 2026-11-15: Facebook stays flat at ~200–400 views a video whatever we change (topic, voice, pictures); it is not where the swings come from. Instagram decides the hits (back-window lines 1,250 IG, escalator 2,129 IG); YouTube carries the steady base. Change: none to posting; when comparing styles, look at Instagram and YouTube separately and ignore Facebook.
- 2026-11-15: Voice trial: 5 of 5 made, only 1 old enough at 72 h (plane window, 1,585 vs 980 baseline). The verdict can come on 18 Nov once shop tags reaches 72 h. Note the trial mixes the voice with the illustrations, the new opening, longer scripts and (from 13 Nov) hook-and-hold beats, so a "keep" means "keep the package", not proof of the voice alone.
- 2026-11-18: First daily slate with recommendations (dry run). Prashant approved two, running as tests from 19 Nov: "Why + surprising fact" YouTube titles and headlines (`2026-11-19-why-claim-title`) and a real answer in scene 2 (`2026-11-19-scene2-answer`); declined tracking the share ask. Each is judged after 4 videos at 72 h.
- 2026-11-18: Prashant: length is not the issue, 60–89 s is fine. Work on the topic and the pitch: write hooks like the best hook writers (curiosity gaps, specific, wrong-sounding but true, open loops) and use pictures and colours built on feed/app attention principles (pop-out accent colour, big close subjects, faces and hands, something new every 2–3 s, visible step progress). Added the two sections in 2. The bolder picture style starts on 19 Nov together with the two tests; videos are tagged `picture_style: illustration-bold` so the numbers review can split it out.
- 2026-11-21: Prashant: quiz answers were B every day, the quiz card was on screen too briefly, and topic quizzes were too specific to know. Now: right letter rotates (render refuses 3 in a row), card held 9 s with the question read out, and an EXPERIMENT: quiz is light pop culture / current affairs / general knowledge, not about tomorrow's topic (tomorrow still teased as NEXT VIDEO). Judge it on comments per video vs 13–20 Nov.
- 2026-11-22: Week 3 (English only, 16–22 Nov): 7 videos, 6,456 views on them; page total 23,949 (+8,017 this week; YouTube 12,295, Instagram 6,180, Facebook 5,474). Top 2: two flush buttons (2,334 at 72 h) and only-your-key (1,453 at ~48 h); bottom 2: cooker whistle hotter than boiling (286 at 72 h) and tap to pay (605). The top two are a visible design detail you touch every day ("two buttons", "only YOUR key") and both got a Facebook push (975, 1,065 FB views; FB is no longer always flat); the bottom two are hidden physics/electronics (pressure, NFC) with no odd detail to point at. Change: morning pitches lead with a strange visible detail of the object, not the invisible mechanism. Instagram never passed 240 views on any video since 13 Nov (hits came from IG before: 2,135, 1,252). All 19 YouTube videos are public.
- 2026-11-22: Old vs new, now with 12 new videos (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Prashant's cloned Gemini voice, illustrations, curiosity "Ever wondered why" opening, ~83 s). Median views at 24 h 808 → 1,267 (+57%, 11 videos), at 72 h 980 → 1,429 (+46%, 10 videos); average at 72 h 1,388 → 1,290 (−7%); watch % 24% → 13% (YouTube 54% → 39%), but seconds watched held or rose (Instagram 9.8 → 10.7 s, YouTube 23 → 25 s); Instagram skip 55% → 45%; shares per 1k median 0 → 0 (mean 0.44 → 1.1, all from 3 videos). Verdict on the reset: it lifted the floor (fewer flops, fewer skips), not the ceiling (best new 2,334 vs best old 3,188), and nobody shares either style.
- 2026-11-22: Inside "new", the 19 Nov package (bold pictures + why-claim title + scene-2 answer, all on the same 4 videos) is behind the 12–18 Nov illustrations: median 24 h 762 vs 1,295, shares per 1k 0 vs 1.7, Instagram seconds 11.4 → 9.3 → 7.6 → 6.9 falling video by video (scene-2 test target was 15 s+). The three changes can't be told apart. Change for Monday's slate (format, 12 videos back it): go back to the 12–18 Nov illustration style while the two text tests finish, so their verdicts aren't mixed with the pictures.
- 2026-11-22: Tests: why-claim-title and scene2-answer, 4/4 videos made, 1 at 72 h (cooker 286 vs 1,404 before), key-lock reaches 72 h tomorrow; verdict waiting, early signs negative on both (YouTube 24 h 99–425 vs 556 target; IG seconds 7.6–11.4 vs 15 s target). Quiz experiment (pop culture, from 21 Nov): too early, comments 2 and 0 so far vs 3–6 a video on YouTube 16–20 Nov.
- 2026-11-22: Why we're not breaking out (owner asked; all 19 English videos): Instagram shows every Reel to a test batch of ~100–230 people in the first hours and then stops: the Instagram count is flat after the first ~12 h for 17 of 19 videos. Only escalator (2,129 IG) and back-window lines (1,251) got pushed past it, and they are the only ones with BOTH Instagram skip ≤34% AND ~18–20 s watched, plus the most shares (8 and 3). Iron click had a 30% skip but only 7.6 s watched and stayed at 129. Since videos grew to 81–88 s none has got through (IG seconds 7–12 s). YouTube does the same: a 24–48 h bump, then flat. Shares (one of Instagram's most important reach signals) are 0 on 14 of 19. So the gate is: stop the scroll in 1 s, hold ~17 s, and give people a reason to send it.
- 2026-11-22: Owner's changes from 23 Nov (approved in chat, data above): (1) test `2026-11-23-short-share`: whole video 55–65 s, 115–135 words, quiz card 7 s, and one specific "send this to the friend who..." line after the reveal + caption line 3; (2) test `2026-11-23-trend-audio`: Instagram attaches a muted trending licensed track via the Audio API; (3) back to the 12–18 Nov illustration style (bold style dropped); (4) the 19 Nov title and scene-2 tests dropped early; (5) global audience: topics, pictures, quiz and trend check (US, UK, India) are global, India-everyday bucket retired; (6) hashtags: 5 on Instagram (#ohthatswhy + 2 topic + 2 niche discovery tags), never #viral/#fyp. Not done: tagging unrelated big accounts (spam, gets pages restricted).
- 2026-11-22: Owner: slot moves from 19:00 to 23:30 IST from 23 Nov (global page; 18:00 UTC catches the UK/Europe evening and the US daytime while India is still up). Reply runs, comment fetches and posting backups moved with it. Compare 24 h views and which platform carries them against 12–22 Nov, keeping in mind the other two tests start the same day.
- 2026-11-27: Owner: judge and tune every platform on its own (no more all-platform verdicts), keep Facebook as it is, work out how to boost YouTube; two versions per topic are fine. Per-platform numbers: YouTube median 538 views at 72 h and falling (last 5 median 428 vs 507), best at 40-50 s (650 median, 54% watched) vs 50-70 s (376, 37%); Instagram also best at 40-50 s (203 vs 120); Facebook best at 50-70 s (265 vs 228, its two hits 5,144 and 6,074). Caveat: the 40-50 s videos are also the 6-11 Nov photo + stock-voice week, so length alone isn't proven. Change: test `2026-11-27-youtube-cut` (a 30-45 s looping YouTube cut, no quiz card; IG and FB unchanged), judged on YouTube numbers only; the numbers review now gives every rule and test verdict per platform.
- 2026-11-27: Owner: use each platform's own analytics to learn WHY videos did well, and get better by changing one thing at a time with an automatic check: if it works, keep it, else roll back. Now: metrics also pull YouTube traffic sources (Shorts feed vs search), YouTube and Facebook retention curves, engaged views, Facebook replays/follows and Instagram profile visits; `factory/why.py` works out per platform which signal tracks reach, why each hit worked and what to try; every change is a test in `data/tests.json` with a switch, judged per platform against that platform's own last 7 videos (x1.10 views or better with hold no more than 15% worse = keep; 3 videos at 24 h under 60% = early stop) and kept or rolled back automatically by `factory/experiments.py`. First per-platform reads (22 videos): Facebook reach follows seconds watched (rho +0.56; every FB hit held 7.7 s+, typical 5.3 s; the two 5,000+ hits held ~12 s and debunk a belief about something people own). Instagram follows seconds watched (+0.45), likes (+0.44) and shares (+0.42); both IG breakouts had skip <=34% and 18-20 s watched, and opened by talking to the viewer about something they do or have seen. YouTube: no signal tracks reach strongly yet; its 1,000+ hits are plain searchable question titles about objects people own; traffic-source data will tell feed vs search.
- 2026-11-28: Prashant: the receipt video "ended abruptly". Cause: the full video stopped 0.3 s after "Comment your guess" (the quiz line took ~10 s to read, so the 7 s card minimum added no hold), and the YouTube cut ended mid-sentence by design ("...that's why, when you"). Fix: the render always holds the quiz card 3 s after the last word and every other ending 1.5 s, the audio check refuses any video that stops within 1 s of its last word, and the YouTube cut's last line must be a complete sentence (no more half-sentence loops).
- 2026-11-28: Prashant: "Instagram videos have gone for a toss, no likes, no new followers, do something". Instagram's three best videos all came before 13 Nov (2,135 / 1,253 / 602 views); since the quiz started on 13 Nov ("Comment A or B, first 3 right get a shoutout" in the video and caption) 0 of 14 passed 240 views, even with hit-level hold (fog lights 21 s watched, 29% skip, 169 views; two flush buttons 22 s, 171). Meta's engagement-bait rules demote posts that ask for specific comments or reward them; Facebook still pushes ours, so it isn't the content. Change: test `2026-11-28-ig-no-quiz`: Instagram posts the short cut with a quiz-free caption; Facebook keeps the full video with the quiz. Judged on Instagram numbers only, rolled back automatically if it doesn't beat the last 7.
- 2026-11-29: Week 4 (English only, 23–28 Nov; tonight's video not out yet): 6 videos, 17,140 views on them; page total 42,070 (+18,121 this week; YouTube 16,143, Instagram 8,011, Facebook 17,916). Top 2: toothpaste square (7,156 at 72 h, 6,111 of it Facebook) and fog lights (5,349, 5,144 Facebook); bottom 2: QR squares (430 at 72 h, 50% IG skip) and bottle feet (794 at ~20 h, too early). The top two share a Facebook push with ~12 s watched there (typical 5.3 s) and a debunked belief about an object people own, yet did almost nothing on YouTube (36, 926) or Instagram (169, 119). QR is a hidden digital mechanism with no odd thing to point at, like last week's bottom two. Change: none beyond last week's (lead with a strange visible detail). All 25 YouTube videos are public. Data gap: Facebook shares read 0 on every video (16,000+ views), so shares per 1k means YouTube + Instagram only.
- 2026-11-29: Per platform. YouTube: last 5 median 589 vs 354 for the 7 before; its hits are plain searchable question titles about objects people own, and reach follows the Shorts-feed share (+0.55) and engaged views (+0.59); early YouTube cut is promising (receipt 988 at 24 h vs 347 median for new videos). Learning: the feed's first seconds decide YouTube, keep the cut running to 5. Instagram: receipt (1,122) is the first Reel past 240 views since 12 Nov, with 31.9% skip but only 10 s watched and the quiz still on; every IG breakout so far had skip ≤34%. Learning: skip in the first 3 s is the gate on Instagram, so stopping the scroll matters more than how long people stay, and the quiz alone does not explain the slump. Facebook: both 5,000+ hits held ~12 s and bust a belief about something people own. Learning: seconds watched is the Facebook lever; wait for the wrong-belief caption test.
- 2026-11-29: Old vs new, per platform this time (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Prashant's cloned Gemini voice, illustrations, curiosity "Ever wondered why" opening, ~66 s, 18 videos). All platforms together the new style looks ahead (median 24 h 808 → 1,031, 72 h 980 → 1,404), but that is all Facebook (16,326 of the new videos' 31,895 views; old-week Facebook reads were partly missing). On YouTube new is BEHIND: 24 h 535 → 347 (−35%), 72 h 654 → 431 (−34%), watch 54% → 35%. On Instagram also behind: 24 h 163 → 130, 72 h 203 → 125 (−39%), watch 23% → 15%. Seconds watched flat (IG 9.7 → 10.2 s, YouTube 23 → 24.5 s), IG skip better (55% → 41%), shares per 1k (YouTube + IG) 0.98 → 0.38, likes per 1k 12.3 → 7.8. Verdict: the reset won Facebook and lost YouTube and Instagram; it is mixed with longer videos (+25 s), the quiz (13 Nov) and the slot move (23 Nov), so voice or pictures alone are not proven. Format recommendation for the slate (25 videos back it): the short 40–50 s length is the old week's clearest edge on YouTube and Instagram, which the YouTube cut and Instagram cut tests already check; don't change voice or pictures until those two verdicts are in.
- 2026-11-29: Tests. why-claim-title and scene2-answer: rolled back on all three platforms (72 h views vs before: YouTube 0.58x, Instagram 0.75x, Facebook 0.86x). short-share: 6 made, 3 at 72 h; Instagram 120 vs 129 views, 9.6 vs 11 s (flat); Facebook 5,144 vs 208 (two hits); waiting. trend-audio (IG): 120 vs 129, waiting. youtube-cut: 2 made, receipt 1,004 YouTube vs 349 before, waiting. ig-no-quiz: 1 made (bottle, 131 IG at ~20 h, 13 s watched, 34% skip vs 9.3 s / 38%), waiting. fb-wrong-belief: 1 made (bottle, 210 FB, 4 s vs 5.4 s), waiting. Problem: 3 tests run on Instagram at once (short-share, trend-audio, ig-no-quiz; max is 2), so the Instagram verdicts will be mixed.
- 2026-12-06: Rolled back `2026-11-27-youtube-cut` (YouTube views x2.11 vs before, but untouched platforms rose x4.37 in the same days and watch/skip got worse). YouTube gets the full video again. The short cut keeps being made only for Instagram while `2026-11-28-ig-no-quiz` runs (render fixed so turning the YouTube cut off no longer stops the Instagram cut).
- 2026-12-06: Rolled back `2026-11-28-fb-wrong-belief` (Facebook views x0.87 vs before, watch/skip worse). Facebook caption line 1 stays the hook question ('Caption (IG/FB)' row); no wrong-belief opener in the Facebook caption.
- 2026-12-06: Week 5 (English only, 30 Nov–5 Dec; no video on 29 Nov, tonight's sink-bend not out yet): 6 videos, 8,375 views on them; page total 50,792 (+8,722 this week; YouTube 19,696, Instagram 11,910, Facebook 19,186). Top 2: tape tip (1,829 at 72 h; YouTube 1,222, IG 16 s watched, 31% skip) and foil shiny side (1,583; IG 1,213, 16.5 s, 32% skip); bumpy tiles is on track to join them (1,781 at ~20 h, IG 1,125, 32% skip). Bottom 2: keypads flipped (497 at ~44 h, IG 38% skip, Facebook stuck at 1 view) and AC clears fog (1,289, IG 121, 40% skip). Top and bottom are all visible everyday objects, so the topic rule held; what split them is the first 3 s on Instagram: every video with IG skip ≤32% passed ~950 IG views this week (bridge, foil, tiles) except tape (358), every one at 38%+ stayed ~120. Change: none to topics; judge each opener by IG skip first. All 31 YouTube videos are public.
- 2026-12-06: Per platform. Instagram is UP (last 5 median 358 vs 132; 3 of 7 Reels since the quiz-free short cut started on 28 Nov passed 950 vs 1 of 15 from 13–27 Nov). Learning: the quiz/long-cut slump was real, and with the same voice and pictures the Reel breaks out once skip is ≤32%. YouTube is DOWN (last 5 median 372 vs 589); its two good ones this week (tape 1,222, AC 836) had 17–32 s watched while foil (135) and bridge (230) died in the feed; reach still follows the Shorts-feed share (+0.52) and engaged views (+0.46). Learning: YouTube is the weak platform now; with the YouTube cut rolled back today, watch whether the full video recovers it before trying anything else. Facebook flat at ~215–330 a video (no hit this week); seconds watched is still its lever (+0.60), but keypads got 1 view in 44 h and cooker whistle 3 in total, which is a posting/distribution fault, not a content result. Change: check the keypad Facebook post (published? restricted?) before Monday's posting.
- 2026-12-06: Old vs new (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Prashant's cloned Gemini voice, illustrations, "Ever wondered why" curiosity opening, ~64 s, 24 videos). Per video, all platforms: median views at 24 h 808 → 1,265 (+57%), at 72 h 980 → 1,397 (+43%; 23 new at 72 h), average at 72 h 1,388 → 1,683 (+21%); watch % 23% → 17% (YouTube 54% → 37%, IG 23% → 17%, FB 14% → 7%) while seconds watched held (IG 9.7 → 11.1 s, YouTube 23 → 23.5 s) on 23 s longer videos; IG skip 55% → 38%; shares per 1k median 0 → 0 (mean 0.44 → 0.53; Facebook shares still unreadable). Per platform the median is still lower: YouTube 24 h 535 → 367, 72 h 654 → 548 (−16%, was −34% last week); Instagram 24 h 202 → 132, 72 h 203 → 133; Facebook 243 → 219, 239 → 230 (flat). Both are true because new videos break out on ONE platform more often (15 of 24 have a platform at 900+ views vs 3 of 7 old) while the typical per-platform video is smaller. Verdict: keep the new voice and pictures (Instagram's recovery this week happened with them); the old week's remaining edge is length on YouTube, mixed with the quiz and the slot move.
- 2026-12-06: Tests. youtube-cut and fb-wrong-belief rolled back today (applied automatically, see the two lines above). ig-no-quiz (Instagram): 7 made, 4 at 72 h, Instagram 542 vs 129 views, 13 vs 9.1 s, 33% vs 36% skip: waiting for the 5th, on course for keep. you-moment-opener (Instagram + Facebook): 5 made, 2 at 72 h, Instagram 667 vs 132, 14 vs 10 s, skip 36% vs 34%; Facebook 284 vs 258, 7.7 vs 5.3 s: waiting. Problem: both Instagram tests have run on the same Reels since 1 Dec, so their Instagram verdicts can't be told apart. Format recommendation (31 videos back it): keep voice and pictures, keep the Instagram short cut if ig-no-quiz confirms, and for YouTube try the 40–50 s length band next (650 median views and 42% watched vs 590/39% at 50–70 s) as its own test once the full-video return has 5 videos.
- 2026-12-13: Week 6 (English only, 6–12 Dec; tonight's side mirror not out yet): 7 videos, 7,037 views on them; page total 57,905 (+7,113 this week; YouTube 21,940, Instagram 15,156, Facebook 20,809). Top 2: can lid (1,611 at 72 h, 1,319 of it Instagram) and charger lump (1,609 at ~20 h, Instagram 1,253); plug pin is close (1,242 at ~44 h, YouTube 785). Bottom 2: fridge hole (587) and fairy lights (612). The top two are format v2 (question as the first sentence, 3D-render pictures, 35–41 s) with Instagram skip 32–34% and ~15 s watched; the bottom two are the last v1 videos (62–65 s, illustrations, set-up before the question). But v2 is not a sure thing: candle smoke (v2) made 627 with 47% IG skip, and fairy lights had 29% skip and 15 s on Instagram yet stayed at 122, so skip and hold are needed but not enough. All YouTube videos are public. Change: none while format v2 finishes its 7 videos.
- 2026-12-13: Per platform. Instagram: v2 Reels median 704 views at 24 h vs 131 for the 27 illustration videos; 2 of 4 passed 1,250, both with skip ≤34%. Learning: the question-first opening clears Instagram's first-3-second gate more often. YouTube: its worst week; the two Instagram hits got 59 (can, at 72 h) and 14 (lump, at 20 h) YouTube views although 96% of views came from the Shorts feed, so the feed tried them and dropped them; v2 YouTube median 157 at 24 h vs 361 for illustration videos, with plug pin (785, 26 likes) the exception. Learning: on YouTube v2 is behind so far; two more YouTube flops at 24 h trigger the test's early stop there. Facebook: flat at 118–342 a video, no hit; v2 seconds watched 2.9–7.9 s (typical 5.3 s). Learning: shorter videos haven't changed Facebook either way; no change.
- 2026-12-13: Old vs new (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Gemini voice, illustrations then 3D renders from 9 Dec, "Ever wondered why" then question-first openings, ~64 s, 31 videos). All platforms per video: median views at 24 h 808 → 1,146 (+42%), at 72 h 980 → 1,263 (+29%); watch % 23% → 18% (YouTube 54% → 36%) with seconds watched flat (YouTube 23 → 23 s, Instagram 9.7 → 11.2 s); IG skip 55% → 37%; shares per 1k median 0 → 0 (mean 0.4 → 0.4), likes per 1k 12.3 → 8.6. Per platform the typical video is smaller: YouTube 24 h 535 → 344 (−36%), 72 h 654 → 371 (−43%); Instagram 24 h 183 → 132, 72 h 203 → 132; Facebook 224 → 215 (flat). The new style wins only through single-platform breakouts (Facebook in November, Instagram in December). Inside "new", v2 (4 videos, 39 s) is back near the old length and has the best Instagram numbers yet, but YouTube still hasn't recovered to the old week's level, so the old week's YouTube edge looks like voice or photos plus short length, not length alone. Nobody shares either style.
- 2026-12-13: Tests. format-v2 (all platforms): 4 of 7 made, 1 at 72 h; YouTube 60 vs 371, Instagram 1,319 vs 132, Facebook 233 vs 211 (72 h, test vs before): waiting. Closed this week, applied automatically: ig-no-quiz kept (7 Dec), you-moment-opener kept (9 Dec), closeup-hand-frame dropped (9 Dec, 2 videos, 592 vs 1,397) to make room for v2. No format recommendation this week: v2 has only 4 videos (7+ needed) and changes length, voice, pictures and opening at once.
- 2026-12-17 (Prashant): Pictures dropped. Every scene is now code-drawn motion graphics on anims/kit.js (camera moves, depth, glow, kinetic labels); no Gemini pictures, no picture spend. First one: side mirror (anims/side-mirror-v2.html). Gemini credits are only for the voice now.
- 2026-12-17 (Prashant): FORMAT v3. Hook-first (render-checked: <=14 words, 'you/your', a gap), every scene a code-drawn motion-graphics animation on anims/kit.js (checked by tools/anim_qc.py + a fresh-eyes review), Gemini pictures only as a last resort (max 1), music composed per video and sound-effect kit rotating daily, every video closes with a friendly like/share/subscribe on anims/cta.html. Process: prompts/script.md.
- 2026-12-17 (Prashant): MUSIC REMOVED ('so so bad'). Sound is voice + sound effects only; reveal/hit/rise are families of different designs that rotate daily (factory/sfx.py). No <short pause> tags in scripts.
- 2026-12-20: Week 7 (English only, 13–20 Dec; no videos 13–16 Dec while v3 was built, tonight's indicator tick not out yet): 3 videos, 6,024 views on them; page total 64,272 (+6,367 this week; YouTube 23,789, Instagram 18,842, Facebook 21,641). Top 2: steering lock (2,248 at ~20 h; Instagram 1,330 with 22 s watched and 31% skip, our best Instagram hold yet) and side mirror (2,112 at 72 h; Instagram 1,167, YouTube 714). Bottom: microwave plate (1,664 at ~44 h; YouTube only 290, Facebook 1.5 s watched). All three are format v3 (hook-first, code-drawn motion graphics, 40–46 s) and all three cleared Instagram's first gate (skip 31–37%, 14–22 s watched), but every one went flat there at ~1,100–1,330 within 24 h, and shares stay at 0–1 a video. All YouTube videos are public. No test is running (format-v2 rolled back 14 Dec, YouTube 24 h at 0.42x); v3 is Prashant's change, not a tracked test, and has 3 videos (7 needed for a format call). Change: none to the format; keep v3 and judge it at 7 videos.
- 2026-12-20: Per platform. YouTube: v3 median 617 views at 24 h vs 344 for the new-style videos before it, the first style since 12 Nov to beat the old week (535); side mirror held 15 s with 102% retention at 10 s and 99% of views from the Shorts feed. Learning: short (40–46 s) plus motion graphics is bringing YouTube back; microwave (290) shows a 'dare' opener ('Why does it spin?') is weaker there than a 'your'-thing claim. Instagram: 3 of 3 v3 Reels past 1,100 views at 24 h (v1 illustration median 132), none past 1,330. Learning: the opening and hold now pass the test batch every time; the next ceiling is sends (0–1 per Reel), so the share line is the lever to work on. Facebook: flat 224–239 a video, seconds watched 1.5–15.5 s; its only hits ever were 55–65 s belief-busters. Learning: motion graphics haven't moved Facebook either way; no change.
- 2026-12-20: Old vs new (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Gemini cloned voice, illustrations then 3D renders then motion graphics, "Ever wondered why"/question-first then hook-first openings, 34 videos). All platforms per video: median views at 24 h 808 → 1,265 (+57%), at 72 h 980 → 1,397 (+43%); watch % 23% → 19%; shares per 1k median 0 → 0 (mean, YouTube + Instagram, 0.44 → 0.40). Per platform the typical new video is still smaller: YouTube 24 h 535 → 353, 72 h 654 → 404, watch 54% → 38%; Instagram 24 h 183 → 141, 72 h 203 → 133, watch 23% → 19%; Facebook flat (224 → 224, 228 → 222; watch 13.5% → 8.4%). By picture style inside new: illustration (23) YouTube 72 h 446 / Instagram 132; illustration-bold (4) 296 / 119; 3D render (4) 188 / 707; motion graphics (3) YouTube 24 h 617 / Instagram 1,164. Verdict: the Nov reset (voice + illustrations + 60–88 s) lost YouTube and Instagram and only won through Facebook one-offs; the recovery came when videos went back to ~40 s with a hook-first opening, and motion graphics is the first new style ahead of the old week on both YouTube and Instagram at 24 h. Small sample (3 videos), so re-check at 7. Nobody shares either style.
- 2026-12-27: Week 8 (English only, 20–26 Dec; tonight's rear door not out yet): 7 videos, 10,762 views on them; page total 75,231 (+10,959 this week; YouTube 28,001, Instagram 23,159, Facebook 24,071). Top 2: coffee lid (2,991 at ~20 h: YouTube 810, Instagram 1,130 with 28% skip and 17.5 s watched, Facebook 1,051 with ~13 s watched, the first Facebook push since 25 Nov) and indicator tick (2,310 at 72 h; Instagram 1,271, 31% skip, 16 s). Bottom 2: fuse box (576; Instagram 50% skip, 5.9 s) and toaster lever (965; Instagram 30% skip but 13.7 s, stuck at 326). The top two are a small odd thing on an object in your hand or car with a 'your' or contradiction opener; the bottom two are a box you rarely open ('a trap') and a lever whose opener didn't hold past 14 s. Fridge magnet's Instagram post reached only 18 people in 44 h (a normal Reel gets 100–230 in the first hours) while YouTube gave it 793: a distribution fault, not a content result. All YouTube videos are public. Change: check the fridge-magnet Instagram post (restricted? flagged?) before Monday's posting; topics stay visible objects you touch.
- 2026-12-27: Per platform. YouTube: v3 24 h median 607 (10 videos) vs 361 for all Gemini-voice videos before, but this week split by opener: contradiction/stakes/impossible-claim got 596–810 at 24 h, the two 'dare' openers so far ('NO BATTERY?', 'WHY DOES IT SPIN?') got 277–303 on YouTube while both were Instagram hits; seconds watched 15–20 s vs 21 typical. Learning: on YouTube a bare 'dare' question is weak; lead with a 'your'-thing claim (2 videos, watch it, not a rule yet). Instagram: 4 of the first 4 v3 Reels passed 1,100, only 2 of the 6 since (last 5 median 232 vs 1,167); the hits kept skip ≤35% AND 14–18 s watched, toaster had 30% skip but 13.7 s and stalled. Sends: 1 in the whole week. Learning: the gate is both numbers (skip ≤32% and 15 s+), and the ceiling is still ~1,100–1,330 without sends. Facebook: flat 211–239 except coffee lid (1,051 at 20 h, ~13 s watched vs ~3–6 s for the rest). Learning: seconds watched is still Facebook's lever, and motion graphics can clear it when the opener holds.
- 2026-12-27: Old vs new (before 12 Nov: Kokoro voice, photos, myth/question hooks, ~41 s, 7 videos; from 12 Nov: Gemini cloned voice, illustrations then bold/3D/motion graphics, 'Ever wondered why' then question-first then hook-first openers, 41 videos). All platforms per video: median views at 24 h 808 → 1,263 (+56%), at 72 h 980 → 1,377 (+41%), average 72 h 1,388 → 1,542 (+11%); watch % 23% → 20%; shares per 1k (YouTube + Instagram) median 0 → 0, pooled 1.2 → 0.4 (10 shares on 7 old videos vs 16 on 41 new; Facebook shares unreadable). Per platform: YouTube 24 h 535 → 361, 72 h 654 → 400, watch 54% → 39%, 23 → 20 s; Instagram 24 h 183 → 154, 72 h 203 → 158, skip 55% → 35%, 9.7 → 12.7 s; Facebook 72 h 228 → 227, watch 13.5% → 8.6%. The Nov package itself (Gemini voice + illustrations + 'Ever wondered why', 23 videos): YouTube 72 h 446, Instagram 132, watch 18%, i.e. behind the old week on both. Current motion graphics (same voice, 10 videos): all platforms 24 h 1,692 / 72 h 1,675, Instagram 72 h 1,152 (x5.7 the old week), YouTube 24 h 607 / 72 h 509 (still under 654), watch 32% (YouTube 40% vs 54%). Verdict: the illustration + 'Ever wondered why' reset lost YouTube and Instagram and only won through Facebook one-offs; motion graphics fixed Instagram; YouTube is the one platform still behind the old week, and the Gemini voice is the one thing every new video shares (mixed with the 23:30 slot and longer early scripts), so it is the next suspect there.
- 2026-12-27: Tests: none running (last closed: format-v2 rolled back 14 Dec; data/tests.json has no running test). Format call (v3 now 10 videos, 7+ needed): keep v3 (hook-first, code-drawn motion graphics, 40–49 s): best all-platform 24 h median of any style (1,692 vs 1,263 illustration, 808 old). Recommendation for Prashant's slate: a YouTube-only voice test (old-week-style brisk read vs current Gemini read on the same video) as the one next test, since voice is the only old-week difference left untested on YouTube. Not changed without his yes.
