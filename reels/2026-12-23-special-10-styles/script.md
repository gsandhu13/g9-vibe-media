# SPECIAL: One Rainy Walk, 10 Animation Styles (g9.vibe, 2026-12-23)

## Director's Brief
- **The one feeling:** delighted surprise: "wait, it's the SAME kid... and it keeps changing!" and then a little warm glow when the rainbow appears.
- **Character (original):** a small kid in a yellow raincoat with the hood up, red boots, navy leggings, rosy cheeks, carrying a white paper boat. One shared skeleton (`web/shared.js`) drives every style, so the silhouette, proportions, colours and props never change.
- **Format:** 1080x1920, 30 fps, 38.2 s. Music 110 BPM in 3/4. Hook = 3 beats (1.64 s), each style = 6 beats (3.27 s), end card = 7 beats (3.82 s). Every style cut lands exactly on a downbeat (by construction: cut times = HOOK + k x 6 beats).
- **Continuity:** one continuous story clock `s` (0-10). Each style renders the same pose, the same world position and the same camera at the cut, so every change is a **matched cut on motion**, dressed with a 6-frame diagonal light-wipe that travels the same way the kid walks (left to right).
- **Camera:** one continuous Catmull-Rom camera track that follows the kid, slow push-in over the whole reel (zoom 1.00 to 1.075, plus an extra push on the rainbow), gentle handheld drift, and 2D parallax (far buildings at 0.55 speed). Never locked off.
- **Light:** one warm key from upper left on every style; the kid is the most saturated element (yellow + red against desaturated blue/grey rain worlds); rim light on 3D Film and Clay; vignette on all.
- **Secondary motion:** rain on every frame (density follows the story), puddle ripples, drifting clouds, bobbing boat, breathing title, pulsing progress dot.

## Shot list (beat by beat)
| Time | Beat | Style (Lemo-Opuscar reference) | What moves | Camera | Heard |
|---|---|---|---|---|---|
| 0.00-1.64 | HOOK | all 10 as vertical strips | The kid's close-up is built from 10 strips, one per style, sliding in with overshoot; "1 RAINY WALK" pops on beat 1, "10 ANIMATION STYLES" on beat 2 | slow push and drift per strip | VO "One rainy walk, ten animation styles. Watch the kid change." Rain bed, marimba pickup G-A-B, riser |
| 1.64-4.91 | 1 Rain starts | **Clay**: Three.js rounded meshes, fingerprint bump map, 12 fps stop-motion with jitter | Kid under the awning looks up as rain thickens, then starts to walk | slow follow | splash+whoosh on cut; marimba melody |
| 4.91-8.18 | 2 Walks out | **Anime**: `cel-anime-80s` (hard cel shadow + highlight crescents, coloured outlines, glowing windows, speed-line burst, scanlines, 12 fps) | walk cycle with arm swing and coat flare | follow | synth-pop melody + drum machine |
| 8.18-11.45 | 3 Spots a puddle | **Pixel**: `pixel-rpg` (180x320 framebuffer, palette quantize + Bayer dither, x6 nearest-neighbour, RPG "!" emote) | kid slows, "!" pops, points at the puddle, starts to crouch | follow | chiptune square lead + arpeggio |
| 11.45-14.73 | 4 Crouches with the boat | **Vector**: `flat-space-explainer` / `swiss-motion` (flat fills, one shade step, two hard rings around the sun disc, rounded rain dashes) | crouch with anticipation, boat brought forward | slow push | clean plucks (Karplus-Strong) |
| 14.73-18.00 | 5 Sets it on the water | **Comic**: `manga-panels` / `comic-history` (ink outlines, halftone shading, Ben-Day sky, panel border, boiling "SPLASH!" lettering) | arm reaches, boat touches water, splash droplets | push | brassy stabs; splash SFX on the touch frame (s=4.55) |
| 18.00-21.27 | 6 The boat drifts | **3D Film**: stylized feature-animation look (physical materials, clearcoat boots/raincoat, warm key + cool rim, wet reflective street, depth of field, glossy streaking raindrops, fog) | boat drifts and bobs, kid watches | follow | orchestral pad + flute lead |
| 21.27-24.55 | 7 Wind pushes it | **Cartoon**: `midcentury-toon` (colour planes, horizon line with gaps, fills printed off-register re-rolled on twos, broken ink line, grain) | wind swirls, leaves fly, coat flaps, boat speeds away, kid stands up worried | follow | jazz organ + walking bass, wind gust |
| 24.55-27.82 | 8 The kid chases it | **Low-Poly**: `lowpoly-island` (flat-shaded faceted meshes, icosahedron clouds, orthographic camera at a raised angle) | anticipation lean-back then run, splashing footsteps | track | soft synth; footstep splashes on each foot strike |
| 27.82-31.09 | 9 Boat catches on a leaf | **Watercolor**: `watercolor` (paper texture, translucent washes with bleed, darker edge strokes, boiling at 8 fps) | boat bumps the leaf and wobbles (damped), rain begins to stop | push | piano; soft bump on the hit frame (s=8.12) |
| 31.09-34.36 | 10 Smiles under a clearing sky | **Brick**: `brick-toy` (generic studded bricks, plastic sheen, blocky original figure, on twos; rainbow builds brick by brick) | kid lifts arms and smiles, clouds part, rainbow appears | push-in | toy xylophone |
| 34.36-38.18 | END | grid of all 10 | last frame shrinks into cell 10 while cells 1-9 pop in; highlight cycles 1-10 | slow zoom | VO "Which one is your favourite? Comment the number." C-major resolve, pops |

## Overlays
- Label top-left (e.g. "3/10 · PIXEL"), slides in with overshoot on each cut; 10-dot progress row under it. Both sit at x 48-460, y 196-320 (clear of the logo zone x 860-1080, y 190-390).
- Captions: word-timed from the ElevenLabs alignment, centred at y 1470 (1528 on the end card), inside the safe area.
- G9 logo (Drive Logo-White.png, 150 px overlay) top-right at x=W-w-40, y=190, added as the last ffmpeg step.

## Toolkit
- Lemo-Opuscar STYLE.md files read for technique: cel-anime-80s, pixel-rpg, flat-space-explainer, swiss-motion, manga-panels, comic-history, midcentury-toon, lowpoly-island, watercolor, brick-toy.
- Three.js r170 (Clay, 3D Film with BokehPass DOF, Low-Poly, Brick), Canvas 2D (the 6 drawn styles), Playwright frame stepping.
- Librosa beat check on the synthesized music (cuts vs detected beats logged in compliance.md).
- Music, rain, splash/whoosh SFX: all synthesized in Python (numpy/scipy). No paid AI tools, no Suno/vidIQ credits.
- Not used: Rapier (splash droplets are analytic ballistic arcs), pixelfx, ComfyUI, Blender (not needed; saves RAM/time).

## VO
- Voice: Gagan (ElevenLabs cloned voice, eleven_multilingual_v2, stab 0.5 / sim 0.8 / style 0 / boost on / speed 1.0), one sentence pair per request.
- Hook: "One rainy walk, ten animation styles. Watch the kid change."
- End: "Which one is your favourite? Comment the number."
