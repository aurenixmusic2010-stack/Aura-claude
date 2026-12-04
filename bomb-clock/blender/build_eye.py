# Build eye.blend: anatomy-model eye, 24-shell lens, pine slice (hidden), camera paths for S01 and S14.
# Sent to Blender through MCP for Blender (execute_code), or run with: blender -b -P build_eye.py
import sys, importlib, json, math, bpy
sys.path.insert(0, '/home/user/bomb-clock/blender')
import bclib; importlib.reload(bclib)
s = bclib.reset_scene()
s.render.resolution_x, s.render.resolution_y = 1080, 1920
eye_c = bclib.collection('Eye'); lens_c = bclib.collection('Lens'); pine_c = bclib.collection('Pine')
bclib.build_eye(eye_c)
bclib.build_lens(lens_c)
bclib.build_pine(pine_c, bclib.LENS_R, z=bclib.LENS_Z + bclib.LENS_RZ + 0.05)
pine_c.hide_render = True; pine_c.hide_viewport = True
bclib.sun()
fs = bclib.freestyle(s, 1.2)
bclib.lineset(fs, 'EyeLines', collection=eye_c, visible_only=True, silhouette=True, crease=True, border=True)
cam = bclib.camera('Cam', lens=50.0)
paths = bclib.eye_paths()
for part in ('S01', 'S14'):
    st = paths[part]['start']
    for i, z in enumerate(paths[part]['z']):
        cam.location = (0, 0, z); cam.keyframe_insert('location', frame=st + i)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
s.frame_start, s.frame_end = 0, 1799; s.frame_set(0)
json.dump(paths, open('/home/user/bomb-clock/blender/camera_paths.json', 'w'))
bpy.ops.wm.save_as_mainfile(filepath='/home/user/bomb-clock/blender/eye.blend')
print('EYE_BUILT', len(bpy.data.objects), 'objects; punch lands on frame', paths['S01']['punch_land'])
