# Flat (unprinted) preview contact sheet from pass 1: tone + solid + objects composited, one frame every N.
#   python3 tools/flat_sheet.py out.png step [first last]
import sys
from PIL import Image, ImageDraw
out, step = sys.argv[1], int(sys.argv[2]); a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else 1799
frames = list(range(a, b + 1, step)); W, H = 135, 240; cols = 12
S = Image.new('RGB', (cols * W, ((len(frames) + cols - 1) // cols) * (H + 14)), (255, 255, 255))
d = ImageDraw.Draw(S)
for k, f in enumerate(frames):
    im = Image.open(f'/home/user/bomb-clock/out/pass1/{f:05d}.png').convert('RGBA')
    tone = im.crop((0, 0, 1080, 1920)); solid = im.crop((1080, 0, 2160, 1920)); obj = im.crop((2160, 0, 3240, 1920))
    tone.alpha_composite(solid); tone.alpha_composite(obj)
    x, y = (k % cols) * W, (k // cols) * (H + 14)
    S.paste(tone.convert('RGB').resize((W, H)), (x, y + 14)); d.text((x + 2, y), f'{f}', fill=(200, 0, 0))
S.save(out)
