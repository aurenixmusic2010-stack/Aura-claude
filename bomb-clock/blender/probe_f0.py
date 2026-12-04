import bpy
s = bpy.context.scene; s.frame_set(0)
s.render.resolution_x, s.render.resolution_y = 540, 960
s.render.filepath = '/home/user/bomb-clock/blender/look/f0_540.png'
bpy.ops.render.render(write_still=True)
s.render.resolution_x, s.render.resolution_y = 1080, 1920
print('F0_DONE')
