# G9 song video toolkit

ledger.json = download count, queues, finished songs. Read it first, together with seo.md (keywords and titles for an English-speaking audience; follow it for every title, description and tag, and where it differs from other instructions about titles, seo.md wins); update and push it right after every download and every scheduled post.

## Pipeline (both channels)
1. Suno: `audio-listen` BOTH versions (tag "G Nine Media"/"G Nine Kids" heard near the start? lyrics complete and in order? glitches? clean ending? score). Use the better one. Below 8/10 or a cut-off ending: make a new take (song credits), don't unlock.
2. Limit: count this month's `downloads` in ledger.json. 20 already? Don't download; report and stop. Otherwise `audio-download` (mp3, confirm true), then add the title to the ledger and push at once.
3. Save `audio-lyrics-alignment` -> align.json, `audio-analysis` -> beats.json, mp3 -> song.mp3 (host suno-data-uploads.s3.amazonaws.com). `python3 lines.py` prints line times. The first token can hold the tag plus the first letter of verse 1, so check the first lyric line's true start in align.json and override it (see `L[1][0][1]=` in kids/kidlib.py).
4. Draw NEW scenes for every song. Test on stills (`still t1 t2 ...`), LOOK at a contact sheet, fix overlaps/hidden faces, then render in 2 processes and concat.
5. Mux: loudnorm I=-15 TP=-1.5, AAC 256k, +faststart. Check duration, blackdetect, silencedetect, word/onset offset 0.
6. 1280x720 thumbnail: 1-3 big words, clear faces, logo top right. Look at it.
7. Host on its own orphan branch (kids/<slug> or music/<slug>), check HTTP 200, then schedule in Metricool.

## Setup
pip install --break-system-packages cairocffi opencv-python-headless numpy pillow
Kids font: npm i @expo-google-fonts/baloo-2, copy the 800ExtraBold ttf to ~/.fonts, fc-cache -f
Vibe font: npm i @expo-google-fonts/fraunces (render.py reads node_modules/@expo-google-fonts/fraunces)

## vibe/ (g9 vibe, 1080p one-line-art lyric video)
art.py = scenes as one continuous path (0..1200 x 0..620, enter/leave at y=560). render.py = SC list (scene, start, draw end), DUR, title/end cards. Navy night look, cream line, amber glow on the word being sung.
## kids/ (G9 Kids, 1080p cartoon)
kidlib.py = shared drawing helpers and characters (bear, duck, bunny, bus, house, tree, face, txt). bus.py and bath.py = finished examples: copy the approach, never the scenes.

kit.py = newer shared layer on kidlib (lyrics strip, logo, camera, pop words, render loop): start new songs with `from kit import *`. fruit.py (kitchen), penguins.py (snow) and farm.py (farm; animals in farmkit.py) and moon.py (night lullaby; soft dissolves, helpers in moonkit.py; `logo_fade` takes a fade colour, use night blue for bedtime songs) are finished examples; never reuse those scenes either.
lines.py now times each word by its own letters. Older bus.py/bath.py were timed with the previous version.
dino.py + dinokit.py (dinosaur valley, beach, night nest; dinosaurs with stomping feet, turns, bows) and abc_picnic.py + abckit.py (picnic pages that slide sideways; 26 alphabet pictures, sitting/standing friends) are finished examples too (2026-12-24); never reuse those scenes. Don't name a script abc.py unless it is loaded by path (it hides Python's own abc).
`render.sh script.py frames out.mp4` renders in 2 processes and muxes song.mp3. `host.sh slug video thumb title [snippet.mp4 cover.jpg]` pushes the orphan branch kids/<slug> and checks HTTP 200. Save the Suno alignment/analysis JSON with `_save_result_to_file`.
puddle.py + rainkit.py (rainy day: raincoat friends, wet puppy, snail, worm, dancing raindrops, puddle splashes, drop-shaped scene wipe) and brush.py + brushkit.py (bedroom, bathroom, close-up smiles with teeth, toothbrushes, tooth friends, bubble wipe) are finished examples too (2026-12-25); never reuse those scenes. Friendly teeth: rounded, a gap with the tongue showing, highlight in light blue (yellow looks dirty).

## CINEMATIC STORY STYLE (Gagan, 2026-12-22): the standard look for every new g9 vibe / G9 Media song. Replaces the one-line-art look.
Why: in vidIQ's breakout list, illustrated story videos for songs ran 17x and 21x their channel's normal views. Small sample: treat it as a direction, and adjust from our own results.
`vibe/cine.py` = engine, `vibe/porch_cine.py` = finished example (copy the approach, NEVER its scenes). Copy cine.py, logo.png, fonts/, lines.py next to the new song script with align.json and song.wav (48 kHz stereo).
- Painted anime skies, cel-shaded clouds, a real story with 1-2 recurring characters, moving camera with parallax, light that breathes with the music (`Music.level/kick`), words lighting up as sung.
- Write a story board first: 8-14 different shots for a full song, a new shot every 6-10 s and on every section change; same character clothes throughout; colour changes with the mood (verse calm, chorus brightest, bridge darkest, last chorus sunrise or warm). Repeated choruses get new shots or a new time of day.
- First 3 s: the strongest picture, moving, with the song title. No slow logo intro.
- Match place and palette to the genre: country = farm, road, porch; island pop = beach, boats, palms, neon sunset; R&B = rainy city, car, phone glow, rooftop. Draw what you need with cairo; add reusable shapes to cine.py.
- Characters from behind, side or silhouette. No likeness of a real person, no copyrighted characters.
- No whole-screen flashing. Keep lyrics off faces/characters: 9:16 words sit at 40% height, 16:9 at 88%. Keep Shorts text inside x 60-1020, y 300-1450.
- `python3 song.py still t1 t2 ...` and LOOK at every shot in both shapes before the render; `python3 song.py out.mp4` renders 16:9, with VERT=1 it renders 9:16.
- Opening "G9 Media presents", end card "Created and produced by G9 Media", logo top right on every frame, as before.

- `vibe/actors.py` (2026-12-23) = reusable moving parts on top of cine.py: jointed couple (`fig`, `dance`, `walkers`, `seated`, `act` places them), palm, clockface/hand, scooter, glitter, petals, `patch/paste/dyn` for small per-frame drawings. `vibe/halfpast_cine.py` = second finished example (14 shots, full song + snippet with VERT=1; needs beats.json). Never reuse its scenes.
- Memory: free each scene's layers when the shot changes (`_L.clear()` in `frame`), or a full-song render can be killed. If one half dies, render the missing frames with `part a b out.mp4` and concat. Keep the file under 100 MB (GitHub limit): about 3.8 Mbit/s for a 3-minute song. Check that nothing in the scene slides behind the logo when the camera zooms.
- `vibe/city.py` (2026-12-25) = rainy-city parts on top of actors.py: side-view people in coats (`coat`: walk, sit, wind, scarf, phone in hand), typing `dots`, chat `bubble`, `phone`, `umbrella`, `moonphase`, `windows`, `steam`. `vibe/threedots_cine.py` = third finished example (16 shots + snippet). Never reuse its scenes. `vibe/host.sh` hosts on music/<slug> (set TRAILER).
- `vibe/winter.py` (2026-12-27) = snowy-town / New Year parts on top of actors.py: winter-coat people from the side (`wc`) and back (`bk`), skating `glide` and walking `step`, gold paper star `gstar`, `confetti`, `fireworks`, `snow`, `gables`, `tower`, `pine`, `bulbs`, `crowd`, `mitten`, `streetcar`, and `followsign` = the FOLLOW CARD as a hanging sign (rows of icon + text). `vibe/confetti_cine.py` = fourth finished example (21 shots + snippet). Never reuse its scenes.
- `vibe/country.py` (2026-12-29) = farm / barn-dance parts on top of winter.py: old pickup (side `truck`, front `truckfront` with separate lamps and a driver), volumetric `beam`, `pool`, `lampflare`, hayfield `hay`, round `bale`, `fence`, `hallfront`, one-eyed `hound`, `flies`, firefly chandelier `chandpts`, couple seen from above `topdance`, palettes HE/SHE (young, middle, old), GROOM/BRIDE. actors.py now has cowboy hats (`cow`) and boots/shoes (`boot`) in the palettes, and `dance`/`walkers` take pm=, pw=. `vibe/hayfield_cine.py` = fifth finished example (32 shots + snippet). Never reuse its scenes. For 16:9 keep feet above 78% height when a lyric line needs two rows. VERT=1 SNIP=0 previews full-song shots in 9:16.
- `vibe/oceanroom.py` (2027-01-01) = sea and painted-room parts on top of winter.py/country.py: live waves with foam (`wav`), curling breaker (`breaker`), painted sky + sea (`OV`), small live sea for windows and rooms (`mini`, `inset`), ragged wall paint (`ragged`, `through`), brush texture (`boil`), cardboard moon, broom palm, sofa, paint tin, fish, whale, paper plane, snowy windows/cars, desk lamp. `vibe/ocean_cine.py` = sixth finished example (33 shots + snippet; the follow card is a small cardboard sign). Never reuse its scenes. Raised arms: put hand targets about 100 up and 16 out, or they cover the face.
- RETENTION (2027-01-01, Metricool averages, no curves): typical viewers left full songs at 10-16 s (first verse) and snippets at 1-6 s; only Half Past You (island pop) held 40 s. So: sung hook within 3 s, chorus before verse 1, something impossible in frame 1, a snippet from the last chorus with a new shot about every 2 s. Compare Ocean in the Living Room with these numbers.
- YouTube posts through Metricool can fail after scheduling with "Quota exceeded ... Video Uploads per day" (evenings of 29, 30 and 31 Dec). Scheduled is not published: check the status after the post time. Cut songs so the spoken tag comes at 0.6-2 s, then confirm the tag with faster-whisper on the first 2.6 s alone.
- Render at CRF=15 (env var), then two-pass encode the joined file to about 4350k so 170 s stays under 100 MB. A long Suno intro can be cut at a bar line so the spoken tag comes at about 2 s: shift align.json and beats.json by the same amount.
- Ask audio-listen about the exact seconds where the alignment places the tag; a general question can miss it.
- needs_tag fix that worked: ask audio-create for a NEW 5 s section at the very start with only the spoken tag, not "add a tag in the intro" (that got buried). The result keeps the old audio, so if its lyrics alignment is "unavailable", use the original clip's alignment + the length difference. Check audio-listen hears the tag, trim repeats and silent gaps with ffmpeg.

## SNIPPETS: every new song gets one (Gagan, 2026-12-22)
KIDS SONGS: NO SNIPPETS since 2026-12-24 (Gagan). G9 Kids songs go on the G9 Kids YouTube channel only; ignore the kids lines below.
20-33 s vertical, starts ON a sung line of the catchiest chorus, one short hook line on frame 1 (who the song is for), last 3.5 s = `cta()` card "NEW SONG OUT NOW / title / Watch the full song / channel". cover = title over the best shot (`cover.py`).
- g9 vibe songs: render the chorus with VERT=1 from the same song script (S0,S1 = chorus).
- G9 Kids songs: `VERT=1 python3 promo.py video.mp4 start end "Title" "G9 Kids on YouTube" "NEW KIDS SONG" out.mp4`; run with STILL=2,18 first. Whole lines only: check start/end against the lyrics.
Host next to the full video on its branch as <slug>-snippet.mp4 and <slug>-snippet.jpg. Log each in ledger.json "snippets".

## REALISM KIT (2026-12-31)
Every map, place, object and space shot should look real: see `realism/README.md` (real NASA Earth imagery, real terrain, OSM/Natural Earth roads and rivers, Poly Haven CC0 photo textures, CC0 HDRI skies, NASA 3D models) and the tested tools `realism/earth_fetch.py` + `realism/earth_shot.py`.
