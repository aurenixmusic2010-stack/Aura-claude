#!/usr/bin/env python3
"""Render plan.json into PLAN.md (readable on GitHub) and plan.js (lets index.html open straight from disk).

Usage (from the ml-research-study-plan folder):
    python3 tools/build_plan.py tools/data plan.json   # rebuild plan.json from the verified video lists
    python3 tools/render.py                             # write PLAN.md and plan.js
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
plan = json.loads((ROOT / 'plan.json').read_text(encoding='utf-8'))


def hms(s):
    h, m, x = s // 3600, s % 3600 // 60, s % 60
    return f'{h}:{m:02d}:{x:02d}' if h else f'{m}:{x:02d}'


def mins(s):
    m = max(1, round(s / 60))
    if m < 60:
        return f'{m} min'
    return f'{m // 60} h {m % 60} min' if m % 60 else f'{m // 60} h'


def md(text):
    return text.replace('|', '\\|').replace('[', '\\[').replace(']', '\\]')


weeks, phases = plan['weeks'], plan['phases']
st = plan['stats']
out = []
w = out.append

w('# AI & ML research study plan\n')
w(f"From algebra to training, aligning and serving your own LLM and shipping five agent systems, **30 minutes a day**. "
  f"**{st['weeks']} weeks** (about 3 years 9 months; about 1 year 10 months at 1 hour a day), "
  f"**{st['videos']} free videos** (about {st['video_hours']} hours), each checked for its real title and length.\n")
w('**How each week works:** on weekdays watch about 25 minutes of the week’s videos at 1.25× speed; '
  'at the weekend do the “Do” task. Long lectures are split across weeks, and each part link starts at the right minute. '
  f"{st['project_weeks']} weeks are project weeks with no videos.\n")
w('**Order:** the curriculum’s 31 sections are taught in prerequisite order. Linux, Bash and Git (§29) come with Python; '
  'reinforcement learning (§13) comes after deep learning; infrastructure (§29–§31) comes before agents (§26–§28), '
  'so the agent projects can run on models you serve yourself.\n')
w('For the interactive version with checkboxes, a timeline and dates from your start date, open `index.html` in a browser.\n')

w('## Overview\n')
w('| Weeks | Phase | Deliverable |')
w('|---|---|---|')
for i, ph in enumerate(phases):
    ws = [x for x in weeks if x['p'] == i]
    anchor = f"phase-{ph['key']}"
    w(f"| {ws[0]['w']}–{ws[-1]['w']} | [{md(ph['short'])}](#{anchor}) | {md(ph['deliverable'])} |")
w('')

w('## Topic coverage (§1–§31)\n')
w('| Topic | Covers | Weeks |')
w('|---|---|---|')
for c in plan['checklist']:
    w(f"| {md(c['t'])} | {md(c['s'])} | {', '.join(f'[{n}](#week-{n})' for n in c['w'])} |")
w('')

for i, ph in enumerate(phases):
    ws = [x for x in weeks if x['p'] == i]
    w(f'<a id="phase-{ph["key"]}"></a>\n')
    w(f"## {ph['title']}\n")
    w(f"*{ph['course']} · weeks {ws[0]['w']}–{ws[-1]['w']} ({len(ws)} weeks)*\n")
    w(f"**Deliverable:** {ph['deliverable']}\n")
    w(f"{ph['intro']}\n")
    for b in ph['blocks']:
        w(f"### {b['title']} — weeks {b['start']}–{b['end']}" + (f" ({b['sec']})" if b.get('sec') else '') + "\n")
        if b.get('note'):
            w(f"_{b['note']}_\n")
        for l in b['links']:
            w(f"- [{md(l['t'])}]({l['u']})")
        if b['links']:
            w('')
        for wk in (x for x in weeks if b['start'] <= x['w'] <= b['end']):
            w(f'<a id="week-{wk["w"]}"></a>\n')
            tag = ' · project week' if wk.get('proj') else ''
            sec = f" · {wk['sec']}" if wk.get('sec') else ''
            w(f"#### Week {wk['w']} · part {wk['k']} of {wk['n']}{sec}{tag}\n")
            if wk['v']:
                tot = sum(v['e'] - v['s'] for v in wk['v'])
                for v in wk['v']:
                    url = f"https://www.youtube.com/watch?v={v['id']}" + (f"&t={v['s']}s" if v['s'] else '')
                    part = not (v['s'] == 0 and v['e'] == v['d'])
                    seg = f" · watch {hms(v['s'])} → {hms(v['e'])}" if part else ''
                    w(f"- [{md(v['t'])}]({url}) — {md(v['c'])} · {mins(v['e'] - v['s'])}{seg}")
                w(f"\n*{mins(tot)} of video this week (≈ {mins(tot / 1.25)} at 1.25×)*\n")
            else:
                w('No new videos: the whole week goes to the project.\n')
            for t in (t for t in wk['tasks'] if t):
                w(f"- **Do:** {t}")
            w('')

w('## Reference resources\n')
for r in plan['resources']:
    w(f"### {r['t']}\n")
    for l in r['items']:
        w(f"- [{md(l['t'])}]({l['u']})")
    w('')
w('---\n')
w('Every video and book here is free. Alex Aiken’s compiler lectures and one Andrew Ng lecture are re-uploads by others; '
  'Andrew Ng’s Machine Learning Specialization videos carry generic titles on YouTube, so the plan names each lesson. '
  'Free Colab and Kaggle GPUs cover almost every exercise; a multi-node training run is easier with a few dollars of cloud credit.\n')

(ROOT / 'PLAN.md').write_text('\n'.join(out), encoding='utf-8')
(ROOT / 'plan.js').write_text('window.PLAN=' + json.dumps(plan, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
print('wrote PLAN.md and plan.js')
