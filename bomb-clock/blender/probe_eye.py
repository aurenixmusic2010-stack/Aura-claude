# Probe: rebuild the eye and render small previews at several camera depths (run through MCP execute_code)
import sys, importlib, bpy, os
sys.path.insert(0, '/home/user/bomb-clock/blender')
exec(open('/home/user/bomb-clock/blender/build_eye.py').read())
s = bpy.context.scene; cam = s.camera
cam.animation_data_clear()
s.render.resolution_x, s.render.resolution_y = 270, 480
os.makedirs('/home/user/bomb-clock/blender/look/probe', exist_ok=True)
for z in [26, 20, 6, 1.0, -1.0, -1.3, -1.6, -2.0]:
    cam.location = (0, 0, z); s.render.filepath = f'/home/user/bomb-clock/blender/look/probe/z_{z:+06.2f}.png'
    bpy.ops.render.render(write_still=True)
print('PROBE_DONE')
