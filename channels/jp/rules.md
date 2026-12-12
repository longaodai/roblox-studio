# JP channel: ユキくんの物語 (@yukikun_story)

Rules that hold only for the Japanese channel. The shared rules (story direction, cast library, folders, approvals,
engagement) are in the root `CLAUDE.md`; where the two differ, this file wins for JP videos.
Folders: `projects/jp/<slug>/`, `out/jp/<YYYY-MM-DD>-tap<NN>-<slug>/`. Plan: `channels/jp/channel-plan.md`.
Log: `channels/jp/channel-log.md`. Channel art: `channels/jp/art/`.

## Upload target
- YouTube channel **ユキくんの物語 (@yukikun_story)**. Before uploading or scheduling, check in YouTube Studio's channel
  switcher that this channel (not Đậu Hũ Đây) is the active one.

## The narrator is always ユキくん (Yuki)
- **Every video is told in the first person by Yuki**, using 「ぼく」. Never another narrator, never third person.
- Yuki is named early in every script, inside the first 20 % of the words, with a short self-introduction line such as
  「ぼくはユキ。」 (vary the wording; keep it short and deadpan). Other characters may call him 「ユキ」 or 「ユキくん」.
- His look never changes: `data/library/characters/silver_hoodie_boy.json` (silver feathered hair, blue snowflake hoodie), cast key
  `yuki` in every project. Story-specific changes (a costume for one episode) only on top of it and only if the script needs them.
- Keep his personality: calm, deadpan, quietly kind, underestimated by others; his odd weakness or trait saves everyone.

## Names of the recurring cast (JP)
rival = **ブロック** (Brock), little sister = **ピップ** (Pip), mom = ママ, grandma = おばあちゃん. The best friend has not
been named yet: choose a Japanese name the first time he speaks and record it here.

## Language, voice, script files
- Scripts, narration and captions are **Japanese**. Every script = `script.ja.txt` (the video) + `script.vi.txt` (same
  line structure, faithful Vietnamese translation, for the owner to review and approve). An English `script.txt` with the
  same line structure is internal only, for `script_check.py`. When the owner edits the Vietnamese, carry it into the Japanese.
- The opening line is 「この世界では…」 (English draft "In this world, …").
- Voice: Edge TTS `ja-JP-NanamiNeural` until the owner picks another (`scripts/tts_lines.py`, then `scripts/ja_chunks.py`).
  Audio file: `public/audio/<slug>.ja.wav`.

## Japanese greetings are mandatory in the script (owner, 2026-12-12)
The audience is Japanese: when a scene shows one of these moments, the script **must** contain the set phrase, spoken
aloud in the line (narration or a quoted line), e.g. a meal always has 「いただきます」 said. **The phrase is the rule;
the gesture is not** (owner: actions are not required yet): show it when it is cheap and fits, never hold an episode
for it. This holds in magical worlds too: spirits, dragons and shopkeepers say the same greetings (it is part of the
charm), and Yuki never skips them.
| Moment in the story | Required phrase (who says it) | Gesture (optional) |
|---|---|---|
| Starting to eat or drink anything (meal, snack, a spirit's offering) | 「いただきます」 (the eater, before the first bite) | hands together (合掌) |
| Finishing a meal | 「ごちそうさま(でした)」 | hands together |
| Leaving home / seeing someone off | 「いってきます」 / 「いってらっしゃい」 | |
| Coming home / welcoming back | 「ただいま」 / 「おかえり(なさい)」 | |
| Entering someone else's house, room or a spirit's dwelling | 「おじゃまします」 (leaving: 「おじゃましました」) | shoes off at the entrance (玄関), no shoes on tatami |
| Meeting someone for the first time | 「はじめまして」 + 「よろしく(お願いします)」 | a small bow |
| Being helped, given something, saved | 「ありがとう(ございます)」; receive with both hands | a bow |
| Causing trouble or interrupting | 「ごめんなさい」 / 「すみません」 / 「失礼します」 | a bow |
| Morning / going to sleep | 「おはよう」 / 「おやすみ(なさい)」 | |
| Praying at a shrine (神社) | bow twice, clap twice, bow once (二礼二拍手一礼); rinse hands at the 手水舎 first | the full gesture |
| Leaving work for someone else / after effort | 「お疲れさま(です)」 | |
- **Speech level.** Yuki uses polite です・ます to elders, teachers, gods and spirits he does not know, and plain speech
  to his sister, friends and the rival. A god or ancient spirit may speak old-fashioned (〜じゃ, 〜ぞ), never rude.
- **If table or bath manners are shown, show them right.** Never stick chopsticks upright in rice or pass food chopstick to
  chopstick; in an onsen people wash before getting in. Don't show a manner wrong unless the plot is exactly that a
  stranger from another realm doesn't know it, and then someone corrects it kindly.
- **Seasonal greetings** when the episode falls on a season or holiday: 「あけましておめでとう」 (New Year), etc.
- These lines count toward the 700-720 character budget; keep them short and natural, never a lesson about manners.
  A manner can be a plot device (a spirit only opens its door to someone who says 「おじゃまします」), which fits the
  world-story rule better than a moral.
- **script.vi.txt**: keep the phrase in romaji with the meaning in brackets, e.g. "Itadakimasu (xin phép ăn)", so the
  owner can see it is there.
- **Engine:** the bow (お辞儀) and hands-together (合掌) poses are not in `src/engine/anim/clips.ts` yet. They are optional;
  if an episode wants them, add `bow` and `gassho` clips there (shared engine) and check them on the storyboard.
- `script_check.py` flags a JP project whose `script.ja.txt` has a meal, home-leaving/return, visit or first meeting
  without the matching phrase. Its hits are hints; the gate still needs a re-read of every scene against the table.

## Format and schedule
- Vertical 9:16 (1080x1920), **about 1:45** (1:35-1:55; shared rule, owner 2026-12-11), the world's law and a striking
  picture in the first 2 seconds.
- **Two videos a day** (owner, 2026-12-11): slots **11:00 JST and 18:00 JST** = **09:00 and 16:00 Vietnam time** (Japan is
  GMT+9, two hours ahead of Vietnam). In YouTube Studio pick the time in the JST time zone (or enter 09:00 / 16:00 if the
  scheduler shows GMT+7). The folder date is the JST publish date.
  Fill the next free slot in order; the slot gives the date in the episode folder name.
- Uploads: schedule **only after the owner confirms** the upload (owner, 2026-12-10), then report title, time and link.
- Audience setting (owner, 2026-12-07): **"No, not made for kids"** (子ども向けではない).

## Titles, description, thumbnail
- Titles: Japanese, short, the law of the world or a warning, one emoji at the end (e.g. 「気持ちが湯気になる世界♨️」).
- Description / hashtags may use `#ロブロックス #roblox #ロブロックス物語 #ユキくんの物語`. Never put "Roblox" or
  「ロブロックス」 in the channel name or present the channel as official.
- **Thumbnail: BIG text** (owner, 2026-12-12: the text must be big to pull viewers in). `scripts/make_thumb.py jp/<slug>`
  (Yu Gothic Bold): 1-3 lines of **2-5 characters** each (Japanese glyphs are a full em wide, so short lines are what
  makes them big), the last line the punch (yellow, tilted, `?!` or `！`), e.g. `凧で / 通学?!`. Every line at least
  110 px (the script prints the sizes and marks SMALL ones). Bottom band 52-80 % over the body; three lines or `--split`
  put the first line above the heads (13-29 %). Yuki's face between the bands, never under text (`--pick` first). Look
  at the check image before uploading.
- Publishing must not break `channels/jp/channel-plan.md` section 6.

## Episode numbering
JP episodes so far: tap01-tap11 (see `out/jp/`; tap08-tap11 scheduled 2026-12-13/14). The next JP episode is tap12.
