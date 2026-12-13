#!/usr/bin/env python3
"""Build the week-by-week chip design study plan (plan.json) from the verified YouTube lists in tools/data.

Usage (from the chip-design-study-plan folder):
    python3 tools/build_plan.py tools/data plan.json
    python3 tools/render.py

tools/data/pl holds playlist exports and tools/data/s holds search results, one video per line:
"index | id | title | duration | channel" (playlists) or "id | title | duration | channel" (searches).
"""
import json, re, sys, glob, os, math

BASE = sys.argv[1]
OUT = sys.argv[2]

# ---------- load every verified video (id -> title, seconds, channel) ----------
def secs(d):
    try:
        s = 0
        for x in d.split(':'):
            s = s * 60 + int(x)
        return s
    except Exception:
        return 0

V = {}          # id -> dict
PL = {}         # playlist file -> {index: id}
for f in glob.glob(f'{BASE}/pl/*.txt'):
    name = os.path.basename(f)[:-4]
    PL[name] = {}
    for line in open(f, encoding='utf-8'):
        p = line.rstrip('\n').split(' | ')
        if len(p) < 5:
            continue
        idx, vid, dur, ch = p[0], p[1], p[-2], p[-1]
        title = ' | '.join(p[2:-2])
        PL[name][int(idx)] = vid
        V.setdefault(vid, dict(id=vid, t=title, d=secs(dur), ch=ch, src=name))
for f in glob.glob(f'{BASE}/s/*.txt'):
    for line in open(f, encoding='utf-8'):
        p = line.rstrip('\n').split(' | ')
        if len(p) < 4 or p[0].startswith('PL') or len(p[0]) != 11:
            continue
        vid, dur, ch = p[0], p[-2], p[-1]
        title = ' | '.join(p[1:-2])
        if secs(dur) == 0:
            continue
        V.setdefault(vid, dict(id=vid, t=title, d=secs(dur), ch=ch, src=None))

SRC = {
    'n2t1': 'Nand2Tetris Part I', 'n2t2': 'Nand2Tetris Part II',
    'ddca25': 'ETH Zürich · Digital Design & Comp. Arch. 2025',
    'ca25': 'ETH Zürich · Computer Architecture 2025',
    'verilog_nptel': 'NPTEL · IIT Kharagpur', 'cs61c_fa20': 'UC Berkeley · CS61C',
    'teman_rtl2gds': 'Adi Teman · Digital VLSI Design', 'teman_soc101': 'Adi Teman · SoC 101',
    'teman_dic': 'Adi Teman · Digital Integrated Circuits', 'digikey_fpga': 'DigiKey · Intro to FPGA',
    'rv_single': 'RISC-V: From Transistors to AI', 'rv_pipe': 'RISC-V: From Transistors to AI',
    'doulos_uvm': 'Doulos', 'cadence_svclass': 'Cadence', 'openlogic_sv': 'Open Logic',
    'cs149': 'Stanford · CS149', 'bazett': 'Dr. Trefor Bazett',
    'neso_numsys': 'Neso Academy', 'neso_bool': 'Neso Academy',
}

OVR = {'7J7X7aZvMXQ': 'How does computer memory work?', '5Mh3o886qpg': 'How do SSDs work? (NAND flash inside)',
       'WbLQqPw_n88': 'Efficient Computing for Deep Learning, Robotics, and AI — Vivienne Sze (MIT)',
       'kH-tx9Q4jhs': 'The Story of RowHammer — Onur Mutlu (UBC talk)',
       'EczW2IWdnOM': 'Tim Ansell — SkyWater PDK: fully open-source manufacturable 130 nm PDK'}
def clean(v):
    if v['id'] in OVR:
        return OVR[v['id']]
    t, s = v['t'], v['src']
    t = re.sub(r'^\[Part [12]\]\s*', '', t)
    t = re.sub(r'^\[CS61C FA20\]\s*', '', t)
    if s == 'ddca25':
        t = re.sub(r'^Digital Design.*?(?=L\d)', '', t)
        t = re.sub(r'\s*\((Spring 2025|S25|Spr 2025)\)\s*$', '', t)
    if s == 'ca25':
        t = re.sub(r'^(Computer Architecture|Comp\. Arch\.) - ', '', t)
        t = re.sub(r'\s*\(Fall 2025\)\s*$', '', t)
    if s == 'verilog_nptel' and t.isupper():
        t = t.title().replace('Fsm', 'FSM').replace('Moddeling', 'Modeling')
    if s and s.startswith('teman'):
        t = re.sub(r'^(DVD|VLSI|SoC 101) - ', '', t)
    if s == 'digikey_fpga':
        t = t.replace(' | Digi-Key Electronics', '')
    if s == 'cs149':
        t = re.sub(r'^.*?(Lecture \d+)', r'\1', t)
    if s == 'openlogic_sv':
        t = re.sub(r'^SystemVerilog Tutorial\s+in 5 Minutes\s*-?\s*', 'SV in 5 min: ', t)
    t = t.replace('&amp;', '&')
    return re.sub(r'\s+', ' ', t).strip()

def item(vid, title=None, src=None, task=None):
    v = V[vid]
    assert v['d'] > 0, vid
    return dict(id=vid, t=title or clean(v), c=src or SRC.get(v['src']) or v['ch'], d=v['d'], task=task)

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

# ---------- pack a block's videos evenly into n weeks (splitting long lectures) ----------
def pack(items, n):
    """Split videos into n weeks of near-equal minutes; long lectures are cut at a minute mark."""
    total = sum(i['d'] for i in items)
    weeks = [[] for _ in range(n)]
    w, acc, done = 0, 0, 0
    target = total / n
    def close():
        nonlocal w, acc, target
        w += 1; acc = 0
        target = (total - done) / max(1, n - w)
    for it in items:
        s, d = 0, it['d']
        while s < d:
            rem = d - s
            room = target - acc
            if w == n - 1 or rem <= room + 0.08 * target:
                weeks[w].append(dict(it, s=s, e=d)); acc += rem; done += rem; s = d
            elif room < 0.25 * target:
                close()
            else:
                cut = s + max(600, int(round(room / 60.0)) * 60)
                if d - cut < 12 * 60:
                    weeks[w].append(dict(it, s=s, e=d)); acc += rem; done += rem; s = d
                else:
                    weeks[w].append(dict(it, s=s, e=cut)); done += cut - s; s = cut; close()
        if acc >= target * 0.97 and w < n - 1:
            close()
    return weeks

def after(items, key, extra):
    """Insert extra videos right after the video whose title starts with key (or whose id is key)."""
    for i, it in enumerate(items):
        if it['id'] == key or it['t'].startswith(key):
            return items[:i + 1] + extra + items[i + 1:]
    raise KeyError(key)

PHASES, WEEKS = [], []

def phase(key, title, course, level, deliverable, intro):
    PHASES.append(dict(key=key, title=title, course=course, level=level,
                       deliverable=deliverable, intro=intro, blocks=[]))

def block(title, items, vweeks, tasks, extra=0, links=None, note=None):
    ph = PHASES[-1]
    n = vweeks + extra
    if len(tasks) == vweeks and extra:
        tasks = list(tasks) + [''] * extra
    assert len(tasks) == n, (title, len(tasks), n)
    packed = pack(items, vweeks) if items else [[] for _ in range(vweeks)]
    packed += [[] for _ in range(extra)]
    start = len(WEEKS) + 1
    for k in range(n):
        segs = packed[k]
        t = [tasks[k]] if isinstance(tasks[k], str) else list(tasks[k])
        for sgm in segs:
            if sgm.get('task') and sgm['e'] == sgm['d']:
                t.append(sgm['task'])
        WEEKS.append(dict(w=len(WEEKS) + 1, p=len(PHASES) - 1, b=title, k=k + 1, n=n,
                          v=[dict(id=x['id'], t=x['t'], c=x['c'], d=x['d'], s=x['s'], e=x['e']) for x in segs],
                          tasks=t))
    ph['blocks'].append(dict(title=title, start=start, end=len(WEEKS), links=links or [], note=note))

L = lambda t, u: dict(t=t, u=u)

# ======================= PHASE 0 · Computer mathematics =======================
phase('math', 'Computer mathematics', 'Checklist: binary arithmetic, Boolean algebra, discrete math',
      'Foundation', 'Fluent binary/hex arithmetic, two’s complement, Boolean algebra and proofs.',
      'Everything after this assumes you can think in bits and write a clean proof. Do this first so Nand2Tetris feels easy.')
block('Number systems, binary arithmetic & Boolean algebra',
      P('neso_numsys', '1-15,22-30') + [item('4qH4unVtJkE')] + P('neso_bool', '1-22'), 3,
      ['By hand: convert 20 numbers between decimal, binary and hex; add and subtract 8-bit numbers in two’s complement and flag overflow. Check yourself with Python’s bin()/hex().',
       'Prove 3 Boolean identities (De Morgan, absorption, consensus) both algebraically and with a truth table. Write 5 functions in SOP and POS form.',
       'Simplify 10 expressions to minimum form. Optional: Neso’s Karnaugh-map chapter for a faster method.'])
block('Discrete mathematics', P('bazett', '1-85'), 4,
      ['Sets, functions and logic: write the truth table and negation of 10 compound statements.',
       'Proofs: write 4 short proofs (direct, contrapositive, contradiction, cases). Learn modular arithmetic: it returns in error-correcting codes and hashing.',
       'Induction and recursion: prove the sum of the first n odd numbers is n²; prove an n-bit ripple adder is correct by induction on n.',
       'Counting, probability and graphs: compute the chance of at least one bit flip in 64 bits when p = 10⁻⁶ per bit. Graphs come back in placement and routing.'],
      links=[L('MIT 6.042J Mathematics for Computer Science (optional, deeper)', 'https://www.youtube.com/playlist?list=PLUl4u3cNGP60UlabZBeeqOuoLuj_KNphQ')])

# ======================= PHASE 1 · Nand2Tetris =======================
phase('n2t', 'Nand2Tetris', 'Course 1 · Beginner', 'Beginner',
      'A complete 16-bit Hack computer built from NAND gates, plus its assembler, VM translator, compiler and OS.',
      'Lectures by Noam Nisan and Shimon Schocken. Watch each unit, then build the matching project in the free Nand2Tetris tools. The project is the real learning: most of each week goes there.')
N2 = [L('Nand2Tetris software & project files', 'https://www.nand2tetris.org/software'),
      L('Official course page (book chapters, projects)', 'https://www.nand2tetris.org/course'),
      L('Part I playlist on YouTube', 'https://www.youtube.com/playlist?list=PLrDd_kMiAuNmSb-CKWQqq9oBFN_KNMTaI'),
      L('Official lectures on Coursera — Part I', 'https://www.coursera.org/learn/build-a-computer')]
N3 = [L('Part II playlist on YouTube', 'https://www.youtube.com/playlist?list=PLrDd_kMiAuNmllp9vuPqCuttC1XL9VyVh'),
      L('Official lectures on Coursera — Part II', 'https://www.coursera.org/learn/nand2tetris2')]
def n2t(name, unit, prefix):
    out = []
    for i, vid in sorted(PL[name].items()):
        m = re.search(r'Unit (\d+)\.', V[vid]['t'])
        if m and m.group(1) in unit:
            out.append(item(vid))
    return out
block('Part I · Boolean logic & gates (Project 1)',
      after(n2t('n2t1', ['0', '1'], ''), 'Unit 1.3', [item('FKvnmxte98A'), item('vOFeSu6Zr94')]), 2,
      ['Install the Nand2Tetris software (Java) and run the Hardware Simulator. Before coding the Mux, write its truth table and draw a 4:1 mux built from three 2:1 muxes. Start Project 1: Not, And, Or, Xor, Mux, DMux.',
       'Finish Project 1: the 16-bit and multi-way chips (Not16, And16, Or16, Mux16, Or8Way, Mux4Way16, Mux8Way16, DMux4Way, DMux8Way). All tests pass.'], links=N2)
block('Part I · Boolean arithmetic & the ALU (Project 2)',
      after(after(n2t('n2t1', ['2'], ''), 'Unit 2.2', [item('aLUY-s7LSns'), item('RK3P9L2ZXk4'), item('Z_DYRgtAXfw'), item('NO7Gt8IDSGA')]),
            'Unit 2.3', P('cs61c_fa20', '75')), 2,
      ['Project 2: HalfAdder, FullAdder, Add16, Inc16.',
       'Project 2: the Hack ALU. Explain to yourself how the six control bits produce all 18 functions.'])
block('Part I · Memory (Project 3)',
      after(n2t('n2t1', ['3'], ''), 'Unit 3.3', [item('1GREaNW21XM'), item('BA12Z7gQ4P0', task='RAM vs ROM: explain in two lines why the Hack computer keeps its program in ROM and its data in RAM, and how a ROM can stand in for any truth table.')]), 2,
      ['Project 3a: Bit, Register, RAM8, RAM64.',
       'Project 3b: RAM512, RAM4K, RAM16K and the program counter (PC).'])
block('Part I · Machine language (Project 4)', n2t('n2t1', ['4'], ''), 2,
      ['Write Mult.asm in Hack assembly and test it in the CPU Emulator.',
       'Write Fill.asm (blacken the screen while a key is held). Notice how memory-mapped I/O works: you will meet it again in SoC design.'])
block('Part I · Computer architecture (Project 5)', n2t('n2t1', ['5'], ''), 2,
      ['Project 5: Memory chip (RAM16K + Screen + Keyboard mapped into one address space).',
       'Project 5: the CPU and the full Computer. Run Pong. You now own a working 16-bit computer.'])
block('Part I · The assembler (Project 6)', n2t('n2t1', ['6'], ''), 3,
      ['Project 6: write an assembler in Python or C — parser and code tables, symbol-less programs first.',
       'Add the symbol table (labels and variables).',
       'Translate Pong.asm and compare with the supplied assembler. Part I done.'])
block('Part II · Virtual machine I: stack arithmetic (Project 7)', n2t('n2t2', ['1'], ''), 3,
      ['Read the VM spec. Translate push/pop constant and add by hand into Hack assembly.',
       'Project 7: arithmetic/logical commands in your VM translator.',
       'Project 7: memory segments (local, argument, this, that, pointer, temp, static). All tests pass.'], links=N3)
block('Part II · Virtual machine II: program control (Project 8)', n2t('n2t2', ['2'], ''), 3,
      ['Project 8: label, goto, if-goto.',
       'Project 8: function, call and return — draw the stack frame on paper first.',
       'Project 8: bootstrap code and multi-file programs (FibonacciElement, StaticsTest).'])
block('Part II · High-level language: Jack (Project 9)', n2t('n2t2', ['3'], ''), 2,
      ['Learn Jack; run the sample programs.',
       'Project 9: write your own small Jack program or game.'])
block('Part II · Compiler I: syntax analysis (Project 10)', n2t('n2t2', ['4'], ''), 3,
      ['Project 10: the tokenizer.',
       'Project 10: recursive-descent parser for statements and expressions.',
       'Project 10: full parse-tree XML output that matches the compare files.'])
block('Part II · Compiler II: code generation (Project 11)', n2t('n2t2', ['5'], ''), 4,
      ['Project 11: symbol tables and VM writer.',
       'Project 11: compile expressions and statements (Seven, ConvertToBin).',
       'Project 11: compile objects and arrays (Square, Average).',
       'Project 11: compile Pong and ComplexArrays. You have written a compiler.'])
block('Part II · Operating system (Project 12)', n2t('n2t2', ['6', '7'], ''), 3,
      ['Project 12: Math (multiply, divide, sqrt) and Memory (heap allocation).',
       'Project 12: String, Array, Output, Screen, Keyboard.',
       'Project 12: Sys. Run your programs on your own OS. Deliverable: complete 16-bit computer and software stack.'])

# ======================= PHASE 2 · ETH Zürich =======================
phase('eth', 'ETH Zürich: digital design & computer architecture', 'Course 2 · Foundational architecture', 'Foundational',
      'You can explain how a modern out-of-order, superscalar processor with caches and branch prediction works.',
      'Prof. Onur Mutlu’s Spring 2025 course. Lectures run about 1 h 50 min, so most are split across two weeks; start each part with the link time shown. Watch at 1.25–1.5× and solve the course homework.')
ETH = [L('Course page with slides, homework and past exams', 'https://safari.ethz.ch/digitaltechnik/spring2025/'),
       L('Full lecture playlist', 'https://www.youtube.com/playlist?list=PL5Q2soXY2Zi9Eo29LMgKVcaydS7V1zZW3')]
block('Digital design & computer architecture (DDCA)',
      after(P('ddca25', '1-3,5,7-31', {
          3: 'Draw a timing diagram of a D latch versus a D flip-flop for the same input.',
          7: 'Write one combinational and one sequential module in Verilog (a preview of Course 3).',
          8: 'Compute the maximum clock frequency of a small circuit from its setup time and propagation delays.',
          12: 'Write a short assembly program (loop summing an array) and trace it by hand.',
          14: 'Draw the multi-cycle datapath and its control state machine from memory.',
          16: 'List every hazard type with one example each, and how forwarding/stalling fixes it.',
          17: 'Trace Tomasulo’s algorithm on a 4-instruction example on paper.',
          20: 'Code a 2-bit saturating-counter predictor and a gshare predictor in Python; run them on a branch trace.',
          22: 'Explain SIMD vs. SIMT in your own words in 5 lines.',
          28: 'Do the cache homework: compute hit rates for direct-mapped vs. 2-way caches on an access pattern.',
          30: 'Walk through a 2-level page-table translation and a TLB miss by hand.',
      }), 'o2YvlUCv9d4', [item('g16wZWKcao4', task='RISC vs CISC: list four differences, then compare one x86 add-to-memory instruction with the RISC-V load/add/store sequence that does the same job.')]), 18,
      ['Do the homework problems for this week’s lectures on the ETH course page.'] * 18, links=ETH,
      note='The Problem Solving sessions (L26–L31 in the playlist) are optional exam practice.')
block('Advanced CPUs: speculation & branch prediction',
      [item('3LVeEjsn8Ts', title='A New Golden Age for Computer Architecture — Hennessy & Patterson, Turing Award Lecture'),
       item('tyYOsCpbK0E', src='ETH Zürich · Computer Architecture 2025')], 2,
      ['Re-watch DDCA L14–L16 notes. Summarise superscalar issue, register renaming, ROB and precise exceptions on one page.',
       'Extend your Python predictors with a tournament (hybrid) predictor and compare accuracy. Deliverable for Course 2: a one-page diagram of a modern OoO core you can explain end to end.'],
      links=[L('ETH Computer Architecture Fall 2025 course page', 'https://safari.ethz.ch/architecture/fall2025/')])

# ======================= PHASE 3 · RTL =======================
phase('rtl', 'RTL programming: Verilog, HDLBits & ChipVerify', 'Course 3 · RTL programming', 'Intermediate',
      'Working, simulated hardware modules in Verilog: combinational blocks, FSMs, memories and a small pipelined datapath — then on an FPGA.',
      'Watch the NPTEL Verilog lectures, solve HDLBits problems in the browser, and read the matching ChipVerify pages. Simulate locally with Icarus Verilog and GTKWave.')
RTL = [L('HDLBits problem sets', 'https://hdlbits.01xz.net/wiki/Problem_sets'),
       L('ChipVerify Verilog tutorial', 'https://www.chipverify.com/tutorials/verilog'),
       L('Icarus Verilog', 'https://steveicarus.github.io/iverilog/'),
       L('EDA Playground (browser simulator)', 'https://www.edaplayground.com/')]
block('Verilog with HDLBits & ChipVerify',
      [item('3Xm6fgKAO94')] + P('verilog_nptel', '1-41') + P('teman_rtl2gds', '10,11'), 11,
      ['Install Icarus Verilog + GTKWave. HDLBits: Getting Started and Verilog Language → Basics, Vectors.',
       'HDLBits: Verilog Language → Modules: Hierarchy. ChipVerify: data types, ports, module instantiation.',
       'HDLBits: Verilog Language → Procedures and More Verilog Features.',
       'HDLBits: Circuits → Combinational Logic → Basic Gates, Multiplexers.',
       'HDLBits: Arithmetic Circuits and Karnaugh Map to Circuit. ChipVerify: blocking vs. non-blocking.',
       'HDLBits: Sequential Logic → Latches and Flip-Flops, Counters.',
       'HDLBits: Shift Registers and Cellular Automata (Rule 90, Conway’s Life).',
       'HDLBits: Finite State Machines (first half). Draw every state diagram before coding.',
       'HDLBits: Finite State Machines (second half: serial receiver, PS/2, lemmings).',
       'HDLBits: Building Larger Circuits. Write a register file and a single-port RAM with a testbench in Icarus.',
       'HDLBits: Verification → Reading Simulations and Writing Testbenches. Build a 5-stage pipelined adder-multiplier and verify it in GTKWave.'],
      links=RTL)
block('FPGA: programmable logic & implementation', P('digikey_fpga', '1-10'), 2,
      ['Install the open FPGA toolchain (Yosys, nextpnr, IceStorm via apio). With an iCE40 board (iCEstick, iCEBreaker or similar) flash a blinky; without one, run synthesis and read the utilisation report.',
       'Build a UART transmitter + receiver, a debounced button counter and a block-RAM FIFO. Learn why two flip-flop synchronisers are needed (clock-domain crossing).'],
      extra=1, links=[L('YosysHQ Yosys', 'https://yosyshq.net/yosys/')])
WEEKS[-1]['tasks'] = ['Project week: put your HDLBits FSMs on the FPGA (or in simulation) — e.g. a traffic-light controller driving LEDs over UART status messages. Deliverable for Course 3: working RTL modules with testbenches.']

# ======================= PHASE 4 · RISC-V =======================
phase('rv', 'RISC-V processor design (with Patterson & Hennessy)', 'Course 4 · Intermediate', 'Intermediate',
      'A working RV32I processor in Verilog — single-cycle first, then a 5-stage pipeline with forwarding and hazard detection — that runs real compiled C and passes the official RISC-V tests.',
      'Read Patterson & Hennessy, *Computer Organization and Design: RISC-V Edition*, chapters 2 and 4 alongside these lectures. The ISA spec is free from RISC-V International.')
RV = [L('RISC-V ratified specifications (Unprivileged ISA, ch. 2 = RV32I)', 'https://riscv.org/specifications/ratified/'),
      L('Venus RISC-V simulator (browser)', 'https://venus.cs61c.org/'),
      L('Compiler Explorer — see C compiled to RISC-V', 'https://godbolt.org/'),
      L('riscv-tests (official ISA tests)', 'https://github.com/riscv-software-src/riscv-tests')]
block('RISC-V ISA, datapath and pipelining',
      [item('9jjJWkXYH1I')] + P('cs61c_fa20', '27-30,32-41,43-51') + P('rv_single', '1-10') +
      P('cs61c_fa20', '77-88,90-102,104-106') + P('rv_pipe', '1-10'), 10,
      ['Read the RV32I chapter of the spec. Write factorial and strcpy in RISC-V assembly and run them in Venus.',
       'Calling convention: write a recursive Fibonacci with correct stack frames; check it in Venus.',
       'Encode 10 instructions to hex by hand (R, I, S, B, U, J), then check with an assembler.',
       'Build the RV32I ALU and register file in Verilog with self-checking testbenches.',
       'Build the immediate generator and control decoder. P&H ch. 4.1–4.4.',
       'Single-cycle core: connect fetch, decode, execute, memory and write-back.',
       'Single-cycle core runs a hand-assembled program from a hex file. Compare register dumps with Venus.',
       'P&H ch. 4.5–4.7. Split the core into 5 pipeline stages without hazard handling.',
       'Add forwarding and load-use stalls. P&H ch. 4.8 (control hazards).',
       'Add branch flushing. Run a program with nested loops and function calls.'],
      extra=3, links=RV)
WEEKS[-3]['tasks'] = ['Install a RISC-V GCC toolchain (riscv64-unknown-elf-gcc with -march=rv32i -mabi=ilp32). Compile a small C program to a hex file and run it on your core.']
WEEKS[-2]['tasks'] = ['Run the rv32ui tests from riscv-tests in Icarus Verilog. Fix every failing instruction.']
WEEKS[-1]['tasks'] = ['Write a short README with a datapath diagram, CPI measurements and test results. Deliverable for Course 4: basic RV32I processor.']

# ======================= PHASE 5 · CS61C =======================
phase('cs61c', 'UC Berkeley CS61C: hardware/software interface', 'Course 5 · Intermediate', 'Intermediate',
      'You can follow a C program from source to linked binary to pipelined execution, and predict its cache, virtual-memory, I/O and parallel performance.',
      'The Fall 2020 lecture videos, in short segments. You already watched its RISC-V and datapath lectures in Course 4, so this course covers the rest. Labs and projects are on the course site.')
block('C, memory, CALL, caches, VM, I/O and parallelism',
      P('cs61c_fa20', '6-19,21-26,52-57,107-117,119-125,127-140,142-151,153-163,165-167,169-175'), 8,
      ['Write C with pointers, arrays and malloc/free; run it under Valgrind until it reports no errors.',
       'Floating point: decode 5 IEEE-754 floats by hand. Trace compile → assemble → link → load for a two-file C program.',
       'Caches: use Venus’s cache simulator to compare direct-mapped and set-associative caches on a matrix transpose.',
       'Cache-block a matrix multiply in C and measure the speed-up.',
       'Virtual memory: translate 5 addresses through a 2-level page table; explain what the OS does on a page fault.',
       'I/O: compare polling, interrupts and DMA for a 1 GB/s device. Write a SIMD (Intel intrinsics) dot product.',
       'Parallelise the dot product with OpenMP; avoid false sharing; measure speed-up against Amdahl’s law.',
       'Hamming ECC and RAID: encode and correct a single-bit error by hand. Deliverable for Course 5: a written walk-through of how one C program executes on the hardware.'],
      links=[L('CS61C course site (labs & projects)', 'https://cs61c.org/'),
             L('Full Fall 2020 lecture playlist', 'https://www.youtube.com/playlist?list=PL0j-r-omG7i0-mnsxN5T4UcVS1Di0isqf')])

# ======================= DEEP DIVES =======================
phase('deep', 'Deep dives: memory, multicore, I/O & SoC, reliability, security', 'Checklist topics', 'Intermediate → advanced',
      'You have covered the checklist topics that the eight courses only touch on: memory technologies, cache coherence, multicore, I/O, SoC integration, reliability and hardware security.',
      'Each block builds on the RV32I core you finished in Course 4: by the end it has memory-mapped peripherals, interrupts and ECC.')
block('Memory technologies: SRAM, DRAM, flash, HBM',
      [item('7J7X7aZvMXQ')] + P('teman_dic', '34-36,52-54') + [item('5Mh3o886qpg'), item('yAw63F1W_Us'),
       item('3QxunKWbNiI', src='ETH Zürich · Computer Architecture 2025')], 3,
      ['Draw a 6T SRAM cell and explain read stability vs. write ability. Write a byte-enabled synchronous SRAM model in Verilog.',
       'DRAM: sketch activate → read → precharge and look up tRCD, CL and tRP for one DDR4 or DDR5 part. Explain why DRAM needs refresh.',
       'Flash and HBM: make a table comparing DDR5, GDDR6, HBM3 and NAND flash (bandwidth, latency, capacity, interface width).'])
block('Cache coherence & multicore: MESI/MOESI, synchronisation, interconnects, NUMA',
      P('cs149', '2,11,12,13') + [item('nrzT044qNIc'), item('T2LxWfefhsc', src='ETH Zürich · Computer Architecture 2025'),
       item('yDnAJfiPY-E', src='ETH Zürich · Computer Architecture 2025'), item('M-Q02b5uvfY')], 5,
      ['Explain why a multicore needs coherence, with a two-core example that breaks without it.',
       'Draw the MSI, MESI and MOESI state diagrams; trace a shared counter bouncing between two cores.',
       'Memory consistency: show a litmus test that sequential consistency forbids but TSO allows.',
       'Write a spinlock with test-and-set and a ticket lock in C with atomics; measure them with 1–8 threads.',
       'Interconnects and NUMA: compare a bus, ring, mesh and crossbar. On any Linux machine run lscpu and numactl --hardware and explain the output.'],
      links=[L('Stanford CS149 2023 playlist', 'https://www.youtube.com/playlist?list=PLoROMvodv4rMp7MTFr4hQsDEcX7Bx6Odp')])
block('I/O architecture & SoC design: buses, MMIO, interrupts, DMA, peripherals',
      P('teman_soc101', '17-26,35,40') + [item('tadUeiNe5-g'), item('bY6NQb10AaI'), item('DlEa8kd7n3Q'),
       item('fQc0YEAV6Dw'), item('xEKX5VRQrM4')] + P('digikey_fpga', '11,12'), 2,
      ['Memory-mapped I/O: add a UART, GPIO and timer to your RV32I at fixed addresses; print "hello" from C.',
       'Interrupts: add mtvec, mepc, mcause and a timer interrupt to your core; handle it in an assembly trap handler.'],
      extra=2, links=[L('ZipCPU: Building an AXI-Lite slave the easy way', 'https://zipcpu.com/blog/2020/03/08/easyaxil.html'),
                      L('Adi Teman SoC 101 full playlist', 'https://www.youtube.com/playlist?list=PLZU5hLL_713ygweO3b_9KiZUJuEI7I5yK')])
WEEKS[-2]['tasks'] = ['Bus protocols: read the ZipCPU AXI-Lite article and build an AXI4-Lite slave register block in Verilog with a testbench.']
WEEKS[-1]['tasks'] = ['SoC integration: put your core, a simple bus, RAM, UART and timer into one top level; add a simple DMA engine that copies a buffer and raises an interrupt when done.']
block('Reliability: error correction & fault tolerance',
      [item('X8jsijhllIA'), item('b3NxrZOu_CE'), item('h0jloehRKas'),
       item('uqV-43ysc44', src='ETH Zürich · Computer Architecture 2025')], 2,
      ['Implement a SECDED Hamming (72,64) encoder/decoder in Verilog; a testbench flips every single bit and every pair and checks the results.',
       'Add ECC to your SRAM model. Implement a triple-modular-redundancy (TMR) voter and inject faults in simulation.'])
block('Hardware security: side channels, isolation, secure architecture',
      [item('zOvBHxMjNls'), item('kH-tx9Q4jhs'), item('OlX-p4AGhWs'), item('MREwcSo0uz4'), item('I5Dfbh5Ni3k')], 2,
      ['Read the Spectre paper (spectreattack.com) sections 1–4. Explain why speculative execution leaks through the cache.',
       'Write a C password check that exits early and one that runs in constant time; measure the timing difference (a timing side channel).'],
      extra=1, links=[L('Spectre & Meltdown papers', 'https://spectreattack.com/'),
                      L('ChipWhisperer docs (power-analysis tutorials)', 'https://chipwhisperer.readthedocs.io/')])
WEEKS[-1]['tasks'] = ['Isolation: add machine and user privilege modes plus a simple physical-memory-protection (PMP-style) region check to your core; show that user code cannot touch the UART.']

# ======================= PHASE 6 · CUDA + AI hardware =======================
phase('cuda', 'NVIDIA CUDA & AI hardware', 'Course 6 · Advanced', 'Advanced',
      'A parallel computing accelerator prototype: optimised CUDA kernels (GEMM or convolution) with roofline analysis, plus a systolic-array matrix engine in Verilog.',
      'No GPU at home? Google Colab gives a free NVIDIA GPU for CUDA C via nvcc. The OLCF/NVIDIA CUDA Training Series adds official exercises.')
CU = [L('Google Colab (free GPU)', 'https://colab.research.google.com/'),
      L('OLCF / NVIDIA CUDA Training Series (recordings, slides, exercises)', 'https://www.olcf.ornl.gov/cuda-training-series/'),
      L('CUDA documentation', 'https://docs.nvidia.com/cuda/')]
block('GPU programming with CUDA',
      [item('pPStdjuYzSI'), item('qQTDF0CBoxE', src='Stanford · CS149'), item('Ba3TqxSgnTk', src='Stanford · CS149'),
       item('86FAWCzIe_4', title='CUDA Programming Course – High-Performance Computing with GPUs'),
       item('tS9LuF6-1-c', src='ETH Zürich · Computer Architecture 2025')], 7,
      ['Set up Colab with a GPU runtime; compile and run a hello-world kernel with nvcc.',
       'Vector add and SAXPY; check results and time host↔device copies.',
       'Naive matrix multiply; compute its arithmetic intensity.',
       'Shared-memory tiled matrix multiply; measure GFLOP/s.',
       'Parallel reduction with warp shuffles (OLCF session “Atomics, Reductions, and Warp Shuffle”).',
       'Streams and overlap of copy and compute (OLCF “CUDA Concurrency”).',
       'Compare your GEMM with cuBLAS; profile with Nsight Compute and place it on a roofline.'],
      extra=3, links=CU)
WEEKS[-3]['tasks'] = ['Prototype: pick GEMM or 2-D convolution and plan an optimised version (tiling, register blocking, vectorised loads).']
WEEKS[-2]['tasks'] = ['Prototype: implement and verify against a CPU reference; sweep tile sizes.']
WEEKS[-1]['tasks'] = ['Prototype: write up speed-ups, roofline position and bottlenecks. Deliverable for Course 6: parallel computing accelerator prototype.']
block('AI hardware: systolic arrays, matrix engines, dataflow',
      [item('jll-Xc9Gpnw', src='ETH Zürich · Computer Architecture 2025'), item('qbKtU0X6-WU', src='Stanford · CS149'),
       item('2tAb3EgyjNw', src='Stanford · CS149'), item('WbLQqPw_n88'), item('brhOo-_7NS4'), item('HTu7RokJsxc'), item('osurjQmKrys')], 3,
      ['Simulate a 4×4 systolic array for matrix multiply on paper, cycle by cycle.',
       'Build a 4×4 output-stationary systolic array in Verilog; check it against numpy results.',
       'Compare weight-, output- and row-stationary dataflows for a 3×3 convolution: count memory reads for each.'],
      extra=1)
WEEKS[-1]['tasks'] = ['Connect your systolic array to your SoC as a memory-mapped accelerator and drive it from C on your RV32I.']

# ======================= PHASE 7 · Verification =======================
phase('verif', 'SystemVerilog & verification', 'Course 7 · Advanced engineering', 'Advanced',
      'A verified processor: constrained-random testbench, assertions, functional coverage with a closure report, a UVM environment and formal proofs on your RV32I.',
      'Icarus Verilog does not run UVM or most SystemVerilog classes. Use EDA Playground (free account, industry simulators) and SymbiYosys for formal.')
VE = [L('ChipVerify SystemVerilog tutorial', 'https://www.chipverify.com/tutorials/systemverilog'),
      L('ChipVerify UVM tutorial', 'https://www.chipverify.com/tutorials/uvm'),
      L('EDA Playground', 'https://www.edaplayground.com/'),
      L('SymbiYosys (formal) docs', 'https://symbiyosys.readthedocs.io/'),
      L('Verification Academy (free account)', 'https://verificationacademy.com/'),
      L('RISC-V architecture tests', 'https://github.com/riscv-non-isa/riscv-arch-test'),
      L('riscv-dv random instruction generator', 'https://github.com/chipsalliance/riscv-dv'),
      L('cocotb (Python testbenches)', 'https://www.cocotb.org/')]
block('Testbenches, assertions, coverage, UVM and formal',
      P('openlogic_sv', '1-31') + P('cadence_svclass', '1-8') + [item('QEW4DFs-hj4'), item('xgg3iVhlmJE'), item('lAO-LORCgRY')] +
      P('doulos_uvm', '1-18') + [item('9e7F1XhjhKw'), item('rM7Dezk4XHI'), item('SjFaf0oJFO0'), item('QLv2ZsuOeIM')], 7,
      ['SystemVerilog data types, arrays, tasks and threads: rewrite one old Verilog testbench in SV on EDA Playground.',
       'Classes and randomisation: class-based constrained-random testbench for your ALU with a scoreboard.',
       'Assertions: write SVA properties for your pipeline (e.g. no write to x0, a stall holds the PC).',
       'Functional coverage: covergroups for opcode × operand corner cases; push coverage up by adjusting constraints.',
       'UVM: run the Doulos Easier UVM example; build agent, driver, monitor and sequence for your UART.',
       'UVM: scoreboard, configuration and the register layer for your AXI-Lite block.',
       'Formal: prove a FIFO with SymbiYosys (no overflow, no underflow, data in order).'],
      extra=4, links=VE)
WEEKS[-4]['tasks'] = ['Processor verification: run the RISC-V architecture tests against your RV32I and fix every failure.']
WEEKS[-3]['tasks'] = ['Generate random instruction streams with riscv-dv (or your own generator) and compare your core with a reference model (Spike or a simple Python ISS).']
WEEKS[-2]['tasks'] = ['Formal on the core: prove register-file and x0 properties and pipeline-hazard invariants with SymbiYosys.']
WEEKS[-1]['tasks'] = ['Coverage closure: list coverage holes, add directed tests until the plan is met, and write a verification report. Deliverable for Course 7: verified processor.']

# ======================= PHASE 8 · VLSI =======================
phase('vlsi', 'VLSI & OpenROAD: RTL to GDSII', 'Course 8 · Advanced engineering', 'Advanced',
      'Your processor’s physical GDSII layout in the SkyWater 130 nm open PDK, with clean timing, DRC and LVS.',
      'Adi Teman’s Digital VLSI Design lectures teach the full RTL-to-GDS flow (they demonstrate commercial tools; you do the same steps in the open-source OpenROAD flow). Chip-engineering topics — power, thermal and timing closure — are included.')
VL = [L('OpenROAD project', 'https://theopenroadproject.org/'),
      L('OpenROAD-flow-scripts documentation', 'https://openroad-flow-scripts.readthedocs.io/'),
      L('SkyWater SKY130 PDK documentation', 'https://skywater-pdk.readthedocs.io/'),
      L('KLayout (view GDS, DRC)', 'https://www.klayout.de/'),
      L('Tiny Tapeout (manufacture a small design)', 'https://tinytapeout.com/')]
block('Synthesis, timing, floorplan, placement, CTS, routing and sign-off',
      P('teman_dic', '2,3') + P('teman_rtl2gds', '1-4,13-18,20-25,27-34,36-40,42-46,48-54,56-60,62-65,67-70,72,73') +
      P('teman_dic', '14,16') + [item('mIGyBgn5vKQ'), item('smWHcSAyMA8'), item('wIDsx4yRKIk'), item('CH89i4leVVc'),
       item('uBrdLmqPv0E'), item('iesdHyAnQ5o'), item('NuFJLy9ywVg'), item('6FVPsZFDK-c'), item('EczW2IWdnOM'),
       item('tc4iPFeFLzQ'), item('UVZK-kmN7wc')], 9,
      ['Install OpenROAD-flow-scripts (Docker or prebuilt) and run the gcd example on sky130hd to the end.',
       'Synthesise your ALU with Yosys; read the standard-cell .lib and .lef for a few cells.',
       'Write an SDC (clock, I/O delays) for your RV32I; synthesise it and read the timing report.',
       'Static timing analysis in OpenSTA: find the critical path and explain setup and hold slack.',
       'Floorplan and power grid for your core: core utilisation, aspect ratio, pin placement.',
       'Placement and clock tree synthesis: compare clock skew before and after CTS.',
       'Routing: check congestion maps; fix DRC errors.',
       'Power, thermal and timing closure: read the power report, then try upsizing, buffering and pipelining to close timing.',
       'Sign-off: IR drop, DRC and LVS in the flow; view the layout in KLayout.'],
      extra=4, links=VL)
WEEKS[-4]['tasks'] = ['Final project: harden your verified RV32I (with SRAM macros or a small register-based memory) in OpenROAD at a realistic clock.']
WEEKS[-3]['tasks'] = ['Final project: iterate floorplan and constraints until timing meets at all corners.']
WEEKS[-2]['tasks'] = ['Final project: clean DRC and LVS; run gate-level simulation of the routed netlist with your testbench.']
WEEKS[-1]['tasks'] = ['Final project: export the GDSII, take layout screenshots and write up area, power and Fmax. Deliverable for Course 8: your processor’s GDSII. Optional: submit a small design to Tiny Tapeout.']

# ---------- checklist coverage ----------
def wk(*names):
    out = []
    for w in WEEKS:
        if any(n in w['b'] for n in names):
            out.append(w['w'])
    return out

def find(pred):
    return [w['w'] for w in WEEKS if pred(w)]

CHECK = [
    ('Computer mathematics', 'Binary arithmetic, Boolean algebra, discrete mathematics', wk('Number systems', 'Discrete')),
    ('Computer memory', 'SRAM, DRAM, flash, HBM', wk('Memory technologies')),
    ('Advanced CPUs', 'Superscalar, speculative execution, out-of-order', find(lambda w: any(x['id'] in ('d7PWsgQs7rI', '5kGI2EHURSY', 'zvkIoiJbvvo', 'ECp41bY0SMg') for x in w['v'])) + wk('Advanced CPUs')),
    ('Branch prediction', 'Static and dynamic predictors', find(lambda w: any(x['id'] in ('5kGI2EHURSY', 'd4SSiWvNnpM') for x in w['v'])) + wk('Advanced CPUs')),
    ('Cache coherence', 'MESI, MOESI, coherence protocols', wk('Cache coherence')),
    ('Multicore', 'Synchronisation, interconnects, NUMA', wk('Cache coherence')),
    ('I/O architecture', 'DMA, interrupts, memory-mapped I/O', wk('I/O architecture') + find(lambda w: any(x['id'] in ('RwF5xnx5Bxo', 'AyohCIDXjhg') for x in w['v']))),
    ('SoC design', 'Bus protocols, peripherals, integration', wk('I/O architecture')),
    ('FPGA', 'Programmable logic, FPGA implementation', wk('FPGA')),
    ('AI hardware', 'Systolic arrays, matrix engines, dataflow', wk('AI hardware')),
    ('Hardware security', 'Side channels, isolation, secure architecture', wk('Hardware security')),
    ('Reliability', 'Error correction, fault tolerance', wk('Reliability')),
    ('Chip engineering', 'Power, thermal management, timing closure', find(lambda w: any(x['id'] in ('mIGyBgn5vKQ', 'CH89i4leVVc', 'nGJ_g5gblrc', 'FI3Qvpj8_eY', 'smWHcSAyMA8') for x in w['v'])) + [w for w in wk('Synthesis') if WEEKS[w-1]['k'] == 8]),
    ('Advanced verification', 'UVM, formal methods, coverage closure', wk('Testbenches')),
]
CHECK = [dict(t=a, s=b, w=sorted(set(c))) for a, b, c in CHECK]
for c in CHECK:
    assert c['w'], c

RES = [
    dict(t='RISC-V hardware, software & verification', items=[
        L('RISC-V ratified specifications', 'https://riscv.org/specifications/ratified/'),
        L('RISC-V ISA manual source', 'https://github.com/riscv/riscv-isa-manual'),
        L('riscv-tests', 'https://github.com/riscv-software-src/riscv-tests'),
        L('RISC-V architecture test suite', 'https://github.com/riscv-non-isa/riscv-arch-test'),
        L('riscv-dv instruction generator', 'https://github.com/chipsalliance/riscv-dv'),
        L('Venus simulator', 'https://venus.cs61c.org/')]),
    dict(t='OpenROAD ecosystem', items=[
        L('The OpenROAD Project', 'https://theopenroadproject.org/'),
        L('OpenROAD-flow-scripts docs', 'https://openroad-flow-scripts.readthedocs.io/'),
        L('OpenROAD-flow-scripts source', 'https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts'),
        L('OpenLane 2 docs', 'https://openlane2.readthedocs.io/'),
        L('Yosys synthesis', 'https://yosyshq.net/yosys/')]),
    dict(t='SkyWater open-source PDK', items=[
        L('SKY130 PDK documentation', 'https://skywater-pdk.readthedocs.io/'),
        L('SKY130 PDK source', 'https://github.com/google/skywater-pdk'),
        L('Tiny Tapeout', 'https://tinytapeout.com/'),
        L('KLayout', 'https://www.klayout.de/')]),
    dict(t='Icarus Verilog & simulation', items=[
        L('Icarus Verilog documentation', 'https://steveicarus.github.io/iverilog/'),
        L('Icarus Verilog source', 'https://github.com/steveicarus/iverilog'),
        L('Verilator', 'https://verilator.org/'),
        L('EDA Playground', 'https://www.edaplayground.com/')]),
]

SHORT = dict(math='Computer math', n2t='Nand2Tetris', eth='ETH Zürich', rtl='Verilog & FPGA', rv='RISC-V',
             cs61c='CS61C', deep='Deep dives', cuda='CUDA & AI hardware', verif='Verification', vlsi='VLSI & OpenROAD')
for ph in PHASES:
    ph['short'] = SHORT[ph['key']]
total_v = sum(x['e'] - x['s'] for w in WEEKS for x in w['v'])
plan = dict(phases=PHASES, weeks=WEEKS, checklist=CHECK, resources=RES,
            stats=dict(weeks=len(WEEKS), videos=len({x['id'] for w in WEEKS for x in w['v']}), video_hours=round(total_v / 3600)))
json.dump(plan, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# ---------- report ----------
print('weeks', len(WEEKS), 'videos', plan['stats']['videos'], 'video hours', total_v / 3600)
for i, ph in enumerate(PHASES):
    ws = [w for w in WEEKS if w['p'] == i]
    print(f"{ph['title'][:40]:40s} weeks {ws[0]['w']:3d}-{ws[-1]['w']:3d} ({len(ws)})")
    for b in ph['blocks']:
        mins = [round(sum(x['e'] - x['s'] for x in w['v']) / 60) for w in WEEKS[b['start']-1:b['end']]]
        print('   ', b['title'][:55].ljust(55), mins)
