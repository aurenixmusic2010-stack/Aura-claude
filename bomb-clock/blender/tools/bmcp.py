"""Talk to MCP for Blender from the shell, through the MCP server's own client code.

  bmcp.py ping | info | exec <script.py> | look '<json args>' <out.png>
Uses the same calls as the MCP tools get_scene_info, execute_blender_code and look (blender_mcp.server).
Run with the mcp-for-blender tool's Python:  ~/.local/share/uv/tools/mcp-for-blender/bin/python blender/tools/bmcp.py ...
"""
import base64, json, os, sys
os.environ.setdefault('DISABLE_TELEMETRY', 'true')
from blender_mcp import server as S

def conn(): return S.get_blender_connection()
cmd = sys.argv[1]
if cmd == 'ping':
    print(conn().send_command('ping'))
elif cmd == 'info':
    print(json.dumps(conn().send_command('get_scene_info'), indent=1)[:6000])
elif cmd == 'exec':
    code = open(sys.argv[2]).read()
    r = conn().send_command('execute_code', {'code': code})
    print(json.dumps(r, indent=1)[:6000])
elif cmd == 'look':
    args = {'mode': 'camera', 'target': None, 'views': None, 'distance': None, 'shading': 'rendered', 'frames': None,
            'frame_count': 6, 'view': None, 'image': None, 'max_size': 768}
    args.update(json.loads(sys.argv[2]))
    res = S._look_via_script(args)
    for c in res.content:
        if getattr(c, 'type', '') == 'image':
            open(sys.argv[3], 'wb').write(base64.b64decode(c.data)); print('saved', sys.argv[3])
        elif getattr(c, 'type', '') == 'text':
            print(c.text)
