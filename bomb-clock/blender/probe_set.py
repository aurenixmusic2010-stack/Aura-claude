import bpy
s = bpy.context.scene; out = []
for f in [0, 36, 40, 41, 42, 106]:
    s.frame_set(f); s.render.resolution_x, s.render.resolution_y = 270, 480
    s.render.filepath = f'/home/user/bomb-clock/blender/look/probe/f_{f:03d}.png'; bpy.ops.render.render(write_still=True)
s.render.resolution_x, s.render.resolution_y = 1080, 1920
print('SET_DONE')
