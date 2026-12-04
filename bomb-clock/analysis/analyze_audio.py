#!/usr/bin/env python3
"""The timing brain. Everything in the film snaps to what this writes.

  python3 analysis/analyze_audio.py vo     VO only    -> analysis/vo_analysis.json, analysis/plan.json
  python3 analysis/analyze_audio.py cues   VO + music -> analysis/cues.json, beat_data.json, grid_drift.json, plot_cues.png

VO source: audio/vo_raw.wav (the user's own recording) if it exists, else audio/vo.wav (scratch guide voice).
All analysis at 48 kHz mono with hop_length = 1600, so one analysis frame = one video frame at 30 fps.
Times are kept in float seconds until the last step, then converted to frames.
"""
import json, os, re, sys, difflib
import numpy as np, librosa, soundfile as sf
from scipy.signal import butter, sosfiltfilt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FPS, SR, HOP = 30, 48000, 1600
BPM_NOMINAL = 86.0
SNAP_S = 0.080            # a cut moves to a beat only if the beat is within 80 ms of the planned boundary
PREROLL_S = 0.10          # a cut sits this long before the scene's first word

def fr(t): return int(round(t * FPS))
def load(path): return librosa.load(path, sr=SR, mono=True)[0]
def vo_path():
    raw = os.path.join(ROOT, 'audio', 'vo_raw.wav')
    return raw if os.path.exists(raw) else os.path.join(ROOT, 'audio', 'vo.wav')

# ---------------------------------------------------------------- text normalisation
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
def two(n):
    if n < 20: return ONES[n]
    return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
def num_words(s):
    n = int(s)
    if 1100 <= n <= 1999: return two(n // 100) + ' ' + (two(n % 100) if n % 100 else 'hundred')
    if 2000 <= n <= 2009: return 'two thousand' + ('' if n == 2000 else ' ' + ONES[n - 2000])
    if 2010 <= n <= 2099: return 'twenty ' + two(n % 100)
    if n < 100: return two(n)
    if n < 1000: return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + two(n % 100))
    return s
def canon(text):
    t = text.lower().replace('%', ' percent').replace('’', "'")
    t = re.sub(r'(\d+)', lambda m: ' ' + num_words(m.group(1)) + ' ', t)
    t = re.sub(r"[^a-z' ]+", ' ', t.replace('-', ' '))
    return [w.strip("'") for w in t.split() if w.strip("'")]

# ---------------------------------------------------------------- stage 1: voice
def stage_vo():
    script = json.load(open(os.path.join(HERE, 'script.json')))
    path = vo_path(); y = load(path); dur_vo = len(y) / SR
    print('VO:', os.path.relpath(path, ROOT), f'{dur_vo:.2f} s')
    rms = librosa.feature.rms(y=y, frame_length=2 * HOP, hop_length=HOP, center=True)[0]
    iv = librosa.effects.split(y, top_db=35, frame_length=1024, hop_length=240)
    phr = []
    for a, b in iv:
        a, b = a / SR, b / SR
        if phr and a - phr[-1][1] < 0.15: phr[-1][1] = b
        else: phr.append([a, b])

    from faster_whisper import WhisperModel
    model = WhisperModel(os.environ.get('WHISPER_MODEL', 'base.en'), device='cpu', compute_type='int8')
    from scipy.signal import resample_poly
    y16 = resample_poly(y, 1, 3).astype(np.float32)          # 48 kHz -> 16 kHz array (avoids PyAV file decoding)
    segs, _ = model.transcribe(y16, language='en', word_timestamps=True, beam_size=5, condition_on_previous_text=False,
                               initial_prompt='Carbon-14, DNA, Sweden, 1955, 1963, 2005.')
    heard = []   # canonical tokens with times
    for s in segs:
        for w in s.words:
            toks = canon(w.word)
            for i, tk in enumerate(toks):   # a word that expands (1955 -> nineteen fifty five) shares its span
                a = w.start + (w.end - w.start) * i / len(toks); b = w.start + (w.end - w.start) * (i + 1) / len(toks)
                heard.append((tk, a, b))

    # script tokens
    toks = []   # (line_id, idx, token)
    for L in script['lines']:
        for i, tk in enumerate(canon(L['spoken'])): toks.append((L['id'], i, tk))
    sm = difflib.SequenceMatcher(a=[t[2] for t in toks], b=[h[0] for h in heard], autojunk=False)
    times = [None] * len(toks)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): times[blk.a + k] = heard[blk.b + k][1:]
    matched = sum(t is not None for t in times)
    # fill gaps by interpolation between matched neighbours
    for i in range(len(times)):
        if times[i] is None:
            j = i - 1
            while j >= 0 and times[j] is None: j -= 1
            k = i + 1
            while k < len(times) and times[k] is None: k += 1
            a = times[j][1] if j >= 0 else 0.0
            b = times[k][0] if k < len(times) else dur_vo
            n = k - j - 1; p = i - j - 1
            times[i] = (a + (b - a) * p / n, a + (b - a) * (p + 1) / n)
    # Whisper word times drift by a few hundred ms. Anchor each line's first and last word to the real voice
    # onsets/offsets from librosa.effects.split (sample accurate), then map the inner words onto that span.
    # Lines are aligned to runs of voice intervals by dynamic programming. A line may also start or end in the
    # middle of an interval (two lines spoken without a pause); then the boundary keeps Whisper's time.
    lw = []
    for L in script['lines']:
        idx = [k for k, t in enumerate(toks) if t[0] == L['id']]
        lw.append((idx, times[idx[0]][0], times[idx[-1]][1]))
    A_ = [a for a, b in phr]; B_ = [b for a, b in phr]; m_, n_ = len(phr), len(lw)
    def c_start(a, w0):   # Whisper tends to start a word early, inside the pause before it
        d = a - w0; return 0.5 * d if d >= 0 else 2.0 * -d
    MID = 0.4
    INF = 1e9; dp = {}; back = {}
    for j in range(m_):                       # line 0 ends at interval j (s=0 end of interval, s=1 mid-interval)
        for s in (0, 1):
            dp[(0, j, s)] = c_start(A_[0], lw[0][1]) + (abs(B_[j] - lw[0][2]) if s == 0 else MID)
    for k in range(1, n_):
        for (kk, j, s), c in [(key, v) for key, v in dp.items() if key[0] == k - 1]:
            i0 = j + 1 if s == 0 else j
            if i0 >= m_: continue
            sc = c_start(A_[i0], lw[k][1]) if s == 0 else MID
            for j2 in range(i0, m_):
                for s2 in (0, 1):
                    if s2 == 1 and k == n_ - 1: continue
                    cost = c + sc + (abs(B_[j2] - lw[k][2]) if s2 == 0 else MID)
                    if cost < dp.get((k, j2, s2), INF): dp[(k, j2, s2)] = cost; back[(k, j2, s2)] = (j, s)
    end_key = min((key for key in dp if key[0] == n_ - 1), key=lambda key: dp[key])
    dpath = [end_key]
    while dpath[-1][0] > 0: k, j, s = dpath[-1]; pj, ps = back[dpath[-1]]; dpath.append((k - 1, pj, ps))
    dpath.reverse()
    refined = list(times); prev = (None, 0)
    for k, j, s in dpath:
        idx, w0, w1 = lw[k]
        pj, ps = prev
        i0 = 0 if pj is None else (pj + 1 if ps == 0 else pj)
        r0 = A_[i0] if (pj is None or ps == 0) else w0
        r1 = B_[j] if s == 0 else w1
        if r1 <= r0 + 0.05: r0, r1 = w0, w1
        prev = (j, s)
        span = max(1e-3, w1 - w0)
        for k in idx:
            a, b = times[k]
            refined[k] = (r0 + (a - w0) / span * (r1 - r0), r0 + (b - w0) / span * (r1 - r0))
    times = refined
    words = [{'line': t[0], 'i': t[1], 'w': t[2], 't0': round(tt[0], 3), 't1': round(tt[1], 3)} for t, tt in zip(toks, times)]
    W = {(w['line'], w['i']): w for w in words}
    lines = []
    for L in script['lines']:
        ws = [w for w in words if w['line'] == L['id']]
        lines.append({'id': L['id'], 'scene': L['scene'], 'text': L['display'], 't0': ws[0]['t0'], 't1': ws[-1]['t1']})
    caps = [{'text': c['text'], 'key': c['key'], 't0': W[(c['line'], c['t0'])]['t0'], 't1': W[(c['line'], c['t1'])]['t1']} for c in script['captions']]
    marks = {k: {'t0': W[(v[0], v[1])]['t0'], 't1': W[(v[0], v[2])]['t1']} for k, v in script['marks'].items()}
    asr_text = ' '.join(h[0] for h in heard); script_text = ' '.join(t[2] for t in toks)
    asr_ratio = difflib.SequenceMatcher(a=script_text.split(), b=asr_text.split(), autojunk=False).ratio()

    # ---- plan for the score: scene starts, designed silence, film length
    scenes = []
    for L in lines:
        if not scenes or scenes[-1]['id'] != L['scene']: scenes.append({'id': L['scene'], 'first_word': L['t0'], 'last_word': L['t1']})
        else: scenes[-1]['last_word'] = L['t1']
    s09 = next(s for s in scenes if s['id'] == 'S09')
    beat = 60.0 / BPM_NOMINAL
    sil0 = s09['last_word'] + 0.20
    sil1 = np.ceil((sil0 + 1.0) / beat) * beat
    vo_end = lines[-1]['t1']
    n_beats = max(86, int(np.ceil((vo_end + 1.4) * BPM_NOMINAL / 60.0)))
    film = n_beats * 60.0 / BPM_NOMINAL
    for s in scenes:
        s['cut_plan'] = 0.0 if s['id'] == 'S01' else (round(sil0, 3) if s['id'] == 'S10' else round(s['first_word'] - PREROLL_S, 3))
    plan = {'film_seconds': round(film, 4), 'frames': fr(film), 'bpm': BPM_NOMINAL, 'beats_in_loop': n_beats, 'beat_s': beat,
            'silence': [round(sil0, 3), round(sil1, 3)], 'scenes': scenes, 'marks': marks, 'vo_end': vo_end}
    json.dump(plan, open(os.path.join(HERE, 'plan.json'), 'w'), indent=1)
    out = {'source': os.path.relpath(path, ROOT), 'vo_seconds': dur_vo, 'whisper_model': os.environ.get('WHISPER_MODEL', 'base.en'),
           'asr_match_ratio': round(asr_ratio, 4), 'tokens_matched': f'{matched}/{len(toks)}', 'asr_text': asr_text,
           'words': words, 'lines': lines, 'captions': caps, 'marks': marks,
           'phrases_split': [[round(a, 3), round(b, 3)] for a, b in phr], 'rms': [round(float(v), 5) for v in rms]}
    json.dump(out, open(os.path.join(HERE, 'vo_analysis.json'), 'w'), indent=1)
    print(f'ASR match {asr_ratio:.3f}, tokens matched {matched}/{len(toks)}; film {film:.3f} s ({n_beats} beats); silence {sil0:.2f}-{sil1:.2f}')
    if asr_ratio < 0.93: print('WARNING: the transcript differs from the script; listen to the VO and check vo_analysis.json asr_text')

# ---------------------------------------------------------------- stage 2: cues
def band(y, lo, hi):
    sos = butter(4, [lo, hi] if lo else hi, btype='band' if lo else 'low', fs=SR, output='sos')
    return sosfiltfilt(sos, y)

def stage_cues():
    vo = json.load(open(os.path.join(HERE, 'vo_analysis.json')))
    plan = json.load(open(os.path.join(HERE, 'plan.json')))
    N = plan['frames']; film = plan['film_seconds']
    m = load(os.path.join(ROOT, 'audio', 'music.wav'))
    m = np.pad(m, (0, max(0, int(film * SR) - len(m))))[:int(film * SR)]
    yv = load(vo_path()); yv = np.pad(yv, (0, max(0, len(m) - len(yv))))[:len(m)]

    # beats: librosa beat_track, then least-squares grid fit (do not trust the tempo scalar)
    tempo, bt = librosa.beat.beat_track(y=m, sr=SR, hop_length=HOP, start_bpm=BPM_NOMINAL, tightness=400, units='time')
    i = np.arange(len(bt)); A = np.vstack([i, np.ones_like(i)]).T
    (T, t0), *_ = np.linalg.lstsq(A, bt, rcond=None)
    # fine transients for grid validation (hop 240 = 5 ms)
    on_fine = librosa.onset.onset_detect(y=m, sr=SR, hop_length=240, backtrack=False, units='time')
    # strong transients only (top half of onset strength) for coverage
    env_f = librosa.onset.onset_strength(y=m, sr=SR, hop_length=240)
    on_idx = librosa.onset.onset_detect(onset_envelope=env_f, sr=SR, hop_length=240, units='frames')
    strong = on_fine[env_f[on_idx] >= np.median(env_f[on_idx])] if len(on_idx) else on_fine
    def score(T_, t0_):
        g = np.arange(t0_ % T_, film, T_)
        d = np.array([np.min(np.abs(on_fine - x)) if len(on_fine) else 1 for x in g])
        hit = d < 0.035
        cov = float(np.mean([np.min(np.abs(g - x)) < 0.035 for x in strong])) if len(strong) else 0.0
        return {'T': T_, 'bpm': 60 / T_, 't0': t0_ % T_, 'match': float(hit.mean()), 'coverage': cov,
                'score': 0.5 * float(hit.mean()) + 0.5 * cov, 'mean_abs_ms': float(d[hit].mean() * 1000) if hit.any() else None}
    nominal = 60.0 / BPM_NOMINAL
    cands = {'fit_1x': score(T, t0), 'fit_0.5x': score(T * 2, t0), 'fit_2x': score(T / 2, t0), 'composed_grid': score(nominal, 0.0)}
    win = max(cands, key=lambda k: (round(cands[k]['score'], 3), k == 'fit_1x', -(cands[k]['mean_abs_ms'] or 99)))
    G = cands[win]
    beats_s = np.arange(G['t0'], film - 1e-6, G['T'])
    json.dump({'beat_track_tempo': float(np.atleast_1d(tempo)[0]), 'beat_track_n': int(len(bt)), 'fit': {'T': T, 'bpm': 60 / T, 't0': t0},
               'candidates': cands, 'winner': win,
               'why': 'highest mean of match (grid beats within 35 ms of a transient) and coverage (strong transients within 35 ms of a grid beat); ties go to the 1x fit, then lowest mean error'}, open(os.path.join(HERE, 'grid_drift.json'), 'w'), indent=1)

    onsets = librosa.onset.onset_detect(y=m, sr=SR, hop_length=HOP, backtrack=True, units='frames')
    mrms = librosa.feature.rms(y=m, frame_length=2 * HOP, hop_length=HOP, center=True)[0][:N + 1]
    vrms = librosa.feature.rms(y=yv, frame_length=2 * HOP, hop_length=HOP, center=True)[0][:N + 1]
    vnorm = vrms / max(1e-9, np.percentile(vrms[vrms > 1e-4], 95) if (vrms > 1e-4).any() else 1)

    # kick onsets (40-160 Hz) for the heartbeat
    # kicks: on the drum stems when the score was rendered with them (shotcraft: detect drums on a drum stem), else the 40-160 Hz band
    stem_dir = os.path.join(ROOT, 'music', 'stems'); kick_src = band(m, 40, 160)
    if all(os.path.exists(os.path.join(stem_dir, f + '.wav')) for f in ('heart', 'drums')):
        ks = sum(load(os.path.join(stem_dir, f + '.wav')) for f in ('heart', 'drums'))
        kick_src = band(np.pad(ks, (0, max(0, len(m) - len(ks))))[:len(m)], 30, 160)
    env_k = librosa.onset.onset_strength(y=kick_src, sr=SR, hop_length=240)
    kick = librosa.onset.onset_detect(onset_envelope=env_k, sr=SR, hop_length=240, backtrack=False, units='time',
                                      wait=60, delta=0.25 * float(env_k.max()), pre_max=12, post_max=12)   # >= 0.3 s apart: the lub, not the dub
    # tick/hat transients (6-14 kHz) and mids for the hit list
    hat = librosa.onset.onset_detect(y=band(m, 6000, 14000), sr=SR, hop_length=240, units='time')

    # scene cuts: snap to the nearest beat within 80 ms of the planned boundary
    scenes = []
    for s in plan['scenes']:
        b = s['cut_plan']
        if s['id'] in ('S01',): cut, how = 0.0, 'film start'
        elif s['id'] == 'S10': cut, how = plan['silence'][0], 'designed silence start'
        else:
            nb = beats_s[np.argmin(np.abs(beats_s - b))]
            cut, how = (nb, 'beat') if abs(nb - b) <= SNAP_S else (b, 'phrase boundary')
        scenes.append({'id': s['id'], 'start': fr(cut), 'snap': how, 'planned_s': b})
    for k, s in enumerate(scenes): s['end'] = scenes[k + 1]['start'] if k + 1 < len(scenes) else N
    S = {s['id']: s for s in scenes}
    lub = []                                  # a heartbeat is lub-dub: drop any kick within 0.42 s after the last kept one
    for t in sorted(kick):
        if not lub or t - lub[-1] > 0.42: lub.append(t)
    beat_fr = np.array([fr(t) for t in beats_s])
    def snapb(f_, tol=4):
        j = int(np.argmin(np.abs(beat_fr - f_))); return int(beat_fr[j]) if abs(beat_fr[j] - f_) <= tol else int(f_)
    hb = [snapb(fr(t)) for t in lub if S['S08']['start'] <= fr(t) < S['S08']['end']]
    hb_all = [fr(t) for t in kick]
    # silence: frames inside the planned window where both music and voice are quiet
    sil0, sil1 = fr(plan['silence'][0]), fr(plan['silence'][1])
    quiet = [f for f in range(sil0, sil1) if f < len(mrms) and mrms[f] < 0.004 and vrms[f] < 0.004]
    silence = {'start': sil0, 'end': sil1, 'measured_quiet_frames': len(quiet), 'match_cut': sil1}

    # S03 blips: the music's onsets between "1955" and "1963", at a finer hop (5 ms) so close clicks stay separate
    a_, b_ = vo['marks']['S03_1955']['t0'] - .06, vo['marks']['S03_1963']['t1'] + .06
    on_b = librosa.onset.onset_detect(y=band(m, 1500, 8000), sr=SR, hop_length=240, backtrack=True, units='time')
    blips = []
    for t in on_b:
        if a_ <= t <= b_ and (not blips or fr(t) - blips[-1] >= 3): blips.append(fr(t))
    words = [{'w': w['w'], 'line': w['line'], 'start': fr(w['t0']), 'end': fr(w['t1'])} for w in vo['words']]
    phrases = [{'id': L['id'], 'scene': L['scene'], 'text': L['text'], 'start': fr(L['t0']), 'end': fr(L['t1'])} for L in vo['lines']]
    captions = [{'text': c['text'], 'key': c['key'], 'start': fr(c['t0']), 'end': fr(c['t1']) + 2} for c in vo['captions']]
    marks = {k: {'start': fr(v['t0']), 'end': fr(v['t1'])} for k, v in vo['marks'].items()}
    cues = {'fps': FPS, 'frames': N, 'duration_s': film, 'tempo': round(G['bpm'], 3), 'beat_frames_exact': G['T'] * FPS,
            'beats': [fr(t) for t in beats_s], 'onsets': [int(x) for x in onsets],
            'vo_rms': [round(float(v), 4) for v in np.clip(vnorm, 0, 1.5)], 'music_rms': [round(float(v), 4) for v in mrms],
            'words': words, 'phrases': phrases, 'captions': captions, 'marks': marks, 'scenes': scenes,
            'heartbeat': hb, 'kicks': hb_all, 'silence': silence, 'blips': blips,
            'source': {'vo': vo['source'], 'music': 'audio/music.wav', 'grid': win}}
    json.dump(cues, open(os.path.join(HERE, 'cues.json'), 'w'))
    hits = [{'t': round(float(t), 4), 'k': 'kick'} for t in kick] + [{'t': round(float(t), 4), 'k': 'hihat'} for t in hat]
    json.dump({'bpm': G['bpm'], 't0': G['t0'], 'T': G['T'], 'beats': [round(float(t), 4) for t in beats_s], 'hits': sorted(hits, key=lambda h: h['t']),
               'rms': [round(float(v), 4) for v in mrms], 'sections': [{'id': s['id'], 't': s['start'] / FPS} for s in scenes]},
              open(os.path.join(HERE, 'beat_data.json'), 'w'))
    print(f"grid {win}: {G['bpm']:.3f} BPM, match {G['match']:.3f}, mean {G['mean_abs_ms']:.1f} ms; onsets {len(onsets)}; heartbeat {len(hb)} in S08")
    for s in scenes: print(f"  {s['id']} {s['start']:5d}  ({s['start']/FPS:6.2f} s, {s['snap']})")
    plot(m, yv, cues, film)

def plot(m, yv, cues, film):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, 1, figsize=(30, 7), sharex=True, gridspec_kw={'height_ratios': [1, 1]})
    t = np.arange(len(m)) / SR; step = 200
    ax[0].plot(t[::step], m[::step], color='#2F5DA8', lw=.4); ax[0].set_ylabel('music')
    ax[1].plot(t[::step], yv[::step], color='#16130F', lw=.4); ax[1].set_ylabel('voice')
    for a in ax:
        for b in cues['beats']: a.axvline(b / FPS, color='#999', lw=.4, alpha=.6)
        for s in cues['scenes']:
            a.axvline(s['start'] / FPS, color='#FF5A1F', lw=1.6)
        a.axvspan(cues['silence']['start'] / FPS, cues['silence']['end'] / FPS, color='#FF5A1F', alpha=.12)
        a.set_xlim(0, film)
    for s in cues['scenes']: ax[0].text(s['start'] / FPS + .05, ax[0].get_ylim()[1] * .8, s['id'], color='#FF5A1F', fontsize=9, weight='bold')
    for h in cues['heartbeat']: ax[0].axvline(h / FPS, color='#5B2D2A', lw=1, ls=':')
    lo = ax[1].get_ylim()[0]
    for k, w in enumerate(cues['words']):
        ax[1].plot([w['start'] / FPS] * 2, [lo, lo * .6], color='#FF5A1F', lw=.6)
        ax[1].text(w['start'] / FPS, lo * (.55 if k % 2 else .35), w['w'], fontsize=5.5, rotation=90, va='bottom')
    ax[1].set_xlabel('seconds  (grey: beats, orange: scene cuts, band: designed silence, dotted: S08 heartbeat kicks, ticks: word starts)')
    plt.tight_layout(); plt.savefig(os.path.join(HERE, 'plot_cues.png'), dpi=110); plt.close()

if __name__ == '__main__':
    {'vo': stage_vo, 'cues': stage_cues}[sys.argv[1] if len(sys.argv) > 1 else 'vo']()
