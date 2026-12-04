import bpy
s = bpy.context.scene
for m in bpy.data.materials:
    if m.name.startswith('LensMat_'): m.use_backface_culling = True
s.render.resolution_x, s.render.resolution_y = 540, 960
for f in (44, 100):
    s.frame_set(f); s.render.filepath = f'/home/user/bomb-clock/blender/look/cull_{f}.png'; bpy.ops.render.render(write_still=True)
for m in bpy.data.materials:
    if m.name.startswith('LensMat_'): m.use_backface_culling = False
s.render.resolution_x, s.render.resolution_y = 1080, 1920
print('CULL_DONE')
