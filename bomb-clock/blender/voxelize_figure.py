# S11: a generic, genderless mannequin built from primitives, voxelised into ~4000 cubes with group tags.
#   xvfb-run -a blender -b -P blender/voxelize_figure.py      -> physics/data/figure.json, blender/figure.blend
# Poly Pizza is blocked from this machine and Poly Haven's CC0 models have no plain mannequin, so the figure is modelled
# here from primitives (head, neck, torso, pelvis, limbs as capsules). Inside-ness is the union of the same primitives.
import bpy, bmesh, json, math, os
from mathutils import Vector

ROOT = '/home/user/bomb-clock'
# primitives in metres, y up, z towards the camera: ('sphere', centre, radii) | ('capsule', a, b, radius)
PRIMS = [
    ('sphere', (0, 1.615, 0.0), (0.092, 0.118, 0.105)),            # head
    ('capsule', (0, 1.47, -0.01), (0, 1.53, -0.01), 0.05),        # neck
    ('capsule', (-0.12, 1.36, 0), (0.12, 1.36, 0), 0.075),        # shoulders
    ('capsule', (0, 1.33, 0.0), (0, 1.08, 0.0), 0.135),           # chest
    ('capsule', (0, 1.08, 0.0), (0, 0.93, 0.0), 0.12),            # belly
    ('capsule', (-0.07, 0.92, 0), (0.07, 0.92, 0), 0.11),         # pelvis
    ('capsule', (-0.205, 1.36, 0), (-0.25, 1.08, 0.01), 0.045),   # upper arms
    ('capsule', (0.205, 1.36, 0), (0.25, 1.08, 0.01), 0.045),
    ('capsule', (-0.25, 1.08, 0.01), (-0.27, 0.83, 0.05), 0.038), # forearms
    ('capsule', (0.25, 1.08, 0.01), (0.27, 0.83, 0.05), 0.038),
    ('sphere', (-0.275, 0.77, 0.06), (0.035, 0.05, 0.03)),        # hands
    ('sphere', (0.275, 0.77, 0.06), (0.035, 0.05, 0.03)),
    ('capsule', (-0.09, 0.88, 0), (-0.1, 0.5, 0.0), 0.07),        # thighs
    ('capsule', (0.09, 0.88, 0), (0.1, 0.5, 0.0), 0.07),
    ('capsule', (-0.1, 0.5, 0), (-0.105, 0.09, -0.01), 0.052),    # shins
    ('capsule', (0.1, 0.5, 0), (0.105, 0.09, -0.01), 0.052),
    ('capsule', (-0.105, 0.04, 0.0), (-0.105, 0.04, 0.12), 0.04), # feet
    ('capsule', (0.105, 0.04, 0.0), (0.105, 0.04, 0.12), 0.04),
]
EYES = [(-0.034, 1.635, 0.088), (0.034, 1.635, 0.088)]   # lenses sit behind the front of the head
HEART = (0.035, 1.21, 0.035)                              # the figure's left of chest (its own left = +x)

def inside(p):
    x, y, z = p
    for pr in PRIMS:
        if pr[0] == 'sphere':
            c, r = pr[1], pr[2]
            if ((x - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2 <= 1: return True
        else:
            a, b, r = Vector(pr[1]), Vector(pr[2]), pr[3]
            ab = b - a; t = max(0.0, min(1.0, (Vector(p) - a).dot(ab) / ab.length_squared))
            if (Vector(p) - (a + ab * t)).length <= r: return True
    return False

def voxelise(h):
    pts = []
    nx, ny, nz = int(0.7 / h), int(1.8 / h), int(0.4 / h)
    for i in range(-nx // 2, nx // 2 + 1):
        for j in range(0, ny + 1):
            for k in range(-nz // 2, nz // 2 + 1):
                p = (i * h, j * h + h / 2, k * h)
                if inside(p): pts.append(p)
    return pts

h = 0.026
pts = voxelise(h)
while len(pts) > 4300: h *= 1.02; pts = voxelise(h)
while len(pts) < 3700: h *= 0.98; pts = voxelise(h)

def dist(p, q): return math.dist(p, q)
groups = []
for p in pts:
    g = 'free'
    if dist(p, EYES[0]) < 0.034: g = 'lens_l'
    elif dist(p, EYES[1]) < 0.034: g = 'lens_r'
    elif p[1] > 1.53 and p[1] < 1.66 and p[2] < -0.035 and abs(p[0]) < 0.075: g = 'occipital'
    elif dist(p, HEART) < 0.075 and (p[0] > HEART[0] or (p[1] > HEART[1] + 0.02)): g = 'heart_kept'   # about half of the heart
    elif dist(p, HEART) < 0.075: g = 'heart_new'
    groups.append(g)
counts = {g: groups.count(g) for g in set(groups)}
out = {'voxel': h, 'count': len(pts), 'groups': counts, 'eyes': EYES, 'heart': HEART, 'chest': (0.0, 1.22, 0.04),
       'cubes': [[round(c, 4) for c in p] + [g] for p, g in zip(pts, groups)]}
os.makedirs(f'{ROOT}/physics/data', exist_ok=True)
json.dump(out, open(f'{ROOT}/physics/data/figure.json', 'w'))
print('FIGURE', len(pts), 'cubes, voxel', round(h, 4), counts)

# keep the primitive mannequin as a .blend for reference
bpy.ops.wm.read_factory_settings(use_empty=True)
for pr in PRIMS:
    if pr[0] == 'sphere':
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=pr[1]); o = bpy.context.active_object; o.scale = pr[2]
    else:
        a, b, r = Vector(pr[1]), Vector(pr[2]), pr[3]
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=(b - a).length, location=(a + b) / 2)
        o = bpy.context.active_object; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (b - a).to_track_quat('Z', 'Y')
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/figure.blend')
