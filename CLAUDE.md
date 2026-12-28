# TechWhyz video pipeline

Short vertical (1080x1920) videos for the TechWhyz channel: the surprising technology behind what is trending
right now (launches, new tech, tech news). Remotion renders them, Kokoro voices them, and `run.py` drives everything.
The README covers the commands, scene types and spec format.

## Doc style only (owner's decision, 2026-12-27)

**Every new Short is doc style: real footage, real people.** Do not make drawn (2D) videos any more, also not for
explainers: show how a thing works with real footage of it. The drawn rules below stay only for the day the owner
asks for one by name. (The weekly long cartoon video is separate and follows docs/longform-howto.md.)

## The two styles

- **Doc style** (`"style": "doc"`): tech stories and news about companies and people (IPOs, CEOs, launches,
  deals) told with real footage and the real people's own voices. Approved example:
  `public/videos/anthropic-ipo-doc`. Needs YouTube clips, so the owner's PC makes these.
- **Drawn style** (no `style` field): technology explainers and reviews (how a product, chip, game engine or
  gadget works) told with custom animated SVG drawings. Approved examples: `voyager-1-restart` (the channel's
  best: 184% average viewed), `qr-code-damage` and `microwave-wifi`; `tools/art_qr.py`,
  `tools/art_microwave.py` and `tools/art_voyager_1_restart.py` are the reference drawings.

Both styles share: music and cut sounds (automatic), the **loop**, the **key terms** and the
**packaging** rules below.

## Rules for every video (non-negotiable)

- **The video loops**: the last line is an unfinished sentence that the first line completes, with the call
  to action inside it (doc example: ends "...would you have bought in on the day they raised", starts
  "Eighty-one billion dollars."; drawn example: ends "Follow, because the fix nobody expected was", starts
  "Voyager One is sixteen billion miles away."). The last scene has `"tail_ms": 40` and ends on the same
  picture as the first frame (doc: the same clip; drawn: the same drawing). There is no closing "Follow"
  title card.
- **Key terms**: the name people search for (product, company, person, game) is spoken in the first
  sentence, shown on screen in scene one (text on the footage, or a label in the drawing), and used again in
  the title, the first caption line and a hashtag.
- **First two seconds (the swipe test)**: both apps show each video to a small test group and only push
  it further if people do not swipe away (YouTube Studio: "Viewed vs. swiped away"; aim for 70%+). So:
  - the first sentence IS the twist, at most ten words, with a number, name or concrete thing; never
    setup or background first ("NASA fixed Voyager 1 by turning it off and on.", not "Voyager 1 is a
    space probe launched in 1977.");
  - the first frame already shows the strangest picture of the story, big and moving, with the key term
    and 2-4 words of the twist as big text on screen from frame one (doc: `text` on the first shot;
    drawn: a big label in scene one);
  - when the most surprising moment is in the middle of the story, open on it and tell the rest after.
  No greeting, no "did you know", no "in this video".
  - **The sound-off test**: look at the first frame alone, with no sound. A stranger must see what is
    going on and why it is strange. If not, change the first shot or its text before finishing.
- **Three hooks, not one** (viewers were swiping away in the first 2 seconds, 2026-12-27):
  1. **0-2 seconds: something happens.** The first shot is an action or an object everyone knows at a glance (a
     finger over a stop button, a rocket falling, a door closing on someone), never a person just standing or
     talking, a logo, a building or a document. Its `text` makes sense to someone who knows nothing: "STOP THE
     AI?" + "It planned for that" works, "CEO SAID NO" (no to what?) does not. Use `"pos": "top"` so the text
     never covers the action, and `"hit": true` for the opening sound. The second shot comes within 2 seconds.
     Write five openings, then keep the one a stranger would stop for.
  2. **The middle (40-55%): a new question**, bigger than the first, answered at once by a real person or a
     document ("So Sixty Minutes asked the boss: ..." -> the CEO: "No." -> "But his own team wrote this:").
  3. **The end: the feeling it was worth it.** Before the loop line, one plain sentence that changes how the
     viewer sees something in their own life and that they could repeat to a friend. It comes from the facts;
     it is not a summary and not "time will tell".
  Every scene must open or answer a question. If a scene can be cut and nobody would notice, cut it.
- **Never scare with half the truth**: when the source says the danger is low or not proven, the video says so.
- **Short**: 25-40 seconds (explainers and news: 9-12 scenes, 75-110 spoken words; tech stories: 8-11
  scenes, 70-100 words including sound bites). Shorter videos get finished and replayed, and that is
  what both apps reward. Cut every line that is not the twist, the proof or the payoff.
- **Made to be sent**: on Instagram, DM shares ("sends") are the main signal for reaching people who do
  not follow us. Pick the angle a viewer would send to a friend ("this is your phone", "this is your
  money", a famous company's funny fail), and make the loop line invite a reply or a send ("Send this to
  the friend who still...", "Comment yes or no: would you..."), not only "Follow".
- **Never a template**: YouTube's "inauthentic content" rule targets channels whose videos are the same
  narrated template with superficial differences. Vary from the last few videos: the opening shape
  (number, person, question, before/after), the scene layouts, the theme and the loop line's wording.

## What YouTube rewards (from two interviews with its CEO, Neil Mohan; both styles)

Where this and the channel's own numbers disagree, follow the numbers.

- **The algorithm is the audience.** Do not ask "what does the algorithm want?" but "which viewer picks this,
  and why?". Before writing, finish this sentence: "Someone who follows ___ will watch this because ___." If
  the second blank is only "it is new", pick another subject.
- **A human story rises to the top.** Every video has one named person who wants, risks, loses or discovers
  something, also when the subject is a machine: the engineer who found the fault, the founder who bet the
  company. Drawn style shows that person as a stylised figure. If the sources name nobody, use the people it
  happened to. Never invent a person, a motive or a quote.
- **AI is fine, low quality is not.** YouTube does not push a video down for using AI tools; it works against
  cheap videos made in bulk. So every video needs one thing the source article does not hand over: a
  comparison, a consequence for the viewer, or two facts from different sources put side by side. It must
  follow from sourced facts. If you cannot find one, choose another story.
- **Worth the viewer's time.** They should finish knowing something they can repeat to a friend in one
  sentence. The title, cover and first line promise only what the video pays off.
- **Stand for one thing.** TechWhyz tells the surprising human story behind the tech in the news. A subject
  that does not fit that sentence is not ours, even when it is trending.
- **Follow the feedback.** In `data/stats.json`, compare likes and comments per view and the share watched,
  not only views, and do more of what people answered.
- **Mini-series**: when a story was a hit, a real next chapter of it (new event, new facts) may follow as its own
  video. Each one must make sense alone. Never split one story to get more videos.
- **Cover faces**: a worried, thinking or laughing face, not the open-mouthed shocked one. Never alter a real
  person's face: pick a still that already looks like that.

## Packaging (titles, captions, hashtags, cover)

- `title` (YouTube title): at most 60 characters, the searched name first, then the curiosity gap
  ("NASA fixed Voyager 1 by turning it off and on again", "Anthropic's IPO broke a SpaceX record"). No
  clickbait the video does not pay off, no ALL CAPS sentences, no emoji.
- `caption` (YouTube description and Instagram caption):
  1. the hook with the names people search for (one line);
  2. 1-2 sentences with the most surprising facts and the key terms written out (people search these);
  3. a question that invites a comment;
  4. a blank line, then 4-6 hashtags: the specific names first (#voyager1 #nasa), then the topic
     (#space #ai #gaming), then #technews and #shorts;
  5. doc style only: a last line "Footage: <the channels used>."
- `thumbnail`: 2-6 punchy words (e.g. "TURNED IT OFF AND ON") with one highlighted word, over the picture
  that shows the subject largest.

## The doc style

- **Real footage of the real thing in every scene**: the actual people (the CEO speaking, the founder on
  stage), the actual place (the Nasdaq bell, the factory, the launch pad), the actual product and the
  actual documents. A line about Sam Altman shows Sam Altman; a line about a filing shows the filing.
  Never a generic stock shot standing in for something specific, never a drawing.
- Mostly `video` shots (short clips cut with `tools/media.py clip`); a `photo` only when no clip exists;
  one `headline` card from the source article per video; `word` punch cards are rare (at most one).
- **Fast cuts**: 2-4 shots per scene, so the picture changes about every 1-1.5 seconds. Cuts land on the
  spoken word (`"on": "<word>"`).
- **Variety** (case file and retro looks need only 6 or more clips and photos): at least 16 different clips per video, from at least 5 different source videos (the
  event itself, interviews, offices, factories or data centers, the product, the documents). A clip
  carries at most 2 shots (the build refuses more) and never in neighbouring scenes. News clips often
  cut to a presenter or a YouTuber halfway: check each clip's first and last second, and set `start`
  past any cut.
- **The real people speak in their own voice**: whenever the story names a person (a CEO, founder,
  engineer), find them saying something relevant (`hear` shows what is said, with times) and add 1-2
  sound bites of 2-6 seconds as their own scenes (see step 3). A bite is a complete sentence, starts
  exactly on its first word, and follows the narrator's line it answers or proves.
- **The video loops**: the last line is an unfinished sentence that the first line completes (the
  example ends "...would you have bought in on the day they raised" and starts "Eighty-one billion
  dollars."). The last scene has `"tail_ms": 40` and ends on the same clip as the first shot of scene one.
- Big numbers and short phrases go on the footage as `text` (+ `sub`, and `"pos": "top"` to keep the middle
  clear), at most 4 words, never over a face or on-screen text from the source clip.
- No clip may show another channel's title graphics, another creator's face, or a cut to something off
  topic. Look at the contact sheet of every clip (`peek`) and pick seconds where the picture is clean.
- Music, captions, transitions and most sounds are automatic (style `doc`); you direct them as described in
  "Voice, editing and sound" below.
- The theme varies from video to video (`violet ember matrix ocean gold crimson`).

## Four looks: pick the one that fits the story, never the same as the last video (owner's decision, 2026-12-27)

The owner sent three sample videos and said "use these things variably, do not align to one format". Before writing, read
the `look` and `style` of the last three `public/videos/*/spec.json` files (newest first) and pick a different look.

| Look | Spec | Best for | Example |
|---|---|---|---|
| **Reel** | `"look": "reel"` | the strongest look: real events with great footage (launches, crashes, tests, products), a decision against the clock | `starship-both-halves` |
| **Sets** | no `look` | people, betrayals, company stories | `google-eight-transformer` |
| **Case file** | `"look": "case"` | hacks, spying, crime, privacy, leaks, anything that threatens the viewer | `north-korea-facestealer` |
| **Retro screen** | `"look": "crt"` | how something works, code, chips, numbers, old against new | see the shots below |

**Never plain clips with captions** (owner's decision, 2026-12-28, about `xpeng-robot-cut-open` and `ford-ceo-chinese-car`: "you
have used our old format"). Every video uses one of the four looks fully. At least 5 of its scenes have a built shot (text
behind a cut-out subject, a board, a map, a clock, a choice, a dossier...), not only `video`, `split` and `quote`.

**Reel** (example: `starship-both-halves`, 70 s, 16 scenes, 190 words): real footage in layers. Fields: top of `src/scenes/DocReel.tsx`.
- **Cut the subject out** (`tools/cutout.py`, PC only: needs `models/isnet-general-use.onnx`): `photo` for a person (`cutout`: white
  shape, then the picture, the name standing behind the head), `video` for a clip of at most 4 seconds (`depth`: huge words between the
  subject and the sky). Use it 3-5 times per video, always on the first shot. Look at every cut-out before using it.
- **No cut-out model (cloud server)**: when `models/isnet-general-use.onnx` is missing, leave out `depth`, `cutout` and `versus`; put the
  huge words on `video` shots with `"big"` and use `map`, `clock`, `choice`, `cta`, `tint`, `hud` and `read` instead.
- Built shots: `versus`, `engines` (parts as lights, only from a real display), `map` (real satellite map, route drawn), `clock`,
  `choice` (the viewer's dilemma), `cta`. On clips: `tint` (`bw` turns into colour, `red` flash on the bad news), `shake`, `hud`,
  `read` (a live number, only one the source shows), `lift` and `sat` for dark clips.
- Transitions change by themselves (`drop`, `push`, `split`, `dive`); scenes also arrive with the camera moving.
- Captions hover: a thin line leads in, `emphasis` words are big, `red` words big and red, and each phrase stands somewhere else. Put
  `"cap": {"y": 1420, "align": "center"}` when they would cover a face, a tag or a label. Words already huge in the picture go in `hide`.
- Cut clips from 4K sources, cropped to 1080x1920 around the subject, without the source's logos and tickers.

**The script of a reel** (from the owner's Starship example; use the method, never its words, and vary the shape): what is at stake in the
first sentence, then the problem, then the rule or the safe choice, then ask the viewer what they would do BEFORE telling them what
happened, a clock running, the real voice at the high point, the relief, one thought to take home, a question with two sides. Every
sentence 3-14 words, a new fact in each.

**The end of every video asks for a comment, a like and a subscribe** (owner's decision, 2026-12-28), in one natural sentence each, tied
to the story ("Hit like if you'd have said go. And subscribe... because now, they have to prove it can fly again."): the `cta` shot, just
before the short loop line.

**Case file**: everything is cold and dark; red means the threat. All clips and photos get one teal grade by themselves
(`"look": "night"` on a shot = green night vision, `"look": "plain"` = no grade). 35-45 seconds, 9-11 scenes.
- Captions are set like a film poster: small words lead in, `emphasis` words are huge, `red` words (a list on the scene)
  are huge and red. 1-3 huge words per phrase. In `props`: `"cap"` `top` (default), `mid` or `low` (when a face is at the
  top); `"hide"`: words the picture already shows.
- Shots: `face` (faceless figure scanned by a mesh), `dossier` (file card fills in on the voice), `call` (video call with
  `soundOn`, `popup`, `recOn`), `ring` (incoming call), `wall` (hundreds of webcams), `file` (case notes, a stamp slams),
  `bars` (real numbers), `article` (real headline, marked). Fields: top of `src/scenes/DocCase.tsx`.
- **No picture of the real person? Use the faceless figure.** Never show someone else as them, and say "The people on
  the calls are illustrations" in the caption. Real places and leaders are real photos.
- `file` is our own notes: never make it look like a real official document.

**Retro screen**: the whole video plays on one glowing old screen, a new picture about every 0.7 seconds, 30-42 seconds.
Shots: `glow` (a neon word), `gauge` (tube filling to a percentage), `calendar`, `tv` (a clip on an old television),
`podium` (who wins), `ratio` (3 of 4). Mix them with real clips. Fields: top of `src/scenes/DocCrt.tsx`.

In every look: an object for every idea (a number is a gauge, a week is a calendar, a secret is a stamp), and the first
frame is readable without sound. Scenes of one video never use the same shot kind twice in a row.

When `youtube-ok` says "no", choose the case file or retro look: they need few clips. If Wikimedia's search is busy, wait and
try again later. Credit CC BY photos in the caption.

## The sets look: a story told on sets (2026-12-27; example: `google-eight-transformer`)

The owner sent a video like this and said "make my videos like this". Copy its method, never its frames or words.
Copy the structure of `public/videos/google-eight-transformer/spec.json`.

- **The story**: a small group or one person, a betrayal or a gamble, money, and a twist that leads back to the first
  line. Every sentence is a cause of the next ("so", "but then", "because"). Name the hero early, promise more, and
  pay off at the end. These may run 55-75 seconds and 170-230 words; news and explainers stay at 25-40.
- **Every phrase has its own picture**, and the picture is either the real person or thing, or a clear symbol of the
  sentence in real footage (a chess king for a duel, a vault for money, a man with a box for quitting).
- **The board** (`{"kind": "board", "board": "<name>", "cam": [...], "strings": [...], "cross": [...], "ring": "<id>"}`):
  a cork evidence board with black and white portraits, company cards and red string, defined once in the spec's
  `boards`. The camera flies from person to person on the spoken words. Open on it, return to it 3-4 times as the
  story changes (string to a new company, red crosses), and end on it exactly as in the first frame.
- **Other sets**: `letters` (footage inside huge letters on white, for "BUT THIS ONE"), `page` (magazine page that
  introduces the hero), `count` (a number or year rolling up), `paper` (title page of a real paper).
- **Huge words** `"big": [{"t": "WALKED", "on": "walked", "color": "red"}]` on a shot: 1-4 words that carry the
  meaning, one per spoken word, red only for the bad news. The small captions leave those words out by themselves.
  `"bigPos"` top, middle or bottom; not over eyes. On the first shot add `"opening": true`.
- **`"look": "film"`** (old black and white film) for the past and for symbols; colour for today and for the hero.
- **Who is who**: before naming a face, prove it (a name tag, or what they say about themselves). Never guess.
- Portraits: `python tools/media.py portrait <slug> <clip> <second> <name> <x> <y> <size>`; open each one with Read: face
  centred, eyes open. No photo of someone: `"initials"` instead of `src`.

## Voice, editing and sound (owner's decision, 2026-12-27; example: `anthropic-ai-stop-button`)

The owner rejected videos that look like the last one, and voices that sound artificial. Direct every video like this:

- **One voice: Heart, always** (Kokoro `af_heart`, set in `config.json`; owner's decision, 2026-12-27: "use that only", the
  other voices sound artificial). Never set `voice` or `tone` in a spec. Every sentence gets the same volume and the same
  natural pitch by itself. Life comes from the writing: short sentences, a question, "..." before a reveal, a line of 1-3
  words after a long one.
- **More real footage**: at least 9 of 10 shots are real clips of the real people, places and things, and at least one real
  person speaks in their own voice (also in another language, with the translation as captions). Watch for AI-made
  videos that pose as real footage and never use them.
- **Promise, delay, pay off.** Early in the video promise something the viewer must wait for ("He said one word.") and
  give it only after the middle. Before each reveal ask the question; the next scene opens on the answer.
- **The picture changes about every second.** Use the shot kinds, at least three different ones per video:
  `video`; `grid` (`srcs`: six clips, `starts`, `focuses`) for "many" or speed; `split` (`srcs`: two clips, `labels`)
  for one side against the other; `quote` (`text`, `source`, `highlight`) for the real words of a document, copied
  exactly, never reworded inside the quote marks; `headline`. A long video shot jumps closer by itself
  (`"steady": true` stops that, for shots with action). `"circle": {"x","y","w","h"}` (percent) draws a red ring
  around the proof. `"transition"`: `whip`, `spin`, `flash`, `zoom`, `slide`, `glitch`.
- **Captions** are small, clean and white and float in word by word. `emphasis`: at most one word per scene, shown
  bolder with a click. The loud words are the `big` ones in the picture.
- **Sound is steady** (owner's decision, 2026-12-27: no noises that go very low and very high). The music stays at one level
  from start to end, every effect plays at one level well under the voice (`src/sfx.ts`), one effect per cut. All
  automatic. You may choose which effect a shot gets with `"sfx"` (`boom impact glitch typing clang suck`), only when
  something in the picture makes that sound. Never set `sfxVolume`.
- **Check**: never more than 4 seconds with the same picture on screen, and no two scenes in a row built the same way.

## Breaking news

`tools/pc_breaking.ps1` looks every 20 minutes for a new AI model or a story many outlets carry at once. When the task
says BREAKING NEWS:
- Be fast: aim to send it within an hour. One round of searching, 10-14 clips, 25-32 seconds, 7-9 scenes, one fix round.
- Open with what happened and to whom, in the first sentence. Then: what is new, the most surprising number, what it
  means for the viewer, what is not known yet.
- Facts come from the official announcement or from two outlets. Rumours are called rumours. Being second is better
  than being wrong. Company benchmark numbers are "the company says".
- Not real, not from today or not big: write `output/skip.json` `{"reason": ...}` and stop.
- It posts the moment the owner approves it in Telegram, without waiting for a slot.

## Script format

The rules live in the `SYSTEM` prompt in `pipeline/script.py`, sections "THE SCRIPT" and "Other rules":
- explainers and news: hook -> "So..." question -> one-line answer -> story with one mid-video re-hook -> "So..." payoff -> the unfinished loop line with the call to action ("Follow, because ..."), which the first line completes
- tech stories (people, money and moves behind a headline, like the samples in `Sample videos/`):
  shocking number or person -> fast context -> twist -> why it matters -> a question that splits people
  as the unfinished loop line ("Comment yes or no: would you ..."); 8-11 scenes, 70-100 words (a story told on sets: 11-13 scenes, 170-230 words)
- never use stock phrases like "here's the part most people miss", "did you know" or "let's dive in"; every
  line is written fresh for this story
- the first sentence is the twist itself, at most ten words, with a number, name or concrete thing, and
  scene one shows it with big text
- 9-12 scenes, 75-110 spoken words (explainers and news): 25-40 seconds
- numbers spelled out for the voice
- for news, only facts from the source

## The drawn style

- **Every scene is an `art` scene**: a custom animated SVG that draws the real thing the sentence talks
  about. A QR video shows a real QR code being torn, dirtied and scanned at an angle; a Voyager video shows
  the probe, the dish in Australia and the signal crossing space. People, phones and screens are drawn when
  the sentence is about them (people as stylised figures, never portraits of real faces).
- No generic icon-in-a-circle, no pills/hub/crowd/bar-chart templates standing in for a thing.
- Objects are big and solid, with gradients (`url(#metal)`, `url(#steel)`, `url(#screen)`, `url(#paper)`),
  soft ground shadows (`shadow()`), highlights and recognisable details. Each main object is drawn once as a
  function and reused across scenes at different sizes and positions with `place()`.
- Every scene moves (SMIL only): waves expanding, parts popping in, rotation, steam, LEDs, lines drawing.
- At most one or two short labels or a badge per scene. Labels never overlap the drawing, and nothing is cut
  off at the canvas edge. Scene one carries the key term as a big label.
- Consecutive scenes look different (whole object, close-up, cut-away, side by side, before and after).
- The theme varies from video to video (`violet ember matrix ocean gold crimson`).

## Making one video (the daily jobs follow this)

1. **Choose the subject.** The channel lives on what people are talking about *right now*: big launches
   (games, phones, consoles, AI models, rockets, cars), viral gadgets, and tech in the headlines this
   week. Never make a video about something most people already know (how Wi-Fi, touchscreens or QR
   codes work). The angle is the surprising technology inside the trending thing, e.g. for a new game,
   how the console draws its world.
   - **The test: would a normal person stop scrolling for it today?** Pick what huge numbers of people are
     already following this week (a viral launch, a famous app or product everyone uses, a celebrity
     tech moment, a big leak or outage, a gadget all over social media) over dry regulatory news. A fine,
     lawsuit or policy story qualifies only when it is already a big talking point; otherwise choose
     the trend. Check what is trending on X, YouTube, TikTok and Google Trends with WebSearch first.
   - News: `python run.py topics`, then read `data/topics.json`. Also use WebSearch for what is trending
     in tech and gaming this week. Pick the story the most people will be curious about **that has real
     footage online** (keynotes, interviews, launches, news reports). If it came from topics.json, run
     `python run.py mark-used <number>`.
   - Explainer: the technology behind something trending this week, found with WebSearch.
   - Check `public/videos/*/spec.json` titles so a subject is never repeated.
   - **What the channel's numbers show** (`data/stats.json`, refreshed daily; read it before choosing, and
     when newer numbers change the picture, follow the numbers). As of 2026-12-25 the channel's normal
     (the median of its public Shorts) is about 48 views, and a **hit** is 3 times normal or more:
     - **The recipe behind the hits: a famous tech name + a real person or real event + a line that sounds
       impossible or alarming, told in doc style.** "Google's AI mind-reader quit, warning of an AI
       Chernobyl" (1,135), "Jack Clark says the AI singularity started this summer" (1,108) and "SpaceX
       Starship catch: the idea engineers called crazy" (437 on day one). Doc median 773 views (only 4
       videos so far), drawn median 28 (22 videos).
     - **The only drawn hit is a famous name with an absurdly simple twist**: "NASA's Mars Odyssey died
       with no fuel gauge" (314, 87% watched). Voyager 1 (134, 179% watched) came close.
     - **Doc style alone is not enough**: "Google will pay $1B for switching Gemini on for kids" (50) was a
       fine with no person and no alarming line.
     - **The losers had no twist, only a fact or a product feature**: cement made in a microwave (13 s
       watched on average), earbuds whose case takes notes (5 s), RAM prices (11 s), a dwarf planet found
       by maths (11 s). People left in the first seconds.
     - **Follow a hit**: after a hit, make the next 5 videos with the same recipe (same format and kind of
       idea) but a new story, person and twist. Never the same script with swapped words.
     - **After a row of 5 flops, change the kind of idea**, not the posting time, length or hashtags.
     - **Before picking a subject, write its title as the one-line twist.** If it would not surprise
       someone who has never heard of the subject, pick another subject.
   - Facts: read the articles with WebFetch and use only facts stated by at least one source, keeping
     estimates as estimates ("an estimated ..."). Put the main article in `source`.
   - The `title` follows the packaging rules above.
   - Drawn style: pick technology whose inner workings can be drawn (a chip, an engine, a gadget, a
     security trick, a space probe). Doc style: pick a story with real footage and people speaking online.
2. **Pick a slug** (lowercase-hyphenated, at most 40 characters) and a theme different from the latest
   video's.
3. **Drawn style: write the drawings** as `tools/art_<slug_with_underscores>.py` in the style of
   `tools/art_voyager_1_restart.py`. Import from `artlib`, set `SLUG`, define reusable object functions, and
   `save()` one drawing per scene; the last scene reuses scene one's drawing. Run it from the project root:
   `python tools/art_<name>.py`. Then skip to step 4.

   **Doc style: get the footage** with `tools/media.py` (files go to `public/videos/<slug>/media/`). First run
   `python tools/media.py youtube-ok`. "yes" (the owner's PC): use YouTube clips as below. "no" (cloud
   server): use the other sources: the company's press page or newsroom B-roll (find it with WebSearch,
   e.g. "<company> newsroom b-roll video", and read the page with WebFetch for direct .mp4 links),
   `archive` (Archive.org), `wiki --video`, `nasa` and `pexels`. Direct links work with `peek` and `clip`.
   - `python tools/media.py find <slug> "<search>" -n 6` lists online videos (id | seconds | channel |
     title). Search for each person, place, product and event the script names. Prefer official channels
     and big news outlets (the company, Nasdaq, CNBC, Bloomberg, Reuters, AP, NASA, the event's own stream).
   - `python tools/media.py peek <slug> <id>` writes a contact sheet; open it with Read. Frame k is at
     k*step seconds (the step is printed).
   - `python tools/media.py clip <slug> <id> <start> <end> <name>` cuts 3-5 seconds, muted. Take 16-25
     clips per video, each from a moment where the picture is clean.
   - `python tools/media.py archive <slug> "<search>"` lists Archive.org videos as direct links.
   - Also: `wiki` (Wikimedia Commons photos/video, `--video`), `nasa`, `pexels` (when PEXELS_API_KEY is
     set; only for generic b-roll like a city or a server room).
   - Sound bites: `python tools/media.py hear <slug> <id> <start> <end>` prints what is said with times
     (transcribe the whole talk, then pick); `python tools/media.py clip <slug> <id> <start> <end>
     <name> --audio` keeps the voice and prints what the clip says ("Said: ..."). If it starts or ends
     mid-word, cut again with adjusted times until "Said" is exactly the sentence.
   - Cover photo: `python tools/media.py still <slug> <clip name> <second>` saves a frame as a jpg.
   - If clips cannot be downloaded at all, make the best video possible from `wiki` and `nasa` photos
     and video.
4. **Write `public/videos/<slug>/spec.json`**. Drawn style: copy the structure of
   `public/videos/voyager-1-restart/spec.json` (scenes `{"type": "art", "narration": ..., "emphasis": [...],
   "props": {"art": "<name>"}}`, no closing title card, the last scene with `"tail_ms": 40`; cover
   `"thumbnail": {"text": ..., "highlight": [...], "art": "<drawing name>"}`), with `"status": "scripted"`,
   `"kind"`, `"brand"`, `caption` and `source` as below. Doc style: copy the structure of
   `public/videos/anthropic-ipo-doc/spec.json` but leave out `audio`, `words`, `durationMs`, `voiced` and
   `posts`. Set `"style": "doc"`, `"status": "scripted"`, `"kind"`, `"brand": {"name": "TechWhyz"}`, a
   `caption` (see Packaging), and
   `"source": {"title": ..., "link": ...}`. Every scene is `{"type": "doc", "narration": ..., "emphasis":
   [...], "props": {"shots": [...]}}`; shot kinds are `video` (`src`, optional `start` seconds into the
   clip, `focus`, `text`, `sub`, `color`, `on`), `photo` (same plus `move` in/out/left/right),
   `headline` (`source`, `date`, `text`, `highlight`) and `word` (`text`). A sound bite scene is
   `{"type": "doc", "bite": "videos/<slug>/media/<bite>.mp4", "emphasis": [], "props": {"shots":
   [{"kind": "video", "src": "<same bite>", "who": "Sam Altman", "role": "OpenAI CEO"}, ...]}}` with no
   narration: the build plays the person's voice, captions their words and shows the name tag. Later
   shots in a bite scene may cut away to other footage (`"on"` a word they say) while the voice goes on. Paths are
   `videos/<slug>/media/<file>`. Cover: `"thumbnail": {"text": "<2-6 punchy words>", "highlight":
   ["<word>"], "src": "videos/<slug>/media/<still>.jpg"}`, a still with the main person or thing large.
5. **Build**: `python run.py build <slug>` (voice + render, several minutes).
6. **Check by eye**: `python run.py frames <slug>`, then open the contact sheet PNG it prints. Look at
   every scene for:
   - both styles: the last frame and the first frame must look like one continuous picture, and the last
     line must run straight into the first (the loop); the key term must be on screen in scene one
   - drawn style: objects cut off at the edges, labels overlapping drawings, text too small for a phone,
     empty scenes, a drawing that does not show what its sentence says, anything template-like
   - doc style: a picture that does not show what its sentence says (wrong person, wrong place, generic shot)
   - another channel's title text, logos over the middle, or another creator's face
   - overlay text cut off at the edges, over a face, or unreadable on a busy background (text, tickers)
   - a black, blurry or frozen shot (clip shorter than the shot: use `start` or a longer clip)

   Also open `output/<slug>.jpg` (the cover): the headline must be readable at phone-grid size and the
   photo must show the subject. To change only the cover, edit `thumbnail` and run
   `python run.py thumbnail <slug>`.

   Fix the drawings or swap clips, and build again. Do at most two fix rounds.
7. **Finish**: write `output/last.json` as `{"slug": "<slug>", "title": "<title>"}`. The workflow then
   commits, stores the video and sends it to Telegram. Do not commit, push or send anything yourself.

Do not change pipeline code, workflows, config or other videos while making a video.
