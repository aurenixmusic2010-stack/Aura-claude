"""Scratch guide voice for timing only (the user's real VO replaces it).

Kokoro (lemo-opuscar core/tts/tts.py), one WAV per phrase, laid out on a 60.0 s timeline:
  - pauses from the script's tags ([short pause], [beat], [pause], [long pause]),
  - one global speed fitted so the read ends before the loop tail, S10 read slower,
  - scene cuts nudged onto the 86 BPM beat grid when that needs < 0.25 s.
Writes audio/vo.wav (48 kHz mono) and audio/vo_layout.json.

Usage: python3 audio/make_scratch_vo.py   (from the project folder; needs LIB)
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.environ.get('LIB', os.path.expanduser('~/lemo-opuscar'))
PY = os.path.join(LIB, '.venv/bin/python')
FILM = 60.0                 # seconds = 86 beats at 86 BPM
BPM = 86.0; BEAT = 60.0 / BPM
VO_END_MAX = 58.55          # leave the last ticks for the loop tail
SIL_MIN = 1.0               # designed silence before S10: at least 1 s, ending on a beat (the match cut)
SNAP_WIN = 0.22             # a scene start moves onto a beat only when that costs less than this

lines = json.load(open(os.path.join(HERE, 'vo_lines.json')))
# pause after each line (seconds of extra silence on top of Kokoro's own 0.11 s trim padding)
PAUSE = {'p01': .16, 'p03': .10, 'p04': .26, 'p07': .14, 'p08': .14, 'p10': .16, 'p13': .10, 'p14': .08,
         'p15': .26, 'p17': .10, 'p18': .14, 'p20': .14, 'p22': .16, 'p23': .40, 'p24': .30, 'p26': .14,
         'p28': .14, 'p31': .14}
SCENE_GAP = .16             # breath between scenes
SLOW = {'S10': 1.0}         # whisper: a touch slower than the rest

def synth(speeds, outdir):
    L = [dict(l, speed=round(speeds[l['scene']], 3)) for l in lines]
    tmp = os.path.join(HERE, '_lines_tmp.json'); json.dump(L, open(tmp, 'w'), indent=1)
    subprocess.run([PY, 'core/tts/tts.py', tmp, outdir], cwd=LIB, check=True, stdout=subprocess.DEVNULL)
    os.remove(tmp)
    return json.load(open(os.path.join(outdir, 'dur.json')))

def layout(dur):
    t = 0.04; out = []; prev_scene = None; sil = None
    for l in lines:
        sc = l['scene']
        if sc != prev_scene and prev_scene is not None:
            if sc == 'S10':
                sil0 = out[-1]['end'] + 0.20
                sil1 = float(np.ceil((sil0 + SIL_MIN) / BEAT) * BEAT)
                sil = (round(sil0, 3), round(sil1, 3)); t = sil1 + 0.20      # first whisper just after the match cut
            else:
                t += SCENE_GAP
                # a cut on a beat when it is cheap: the first word starts 0.10 s after the cut (+0.025 s TTS lead pad)
                cut = t - 0.125; b = round(cut / BEAT) * BEAT
                if abs(b - cut) < SNAP_WIN and b + 0.125 >= out[-1]['end'] + 0.12: t = b + 0.125
        out.append({'id': l['id'], 'scene': sc, 'text': l['text'], 'start': round(t, 3), 'end': round(t + dur[l['id']], 3)})
        t += dur[l['id']] + PAUSE.get(l['id'], 0.0)
        prev_scene = sc
    return out, sil

scenes = sorted({l['scene'] for l in lines})
work = os.path.join(HERE, 'vo_scratch')
s = 1.15
for it in range(6):
    speeds = {sc: SLOW.get(sc, s) for sc in scenes}
    dur = synth(speeds, work)
    lay, SILENCE = layout(dur)
    end = lay[-1]['end']
    print(f'speed {s:.3f}: VO ends {end:.2f} s, silence {SILENCE}')
    if VO_END_MAX - 0.6 <= end <= VO_END_MAX: break
    s *= 1 + (end - (VO_END_MAX - 0.25)) / 48.0
else:
    sys.exit('could not fit the scratch VO into the film')

SR = 48000
buf = np.zeros(int(FILM * SR), np.float32)
for x in lay:
    a, sr = sf.read(os.path.join(work, x['id'] + '.wav'), dtype='float32')
    a = resample_poly(a, SR, sr).astype(np.float32)
    i = int(round(x['start'] * SR)); buf[i:i + len(a)] += a[:max(0, len(buf) - i)]
buf *= 0.89 / max(1e-6, np.abs(buf).max())
sf.write(os.path.join(HERE, 'vo.wav'), buf, SR, subtype='PCM_24')
json.dump({'film_seconds': FILM, 'bpm': BPM, 'speed': round(s, 3), 'speed_S10': SLOW['S10'], 'voice': 'af_heart (Kokoro v1.0)',
           'silence': SILENCE, 'phrases': lay}, open(os.path.join(HERE, 'vo_layout.json'), 'w'), indent=1)
for x in lay: print(f"{x['start']:6.2f} {x['end']:6.2f} {x['scene']} {x['text']}")
