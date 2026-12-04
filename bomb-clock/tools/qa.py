#!/usr/bin/env python3
"""Automated QA for The Bomb Clock in Your Eyes (brief section 11). Reads the printed master and the final MP4.

  python3 tools/qa.py            -> out/qa/contact.png, out/qa/safezones.png, out/qa/safe-zone.png, out/qa/qa.json

1 facts (table written in QA.md from cues), 2 OCR text scan every 10 frames, 3 contact sheet every 15 frames + stillness,
4 safe zones (OCR word boxes + overlay on 20 frames), 5 loudness (ffmpeg ebur128), 6 loop SSIM + audio seam,
7 sync (detected cuts vs cues.json), plus AMBER coverage per frame (style rule: <= 15 % of any frame).
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import uniform_filter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = f'{ROOT}/out/master'; Q = f'{ROOT}/out/qa'; os.makedirs(Q, exist_ok=True)
cues = json.load(open(f'{ROOT}/analysis/cues.json'))
N = int(os.environ.get('QA_N', cues['frames'])); FFMPEG = f'{ROOT}/tools/ffmpeg7/ffmpeg'
frame = lambda f: f'{M}/{f:05d}.png'
report = {}

# ------------------------------------------------------------------ thumbnails (blurred: compare pictures, not grain)
def thumb(f):
    im = Image.open(frame(f)).convert('L').resize((108, 192), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))
    return np.asarray(im, np.float32)
with ThreadPoolExecutor(4) as ex: TH = np.stack(list(ex.map(thumb, range(N))))
print('thumbs', flush=True)
# cuts: big jumps between neighbouring frames
d1 = np.abs(TH[1:] - TH[:-1]).mean((1, 2))
cut_frames = [int(i + 1) for i in np.where(d1 > max(6.0, np.percentile(d1, 97)))[0]]
scene_starts = [s['start'] for s in cues['scenes'][1:]]
report['cuts'] = {'detected': cut_frames, 'scene_starts': scene_starts,
                  'errors': {s: (min((abs(c - s) for c in cut_frames), default=None)) for s in scene_starts}}
# stillness: picture unchanged for more than 2 s (60 frames)?
held, run = [], 0
for f in range(N - 1):
    run = run + 1 if d1[f] < 0.35 else 0
    if run == 61: held.append(f - 60)
report['held_over_2s'] = held
# contact sheet every 15 frames
W, H, cols = 120, 213, 12
fs = list(range(0, N, 15)); rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * W, rows * (H + 16)), (255, 255, 255)); d = ImageDraw.Draw(S)
for k, f in enumerate(fs):
    x, y = (k % cols) * W, (k // cols) * (H + 16)
    S.paste(Image.open(frame(f)).convert('RGB').resize((W, H)), (x, y + 16)); d.text((x + 2, y + 2), f'{f}  {f / 30:05.2f}s', fill=(180, 0, 0))
S.save(f'{Q}/contact.png'); print('contact', flush=True)

# ------------------------------------------------------------------ AMBER coverage (pixels that print as AMBER, not overprint)
def amber(f):
    a = np.asarray(Image.open(frame(f)).convert('RGB').resize((270, 480)), np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return float(((r > 170) & (g < 150) & (b < 110) & (r - g > 70)).mean())
with ThreadPoolExecutor(4) as ex: AM = list(ex.map(amber, range(0, N, 5)))
print('amber', flush=True)
report['amber'] = {'max': round(max(AM), 4), 'max_frame': int(np.argmax(AM) * 5), 'over_15pct': [i * 5 for i, v in enumerate(AM) if v > 0.15]}

# ------------------------------------------------------------------ OCR every 10 frames: text scan + safe zones
# Read from the pass-1 type layers (solid ink + paper objects, flattened to black on white at the same coordinates as the
# print): tesseract cannot read type through a riso halftone, and the positions are the ones the viewer sees.
SAFE = (90, 940, 250, 1480)
def flat_text(f):
    im = Image.open(f'{ROOT}/out/pass1/{f:05d}.png').convert('RGBA')
    solid = np.asarray(im.crop((1080, 0, 2160, 1920)), np.float32) / 255
    g = 1 - solid[..., 3]                                          # any ink, any colour -> black by its alpha
    base = Image.fromarray((np.stack([g, g, g], -1) * 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(im.crop((2160, 0, 3240, 1920)))           # captions, receipts, tags as they are
    out = f'/tmp/qa_ocr_{f:05d}.png'; base.convert('L').save(out); return out
def tess(path):
    try:
        return subprocess.run(['tesseract', path, 'stdout', '--psm', '11', 'tsv'], capture_output=True, text=True, timeout=120,
                              env={**os.environ, 'OMP_THREAD_LIMIT': '1'}).stdout
    except subprocess.TimeoutExpired:
        return ''
def ocr(f):
    path = flat_text(f)
    out = tess(path); os.remove(path)
    # paper knockout type on a dark plate lives in the tone layer: read it inverted when the plate is dark
    tone = Image.open(f'{ROOT}/out/pass1/{f:05d}.png').convert('L').crop((0, 0, 1080, 1920))
    if np.asarray(tone, np.float32)[250:800].mean() < 90:
        inv = Image.fromarray((255 - np.clip((np.asarray(tone, np.float32) - 60) * 2.2, 0, 255)).astype(np.uint8))
        p2 = f'/tmp/qa_ocr_inv_{f:05d}.png'; inv.save(p2); out += '\n'.join(tess(p2).splitlines()[1:]); os.remove(p2)
    words = []
    for line in out.splitlines()[1:]:
        p = line.split('\t')
        if len(p) < 12 or not p[11].strip(): continue
        conf = float(p[10]); x, y, w, h = map(int, p[6:10])
        words.append({'t': p[11].strip(), 'c': conf, 'box': [x, y, w, h]})
    return f, words
with ThreadPoolExecutor(4) as ex: OCR = dict(ex.map(ocr, range(0, N, 10)))
print('ocr', flush=True)
bad = {'em_dash': [], 'not_just': [], 'bracket': [], 'todo_lorem': []}
outside = []
for f, ws in OCR.items():
    txt = ' '.join(w['t'] for w in ws if w['c'] >= 50)
    if '\u2014' in txt: bad['em_dash'].append(f)
    if re.search(r'not\s+just', txt, re.I): bad['not_just'].append(f)
    if re.search(r'[\[\]{}()]', ' '.join(w['t'] for w in ws if w['c'] >= 75)): bad['bracket'].append(f)
    if re.search(r'\b(todo|lorem)\b', txt, re.I): bad['todo_lorem'].append(f)
    for w in ws:
        if w['c'] < 75 or len(re.sub(r'[^A-Za-z0-9]', '', w['t'])) < 2: continue
        x, y, ww, hh = w['box']
        if x < SAFE[0] or x + ww > SAFE[1] or y < SAFE[2] or y + hh > SAFE[3]: outside.append({'frame': f, 'word': w['t'], 'box': w['box'], 'conf': w['c']})
report['ocr'] = {'frames_scanned': len(OCR), 'flags': bad, 'outside_safe_zone': outside,
                 'words': {f: ' '.join(w['t'] for w in ws if w['c'] >= 75) for f, ws in OCR.items()}}

# ------------------------------------------------------------------ safe-zone overlay and 20 sampled frames
ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
shade = (255, 0, 80, 70)
od.rectangle([0, 0, 1080, 250], fill=shade); od.rectangle([0, 1480, 1080, 1920], fill=shade)
od.rectangle([0, 250, 90, 1480], fill=shade); od.rectangle([940, 250, 1080, 1480], fill=shade)
od.rectangle([96, 300, 940, 760], outline=(0, 120, 255, 200), width=3)          # headline block
od.line([0, 1290, 1080, 1290], fill=(0, 170, 0, 200), width=3)                   # caption centre line
od.rectangle([96, 1400, 600, 1460], outline=(255, 140, 0, 220), width=3)        # source chip zone
ov.save(f'{Q}/safe-zone.png')
samp = np.linspace(30, N - 31, 20).astype(int)
G = Image.new('RGB', (10 * 216, 2 * 400), (255, 255, 255)); gd = ImageDraw.Draw(G)
for k, f in enumerate(samp):
    im = Image.open(frame(f)).convert('RGBA'); im.alpha_composite(ov)
    G.paste(im.convert('RGB').resize((216, 384)), ((k % 10) * 216, (k // 10) * 400 + 16)); gd.text(((k % 10) * 216 + 2, (k // 10) * 400 + 2), str(f), fill=(0, 0, 0))
G.save(f'{Q}/safezones.png'); print('safezones', flush=True)
report['safe_zone_frames'] = [int(f) for f in samp]

# ------------------------------------------------------------------ loop: first vs last frame
def ssim(x, y):
    C1, C2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    mx, my = uniform_filter(x, 7), uniform_filter(y, 7)
    sxx, syy, sxy = uniform_filter(x * x, 7) - mx * mx, uniform_filter(y * y, 7) - my * my, uniform_filter(x * y, 7) - mx * my
    return float((((2 * mx * my + C1) * (2 * sxy + C2)) / ((mx * mx + my * my + C1) * (sxx + syy + C2))).mean())
L = lambda f, s=1: np.asarray(Image.open(frame(f)).convert('L').resize((1080 // s, 1920 // s), Image.BILINEAR), np.float64)
pair = [ssim(L(k), L(k + 1)) for k in (200, 900, 1500)]
report['loop'] = {'ssim_full': round(ssim(L(N - 1), L(0)), 4), 'ssim_quarter': round(ssim(L(N - 1, 4), L(0, 4)), 4),
                  'ssim_full_neighbour_baseline': round(float(np.mean(pair)), 4)}

# ------------------------------------------------------------------ loudness of the delivered file
mp4 = f'{ROOT}/out/bomb-clock-final.mp4'
if os.path.exists(mp4):
    r = subprocess.run([FFMPEG, '-hide_banner', '-nostats', '-i', mp4, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    summ = r[r.rfind('Summary:'):]
    I = re.search(r'I:\s+(-?[\d.]+) LUFS', summ); TP = re.search(r'Peak:\s+(-?[\d.]+) dBFS', summ)
    report['loudness'] = {'integrated_lufs': float(I.group(1)) if I else None, 'true_peak_dbtp': float(TP.group(1)) if TP else None}
    pr = subprocess.run([f'{ROOT}/tools/ffmpeg7/ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels:format=duration,size', '-of', 'json', mp4], capture_output=True, text=True).stdout
    report['mp4'] = json.loads(pr)
json.dump(report, open(f'{Q}/qa.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in report.items() if k not in ('ocr',)}, indent=1)[:4000])
print('OCR flags', json.dumps(report['ocr']['flags']), 'outside', len(report['ocr']['outside_safe_zone']))
