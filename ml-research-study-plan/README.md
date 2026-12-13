# AI & ML research study plan

A 194-week self-study plan, at 30 minutes a day, from algebra to training, aligning and serving your own LLM and shipping five agent systems. It covers all eight parts and all 31 sections of the curriculum (mathematics, programming and computer science, classical ML, deep learning, LLMs, generative AI, agents and AI infrastructure) and all ten projects. Every video is free, and each was checked for its real title and length.

At 1 hour a day the same plan takes about 97 weeks (1 year 10 months).

| Weeks | Phase | Sections |
|---|---|---|
| 1–8 | Algebra & mathematical foundations | §1 |
| 9–23 | Python, plus Linux, Bash and Git | §6 (+ §29) |
| 24–32 | Linear algebra | §2 |
| 33–36 | Calculus | §3 |
| 37–44 | Probability, statistics & information theory | §4 |
| 45–47 | Optimisation & numerical mathematics | §5 |
| 48–55 | C & C++ for performance | §7 |
| 56–73 | Computer science fundamentals | §8 |
| 74–93 | Classical machine learning, 4 projects | §10, §11, §12, §14 |
| 94–104 | Deep learning | §15, §16, §17 |
| 105–112 | Reinforcement learning, RL-agent project | §13 |
| 113–118 | Natural language processing | §18 |
| 119–144 | Transformers & large language models | §19–§23 |
| 145–158 | Generative & multimodal AI | §24, §25 |
| 159–172 | AI infrastructure: cloud, distributed training & serving | §29, §30, §31 |
| 173–194 | AI agents, 5 projects | §26, §27, §28 |

The sections are taught in prerequisite order, not in the order they were listed: Linux, Bash and Git come with Python because every project needs them; reinforcement learning comes after deep learning so DQN and PPO make sense; infrastructure comes before agents so the agent projects can run on models you serve yourself.

## Files

- **[PLAN.md](PLAN.md)** is the full plan, week by week: video links, durations and a task for every week, plus a table that maps every topic in §1–§31 to its weeks. It reads directly on GitHub.
- **`index.html`** is the interactive version, with checkboxes, a timeline of all 194 weeks, dates from your start date, and search. Download the folder and open `index.html` in a browser. Progress is saved in that browser only.
- **`plan.json`** holds the plan data; `plan.js` is the same data in a form `index.html` can load when opened from disk.
- **`tools/`** rebuilds everything from the verified video lists in `tools/data`. `plan_content.py` holds the phases, videos, weekly tasks, projects and coverage map:

```sh
python3 tools/build_plan.py tools/data plan.json
python3 tools/render.py
```

## Notes

- Alex Aiken’s compiler lectures and Andrew Ng’s anomaly-detection lecture are re-uploads by others of free Stanford courses.
- Andrew Ng’s Machine Learning Specialization videos carry generic titles on YouTube, so the plan names each lesson.
- Free Google Colab and Kaggle GPUs cover almost every exercise. The multi-node training project is easier with a few dollars of cloud credit.
- If you also follow the chip-design plan, its C, caches, SIMD and discrete-maths weeks overlap with weeks 5–8 and 48–55 here: skim those.
