# quick review sheet: python3 tools/sheet.py out.png w file1 file2 ...   (each scaled to width w, side by side)
import sys
from PIL import Image
out, w, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(f).convert('RGB') for f in files]
ims = [im.resize((w, round(im.height * w / im.width))) for im in ims]
S = Image.new('RGB', (w * len(ims), max(i.height for i in ims)), (255, 255, 255))
for k, im in enumerate(ims): S.paste(im, (k * w, 0))
S.save(out)
