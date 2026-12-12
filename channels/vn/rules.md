# VN channel: Đậu Hũ Đây (@dauhuday)

Rules that hold only for the Vietnamese channel. The shared rules (story direction, cast library, folders, approvals,
engagement) are in the root `CLAUDE.md`; where the two differ, this file wins for VN videos.
Folders: `projects/vn/<slug>/`, `out/vn/<YYYY-MM-DD>-tap<NN>-<slug>/`. Log: `channels/vn/channel-log.md`
(audit: `channels/vn/channel-audit-2026-12-08.md`). Channel art: `channels/vn/art/`.

## Upload targets
- YouTube channel **Đậu Hũ Đây (@dauhuday)**. Before uploading or scheduling, check in YouTube Studio's channel switcher
  that this channel (not ユキくんの物語) is the active one.
- Cross-post every episode at the same slot (owner, 2026-12-09): **Facebook Reel** on the page Đậu Hũ Đây (Meta Business
  Suite; the playlist "Ngày kì lạ 😱" holds only the old series, a new playlist is to be decided when Facebook is next
  reviewed) and **TikTok @dauhuday.tv** (TikTok Studio). How-to notes: `lab/lessons.md`
  section [VN] Cross-posting.

## The narrator is always Đậu Hũ
- First person, xưng **"tớ"**, named early in every script ("Tớ là Đậu Hũ").
- His design is fixed (owner, 2026-12-08: "giữ nguyên, đừng sửa nữa"): `data/library/characters/dauhu.json`, cast key `dauhu`:
  head (skin, silver feathered hair, face) exactly as `silver_hoodie_boy.json`; black varsity jacket with mint sleeves over a
  grey tee, black joggers, white sneakers. Do not redesign him.

## Names of the recurring cast (VN)
rival = **Bin**, grandma = **Bà**, mom = **Mẹ**, little sister = **Na** (cast key `na`, from `sister.json`). Best friend: not
named yet; choose a Vietnamese name when first needed and record it here. The Japanese names do not apply here.

## Language, voice, script files
- Scripts, narration, captions, titles and descriptions are **Vietnamese**: `script.vi.txt` (the video) + English
  `script.txt` with the identical line structure (line k says line k of the English) for `script_check.py`.
- **Every episode opens "Ở thế giới này, …" or "Ở thị trấn này, …"** (owner, 2026-12-09): the first sentence states the
  strange law for everyone, then two or three everyday examples, then "Tớ là Đậu Hũ" and how he got the worst or oddest
  version of it. Never open with what happened to tớ this morning. `script_check.py` marks both opening checks `(RULE)`
  (the Vietnamese one runs for projects under `projects/vn/`); they must pass before voice-over.
- Voice (owner, 2026-12-08): the **Google Translate Vietnamese voice sped up 1.45×**: `scripts/tts_google.py`, then
  `scripts/vi_chunks.py`. Audio file: `public/audio/<slug>.vi.wav` (episodes 12-16 used `<slug>.wav`). Word times are
  estimated; ~240 Vietnamese syllables/min is normal, voice_check's 188 wpm target is for English.
- Edge's vi-VN voices refused service; don't retry them.

## Format and schedule
- Vertical 9:16, **about 1:45** (1:35-1:55; shared rule, owner 2026-12-11; before that 1:45-2:15, under 2:30).
- **Each episode is one complete story** with its ending in the same video; no "Phần 2". The end hook may tease another
  strange world, not a continuation.
- Uploads (owner, 2026-12-08: "Bạn tự quyết hết đi", ~1,000 videos planned): Claude makes and schedules VN videos end to
  end without stopping at the gates, then reports title, time and links.
- **Two videos a day** (owner, 2026-12-11): slots **11:00 and 18:00 Vietnam time** (GMT+7), on YouTube, Facebook and TikTok. Keep a buffer of scheduled videos; fill the earliest empty slot first.

## Titles, description, thumbnail
- **Audience (owner, 2026-12-12): young Vietnamese viewers who play Roblox.** Channel keywords, titles, descriptions and
  tags lean on Roblox Việt Nam terms (Roblox, Roblox Việt Nam, Roblox VN, game Roblox, truyện/phim Roblox...). Never tag a
  specific Roblox game (Brookhaven, Blox Fruits...) unless the video is really set in it. Still clean for any viewer.
- **No more "Ngày kì lạ" series (owner, 2026-12-12).** From tap30 on, videos are not presented as episodes of a series:
  no "Ngày kì lạ <N>" in the title, thumbnail, description, captions or narration, and no episode number on screen. Each
  video stands alone as its own world. (Eps 17-29, already scheduled, keep their old titles and thumbnails.) The internal
  `tapNN` folder numbering stays.
- Title states the law, not "Tớ …": `<chủ đề> <emoji> | Roblox Story #shorts`.
- Description: one-line premise + one comment question + `#roblox #robloxstory #robloxvietnam #dauhuday` (+ `#xuhuong` on TikTok).
- Do not reuse used premises: đọc suy nghĩ, cấm nói dối, biến mất, người viết thư, biết bay, mèo biết nói, xứ cổ tích,
  thở dưới nước, dừng thời gian, lời ước, tớ là Hùng, Bút Chì Thần, Boy Phố Xe Độ, Trùm trường trẻ trâu, and eps 12-16.
- **Thumbnails: BIG text** (owner, 2026-12-09; redone 2026-12-12: "chữ cần to, hit để kéo người xem"). Always
  `scripts/make_thumb.py vn/<slug>`, never a hand-written ffmpeg banner. The same image is the YouTube thumbnail, the
  TikTok cover and the Facebook Reel thumbnail.
  - **Words:** 1-3 lines, **1-3 words per line**, about 4-8 letters a line, ALL CAPS. The hook is the strange thing in a
    few words, the last line is the punch (yellow, tilted, ends in `?!`), e.g. `VUA BÃO / ĐÒI LẠI / SÉT?!`,
    `CÁ BƠI / TRÊN TRỜI?!`. No series name, no episode number, no full sentence, no "Tớ ...".
  - **Size:** the script blows each line up to ~92 % of the width (max 150 px, punch 175 px at 720x1280) and prints the
    sizes: **every line must be at least 110 px**; a line marked SMALL gets cut or split, not accepted.
  - **Place:** one or two lines sit in the bottom band (52-80 %, over the body); three lines (or `--split`) put the first
    line in the top band (13-29 %, above the heads). Never over a face: run `--pick` first and choose a frame where the
    hero's face and the strange thing sit **between** the cyan (top) and yellow (bottom) boxes.
  - Commands: `--pick`, then `--at <s> --line "<hook>" [--line ...] --line "<punch>?!"`. Look at
    `<slug>_thumb_check.jpg` (TikTok 3:4, Facebook 4:5, YouTube shelf crops) before uploading.

## What the channel's numbers say (YouTube Studio, 28 days to 2026-12-06)
- 19.2k views, +36 subscribers (42 total). Every Short stalls at about 1-1.8k views.
- Viewed vs swiped away 50.9 % / 49.1 %; average viewed about 47 % on 1:10-1:32 videos (people leave around 35-45 s).
- So: the strangest picture with large text in the first 1-2 seconds; end on a hook for the next episode; ask one question
  viewers can answer in the comments.

## Episode numbering (internal only)
`tapNN` numbers the episode folders; it is no longer shown to viewers (see Titles). History: series "Ngày kì lạ" 1-11 were
made before this studio, 12-29 in `out/vn/` (from tap17 under the shared myth-and-magic direction). The next VN episode is
**tap30**, the first one without the series name (log it in `channels/vn/channel-log.md` as the one variable changed).
