"""out/bomb-clock.srt from the same word timings as the burned-in captions: one cue per VO line (script.json display
text), wrapped at 42 characters into at most two lines; long lines split into two cues at the word nearest the middle."""
import json, textwrap, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cues = json.load(open(f'{ROOT}/analysis/cues.json')); script = json.load(open(f'{ROOT}/analysis/script.json'))
FPS = cues['fps']
def ts(fr):
    ms = int(round(fr / FPS * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
out = []
for ln in script['lines']:
    ws = [w for w in cues['words'] if w['line'] == ln['id']]
    if not ws: continue
    text = ln['display'].replace('—', ',')
    t0, t1 = ws[0]['start'], ws[-1]['end'] + 2
    if len(text) <= 42: out.append((t0, t1, [text])); continue
    lines = textwrap.wrap(text, 42)
    if len(lines) <= 2: out.append((t0, t1, lines)); continue
    words = text.split(' '); half = len(text) / 2; acc = 0
    for k, w in enumerate(words):
        acc += len(w) + 1
        if acc >= half: break
    a, b = ' '.join(words[:k + 1]), ' '.join(words[k + 1:])
    tm = ws[min(len(ws) - 1, round(len(ws) * (k + 1) / len(words)))]['start']
    out.append((t0, tm, textwrap.wrap(a, 42))); out.append((tm, t1, textwrap.wrap(b, 42)))
for i in range(len(out) - 1):                       # no overlaps
    if out[i][1] > out[i + 1][0]: out[i] = (out[i][0], out[i + 1][0], out[i][2])
os.makedirs(f'{ROOT}/out', exist_ok=True)
with open(f'{ROOT}/out/bomb-clock.srt', 'w') as fh:
    for i, (a, b, ls) in enumerate(out, 1): fh.write(f'{i}\n{ts(a)} --> {ts(b)}\n' + '\n'.join(ls) + '\n\n')
print(len(out), 'cues')
