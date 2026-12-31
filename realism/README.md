# REALISM KIT (Gagan, 2026-12-31: "make them as real as possible: objects, buildings, roads, rivers, anything")

Every picture should look like the real place or the real thing. Use REAL DATA first, real-photo textures
second, and drawn graphics only for labels, numbers and arrows on top. Tested in a run workspace on
2026-12-31: the shell reaches only GitHub (incl. Git LFS media), Hugging Face and package registries.
Satellite tile servers, Wikimedia, Poly Haven's own site, AWS open data and OSM servers are BLOCKED.

## What is reachable, and what to use it for

| Need | Source (reachable) | Licence / credit |
|---|---|---|
| Real Earth from 35 km to orbit: lakes, coasts, mountains, snow, deserts | NASA Blue Marble NG via `realism/earth_fetch.py` (GitHub LFS repo Lighting-and-Thunder/nasa-earth-udim-textures), ~460 m/px, + night lights (`Nightlight_*`) | Public domain; credit "NASA Earth Observatory" |
| Real terrain height, closer (zoom 8) | HF dataset `PeakNav/global-elevation-aster-slippy-tiles-tar-gz` (ASTER GDEM v3 + national DEMs) | Apache-2.0 pack; credit "ASTER GDEM: METI and NASA" |
| Real roads, areas, places (vector) | HF `PeakNav/global-openstreetmap-extraction-slippy-tiles-tar` (PBF_HIGHWAYS, AREAS, POI, zoom 7-8) | ODbL; credit "© OpenStreetMap contributors" |
| Real coastlines, rivers, lakes, borders, cities, roads (vector, worldwide) | Natural Earth on GitHub raw: `nvkelso/natural-earth-vector/master/geojson/ne_10m_*.geojson` | Public domain |
| Real-photo surface materials: asphalt, grass, rock, sand, brick, concrete, wood, metal | HF `hanshuo123i/polyhaven-textures-1k` (`material-index.jsonl`, 877 PBR sets: colour, normal, roughness, height) | Poly Haven CC0 |
| Real outdoor lighting and skies (HDRI) | HF `leodriesch/open-hdri-1k` (`train.csv` lists 3,491 EXR maps with tags: sunny, overcast, sunset, urban...) | CC0 |
| Real spacecraft, rovers, telescopes, asteroids | HF `codepawl/nasa-3d-glb` (`metadata.jsonl`; use `engine/` GLBs in Blender) | NASA media guidelines: no NASA logo/meatball, no endorsement implied; credit "NASA 3D Resources" |
| Physically correct sky and sun | Blender Sky Texture `MULTIPLE_SCATTERING` (bpy 5.3 is installed) | built in |

NOT usable: anything with an unknown or non-commercial licence (e.g. HF `sislaboratory/owm-earth-textures`
licence unrecorded, `sshh12/planet-textures` CC BY-NC). No AI-generated "photos" of real places or people
presented as real. No real people's faces.

## Recipes

1. **Orbit / aerial push-in to a real place** (tested): `python3 earth_fetch.py lon0 lat0 lon1 lat1 work/r`
   then `python3 earth_shot.py work/r out.png t shot.json 720 1280 14` per keyframe (see the docstring for
   shot.json). ~35-120 s a frame on 2 CPUs, so render 8 keyframes/s and make 30 fps with
   `ffmpeg -i k_%03d.png -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1080:1920:flags=lanczos"`.
   Keep the camera at 35 km or higher: below that the 460 m/px imagery goes soft. The marker's screen
   position is written to `<frame>.json` so 2D labels can sit exactly on it.
   Lessons from the first test (2026-12-31): make the region box reach ~300 km past everything the camera
   sees (horizon included) or the edge of the data shows; water roughness 0.28 / specular 0.35 keeps the sun
   glint soft (0.1 blows it out to a white block); 540x960 keyframes at 16 samples take ~33 s each and upscale
   well; draw labels AFTER interpolation so text stays sharp.
2. **Close-ups of towns, roads, rivers, borders** (below 35 km): build the place from REAL vector data:
   OSM roads from the PeakNav tiles or Natural Earth, river and coast lines from Natural Earth, extruded
   terrain from ASTER tiles; surfaces with Poly Haven asphalt/grass/water/rock textures; light with a
   matching HDRI. Shapes and positions must match the real map. Generic buildings are allowed only as
   simple real-scale blocks textured with real materials, never invented landmarks.
3. **Objects and machines** (How It Works): model in Blender at real dimensions, Poly Haven materials
   (metal, plastic, rubber, glass), HDRI studio or outdoor lighting, soft shadows, depth of field.
   Space: NASA GLB models; planets with real NASA imagery only where the licence is clear.
4. **Finish every realistic shot like a camera**: AgX view, gentle motion blur on moves, slight lens
   vignette, real light direction consistent across shots, no pure-black shadows, no plastic-looking
   flat colours. Labels and arrows stay crisp 2D on top, inside the safe zones.

## Limits to say honestly in the report
- Sharp close-up satellite photos (10 m Sentinel-2, aerial photos) are not reachable from the runs.
  If Gagan allows these hosts in his network settings, add them here: `sentinel-cogs.s3.us-west-2.amazonaws.com`
  (Copernicus Sentinel-2, free incl. commercial), `copernicus-dem-30m.s3.amazonaws.com` (30 m terrain),
  `overpass-api.de` (live OSM buildings), `dl.polyhaven.org` (2-4K textures and models), `upload.wikimedia.org`.
- The Blue Marble month in this copy is winter: snow on Canada/northern US. It is real; never paint it out.
