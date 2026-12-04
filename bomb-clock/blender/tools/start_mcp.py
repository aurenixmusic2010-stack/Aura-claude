# Enable the MCP for Blender add-on and start its server (localhost only). Run inside a GUI Blender (xvfb-run).
import bpy, addon_utils
addon_utils.enable('blender_mcp', default_set=True, persistent=True)
def _start():
    try:
        bpy.context.scene.blendermcp_auto_start_server = True
        bpy.ops.blendermcp.start_server()
        print('MCP_SERVER_STARTED')
    except Exception as e:
        print('MCP_START_ERROR', e)
    return None
bpy.app.timers.register(_start, first_interval=1.0)
