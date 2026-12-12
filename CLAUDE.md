# Studio rules: two channels, one studio

This studio makes Roblox-style story Shorts (blocky avatars, rendered in code) for **two YouTube channels** that share
one engine, one character library, one set of story rules and one lessons file:

| Channel | Code | Narrator | Language | Rules |
|---|---|---|---|---|
| ユキくんの物語 (@yukikun_story) | `jp` | ユキくん (Yuki), 「ぼく」, cast key `yuki` | Japanese | `channels/jp/rules.md` |
| Đậu Hũ Đây (@dauhuday) + FB + TikTok | `vn` | Đậu Hũ, "tớ", cast key `dauhu` | Vietnamese | `channels/vn/rules.md` |

The two studios `RobloxStudio` (JP) and `RobloxVn` (VN) were merged here on 2026-12-11 (owner's request). This file holds
the rules both channels share; the channel file wins where they differ; both override the skill's defaults.

## First: which channel? (owner, 2026-12-11)
- The owner writes in Vietnamese for both channels, so the language of the prompt does not decide it. The prompt names
  the channel: **JP** / Nhật / ユキ / Yuki → `jp`; **VN** / Việt / Đậu Hũ → `vn`. If a request to make or publish a video
  does not say which, ask before starting. Never mix: a JP video uses Yuki and goes to the JP channel, a VN video uses
  Đậu Hũ and goes to the VN channel.
- Then read `channels/<ch>/rules.md` and `lab/lessons.md` before each stage.

## Folders
- **Skill:** the production skill `blocky-3d-story-video` lives in the repo at `.claude/skills/blocky-3d-story-video/`, so
  anyone who clones the studio and opens it in Claude Code gets it. Edit it there (not in a personal `~/.claude/skills`
  copy) and commit, so collaborators stay in step.
- **Shared:** engine `src/`, tools `scripts/`, sounds `sfx/`, presets `params/`, fonts `public/fonts/`, library (characters, places,
  creatures: `data/library/`), script samples and QA target `lab/` (`lessons.md`, `samples/`, `samples_ngrams.json`, `target/`, `config.json`).
- **Per channel:** `channels/<ch>/` (rules, channel log, plan, channel art), `projects/<ch>/<slug>/` (one folder per
  episode's sources), `out/<ch>/<YYYY-MM-DD>-tap<NN>-<slug>/` (everything that episode renders).
- `out/<ch>/<YYYY-MM-DD>-tap<NN>-<slug>/`: the date is the planned publish date and NN the channel's own episode number
  (e.g. `out/jp/2026-12-11-tap04-word-budget/`, `out/vn/2026-12-11-tap16-health-bars/`). Create it at the start of
  production. Every `out/<name>...` path in the skill (cast sheet, storyboard frames and sheet, render, verify, QA,
  thumbnail backgrounds and finals) becomes `out/<ch>/<episode folder>/<name>...`, and every `projects/<name>` becomes
  `projects/<ch>/<slug>`. Never write loose files in `out/` or `out/<ch>/`; set tests and experiments go in `out/_tests/`.
  If the publish date moves, rename the folder and fix `publish.md`.
- Slugs are unique across both channels (the voice-over goes in the shared `public/audio/<slug>.<ja|vi>.wav`).
- Project scripts sit three levels below the studio (`projects/<ch>/<slug>/`): reach the studio with
  `os.path.join(HERE, "..", "..", "..")`.

## Shared library: characters, places, creatures (owner, 2026-12-11)
Everything designed for an episode that could appear again lives in **`data/library/`**, for both channels:
`characters/` (cast definitions + preview PNG), `places/` (a set with its params, look and props = one reusable
location + preview JPG), `creatures/` (an effect-based being or magic: fox spirit, dragons, the thread princess,
butterflies, fox-fire... + preview JPG). The catalogue is **`data/library/INDEX.md`**; tool and Python helpers:
`scripts/library.py` (`list`, `show`, `add-character`, `add-place`, `add-creature`, `name`, `used`, `preview`, `index`).
- **Before designing anything new, look in `INDEX.md`**: reuse an entry when it fits (a returning spirit, a known place),
  with `character(key)`, `place(key)` / `shot(place, ...)`, `creature(key, ...)` from project scripts.
- **After an episode's cast sheet and storyboard pass, add every new character, creature and location to the library**
  (`add-character` / `add-place` / `add-creature`, with role, names, tags), then `preview <key>`. Episode-only variants
  (a hair colour for one gag, shadow doubles) stay in the project.
- A character keeps its look on both channels but gets a name per channel: the JP and VN columns. Give the VN or JP name
  the first time it appears on that channel (`library.py name <key> --vn "..."`) and `used <key> projects/<ch>/<slug>`.
- New sets, props and effects are code in `src/engine/` (shared by both channels); a library place or creature is a
  saved configuration of them.

### Recurring cast
Use the approved designs in `data/library/characters/` whenever a story needs these roles; do not redesign them:
| Role | File | Cast key | JP name | VN name |
|---|---|---|---|---|
| Narrator | `silver_hoodie_boy.json` / `dauhu.json` | `yuki` / `dauhu` | ユキ | Đậu Hũ |
| Best friend | `buddy.json` | `buddy` | (not named yet) | (not named yet) |
| Rival | `rival.json` | `rival` | ブロック (Brock) | Bin |
| Little sister | `sister.json` | `sister` (VN: `na`) | ピップ (Pip) | Na |
| Mom | `mom.json` | `mom` | ママ | Mẹ |
| Grandma | `grandma.json` | `grandma` | おばあちゃん | Bà |
Both narrators share the head (silver feathered hair); only the outfit differs (Yuki: blue snowflake hoodie; Đậu Hũ:
black varsity jacket with mint sleeves). When a recurring character gets a name, record it in this table and in the
channel file. New characters, creatures, sets and effects built for one channel go into the shared library and engine,
so the other channel can use them too (with a name of its own).

## Shared setting and story direction (owner, 2026-12-10 and 2026-12-11; both channels)
**Owner, 2026-12-11: scripts must be richer, more magical and full of wonder ("ảo diệu", "kì ảo"): many new and strange
elements and new characters. Not always school and family stories, and not so many life lessons.** So:
- **The world is the star.** Set most of each episode in a fantastical place: spirit markets, sky islands, an underwater
  town, a dragon's mountain, a city inside a clock, a library where books fly, a night train to the moon, a desert of
  glass, a forest of lantern trees... School, home and family may appear only as a short opening or contrast, at most
  one episode in three may centre on them, and never two in a row.
- **Wonder over morals.** End on a wonder, a twist or a hook, not a lesson. No spoken moral ("and I learned that...");
  at most one light line of meaning, and only if it comes from the magic itself.
- **New and strange every time.** Each episode brings at least 3 things never seen on either channel (a creature, a
  magic rule, a place, a transformation, an object); check `data/library/INDEX.md` and the channel logs so the premise,
  the magic and the main place are not repeats of recent episodes.
- **Every episode is a world story.** The first sentence states the strange law that holds for everyone there
  (JP 「この世界では…」, VN "Ở thế giới này, …" / "Ở thị trấn này, …"; English draft "In this world, …"), then a few
  everyday examples, then the narrator names himself and how he got the oddest or worst version of it. The narrator is
  the one living in that world: calm, deadpan, quietly kind, underestimated, and his odd weakness or trait saves everyone.
- **Many events.** At least 5 distinct beats that change the situation, e.g. the law → a problem → it gets worse → a big
  magical set piece → a twist that only the narrator's odd trait solves → a short payoff. Something new happens or the
  scene changes about every 15-20 s; no beat repeats the previous one. One complete story per video, no "part 2".
- **New characters.** At least 2-3 new characters per episode beyond the narrator and the recurring cast, mostly
  magical: spirits, guardians, creatures, a god of the world, a cursed shopkeeper, a rival from another realm, a talking
  object... Each gets a name, a clear role in the plot and its own look (and goes into the library). The recurring
  family and classmates are guests, not the main cast.
- **Crowds (owner, 2026-12-11): thinner and more varied.** At most 0.12 people per square stud, 30 per crowd and 45 per
  shot (`build-video.ts` warns above that); use crowds only where the story needs them, and prefer a few distinct extras
  over a wall of people. Members differ in outfit and hair (`variety` default 24); for magical places mix in
  non-human extras (library spirits, tanuki, masked figures) instead of more townsfolk.
- **Myth and magic.** The world's law has a mythical or magical source (a shrine spirit, a dragon, a cursed object, a
  wish, a spirit festival...) and the video shows it: glows, particles, transformations, impossible places (floating
  islands, sky shrines, underwater towns, spirit markets). At least one "wow" shot that can carry the thumbnail. The
  strangest picture and the law are on screen in the first 1-2 seconds.
- **Matching designs.** Every new character, creature, set and effect the script needs is designed and built for it
  (character sheet in `data/library/` or the project, new sets/props/effects in code following the skill's
  `references/extending.md`), checked on a rendered cast sheet and storyboard frames before the final render. Never cut a
  story element because the engine lacks it; build it, or rewrite the beat into something equally striking.
- **Audience: teens 13+ and adults**, clean for any viewer: adventure, mystery, wonder, friendship and rivalry, wit and
  plot twists over slapstick, no toddler or nursery tone, no gore, no sexual
  content, no bullying shown as good. Titles and thumbnails don't target young children.
- **Fully original.** Public folklore (kami, yokai, dragons, Vietnamese legends) is fine as inspiration, but never copy a
  character, design or story from an existing anime, game or show. Never present a channel as official Roblox; never
  put "Roblox" in a channel name.
- **Length: about 1:45 for both channels** (owner, 2026-12-11): aim 1:45, accept 1:35-1:55. Budget the narration for it:
  JP about 700-720 spoken characters (Nanami +30 % speaks ~6.8 a second), VN about 420 syllables (~240 a minute).
  Opening wording is per channel.

## Who approves what (owner's delegation, 2026-12-07 JP / 2026-12-08 VN)
The owner gave Claude **full authority** over both channels: story ideas, scripts, voices, characters, storyboards,
renders, titles, thumbnails, descriptions, channel settings and scheduling. The skill's ✋ gates are passed by Claude
itself, with these safeguards:
- Every gate still runs its checks (`script_check.py`, voice check, storyboard check frames, final verification of the
  MP4). A gate passes only on evidence: a rendered frame looked at or a number a script printed.
- Before passing the script gate, re-read the narration language for naturalness and for anything unsuitable.
- The owner reviews scripts in Vietnamese: JP scripts get a `script.vi.txt` review copy (see the JP rules).
- Publishing: before uploading, confirm in YouTube Studio's channel switcher that the **right channel** is active. After
  scheduling, tell the owner what was published (channel, title, time, link). Upload confirmation rules differ per channel.
- Ask the owner only for what Claude cannot do: identity verification, passwords, payments, or a decision with legal or
  money consequences beyond the plan.

## Engagement and learning
- Engagement only on our own channels (replies, community posts, polls) or by drafting messages the owner sends
  themselves. Never automate likes, comments or subscriptions on other channels, never pose as a real viewer, never buy
  engagement.
- After each video, record its numbers in `channels/<ch>/channel-log.md` and change one variable at a time per channel.
- After each video, add lessons to the shared `lab/lessons.md` (tag channel-only ones [JP] or [VN]); fixes to the engine
  help both channels.
