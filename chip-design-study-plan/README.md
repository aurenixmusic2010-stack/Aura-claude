# Chip design study plan

A 148-week self-study plan, at 30 minutes a day, from NAND gates to a GDSII layout of your own RISC-V processor. It covers all eight courses (Nand2Tetris, ETH Zürich, ChipVerify + HDLBits, RISC-V with Patterson & Hennessy, UC Berkeley CS61C, NVIDIA CUDA, SystemVerilog verification, VLSI with OpenROAD) and every topic on the checklist. Every video is free, and each was checked for its real title and length.

| Weeks | Phase |
|---|---|
| 1–7 | Computer mathematics |
| 8–38 | Nand2Tetris |
| 39–58 | ETH Zürich: digital design & computer architecture |
| 59–72 | Verilog with HDLBits & ChipVerify, then FPGA |
| 73–85 | RISC-V processor design |
| 86–93 | UC Berkeley CS61C |
| 94–110 | Deep dives: memory, multicore, I/O & SoC, reliability, security |
| 111–124 | CUDA & AI hardware |
| 125–135 | SystemVerilog & verification |
| 136–148 | VLSI & OpenROAD |

## Files

- **[PLAN.md](PLAN.md)** is the full plan, week by week: video links, durations and a task for every week. It reads directly on GitHub.
- **`index.html`** is the interactive version, with checkboxes, a timeline of all 148 weeks, dates from your start date, and search. Download the folder and open `index.html` in a browser. Progress is saved in that browser only.
- **`plan.json`** holds the plan data; `plan.js` is the same data in a form `index.html` can load when opened from disk.
- **`tools/`** rebuilds everything from the verified video lists in `tools/data`:

```sh
python3 tools/build_plan.py tools/data plan.json
python3 tools/render.py
```

## Notes

- The Nand2Tetris YouTube links are a fan upload of the official lectures, which are on Coursera.
- The only paid item is the Patterson & Hennessy textbook (try a library). An FPGA board is optional.
- CUDA weeks work without your own NVIDIA GPU: Google Colab provides one free.
- UVM does not run in Icarus Verilog; the verification weeks use EDA Playground (free account).
