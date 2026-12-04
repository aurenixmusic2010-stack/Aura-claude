# Render plates from eye.blend.
#   xvfb-run -a blender -b blender/eye.blend -P blender/render_eye.py -- s01|s14|stills [--every N] [--frames a,b,c]
# s01 / s14: 1080x1920 RGBA frames along the saved camera path -> blender/renders/S01|S14/NNNNN.png (relative frame index)
# stills  : 2160x2160 face-on orthographic stills sharing one camera: lens_faceon.png and pine_faceon.png
import bpy, sys, os, json, math
sys.path.insert(0, '/home/user/bomb-clock/blender')
import bclib
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
mode = argv[0] if argv else 's01'
every = int(argv[argv.index('--every') + 1]) if '--every' in argv else 1
only = [int(x) for x in argv[argv.index('--frames') + 1].split(',')] if '--frames' in argv else None
s = bpy.context.scene
OUT = '/home/user/bomb-clock/blender/renders'
paths = json.load(open('/home/user/bomb-clock/blender/camera_paths.json'))

def coll(name): return bpy.data.collections[name]

if mode in ('s01', 's14'):
    part = mode.upper(); st = paths[part]['start']; n = len(paths[part]['z'])
    os.makedirs(f'{OUT}/{part}', exist_ok=True)
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    frames = only if only is not None else list(range(0, n, every))
    for i in frames:
        fp = f'{OUT}/{part}/{i:05d}.png'
        if os.path.exists(fp) and only is None: continue      # resumable
        s.frame_set(st + i); s.render.filepath = fp
        bpy.ops.render.render(write_still=True)
        print('RENDERED', part, i, flush=True)
elif mode == 'stills':
    os.makedirs(f'{OUT}/stills', exist_ok=True)
    cam = s.camera; cam.animation_data_clear()
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2 * bclib.LENS_R * 2160 / 1900     # lens diameter = 1900 px of 2160
    cam.location = (0, 0, 20); cam.rotation_euler = (0, 0, 0)
    s.render.resolution_x = s.render.resolution_y = 2160
    s.render.use_freestyle = False
    eye = coll('Eye'); lens = coll('Lens'); pine = coll('Pine')
    for ob in eye.objects: ob.hide_render = ob.name not in ('EyeInterior',)
    # a dark backing disk the size of the outermost shell, so the face-on lens is a dark disk on paper
    bpy.ops.mesh.primitive_circle_add(vertices=256, radius=bclib.LENS_R * 1.002, fill_type='NGON', location=(0, 0, bclib.LENS_Z - bclib.LENS_RZ - .05))
    disk = bpy.context.active_object; disk.name = 'LensBacking'
    disk.data.materials.append(bclib.flat('BackingMat', bclib.L(INK=.86, BLUE=.3)))
    bclib.link(disk, lens)
    for ob in eye.objects: ob.hide_render = True
    pine.hide_render = True; lens.hide_render = False
    s.render.filepath = f'{OUT}/stills/lens_faceon.png'; bpy.ops.render.render(write_still=True)
    lens.hide_render = True; pine.hide_render = False; pine.hide_viewport = False
    s.render.filepath = f'{OUT}/stills/pine_faceon.png'; bpy.ops.render.render(write_still=True)
    json.dump({'size': 2160, 'center': [1080, 1080], 'radius_px': 1900 / 2, 'ortho_scale': cam.data.ortho_scale},
              open(f'{OUT}/stills/faceon.json', 'w'))
    print('STILLS_DONE', flush=True)
