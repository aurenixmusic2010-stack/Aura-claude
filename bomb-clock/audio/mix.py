"""Sound design, VO clean-up, sidechain duck and master for The Bomb Clock in Your Eyes.

  LIB=/root/lemo-opuscar /root/lemo-opuscar/.venv/bin/python audio/mix.py

Inputs : audio/vo.wav (the scratch VO, or the cleaned audio/vo_raw.wav once it exists), audio/music.wav (the score),
         analysis/cues.json and the physics probes (every SFX is placed from them, never by hand).
Outputs: audio/sfx.wav, audio/vo_clean.wav, audio/mix.wav (master: -14 LUFS integrated, true peak <= -1 dBTP),
         audio/mix_novo.wav (music + SFX + room tone, music not ducked: the bed for a new VO), audio/mix_report.json

Foley is synthesised here (lemo-opuscar core/audio/sfx.py building blocks plus numpy) because Freesound needs an API key;
the wood hits use the CC0 VCSL woodblock through lemo's sampler; the S14 pull-back whoosh is video-shotcraft's
whoosh-fast.mp3 (Mixkit SFX Free License, recorded in its ATTRIBUTION.md). Everything is laid out on two loops back to back
and the second loop is kept, so tails from the end of the film spill into frame 0 exactly as they will when it loops.
"""
import json, os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import maximum_filter1d, uniform_filter1d

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
LIB = os.environ.get('LIB', os.path.expanduser('~/lemo-opuscar')); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, clack, thump, noise, t_, env_exp, bp, lp, hp, norm
import pyloudnorm as pyln

FPS = 30
cues = json.load(open(os.path.join(ROOT, 'analysis', 'cues.json')))
FRAMES = cues['frames']; FILM = FRAMES / FPS; N = int(round(FILM * SR))
rng = np.random.default_rng(1955)
S.seed(55)
def T(frame): return frame / FPS
def M(name): return cues['marks'][name]
def SC(sid): return next(s for s in cues['scenes'] if s['id'] == sid)
def beat_after(f): return next((b for b in cues['beats'] if b >= f), f)

sfx = np.zeros((2 * N, 2), np.float32)              # two loops back to back
def put(x, frame, gain=1.0, pan=0.0, dt=0.0):
    for loop in (0, 1):
        add(sfx, np.asarray(x, np.float32), T(frame) + dt + loop * FILM, gain, pan)
def db(x): return 10 ** (x / 20)

# ------------------------------------------------------------------ building blocks
def geiger(v=1.0):
    d = .03; x = hp(noise(d), 2500) * env_exp(d, .0012) + np.sin(2 * np.pi * 4100 * t_(d)) * env_exp(d, .002) * .3
    return norm(x) * v
def crackle(d=.9, v=1.0):
    """needle drop: a soft low bump, then sparse vinyl crackle thinning out"""
    n = int(d * SR); x = np.zeros(n)
    k = rng.poisson(90 * d)
    for _ in range(k):
        s = int(rng.random() ** 1.6 * (n - 400)); a = (0.25 + rng.random()) * (1 - s / n)
        c = hp(noise(.004), 1500) * env_exp(.004, .0006) * a; x[s:s + len(c)] += c[:n - s]
    x += lp(noise(d), 160) * env_exp(d, .05) * .5 * 0.6
    return norm(bp(x, 60, 9000)) * v
def whoosh_low(d=.32, v=1.0):
    n = noise(d); tt = t_(d); out = np.zeros_like(n)
    for i in range(0, len(n), 480):
        hi = min(len(n), i + 480); f = 180 + 700 * np.sin(np.pi * i / len(n)) ** 2
        out[i:hi] = bp(n[max(0, i - 2400):hi], f * .6, f * 1.4)[-(hi - i):]
    return norm(out * np.sin(np.pi * tt / d) ** 1.5) * v
def stamp(v=1.0, heavy=False):
    """rubber stamp on paper: low thock + paper slap + a little rattle of the desk"""
    d = .45 if heavy else .3; tt = t_(d)
    body = np.sin(2 * np.pi * (62 if heavy else 85) * tt * (1 - .25 * tt)) * env_exp(d, .09 if heavy else .05)
    slap = bp(noise(d), 700, 3200) * env_exp(d, .012)
    thock = bp(noise(d), 180, 650) * env_exp(d, .03)
    return norm(body * (1.2 if heavy else .8) + slap * .9 + thock * .7) * v
def pixel_pop(v=1.0, f0=220.0):
    """a square-wave blip falling in pitch, an octave below the usual 8-bit pop so it isn't cute"""
    d = .14; tt = t_(d); f = f0 * (1 - .55 * tt / d)
    ph = np.cumsum(f) / SR; sq = np.sign(np.sin(2 * np.pi * ph)) * .6 + np.sin(2 * np.pi * ph * .5) * .4
    return norm(lp(sq, 3500) * env_exp(d, .045)) * v
def paper_tear(d=.32, v=1.0):
    n = noise(d); tt = t_(d)
    am = np.clip(uniform_filter1d(rng.standard_normal(len(n)), 90) * 6, 0, None)   # rough, fibrous
    return norm(bp(n, 900, 6500) * am * np.minimum(1, tt / .04) * env_exp(d, .16)) * v
def tick(v=1.0, pitch=2.2):
    x = S.hit('woodblock', 'c', .7)[: int(.05 * SR)]
    x = np.interp(np.arange(0, len(x) - 1, pitch), np.arange(len(x)), x)
    return norm(hp(x, 1500)) * v
def wood(v=1.0, pitch=1.0, vel='b'):
    x = S.hit('woodblock', vel, .9)[: int(.25 * SR)]
    if pitch != 1.0: x = np.interp(np.arange(0, len(x) - 1, pitch), np.arange(len(x)), x)
    return norm(x) * v
def slap(v=1.0):
    d = .12; return norm(bp(noise(d), 500, 4000) * env_exp(d, .009) + lp(noise(d), 250) * env_exp(d, .02) * .4) * v
def squeak(d=.6, f0=320, f1=640, v=1.0):
    """membrane stretch: a rubbery glide with a slow vibrato"""
    tt = t_(d); f = f0 + (f1 - f0) * (tt / d) ** 1.4 + 9 * np.sin(2 * np.pi * 7 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * np.sin(2 * np.pi * 2 * np.cumsum(f) / SR)
    x = x * np.sin(np.pi * tt / d) ** 2 + bp(noise(d), 300, 1500) * .08
    return norm(lp(x, 2500)) * v
def latch(v=1.0):
    d = .05; tt = t_(d)
    x = hp(noise(d), 3000) * env_exp(d, .0015) + np.sin(2 * np.pi * 3200 * tt) * env_exp(d, .006) * .5 + np.sin(2 * np.pi * 1700 * tt) * env_exp(d, .01) * .3
    return norm(x) * v
def printer(d, v=1.0, rate=48.0, slow=0.0):
    """thermal printer: a stepper buzz plus head clicks, `slow` drags the step rate down"""
    tt = t_(d); fr = rate * (1 - slow * tt / d)
    ph = np.cumsum(fr) / SR; pulses = (np.sin(2 * np.pi * ph) > .86).astype(float)
    clicks = bp(noise(d), 1200, 5000) * uniform_filter1d(pulses, 40)
    motor = np.sin(2 * np.pi * 118 * tt) * .25 + np.sin(2 * np.pi * 236 * tt) * .1
    env = np.minimum(1, tt / .01) * np.minimum(1, (d - tt) / .02)
    return norm((clicks + motor * .5) * env) * v
def glass_tink(v=1.0):
    d = .5; tt = t_(d)
    x = sum(a * np.sin(2 * np.pi * f * tt) * env_exp(d, tau) for f, a, tau in [(2830, 1, .09), (4170, .5, .05), (6230, .25, .03)])
    return norm(x + lp(noise(d), 300) * env_exp(d, .015) * .6) * v
def shuffle(d=.35, v=1.0):
    n = noise(d); tt = t_(d); am = np.abs(np.sin(2 * np.pi * 11 * tt)) ** 2 * np.sin(np.pi * tt / d)
    return norm(bp(n, 600, 5000) * am) * v
def soft_pop(v=1.0):
    d = .12; tt = t_(d); f = 900 - 500 * tt / d
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(d, .025) + bp(noise(d), 600, 2500) * env_exp(d, .006) * .5) * v
def plop(v=1.0):
    d = .14; tt = t_(d); f = 260 + 300 * np.exp(-tt / .02)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(d, .04)) * v
def deflate(d=.9, v=1.0):
    tt = t_(d); f = 520 * np.exp(-tt / .45) + 150; flutter = 1 + .35 * np.sin(2 * np.pi * 27 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * flutter * np.minimum(1, tt / .03) * (1 - tt / d) ** .7
    return norm(lp(x, 2200) + bp(noise(d), 800, 3000) * .12 * (1 - tt / d)) * v
def scribble(d=.3, v=1.0):
    n = noise(d); tt = t_(d); am = np.abs(np.sin(2 * np.pi * 7.5 * tt)) * (.6 + .4 * rng.random(len(n)))
    return norm(bp(n, 1800, 7000) * uniform_filter1d(am, 60) * np.sin(np.pi * tt / d) ** .5) * v
def pen_scratch(d, v=1.0):
    n = noise(d); tt = t_(d); am = uniform_filter1d(np.abs(rng.standard_normal(len(n))), 300) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 3.1 * tt)))
    return norm(bp(n, 2500, 8000) * am * np.minimum(1, tt / .02) * np.minimum(1, (d - tt) / .05)) * v
def rustle(d=.4, v=1.0):
    n = noise(d); tt = t_(d); am = uniform_filter1d(np.abs(rng.standard_normal(len(n))), 500) ** 2
    return norm(bp(n, 1500, 7000) * am * np.sin(np.pi * tt / d)) * v
def reverse_swell(d=.55, v=1.0):
    tt = t_(d); x = bp(noise(d), 300, 4000) * (tt / d) ** 3
    return norm(x + np.sin(2 * np.pi * 220 * tt) * (tt / d) ** 4 * .2) * v
def tape_stretch(d, v=1.0):
    """a long tape-stretch whine: a warbling, slowly falling tone under the truck"""
    tt = t_(d); f = 310 - 90 * tt / d + 6 * np.sin(2 * np.pi * .9 * tt) + 3 * np.sin(2 * np.pi * 5.3 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(2 * np.pi * 1.5 * np.cumsum(f) / SR)
    return norm(lp(x, 1600) * np.sin(np.pi * tt / d) ** .8) * v
def crinkle(d=.7, v=1.0):
    n = int(d * SR); x = np.zeros(n)
    for _ in range(int(140 * d)):
        s = int(rng.random() * (n - 900)); c = bp(noise(.008), 1500, 8000) * env_exp(.008, .002) * (.3 + rng.random())
        x[s:s + len(c)] += c[:n - s]
    return norm(x * np.sin(np.pi * t_(d) / d)) * v
def mp3(path):
    tmp = os.path.join(HERE, 'tmp_whoosh.wav')
    subprocess.run([os.path.join(ROOT, 'tools/ffmpeg7/ffmpeg'), '-y', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), tmp], check=True)
    x, _ = sf.read(tmp); os.remove(tmp); return x

# ------------------------------------------------------------------ the foley, scene by scene (all frames from cues.json)
paths = json.load(open(os.path.join(ROOT, 'blender', 'camera_paths.json')))
# S01: needle-drop crackle on frame 0, three Geiger clicks at 0:00.3, a low whoosh into the punch, the stamp thud
put(crackle(1.0), 0, db(-24))
for k, dt in enumerate((0.30, 0.36, 0.47)): put(geiger(), 0, db(-20 - 2 * k), pan=[-.2, .25, -.05][k], dt=dt)
land = paths['S01']['punch_land']
put(whoosh_low(.34), land - 9, db(-17))
s01_stamp = SC('S01')['start'] + round(1.6 * 30)
put(stamp(), s01_stamp, db(-12))
# S03: a soft pixel pop an octave down on every blip, a paper tear on the stamp
land3 = json.load(open(os.path.join(ROOT, 'manim', 'bombcurve_layout.json')))['land_frame']
for k, b in enumerate(cues['blips']): put(pixel_pop(f0=220 * (1 + .06 * k)), b, db(-21), pan=-.3 + .07 * k)
put(paper_tear(), beat_after(land3 + 1) - 2, db(-19)); put(stamp(.8), beat_after(land3 + 1), db(-15))
# S04: a rain of ticks for the spheres, a wood-block thunk for the cow, a paper slap on "you ate both", a 6-frame hold, the thud
p4 = json.load(open(os.path.join(ROOT, 'physics', 'renders', 'S04', 'probe.json')))
s4 = SC('S04')['start']; B4, C4 = s4 + p4['0']['cuts']['B'], s4 + p4['0']['cuts']['C']
for _ in range(110):
    f = s4 + 2 + rng.random() ** .8 * (B4 - s4 - 4)
    put(tick(rng.uniform(.4, 1.0), pitch=rng.uniform(1.8, 2.8)), f, db(-30), pan=rng.uniform(-.6, .6))
cow = next(int(k) for k, v in sorted(p4.items(), key=lambda kv: int(kv[0])) if v['cow_landed'] >= 0)
put(wood(1.0, .5, 'a'), s4 + cow, db(-14)); put(thump(1, 72), s4 + cow, db(-22))
put(slap(), C4, db(-16))
put(thump(1, 58), C4 + 6, db(-17)); put(wood(.7, .6, 'a'), C4 + 6, db(-22))
# S05: membrane stretch for the division, latch clicks on the locks, thermal-printer chatter for the receipt
born = M('S05_born')['start']
put(squeak(.65), born - 20, db(-25))
locks = M('S05_locks')['start']
for k in range(12): put(latch(), locks + 2 * k, db(-24 - (k % 3)), pan=.25)
r5 = M('S05_receipt')['start']
put(printer(8 * 2.2 / FPS + .12), r5, db(-20))
# S06: paper shuffle, a single Geiger click as 2005 lands, the loupe set down on glass, a light-table hum (very low)
s6 = SC('S06'); roll1 = beat_after(s6['start'] + 12); brk = beat_after(s6['start'] + 36); loupe = beat_after(s6['start'] + 56)
put(shuffle(.4), s6['start'], db(-24), pan=-.3); put(shuffle(.3), s6['start'] + 16, db(-27), pan=.35)
put(geiger(), roll1, db(-21))
put(glass_tink(), loupe, db(-22)); put(thump(1, 110), loupe, db(-28))
hum_d = (s6['end'] - s6['start']) / FPS; tt = t_(hum_d)
hum = (np.sin(2 * np.pi * 100 * tt) + .4 * np.sin(2 * np.pi * 200 * tt)) * np.minimum(1, tt / .05) * np.minimum(1, (hum_d - tt) / .01)
put(hum, s6['start'], db(-44))
# S07: 10 soft pops, 10 drop-ins, a long rubbery deflate, a pen scribble for the circle
p7 = json.load(open(os.path.join(ROOT, 'physics', 'renders', 'S07', 'probe.json')))
last7 = p7[str(len(p7) - 1)]; s7 = SC('S07')['start']
for p in last7['pops']: put(soft_pop(), s7 + p['frame'], db(-22), pan=((p['at'] or [540])[0] - 540) / 700)
for d in last7['drops']: put(plop(), s7 + d['frame'] + 9, db(-24), pan=(d['at'][0] - 540) / 700)
put(deflate(.95), M('S07_lose_weight')['start'], db(-21))
put(scribble(.3), M('S07_dont_leave')['start'], db(-23), pan=.4)
# S08: a quiet block clack for each swap (the music's kick is the heartbeat)
p8 = json.load(open(os.path.join(ROOT, 'physics', 'renders', 'S08', 'probe.json'))); s8 = SC('S08')['start']
prev = 0
for k in sorted(p8, key=int):
    n = p8[k]['replaced']
    if n > prev: put(clack(1.1), s8 + int(k), db(-28), pan=-.35)
    prev = n
# S09: pen-on-paper scratch while the brain draws, a tag rustle; all cut at the silence
s9 = SC('S09'); put(pen_scratch(19 / FPS), s9['start'], db(-25))
put(rustle(.45), cues['words'][[w['line'] for w in cues['words']].index('p21')]['start'], db(-24), pan=.3)
# S10: (silence 1128-1172: room tone only) a heavy stamp on "not once"
put(stamp(1.0, heavy=True), M('S10_not_once')['start'], db(-9))
# S11: a soft scatter of wooden blocks on the blast, a reverse swell into the rebuild, a pixel blip on the exclamation
p11 = json.load(open(os.path.join(ROOT, 'physics', 'renders', 'S11', 'probe.json')))['0']['events']; s11 = SC('S11')['start']
for _ in range(70):
    f = s11 + p11['BLAST'] + rng.random() ** 2.2 * 28
    put(wood(rng.uniform(.3, 1.0), rng.uniform(.8, 2.2), 'c'), f, db(-25), pan=rng.uniform(-.8, .8))
put(reverse_swell(.5), s11 + p11['FREEZE'] - 15, db(-23))
put(pixel_pop(f0=330), s11 + p11['FREEZE'], db(-22), pan=.15)
# S12: a slow tape stretch under the truck
s12 = SC('S12'); put(tape_stretch((s12['end'] - s12['start'] - 12) / FPS), s12['start'] + 6, db(-29))
# S13: the printer chatter slows and stutters, then a tiny paper tear
s13 = M('S13_babies')['start']
for i, dt in enumerate([0, 3, 6, 10, 13, 19, 26]):
    put(printer(.075 + .012 * i, rate=48 - 4 * i, slow=.3), s13 + dt, db(-21 - 0.6 * i))
put(paper_tear(.18), M('S13_carry')['end'], db(-25))
# S14: the receipt curls, then the whoosh out of the lens (shotcraft whoosh-fast.mp3, Mixkit SFX Free License)
s14 = SC('S14')['start']; put(crinkle(.75), s14, db(-23))
wh = mp3('/home/user/repos/video-shotcraft/template/public/audio/whoosh-fast.mp3')
put(norm(wh), s14 + paths['S14']['hold'] - 3, db(-16))
# ------------------------------------------------------------------ kinetic transitions and motion graphics (analysis/motion.json)
def whoosh_fast(d=.24, v=1.0, lo=500, hi=5200):
    n = noise(d); tt = t_(d); out = np.zeros_like(n)
    for i in range(0, len(n), 240):
        h2 = min(len(n), i + 240); u = i / len(n); f = lo + (hi - lo) * np.sin(np.pi * u) ** 1.5
        out[i:h2] = bp(n[max(0, i - 1200):h2], f * .7, min(f * 1.4, 20000))[-(h2 - i):]
    return norm(out * np.sin(np.pi * tt / d) ** 1.2) * v
def ink_swell(d=.3, v=1.0):
    tt = t_(d); x = lp(noise(d), 900) * (tt / d) ** 2.2 + np.sin(2 * np.pi * 55 * tt) * (tt / d) ** 3 * .5
    return norm(x) * v
def paper_slide(d=.27, v=1.0):
    n = noise(d); tt = t_(d); am = np.sin(np.pi * tt / d) ** .7 * (1 + .3 * np.sin(2 * np.pi * 31 * tt))
    return norm(bp(n, 700, 6000) * am) * v
def press_clunk(v=1.0):
    d = .32; x = np.zeros(int(d * SR))
    for k, (at_, g) in enumerate([(0, 1.0), (.045, .7)]):
        c = latch(1.0) * g; s0 = int(at_ * SR); x[s0:s0 + len(c)] += c[:len(x) - s0]
    th = thump(1, 92) * .9; x[:len(th)] += th[:len(x)]
    return norm(x + bp(noise(d), 300, 2500) * env_exp(d, .03) * .25) * v
def flick(v=1.0):
    d = .05; tt = t_(d)
    return norm(hp(noise(d), 2500) * env_exp(d, .004) + np.sin(2 * np.pi * 1800 * tt) * env_exp(d, .008) * .4) * v
def bloop(v=1.0):
    d = .32; tt = t_(d); f = 700 * np.exp(-tt / .1) + 120
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(d, .12)) * v
motion = json.load(open(os.path.join(ROOT, 'analysis', 'motion.json')))
for t in motion['transitions']:
    at = SC(t['into'])['start']; k = t['kind']; pre, post = t.get('pre', 0), t.get('post', 0)
    if k == 'whip':
        pan = {'left': -.5, 'right': .5}.get(t.get('dir'), 0.0)
        put(whoosh_fast(.28), at - pre - 1, db(-17), pan=pan)
    elif k == 'zoom':
        put(whoosh_fast(.32, lo=300, hi=7000), at - pre - 1, db(-18)); put(soft_pop(), at, db(-24))
    elif k == 'slide':
        put(paper_slide((pre + 1) / FPS), at - pre, db(-19)); put(slap(), at - 1, db(-24))
    elif k == 'dots':
        put(ink_swell((pre + 1) / FPS), at - pre, db(-19)); put(thump(1, 64), at, db(-22)); put(shuffle(.22), at + 1, db(-28))
    elif k == 'slam':
        put(stamp(.9, heavy=True), at, db(-13))
    elif k == 'split':
        put(press_clunk(), at, db(-17))
# the case tracker flicks over to the next exhibit
ex = motion['exhibits']; prev = None
for sc_ in cues['scenes']:
    lab = ex.get(sc_['id'])
    if lab != prev and sc_['id'] != 'S01':
        f0 = cues['silence']['match_cut'] if sc_['id'] == 'S10' else sc_['start']
        put(flick(), f0 + 1, db(-27), pan=.55)
    prev = lab
put(flick(), SC('S14')['start'] + motion['case_back_in_s14'], db(-27), pan=.55)
# marker strokes, the "tiny." shrink, the target lock on the pupil
words = cues['words']
wl = lambda line, i: [w for w in words if w['line'] == line][i]['start']
put(bloop(), wl('p04', 3) + 8, db(-24))
put(latch(), SC('S01')['start'] + 6, db(-27), pan=-.2); put(latch(), SC('S01')['start'] + 28, db(-25), pan=.2)
for f_, d_ in [(land3 + 5, .22), (M('S08_ever')['start'], .26), (wl('p24', 1) + 4, .26), (M('S12_fading')['start'] + 2, .26)]:
    put(scribble(d_), f_, db(-25), pan=.25)

SFX = sfx[N:2 * N].copy()
sf.write(os.path.join(HERE, 'sfx.wav'), SFX, SR, subtype='FLOAT')

# ------------------------------------------------------------------ paper room tone (periodic, so the loop has no seam)
spec = np.fft.rfft(rng.standard_normal(N)); fr = np.fft.rfftfreq(N, 1 / SR)
shape = 1 / np.maximum(fr, 20) ** .9 * (1 / (1 + (fr / 1400) ** 2)) + 2e-4 * ((fr > 3500) & (fr < 9000))
room = np.fft.irfft(spec * shape, N); room = room / np.sqrt(np.mean(room ** 2)) * db(-61)
ROOM = np.stack([room, np.roll(room, SR // 3)], 1).astype(np.float32)

# ------------------------------------------------------------------ VO clean-up: HPF 80 Hz, gentle de-ess, 3:1 slow-attack compression, no reverb
vo_path = os.path.join(HERE, 'vo_raw_timed.wav') if os.path.exists(os.path.join(HERE, 'vo_raw_timed.wav')) else os.path.join(HERE, 'vo.wav')
vo, sr = sf.read(vo_path); vo = vo if vo.ndim == 1 else vo.mean(1)
if sr != SR: vo = resample_poly(vo, SR, sr)
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
def follow(x, att, rel):
    a, r = np.exp(-1 / (att * SR)), np.exp(-1 / (rel * SR)); e = 0.0; out = np.empty_like(x)
    for i, c in enumerate(x):
        e = a * e + (1 - a) * c if c > e else r * e + (1 - r) * c; out[i] = e
    return out
vo = sosfilt(butter(2, 80, 'high', fs=SR, output='sos'), vo)
ess = sosfilt(butter(2, [5000, 9500], 'band', fs=SR, output='sos'), vo)
ee = follow(np.abs(ess), .002, .06); thr_e = np.percentile(ee[ee > 1e-4], 90) if np.any(ee > 1e-4) else 1
gain_e = np.where(ee > thr_e, (thr_e + (ee - thr_e) / 4) / np.maximum(ee, 1e-9), 1.0)
vo = vo - ess + ess * gain_e                                    # only the sibilance band is turned down
env = follow(np.abs(vo), .025, .2); thr = np.percentile(env[env > 1e-4], 60)
vo = vo * np.where(env > thr, (thr + (env - thr) / 3) / np.maximum(env, 1e-9), 1.0)
vo = vo / np.max(np.abs(vo)) * db(-3)
sf.write(os.path.join(HERE, 'vo_clean.wav'), vo.astype(np.float32), SR, subtype='FLOAT')

# ------------------------------------------------------------------ sidechain duck: music about 10 dB under the voice
music, msr = sf.read(os.path.join(HERE, 'music.wav')); assert msr == SR
music = music[:N] if len(music) >= N else np.pad(music, ((0, N - len(music)), (0, 0)))
venv = follow(np.abs(vo), .03, .3)
act = np.clip((20 * np.log10(np.maximum(venv, 1e-6)) + 46) / 14, 0, 1)    # 0 below -46 dBFS, 1 above -32 dBFS
duck = db(-10.0 * act)[:, None]
VO2 = np.stack([vo, vo], 1)
MUSIC_LEVEL = db(-2.0)

def master(x, target=-14.0, tp=-1.0):
    meter = pyln.Meter(SR)
    for _ in range(3):
        x = x * db(target - meter.integrated_loudness(x))
        # true-peak limiter: 4x oversampled peak detection, 2 ms look-ahead, smooth gain
        up = resample_poly(x, 4, 1, axis=0)
        pk = maximum_filter1d(np.abs(up).max(1), size=4 * int(.002 * SR) * 2 + 1)[::4][:len(x)]
        ceil = db(tp - 0.15)
        g = np.minimum(1, ceil / np.maximum(pk, 1e-9))
        g = np.minimum(g, uniform_filter1d(g, int(.004 * SR)))
        g = uniform_filter1d(g, int(.002 * SR))
        x = x * g[:, None]
    return x
mix = master(VO2 * 1.0 + music * duck * MUSIC_LEVEL + SFX + ROOM)
novo = master(music * MUSIC_LEVEL + SFX + ROOM)
sf.write(os.path.join(HERE, 'mix.wav'), mix.astype(np.float32), SR, subtype='FLOAT')
sf.write(os.path.join(HERE, 'mix_novo.wav'), novo.astype(np.float32), SR, subtype='FLOAT')

meter = pyln.Meter(SR)
up = resample_poly(mix, 4, 1, axis=0)
rep = {'integrated_lufs': round(meter.integrated_loudness(mix), 2), 'true_peak_dbtp': round(20 * np.log10(np.abs(up).max()), 2),
       'sample_peak_dbfs': round(20 * np.log10(np.abs(mix).max()), 2), 'vo_source': os.path.basename(vo_path),
       'silence_rms_dbfs': round(20 * np.log10(np.sqrt(np.mean(mix[int(T(cues['silence']['start']) * SR) + 2400:int(T(cues['silence']['end']) * SR) - 2400] ** 2)) + 1e-12), 1),
       'loop_seam_jump': round(float(np.abs(mix[0] - mix[-1]).max()), 5), 'novo_lufs': round(meter.integrated_loudness(novo), 2)}
json.dump(rep, open(os.path.join(HERE, 'mix_report.json'), 'w'), indent=1)
print(json.dumps(rep))
