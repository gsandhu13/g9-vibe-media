# Compliance: SPECIAL "One Rainy Walk, 10 Animation Styles" (2026-12-23)

| Rule | Result | Evidence |
|---|---|---|
| Free / code-only (no paid AI video, no Suno/vidIQ credits) | ✅ | Three.js + Canvas 2D + numpy synth; only paid API = ElevenLabs VO (as specified) |
| Original character, same silhouette/colours/props in all 10 | ✅ | One shared skeleton (`web/shared.js`); contact sheet shows yellow hooded coat, red boots, paper boat in every style |
| Not a copy of the viral reel / known character | ✅ | Yellow coat (not red), house-lined street (no brick street), own face design |
| 10 styles in the right order, clearly distinct | ✅ | contact_sheet_10_styles.jpg: Clay, Anime, Pixel, Vector, Comic, 3D Film, Cartoon, Low-Poly, Watercolor, Brick |
| One continuous story across styles | ✅ | Story clock s=0-10: rain starts → walks out → spots puddle ("!") → crouches → SPLASH onto water → drifts → wind → chase → leaf → smile + rainbow |
| Matched cuts on motion, landing on beats | ✅ | Same pose/position/camera either side of each cut + 6-frame left-to-right wipe; cuts at frames 49,147,245,344,442,540,638,736,835,933,1031 = exact 6-beat grid at 110 BPM; Librosa beats within 12-47 ms (≤1.5 frames, librosa hop resolution) |
| Hook 1.5 s title card | ✅ | 0-1.64 s (3 beats): "1 RAINY WALK" / "10 ANIMATION STYLES", title visible from frame 0 |
| Labels 1-10 correct, no typos, safe zone | ✅ | "1/10 · CLAY" … "10/10 · BRICK" checked at every cut; pill at x 48-~460, y 196-276, dots y 310 (logo zone x 860-1080 / y 190-390 clear; bottom 20% clear) |
| 10-dot progress row | ✅ | Current dot yellow/pulsing, done white, future dim |
| End card grid 1-10 + "Which style is your favourite? Comment 1–10 👇" | ✅ | 34.36-38.18 s; QC found the slow zoom clipped cells 1 and 4 at the edges → zoom reduced, re-rendered, re-checked |
| VO: Gagan's ElevenLabs clone, hook + end only, full sentences | ✅ | voice vQ70GJ6PcQv8fQuQBJmx, eleven_multilingual_v2, settings as specified; 2 requests; one voice only |
| Word-timed captions + .srt, English only | ✅ | Captions from ElevenLabs character alignment; reel.srt (5 cues, overlaps fixed); text matches script exactly |
| Captions in sync | ✅ | Drawn from the same alignment times + VO offsets (0.12 s, 34.71 s) used in the mix |
| Music: one original melody, re-orchestrated per style, ~110 BPM | ✅ | 3/4 melody in C; marimba, synth-pop, chiptune, plucks, brass, pad+flute, jazz organ, soft synth, piano, toy xylophone |
| Rain ambience + splash/whoosh on every cut frame | ✅ | Splash transient placed at exact cut times (same timeline constants); plus boat splash at s=4.55, leaf bump s=8.12, wind gust, footstep splashes |
| Music ducks under VO | ✅ | Sidechain envelope, ~-8 dB under VO |
| Loudness ~-14 LUFS, peak ≤ -1 dBFS | ✅ | Final MP4: -14.5 LUFS integrated, -2.5 dBTP. QC found +1.6 dBTP after AAC encode on first try → added limiter + loudnorm TP -3, re-muxed, re-measured |
| Director rules (brief, easing, anticipation, follow-through, one key light, moving camera, SFX on action frame, never-still frame) | ✅ | script.md Director's Brief; lean-back anticipation before the run, damped boat wobble, coat flare; spline camera with push-in + parallax; rain on every frame |
| G9 logo on every frame, 150 px, x=W-w-40, y=190, last ffmpeg step | ✅ | Drive Logo-White.png → build_logo.py (173x198); overlay in final encode; checked frames 0, 560, 1144 (unobstructed). Audio was re-muxed afterwards with -c copy (video untouched) |
| Cover 1080x1920 (3x3 grid, "1 KID · 10 STYLES", g9.vibe) + grid crop | ✅ | cover.jpg (logo added), cover_grid.jpg 1080x1440; headline inside centre area and clear of logo zone |
| File size < 7.5 MB | ✅ | 6.37 MB, 38.18 s, video 1162 kbps 2-pass (min(2900, 52000/38.2-200)) |
| No black/blank frames | ✅ | All 1145 frames scanned (mean/std threshold): 0 flagged |
| No LEGO/Pixar/Disney or other brand names, logos, characters | ✅ | Grep of all sources/text: none; brick figure = own design (cube head with printed face, box hood with studs, no minifig head/hands); no studio named |
| QC frames inspected | ✅ | Every frame of the first second, 5 frames around each of the 11 cuts, every 15th frame (2 fps) elsewhere |
| Clean VO (not garbled) | ✅ | ElevenLabs alignment returned every character of both sentences in order, with natural timing (3.3 s and 2.3 s). Note: no separate Whisper pass was run |
