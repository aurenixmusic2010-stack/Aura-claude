#!/usr/bin/env python3
"""Build the week-by-week AI & ML research study plan (plan.json) from the verified YouTube lists in tools/data.

Usage (from the ml-research-study-plan folder):
    python3 tools/build_plan.py tools/data plan.json
    python3 tools/render.py

tools/data/pl holds playlist exports, one video per line: "index | id | title | duration | channel".
tools/data/pl/*.titles maps id -> full title for playlists whose flat export only gives generic titles.
tools/data/sv holds search results, one video per line: "id | title | duration | channel".
Set DRY=1 to print each block's minutes and suggested week count without checking task counts.
"""
import json, re, sys, glob, os

BASE = sys.argv[1]
OUT = sys.argv[2]
DRY = os.environ.get('DRY') == '1'
TARGET = 150 * 60
PEN = (20 * 60) ** 2      # cost of a week boundary falling inside a video (TARGET: raw video seconds per lecture week)


# ---------- load every verified video (id -> title, seconds, channel) ----------
def secs(d):
    try:
        s = 0
        for x in d.split(':'):
            s = s * 60 + int(x)
        return s
    except Exception:
        return 0


def durpos(p, lo):
    """Index of the duration field: the last field that looks like h:mm:ss, m:ss or NA (channel names may contain ' | ')."""
    for j in range(len(p) - 2, lo - 1, -1):
        if re.fullmatch(r'\d+(:\d\d)*|NA', p[j]):
            return j
    return len(p) - 2


V, PL, FULL = {}, {}, {}
for f in glob.glob(f'{BASE}/pl/*.titles'):
    for line in open(f, encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        if len(p) == 2:
            FULL[p[0]] = p[1]
for f in sorted(glob.glob(f'{BASE}/pl/*.txt')):
    name = os.path.basename(f)[:-4]
    PL[name] = {}
    for line in open(f, encoding='utf-8'):
        p = line.rstrip('\n').split(' | ')
        if len(p) < 5:
            continue
        j = durpos(p, 3)
        idx, vid, dur, ch = p[0], p[1], p[j], ' | '.join(p[j + 1:])
        title = FULL.get(vid) or ' | '.join(p[2:j])
        PL[name][int(idx)] = vid
        V.setdefault(vid, dict(id=vid, t=title, d=secs(dur), ch=ch, src=name))
for f in sorted(glob.glob(f'{BASE}/sv/*.txt')):
    for line in open(f, encoding='utf-8'):
        p = line.rstrip('\n').split(' | ')
        if len(p) < 4 or len(p[0]) != 11:
            continue
        j = durpos(p, 2)
        vid, dur, ch = p[0], p[j], ' | '.join(p[j + 1:])
        title = ' | '.join(p[1:j])
        if secs(dur) == 0:
            continue
        V.setdefault(vid, dict(id=vid, t=title, d=secs(dur), ch=ch, src=None))

SRC = {
    'bazett': 'Dr. Trefor Bazett', 'welch_pl': 'Welch Labs', 'ess_la': '3Blue1Brown', 'ess_calc': '3Blue1Brown',
    'nn3b1b': '3Blue1Brown', 'strang': 'MIT 18.06 · Gilbert Strang', 'brunton_svd': 'Steve Brunton',
    'ka_multivar': 'Khan Academy', 'stat110': 'Harvard Stat 110 · Joe Blitzstein', 'sq_stats': 'StatQuest',
    'sq_ml': 'StatQuest', 'sq_nn': 'StatQuest', 'boyd': 'Stanford EE364A · Stephen Boyd',
    'cs50p': 'Harvard CS50P', 'cs50x': 'Harvard CS50x', 'corey_pandas': 'Corey Schafer', 'corey_mpl': 'Corey Schafer',
    'missing20': 'MIT Missing Semester', 'missing26': 'MIT Missing Semester',
    'cherno': 'The Cherno', 'mit6172': 'MIT 6.172 Performance Engineering', 'mit6006': 'MIT 6.006 Algorithms',
    'cmu15445': 'CMU 15-445 Databases', 'kleppmann': 'Martin Kleppmann · Cambridge', 'kurose': 'Jim Kurose',
    'cs162': 'UC Berkeley CS162 · John Kubiatowicz', 'cs3110': 'Cornell CS 3110 · Michael Clarkson',
    'aiken': 'Stanford Compilers · Alex Aiken (mirror)',
    'mlspec': 'DeepLearning.AI · Andrew Ng', 'dlai_c1': 'DeepLearning.AI · Andrew Ng', 'dlai_c2': 'DeepLearning.AI · Andrew Ng',
    'dlai_c4': 'DeepLearning.AI · Andrew Ng', 'dlai_c5': 'DeepLearning.AI · Andrew Ng',
    'cs229': 'Stanford CS229', 'caltech': 'Caltech · Yaser Abu-Mostafa', 'datasch': 'Data School',
    'mlopszoom': 'DataTalksClub MLOps Zoomcamp', 'silver': 'DeepMind · David Silver', 'abbeel': 'Pieter Abbeel',
    'cs224r': 'Stanford CS224R', 'mit6s191': 'MIT 6.S191', 'z2h': 'Andrej Karpathy', 'pt_beg': 'PyTorch',
    'cs231n25': 'Stanford CS231N', 'cs224w': 'Stanford CS224W', 'cs224n': 'Stanford CS224N', 'cs336_25': 'Stanford CS336',
    'cme295': 'Stanford CME295', 'cs25': 'Stanford CS25', 'anlp24': 'CMU Advanced NLP · Graham Neubig',
    'cb_nlp': 'codebasics', 'cs236': 'Stanford CS236', 'mit6s184_26': 'MIT 6.S184', 'effml26': 'MIT 6.5940 EfficientML',
    'audio_ml': 'Valerio Velardo · The Sound of AI', 'ddp': 'PyTorch', 'fsdp': 'PyTorch', 'fsdl': 'Full Stack Deep Learning',
    'llmagents': 'UC Berkeley LLM Agents MOOC', 'advagents': 'UC Berkeley Advanced LLM Agents MOOC',
    'agentic25': 'UC Berkeley Agentic AI MOOC', 'ragscratch': 'LangChain',
}

OVR = {
    'LwCRRUa8yTU': 'College Algebra — full course (Dr. Linda Green)',
    'QUGmwPwtbpg': 'Types of numbers: natural, integer, rational, irrational, real',
    'jADIVqTut5E': 'Exploring the creative potential of deep learning through music — Adam Roberts (Google Magenta)',
    'UqqPm-Q4aMo': 'Anomaly detection — Andrew Ng, Stanford ML lecture 15',
    'q67z7PTGRi8': 'Automatic speech recognition: an overview (Microsoft Research)',
    'hc0u4avAkuM': 'Ultimate guide to scaling ML models: Megatron-LM, ZeRO, DeepSpeed',
    'gMOAud7hZg4': 'FlashAttention — Tri Dao',
    '5ZlavKF_98U': 'vLLM and PagedAttention — fast LLM serving',
    'E0k9Ppq6yXY': 'Stateful agents and long-term memory — Charles Packer (Letta / MemGPT)',
    'mR-WAvEPRwE': 'Anthropic workshop: build agents that run for hours',
    'hUCn9ZnXujQ': 'Build a coding-agent harness from an empty loop — Tejas Kumar',
    'kQmXtrmQ5Zg': 'Model Context Protocol (MCP) workshop',
    '7xTGNNLPyMI': 'Deep dive into LLMs like ChatGPT',
    'vStJoetOxJg': 'Andrew Ng ML Specialization · Course 1 W1 · Welcome',
    'wiNXzydta4c': 'Andrew Ng ML Specialization · Course 1 W1 · Applications of machine learning',
    'XtlwSmJfUs4': 'Andrew Ng ML Specialization · Course 1 W1 · What is machine learning?',
    'sca5rQ9x1cA': 'Andrew Ng ML Specialization · Course 1 W1 · Supervised learning, part 1',
    'hh6gE0LxfO8': 'Andrew Ng ML Specialization · Course 1 W1 · Supervised learning, part 2',
    'gG_wI_uGfIE': 'Andrew Ng ML Specialization · Course 1 W1 · Unsupervised learning, part 1',
    '_0bhZBqtCCs': 'Andrew Ng ML Specialization · Course 1 W1 · Unsupervised learning, part 2',
    '6dTL76DWYQU': 'Andrew Ng ML Specialization · Course 1 W1 · Jupyter notebooks',
    'dLc-lfEEYss': 'Andrew Ng ML Specialization · Course 1 W1 · Linear regression model, part 1',
    'KWULpBYzIYk': 'Andrew Ng ML Specialization · Course 1 W1 · Linear regression model, part 2',
    'CFN5zHzEuGY': 'Andrew Ng ML Specialization · Course 1 W1 · Cost function formula',
    'peNRqkfukYY': 'Andrew Ng ML Specialization · Course 1 W1 · Cost function intuition',
    'bFNz2u0hl9E': 'Andrew Ng ML Specialization · Course 1 W1 · Visualizing the cost function',
    'L5INhX5cbWU': 'Andrew Ng ML Specialization · Course 1 W1 · Visualization examples',
    'WtlvKq_zxPI': 'Andrew Ng ML Specialization · Course 1 W1 · Gradient descent',
    'w_2vCijLiiM': 'Andrew Ng ML Specialization · Course 1 W1 · Implementing gradient descent',
    'PKm61nrqpCA': 'Andrew Ng ML Specialization · Course 1 W1 · Gradient descent intuition',
    'k0h8emRAAHE': 'Andrew Ng ML Specialization · Course 1 W1 · Learning rate',
    'RGL_XUjPkGo': 'Andrew Ng ML Specialization · Course 1 W1 · Gradient descent for linear regression',
    'tHDDbqYfflM': 'Andrew Ng ML Specialization · Course 1 W1 · Running gradient descent',
    'jXg0vU0y1ak': 'Andrew Ng ML Specialization · Course 1 W2 · Multiple features',
    'U6zuBcmLxSg': 'Andrew Ng ML Specialization · Course 1 W2 · Vectorization, part 1',
    'uvTL1N02f04': 'Andrew Ng ML Specialization · Course 1 W2 · Vectorization, part 2',
    'YjpCQof9tI8': 'Andrew Ng ML Specialization · Course 1 W2 · Gradient descent for multiple linear regression',
    'YVtP5UGdgXg': 'Andrew Ng ML Specialization · Course 1 W2 · Feature scaling, part 1',
    'gmJqLGrUscg': 'Andrew Ng ML Specialization · Course 1 W2 · Feature scaling, part 2',
    '5g4H5_gsTpU': 'Andrew Ng ML Specialization · Course 1 W2 · Checking gradient descent for convergence',
    'P_9hNBVRldM': 'Andrew Ng ML Specialization · Course 1 W2 · Choosing the learning rate',
    'ecOdZlY9jsQ': 'Andrew Ng ML Specialization · Course 1 W2 · Feature engineering',
    'IFkRKJ5iBDE': 'Andrew Ng ML Specialization · Course 1 W2 · Polynomial regression',
    'p-ltr1C7u2o': 'Andrew Ng ML Specialization · Course 1 W3 · Motivations (classification)',
    'xuTiAW0OR40': 'Andrew Ng ML Specialization · Course 1 W3 · Logistic regression',
    '0az8RjxLLPQ': 'Andrew Ng ML Specialization · Course 1 W3 · Decision boundary',
    'vq4Ie5xWhww': 'Andrew Ng ML Specialization · Course 1 W3 · Cost function for logistic regression',
    'YkTcK_LXAxw': 'Andrew Ng ML Specialization · Course 1 W3 · Simplified cost function for logistic regression',
    '6SZUnXEHCns': 'Andrew Ng ML Specialization · Course 1 W3 · Gradient descent implementation',
    '8upNQi-40Q8': 'Andrew Ng ML Specialization · Course 1 W3 · The problem of overfitting',
    '1kgcON0Eauc': 'Andrew Ng ML Specialization · Course 1 W3 · Addressing overfitting',
    'NIiZZY7nlfU': 'Andrew Ng ML Specialization · Course 1 W3 · Cost function with regularization',
    'jhrrw8Iuus0': 'Andrew Ng ML Specialization · Course 1 W3 · Regularized linear regression',
    'NhZXRzH2y-E': 'Andrew Ng ML Specialization · Course 1 W3 · Regularized logistic regression',
    'kV1ru-Inzl4': 'Convex Optimization, lecture 1 — Stephen Boyd (Stanford EE364A)',
    '0YRg9DVl0AI': 'Advanced boosting: XGBoost, CatBoost, LightGBM — Pedram Jahangiry',
}

STRIP = [r'\s*\|\s*Khan Academy\s*$', r'\s*\|\s*(Multivariable calculus|Multivariable Calculus|Sequences, series and induction|Precalculus|Trigonometry|Unit circle definition of trig functions|AP Calculus AB|Derivative rules|Limits and continuity)\b.*$',
         r'\s*\((C\dW\dL\d+)\)\s*$', r'^C\dW\dL\d+\s+', r'\s*\|\s*Chapter \d+,?\s*Essence of (linear algebra|calculus)\s*$',
         r',?\s*Clearly Explained!*', r'!!!+', r'\s*\|\s*Deep Learning Chapter \d+\s*$', r'\s*\|\s*Statistics 110\s*$',
         r'\s*\|\s*OCaml Programming.*$', r'\s*\|\s*Based on The Dragon Book.*$', r'^RL Course by David Silver - ',
         r'\s*\(Foundations of Deep RL Series\)\s*$', r'\s*\(FSDL 2022\)\s*$', r'\s*\(MIT 6\.5940 Fall 2026\)\s*$',
         r'\s*\(CMU Intro to Database Systems\)\s*$', r'\s*\(CMU Intro to.*$', r'\s*[✸].*$', r'\s*-?\s*Python Deep Learning.*$']


def clean(v):
    if v['id'] in OVR:
        return OVR[v['id']]
    t, s = v['t'], v['src']
    t = t.replace('&amp;', '&')
    for pat in STRIP:
        t = re.sub(pat, '', t)
    t = re.sub(r'^Stanford (CS\d+\w?|CME295)[^|]*\|\s*(Spring|Autumn|Winter|Fall) \d{4}\s*\|\s*', '', t)
    t = re.sub(r'^Stanford CS\d+\w?:?[^|]*\|\s*\d{4}\s*\|\s*', '', t)
    t = re.sub(r'^Stanford CS\d+\w?:?[^|]*\|\s*', '', t)
    t = re.sub(r'^Stanford CS236: Deep Generative Models I 2023 I ', '', t)
    t = re.sub(r'^Stanford CS25: (V\d|Transformers United V\d) I ', '', t)
    t = re.sub(r'^Stanford CS224N:? NLP w(ith|/) (Deep Learning|DL) ?\|? ?(Spring )?\d{4} \| ', '', t)
    t = re.sub(r'^(LLM Agents MOOC|Adv\. LLM Agents MOOC|Agentic AI MOOC) \| UC Berkeley[^|]*\| ', '', t)
    t = re.sub(r'^MIT 6\.S184: Flow Matching and Diffusion Models - ', '', t)
    t = re.sub(r'^MIT 6\.S191:? ?', 'MIT 6.S191: ' if s == 'mit6s191' else '', t)
    t = re.sub(r'^CMU Advanced NLP Fall 2024 \((\d+)\): ', r'Lecture \1: ', t)
    t = re.sub(r'^EfficientML\.ai ', '', t)
    t = re.sub(r'^CS50P - ', '', t)
    t = re.sub(r'^CS50x 2024 - ', '', t)
    t = re.sub(r'^#(\d+) - ', r'Lecture \1: ', t) if s == 'cmu15445' else t
    t = re.sub(r'^Distributed Systems ', '', t)
    t = re.sub(r'^MLOps Zoomcamp\s+', '', t)
    t = re.sub(r'^CS162:? Lecture', 'Lecture', t)
    t = re.sub(r'\s*\|\s*NLP Tutorial.*$', '', t)
    t = re.sub(r':\s*NLP Tutorial.*$', '', t)
    t = re.sub(r'\s*\|\s*Statistics 110\s*$', '', t)
    t = re.sub(r'\s+', ' ', t).strip(' -|')
    return t


def item(vid, title=None, src=None, task=None, s0=0):
    if vid not in V:
        raise KeyError('unknown video ' + vid)
    v = V[vid]
    assert v['d'] > 0, vid
    return dict(id=vid, t=title or clean(v), c=src or SRC.get(v['src']) or v['ch'], d=v['d'], s0=s0, task=task)


S = item


def P(name, spec, tasks=None):
    """Pick videos from a playlist by index list, e.g. '1-5,7'."""
    out = []
    for part in spec.split(','):
        if '-' in part:
            a, b = map(int, part.split('-'))
            rng = range(a, b + 1)
        else:
            rng = [int(part)]
        for i in rng:
            out.append(item(PL[name][i], task=(tasks or {}).get(i)))
    return out


def after(items, key, extra):
    for i, it in enumerate(items):
        if it['id'] == key or it['t'].startswith(key):
            return items[:i + 1] + extra + items[i + 1:]
    raise KeyError(key)


# ---------- pack a block's videos evenly into n weeks ----------
def pack(items, n):
    """Split videos into n weeks of near-equal minutes, keeping videos whole where possible.
    A week boundary inside a video costs PEN, so lectures are split only when that clearly evens the weeks.
    Videos longer than 0.28 of a week are cut into chunks at minute marks, so long lectures can span two weeks.
    The grouping is the contiguous partition that minimises the squared deviation from the average week."""
    total = sum(i['d'] - i['s0'] for i in items)
    avg = total / n
    pieces = []
    for it in items:
        s, d = it['s0'], it['d']
        if d - s > 0.28 * avg:
            k = max(2, round((d - s) / max(15 * 60, avg / 4)))
            step = (d - s) / k
            cuts = [s] + [s + int(round(step * j / 60.0)) * 60 for j in range(1, k)] + [d]
            for a, b in zip(cuts, cuts[1:]):
                pieces.append(dict(it, s=a, e=b))
        else:
            pieces.append(dict(it, s=s, e=d))
    m = len(pieces)
    assert m >= n, ('too few pieces', m, n)
    pre = [0]
    for pc in pieces:
        pre.append(pre[-1] + pc['e'] - pc['s'])
    INF = float('inf')
    best = [[INF] * (m + 1) for _ in range(n + 1)]
    arg = [[0] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0
    for k in range(1, n + 1):
        for j in range(k, m - (n - k) + 1):
            for i in range(k - 1, j):
                if best[k - 1][i] == INF:
                    continue
                c = best[k - 1][i] + (pre[j] - pre[i] - avg) ** 2
                if i > 0 and pieces[i - 1]['id'] == pieces[i]['id']:
                    c += PEN
                if c < best[k][j]:
                    best[k][j] = c
                    arg[k][j] = i
    bounds, j = [], m
    for k in range(n, 0, -1):
        i = arg[k][j]
        bounds.append((i, j))
        j = i
    weeks = []
    for i, j in reversed(bounds):
        wk = []
        for pc in pieces[i:j]:
            if wk and wk[-1]['id'] == pc['id'] and wk[-1]['e'] == pc['s']:
                wk[-1]['e'] = pc['e']
            else:
                wk.append(dict(pc))
        weeks.append(wk)
    return weeks


PHASES, WEEKS, DRYREP = [], [], []


def phase(key, title, part, level, deliverable, intro, short):
    PHASES.append(dict(key=key, title=title, course=part, level=level, deliverable=deliverable,
                       intro=intro, short=short, blocks=[]))


def block(title, items, tasks, extra=0, links=None, note=None, sec=''):
    """tasks: one entry per lecture week (str or list of str). extra: project weeks with no videos."""
    ph = PHASES[-1]
    total = sum(i['d'] - i['s0'] for i in items)
    if DRY:
        DRYREP.append((ph['short'], title, round(total / 60), round(total / TARGET, 1), len(tasks) if isinstance(tasks, list) else tasks))
        if not isinstance(tasks, list):
            tasks = ['…'] * tasks
    vweeks = len(tasks)
    n = vweeks + extra
    packed = pack(items, vweeks) if items else [[] for _ in range(vweeks)]
    packed += [[] for _ in range(extra)]
    tasks = list(tasks) + [''] * extra
    start = len(WEEKS) + 1
    for k in range(n):
        segs = packed[k]
        t = [tasks[k]] if isinstance(tasks[k], str) else list(tasks[k])
        for sgm in segs:
            if sgm.get('task') and sgm['e'] == sgm['d']:
                t.append(sgm['task'])
        WEEKS.append(dict(w=len(WEEKS) + 1, p=len(PHASES) - 1, b=title, k=k + 1, n=n, sec=sec,
                          v=[dict(id=x['id'], t=x['t'], c=x['c'], d=x['d'], s=x['s'], e=x['e']) for x in segs],
                          tasks=[x for x in t if x]))
    ph['blocks'].append(dict(title=title, start=start, end=len(WEEKS), links=links or [], note=note, sec=sec))


def proj(*tasks):
    """Fill the last len(tasks) weeks (project weeks) with their tasks."""
    for i, t in enumerate(tasks):
        WEEKS[len(WEEKS) - len(tasks) + i]['tasks'] = [t] if isinstance(t, str) else list(t)
        WEEKS[len(WEEKS) - len(tasks) + i]['proj'] = True


L = lambda t, u: dict(t=t, u=u)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plan_content.py'), encoding='utf-8').read())

if DRY:
    for wk in WEEKS:
        mins = round(sum(x['e'] - x['s'] for x in wk['v']) / 60)
        print(f"W{wk['w']:3d} {PHASES[wk['p']]['short'][:8]:8s} {wk['b'][:30]:30s} {wk['k']}/{wk['n']} {mins:4d}m :: " +
              ' ; '.join(x['t'][:38] + (f" [{x['s']//60}-{x['e']//60}]" if x['s'] or x['e'] != x['d'] else '') for x in wk['v']))
    for r in DRYREP:
        print(f'{r[0][:14]:14s} {r[1][:58]:58s} {r[2]:5d} min  ~{r[3]:4.1f} wk  (tasks {r[4]})')
    print('total min', sum(r[2] for r in DRYREP), 'weeks ~', round(sum(r[2] for r in DRYREP) / 150))
    sys.exit()

# ---------- coverage map ----------
for c in CHECK:
    assert c['w'], c['t']
total_v = sum(x['e'] - x['s'] for w in WEEKS for x in w['v'])
plan = dict(phases=PHASES, weeks=WEEKS, checklist=CHECK, resources=RES,
            stats=dict(weeks=len(WEEKS), videos=len({x['id'] for w in WEEKS for x in w['v']}),
                       video_hours=round(total_v / 3600), project_weeks=sum(1 for w in WEEKS if not w['v'])))
json.dump(plan, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

print('weeks', len(WEEKS), 'videos', plan['stats']['videos'], 'video hours', round(total_v / 3600, 1),
      'project weeks', plan['stats']['project_weeks'])
for i, ph in enumerate(PHASES):
    ws = [w for w in WEEKS if w['p'] == i]
    print(f"{ph['title'][:44]:44s} weeks {ws[0]['w']:3d}-{ws[-1]['w']:3d} ({len(ws)})")
    for b in ph['blocks']:
        mins = [round(sum(x['e'] - x['s'] for x in w['v']) / 60) for w in WEEKS[b['start'] - 1:b['end']]]
        print('   ', b['title'][:58].ljust(58), mins)
