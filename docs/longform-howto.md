# How to write a long story video (for agy and Claude)

Read `docs/longform-style.md` first: it is the style to match (studied from Crayon Capital). This file is the
format. A finished story is two things in `public/stories/<slug>/`:
- `story.json`: the script, the cast and the shots;
- `bg/*.svg`: the background drawings.

`python tools/story.py voice <slug>` checks it, voices it and prints the length.
`python tools/story.py still <slug> <second>` renders one frame as a PNG to look at.
`python tools/story.py render <slug>` makes the video.

## The script (most important)

- **8-10 minutes for now**, about 150 words a minute: **1,200-1,500 spoken words**.
- **Facts:** only from sources you read (search the web). Keep the numbers and years exact. Never invent a
  quote and put it in a real person's mouth as if they said it.
  - Dialogue scenes may dramatise a real moment ("Jensen pitches the idea"), but the facts inside them must be
    true.
  - Famous real quotes go in as quotes.
  - List your sources in `story.json` under `"sources"`.
- **Structure:**
  1. **Cold open (20-30 s):** "This [humble description] built a $[X] empire from [a humble place]..." with
     the most shocking number, what it took over, and the threat that came next.
  2. **The start:** "[Place], [year]." Then the person's childhood or origin as scenes.
  3. **5-7 chapters.** Each is one gamble, crisis or turning point and opens with a `card` shot.
  4. **A mid-video beat around minute 4:** a short, joking "subscribe" moment inside the story, one line.
  5. **The ending:** today's number, a callback to the opening detail, the person's real famous quote,
     then "This isn't the end of the story." Last shot: a `card` with the TechWhyz sign-off.
- **Tone:** a warm storyteller with dry humour every 20-30 seconds.
  - Understatement and sarcasm ("a level of obsession that was, frankly, a little alarming").
  - Short punches on big beats ("Two years. Every dollar.").
  - Write everything fresh. Never copy lines from the example videos.
- **About 40% dialogue:** the real people talk in short, natural lines (3-15 words) with funny reactions from
  the others.
- **Write numbers as words** for the voice: "nineteen ninety three", "five trillion dollars".

## story.json

```json
{
  "title": "How Nvidia Went From a Denny's Booth to $5 Trillion",
  "narrator": "af_heart",
  "sources": ["https://...", "https://..."],
  "cast": {
    "jensen": {"name": "Jensen Huang", "voice": "am_fenrir",
               "look": {"hair": "side", "glasses": true, "outfit": "leather", "skin": "#efcfa6"}}
  },
  "shots": [ ... ]
}
```

**Voices:**
- **Narrator: always `af_heart`**, the Shorts voice. Characters: the Microsoft neural voices (free, online):
  - US male: `en-US-BrianMultilingualNeural en-US-AndrewNeural en-US-GuyNeural en-US-RogerNeural
    en-US-ChristopherNeural en-US-EricNeural en-US-SteffanNeural`
  - other male: `en-GB-OliverNeural en-AU-WilliamMultilingualNeural en-IE-ConnorNeural en-CA-LiamNeural`
  - Keep the natural pitch. Only a kid may be raised a little (`|+6Hz` after the name).
- Kokoro voices run locally (a fallback):
  - US male: `am_michael am_fenrir am_onyx am_adam am_echo am_eric am_liam am_puck`
  - UK male: `bm_george bm_lewis bm_daniel bm_fable`
  - US female: `af_heart af_bella af_nicole af_sarah af_sky af_nova af_alloy af_aoede af_jessica af_kore af_river`
  - UK female: `bf_emma bf_isabella bf_alice bf_lily`
- Give each person a different voice from the narrator's.

**Character looks (`look`):**
- `skin`: a colour.
- `hair`: `none short side curly bald long bun swoop spiky buzz`, with `hairColor`.
- `glasses`: true/false.
- `beard`: `none stubble full moustache`, with `beardColor`.
- `outfit`: `shirt suit leather hoodie apron dress turtleneck lab`, with `color` (and `tie` for suit).
- `hat`: `none cap hardhat grad`, with `hatColor`.
- `height`: 1 for adults, 0.7 for children.
- `width`: 0.9-1.2.
- Make each real person recognisable by one or two features. A shot can override the look, for example a
  child version.

**Shots.** Each shot has `lines`, a list of `{"who": "narrator" | <cast id>, "text": "..."}`. A line can
also carry `"set": {"<cast id>": {"pose": ..., "face": ..., "stress": true, "look2": -1, "x": 900}}` to change
a character from that line on (`x` makes them walk there).
- Poses: `idle point wave shrug think cross hold hips up facepalm present`.
- Faces: `neutral happy worried angry shock smug sad determined`.
- **Actions** (`"action"`, looping): `eat drink wash type write walk cheer nod phone clap count`.
- **Props** (`"prop"`, in the hands): `burger plate mug phone paper money fries chip pen trophy`.
  - Eating holds a burger to the mouth with bites and chewing.
  - Washing scrubs a plate with soap bubbles.
  - Walking moves the legs. Use it together with `"x"` to walk somewhere.
  - Set `"action": "none"` when someone starts talking with their hands (pointing, shrugging).

1. **`scene`**: `"bg": "<name>"` (file `bg/<name>.svg`) and an optional `"overlay": "<name>"` drawn in front
   of the characters (a table, a counter, a car door).
   - `"chars"`: `[{"id", "x", "y", "scale", "flip", "sit", "back", "pose", "face"}]`. Feet sit at (x, y) on the
     1920x1080 stage, usually y = 900-980, and `scale` 1 means about 470 px tall.
   - `flip: true` makes a character face left (use it for the person on the right in a conversation).
   - The camera cuts by itself on every line: a close-up on whoever speaks, wide or medium for the narrator.
   - Keep 1-4 lines per scene shot, then start a new shot (a new place, or the same place with a different
     background or overlay), so the picture changes every 3-8 seconds.
2. **`card`**: `"text"` in white handwriting on black. Use it for chapter titles and 1-3 punchline fragments
   per chapter. Lines are optional (the narrator can read it).
3. **`number`**: `"label"`, `"value"` (a number), `"prefix"` ("$") and `"suffix"`, plus an optional `"sub"`.
   Pick the `"style"` that fits the number, and never the same style twice in a row (without a style,
   story.py rotates odometer, gauge, coins, bars, stamp). `"color"`: amber blue coral violet teal green red.
   - `odometer` rolling digits (a record, a count); `stamp` slammed in (a shocking total);
     `coins` stacks of gold (money); `bars` rising bars;
   - `gauge` a dial with `"max"` (a share of a limit, a fear index, qubits needed);
   - `clock` a sweeping clock with `"max"` (default 60): minutes, hours, years;
   - `line` a chart from `"points": [...]` with `"pointLabels"` (a price over time; it turns red when falling);
   - `compare` bars from `"compare": [{"label", "value"}, ...]` (two or more things side by side);
   - `dots` `"value"` lit out of `"of"` dots ("one in three").
4. **`headline`**: `"paper"`, `"date"`, `"text"`, `"sub"`. A newspaper front page.
5. **`logos`**: the real companies, as logos on white cards: `"logos": ["anthropic", "openai"]`, optional
   `"join"` ("+", "vs", "->"), `"text"` above and `"sub"` below. Up to 8 logos wrap into two rows.
   **Whenever the story names a company or agency, show its logo** (a `logos` shot, or inside a scene with
   `"logos": [{"name": "nsa", "x": 1500, "y": 300, "w": 300}]`, e.g. on a wall, a screen or a badge).
   Get each logo once with `python tools/story.py logo <name> "<company>"` (Wikimedia Commons; pass an exact
   `"File:... .svg"` title if the search picks the wrong file) and look at it in a still.
6. **`quote`**: a quote card: `"logo"`, `"who"`, `"text"` (the exact words from the source), `"source"`.
   Use it for what a company, agency or person actually said.
7. **`diagram`**: an animated explanation of the real mechanism, `"type"`:
   `multiply` (`"a"`, `"b"`: multiplying primes is instant, factoring back is guessing; RSA),
   `curve` (the elliptic curve y² = x³ + 7 with real point-addition hops; Bitcoin keys),
   `lattice` (a grid of dots, a secret dot nudged off it), `lattice3d` (the same in many dimensions),
   `keys` (private key -> one-way math -> public key, and no way back). `"labels"` replaces any caption.
   Give a diagram `"min"` seconds and let the narrator walk through it step by step.

**Explain the actual thing (the owner's rule, 2026-12-20).** When the story is about a technology, the
viewer must come away understanding how it works: show the real mechanism, step by step, while the
narrator explains it in plain words. A video about encryption shows the primes being multiplied and the
curve being hopped along; it says which lock is used where (RSA and primes: much of the web's padlock;
elliptic curves: Bitcoin and Ethereum wallets and many websites and apps; lattices: the new post-quantum
locks). When no `diagram` type fits, draw the mechanism as an animated `bg` SVG (SMIL) of its own: the
parts, the flow, the before and after. Characters react and joke around the explanation, but never
replace it.
- **Room sounds only where the place's sound is part of the moment:** `"amb": "kitchen | crowd | street | lab"`.
  Examples: the dish-washing kitchen, a cheering crowd, a busy street the character walks down. Never put one
  under people talking at a table or in an office (the owner heard it as road noise in a restaurant). Quiet
  scenes rely on music plus sound effects on actions (clink, typing, paper).
- Any shot can add `"sfx": [{"name": "whoosh|impact|pop|paper|typing|riser|glitch|sub|swish1|clink|plate|clang", "line": 0}]`.
- Aim for **90-140 shots** in 9-13 minutes. Scenes should be about 55% of them, then diagrams, logos,
  quotes, numbers, headlines and cards.

## The quality bar (the owner checks every video against the examples)

- **Show the action the sentence describes, never people just standing.**
  - "He washed dishes at Denny's": the boy at a sink in a restaurant kitchen, scrubbing a plate, with
    kitchen sounds.
  - "They planned it over burgers": all three sitting together in one booth, eating, then talking.
  - Pick the action and prop for every character in every scene.
- **Sound fills every second:** music underneath, sound effects on actions (plates, clinks, paper, impacts),
  and a room sound only where it belongs (see above). There is never dead air.
- **Voices:** the narrator is the channel voice, the same one as the Shorts: `"narrator": "af_heart"` (the
  owner's choice, 2026-12-27; the old pitched-down Brian voice sounded bad). Characters use Microsoft neural
  voices at their natural pitch: never lower a voice with `|-10Hz`, it sounds artificial. No character uses
  `af_heart`.
- **Look:** like the examples: muted colours (greys, blue-greys, wood browns; the renderer mutes the drawings),
  big round heads on egg-shaped bodies, thick dark outlines, rooms seen from a corner with real furniture.
- **Every place is its own detailed drawing,** with an overlay when people sit or stand behind something
  (a table, a sink, a desk, a counter). Put the overlay's top edge low enough that hands and props stay
  visible.
- **New pictures every 3-8 seconds.**

## Background drawings (bg/<name>.svg)

**The file:**
- It holds the *inner* markup of a 1920x1080 SVG: no `<svg>` tag, just shapes, starting with `<defs>` if
  needed.
- Give `defs` ids a unique prefix per file (`dnWall`, `ofSky`), because all drawings share one page.
- Look at `public/stories/test-nvidia/bg/kitchen.svg` + `sink.svg`, `dennys.svg` + `dennys_table.svg` and
  `office.svg` as the standard.

**How it should look:**
- Flat colours with **thick dark outlines** (`stroke="#2a2622"`, 6-7 px) and soft, muted, real colours.
- One darker shade side on big shapes (`fill="#000" opacity="0.1"`).
- **Detailed and specific:** the real place with real labels. A Denny's has a booth and a sign; the Sega
  office in Tokyo has a Sega logo and a city view; the Stanford arch says Stanford.
- Leave the **floor band (y 760-1080) and the middle (x 300-1620, y 380-760) clear enough** for characters
  to stand in front.
- **Something always moves (SMIL):** a flickering sign, steam, a ticking clock, drifting clouds, a blinking
  LED, a chart drawing itself (`<animate>`, `<animateTransform>`, `begin` in seconds from the shot start).
- Text in drawings uses `font-family="Kalam, cursive"`.
- **Reuse drawings:** one office for many shots is fine. Most stories need 15-25 backgrounds. Make some
  close-up props (a chip on a desk, an email on a monitor, a contract) as full-frame backgrounds, and some
  metaphor scenes (a chessboard, a storm, a rocket).
- **Never draw a real company's logo as an exact copy:** a simple stylised name in our own font is fine.

## Check before you finish

1. `python tools/story.py voice <slug>`: it must print 8-10 minutes and must not fail.
2. `python tools/story.py still <slug> <s>` at 5-6 moments, including two dialogue moments, and look at the
   PNGs. Check that:
   - text is not cut off;
   - characters are not hidden behind the drawing;
   - nothing is empty.

## Humour and irony in the dialogue (every video)

- Every character exchange has a joke or an irony, built from the real facts: the guard who breaks the
  building, the recovery keys stored on the crashed server, the apology gift card blocked by fraud protection.
- Shapes that work: the deadpan one-word answer ("And the server?" "Blue."), the "So the thing that... is
  the thing that..." paradox, the overconfident line before the disaster ("What's the worst that could
  happen?"), and a callback near the end that pays off an early line.
- Jokes stay inside the facts: they never invent quotes for real people beyond their known stance.
- About one funny line every 20-30 seconds; the narrator stays simple and warm, the characters carry the jokes.

## Characters never stand still

The renderer animates this automatically (src/story/Character.tsx): breathing, blinks and double blinks,
weight shifts, upper-body lean, head tilts, glances, listener nods and hand beats on words while talking.
Still give each line a `set` with a new pose or face, and give listeners an action (eat, type, nod) when
the scene has one.

## Character-driven storytelling (the approved standard, 2026-12-19)

The approved reference is `public/stories/crowdstrike-outage` (read its story.json before writing). The
story is told **through characters, not by the narrator**:
- **Follow 2-3 characters through the whole video**: an everyday person who lives through the event (Sam,
  the IT guy woken at 1 a.m.; Maya, stuck at the airport), the real person at the centre (George Kurtz),
  and, when the topic is technical, a personified thing that acts out how it works (the guard in the basement).
  Everyday people are invented and named; real people are drawn as our own cartoons.
- **Scenes are conversations**: most shots have two characters talking to each other, 3-6 short lines, each
  line with its own `set` (pose and face). The narrator only links scenes, gives dates and numbers, and
  explains in one or two sentences what the characters are about to show.
- **The technical explanation is acted out** (the guard counting boxes, finding box twenty one missing).
- **Every exchange has a joke or irony from the real facts** (see "Humour and irony" above).
- **Come back to the opening at the end**: the last scene mirrors the first (Sam's phone rings at 1 a.m. again).
- 60-90 shots, 1,300-2,100 words, 8-13 minutes. Background drawings are new for each story, plus at least
  one home or everyday place for the main character.

## Holding viewers for 8 minutes (structure learned from a data explainer the owner shared, 2026-12-26)

Use the structure, never its words, drawings or look.

- **Open on a contrast, not an introduction**: two things that look the same with wildly different results,
  the numbers on screen, then "why?" within about 15 seconds.
- **Promise a number, hide the answer**: show the key figure early with its cause covered up, and reveal it
  in the first chapter. Tease one later chapter too, with a real reason to stay for it.
- **3-6 numbered chapters**, each with a short title card and a thin progress bar that names all of them, so
  viewers see how far they are and what is still coming.
- **One idea on screen at a time**: the picture builds up piece by piece on the spoken word (a label, then a
  number, then a stamp or a strike-through), so something changes every 2-3 seconds.
- **Show the evidence as a picture**: one dot per item, bars against a "normal" line, before/after tables. Every
  number comes from a source, and estimates stay estimates.
- **Test common beliefs one by one** and visibly cross each one out.
- **End with something to do or decide**, then one specific question for the comments.

## Made for the big screen (from two interviews with YouTube's CEO, 2026-12-27)

People watch about a billion hours of YouTube a day on TVs, so make every long video work on a big screen too.

- **One person carries the film.** The viewer knows by 0:30 who they are, what they want and what they could
  lose, and every chapter changes that person's situation. Facts arrive because the person needs them.
- **Readable from the sofa and on a phone**: one main thing on screen, large words, nothing important in the
  outer 5% of the frame, and no text over a logo or other text.
- **Each chapter answers one real question** that people ask, and its name says so ("Why did every screen turn
  blue?"). YouTube's Ask feature can send viewers straight to the part that answers them. The answer is said
  plainly in one sentence in that chapter.
- **Add something of our own**: at least two moments that no single source has (a comparison, a worked example,
  two facts put side by side), always built from sourced facts.
- **No filler to reach eight minutes.** If the story runs short, add another real moment from the sources, never
  repetition or padding. If there is none, the story is too thin: choose another.
- **Cover character**: worried, thinking or laughing, not open-mouthed shock.

## Packaging (every long video)

In story.json:
- `"title"`: at most 70 characters, the searched name first ("The CrowdStrike Outage Explained Like You're 5").
- `"caption"`: the hook line; 1-2 sentences with the key facts and names; a question for the comments;
  then 4-6 hashtags (specific names first, then the topic, then #technews #explained).
- `"thumbnail"`: the owner prefers a **made cover** (approved 2026-12-20, `public/stories/ai-cracks-internet-lock/thumb.jpg`):
  one big character in the middle with the story's main object in front of it (a cracked padlock, a chip, a
  rocket), the logos of every company in the story on glowing buildings or screens around it, streams of
  money or data joining them to the centre, a dark night background with a warm glow behind the subject,
  and 2-4 huge Impact words at the top. Draw it as a one-shot render.json (a `scene` with a custom `bg`, the
  character scaled up and the object as a `logos` entry with `"plate": false` so it sits in front), take a
  `npx remotion still` after every logo has popped in, add the words with ffmpeg, save it as `thumb.jpg` in
  the story folder and set `{"image": "thumb.jpg"}`. Check it at 320 pixels wide. Fallback:
  `{"at": <second of a frame with the main character big>, "top": "<2-3 words>", "bottom": "<2-4 words>"}`.
- Chapter cards: `"text": "Chapter One", "sub": "<name>"`, or `"chapter": "<name>"` on any other card.
- `"sources"`: every link you used.

Then `python tools/story.py package <slug>` writes the YouTube description (with chapters and sources)
and the thumbnail `output/stories/<slug>.jpg`. Open the thumbnail and check it.

## Making one long video (the weekly PC job, tools/pc_story.ps1)

1. Choose a story people are curious about right now that has people, money and a twist (a famous outage,
   a company's rise or fall, a big launch, a hack). Check `public/stories/*/story.json` titles so a story
   is never repeated, and read `data/stats.json` for what holds viewers.
2. Read at least three sources (WebSearch, WebFetch). Only facts from them.
3. Pick a slug (lowercase-hyphenated, at most 40 characters). Write `public/stories/<slug>/story.json` and
   the `bg/*.svg` drawings, following this file and the CrowdStrike reference.
4. `python tools/story.py voice <slug>`, then stills of 6-8 moments (`still`), open them and fix anything
   cut off, overlapping, empty or unreadable. Then `python tools/story.py render <slug>` (in the foreground).
5. `python tools/story.py package <slug>`, open the thumbnail.
6. Write `output/last_story.json` as `{"slug": "<slug>", "title": "<title>"}`. Do not commit, push or send
   anything: the job does that, and the owner approves it in Telegram before it is posted.
