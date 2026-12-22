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

kit.py = newer shared layer on kidlib (lyrics strip, logo, camera, pop words, render loop): start new songs with `from kit import *`. fruit.py (kitchen) and penguins.py (snow) are finished examples; never reuse those scenes either.
lines.py now times each word by its own letters. Older bus.py/bath.py were timed with the previous version.
`render.sh script.py frames out.mp4` renders in 2 processes and muxes song.mp3. `host.sh slug video thumb title` pushes the orphan branch kids/<slug> and checks HTTP 200. Save the Suno alignment/analysis JSON with `_save_result_to_file`.
