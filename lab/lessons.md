# Lessons

Shared by both channels (JP and VN). Read this file before every stage of every video and apply what it says. After each finished video, add at most five
new lessons at the top of "Open" (newest first). A lesson must name the thing to change (a file, a field, a number)
and the evidence. When a lesson has been built into the engine or a preset default, move it to "Built in".
Remove a lesson that turned out to be wrong, and say so in the report.

## Open

From JP eps 8-11 (2026-12-12: paper-cranes, star-fall, square-bubbles, kite-commute):
- **New effects** (`src/engine/vfx/skies.ts`): `cranes` (stream / school / fall / ground+rise / path / perch; `foil`,
  `crumpled`, `ink0/ink1`, `wash0/wash1`), `inkCloud`, `stars` (fall / drift / rise / sky / path; `points` for lamps and
  jars), `starling` (a little star with a face), `starDeer`, `bubbles` (round or `square`; one / float / roll / stack /
  blow), `octopus`, `hermitCrab` (spiral / square / no shell), `whirlpool`, `kites` (one / flock / suck; diamond, eagle,
  cushion, dragon; `backwards`), `tornado`, `windBag`, `gusts`. Riders: `RIDE()` in `projects/jp/kite-commute/make_story.py`
  (actor `path` + `lift`, a kite on the same path just under the feet).
- **Japanese TTS length (corrects the old budget):** Nanami +30 % with `--gap 0.3` speaks about **6.0 spoken characters a
  second** including pauses: 610-640 characters = 101-106 s, 662-669 = 110 s. Budget ~630 characters for 1:45.
- **A big flat creature seen from below reads as blades** (the house-sized origami crane): put the camera above it
  (y + 7-9) and turn it 30-40° to the camera.
- **Small things held in the hands hide inside the presentPlate arms**: hold them at y 3.9 and z + 1.55 in front of the actor.
- **Keep street cameras within |x| < 5 on japanStreet**: cameras at x ±10-14 ended inside houses or behind trees.
- **cam(target, from)**: the first point is the TARGET. Two shots were filmed from behind the subject by swapping them.
- [JP] YouTube Studio scheduling 2026-12-12: the file upload tool caps one call at 10 MB, so upload `<slug>_upload.mp4`
  (two-pass x264 580-600 kbps video + 96 kbps AAC at 720x1280 = 9-9.6 MB for 1:42-1:52). Scheduler is in GMT+7 (browser
  tz): 09:00 / 16:00 = 11:00 / 18:00 JST. Date picker: click the date field, then the day cell; time list: click the field
  and click the `tp-yt-paper-item` whose text is the time. Three renders at once fail (one dies in screenshotTask): run renders one at a time.
- `WD()` / `UF()` are resolved later: never add numbers to them; use `rel(word, cue)` for arithmetic or `UF(1.3)`.

From "voice-butterfly" (2026-12-11, video #7):
- **New effects** (`src/engine/vfx/myth.ts`): `butterflies` (modes drift / fly / web / burst; 3D flapping wings, colours per
  butterfly), `web` (orb web: `appear`, `sag`, `undo`; seen from below use `pitch` -75 to -84), `spider` (the Thread
  Princess: white body, jointed legs, painted mask; keep `eyes` light at 3 or the mask blows out to white).
- **Lantern props on the street** must hang at y 12 or more with glow 0.45: at y 8.5 they bloomed into blobs in a dozen shots.
- **Big creature reveals**: no crowd between the camera and the creature; crowds go in other shots of the same beat.
- **A tiny butterfly (0.35-0.5) is invisible beyond about 6 studs**: film it close or let it be implied.

From the owner (2026-12-10, after #6): **crowd hair and clothes were too samey** (one "helmet" cap, flat one-colour clothes).
Crowds are now built from `variety` (default 14) outfit archetypes per crowd (`randomLook` in `src/engine/avatar/crowd.ts`):
tees with prints, hoodies, jackets over tees, varsity, stripes, plaid, jerseys, coats, short sleeves, shorts, cuffs, belts,
shoe colours, drawn with the cast's own clothing textures; each archetype has its own haircut from `CROWD_HAIR_STYLES`
(sidePart, bob, messy, curtain, longSoft, ponytail, sideSwept, sweptBack, bun, quiff; "buzz" read as bald up close), and
hair colour varies per member. Give crowds a wide `hairs` list (blacks, browns, honey, ash, a rare pink). Shadow crowds
(one shirt colour + `skins`) stay plain silhouettes. Test stills: `out/_tests/crowdhair_sheet.jpg`. Applies from video #7.

From "shadow-out" (2026-12-10, video #6):
- **Shadow doubles**: `projects/jp/shadow-out/make_cast.py` turns any cast member into a near-black silhouette (`#1e1b36`) that keeps
  the hair shape; crowds take `skins` so a whole crowd can be shadows. Dragon `palette: "shadow"` + `vanish` = the shadow eater.
- **Lying in bed**: actor `roll: 90`, `lift` = mattress top (1.95 on the BED props); film from in front of the bed at head
  height (`cam([-5.6, 2.6, -6], [-5.0, 3.2, -1.8])`). From above, the figures read as boxes.
- **Text on small props drowns in bloom** (the clock face): show the number as big `skyText` in the scene instead.
- **Giant actors (`scale` 3-5) in a thumbnail**: keep the camera 20+ studs back or the body becomes a dark wall.

From "laugh-float" (2026-12-10, video #5, first myth/magic episode):
- **New engine pieces** (use them, don't rebuild): actor `lift` (number or keys `[{f, y, ease}]`), `bob`, `scale`, `roll`
  (`src/schema/shots.ts`, `src/engine/programs/reel.ts`); floating crowds `lift: [lo, hi]`, `rise`, `tumble`, moods `laugh`
  and `falling` (`src/engine/avatar/crowd.ts`); effects `fox` / `foxStatue` (kitsune, also stone and cat-sized),
  `dragon`, `fireworks`, `skyText` (`src/engine/vfx/myth.ts`); `flame` `palette: "fox"` = blue fox-fire; props `vel`/`spin`
  drift; accessories `foxEars`, `roundEars`, `eboshi`, `foxTail`, `obi`; set `shrine` (hall + bell with `ring`, torii,
  staircase: step top y = -(z - 13) * 0.6, stalls, chōchin, town below; `src/engine/sets/shrine.ts`).
- **Lanterns at camera height fill night frames with blobs.** Chōchin strings now hang at y 10-11; keep cameras under
  y 9 or aim between strings. Emissive lanterns 0.5, stone lanterns 1.1, stall bulbs 1.4 (2x that bloomed to white).
- **Never put a camera at -dist behind an actor when a big effect stands there**: shot 33 was rendered from inside the
  bus-sized fox (all pink). Turn the actor to the camera instead.
- **Long text in the sky must fit the 9:16 frame**: about 25 studs wide at 44 studs away. Split it over two lines.
- **Japanese TTS length**: Nanami at +30 % speaks about 6.8 spoken characters a second; budget 800 spoken characters for
  118 s (count without punctuation). +12 % ran 162 s for the same script.


From "word-budget" storyboard (2026-12-10, video #4):
- **Night rain hid the faces** at `count` 2600-3200 / `opacity` 0.42-0.48 over 40 shots. Use 1400 / 0.30 (2000 / 0.36 for the
  heaviest shots) in close and medium shots. Flood water (`water` effect on the street): `lineAmount` 0.22 or the ripple lines glare white.
- **Close-ups with a cap cut the top of the head** at `close(ty=4.0, dist=8)`. `close(ty=4.25, dist=8.8, h=4.9)` keeps the whole head with the caption below the chin.
- **Wrist counter**: new accessory `counter` (band + glowing display, `color2` = green/yellow/red), `src/engine/avatar/build.ts`; glow 0.55 (1.6 washed it to pastel).
- **Frame renaming:** bash `printf %03d` reads 08 and 09 as octal and fails; strip leading zeros first (`$((10#$n))`).

From the user (2026-12-10, before "word-budget", video #4): **settings must be a modern, colourful Japanese town**, not the
old European stone streets and domed castles of the first sets. New set `japanStreet` (`src/engine/sets/japanStreet.ts`):
asphalt lane with 止まれ and a zebra crossing, utility poles and wires, pastel two-storey houses with tiled roofs,
balconies with laundry, vending machines, the store 「にこにこマート」, curve mirrors, cherry trees; `"night": true` lights
windows, lamps, machines and the store. Test stills: `out/_tests/settest_sheet.jpg`. Still to build in the same style when a
story needs them: a Japanese school (building, classroom, gym), a riverbank with a levee, a Japanese home interior.
Rain at night: `count` 2600, `box` [34, 18, 12] in front of the camera, `opacity` 0.42 (a box around the camera hid the actor).

From "liar-hair" storyboard (2026-12-08, video #3):
- **Portrait 9:16 frames are narrow:** a crowd placed beyond about x = ±8 at 12-14 units from the camera is off-screen.
  Put classmates in the back centre (`CLASSROOM()` in `projects/jp/liar-hair/make_story.py`), desks only at the sides.
- **Captions covered faces** when the camera target was at or above head height (y 5.4-6.0). Aim close-ups at y 4.0-4.2
  (`close(ty=4.0)`, `cface(ty=4.4)`): the head then sits at about 40 % of the frame, clear of the caption.
- **Crowds can now take `hairs`, `shirts`, `legs` colour lists** (`src/engine/avatar/crowd.ts`, schema in `src/schema/shots.ts`).
- **Hair-colour changes are cast variants** (`yuki_pink`, `brock_red` ...): cut to the variant on the word, with a `bell_pop`.

From the user (2026-12-07 / 2026-12-11): **two channels share this studio**: JP 「ユキくんの物語」 (narrator Yuki, key `yuki`,
`data/library/characters/silver_hoodie_boy.json`) and VN "Đậu Hũ Đây" (narrator Đậu Hũ, key `dauhu`, `data/library/characters/dauhu.json`). Shared
rules in `CLAUDE.md`, channel rules in `channels/jp/rules.md` and `channels/vn/rules.md`. Lessons below tagged [VN] or [JP]
came from one channel; engine, art and timing lessons apply to both.

From the user's character review (2026-12-07, steam-mood, Japanese channel):
- **The user judges characters first, by their hair.** Rejected: long cone spikes ("hedgehog"), helmet-like solid
  fringes, needle strands. Approved: `"style": "feathered"` in `src/engine/avatar/hair.ts` — about 120 small flat petal
  clumps (size factor `S = 0.67`) scattered without tiers, grey roots to silver tips, a hairline row of 38 petals hiding the
  base dome, and a second row of 18 petals just above it at the front for volume. Saved as `data/library/characters/silver_hoodie_boy.json`.
- **Recurring cast approved (2026-12-07), in `data/library/`:** hero `silver_hoodie_boy` (feathered), buddy (sweptBack +
  X strands), rival (molded + backwards cap `capBack`), sister (pigtails), mom (longSoft), grandma (bunUp). Use these in
  every new video instead of designing new main characters; vary only the supporting roles.
- **Faces:** the new eyes (coloured iris, two catch-lights, soft brows) were accepted. Keep them for every cast.
- **Reference look the user wants:** game-avatar style (textured silver hair, hoodies, clean flat faces), not anime copies.
  Never copy a named anime character's design (the user asked for Gojo's hair: only the general shape was used).

From the user's sound pack (2026-11-21):
- **Use the user's 18 labelled sounds in every video**, as `sfx/usage.md` says: pops and clicks on appearances and changes,
  whooshes on whips, risers ending on reveals (`lead` = the riser's length), `transition` on changes of place or time,
  `riser_fear` before the disaster, `money` on money. They are added to the rain, fire and crowd layers, not instead of them.

From the user's frame-by-frame review and round 3 (2026-11-21, final 75.3: measured 83.5, visual 56):
- **Faces must be alive in every shot** (the user). Nobody holds one expression: the speaker's mouth follows the words
  (`talk` on the actor), everyone blinks (automatic), expressions change on the meaningful word, eyes look at things
  (`look`). The generator adds a second expression to any actor left on one.
- **Walking and running must really travel** (the user). Give the actor `to` or `path`; attach what belongs to them
  with `follow` on the effect; move the camera with them. Keep crowds out of the walker's lane.
- **Crowds have faces and move** (the user): set `mood` to fit the beat and `walk` above 0 in street scenes.
- **Never put a table or prop between two characters and the camera side-on** (the user). Use over-the-shoulder,
  then a close-up, then a front two-shot with furniture low in the frame.
- **Day scenes need haze as well as a blue sky.** Keep fog density near 0.004 with a pale blue fog colour, and add
  bloom 0.3: a clean sky without haze reads flatter than the target.
- **Caption on the face:** in any close-up, keep the chin above 62 % of the frame height (the mop shot and Grandma's
  close-up failed). Check the last frame of each close-up.
- **Reviewer scores vary by about 4 points** between runs on similar pictures. Do not read a 2-point change as real;
  compare item by item.
- **Check a patch script saved its file.** An assertion half-way through a patch aborted before writing, and a
  20-minute render started on the old shots. Verify one changed line after every patch.

From "rain-liars" round 2 (2026-11-21, final 76.6: measured 84.1, visual 59):
- **A push-in on a close-up ends on a torso.** For close-ups use a push of 8 % at most (or a sideways drift only),
  so the last frame still holds the whole head. Check the LAST frame of each close-up, not the middle one.
- **The day act is the weak act.** `DAY_SUN` and `DAY_COOL` skies read as flat grey: give day scenes a blue sky with
  cumulus (`sky.top` bluer, `cloudCover` 0.35, brighter `cloudLight`), a warm key with visible shadows, and haze.
- **One street, one square, one kitchen is too few places for 2 minutes.** Plan at least six distinct locations and
  open each with a wide or high establishing shot; use one low angle for the threat.
- **The hero's saturated top looks pasted in at night.** Lower its saturation a step, or tint characters with the
  scene (lower hemisphere light, stronger coloured key) so they take the firelight.
- **White-outs:** cap bloom on shots with many flames (`post.bloom.strength` 0.35) and keep the lightning frame's
  exposure at 1.1.

From "rain-liars" (2026-11-20, final 74.4: measured 82.7, visual 55):
- **Too few sound effects** (the user, 2026-11-21: "very less sfx"). Hit and whoosh are not enough. Every video gets
  recorded sounds for what is on screen: fetch them with `scripts/sfx_fetch.py` and place them with `sfx` on the
  shots (rain-liars went from 17 sounds to 120: rain under every cloud, fire, pops, drips, thunder, crowd).
- **Close-ups show too much torso and crop the head.** Use camera target y 4.6-4.8 and distance 7.5-8.5 for a
  close-up, so the face sits in the upper-middle and the torso takes under half the frame.
- **Night flames blow out to white discs.** Keep `flame` size at 3 or less at night, or lower its burst and halo
  gain in `src/engine/vfx/index.ts`; add a `steam` puff above each as smoke.
- **Crowds stand in one flat row; sets are bare.** Use two or three crowd bands at different depths and at least two
  props in every shot longer than 1.5 s (kitchen and street especially).
- **Day and dusk scenes are flatly lit and skies are flat.** `DUSK_MAGENTA` needs cloud cover and a key from the
  camera side; always add the street fog override to `DAY_SUN`.
- **A resolved story ends in daylight, which flattens the arc score.** Grade the coda as late afternoon (lower
  exposure, warmer key) instead of full day.
- **A long video must be rendered with `--timeout=180000`**, and storyboards in batches of about 17 frames
  (`--frames=a-b`, then rename to three-digit numbers); frame files from short ranges get two-digit names.

Earlier:
- **Scenes are too still.** Both test videos measured a frame-to-frame change of 1.3–1.7 against the target's 9.6
  (QA category "camera", 48–49 of 100). In `story.json`: push in 15–25 % on every shot instead of 8–15 %; use more
  whip-ins on new subjects; put a crowd, a moving effect (embers, flames, fireballs, rain) or a second gesture in
  every shot longer than 1.5 s.
- **Frames are too empty.** Edge density 6–9 % against the target's 13.6 % (category "detail", 50–56). Stage shots with
  crowds, props and textured walls behind the subject; avoid framings that are mostly plain ground or sky.
- **Night shots run too warm.** Warmth in the last third was 2.8–3.0 times the first third; the target's is 1.7
  (category "arc", 51–66). For night shots add `lookOverrides` with a less saturated key light
  (`"color": "#ffd8c0"`) or a lower `post.grade.gain` red, and check the storyboard's colour score.
- **Cut more often.** By this tool's detector the target has 40 cuts per minute and a mean shot of 1.46 s. One shot
  per sentence is the minimum; add cuts on clause starts and punchline words.
- **Pauses.** The stand-in voice left a median pause of 0.56–0.58 s; the target's is 0.36 s. Ask the narrator to keep
  the gaps between sentences short.

## From the VN channel (Đậu Hũ Đây, studio RobloxVn, merged 2026-12-11)

### [VN] From shadow-ahead (2026-12-08)
- Vietnamese captions need the Segoe UI fallback (Poppins has no Vietnamese glyphs); captionText must keep spaces and marks.
- Shadow doubles at night must be light blue-violet (#2a2640/#363050, skin #433d5c) or they vanish.
- An actor raised with `y` must clear props such as decks; check the climb shot frame.
- verify_final.py needs PYTHONUTF8=1 on Windows (Vietnamese JSON).

### [VN] grandma-doors (ep 13, 2026-12-08)
- Door shots: put the hero front-left of the door, three-quarter to the camera; a camera from behind the door side loses him. Runs and walks must come toward the camera (from -z to +z), or every travel shot shows his back.
- Table scenes: seat the two at the table ends (x = TX -/+ 2.3) with yaw +/-55 and the camera ~15 units back; seated behind the table edge they vanish in 9:16.
- yaw sign: positive yaw turns a character toward +x.
- A 2:09 video needs ~480 kbps to stay under the 10 MB upload cap; YouTube Studio time field is a list (pick the option, typing does nothing).

### [VN] rain-cloud (ep 14, 2026-12-08)
- The personal rain cloud (CL helper in projects/vn/rain-cloud/make_story.py) carries a whole episode: size = mood; swap sizes by vanish on one cloud and appear on a bigger one in the same shot.
- A shell line that fails before a heredoc skips the heredoc too: check the fix script printed "applied" before rendering.
- 2:01 at 520 kbps two-pass = 9.5 MB upload copy. Put thumbnail text at the bottom when the subject (cloud) is at the top.

### [VN] tied-bin (ep 15, 2026-12-08)
- ROPE helper (projects/vn/tied-bin/make_story.py): a glowing box from hand to hand, recomputed per shot from the two actor positions; reads instantly as "tied".
- Letters built from boxes on signs: check N, S, Z with a still; a mirrored diagonal is the usual mistake (N = two bars + one diagonal rotZ=-63).
- Never put a walrus `:=` inside a call argument in the generator; a negative `lag` on a vfx breaks it (use 0).

### [VN] health-bars (ep 16, 2026-12-08)
- HP / HPITEMS helper (projects/vn/health-bars/make_story.py): a 10-notch bar over a head (green >= 7, yellow >= 4, red), with follow= for walkers.
- A bar sits ~2.2 units above the face. A "bar close-up" aimed at the bar (target y 6.6) puts the face under the caption. Frame bar + face with target y ~5.0 and the camera ~7 units away: bar near the top, face in the upper half.
- Shots at a sink or counter show backs: turn the person three-quarter to the camera (yaw toward it) and let the counter sit beside them.

### [VN] Cross-posting (2026-12-09)
- TikTok Studio upload: hidden file input on /tiktokstudio/upload; caption box = click, ctrl+a, Delete, type; hashtags typed one at a time with a trailing space. Cover: Edit cover → hidden "Upload cover" input → Save. Schedule radio, then the date calendar and a wheel time picker: click a visible hour (repeat to step further), scroll the minute column up to 00. If "Continue to post?" appears (content check still running), press Cancel and wait; never "Post now".
- Meta Business Suite reels composer: the video and thumbnail file inputs are created on click; capture them in JS, then upload. Thumbnail is under "Hình thu nhỏ" → "Tải hình ảnh lên". Tiếp, Tiếp, then "Lên lịch"; click the hour and minute fields separately to type them. Asia/Jakarta = GMT+7.
- [VN] Batch scheduling 2026-12-12 (13 eps x 3 platforms), what worked:
  - YouTube Studio: open the upload dialog with `#create-icon` → "Tải video lên" (no reload); `#second-container-expand-button` opens the schedule; dialog title is `div#title`; `#done-button` only when its label is "Lên lịch"; success = `ytcp-video-share-dialog` OR `ytcp-uploads-still-processing-dialog` saying "lên lịch". Check the share dialog says "Đã lên lịch" (a stale "Đã đăng video" can linger).
  - Meta reels composer: the share step defaults to "Chia sẻ ngay": click the "Lên lịch" tab first. After it, reset scroll to 0, then date field (436,247) → calendar day cells (Dec 2026 row 13-19 at y 380, x 318/344/370/396/422/448), hour (619,247), minute (640,247), playlist switch (856,349) → dropdown (582,421) → "Ngày kì lạ 😱" (312,460). The image input ref is 251 or 249: `find` it each time. Wait for "Tiếp" to be enabled (video upload can sit at 95 %) before pressing it. Check the month calendar in Công cụ lập kế hoạch afterwards.
  - TikTok Studio: refs are stable (video input ref_99, cover input ref_334). Date and time are buttons: `button.DatePicker__day` and `.TimePicker__column` buttons (click by text in JS); then wait for two "No issues found" before Schedule. The posts list is virtualised: scroll in steps to read every scheduled date.
- TikTok "Content check lite" can hang 15+ min; it is optional: switch it off and schedule (music check must pass).
- TikTok caption format (all eps): "<title> | Roblox Story <premise + question> #roblox #robloxstory #robloxvietnam #dauhuday #xuhuong". No #shorts/#shortsviral/#viral. TikTok captions are editable only within 7 days of posting, once a day; pinning a video is phone-app only.
- Thumbnails (2026-12-09): replaced the per-video ffmpeg bottom banner (y 800-1050, cut by the TikTok 3:4 grid and under
  the YouTube shelf title) with `scripts/make_thumb.py` + the `Thumb` composition. First try put the text at 44-70 %:
  it covered faces, because the engine frames faces at 30-50 % of the height. Text now sits at 57-80 % over the body;
  pick a wide-ish frame (`--pick`) where the face is high. Checked on health-bars at 1.6 s: face and bars clear in all crops.
- Facebook: every new Reel goes into the playlist "Ngày kì lạ 😱" (Business Suite → Nội dung → Danh sách phát). Pinned post = Bút Chì Thần.

### [VN] World opening (2026-12-09, owner)
- Episodes 13-16 opened with "tớ" + a morning event ("Tớ mở cửa lớp…", "Sáng nay…", "Cả thị trấn nắng…", "Tớ và Bin…").
  The owner wants every episode in the original format: "Ở thế giới này, …" / "Ở thị trấn này, …" + the law for everyone.
  Cause: script_check guessed the "time-travel" family from a first-person opening and skipped the check, and the
  other CHECK lines were waved through. Now the family defaults to world and the opening checks are marked (RULE),
  for both script.txt and script.vi.txt.
- How to turn an event premise into a world law: "Sáng nay trên đầu mọi người hiện thanh máu" -> "Ở thế giới này, ai cũng
  có một thanh máu trên đầu." The hero is then the exception or the worst case (his bar is invisible, or he is the only
  one who can see them), and the story's event comes at the turn (~35-45 %), not in the first line.

## Built in

- **Scenes are too still / frames too empty** (first two tests): push-ins of 15-25 %, crowds and effects in every shot. Camera rose from 48 to 78 and detail from 50-56 to 75 on rain-liars. Now the default in the story helpers (`projects/rain-liars/make_story.py`).
- **Pauses too long:** `scripts/tighten_pauses.py` shortens them in the recording.

## 2026-12-11, VN eps 17-20 (sky-fish, dream-market, moon-train, flying-books)
- [VN] New vfx in `src/engine/vfx/wonder.ts`: `skyFish`, `whale`, `orbs` (+ `fall: true` for a shower coming down),
  `moonFace` (a moon with a sleepy face: bright/eyes ramps, snore pulse), `moonTrain` (carriages along a polyline rail),
  `books` (flapping-cover books: school / stream / gather / land / vortex). New accessories: `mask`, `catTails`, `beard`,
  `lanternHead`, `bunnyEars`, `beak`. Saved in the library as creatures/characters for both channels.
- A vehicle parked with `moonTrain` (f0 -1, f1 0) sits with its HEAD at the path's end: centre the path on the frame
  (e.g. x -24..12), or the carriages are off screen in a portrait shot (half-width visible at 18 studs is only ~5 studs).
- Self-lit things (moon disc, train windows, open book pages, rabbit white sleeves) blow out under the night bloom:
  emissive ≤ 1 and halo ≤ 0.35; give huge paper surfaces glow ~0.05.
- A flat object as big as a house (open book s=8) reads only from above: camera high (y 15) looking down at it.
- A mirror reads best side-on: the character and the reflection in profile facing each other across a thin glass plane.
- Moving things need mid-shot stills, not only the storyboard frame (shot start): ride-up / every-roof trains were off
  frame at the storyboard instant but fine at 50 %.

## 2026-12-11, VN eps 21-23 (seed-houses, hiccup-dragon, rainbow-bridge)
- [VN] New vfx in `src/engine/vfx/nature.ts`: `growHouse` (grows from a seed, eaten from the top), `motherTree` (houses bloom
  on branches), `sleepDragon` (a mountain-sized dragon: breathe, one eye opening, hiccup jolts, sneeze gust), `rainbow`
  (a walkable arc: grey / greyFrom→greyTo, drain band by band, g0/g1 grows it out). New accessories `rainbowHair`, `wings`, `shell`.
- `lift` adds to `y`. A walk along an arc (path + absolute lift keys) must NOT also get the start height as `y`, or the
  walker floats at twice the height (`ACT` in rainbow-bridge/make_story.py drops `y` when a path is given).
- A sloped prop (a slide, a branch ramp) built from one rotated box leaves a walker hovering or sunk: build it from
  ~60 short flat boxes along the line and ease the lift "linear", and film the slide from its foot, facing the rider.
- FIXED 2026-12-12: shoes rendered apart from the legs when an actor was lifted or rolled. Cause: in build.ts
  `shoe.add(mesh).position.set(...)` positioned the GROUP (add() returns the parent), so toe, sole and laces sat 1.79
  below the leg, normally hidden under the ground. Every character now shows its full sneaker; lifted actors are safe.
- Big dark storm clouds as boxes read as black blocks: use grey ~#6a6e7a with opacity 0.85 and keep them well behind the
  actors; night storm looks need hemi ≥ 2 so a black-feathered character still shows a face.
- Thumbnail: a dot-below letter (Ọ, Ạ) on the FIRST line is hidden by the second line's outline: keep line 1 free of
  dot-below marks (e.g. "TRỒNG NHÀ / BẰNG HẠT GIỐNG?!").

## 2026-12-11, VN eps 24-26 (lantern-forest, singing-desert, mirror-city)
- New vfx in `src/engine/vfx/realms.ts`: `lanternTree` (lanterns per person, dark/eat/purple/silver phases), `lantern`
  (a single one with a face, tears, path), `shadowBeast` (grows, opens, swallows, shatters into fireflies), `camel`
  (glass or plain, walks a path), `glassSerpent` (rises, sucks sound, belly glows, coughs, curls), `bigMirror`
  (see-through with `opacity`, cracks spread/heal), `clock` (hands run backwards with negative speed).
- Actor flag `mirror: true` = a left-right flipped double (reel.ts flips root scale x). For a person + reflection pair,
  put both at the same x, the mirror plane between them, and film over the real person's shoulder (`PAIR2`/`OVER` in
  mirror-city/make_story.py). A shot from behind the mirror shows only backs: avoid it.
- Glowing silver/white lanterns and glass edges blow out under the bloom: silver at about 0.75 brightness, glass
  edge emissive ≤ 0.9, held lanterns size ~0.65.
- A camel rider: there is no sit clip; stand the rider on the saddle top (`y` ≈ 6.9 at size 1) with the same path as the camel.
- Wide establishing shots with the hero tiny in the frame lose the hook: the first shot keeps the narrator within ~20 studs
  of the camera, the strange world behind him. Characters facing away (yaw 180 toward a far-off serpent) read as backs
  of heads: turn them three-quarter to the camera (yaw ~20) and let `look` carry the direction.

## 2026-12-12, VN eps 27-29 (snow-globe, thunder-pets, walking-islands)
- New vfx in `src/engine/vfx/tales.ts`: `snowGlobe` (dome sky, crack0/1, heal0/heal1 ice web, tilt, shake, mist, base),
  `snow` (with swirl), `warmlings` (roam / pour / huddle / home), `bolts` (one lightning pet or a flock: swarm / suck /
  dive / freeze + look), `stormKing` (face, mouth, lightning crown, strikes, shrink), `walkingIsland` (legs, seaY, sink,
  stuck, pace, face with open / wink), `jellyfish` (bell, ribbons, sleeping eyes, roll, bubble).
- Three.js: `group.add(x)` returns the group, never chain `.position` on it (the shoe bug above).
- A dome around the set: the far house row of nightField jitters ±15 in z; keep it clear of props (it hid the tower).
  Hide the wooden base (`base: false`) in inside shots, or a wobble lifts it into frame.
- Cracks, ice and long bolts blow out under bloom: crack emissive ≤ 0.35, big bolts (len > 5) emissive ~1.1, halo ≤ 6.
- A face on a puffy cloud must sit in front of the puffs (z > their radius) or it disappears.
- Islands: standing actors on an island of size S use y = 11.2·S (seaY 5·S); cameras on them must target that height.
- A scale-14 actor works as a giant behind glass; lower it (y < 0) when its face must be at eye height.

- A creature hidden under an opaque sea plane reads only as a glow (Bà Sứa Mật in ep 29): next time raise part of it above
  the surface (eyes or a dome) in the reveal shot.
- Thumbnails: words cover the middle third; a hero's face in the middle is lost. Pick a frame whose wonder sits in the top
  third (Storm King, the cracked dome, an island on legs).

### Thumbnails: big text (2026-12-12, owner: "chữ cần to, hit")
- Old covers had 2 long lines fitted to the width, so text came out ~80-100 px on 720x1280 (e.g. "ĐÒI LẠI SÉT?!" 13
  characters -> 79 px). Text size is set by the longest line, so the fix is fewer words per line, not a bigger cap.
- `scripts/make_thumb.py` now measures each line with the real font (PIL, Segoe UI Black for VN, Yu Gothic Bold for
  JP), fills ~92 % of the width (max 150 px, punch 175 px), places them (bottom band 52-80 %, optional top band 13-29 %)
  and passes size/y/tilt to `src/remotion/Thumb.tsx`. Stroke 13 % of the size, hard drop shadow, punch tilted -3 deg.
  Lines under 110 px are flagged SMALL. Test: thunder-pets, old 80/104 px vs new 137-169 px (`out/_tests/thumb-big/`).
- ffmpeg 9 (imageio-ffmpeg) needs the drive colon escaped in drawtext: `fontfile='C\:/Windows/Fonts/...'`; the `--pick`
  sheet failed without it.
