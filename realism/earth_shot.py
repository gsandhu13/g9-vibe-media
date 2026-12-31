"""Photoreal aerial/orbital shot of a real region (Blender/bpy, Cycles CPU). 1 Blender unit = 1 km.
Tested 2026-12-31: Great Lakes -> Niagara push-in, 720x1280 @ 14 samples ~ 35-40 s per frame on 2 CPUs.

Usage: python3 earth_shot.py <regiondir> <out.png> <t 0..1> <shot.json> [W H samples]
shot.json: {"target":[lon,lat], "start":{"back":150,"side":-45,"alt":85,"look_ahead":25},
            "end":{"back":88,"side":-10,"alt":50,"look_ahead":6}, "lens":30,
            "sun_elev":18, "sun_heading":150, "marker":true}
  back/side = km south/west of the target (negative side = west), alt = km, look_ahead = km north of target.
Writes <out.png>.json with the marker's screen position (0..1, y from top) for 2D labels.
RULES LEARNED: stay at alt >= 35 km (imagery is ~460 m/px; lower = blurry); the land mask is WHITE = LAND;
keep haze thin (0.0007) or the lakes go grey; render keyframes at 8 fps and interpolate (see README).
"""
import bpy, sys, math, json, mathutils
from bpy_extras.object_utils import world_to_camera_view
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
R, out, t, shotf = argv[0].rstrip('/') + '/', argv[1], float(argv[2]), argv[3]
W, H, S = (int(argv[4]), int(argv[5]), int(argv[6])) if len(argv) > 6 else (720, 1280, 14)
meta = json.load(open(R + 'meta.json')); shot = json.load(open(shotf))
lon0, lat0, lon1, lat1 = meta['bbox']; PW, PH = meta['km_w'], meta['km_h']
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = S
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'

def xy(lon, lat): return ((lon - lon0) / (lon1 - lon0) - 0.5) * PW, ((lat - lat0) / (lat1 - lat0) - 0.5) * PH
tx, ty = xy(*shot['target'])
bpy.ops.mesh.primitive_grid_add(x_subdivisions=240, y_subdivisions=200, size=1)
g = bpy.context.object; g.scale = (PW, PH, 1); bpy.ops.object.transform_apply(scale=True)
for v in g.data.vertices:  # real Earth curvature
    dx, dy = v.co.x - tx, v.co.y - ty; v.co.z = -(dx * dx + dy * dy) / (2 * 6371.0)
m = g.modifiers.new('sub', 'SUBSURF'); m.subdivision_type = 'SIMPLE'; m.levels = m.render_levels = 3
hi = bpy.data.images.load(R + 'height16.png'); hi.colorspace_settings.name = 'Non-Color'
tex = bpy.data.textures.new('h', 'IMAGE'); tex.image = hi; tex.extension = 'EXTEND'
d = g.modifiers.new('disp', 'DISPLACE'); d.texture = tex; d.texture_coords = 'UV'; d.strength = shot.get('relief_km', 2.5); d.mid_level = 0
bpy.ops.object.shade_smooth()

mat = bpy.data.materials.new('earth'); mat.use_nodes = True; nt = mat.node_tree; N = nt.nodes; L = nt.links; N.clear()
o = N.new('ShaderNodeOutputMaterial')
alb = N.new('ShaderNodeTexImage'); alb.image = bpy.data.images.load(R + 'albedo.jpg'); alb.extension = 'EXTEND'
lm = N.new('ShaderNodeTexImage'); lm.image = bpy.data.images.load(R + 'land.png'); lm.image.colorspace_settings.name = 'Non-Color'; lm.extension = 'EXTEND'
land = N.new('ShaderNodeBsdfPrincipled'); land.inputs['Roughness'].default_value = 0.9
water = N.new('ShaderNodeBsdfPrincipled'); water.inputs['Roughness'].default_value = 0.28; water.inputs['Specular IOR Level'].default_value = 0.35
mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 0.6
L.new(alb.outputs['Color'], mul.inputs['A']); mul.inputs['B'].default_value = (0.8, 0.9, 1.0, 1)
L.new(alb.outputs['Color'], land.inputs['Base Color']); L.new(mul.outputs['Result'], water.inputs['Base Color'])
wv = N.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value = 900; wv.inputs['Detail'].default_value = 6
bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15
L.new(wv.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], water.inputs['Normal'])
mix = N.new('ShaderNodeMixShader'); L.new(lm.outputs['Color'], mix.inputs['Fac'])
L.new(water.outputs['BSDF'], mix.inputs[1]); L.new(land.outputs['BSDF'], mix.inputs[2])  # mask: white = land
L.new(mix.outputs['Shader'], o.inputs['Surface']); g.data.materials.append(mat)

se, sh = shot.get('sun_elev', 18), shot.get('sun_heading', 150)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
sky = w.node_tree.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_elevation = math.radians(se); sky.sun_rotation = math.radians(sh); sky.altitude = 60000; sky.air_density = 1.2
bg = w.node_tree.nodes['Background']; w.node_tree.links.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.22
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 4.0; sun.angle = math.radians(0.6)
so = bpy.data.objects.new('sun', sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(90 - se), 0, math.radians(sh))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 12)); hz = bpy.context.object; hz.scale = (PW, PH, 24)
hm = bpy.data.materials.new('haze'); hm.use_nodes = True; hn = hm.node_tree.nodes; hn.remove(hn['Principled BSDF'])
vs = hn.new('ShaderNodeVolumePrincipled'); vs.inputs['Density'].default_value = 0.0007; vs.inputs['Color'].default_value = (0.75, 0.83, 1, 1)
hm.node_tree.links.new(vs.outputs['Volume'], hn['Material Output'].inputs['Volume']); hz.data.materials.append(hm)

k = 0.5 - 0.5 * math.cos(math.pi * t)
A, B = shot['start'], shot['end']
def lp(key): return A[key] + (B[key] - A[key]) * k
cam = bpy.data.cameras.new('c'); cam.lens = shot.get('lens', 30); cam.clip_end = 5000
co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
co.location = (tx + lp('side'), ty - lp('back'), lp('alt'))
look = mathutils.Vector((tx, ty + lp('look_ahead'), 0)); co.rotation_euler = (look - co.location).to_track_quat('-Z', 'Y').to_euler()
if shot.get('marker', True):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.35, depth=9, location=(tx, ty, 4.5)); pin = bpy.context.object
    pm = bpy.data.materials.new('pin'); pm.use_nodes = True; pn = pm.node_tree.nodes; pn.remove(pn['Principled BSDF'])
    em = pn.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (1.0, 0.55, 0.15, 1); em.inputs['Strength'].default_value = 25
    pm.node_tree.links.new(em.outputs['Emission'], pn['Material Output'].inputs['Surface']); pin.data.materials.append(pm); pin.visible_shadow = False
p = world_to_camera_view(sc, co, mathutils.Vector((tx, ty, 9.5)))
json.dump({'x': p.x, 'y': 1 - p.y}, open(out + '.json', 'w'))
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
