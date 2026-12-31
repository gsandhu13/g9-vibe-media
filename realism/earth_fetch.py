#!/usr/bin/env python3
"""Cut a real-Earth region (NASA Blue Marble NG imagery + land mask + topography) for earth_shot.py.

Usage: python3 earth_fetch.py <lon0> <lat0> <lon1> <lat1> <outdir>
  e.g. python3 earth_fetch.py -84.5 40.8 -74.5 46.8 work/greatlakes   (Great Lakes / Niagara)

Source: github.com/Lighting-and-Thunder/nasa-earth-udim-textures (Git LFS, served by
media.githubusercontent.com, reachable from the runs). 8 UDIM tiles of 90x90 degrees:
  1001..1004 = lat -90..0, lon -180..-90 / -90..0 / 0..90 / 90..180 ; 1011..1014 = lat 0..90, same columns.
Albedo 21600 px per tile (240 px/deg, ~460 m/px), Watermask 21600 (WHITE = LAND, black = water),
Topography 10800 (8-bit, relative height).
Imagery is a WINTER month (snow over Canada and the northern US). Never paint it out: it is real.
Credit in the description: "Earth imagery: NASA Earth Observatory (Blue Marble Next Generation)".
Writes albedo.jpg, land.png, height16.png (smoothed, 0..1), meta.json into outdir.
"""
import sys, os, json, math, urllib.request
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
Image.MAX_IMAGE_PIXELS = None
BASE = 'https://media.githubusercontent.com/media/Lighting-and-Thunder/nasa-earth-udim-textures/HEAD/UDIMS/'
CACHE = os.path.expanduser('~/.cache/g9earth'); os.makedirs(CACHE, exist_ok=True)

def tile_path(kind, udim):
    ext = {'Albedo': 'jpg', 'Watermask': 'png', 'Topography': 'tif'}[kind]
    p = f'{CACHE}/{kind}_{udim}.{ext}'
    if not os.path.exists(p) or os.path.getsize(p) < 10000:
        urllib.request.urlretrieve(f'{BASE}{kind}/{kind}_{udim}.{ext}', p)
    return p

def cut(kind, lon0, lat0, lon1, lat1, ppd):
    """Stitch the needed tiles and crop. ppd = pixels per degree of that layer."""
    W, H = int(round((lon1 - lon0) * ppd)), int(round((lat1 - lat0) * ppd))
    out = Image.new('RGB' if kind == 'Albedo' else 'L', (W, H))
    for col in range(4):
        for row in range(2):
            tl0, tl1 = -180 + 90 * col, -90 + 90 * col
            ta0, ta1 = -90 + 90 * row, 90 * row
            ix0, ix1 = max(lon0, tl0), min(lon1, tl1); iy0, iy1 = max(lat0, ta0), min(lat1, ta1)
            if ix0 >= ix1 or iy0 >= iy1: continue
            im = Image.open(tile_path(kind, 1001 + col + 10 * row))
            box = (int((ix0 - tl0) * ppd), int((ta1 - iy1) * ppd), int((ix1 - tl0) * ppd), int((ta1 - iy0) * ppd))
            out.paste(im.crop(box), (int((ix0 - lon0) * ppd), int((lat1 - iy1) * ppd)))
    return out

if __name__ == '__main__':
    lon0, lat0, lon1, lat1 = map(float, sys.argv[1:5]); od = sys.argv[5]; os.makedirs(od, exist_ok=True)
    alb = cut('Albedo', lon0, lat0, lon1, lat1, 240)
    alb.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2)).save(f'{od}/albedo.jpg', quality=95)
    cut('Watermask', lon0, lat0, lon1, lat1, 240).save(f'{od}/land.png')
    h = np.array(cut('Topography', lon0, lat0, lon1, lat1, 120)).astype(np.float32)
    h = np.array(Image.fromarray(h).resize(alb.size, Image.BICUBIC))
    h = gaussian_filter(h, 4); h = (h - h.min()) / max(h.max() - h.min(), 1e-6)
    Image.fromarray((h * 65535).astype(np.uint16)).save(f'{od}/height16.png')
    latc = (lat0 + lat1) / 2
    json.dump({'bbox': [lon0, lat0, lon1, lat1], 'km_w': (lon1 - lon0) * 111.32 * math.cos(math.radians(latc)),
               'km_h': (lat1 - lat0) * 110.57}, open(f'{od}/meta.json', 'w'))
    print('ok', alb.size, od)
