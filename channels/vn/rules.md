# VN channel: Đậu Hũ Đây (@dauhuday)

Rules that hold only for the Vietnamese channel. The shared rules (story direction, cast library, folders, approvals,
engagement) are in the root `CLAUDE.md`; where the two differ, this file wins for VN videos.
Folders: `projects/vn/<slug>/`, `out/vn/<YYYY-MM-DD>-tap<NN>-<slug>/`. Log: `channels/vn/channel-log.md`
(audit: `channels/vn/channel-audit-2026-12-08.md`). Channel art: `channels/vn/art/`.

## Upload targets
- YouTube channel **Đậu Hũ Đây (@dauhuday)**. Before uploading or scheduling, check in YouTube Studio's channel switcher
  that this channel (not ユキくんの物語) is the active one.
- Cross-post every episode at the same slot (owner, 2026-12-09): **Facebook Reel** on the page Đậu Hũ Đây (Meta Business
  Suite, add it to the playlist "Ngày kì lạ 😱") and **TikTok @dauhuday.tv** (TikTok Studio). How-to notes: `lab/lessons.md`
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
- **Each episode is one complete story** with its ending in the same video; no "Phần 2". The end hook may tease the next
  *Ngày kì lạ*, not a continuation.
- Uploads (owner, 2026-12-08: "Bạn tự quyết hết đi", ~1,000 videos planned): Claude makes and schedules VN videos end to
  end without stopping at the gates, then reports title, time and links.
- **Two videos a day** (owner, 2026-12-11): slots **11:00 and 18:00 Vietnam time** (GMT+7), on YouTube, Facebook and TikTok. Keep a buffer of scheduled videos; fill the earliest empty slot first.

## Titles, description, thumbnail
- Title states the law, not "Tớ …": `<chủ đề> <emoji> | Ngày kì lạ <N> | Roblox Story #shorts`.
- Description: one-line premise + one comment question + `#roblox #robloxstory #robloxvietnam #dauhuday` (+ `#xuhuong` on TikTok).
- Do not reuse used premises: đọc suy nghĩ, cấm nói dối, biến mất, người viết thư, biết bay, mèo biết nói, xứ cổ tích,
  thở dưới nước, dừng thời gian, lời ước, tớ là Hùng, Bút Chì Thần, Boy Phố Xe Độ, Trùm trường trẻ trâu, and eps 12-16.
- **Thumbnails** (owner, 2026-12-09): always `scripts/make_thumb.py vn/<slug>`, never a hand-written ffmpeg banner. Run
  `--pick` first, choose a frame where the hero's face and the strange thing are above the yellow box, then
  `--at <s> --line "<hook>" --line "<punch>?!" --tag "NGÀY KÌ LẠ <N>"`. At most two ALL-CAPS lines in the 57-80 % band over
  the body (never a face). Look at `<slug>_thumb_check.jpg` in the episode folder before uploading. The same image is the
  YouTube thumbnail, the TikTok cover and the Facebook Reel thumbnail.

## What the channel's numbers say (YouTube Studio, 28 days to 2026-12-06)
- 19.2k views, +36 subscribers (42 total). Every Short stalls at about 1-1.8k views.
- Viewed vs swiped away 50.9 % / 49.1 %; average viewed about 47 % on 1:10-1:32 videos (people leave around 35-45 s).
- So: the strangest picture with large text in the first 1-2 seconds; end on a hook for the next episode; ask one question
  viewers can answer in the comments.

## Episode numbering
Series "Ngày kì lạ": 1-11 were made before this studio; 12-16 are in `out/vn/` (tap12-tap16). The next VN episode is tap17
("Ngày kì lạ 17"). From tap17 on the shared story direction (myth and magic, ≥5 beats, ≥2 new characters) applies to VN
too: log it in `channels/vn/channel-log.md` as the one variable changed versus ep 16.
