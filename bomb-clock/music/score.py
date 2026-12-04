"""Original score for The Bomb Clock in Your Eyes: 86 BPM, D minor, built from analysis/plan.json.

Instruments: felt piano (VSCO 2 CE upright, soft and muffled), tape-wobbled Rhodes (FM synthesis), sub drone (sine +
harmonics), a hi-hat made from a real clock-like woodblock recording (VCSL), a sparse Geiger click texture (synthesis),
a soft kick that becomes a heartbeat in S08 (synthesis + VSCO 2 CE bass drum), half-time snare (VCSL snare, snares off).

Run with lemo-opuscar's venv:  $LIB/.venv/bin/python music/score.py   ->  audio/music.wav (48 kHz stereo) + music/stems/
The score is rendered twice in a row and the second pass is kept, so reverb and decays from the end of the loop
spill into frame 0 exactly as they will when the film loops.
"""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
LIB = os.environ.get('LIB', os.path.expanduser('~/lemo-opuscar')); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add

plan = json.load(open(os.path.join(ROOT, 'analysis', 'plan.json')))
FILM = plan['film_seconds']; BEAT = 60.0 / plan['bpm']; NB = plan['beats_in_loop']
MK = plan['marks']; SC = {s['id']: s['cut_plan'] for s in plan['scenes']}
SIL0, SIL1 = plan['silence']
def b2t(b): return b * BEAT
def t2b(t): return t / BEAT
def bar_after(t, phase=10):          # first downbeat (beats phase + 4k) at or after t
    b = int(np.ceil(t2b(t) - 1e-6)); return b + ((phase - b) % 4)
S.seed(14)
rng = np.random.default_rng(1963)

# ------------------------------------------------------------------ sections in beats
B_GROOVE = int(round(t2b(SC['S03'])))                     # groove enters with the bomb curve
B_FULL = B_GROOVE + 4 * int(round((t2b(SC['S05']) - B_GROOVE) / 4))   # full arrangement from the bar nearest S05
B_HEART0 = int(round(t2b(SC['S08']))); B_STOP = SIL0 # heartbeat kick from S08; hard stop at the silence
B_PIANO = int(round(t2b(SIL1)))                       # one felt-piano note on the match cut
B_DRUMS = int(round(t2b(MK['S11_seven_years']['t0'])))  # half-time drums land on "seven years"
B_SWEEP = int(round(t2b(SC['S12'])))                  # filter sweep down
B_RESOLVE = int(round(t2b(SC['S14'])))
B_TAIL = NB - 4                                       # last 4 beats: tick + drone only, identical to frame 0
T_FREEZE = MK['S11_heart']['t1']                      # tape stop as the picture freezes on "didn't get the memo"
print('sections (beats): groove', B_GROOVE, 'full', B_FULL, 'heart', B_HEART0, 'stop %.2f s' % B_STOP, 'piano', B_PIANO,
      'drums', B_DRUMS, 'freeze %.2f s' % T_FREEZE, 'sweep', B_SWEEP, 'resolve', B_RESOLVE, 'tail', B_TAIL)

N = int(round(FILM * SR))
def stem(): return np.zeros((2 * N, 2), np.float32)   # two loops back to back
STEMS = {k: stem() for k in ('tick', 'drone', 'rhodes', 'piano', 'bass', 'drums', 'heart', 'geiger')}
def put(name, x, t, gain=1.0, pan=0.0):
    for loop in (0, 1):
        add(STEMS[name], x, t + loop * FILM, gain, pan)

# ------------------------------------------------------------------ instruments
def lowpass(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def highpass(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bandpass(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def tlin(d): return np.arange(int(round(d * SR))) / SR

def resample_rate(x, ratio):   # play back `ratio` times faster (pitch up)
    n = int(len(x) / ratio); idx = np.arange(n) * ratio
    return np.interp(idx, np.arange(len(x)), x).astype(np.float32)

WB = {v: S.hit('woodblock', v, .7) for v in ('a', 'b', 'c')}
def clock_tick(kind='tick', v=1.0):
    """A clock-tick hat made from the real VCSL woodblock: pitched up, band-limited, cut very short."""
    src = WB['c'] if kind == 'tick' else WB['a']
    x = resample_rate(src, 2.0 if kind == 'tick' else 1.68)[:int(.07 * SR)]
    x = bandpass(x, 900, 9000) * np.exp(-tlin(len(x) / SR) / (.012 if kind == 'tick' else .016))
    return (x / (np.abs(x).max() + 1e-9) * v).astype(np.float32)

def drone_tone(f0, d):
    """Sub drone: sine with 2nd/3rd harmonics so it speaks on phone speakers. f0 * 60 s is a whole number of cycles."""
    t = np.arange(int(round(d * SR))) / SR
    x = .55 * np.sin(2 * np.pi * f0 * t) + .6 * np.sin(2 * np.pi * 2 * f0 * t) + .32 * np.sin(2 * np.pi * 3 * f0 * t)
    return np.tanh(1.3 * x).astype(np.float32) * .6

def rhodes(pitch, dur, vel=.6):
    """Electric piano by 2-operator FM (body 1:1 + tine 1:14), velocity drives brightness."""
    f = S.hz(pitch); d = dur + 1.6; t = tlin(d)
    gate = np.clip((dur + .12 - t) / .12, 0, 1) ** 2 * .7 + .3 * (t < dur)
    amp = np.exp(-t / (2.6 * (220 / max(110, f)) ** .4)) * gate
    idx = (1.2 + 2.2 * vel) * np.exp(-t / .55) + .35
    body = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    tine = np.sin(2 * np.pi * f * t + (1.8 * vel) * np.exp(-t / .04) * np.sin(2 * np.pi * 14 * f * t))
    x = (.82 * body + .18 * tine * np.exp(-t / .25)) * amp
    att = np.clip(t / .004, 0, 1)
    return (x * att * vel).astype(np.float32)

def felt_piano(pitch, dur, vel=.35):
    """Felt piano: the VSCO 2 CE upright played soft, muffled by a low-pass (the felt strip) plus a felt thump."""
    x = S.note('upright', pitch, dur, vel=vel)
    x = lowpass(x, 1700, 2)
    th = lowpass(rng.standard_normal(int(.03 * SR)), 300) * np.exp(-tlin(.03) / .008) * .05
    x[:len(th)] += th
    return x.astype(np.float32)

def kick(v=1.0, f_hi=95, f_lo=44, decay=.32):
    t = tlin(.55)
    f = f_lo + (f_hi - f_lo) * np.exp(-t / .045)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / decay) * np.clip(t / .002, 0, 1)
    bd = S.hit('bass_drum', None, .35 * v)[:len(t)]
    bd = lowpass(np.pad(bd, (0, len(t) - len(bd))), 400)
    body = np.sin(2 * np.pi * 150 * t) * np.exp(-t / .05) * .35                     # muffled 150 Hz body: speaks on phones
    beater = lowpass(rng.standard_normal(len(t)), 2400) * np.exp(-t / .006) * .25   # felt beater click
    return ((.5 * x + .35 * bd / (np.abs(bd).max() + 1e-9) + body + beater) * v).astype(np.float32)

def heartbeat_kick(v=1.0):
    """lub (full kick) + dub 0.19 s later (softer, slightly higher): a heartbeat made from the kick."""
    lub = kick(v, 90, 42, .26); dub = kick(.55 * v, 110, 50, .18)
    out = np.zeros(int(.8 * SR), np.float32); out[:len(lub)] += lub
    i = int(.19 * SR); out[i:i + len(dub)] += dub[:len(out) - i]
    return out

def snare_soft(v=.6):
    x = S.hit('snare2', 'off', v); return lowpass(x, 5000).astype(np.float32)

def geiger_click(v=1.0):
    """One Geiger-counter click: an impulse through a small speaker resonance."""
    n = int(.012 * SR); x = np.zeros(n); x[0] = 1.0; x[1] = -.6
    x = bandpass(x, 1800, 5200, 2) * 6 + lowpass(x, 900) * 2
    return (x / (np.abs(x).max() + 1e-9) * v).astype(np.float32)

def bass_note(pitch, dur, v=.7):
    f = S.hz(pitch); t = tlin(dur + .25)
    env = np.minimum(1, t / .01) * np.exp(-t / (dur * .9 + .2)) * np.clip((dur + .25 - t) / .25, 0, 1)
    x = np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)
    return (np.tanh(1.5 * x) * env * v).astype(np.float32)

# ------------------------------------------------------------------ the score
# 1. clock tick: every beat of the loop (tick on even beats, tock on odd), also the hat in the groove
TICK, TOCK = clock_tick('tick'), clock_tick('tock')
for b in range(NB):
    t = b2t(b)
    if B_STOP - .05 <= t < b2t(B_DRUMS): continue          # no clock in the silence and the piano/heart passage
    if b2t(B_SWEEP + 2) <= t < b2t(B_TAIL): continue        # fades out under the sweep, back for the tail
    if MK['S03_1955']['t0'] - .08 <= t <= MK['S03_1963']['t1'] + .08: continue   # the Geiger burst takes over from the clock
    groove = B_GROOVE <= b < B_SWEEP
    put('tick', TICK if b % 2 == 0 else TOCK, t, .55 if not groove else .42, -.15 if b % 2 == 0 else .15)
    if groove and B_FULL <= b:                              # off-beat ticks = 8th-note hat in the full section
        put('tick', TICK, t + BEAT * .55, .2, .25)          # slight swing

# 2. sub drone: D (36.7 Hz and 73.4 Hz, whole cycles in 60 s), whole loop except the silence and the piano passage
dr = drone_tone(36.7, 2 * FILM) + .5 * drone_tone(73.4, 2 * FILM)
STEMS['drone'][:, 0] += dr; STEMS['drone'][:, 1] += dr

# 3. Rhodes chords, one per bar from the groove (bars start on beats B_GROOVE + 4k)
CHORDS = [['F3', 'A3', 'C4', 'E4'], ['D3', 'F3', 'A3', 'C4'], ['F3', 'A3', 'Bb3', 'D4'], ['G3', 'A3', 'D4', 'E4']]
ROOTS = ['D2', 'Bb1', 'G1', 'A1']
for k, b in enumerate(range(B_GROOVE, B_SWEEP, 4)):
    if b2t(b) >= B_STOP - .1 and b < B_DRUMS: continue      # nothing in the silence / piano passage
    c = CHORDS[k % 4]; v = .42 if b < B_FULL else .5
    if B_HEART0 <= b < B_PIANO: v = .38                     # thinner under the heart
    for j, p in enumerate(c): put('rhodes', rhodes(p, BEAT * 1.9, v), b2t(b) + .012 * j, .5, -.25 + .17 * j)
    for j, p in enumerate(c[1:]): put('rhodes', rhodes(p, BEAT * .6, v * .6), b2t(b + 1.5), .35, .2 - .15 * j)
    if k % 4 == 3:   # A7sus4 resolves to A7 on beat 3
        put('rhodes', rhodes('C#4', BEAT * 1.4, v * .7), b2t(b + 2), .45, .1)
    if b >= B_FULL:  # sub bass on beat 1 and the "and" of 2
        put('bass', bass_note(ROOTS[k % 4], BEAT * 1.3, .6), b2t(b), .55)
        put('bass', bass_note(ROOTS[k % 4], BEAT * .4, .45), b2t(b + 1.5), .45)

# 4. felt piano: sparse motif over the 4-bar cycle (bar, beat, pitch)
MOTIF = [(0, 0, 'A4'), (0, 2.5, 'E4'), (1, 0, 'F4'), (1, 3, 'C5'), (2, 0, 'D5'), (2, 2, 'A4'), (3, 0, 'E4'), (3, 2.5, 'C#5')]
for k, b in enumerate(range(B_FULL, B_SWEEP, 4)):
    if b2t(b) >= B_STOP - .1 and b < B_DRUMS: continue
    for bar, beat, p in MOTIF:
        if bar == k % 4: put('piano', felt_piano(p, BEAT * 1.6, .3), b2t(b + beat), .9, .15)

# 5. kick: soft groove kick on beat 1 and the "and" of 3, from the full section; heartbeat in S08
for b in range(B_FULL, int(np.floor(t2b(B_STOP)))):
    if b >= B_HEART0: break
    if (b - B_GROOVE) % 4 == 0: put('drums', kick(.8), b2t(b), .8)
    if (b - B_GROOVE) % 4 == 2: put('drums', kick(.5), b2t(b + .5), .6)
for b in range(B_HEART0, int(np.floor(t2b(B_STOP - .3))) + 1):   # S08 + S09: kick = heartbeat on every beat
    put('heart', heartbeat_kick(.85), b2t(b), .85)
# the S03 blips: nine Geiger clicks on 16th notes from "1955" to "1963" (one per year 1955..1963)
s16 = BEAT / 4
i0 = int(np.ceil(MK['S03_1955']['t0'] / s16)); i1 = int(np.floor(MK['S03_1963']['t1'] / s16))
grid = list(range(i0, i1 + 1)); keep = [grid[0], grid[-1]] + sorted(rng.choice(grid[1:-1], 7, replace=False).tolist())
BLIPS = sorted(set(keep))[:9]
for i in BLIPS:
    put('geiger', geiger_click(1.0), i * s16, .9, float(rng.uniform(-.3, .3)))
    put('drums', kick(.35, 120, 70, .06), i * s16, .55)   # a tiny muted thump under each click: a clean onset
json.dump({'blip_times': [round(i * s16, 4) for i in BLIPS]}, open(os.path.join(HERE, 'blips.json'), 'w'))

# 6. Geiger texture: sparse Poisson clicks in groove + full
t = b2t(B_GROOVE)
while t < B_STOP - .2:
    t += rng.exponential(.9)
    if not (MK['S03_1955']['t0'] - .3 < t < MK['S03_1963']['t1'] + .3):
        put('geiger', geiger_click(float(rng.uniform(.25, .6))), t, .35, float(rng.uniform(-.7, .7)))

# 7. silence -> one felt piano note on the match cut, heartbeat only until the drums return
put('piano', felt_piano('D4', 6.5, .42), b2t(B_PIANO), 1.1, 0)
for b in range(B_PIANO, B_DRUMS):
    put('heart', heartbeat_kick(.7), b2t(b), .7)

# 8. half-time drums for the myth shot (kick on 1, snare on 3), Rhodes stab, bass
for b in range(B_DRUMS, B_SWEEP):
    rel = (b - B_DRUMS) % 4
    if rel == 0: put('drums', kick(1.0), b2t(b), .95)
    if rel == 2: put('drums', snare_soft(.6), b2t(b), .55, .05)
    if rel == 3: put('drums', kick(.45), b2t(b + .5), .5)
put('rhodes', np.sum([rhodes(p, BEAT * 3, .55) for p in CHORDS[0]], axis=0) / 2.2, b2t(B_DRUMS), .6)
put('bass', bass_note('D2', BEAT * 3, .7), b2t(B_DRUMS), .6)

# 9. sweep + resolve: Dm9 held under the sweep, then Bbmaj9 -> A7sus4 -> Dm(add9) resolving into the tail
for p in CHORDS[0]: put('rhodes', rhodes(p, BEAT * 7, .45), b2t(B_SWEEP), .5)
res = [(B_RESOLVE, CHORDS[1], 'Bb1'), (B_RESOLVE + 2, CHORDS[3], 'A1'), (B_RESOLVE + 4, ['F3', 'A3', 'D4', 'E4'], 'D2')]
for b, c, r in res:
    if b >= B_TAIL: break
    for j, p in enumerate(c): put('rhodes', rhodes(p, BEAT * 2.2, .42), b2t(b) + .015 * j, .5, -.2 + .13 * j)
    put('bass', bass_note(r, BEAT * 2, .5), b2t(b), .45)
for j, p in enumerate(['A4', 'F4', 'E4', 'D4']):
    bb = B_RESOLVE + 1.5 * j
    if bb < B_TAIL: put('piano', felt_piano(p, BEAT * 1.4, .3), b2t(bb), .9, .1)

# ------------------------------------------------------------------ automation and mix
tt = np.arange(2 * N) / SR; tl = tt % FILM; bl = tl / BEAT
def env_gate(a, b, fade=.08):
    return np.clip((tl - a) / fade + 1, 0, 1) * np.clip((b - tl) / fade, 0, 1)
silence_gate = 1 - env_gate(B_STOP, SIL1, .01)                      # hard stop, true silence
drone_level = np.where(bl < B_GROOVE, .26, .17) * (1 - env_gate(B_STOP, b2t(B_DRUMS), .02))
drone_level *= np.where(bl >= B_TAIL, .26 / .17, 1.0)
STEMS['drone'] *= drone_level[:, None]
stem_gain = {'tick': .55, 'drone': .5, 'rhodes': .45, 'piano': .55, 'bass': .42, 'drums': .6, 'heart': .75, 'geiger': .3}
mix = np.zeros((2 * N, 2), np.float32)
for k, x in STEMS.items():
    g = stem_gain[k] * (silence_gate if k != 'piano' else 1 - env_gate(B_STOP, SIL1 - .02, .01))
    mix += x * g[:, None]

# tape stop on the freeze: the music slows to a halt over 0.45 s, then silence until the sweep bar
def tape_stop(x, t0, d=.45, t_back=None):
    for loop in (0, 1):
        i0 = int((t0 + loop * FILM) * SR); n = int(d * SR)
        rate = np.linspace(1, 0, n) ** 1.6
        pos = i0 + np.cumsum(rate)
        seg = np.stack([np.interp(pos, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
        seg *= np.linspace(1, 0, n)[:, None] ** .5
        x[i0:i0 + n] = seg
        i1 = int(((t_back if t_back else t0 + d) + loop * FILM) * SR)
        x[i0 + n:i1] = 0
    return x
mix = tape_stop(mix, T_FREEZE, .45, b2t(B_SWEEP) - .01)

# filter sweep down from the sweep bar to the S14 resolve, then open again for the tail (one-pole low-pass, time-varying)
fc = np.full(2 * N, 16000.0)
sw = (bl >= B_SWEEP) & (bl < B_RESOLVE)
fc[sw] = 16000 * (350 / 16000) ** np.clip((bl[sw] - B_SWEEP) / 4.0, 0, 1)
op = (bl >= B_RESOLVE) & (bl < B_TAIL)
fc[op] = 350 * (16000 / 350) ** np.clip((bl[op] - B_RESOLVE) / 2.0, 0, 1)
a = np.exp(-2 * np.pi * fc / SR)
def onepole(x, a):
    y = np.zeros_like(x); s = np.zeros(x.shape[1])
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y
# two cascaded one-pole stages for a 12 dB/oct sweep; compiled loop via numba when available
try:
    from numba import njit
    @njit(cache=True)
    def _op(x, a):
        y = np.zeros_like(x); s0 = 0.0; s1 = 0.0
        for i in range(x.shape[0]):
            s0 = (1 - a[i]) * x[i, 0] + a[i] * s0; s1 = (1 - a[i]) * x[i, 1] + a[i] * s1
            y[i, 0] = s0; y[i, 1] = s1
        return y
    swept = _op(_op(mix.astype(np.float64), a), a)
except ImportError:
    swept = onepole(onepole(mix, a), a)
keep_full = ~((bl >= B_SWEEP) & (bl < B_TAIL))
mix = np.where(keep_full[:, None], mix, swept).astype(np.float32)

# gentle room and glue
mix = S.room(mix, size=.35, mix=.12)
mix *= (1 - env_gate(B_STOP, SIL1 - .005, .008))[:, None]   # true silence: no reverb tail either
# keep the second loop (decays from the end of loop 1 spill into its start)
out = mix[N:2 * N]
out = out / max(1e-6, np.abs(out).max()) * .7
os.makedirs(os.path.join(HERE, 'stems'), exist_ok=True)
for k, x in STEMS.items(): sf.write(os.path.join(HERE, 'stems', f'{k}.wav'), (x[N:2 * N] * stem_gain[k]).astype(np.float32), SR, subtype='FLOAT')
sf.write(os.path.join(ROOT, 'audio', 'music.wav'), out, SR, subtype='PCM_24')
json.dump({'sections_beats': {'groove': B_GROOVE, 'full': B_FULL, 'heart': B_HEART0, 'piano': B_PIANO, 'drums': B_DRUMS,
           'sweep': B_SWEEP, 'resolve': B_RESOLVE, 'tail': B_TAIL}, 'stop_s': B_STOP, 'freeze_s': T_FREEZE,
           'credits': S.credits(['upright', 'woodblock', 'bass_drum', 'snare2'])}, open(os.path.join(HERE, 'score_info.json'), 'w'), indent=1)
print('wrote audio/music.wav', out.shape, 'peak', float(np.abs(out).max()))
