# Chip design study plan

From NAND gates to your own processor’s GDSII layout, **30 minutes a day**. **148 weeks** (about 2 years 10 months; about 1 year 5 months at 1 hour a day), **702 free videos** (about 257 hours), each checked for its real title and length.

**How each week works:** on weekdays watch about 25 minutes of the week’s videos at 1.25× speed; at the weekend do the “Do” task. Long lectures are split across weeks, and each part link starts at the right minute.

For the interactive version with checkboxes, a timeline and dates from your start date, open `index.html` in a browser.

## Overview

| Weeks | Phase | Deliverable |
|---|---|---|
| 1–7 | [Computer math](#phase-math) | Fluent binary/hex arithmetic, two’s complement, Boolean algebra and proofs. |
| 8–38 | [Nand2Tetris](#phase-n2t) | A complete 16-bit Hack computer built from NAND gates, plus its assembler, VM translator, compiler and OS. |
| 39–58 | [ETH Zürich](#phase-eth) | You can explain how a modern out-of-order, superscalar processor with caches and branch prediction works. |
| 59–72 | [Verilog & FPGA](#phase-rtl) | Working, simulated hardware modules in Verilog: combinational blocks, FSMs, memories and a small pipelined datapath — then on an FPGA. |
| 73–85 | [RISC-V](#phase-rv) | A working RV32I processor in Verilog — single-cycle first, then a 5-stage pipeline with forwarding and hazard detection — that runs real compiled C and passes the official RISC-V tests. |
| 86–93 | [CS61C](#phase-cs61c) | You can follow a C program from source to linked binary to pipelined execution, and predict its cache, virtual-memory, I/O and parallel performance. |
| 94–110 | [Deep dives](#phase-deep) | You have covered the checklist topics that the eight courses only touch on: memory technologies, cache coherence, multicore, I/O, SoC integration, reliability and hardware security. |
| 111–124 | [CUDA & AI hardware](#phase-cuda) | A parallel computing accelerator prototype: optimised CUDA kernels (GEMM or convolution) with roofline analysis, plus a systolic-array matrix engine in Verilog. |
| 125–135 | [Verification](#phase-verif) | A verified processor: constrained-random testbench, assertions, functional coverage with a closure report, a UVM environment and formal proofs on your RV32I. |
| 136–148 | [VLSI & OpenROAD](#phase-vlsi) | Your processor’s physical GDSII layout in the SkyWater 130 nm open PDK, with clean timing, DRC and LVS. |

## Checklist coverage

| Topic | Covers | Weeks |
|---|---|---|
| Computer mathematics | Binary arithmetic, Boolean algebra, discrete mathematics | [1](#week-1), [2](#week-2), [3](#week-3), [4](#week-4), [5](#week-5), [6](#week-6), [7](#week-7) |
| Computer memory | SRAM, DRAM, flash, HBM | [94](#week-94), [95](#week-95), [96](#week-96) |
| Advanced CPUs | Superscalar, speculative execution, out-of-order | [47](#week-47), [48](#week-48), [49](#week-49), [57](#week-57), [58](#week-58) |
| Branch prediction | Static and dynamic predictors | [49](#week-49), [50](#week-50), [57](#week-57), [58](#week-58) |
| Cache coherence | MESI, MOESI, coherence protocols | [97](#week-97), [98](#week-98), [99](#week-99), [100](#week-100), [101](#week-101) |
| Multicore | Synchronisation, interconnects, NUMA | [97](#week-97), [98](#week-98), [99](#week-99), [100](#week-100), [101](#week-101) |
| I/O architecture | DMA, interrupts, memory-mapped I/O | [90](#week-90), [102](#week-102), [103](#week-103), [104](#week-104), [105](#week-105) |
| SoC design | Bus protocols, peripherals, integration | [102](#week-102), [103](#week-103), [104](#week-104), [105](#week-105) |
| FPGA | Programmable logic, FPGA implementation | [70](#week-70), [71](#week-71), [72](#week-72) |
| AI hardware | Systolic arrays, matrix engines, dataflow | [121](#week-121), [122](#week-122), [123](#week-123), [124](#week-124) |
| Hardware security | Side channels, isolation, secure architecture | [108](#week-108), [109](#week-109), [110](#week-110) |
| Reliability | Error correction, fault tolerance | [106](#week-106), [107](#week-107) |
| Chip engineering | Power, thermal management, timing closure | [139](#week-139), [142](#week-142), [143](#week-143) |
| Advanced verification | UVM, formal methods, coverage closure | [125](#week-125), [126](#week-126), [127](#week-127), [128](#week-128), [129](#week-129), [130](#week-130), [131](#week-131), [132](#week-132), [133](#week-133), [134](#week-134), [135](#week-135) |

<a id="phase-math"></a>

## Computer mathematics

*Checklist: binary arithmetic, Boolean algebra, discrete math · weeks 1–7 (7 weeks)*

**Deliverable:** Fluent binary/hex arithmetic, two’s complement, Boolean algebra and proofs.

Everything after this assumes you can think in bits and write a clean proof. Do this first so Nand2Tetris feels easy.

### Number systems, binary arithmetic & Boolean algebra — weeks 1–3

<a id="week-1"></a>

#### Week 1 · part 1 of 3

- [Introduction to Number Systems](https://www.youtube.com/watch?v=crSGS1uBSNQ) — Neso Academy · 9 min
- [Binary Number System](https://www.youtube.com/watch?v=w7ZLvYAi6pY) — Neso Academy · 8 min
- [Decimal to Binary Conversion](https://www.youtube.com/watch?v=2U9b76JRz7s) — Neso Academy · 10 min
- [Decimal to Octal Conversion](https://www.youtube.com/watch?v=1J89-aWI-5Y) — Neso Academy · 5 min
- [Decimal to Hexadecimal Conversion](https://www.youtube.com/watch?v=uVpQ9pPskNI) — Neso Academy · 6 min
- [Binary to Decimal Conversion](https://www.youtube.com/watch?v=6Tt-RA6KD30) — Neso Academy · 6 min
- [Octal to Decimal Conversion](https://www.youtube.com/watch?v=6WGTf0fg4zA) — Neso Academy · 6 min
- [Hexadecimal to Decimal Conversion](https://www.youtube.com/watch?v=1tHgs0mrZ5I) — Neso Academy · 5 min
- [Octal to Binary & Binary to Octal Conversion](https://www.youtube.com/watch?v=urasJ3jx08I) — Neso Academy · 6 min
- [Hexadecimal to Binary & Binary to Hexadecimal Conversion](https://www.youtube.com/watch?v=WI6Uvci2p7E) — Neso Academy · 7 min
- [Hexadecimal to Octal & Octal to Hexadecimal Conversion](https://www.youtube.com/watch?v=s9kwJ03uzmE) — Neso Academy · 5 min
- [Binary Addition](https://www.youtube.com/watch?v=Ri0VhKhw7dY) — Neso Academy · 8 min
- [Binary Subtraction](https://www.youtube.com/watch?v=31N9tjaWZbs) — Neso Academy · 5 min
- [Binary Multiplication](https://www.youtube.com/watch?v=_kwXcIV7dyo) — Neso Academy · 8 min
- [Binary Division](https://www.youtube.com/watch?v=VKemv9u40gc) — Neso Academy · 6 min
- [r's Complement](https://www.youtube.com/watch?v=ldFofOqKcPs) — Neso Academy · 6 min
- [(r-1)'s Complement](https://www.youtube.com/watch?v=iS8i6RyZ2TE) — Neso Academy · 8 min
- [1's and 2's Complement](https://www.youtube.com/watch?v=S_fPMrrIA30) — Neso Academy · 5 min
- [Shortcut for 2's Complement](https://www.youtube.com/watch?v=V-e9Q9YWC6U) — Neso Academy · 3 min

*2 h 2 min of video this week (≈ 1 h 37 min at 1.25×)*

- **Do:** By hand: convert 20 numbers between decimal, binary and hex; add and subtract 8-bit numbers in two’s complement and flag overflow. Check yourself with Python’s bin()/hex().

<a id="week-2"></a>

#### Week 2 · part 2 of 3

- [Data Representation using Signed Magnitude](https://www.youtube.com/watch?v=1k71RxUtgUY) — Neso Academy · 6 min
- [Data Representation using 1's Complement](https://www.youtube.com/watch?v=pWORlDyPxs8) — Neso Academy · 3 min
- [Data Representation using 2's Complement](https://www.youtube.com/watch?v=kxcL0Vb5bEQ) — Neso Academy · 8 min
- [Binary Subtraction using 1's Complement](https://www.youtube.com/watch?v=kx8DFNf6pQU) — Neso Academy · 12 min
- [Binary Subtraction using 2's Complement](https://www.youtube.com/watch?v=L_m7jBvtzpQ) — Neso Academy · 13 min
- [Twos complement: Negative numbers in binary](https://www.youtube.com/watch?v=4qH4unVtJkE) — Ben Eater · 14 min
- [Introduction to Boolean Algebra (Part 1)](https://www.youtube.com/watch?v=WW-NPtIzHwk) — Neso Academy · 18 min
- [Introduction to Boolean Algebra (Part 2)](https://www.youtube.com/watch?v=OjWmVCG8PLA) — Neso Academy · 10 min
- [Boolean Algebra Examples (Part 1)](https://www.youtube.com/watch?v=k04ksfLBuak) — Neso Academy · 8 min
- [Boolean Algebra Examples (Part 2)](https://www.youtube.com/watch?v=uPBYaCarXDM) — Neso Academy · 6 min
- [Redundancy Theorem (Boolean Algebra Trick)](https://www.youtube.com/watch?v=3pbH9IhxwOg) — Neso Academy · 8 min
- [Sum of Products (Part 1) \| SOP Form](https://www.youtube.com/watch?v=xnLBbOYYnHM) — Neso Academy · 12 min
- [Sum of Products (Part 2) \| SOP Form](https://www.youtube.com/watch?v=NGgNoa0_zns) — Neso Academy · 8 min

*2 h 6 min of video this week (≈ 1 h 41 min at 1.25×)*

- **Do:** Prove 3 Boolean identities (De Morgan, absorption, consensus) both algebraically and with a truth table. Write 5 functions in SOP and POS form.

<a id="week-3"></a>

#### Week 3 · part 3 of 3

- [Product of Sums (Part 1) \| POS Form](https://www.youtube.com/watch?v=nXsiLPJfDZ4) — Neso Academy · 11 min
- [Product of Sums (Part 2) \| POS Form](https://www.youtube.com/watch?v=ihTH1C6qCYI) — Neso Academy · 6 min
- [SOP and POS Form Examples](https://www.youtube.com/watch?v=K2cpJex0o_A) — Neso Academy · 13 min
- [Minimal to Canonical Form Conversion (Part 1)](https://www.youtube.com/watch?v=Km5pTz67uGc) — Neso Academy · 9 min
- [Minimal to Canonical Form Conversion (Part 2)](https://www.youtube.com/watch?v=f0trF1LtYZ4) — Neso Academy · 5 min
- [Examples & Tricks (SOP and POS Forms)](https://www.youtube.com/watch?v=KBlYNYpFtIs) — Neso Academy · 12 min
- [Positive and Negative Logic](https://www.youtube.com/watch?v=gtucOKD1pHA) — Neso Academy · 5 min
- [Dual Form](https://www.youtube.com/watch?v=ZEOeN8rGlXU) — Neso Academy · 10 min
- [Self Dual](https://www.youtube.com/watch?v=37XqJqt0Jl4) — Neso Academy · 10 min
- [Complement Meaning and Examples](https://www.youtube.com/watch?v=bY8o35iCyGQ) — Neso Academy · 7 min
- [Venn Diagram](https://www.youtube.com/watch?v=xsG3J7cxloM) — Neso Academy · 6 min
- [Switching Circuits (Part 1)](https://www.youtube.com/watch?v=9RLEt0r0SCs) — Neso Academy · 11 min
- [Switching Circuits (Part 2)](https://www.youtube.com/watch?v=IcTCjbq9otk) — Neso Academy · 12 min
- [Statement Problems in Boolean Algebra (Part 1)](https://www.youtube.com/watch?v=jQW2yxxodqw) — Neso Academy · 4 min
- [Statement Problems in Boolean Algebra (Part 2)](https://www.youtube.com/watch?v=Pp1mzhN1AaU) — Neso Academy · 7 min

*2 h 8 min of video this week (≈ 1 h 42 min at 1.25×)*

- **Do:** Simplify 10 expressions to minimum form. Optional: Neso’s Karnaugh-map chapter for a faster method.

### Discrete mathematics — weeks 4–7

- [MIT 6.042J Mathematics for Computer Science (optional, deeper)](https://www.youtube.com/playlist?list=PLUl4u3cNGP60UlabZBeeqOuoLuj_KNphQ)

<a id="week-4"></a>

#### Week 4 · part 1 of 4

- [Intro to Discrete Math - Welcome to the Course!](https://www.youtube.com/watch?v=rdXw7Ps9vxc) — Dr. Trefor Bazett · 6 min
- [Intro to Sets \| Examples, Notation & Properties](https://www.youtube.com/watch?v=B1v2-nGXNzs) — Dr. Trefor Bazett · 7 min
- [Set-Roster vs Set-Builder notation](https://www.youtube.com/watch?v=aTlR03t1dTQ) — Dr. Trefor Bazett · 5 min
- [The Empty Set & Vacuous Truth](https://www.youtube.com/watch?v=GqvX4Fi0jbM) — Dr. Trefor Bazett · 4 min
- [Cartesian Product of Two Sets A x B](https://www.youtube.com/watch?v=ufjEv-5nmcA) — Dr. Trefor Bazett · 7 min
- [Relations between two sets \| Definition + First Examples](https://www.youtube.com/watch?v=0dzNlrNJYdc) — Dr. Trefor Bazett · 7 min
- [The intuitive idea of a function](https://www.youtube.com/watch?v=G8qvOZ9DE3c) — Dr. Trefor Bazett · 6 min
- [Formal Definition of a Function using the Cartesian Product](https://www.youtube.com/watch?v=-a5FaFp87N4) — Dr. Trefor Bazett · 6 min
- [Example: Is this relation a function?](https://www.youtube.com/watch?v=b_sxTCjruJE) — Dr. Trefor Bazett · 5 min
- [Intro to Logical Statements](https://www.youtube.com/watch?v=q2eyZZK-OIk) — Dr. Trefor Bazett · 6 min
- [Intro to Truth Tables \| Negation, Conjunction, and Disjunction](https://www.youtube.com/watch?v=7mulE-zramc) — Dr. Trefor Bazett · 6 min
- [Truth Table Example: ~p V ~q](https://www.youtube.com/watch?v=LNSfM86I8is) — Dr. Trefor Bazett · 3 min
- [Logical Equivalence of Two Statements](https://www.youtube.com/watch?v=U2zPxuj8mnI) — Dr. Trefor Bazett · 4 min
- [Tautologies and Contradictions](https://www.youtube.com/watch?v=Ji2vr-9duPI) — Dr. Trefor Bazett · 4 min
- [3 Ways to Show a Logical Equivalence \| Ex: DeMorgan's Laws](https://www.youtube.com/watch?v=93CxSLi89Ok) — Dr. Trefor Bazett · 5 min
- [Conditional Statements: if p then q](https://www.youtube.com/watch?v=F3544ZyO-eU) — Dr. Trefor Bazett · 7 min
- [Vacuously True Statements](https://www.youtube.com/watch?v=AQ0f4rsbsrQ) — Dr. Trefor Bazett · 2 min
- [Negating a Conditional Statement](https://www.youtube.com/watch?v=j7qVcc6X8g4) — Dr. Trefor Bazett · 3 min
- [Contrapositive of a Conditional Statement](https://www.youtube.com/watch?v=h83bzYAfgrM) — Dr. Trefor Bazett · 5 min
- [The converse and inverse of a conditional statement](https://www.youtube.com/watch?v=BNhp6LXncI0) — Dr. Trefor Bazett · 5 min
- [Biconditional Statements \| "if and only if"](https://www.youtube.com/watch?v=oHijygNdx_8) — Dr. Trefor Bazett · 3 min
- [Logical Arguments - Modus Ponens & Modus Tollens](https://www.youtube.com/watch?v=NTSZMdGlo4g) — Dr. Trefor Bazett · 9 min
- [Logical Argument Forms: Generalizations, Specialization, Contradiction](https://www.youtube.com/watch?v=pHWaxuyfK2s) — Dr. Trefor Bazett · 3 min
- [Analyzing an argument for validity](https://www.youtube.com/watch?v=ON7yAw6W9VY) — Dr. Trefor Bazett · 2 min
- [Predicates and their Truth Sets](https://www.youtube.com/watch?v=9MPA_LUmmoo) — Dr. Trefor Bazett · 6 min
- [Universal and Existential Quantifiers, ∀ "For All" and ∃ "There Exists"](https://www.youtube.com/watch?v=GJpezCUMOxA) — Dr. Trefor Bazett · 10 min
- [Negating Universal and Existential Quantifiers](https://www.youtube.com/watch?v=q1rKFGSiZE8) — Dr. Trefor Bazett · 8 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Sets, functions and logic: write the truth table and negation of 10 compound statements.

<a id="week-5"></a>

#### Week 5 · part 2 of 4

- [Negating Logical Statements with Multiple Quantifiers](https://www.youtube.com/watch?v=jLVKV5LJjaw) — Dr. Trefor Bazett · 9 min
- [Universal Conditionals P(x) implies Q(x)](https://www.youtube.com/watch?v=4XrfeNIGUKM) — Dr. Trefor Bazett · 3 min
- [Necessary and Sufficient Conditions](https://www.youtube.com/watch?v=KCMGWRoPuMY) — Dr. Trefor Bazett · 8 min
- [Formal Definitions in Math \| Ex: Even & Odd Integers](https://www.youtube.com/watch?v=dlKcfGu-WpI) — Dr. Trefor Bazett · 3 min
- [How to Prove Math Theorems \| 1st Ex: Even + Odd = Odd](https://www.youtube.com/watch?v=L74bnJWdHDo) — Dr. Trefor Bazett · 9 min
- [Step-By-Step Guide to Proofs \| Ex: product of two evens is even](https://www.youtube.com/watch?v=oqTg3D_jZWo) — Dr. Trefor Bazett · 19 min
- [Rational Numbers \| Definition + First Proof](https://www.youtube.com/watch?v=JL2DXGFO8S8) — Dr. Trefor Bazett · 7 min
- [Proving that divisibility is transitive](https://www.youtube.com/watch?v=F78_7Lv-7vM) — Dr. Trefor Bazett · 11 min
- [Disproving implications with Counterexamples](https://www.youtube.com/watch?v=TcfVpnRRAvk) — Dr. Trefor Bazett · 8 min
- [Proof by Division Into Cases](https://www.youtube.com/watch?v=2A-EaY78bwc) — Dr. Trefor Bazett · 6 min
- [Proof by Contradiction \| Method & First Example](https://www.youtube.com/watch?v=huGWXh4l1M0) — Dr. Trefor Bazett · 9 min
- [Proof by Contrapositive \| Method & First Example](https://www.youtube.com/watch?v=0YqZIHFmVzg) — Dr. Trefor Bazett · 4 min
- [Quotient-Remainder Theorem and Modular Arithmetic](https://www.youtube.com/watch?v=jCUOhbk1O_o) — Dr. Trefor Bazett · 10 min
- [Proof: There are infinitely many primes numbers](https://www.youtube.com/watch?v=inUkhh8-h-I) — Dr. Trefor Bazett · 7 min
- [Introduction to sequences](https://www.youtube.com/watch?v=VG9ft4_dK24) — Dr. Trefor Bazett · 6 min
- [The formal definition of a sequence.](https://www.youtube.com/watch?v=3kezO88rEvE) — Dr. Trefor Bazett · 4 min
- [The sum and product of finite sequences](https://www.youtube.com/watch?v=q7jHR9ar1Fo) — Dr. Trefor Bazett · 9 min
- [Intro to Mathematical Induction](https://www.youtube.com/watch?v=GdM_iA1Zek4) — Dr. Trefor Bazett · 12 min

*2 h 23 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Proofs: write 4 short proofs (direct, contrapositive, contradiction, cases). Learn modular arithmetic: it returns in error-correcting codes and hashing.

<a id="week-6"></a>

#### Week 6 · part 3 of 4

- [Induction Proofs Involving Inequalities.](https://www.youtube.com/watch?v=L5iCGi3dW-Y) — Dr. Trefor Bazett · 7 min
- [Strong Induction // Intro and Full Example](https://www.youtube.com/watch?v=rfA0h9udl7E) — Dr. Trefor Bazett · 10 min
- [Recursive Sequences](https://www.youtube.com/watch?v=0OcUAjOXmFc) — Dr. Trefor Bazett · 8 min
- [The Miraculous Fibonacci Sequence](https://www.youtube.com/watch?v=qmm9GPhA1MY) — Dr. Trefor Bazett · 6 min
- [Prove A is a subset of B with the ELEMENT METHOD](https://www.youtube.com/watch?v=3qzykhjtQzU) — Dr. Trefor Bazett · 7 min
- [Proving equalities of sets using the element method](https://www.youtube.com/watch?v=oSV4qwO_kNY) — Dr. Trefor Bazett · 3 min
- [The union of two sets](https://www.youtube.com/watch?v=EF3m9bSbtdI) — Dr. Trefor Bazett · 5 min
- [The Intersection of Two Sets](https://www.youtube.com/watch?v=zEvQTK17xzY) — Dr. Trefor Bazett · 6 min
- [Universes and Complements in Set Theory](https://www.youtube.com/watch?v=G4NLidjwbEA) — Dr. Trefor Bazett · 3 min
- [Using the Element Method to prove a Set Containment w/ Modus Tollens](https://www.youtube.com/watch?v=CKuV0WxNVUU) — Dr. Trefor Bazett · 4 min
- [Power Sets and the Cardinality of the Continuum](https://www.youtube.com/watch?v=-P1zMabaQi8) — Dr. Trefor Bazett · 15 min
- [Relations and their Inverses](https://www.youtube.com/watch?v=cQiyDUiIcOQ) — Dr. Trefor Bazett · 3 min
- [Reflexive, Symmetric, and Transitive Relations on a Set](https://www.youtube.com/watch?v=q0xN_N7l_Kw) — Dr. Trefor Bazett · 7 min
- [Equivalence Relations - Reflexive, Symmetric, and Transitive](https://www.youtube.com/watch?v=T6RUxvJR8i4) — Dr. Trefor Bazett · 5 min
- [You need to check EVERY spot for reflexivity, symmetry, and transitivity](https://www.youtube.com/watch?v=TctNssYMXJE) — Dr. Trefor Bazett · 4 min
- [Introduction to probability // Events, Sample Space, Formula, Independence](https://www.youtube.com/watch?v=4wV9xGJXFjg) — Dr. Trefor Bazett · 9 min
- [Example: Computing Probabilities using P(E)=N(E)/N(S)](https://www.youtube.com/watch?v=NBy1j5PZfjk) — Dr. Trefor Bazett · 2 min
- [What is the probability of guessing a 4 digit pin code?](https://www.youtube.com/watch?v=RQPLqE2EQe4) — Dr. Trefor Bazett · 6 min
- [Counting with Triple Intersections // Example & Formula](https://www.youtube.com/watch?v=41TcebW7-4c) — Dr. Trefor Bazett · 11 min
- [Permutations: How many ways to rearrange the letters in a word?](https://www.youtube.com/watch?v=a7X8N1h0yWg) — Dr. Trefor Bazett · 7 min
- [The summation rule for disjoint unions](https://www.youtube.com/watch?v=gLfpNYg9Hyk) — Dr. Trefor Bazett · 6 min
- [Counting formula for two intersecting sets: N(A union B)=N(A)+N(B)-N(A intersect B)](https://www.youtube.com/watch?v=U_kOuvs6zcw) — Dr. Trefor Bazett · 8 min
- [Combinations Formula: Counting the number of ways to choose r items from n items.](https://www.youtube.com/watch?v=6KYp4zjqT6s) — Dr. Trefor Bazett · 7 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Induction and recursion: prove the sum of the first n odd numbers is n²; prove an n-bit ripple adder is correct by induction on n.

<a id="week-7"></a>

#### Week 7 · part 4 of 4

- [How many ways are there to reorder the word MISSISSIPPI? // Choose Formula Example](https://www.youtube.com/watch?v=je6xyt2UZCw) — Dr. Trefor Bazett · 7 min
- [Counting and Probability Walkthrough](https://www.youtube.com/watch?v=LtgT1cuUkP8) — Dr. Trefor Bazett · 17 min
- [Intro to Conditional Probability](https://www.youtube.com/watch?v=ibINrxJLvlM) — Dr. Trefor Bazett · 6 min
- [Two Conditional Probability Examples (what's the difference???)](https://www.youtube.com/watch?v=OYT0AcuLXu8) — Dr. Trefor Bazett · 6 min
- [Conditional Probability With Tables \| Chance of an Orange M&M???](https://www.youtube.com/watch?v=nz-ADHZrYxk) — Dr. Trefor Bazett · 10 min
- [Bayes' Theorem - The Simplest Case](https://www.youtube.com/watch?v=XQoLVl31ZfQ) — Dr. Trefor Bazett · 6 min
- [Bayes' Theorem Example: Surprising False Positives](https://www.youtube.com/watch?v=HaYbxQC61pw) — Dr. Trefor Bazett · 13 min
- [Bayes' Theorem - Example: A disjoint union](https://www.youtube.com/watch?v=k6Dw0on6NtM) — Dr. Trefor Bazett · 9 min
- [IS CHESS A GAME OF CHANCE? Classical vs Frequentist vs Bayesian Probability](https://www.youtube.com/watch?v=dejy4PPCFHY) — Dr. Trefor Bazett · 13 min
- [Intro to Markov Chains & Transition Diagrams](https://www.youtube.com/watch?v=rHdX3ANxofs) — Dr. Trefor Bazett · 11 min
- [Markov Chains & Transition Matrices](https://www.youtube.com/watch?v=1GKtfgwf3ig) — Dr. Trefor Bazett · 7 min
- [Intro to Linear Programming](https://www.youtube.com/watch?v=K7TL5NMlKIk) — Dr. Trefor Bazett · 14 min
- [Intro to Graph Theory \| Definitions & Ex: 7 Bridges of Konigsberg](https://www.youtube.com/watch?v=C7YrMRdLkqo) — Dr. Trefor Bazett · 6 min
- [Properties in Graph Theory: Complete, Connected, Subgraph, Induced Subgraph](https://www.youtube.com/watch?v=gC0RNpD2P1Y) — Dr. Trefor Bazett · 4 min
- [Degree of Vertices \| Definition, Theorem & Example \| Graph Theory](https://www.youtube.com/watch?v=WTNBNSUhSTY) — Dr. Trefor Bazett · 5 min
- [Euler Paths & the 7 Bridges of Konigsberg \| Graph Theory](https://www.youtube.com/watch?v=dSK5jTEe-AM) — Dr. Trefor Bazett · 6 min
- [The End of Discrete Math - Congrats! Some final thoughts...](https://www.youtube.com/watch?v=L_n6zn_CRrU) — Dr. Trefor Bazett · 4 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Counting, probability and graphs: compute the chance of at least one bit flip in 64 bits when p = 10⁻⁶ per bit. Graphs come back in placement and routing.

<a id="phase-n2t"></a>

## Nand2Tetris

*Course 1 · Beginner · weeks 8–38 (31 weeks)*

**Deliverable:** A complete 16-bit Hack computer built from NAND gates, plus its assembler, VM translator, compiler and OS.

Lectures by Noam Nisan and Shimon Schocken. Watch each unit, then build the matching project in the free Nand2Tetris tools. The project is the real learning: most of each week goes there.

### Part I · Boolean logic & gates (Project 1) — weeks 8–9

- [Nand2Tetris software & project files](https://www.nand2tetris.org/software)
- [Official course page (book chapters, projects)](https://www.nand2tetris.org/course)
- [Part I playlist on YouTube](https://www.youtube.com/playlist?list=PLrDd_kMiAuNmSb-CKWQqq9oBFN_KNMTaI)
- [Official lectures on Coursera — Part I](https://www.coursera.org/learn/build-a-computer)

<a id="week-8"></a>

#### Week 8 · part 1 of 2

- [Unit 0.0 - Introduction](https://www.youtube.com/watch?v=LqirVc5SlW0) — Nand2Tetris Part I · 2 min
- [Unit 0.1 - The Road Ahead](https://www.youtube.com/watch?v=RG4IXfTMGSM) — Nand2Tetris Part I · 11 min
- [Unit 0.2 - From Nand to Hack](https://www.youtube.com/watch?v=t7XYsKogTME) — Nand2Tetris Part I · 8 min
- [Unit 0.3 - From Hack to Tetris](https://www.youtube.com/watch?v=ge2jPjocaxU) — Nand2Tetris Part I · 3 min
- [Unit 0.4 - Project 0 Overview](https://www.youtube.com/watch?v=xUFpmKa7f7Y) — Nand2Tetris Part I · 3 min
- [Unit 1.1 - Boolean Logic](https://www.youtube.com/watch?v=Noi-lpSSEcE) — Nand2Tetris Part I · 12 min
- [Unit 1.2 - Boolean Functions](https://www.youtube.com/watch?v=B69XKPdwDMI) — Nand2Tetris Part I · 10 min
- [Unit 1.3 - Logic Gates](https://www.youtube.com/watch?v=TSGrkNj_OqQ) — Nand2Tetris Part I · 10 min
- [Introduction to Multiplexers \| MUX Basic](https://www.youtube.com/watch?v=FKvnmxte98A) — Neso Academy · 12 min
- [Implementation of Boolean Function using Multiplexers](https://www.youtube.com/watch?v=vOFeSu6Zr94) — Neso Academy · 9 min

*1 h 20 min of video this week (≈ 1 h 4 min at 1.25×)*

- **Do:** Install the Nand2Tetris software (Java) and run the Hardware Simulator. Before coding the Mux, write its truth table and draw a 4:1 mux built from three 2:1 muxes. Start Project 1: Not, And, Or, Xor, Mux, DMux.

<a id="week-9"></a>

#### Week 9 · part 2 of 2

- [Unit 1.4 - Hardware Description Language](https://www.youtube.com/watch?v=rg0FIjUf2OE) — Nand2Tetris Part I · 18 min
- [Unit 1.5 - Hardware Simulation](https://www.youtube.com/watch?v=q0mQ-A1WXmM) — Nand2Tetris Part I · 34 min
- [Unit 1.6 - Multi Bit Buses](https://www.youtube.com/watch?v=7I9bGG9_BEU) — Nand2Tetris Part I · 9 min
- [Unit 1.7 - Project 1 Overview](https://www.youtube.com/watch?v=OZlvyGaRmQQ) — Nand2Tetris Part I · 25 min
- [Unit 1.8 - Perspectives](https://www.youtube.com/watch?v=aTU8ViDlQN0) — Nand2Tetris Part I · 10 min

*1 h 36 min of video this week (≈ 1 h 17 min at 1.25×)*

- **Do:** Finish Project 1: the 16-bit and multi-way chips (Not16, And16, Or16, Mux16, Or8Way, Mux4Way16, Mux8Way16, DMux4Way, DMux8Way). All tests pass.

### Part I · Boolean arithmetic & the ALU (Project 2) — weeks 10–11

<a id="week-10"></a>

#### Week 10 · part 1 of 2

- [Unit 2.1 - Binary Numbers](https://www.youtube.com/watch?v=kmYQYTqBmEU) — Nand2Tetris Part I · 8 min
- [Unit 2.2 - Binary Addition](https://www.youtube.com/watch?v=SZhokNJETWY) — Nand2Tetris Part I · 12 min
- [Half Adder](https://www.youtube.com/watch?v=aLUY-s7LSns) — Neso Academy · 5 min
- [Full Adder](https://www.youtube.com/watch?v=RK3P9L2ZXk4) — Neso Academy · 14 min
- [Full Adder using Half Adder](https://www.youtube.com/watch?v=Z_DYRgtAXfw) — Neso Academy · 7 min
- [4 Bit Parallel Adder using Full Adders](https://www.youtube.com/watch?v=NO7Gt8IDSGA) — Neso Academy · 10 min

*57 min of video this week (≈ 45 min at 1.25×)*

- **Do:** Project 2: HalfAdder, FullAdder, Add16, Inc16.

<a id="week-11"></a>

#### Week 11 · part 2 of 2

- [Unit 2.3 - Negative Numbers](https://www.youtube.com/watch?v=m80TRjRTn9s) — Nand2Tetris Part I · 11 min
- [Lecture 17.3 - Combinational Logic Blocks: Adder/Subtractor](https://www.youtube.com/watch?v=NkgFywLV65U) — UC Berkeley · CS61C · 21 min
- [Unit 2.4 - Arithmetic Logic Unit](https://www.youtube.com/watch?v=PEs855FNCOw) — Nand2Tetris Part I · 17 min
- [Unit 2.5 - Project 2 Overview](https://www.youtube.com/watch?v=xtcJMxlEFek) — Nand2Tetris Part I · 8 min
- [Unit 2.6 - Perspectives](https://www.youtube.com/watch?v=OBCWuMM7ZHc) — Nand2Tetris Part I · 11 min

*1 h 7 min of video this week (≈ 54 min at 1.25×)*

- **Do:** Project 2: the Hack ALU. Explain to yourself how the six control bits produce all 18 functions.

### Part I · Memory (Project 3) — weeks 12–13

<a id="week-12"></a>

#### Week 12 · part 1 of 2

- [Unit 3.1 - Sequential Logic](https://www.youtube.com/watch?v=CDjQlw8bRU8) — Nand2Tetris Part I · 10 min
- [Unit 3.2 - Flip Flops](https://www.youtube.com/watch?v=lFf5RjTPwC8) — Nand2Tetris Part I · 16 min
- [Unit 3.3 - Memory Units](https://www.youtube.com/watch?v=YmBIJ-4Mzv4) — Nand2Tetris Part I · 26 min
- [Semiconductor Memories: ROM Explained \| Types of ROM \| Applications of ROM](https://www.youtube.com/watch?v=1GREaNW21XM) — ALL ABOUT ELECTRONICS · 14 min

*1 h 5 min of video this week (≈ 52 min at 1.25×)*

- **Do:** Project 3a: Bit, Register, RAM8, RAM64.

<a id="week-13"></a>

#### Week 13 · part 2 of 2

- [Using an EEPROM to replace combinational logic](https://www.youtube.com/watch?v=BA12Z7gQ4P0) — Ben Eater · 25 min
- [Unit 3.4 - Counters](https://www.youtube.com/watch?v=AEh0F2CXWHs) — Nand2Tetris Part I · 10 min
- [Unit 3.5 - Project 3 Overview](https://www.youtube.com/watch?v=u2O_9sZInU4) — Nand2Tetris Part I · 11 min
- [Unit 3.6 - Perspectives](https://www.youtube.com/watch?v=WfLidRS4v7M) — Nand2Tetris Part I · 12 min

*58 min of video this week (≈ 47 min at 1.25×)*

- **Do:** Project 3b: RAM512, RAM4K, RAM16K and the program counter (PC).
- **Do:** RAM vs ROM: explain in two lines why the Hack computer keeps its program in ROM and its data in RAM, and how a ROM can stand in for any truth table.

### Part I · Machine language (Project 4) — weeks 14–15

<a id="week-14"></a>

#### Week 14 · part 1 of 2

- [Unit 4.1 - Machine Languages: Overview](https://www.youtube.com/watch?v=UzezuWXRRCw) — Nand2Tetris Part I · 12 min
- [Unit 4.2 - Machine Languages: Elements](https://www.youtube.com/watch?v=lETzuvVlZsA) — Nand2Tetris Part I · 17 min
- [Unit 4.3 - The Hack Computer and Machine Language](https://www.youtube.com/watch?v=UNwWc3GZcA4) — Nand2Tetris Part I · 16 min
- [Unit 4.4 - Hack Language Specification](https://www.youtube.com/watch?v=Iw97932rzqU) — Nand2Tetris Part I · 10 min
- [Unit 4.5 - Input/Output](https://www.youtube.com/watch?v=gTOFd80QfBU) — Nand2Tetris Part I · 27 min

*1 h 22 min of video this week (≈ 1 h 5 min at 1.25×)*

- **Do:** Write Mult.asm in Hack assembly and test it in the CPU Emulator.

<a id="week-15"></a>

#### Week 15 · part 2 of 2

- [Unit 4.6 - Hack Programming Part 1](https://www.youtube.com/watch?v=fIxCy5XPuIc) — Nand2Tetris Part I · 25 min
- [Unit 4.7 - Hack Programming Part 2](https://www.youtube.com/watch?v=2pvN0Rtcv0g) — Nand2Tetris Part I · 21 min
- [Unit 4.8 - Hack Programming Part 3](https://www.youtube.com/watch?v=j3pBYtFP2y8) — Nand2Tetris Part I · 32 min
- [Unit 4.9 - Project 4 Overview](https://www.youtube.com/watch?v=-n3eqsVZN3E) — Nand2Tetris Part I · 19 min
- [Unit 4.10 - Perspectives](https://www.youtube.com/watch?v=xIeaQSYAFqg) — Nand2Tetris Part I · 8 min

*1 h 45 min of video this week (≈ 1 h 24 min at 1.25×)*

- **Do:** Write Fill.asm (blacken the screen while a key is held). Notice how memory-mapped I/O works: you will meet it again in SoC design.

### Part I · Computer architecture (Project 5) — weeks 16–17

<a id="week-16"></a>

#### Week 16 · part 1 of 2

- [Unit 5.1 - Von Neumann Architecture](https://www.youtube.com/watch?v=S_QLGkKVSRc) — Nand2Tetris Part I · 9 min
- [Unit 5.2 - The Fetch-Execute Cycle](https://www.youtube.com/watch?v=5dsLdVGi6hc) — Nand2Tetris Part I · 8 min
- [Unit 5.3 - Central Processing Unit](https://www.youtube.com/watch?v=OXK_vzk7cUU) — Nand2Tetris Part I · 27 min

*45 min of video this week (≈ 36 min at 1.25×)*

- **Do:** Project 5: Memory chip (RAM16K + Screen + Keyboard mapped into one address space).

<a id="week-17"></a>

#### Week 17 · part 2 of 2

- [Unit 5.4 - The Hack Computer](https://www.youtube.com/watch?v=1_TEVI0YpI0) — Nand2Tetris Part I · 28 min
- [Unit 5.5 - Project 5 Overview](https://www.youtube.com/watch?v=wMxgU7RmETA) — Nand2Tetris Part I · 13 min
- [Unit 5.6 - Perspectives](https://www.youtube.com/watch?v=CgdemLAIoKU) — Nand2Tetris Part I · 9 min

*50 min of video this week (≈ 40 min at 1.25×)*

- **Do:** Project 5: the CPU and the full Computer. Run Pong. You now own a working 16-bit computer.

### Part I · The assembler (Project 6) — weeks 18–20

<a id="week-18"></a>

#### Week 18 · part 1 of 3

- [Unit 6.1 - Assembly Languages and Assemblers](https://www.youtube.com/watch?v=9Sq94l9fYqw) — Nand2Tetris Part I · 15 min
- [Unit 6.2 - The Hack Assembly Language](https://www.youtube.com/watch?v=bGxkS4f5i9s) — Nand2Tetris Part I · 9 min
- [Unit 6.3 - The Assembly Process: Handling Instructions](https://www.youtube.com/watch?v=bR8U3VanGhk) — Nand2Tetris Part I · 11 min

*36 min of video this week (≈ 29 min at 1.25×)*

- **Do:** Project 6: write an assembler in Python or C — parser and code tables, symbol-less programs first.

<a id="week-19"></a>

#### Week 19 · part 2 of 3

- [Unit 6.4 - The Assembly Process: Handling Symbols](https://www.youtube.com/watch?v=45aSOhfYnO4) — Nand2Tetris Part I · 20 min
- [Unit 6.5 - Developing a Hack Assembler](https://www.youtube.com/watch?v=zESrb0-u8oo) — Nand2Tetris Part I · 14 min

*34 min of video this week (≈ 27 min at 1.25×)*

- **Do:** Add the symbol table (labels and variables).

<a id="week-20"></a>

#### Week 20 · part 3 of 3

- [Unit 6.6A - Project 6 Overview: Programming Option](https://www.youtube.com/watch?v=0y8JPx0ZakY) — Nand2Tetris Part I · 32 min
- [Unit 6.6B - Project 6 Overview: Without Programming](https://www.youtube.com/watch?v=7gDDvRpFOlI) — Nand2Tetris Part I · 9 min
- [Unit 6.7 - Perspectives](https://www.youtube.com/watch?v=iGmTcY5gQxc) — Nand2Tetris Part I · 11 min

*53 min of video this week (≈ 42 min at 1.25×)*

- **Do:** Translate Pong.asm and compare with the supplied assembler. Part I done.

### Part II · Virtual machine I: stack arithmetic (Project 7) — weeks 21–23

- [Part II playlist on YouTube](https://www.youtube.com/playlist?list=PLrDd_kMiAuNmllp9vuPqCuttC1XL9VyVh)
- [Official lectures on Coursera — Part II](https://www.coursera.org/learn/nand2tetris2)

<a id="week-21"></a>

#### Week 21 · part 1 of 3

- [Unit 1.0 - The Road Ahead](https://www.youtube.com/watch?v=KBTg0ju4rxM) — Nand2Tetris Part II · 22 min
- [Unit 1.1 - Program Compilation Preview](https://www.youtube.com/watch?v=E28KczysecE) — Nand2Tetris Part II · 13 min
- [Unit 1.2 - VM Abstraction - The Stack](https://www.youtube.com/watch?v=zldqSN7YfY8) — Nand2Tetris Part II · 16 min
- [Unit 1.3 - VM Abstraction - Memory Segments](https://www.youtube.com/watch?v=HKpLKqIMf5g) — Nand2Tetris Part II · 10 min

*1 h of video this week (≈ 48 min at 1.25×)*

- **Do:** Read the VM spec. Translate push/pop constant and add by hand into Hack assembly.

<a id="week-22"></a>

#### Week 22 · part 2 of 3

- [Unit 1.4 - VM Implementation - The Stack](https://www.youtube.com/watch?v=Iq9KA6qRqXo) — Nand2Tetris Part II · 17 min
- [Unit 1.5 - VM Implementation - Memory Segments](https://www.youtube.com/watch?v=GE8X15K7ReI) — Nand2Tetris Part II · 27 min
- [Unit 1.6 - The VM Emulator](https://www.youtube.com/watch?v=I2-AQweprWQ) — Nand2Tetris Part II · 23 min

*1 h 7 min of video this week (≈ 54 min at 1.25×)*

- **Do:** Project 7: arithmetic/logical commands in your VM translator.

<a id="week-23"></a>

#### Week 23 · part 3 of 3

- [Unit 1.7 - The VM Implementation on the Hack Platform](https://www.youtube.com/watch?v=LeJsvUUOuOQ) — Nand2Tetris Part II · 9 min
- [Unit 1.9 - Project 7 - Building the VM Translator Part 1](https://www.youtube.com/watch?v=-ah0p72Kbz8) — Nand2Tetris Part II · 23 min
- [Unit 1.10 - Perspective](https://www.youtube.com/watch?v=j0qDp2iq3LA) — Nand2Tetris Part II · 17 min
- [Unit 1.8 - The VM Translator - Proposed Implementation](https://www.youtube.com/watch?v=Z-D0swtp64g) — Nand2Tetris Part II · 12 min

*1 h 2 min of video this week (≈ 50 min at 1.25×)*

- **Do:** Project 7: memory segments (local, argument, this, that, pointer, temp, static). All tests pass.

### Part II · Virtual machine II: program control (Project 8) — weeks 24–26

<a id="week-24"></a>

#### Week 24 · part 1 of 3

- [Unit 2.1 - Program Control](https://www.youtube.com/watch?v=UhC20aAl8IM) — Nand2Tetris Part II · 10 min
- [Unit 2.2 - Branching](https://www.youtube.com/watch?v=0fWjbGza6TI) — Nand2Tetris Part II · 9 min
- [Unit 2.3 - Functions - Abstraction](https://www.youtube.com/watch?v=mhTLP4iQqrs) — Nand2Tetris Part II · 22 min
- [Unit 2.4 - Function Call and Return - Implementation Preview](https://www.youtube.com/watch?v=IjWMYSVSi9Q) — Nand2Tetris Part II · 24 min

*1 h 5 min of video this week (≈ 52 min at 1.25×)*

- **Do:** Project 8: label, goto, if-goto.

<a id="week-25"></a>

#### Week 25 · part 2 of 3

- [Unit 2.5 - Function Call and Return - Runtime Simulation](https://www.youtube.com/watch?v=5eka-MrsxS0) — Nand2Tetris Part II · 17 min
- [Unit 2.6 - Function Call and Return - Implementation](https://www.youtube.com/watch?v=5gPSmDwdKSU) — Nand2Tetris Part II · 25 min
- [Unit 2.7 - VM Implementation on the Hack Platform](https://www.youtube.com/watch?v=RcjpvXfeugE) — Nand2Tetris Part II · 11 min

*53 min of video this week (≈ 42 min at 1.25×)*

- **Do:** Project 8: function, call and return — draw the stack frame on paper first.

<a id="week-26"></a>

#### Week 26 · part 3 of 3

- [Unit 2.8 - VM Translator - Proposed Implementation](https://www.youtube.com/watch?v=P6YcKvpi8CE) — Nand2Tetris Part II · 10 min
- [Unit 2.9 - Project 8 - Building the VM Translator Part 2](https://www.youtube.com/watch?v=J9AwAgPME5Q) — Nand2Tetris Part II · 27 min
- [Unit 2.10 - Perspective](https://www.youtube.com/watch?v=HoLgUZyLPEg) — Nand2Tetris Part II · 12 min

*49 min of video this week (≈ 39 min at 1.25×)*

- **Do:** Project 8: bootstrap code and multi-file programs (FibonacciElement, StaticsTest).

### Part II · High-level language: Jack (Project 9) — weeks 27–28

<a id="week-27"></a>

#### Week 27 · part 1 of 2

- [Unit 3.1 - The Jack Language in a Nutshell](https://www.youtube.com/watch?v=YKkG97oqpxw) — Nand2Tetris Part II · 11 min
- [Unit 3.2 - Object Based Programming](https://www.youtube.com/watch?v=0LYovergElE) — Nand2Tetris Part II · 21 min
- [Unit 3.3 - List Processing](https://www.youtube.com/watch?v=NrWxzQxiFHI) — Nand2Tetris Part II · 22 min
- [Unit 3.4 - Jack Language Specification - Syntax](https://www.youtube.com/watch?v=odFE_1uCKc8) — Nand2Tetris Part II · 5 min
- [Unit 3.5 - Jack Language Specification - Data Types](https://www.youtube.com/watch?v=ewGTC_V1Qfo) — Nand2Tetris Part II · 9 min
- [Unit 3.6 - Jack Language Specification - Classes](https://www.youtube.com/watch?v=1zR4hIrnEUg) — Nand2Tetris Part II · 15 min

*1 h 23 min of video this week (≈ 1 h 7 min at 1.25×)*

- **Do:** Learn Jack; run the sample programs.

<a id="week-28"></a>

#### Week 28 · part 2 of 2

- [Unit 3.7 - Jack Language Specification - Methods](https://www.youtube.com/watch?v=ul283ijUjHM) — Nand2Tetris Part II · 19 min
- [Unit 3.8 - Developing Apps Using the Jack Language and OS](https://www.youtube.com/watch?v=J93KxfdRQzU) — Nand2Tetris Part II · 19 min
- [Unit 3.9 - A Sample Jack App - Square Dance](https://www.youtube.com/watch?v=O35jFp6Oe9I) — Nand2Tetris Part II · 25 min
- [Unit 3.10 - Graphics Optimization](https://www.youtube.com/watch?v=7Z1QoahPrBg) — Nand2Tetris Part II · 22 min
- [Unit 3.11 - Perspective](https://www.youtube.com/watch?v=YuNWwK7TRuQ) — Nand2Tetris Part II · 12 min

*1 h 35 min of video this week (≈ 1 h 16 min at 1.25×)*

- **Do:** Project 9: write your own small Jack program or game.

### Part II · Compiler I: syntax analysis (Project 10) — weeks 29–31

<a id="week-29"></a>

#### Week 29 · part 1 of 3

- [Unit 4.1 - Syntax Analysis](https://www.youtube.com/watch?v=S-6pdViiezU) — Nand2Tetris Part II · 7 min
- [Unit 4.2 - Lexical Analysis](https://www.youtube.com/watch?v=8MVWOBF-7Mg) — Nand2Tetris Part II · 9 min
- [Unit 4.3 - Grammars](https://www.youtube.com/watch?v=d74ZTSHfK5Y) — Nand2Tetris Part II · 15 min
- [Unit 4.4 - Parse Trees](https://www.youtube.com/watch?v=OmAUAmEVadI) — Nand2Tetris Part II · 7 min

*38 min of video this week (≈ 30 min at 1.25×)*

- **Do:** Project 10: the tokenizer.

<a id="week-30"></a>

#### Week 30 · part 2 of 3

- [Unit 4.5 - Parse Logic](https://www.youtube.com/watch?v=gHXMXzNhpVc) — Nand2Tetris Part II · 20 min
- [Unit 4.6 - The Jack Grammar](https://www.youtube.com/watch?v=k_SkdUALb2E) — Nand2Tetris Part II · 14 min
- [Unit 4.7 - The Jack Analyzer](https://www.youtube.com/watch?v=8YBhNJQTtQs) — Nand2Tetris Part II · 11 min

*44 min of video this week (≈ 35 min at 1.25×)*

- **Do:** Project 10: recursive-descent parser for statements and expressions.

<a id="week-31"></a>

#### Week 31 · part 3 of 3

- [Unit 4.8 - The Jack Analyzer - Proposed Implementation](https://www.youtube.com/watch?v=bDOwnb-sb8w) — Nand2Tetris Part II · 20 min
- [Unit 4.9 - The Jack Analyzer - Project 10 - Building a Syntax Analyzer](https://www.youtube.com/watch?v=KgzpIIAvPpk) — Nand2Tetris Part II · 16 min
- [Unit 4.10 - Perspective](https://www.youtube.com/watch?v=QM-4Z16Yus4) — Nand2Tetris Part II · 13 min

*49 min of video this week (≈ 39 min at 1.25×)*

- **Do:** Project 10: full parse-tree XML output that matches the compare files.

### Part II · Compiler II: code generation (Project 11) — weeks 32–35

<a id="week-32"></a>

#### Week 32 · part 1 of 4

- [Unit 5.1 - Code Generation](https://www.youtube.com/watch?v=X0NWLeitY80) — Nand2Tetris Part II · 12 min
- [Unit 5.2 - Handling Variables](https://www.youtube.com/watch?v=eU2ZrJQI5vE) — Nand2Tetris Part II · 20 min
- [Unit 5.3 - Handling Expressions](https://www.youtube.com/watch?v=s7Vz8YtLZdY) — Nand2Tetris Part II · 23 min

*54 min of video this week (≈ 44 min at 1.25×)*

- **Do:** Project 11: symbol tables and VM writer.

<a id="week-33"></a>

#### Week 33 · part 2 of 4

- [Unit 5.4 - Handling Flow Control](https://www.youtube.com/watch?v=yO3_wv8dNxY) — Nand2Tetris Part II · 16 min
- [Unit 5.5 - Handling Objects - Low-Level Aspects](https://www.youtube.com/watch?v=CaHPwqCyHlA) — Nand2Tetris Part II · 14 min
- [Unit 5.6 - Handling Objects - Construction](https://www.youtube.com/watch?v=AefEoEqnZLw) — Nand2Tetris Part II · 20 min

*50 min of video this week (≈ 40 min at 1.25×)*

- **Do:** Project 11: compile expressions and statements (Seven, ConvertToBin).

<a id="week-34"></a>

#### Week 34 · part 3 of 4

- [Unit 5.7 - Handling Objects - Manipulation](https://www.youtube.com/watch?v=ICvMffaFRwU) — Nand2Tetris Part II · 21 min
- [Unit 5.8 - Handling Arrays](https://www.youtube.com/watch?v=hMOu4_2VyUk) — Nand2Tetris Part II · 23 min
- [Unit 5.9 - Standard Mapping Over the Virtual Machine](https://www.youtube.com/watch?v=_PZBT4lU2tI) — Nand2Tetris Part II · 19 min

*1 h 3 min of video this week (≈ 50 min at 1.25×)*

- **Do:** Project 11: compile objects and arrays (Square, Average).

<a id="week-35"></a>

#### Week 35 · part 4 of 4

- [Unit 5.10 - Completing the Compiler - Proposed Implementation](https://www.youtube.com/watch?v=mbSmhACFqr0) — Nand2Tetris Part II · 17 min
- [Unit 5.11 - Project 11](https://www.youtube.com/watch?v=SAVh9tDBAPc) — Nand2Tetris Part II · 29 min
- [Unit 5.12 - Perspective](https://www.youtube.com/watch?v=NP1LyrNKzMg) — Nand2Tetris Part II · 10 min

*56 min of video this week (≈ 45 min at 1.25×)*

- **Do:** Project 11: compile Pong and ComplexArrays. You have written a compiler.

### Part II · Operating system (Project 12) — weeks 36–38

<a id="week-36"></a>

#### Week 36 · part 1 of 3

- [Unit 6.1 - Operating System](https://www.youtube.com/watch?v=IC7f-lEhfes) — Nand2Tetris Part II · 15 min
- [Unit 6.2 - Efficiency Matters](https://www.youtube.com/watch?v=7lWjTKWK8D8) — Nand2Tetris Part II · 18 min
- [Unit 6.3 - Mathematical Operations](https://www.youtube.com/watch?v=7fkEpfthJxg) — Nand2Tetris Part II · 21 min
- [Unit 6.4 - Memory Access](https://www.youtube.com/watch?v=hX88V_Xy3SE) — Nand2Tetris Part II · 13 min

*1 h 7 min of video this week (≈ 54 min at 1.25×)*

- **Do:** Project 12: Math (multiply, divide, sqrt) and Memory (heap allocation).

<a id="week-37"></a>

#### Week 37 · part 2 of 3

- [Unit 6.5 - Heap Management](https://www.youtube.com/watch?v=E961cpQMYKA) — Nand2Tetris Part II · 31 min
- [Unit 6.6 - Graphics](https://www.youtube.com/watch?v=lr2VJNpM4ro) — Nand2Tetris Part II · 15 min
- [Unit 6.7 - Line Drawing](https://www.youtube.com/watch?v=kl2wRmD1Dwc) — Nand2Tetris Part II · 25 min
- [Unit 6.8 - Handling Textual Output](https://www.youtube.com/watch?v=xJxsQgzSpaE) — Nand2Tetris Part II · 19 min

*1 h 30 min of video this week (≈ 1 h 12 min at 1.25×)*

- **Do:** Project 12: String, Array, Output, Screen, Keyboard.

<a id="week-38"></a>

#### Week 38 · part 3 of 3

- [Unit 6.9 - Input](https://www.youtube.com/watch?v=QTh7z6tX4ME) — Nand2Tetris Part II · 17 min
- [Unit 6.10 - String Processing](https://www.youtube.com/watch?v=U8YQke5WJOE) — Nand2Tetris Part II · 18 min
- [Unit 6.11 - Array Processing](https://www.youtube.com/watch?v=nYC11ayrD54) — Nand2Tetris Part II · 6 min
- [Unit 6.12 - The Sys Class](https://www.youtube.com/watch?v=jCckAI0-shI) — Nand2Tetris Part II · 13 min
- [Unit 6.13 - Project 12 - Building the OS](https://www.youtube.com/watch?v=SqPk51suWEk) — Nand2Tetris Part II · 12 min
- [Unit 6.14 - Perspectives](https://www.youtube.com/watch?v=t1tyx27dDHk) — Nand2Tetris Part II · 8 min
- [Unit 7.1 - More Fun To Go](https://www.youtube.com/watch?v=Sbw2UuIaohI) — Nand2Tetris Part II · 10 min
- [Unit 7.2 - More Fun To Go](https://www.youtube.com/watch?v=jFW4EstOB8g) — Nand2Tetris Part II · 9 min
- [Unit 7.3 - More Fun To Go](https://www.youtube.com/watch?v=1ZmHE0Alfvs) — Nand2Tetris Part II · 8 min
- [Unit 7.4 - More Fun To Go](https://www.youtube.com/watch?v=xDVeVTCEEIo) — Nand2Tetris Part II · 5 min

*1 h 44 min of video this week (≈ 1 h 23 min at 1.25×)*

- **Do:** Project 12: Sys. Run your programs on your own OS. Deliverable: complete 16-bit computer and software stack.

<a id="phase-eth"></a>

## ETH Zürich: digital design & computer architecture

*Course 2 · Foundational architecture · weeks 39–58 (20 weeks)*

**Deliverable:** You can explain how a modern out-of-order, superscalar processor with caches and branch prediction works.

Prof. Onur Mutlu’s Spring 2025 course. Lectures run about 1 h 50 min, so most are split across two weeks; start each part with the link time shown. Watch at 1.25–1.5× and solve the course homework.

### Digital design & computer architecture (DDCA) — weeks 39–56

_The Problem Solving sessions (L26–L31 in the playlist) are optional exam practice._

- [Course page with slides, homework and past exams](https://safari.ethz.ch/digitaltechnik/spring2025/)
- [Full lecture playlist](https://www.youtube.com/playlist?list=PL5Q2soXY2Zi9Eo29LMgKVcaydS7V1zZW3)

<a id="week-39"></a>

#### Week 39 · part 1 of 18

- [L1: Intro: Fundamentals, Transistors, Gates](https://www.youtube.com/watch?v=ubhxKNlOlRg) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 44 min
- [L2: Combinational Logic](https://www.youtube.com/watch?v=U-4jmbm8inw) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 51 min · watch 0:00 → 51:00

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-40"></a>

#### Week 40 · part 2 of 18

- [L2: Combinational Logic](https://www.youtube.com/watch?v=U-4jmbm8inw&t=3060s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 57 min · watch 51:00 → 1:48:07
- [L3: Sequential Logic](https://www.youtube.com/watch?v=smHJ1W7S-2Q) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 48 min

*2 h 45 min of video this week (≈ 2 h 12 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Draw a timing diagram of a D latch versus a D flip-flop for the same input.

<a id="week-41"></a>

#### Week 41 · part 3 of 18

- [L4: Sequential Logic II, Labs, Verilog](https://www.youtube.com/watch?v=MHlj1bARKPw) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 34 min
- [L5: HDL, Verilog II, Timing & Verification](https://www.youtube.com/watch?v=3Sqt0GIFPbc) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 1 min · watch 0:00 → 1:01:00

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-42"></a>

#### Week 42 · part 4 of 18

- [L5: HDL, Verilog II, Timing & Verification](https://www.youtube.com/watch?v=3Sqt0GIFPbc&t=3660s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 47 min · watch 1:01:00 → 1:48:15
- [L6: Timing & Verification II](https://www.youtube.com/watch?v=DBsDuQwpPsI) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 50 min

*2 h 37 min of video this week (≈ 2 h 6 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Write one combinational and one sequential module in Verilog (a preview of Course 3).
- **Do:** Compute the maximum clock frequency of a small circuit from its setup time and propagation delays.

<a id="week-43"></a>

#### Week 43 · part 5 of 18

- [L7: Von Neumann Model & Instruction Set Architectures](https://www.youtube.com/watch?v=T0Ka9QG9t-o) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 51 min
- [L8: Instruction Set Architectures II](https://www.youtube.com/watch?v=o2YvlUCv9d4) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 45 min · watch 0:00 → 45:00

*2 h 36 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-44"></a>

#### Week 44 · part 6 of 18

- [L8: Instruction Set Architectures II](https://www.youtube.com/watch?v=o2YvlUCv9d4&t=2700s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 3 min · watch 45:00 → 1:47:52
- [RISC vs CISC - Is it Still a Thing?](https://www.youtube.com/watch?v=g16wZWKcao4) — Gary Explains · 11 min
- [L9: ISA and Microarchitecture](https://www.youtube.com/watch?v=l8KpCtprJpc) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 21 min · watch 0:00 → 1:21:00

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** RISC vs CISC: list four differences, then compare one x86 add-to-memory instruction with the RISC-V load/add/store sequence that does the same job.

<a id="week-45"></a>

#### Week 45 · part 7 of 18

- [L9: ISA and Microarchitecture](https://www.youtube.com/watch?v=l8KpCtprJpc&t=4860s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 27 min · watch 1:21:00 → 1:47:54
- [L9c: Assembly Programming](https://www.youtube.com/watch?v=DTAnkPmnhIQ) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 40 min
- [L10: Microarchitecture Fundamentals and Design II](https://www.youtube.com/watch?v=DbnRJRfKhM4) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 28 min · watch 0:00 → 1:28:00

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Write a short assembly program (loop summing an array) and trace it by hand.

<a id="week-46"></a>

#### Week 46 · part 8 of 18

- [L10: Microarchitecture Fundamentals and Design II](https://www.youtube.com/watch?v=DbnRJRfKhM4&t=5280s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 20 min · watch 1:28:00 → 1:47:35
- [L11: Multi-Cycle and Pipelined Processor Design](https://www.youtube.com/watch?v=7EiYH010rf4) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 48 min

*2 h 8 min of video this week (≈ 1 h 42 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Draw the multi-cycle datapath and its control state machine from memory.

<a id="week-47"></a>

#### Week 47 · part 9 of 18

- [L12: Pipelined Processor Design II](https://www.youtube.com/watch?v=EkLmDhThlQc) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 48 min
- [L13: Precise Exceptions](https://www.youtube.com/watch?v=ECp41bY0SMg) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 50 min · watch 0:00 → 50:00

*2 h 38 min of video this week (≈ 2 h 7 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-48"></a>

#### Week 48 · part 10 of 18

- [L13: Precise Exceptions](https://www.youtube.com/watch?v=ECp41bY0SMg&t=3000s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 42 min · watch 50:00 → 1:32:02
- [L14: Out-of-Order Execution](https://www.youtube.com/watch?v=d7PWsgQs7rI) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 36 min

*2 h 18 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** List every hazard type with one example each, and how forwarding/stalling fixes it.
- **Do:** Trace Tomasulo’s algorithm on a 4-instruction example on paper.

<a id="week-49"></a>

#### Week 49 · part 11 of 18

- [L15: Dataflow, Superscalar Execution & Branch Prediction](https://www.youtube.com/watch?v=5kGI2EHURSY) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 51 min
- [L15c: Load-Store Handling in Out-of-Order Execution](https://www.youtube.com/watch?v=zvkIoiJbvvo) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 24 min

*2 h 16 min of video this week (≈ 1 h 48 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-50"></a>

#### Week 50 · part 12 of 18

- [L16: Advanced Branch Prediction](https://www.youtube.com/watch?v=d4SSiWvNnpM) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 51 min
- [L17: VLIW and Systolic Array Architectures](https://www.youtube.com/watch?v=QvT_9vznrpg) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 53 min · watch 0:00 → 53:00

*2 h 44 min of video this week (≈ 2 h 11 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Code a 2-bit saturating-counter predictor and a gshare predictor in Python; run them on a branch trace.

<a id="week-51"></a>

#### Week 51 · part 13 of 18

- [L17: VLIW and Systolic Array Architectures](https://www.youtube.com/watch?v=QvT_9vznrpg&t=3180s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 57 min · watch 53:00 → 1:49:39
- [L18: SIMD Architectures](https://www.youtube.com/watch?v=GhFI92OD-Fo) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 51 min

*2 h 48 min of video this week (≈ 2 h 14 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Explain SIMD vs. SIMT in your own words in 5 lines.

<a id="week-52"></a>

#### Week 52 · part 14 of 18

- [L18b: Decoupled Access-Execute](https://www.youtube.com/watch?v=5IoJe-BWpZk) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 12 min
- [L19: GPU Architectures](https://www.youtube.com/watch?v=gy6brWRgrnM) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 52 min

*2 h 4 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-53"></a>

#### Week 53 · part 15 of 18

- [L20: GPU Arch. II & Memory Overview and Technology](https://www.youtube.com/watch?v=f4O6vcXCZx8) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 51 min
- [L21:Memory Organization, Technology, Hierarchy & Caches](https://www.youtube.com/watch?v=wTz-d6XiB_Y) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 2 min · watch 0:00 → 1:02:00

*2 h 53 min of video this week (≈ 2 h 19 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-54"></a>

#### Week 54 · part 16 of 18

- [L21:Memory Organization, Technology, Hierarchy & Caches](https://www.youtube.com/watch?v=wTz-d6XiB_Y&t=3720s) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 49 min · watch 1:02:00 → 1:50:43
- [L22: Caches](https://www.youtube.com/watch?v=EjjbMfHPkbg) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 51 min

*2 h 39 min of video this week (≈ 2 h 7 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.

<a id="week-55"></a>

#### Week 55 · part 17 of 18

- [L23: Caches II and Prefetching](https://www.youtube.com/watch?v=eQiN4tetvHA) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 49 min
- [L23b: Multi-Core Issues in Caching](https://www.youtube.com/watch?v=ohdoVff7vvY) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 31 min

*2 h 20 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Do the cache homework: compute hit rates for direct-mapped vs. 2-way caches on an access pattern.

<a id="week-56"></a>

#### Week 56 · part 18 of 18

- [L24: Virtual Memory](https://www.youtube.com/watch?v=1y6qVksP2JI) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 48 min
- [L25: Prefetching II, Processing-in-Memory, Parting Thoughts](https://www.youtube.com/watch?v=1IRxEbktmFk) — ETH Zürich · Digital Design & Comp. Arch. 2025 · 1 h 53 min

*3 h 41 min of video this week (≈ 2 h 57 min at 1.25×)*

- **Do:** Do the homework problems for this week’s lectures on the ETH course page.
- **Do:** Walk through a 2-level page-table translation and a TLB miss by hand.

### Advanced CPUs: speculation & branch prediction — weeks 57–58

- [ETH Computer Architecture Fall 2025 course page](https://safari.ethz.ch/architecture/fall2025/)

<a id="week-57"></a>

#### Week 57 · part 1 of 2

- [A New Golden Age for Computer Architecture — Hennessy & Patterson, Turing Award Lecture](https://www.youtube.com/watch?v=3LVeEjsn8Ts) — Association for Computing Machinery (ACM) · 1 h 20 min
- [Lecture 31: Speculation](https://www.youtube.com/watch?v=tyYOsCpbK0E) — ETH Zürich · Computer Architecture 2025 · 1 h 3 min · watch 0:00 → 1:03:00

*2 h 23 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Re-watch DDCA L14–L16 notes. Summarise superscalar issue, register renaming, ROB and precise exceptions on one page.

<a id="week-58"></a>

#### Week 58 · part 2 of 2

- [Lecture 31: Speculation](https://www.youtube.com/watch?v=tyYOsCpbK0E&t=3780s) — ETH Zürich · Computer Architecture 2025 · 2 h 23 min · watch 1:03:00 → 3:25:47

*2 h 23 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Extend your Python predictors with a tournament (hybrid) predictor and compare accuracy. Deliverable for Course 2: a one-page diagram of a modern OoO core you can explain end to end.

<a id="phase-rtl"></a>

## RTL programming: Verilog, HDLBits & ChipVerify

*Course 3 · RTL programming · weeks 59–72 (14 weeks)*

**Deliverable:** Working, simulated hardware modules in Verilog: combinational blocks, FSMs, memories and a small pipelined datapath — then on an FPGA.

Watch the NPTEL Verilog lectures, solve HDLBits problems in the browser, and read the matching ChipVerify pages. Simulate locally with Icarus Verilog and GTKWave.

### Verilog with HDLBits & ChipVerify — weeks 59–69

- [HDLBits problem sets](https://hdlbits.01xz.net/wiki/Problem_sets)
- [ChipVerify Verilog tutorial](https://www.chipverify.com/tutorials/verilog)
- [Icarus Verilog](https://steveicarus.github.io/iverilog/)
- [EDA Playground (browser simulator)](https://www.edaplayground.com/)

<a id="week-59"></a>

#### Week 59 · part 1 of 11

- [Verilog HDL - Installing and Testing Icarus Verilog + GTKWave](https://www.youtube.com/watch?v=3Xm6fgKAO94) — Derek Johnston · 10 min
- [Introduction](https://www.youtube.com/watch?v=NCrlyaXMAn8) — NPTEL · IIT Kharagpur · 28 min
- [Design Representation](https://www.youtube.com/watch?v=NdWTDZ7dg-8) — NPTEL · IIT Kharagpur · 31 min
- [Getting Started with Verilog](https://www.youtube.com/watch?v=9uw25PU5B3k) — NPTEL · IIT Kharagpur · 38 min

*1 h 47 min of video this week (≈ 1 h 25 min at 1.25×)*

- **Do:** Install Icarus Verilog + GTKWave. HDLBits: Getting Started and Verilog Language → Basics, Vectors.

<a id="week-60"></a>

#### Week 60 · part 2 of 11

- [VLSI Design Styles (Part 1)](https://www.youtube.com/watch?v=hENRfpN80SM) — NPTEL · IIT Kharagpur · 23 min
- [VLSI Design Styles (Part 2)](https://www.youtube.com/watch?v=6r4ja44Bq1k) — NPTEL · IIT Kharagpur · 29 min
- [Verilog Language Features (Part 1)](https://www.youtube.com/watch?v=s3Dk4CEfNg4) — NPTEL · IIT Kharagpur · 31 min
- [Verilog Language Features (Part 2)](https://www.youtube.com/watch?v=MbWXdein3fc) — NPTEL · IIT Kharagpur · 34 min

*1 h 57 min of video this week (≈ 1 h 33 min at 1.25×)*

- **Do:** HDLBits: Verilog Language → Modules: Hierarchy. ChipVerify: data types, ports, module instantiation.

<a id="week-61"></a>

#### Week 61 · part 3 of 11

- [Verilog Language Features (Part 3)](https://www.youtube.com/watch?v=GO93GwUWtkE) — NPTEL · IIT Kharagpur · 28 min
- [Verilog Operators](https://www.youtube.com/watch?v=6XAdgJ3-M-Q) — NPTEL · IIT Kharagpur · 38 min
- [Verilog Modeling Examples](https://www.youtube.com/watch?v=uLqIHN-0Kao) — NPTEL · IIT Kharagpur · 31 min

*1 h 36 min of video this week (≈ 1 h 17 min at 1.25×)*

- **Do:** HDLBits: Verilog Language → Procedures and More Verilog Features.

<a id="week-62"></a>

#### Week 62 · part 4 of 11

- [VERILOG MODELING EXAMPLES (Contd)](https://www.youtube.com/watch?v=cCV_RfR0i_4) — NPTEL · IIT Kharagpur · 36 min
- [Verilog Description Styles](https://www.youtube.com/watch?v=VVSY6BjOlV8) — NPTEL · IIT Kharagpur · 30 min
- [Procedural Assignment](https://www.youtube.com/watch?v=Wj-ZmfLe3Ak) — NPTEL · IIT Kharagpur · 30 min
- [PROCEDURAL ASSIGNMENT (Contd.)](https://www.youtube.com/watch?v=ttdKhJ9Q1UY) — NPTEL · IIT Kharagpur · 32 min

*2 h 8 min of video this week (≈ 1 h 42 min at 1.25×)*

- **Do:** HDLBits: Circuits → Combinational Logic → Basic Gates, Multiplexers.

<a id="week-63"></a>

#### Week 63 · part 5 of 11

- [Procedural Assignment (Examples)](https://www.youtube.com/watch?v=J2voLwjX01M) — NPTEL · IIT Kharagpur · 38 min
- [Blocking / Non-Blocking Assignments (Part 1)](https://www.youtube.com/watch?v=QUwRRafjVvc) — NPTEL · IIT Kharagpur · 33 min
- [Blocking / Non-Blocking Assignments (Part 2)](https://www.youtube.com/watch?v=JMxEZIIsNnM) — NPTEL · IIT Kharagpur · 28 min
- [Blocking / Non-Blocking Assignments (Part 3)](https://www.youtube.com/watch?v=hsASVmlqvsg) — NPTEL · IIT Kharagpur · 29 min

*2 h 7 min of video this week (≈ 1 h 42 min at 1.25×)*

- **Do:** HDLBits: Arithmetic Circuits and Karnaugh Map to Circuit. ChipVerify: blocking vs. non-blocking.

<a id="week-64"></a>

#### Week 64 · part 6 of 11

- [Blocking / Non-Blocking Assignments (Part 4)](https://www.youtube.com/watch?v=kHDPW_VdPZw) — NPTEL · IIT Kharagpur · 25 min
- [User Defined Primitives](https://www.youtube.com/watch?v=P9Qr1zr_I3o) — NPTEL · IIT Kharagpur · 32 min
- [Verilog Test Bench](https://www.youtube.com/watch?v=KiXMBH1TSkY) — NPTEL · IIT Kharagpur · 29 min
- [Writing Verilog Test Benches](https://www.youtube.com/watch?v=F65QSRMFh1o) — NPTEL · IIT Kharagpur · 34 min

*1 h 59 min of video this week (≈ 1 h 35 min at 1.25×)*

- **Do:** HDLBits: Sequential Logic → Latches and Flip-Flops, Counters.

<a id="week-65"></a>

#### Week 65 · part 7 of 11

- [Modeling Finite State Machines](https://www.youtube.com/watch?v=Ln7dAZtRnFY) — NPTEL · IIT Kharagpur · 30 min
- [MODELING FINITE STATE MACHINES (Contd.)](https://www.youtube.com/watch?v=mEm4I5wNm1A) — NPTEL · IIT Kharagpur · 35 min
- [Datapath And Controller Design (Part 1)](https://www.youtube.com/watch?v=cIDoJtYdDVA) — NPTEL · IIT Kharagpur · 32 min
- [Datapath And Controller Design (Part 2)](https://www.youtube.com/watch?v=CAycGYAefVI) — NPTEL · IIT Kharagpur · 27 min

*2 h 4 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** HDLBits: Shift Registers and Cellular Automata (Rule 90, Conway’s Life).

<a id="week-66"></a>

#### Week 66 · part 8 of 11

- [Datapath And Controller Design (Part 3)](https://www.youtube.com/watch?v=tn55atPlYac) — NPTEL · IIT Kharagpur · 30 min
- [Synthesizable Verilog](https://www.youtube.com/watch?v=RBySzoe6i9M) — NPTEL · IIT Kharagpur · 31 min
- [Some Recommended Practices](https://www.youtube.com/watch?v=Sle92fymyJE) — NPTEL · IIT Kharagpur · 33 min
- [Modeling Memory](https://www.youtube.com/watch?v=yN_1LAKmR0g) — NPTEL · IIT Kharagpur · 30 min

*2 h 5 min of video this week (≈ 1 h 40 min at 1.25×)*

- **Do:** HDLBits: Finite State Machines (first half). Draw every state diagram before coding.

<a id="week-67"></a>

#### Week 67 · part 9 of 11

- [Modeling Register Banks](https://www.youtube.com/watch?v=LhqoIKDao50) — NPTEL · IIT Kharagpur · 27 min
- [Basic Pipelining Concepts](https://www.youtube.com/watch?v=bvLykz59lig) — NPTEL · IIT Kharagpur · 30 min
- [Pipeline Modeling (Part 1)](https://www.youtube.com/watch?v=f0mM0EKw3rk) — NPTEL · IIT Kharagpur · 28 min
- [Pipeline Modeling (Part 2)](https://www.youtube.com/watch?v=puW9nRCMPvo) — NPTEL · IIT Kharagpur · 31 min

*1 h 56 min of video this week (≈ 1 h 33 min at 1.25×)*

- **Do:** HDLBits: Finite State Machines (second half: serial receiver, PS/2, lemmings).

<a id="week-68"></a>

#### Week 68 · part 10 of 11

- [Switch Level Modeling (Part 1)](https://www.youtube.com/watch?v=_kDyXCkyCzA) — NPTEL · IIT Kharagpur · 25 min
- [Switch Level Modeling (Part 2)](https://www.youtube.com/watch?v=AzrGjQdWTrI) — NPTEL · IIT Kharagpur · 26 min
- [Pipeline Implementation Of A Processor (Part 1)](https://www.youtube.com/watch?v=CiTkP_HWi-8) — NPTEL · IIT Kharagpur · 27 min
- [Pipeline Implementation Of A Processor (Part 2)](https://www.youtube.com/watch?v=erBW3qRXWKY) — NPTEL · IIT Kharagpur · 29 min

*1 h 47 min of video this week (≈ 1 h 25 min at 1.25×)*

- **Do:** HDLBits: Building Larger Circuits. Write a register file and a single-port RAM with a testbench in Icarus.

<a id="week-69"></a>

#### Week 69 · part 11 of 11

- [Pipeline Implementation Of A Processor (Part 3)](https://www.youtube.com/watch?v=aDonbRsdO9s) — NPTEL · IIT Kharagpur · 31 min
- [Verilog Modeling Of The Processor (Part 1)](https://www.youtube.com/watch?v=NaO-xw6Mlw0) — NPTEL · IIT Kharagpur · 30 min
- [Verilog Modeling Of The Processor (Part 1)](https://www.youtube.com/watch?v=StqlEDMZdJs) — NPTEL · IIT Kharagpur · 35 min
- [Lecture 2e: Coding Style for RTL - part 1](https://www.youtube.com/watch?v=b9BowTQX3Es) — Adi Teman · Digital VLSI Design · 11 min
- [How to write Synthesizeable RTL](https://www.youtube.com/watch?v=BIqLk23hE90) — Adi Teman · Digital VLSI Design · 35 min

*2 h 22 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** HDLBits: Verification → Reading Simulations and Writing Testbenches. Build a 5-stage pipelined adder-multiplier and verify it in GTKWave.

### FPGA: programmable logic & implementation — weeks 70–72

- [YosysHQ Yosys](https://yosyshq.net/yosys/)

<a id="week-70"></a>

#### Week 70 · part 1 of 3

- [Introduction to FPGA Part 1 - What is an FPGA?](https://www.youtube.com/watch?v=lLg1AgA2Xoo) — DigiKey · Intro to FPGA · 15 min
- [Introduction to FPGA Part 2 - Getting Started with Yosys, IceStorm, and Apio](https://www.youtube.com/watch?v=gtkQ84Euyww) — DigiKey · Intro to FPGA · 19 min
- [Introduction to FPGA Part 3 - Getting Started with Verilog](https://www.youtube.com/watch?v=A4VfBoP4Hdk) — DigiKey · Intro to FPGA · 21 min
- [Introduction to FPGA Part 4 - Clocks and Procedural Assignments](https://www.youtube.com/watch?v=LwQsyeuf9Sk) — DigiKey · Intro to FPGA · 18 min
- [Introduction to FPGA Part 5 - Finite State Machines](https://www.youtube.com/watch?v=pK6XN7sFosI) — DigiKey · Intro to FPGA · 24 min

*1 h 37 min of video this week (≈ 1 h 18 min at 1.25×)*

- **Do:** Install the open FPGA toolchain (Yosys, nextpnr, IceStorm via apio). With an iCE40 board (iCEstick, iCEBreaker or similar) flash a blinky; without one, run synthesis and read the utilisation report.

<a id="week-71"></a>

#### Week 71 · part 2 of 3

- [Introduction to FPGA Part 6 - Verilog Modules and Parameters](https://www.youtube.com/watch?v=0BKyiY8R5NU) — DigiKey · Intro to FPGA · 17 min
- [Introduction to FPGA Part 7 - Verilog Testbenches and Simulation](https://www.youtube.com/watch?v=ykBi2H2NGyA) — DigiKey · Intro to FPGA · 27 min
- [Introduction to FPGA Part 8 - Memory and Block RAM](https://www.youtube.com/watch?v=CJVMFjonx_s) — DigiKey · Intro to FPGA · 28 min
- [Introduction to FPGA Part 9 - Phase-Locked Loop (PLL) and Glitches](https://www.youtube.com/watch?v=gmaSjyUij9E) — DigiKey · Intro to FPGA · 23 min
- [Introduction to FPGA Part 10 - Metastability and Clock Domain Crossing](https://www.youtube.com/watch?v=dXU1py-Od1g) — DigiKey · Intro to FPGA · 13 min

*1 h 48 min of video this week (≈ 1 h 26 min at 1.25×)*

- **Do:** Build a UART transmitter + receiver, a debounced button counter and a block-RAM FIFO. Learn why two flip-flop synchronisers are needed (clock-domain crossing).

<a id="week-72"></a>

#### Week 72 · part 3 of 3

Project week: no new videos.

- **Do:** Project week: put your HDLBits FSMs on the FPGA (or in simulation) — e.g. a traffic-light controller driving LEDs over UART status messages. Deliverable for Course 3: working RTL modules with testbenches.

<a id="phase-rv"></a>

## RISC-V processor design (with Patterson & Hennessy)

*Course 4 · Intermediate · weeks 73–85 (13 weeks)*

**Deliverable:** A working RV32I processor in Verilog — single-cycle first, then a 5-stage pipeline with forwarding and hazard detection — that runs real compiled C and passes the official RISC-V tests.

Read Patterson & Hennessy, *Computer Organization and Design: RISC-V Edition*, chapters 2 and 4 alongside these lectures. The ISA spec is free from RISC-V International.

### RISC-V ISA, datapath and pipelining — weeks 73–85

- [RISC-V ratified specifications (Unprivileged ISA, ch. 2 = RV32I)](https://riscv.org/specifications/ratified/)
- [Venus RISC-V simulator (browser)](https://venus.cs61c.org/)
- [Compiler Explorer — see C compiled to RISC-V](https://godbolt.org/)
- [riscv-tests (official ISA tests)](https://github.com/riscv-software-src/riscv-tests)

<a id="week-73"></a>

#### Week 73 · part 1 of 13

- [Lecture 3f: RISC-V Features and Extensions](https://www.youtube.com/watch?v=9jjJWkXYH1I) — Adi Teman · SoC 101 · 30 min
- [Lecture 07.1 - RISC-V Intro: RISC-V Assembly Language](https://www.youtube.com/watch?v=w7efr8-MRPQ) — UC Berkeley · CS61C · 14 min
- [Lecture 07.2 - RISC-V Intro: Elements of Architecture: Registers](https://www.youtube.com/watch?v=mIDxHr5_sxo) — UC Berkeley · CS61C · 12 min
- [Lecture 07.3 - RISC-V Intro: RISC-V add/sub Instructions](https://www.youtube.com/watch?v=-Vv4UaG9o9k) — UC Berkeley · CS61C · 7 min
- [Lecture 07.4 - RISC-V Intro: RISC-V Immediates](https://www.youtube.com/watch?v=vGIEgP2ZZP8) — UC Berkeley · CS61C · 5 min
- [Lecture 08.1 - RISC-V lw, sw, Decisions I: Storing in Memory](https://www.youtube.com/watch?v=wXGhuhLKkqg) — UC Berkeley · CS61C · 16 min
- [Lecture 08.2 - RISC-V lw, sw, Decisions I: Data Transfer Instructions](https://www.youtube.com/watch?v=Vo2WL9acC5M) — UC Berkeley · CS61C · 24 min
- [Lecture 08.3 - RISC-V lw, sw, Decisions I: Decision Making](https://www.youtube.com/watch?v=OWxcAqFNkpo) — UC Berkeley · CS61C · 14 min

*2 h 3 min of video this week (≈ 1 h 38 min at 1.25×)*

- **Do:** Read the RV32I chapter of the spec. Write factorial and strcpy in RISC-V assembly and run them in Venus.

<a id="week-74"></a>

#### Week 74 · part 2 of 13

- [Lecture 09.1 - RISC-V Decisions II: Logical Instructions](https://www.youtube.com/watch?v=WQQlcC3btmM) — UC Berkeley · CS61C · 7 min
- [Lecture 09.2 - RISC-V Decisions II: A Bit About Machine Program](https://www.youtube.com/watch?v=X6SbnHmeN6w) — UC Berkeley · CS61C · 8 min
- [Lecture 09.3 - RISC-V Decisions II: RISC-V Function Calls](https://www.youtube.com/watch?v=XZAHwb7Smj0) — UC Berkeley · CS61C · 12 min
- [Lecture 10.1 - RISC-V Procedures: Function Call Example](https://www.youtube.com/watch?v=THhKfRlQTyU) — UC Berkeley · CS61C · 13 min
- [Lecture 10.2 - RISC-V Procedures: Register Conventions](https://www.youtube.com/watch?v=TLskZ9Ic-T8) — UC Berkeley · CS61C · 11 min
- [Lecture 10.3 - RISC-V Procedures: Memory Allocation](https://www.youtube.com/watch?v=XPlSOQKV8mM) — UC Berkeley · CS61C · 12 min
- [Lecture 10.4 - RISC-V Procedures: Summary](https://www.youtube.com/watch?v=E2QbJ3pOnts) — UC Berkeley · CS61C · 4 min
- [Lecture 11.1 - RISC-V Instruction Formats I: Intro](https://www.youtube.com/watch?v=DsDnNqL4gCo) — UC Berkeley · CS61C · 18 min
- [Lecture 11.2 - RISC-V Instruction Formats I: R-Format Layout](https://www.youtube.com/watch?v=MpFv2_nuXv4) — UC Berkeley · CS61C · 14 min
- [Lecture 11.3 - RISC-V Instruction Formats I: I-Format Layout](https://www.youtube.com/watch?v=EtLGVuSFwkU) — UC Berkeley · CS61C · 10 min
- [Lecture 11.4 - RISC-V Instruction Formats I: Loads](https://www.youtube.com/watch?v=QqHS2cElToU) — UC Berkeley · CS61C · 6 min
- [Lecture 11.5 - RISC-V Instruction Formats I: S-Format](https://www.youtube.com/watch?v=JmxA8jF-LME) — UC Berkeley · CS61C · 5 min

*1 h 59 min of video this week (≈ 1 h 35 min at 1.25×)*

- **Do:** Calling convention: write a recursive Fibonacci with correct stack frames; check it in Venus.

<a id="week-75"></a>

#### Week 75 · part 3 of 13

- [Lecture 12.1 - RISC-V Instruction Formats II: B-Format](https://www.youtube.com/watch?v=cH5MqwqX_Kg) — UC Berkeley · CS61C · 23 min
- [Lecture 12.2 - RISC-V Instruction Formats II: Upper Immediates](https://www.youtube.com/watch?v=e6WlS-QsNZc) — UC Berkeley · CS61C · 14 min
- [Lecture 12.3 - RISC-V Instruction Formats II: J-Format](https://www.youtube.com/watch?v=hkVUmw460Kw) — UC Berkeley · CS61C · 9 min
- [Lecture 12.4 - RISC-V Instruction Formats II: Summary](https://www.youtube.com/watch?v=Ntp8UOhJleU) — UC Berkeley · CS61C · 4 min
- [Lecture 1: ALU Designing I in Verilog](https://www.youtube.com/watch?v=BVvDHhG0RoA) — RISC-V: From Transistors to AI · 48 min
- [Lecture 2: ALU Designing II in Verilog](https://www.youtube.com/watch?v=s7uy9htD7Fw) — RISC-V: From Transistors to AI · 31 min

*2 h 9 min of video this week (≈ 1 h 43 min at 1.25×)*

- **Do:** Encode 10 instructions to hex by hand (R, I, S, B, U, J), then check with an assembler.

<a id="week-76"></a>

#### Week 76 · part 4 of 13

- [Lecture 3: RISC-V Assembly to Machine Code I](https://www.youtube.com/watch?v=Tu8EQcCA1fM) — RISC-V: From Transistors to AI · 39 min
- [Lecture 4: RISC-V Assembly to Machine Code II](https://www.youtube.com/watch?v=piKJqsG1_QI) — RISC-V: From Transistors to AI · 37 min
- [Lecture 5: RISC-V Control Unit](https://www.youtube.com/watch?v=-EyYpfeF2aA) — RISC-V: From Transistors to AI · 48 min

*2 h 4 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** Build the RV32I ALU and register file in Verilog with self-checking testbenches.

<a id="week-77"></a>

#### Week 77 · part 5 of 13

- [Lecture 6: Designing RISC-V Microarchitecture I](https://www.youtube.com/watch?v=hZdYaqByXVk) — RISC-V: From Transistors to AI · 50 min
- [Lecture 7: Designing RISC-V Microarchitecture II](https://www.youtube.com/watch?v=8nkauwpqXBw) — RISC-V: From Transistors to AI · 1 h 18 min

*2 h 8 min of video this week (≈ 1 h 43 min at 1.25×)*

- **Do:** Build the immediate generator and control decoder. P&H ch. 4.1–4.4.

<a id="week-78"></a>

#### Week 78 · part 6 of 13

- [Lecture 8: Designing RISC-V Microarchitecture III](https://www.youtube.com/watch?v=ne_PDhOuQyI) — RISC-V: From Transistors to AI · 24 min
- [Lecture 9: Designing RISC-V Microarchitecture IV](https://www.youtube.com/watch?v=IhYJW3R2xQU) — RISC-V: From Transistors to AI · 16 min
- [Lecture 10: Initializing Memory through Hex file.](https://www.youtube.com/watch?v=utd2ckFF1E8) — RISC-V: From Transistors to AI · 5 min
- [Lecture 18.1 - Single-Cycle CPU Datapath I: RISC-V Processor Design](https://www.youtube.com/watch?v=YAMqWaTZy8k) — UC Berkeley · CS61C · 7 min
- [Lecture 18.2 - Single-Cycle CPU Datapath I: Building a RISC-V Processor](https://www.youtube.com/watch?v=8Dv725H2-Os) — UC Berkeley · CS61C · 23 min
- [Lecture 18.3 - Single-Cycle CPU Datapath I: R-Type Add Datapath](https://www.youtube.com/watch?v=f1cZGi4mZqo) — UC Berkeley · CS61C · 12 min
- [Lecture 18.4 - Single-Cycle CPU Datapath I: Sub Datapath](https://www.youtube.com/watch?v=fVjZzX46SU4) — UC Berkeley · CS61C · 3 min
- [Lecture 18.5 - Single-Cycle CPU Datapath I: Datapath with Immediates](https://www.youtube.com/watch?v=vtZ6UAboFRk) — UC Berkeley · CS61C · 8 min
- [Lecture 19.1 - Single-Cycle CPU Datapath II: Supporting Loads](https://www.youtube.com/watch?v=TnDpXz75SGA) — UC Berkeley · CS61C · 8 min
- [Lecture 19.2 - Single-Cycle CPU Datapath II: Datapath for Stores](https://www.youtube.com/watch?v=Sra2m_9mgCU) — UC Berkeley · CS61C · 10 min

*1 h 57 min of video this week (≈ 1 h 34 min at 1.25×)*

- **Do:** Single-cycle core: connect fetch, decode, execute, memory and write-back.

<a id="week-79"></a>

#### Week 79 · part 7 of 13

- [Lecture 19.3 - Single-Cycle CPU Datapath II: Implementing Branches](https://www.youtube.com/watch?v=XTgyEsFRvWg) — UC Berkeley · CS61C · 14 min
- [Lecture 19.4 - Single-Cycle CPU Datapath II: Adding JALR to Datapath](https://www.youtube.com/watch?v=l5ML8v9R8w8) — UC Berkeley · CS61C · 7 min
- [Lecture 19.5 - Single-Cycle CPU Datapath II: Adding JAL](https://www.youtube.com/watch?v=op--CudioaA) — UC Berkeley · CS61C · 5 min
- [Lecture 19.6 - Single-Cycle CPU Datapath II: Adding U-Types](https://www.youtube.com/watch?v=8q8l0tXs_Lc) — UC Berkeley · CS61C · 4 min
- [Lecture 19.7 - Single-Cycle CPU Datapath II: Summary](https://www.youtube.com/watch?v=1WTP44UAtp4) — UC Berkeley · CS61C · 3 min
- [Lecture 20.1 - Single-Cycle CPU Control: Control and Status Registers](https://www.youtube.com/watch?v=WgV4h7NTp5U) — UC Berkeley · CS61C · 11 min
- [Lecture 20.2 - Single-Cycle CPU Control: Datapath Control](https://www.youtube.com/watch?v=wM85LGWD54U) — UC Berkeley · CS61C · 13 min
- [Lecture 20.3 - Single-Cycle CPU Control: Instruction Timing](https://www.youtube.com/watch?v=eLT0FOLdtn8) — UC Berkeley · CS61C · 22 min
- [Lecture 20.4 - Single-Cycle CPU Control: Control Logic Design](https://www.youtube.com/watch?v=VZHbfvhIEq8) — UC Berkeley · CS61C · 15 min
- [Lecture 20.5 - Single-Cycle CPU Control: Summary](https://www.youtube.com/watch?v=qgGy_Ra9hr0) — UC Berkeley · CS61C · 3 min
- [Lecture 21.1 - Pipelining I: Pipelining](https://www.youtube.com/watch?v=dTmErM78vD4) — UC Berkeley · CS61C · 12 min
- [Lecture 21.2 - Pipelining I: Processor Performance Iron Law](https://www.youtube.com/watch?v=4vLGgSuP27E) — UC Berkeley · CS61C · 11 min

*1 h 59 min of video this week (≈ 1 h 35 min at 1.25×)*

- **Do:** Single-cycle core runs a hand-assembled program from a hex file. Compare register dumps with Venus.

<a id="week-80"></a>

#### Week 80 · part 8 of 13

- [Lecture 21.3 - Pipelining I: Energy Efficiency](https://www.youtube.com/watch?v=N9pySCtYFHI) — UC Berkeley · CS61C · 18 min
- [Lecture 21.4 - Pipelining I: Introduction to Pipelining](https://www.youtube.com/watch?v=y52uRSQGYms) — UC Berkeley · CS61C · 11 min
- [Lecture 22.1 - Pipelining II: Pipelining RISC-V](https://www.youtube.com/watch?v=or7jzHOc0ks) — UC Berkeley · CS61C · 14 min
- [Lecture 22.2 - Pipelining II: Pipeline Hazards](https://www.youtube.com/watch?v=71Mb1OjKwbs) — UC Berkeley · CS61C · 12 min
- [Lecture 22.3 - Pipelining II: Pipelining Datapath](https://www.youtube.com/watch?v=n5czmvbyX1w) — UC Berkeley · CS61C · 9 min
- [Lecture 22.4 - Pipelining II: Data Hazards](https://www.youtube.com/watch?v=iOKJ-oW1urY) — UC Berkeley · CS61C · 15 min
- [Lecture 23.1 - Pipelining III: Load Data Hazard](https://www.youtube.com/watch?v=VWCAqieFkHI) — UC Berkeley · CS61C · 16 min
- [Lecture 23.2 - Pipelining III: Control Hazards](https://www.youtube.com/watch?v=CnDgqw-bsyQ) — UC Berkeley · CS61C · 11 min
- [Lecture 23.3 - Pipelining III: Superscalar](https://www.youtube.com/watch?v=M95RT-gqah8) — UC Berkeley · CS61C · 15 min

*2 h 1 min of video this week (≈ 1 h 36 min at 1.25×)*

- **Do:** P&H ch. 4.5–4.7. Split the core into 5 pipeline stages without hazard handling.

<a id="week-81"></a>

#### Week 81 · part 9 of 13

- [Lecture 1: Overview of Pipelining](https://www.youtube.com/watch?v=9_l6vWEZ5uE) — RISC-V: From Transistors to AI · 13 min
- [Lecture 2: Design & Implementation of Fetch Cycle](https://www.youtube.com/watch?v=R8pUMkAa3GA) — RISC-V: From Transistors to AI · 44 min
- [Lecture 3: Design & Implementation of Decode Cycle](https://www.youtube.com/watch?v=ql06tzanbDg) — RISC-V: From Transistors to AI · 30 min
- [Lecture 4: Design & Implementation of Execute Cycle](https://www.youtube.com/watch?v=OFUEyZLPjI0) — RISC-V: From Transistors to AI · 27 min
- [Lecture 5: Design & Implementation of Memory Cycle](https://www.youtube.com/watch?v=9RIe8u_sUtc) — RISC-V: From Transistors to AI · 19 min

*2 h 13 min of video this week (≈ 1 h 46 min at 1.25×)*

- **Do:** Add forwarding and load-use stalls. P&H ch. 4.8 (control hazards).

<a id="week-82"></a>

#### Week 82 · part 10 of 13

- [Lecture 6: Design & Implementation of Writeback Cycle](https://www.youtube.com/watch?v=Kd4eQoTTLjM) — RISC-V: From Transistors to AI · 8 min
- [Lecture 7: Designing & Implementation of RISC-V Pipeline Architecture](https://www.youtube.com/watch?v=cq_rfDTSR7g) — RISC-V: From Transistors to AI · 47 min
- [Lecture 8: Overview of Hazards in RISC-V Pipeline Architecture](https://www.youtube.com/watch?v=RxABRJBLE9M) — RISC-V: From Transistors to AI · 21 min
- [Lecture 9: Designing & Implementation of Hazard Unit](https://www.youtube.com/watch?v=79sveBM0OsU) — RISC-V: From Transistors to AI · 15 min
- [Lecture 10: Designing & Implementation of RISC-V Pipeline Top Architecture II](https://www.youtube.com/watch?v=GICmKgT1TUE) — RISC-V: From Transistors to AI · 23 min

*1 h 54 min of video this week (≈ 1 h 31 min at 1.25×)*

- **Do:** Add branch flushing. Run a program with nested loops and function calls.

<a id="week-83"></a>

#### Week 83 · part 11 of 13

Project week: no new videos.

- **Do:** Install a RISC-V GCC toolchain (riscv64-unknown-elf-gcc with -march=rv32i -mabi=ilp32). Compile a small C program to a hex file and run it on your core.

<a id="week-84"></a>

#### Week 84 · part 12 of 13

Project week: no new videos.

- **Do:** Run the rv32ui tests from riscv-tests in Icarus Verilog. Fix every failing instruction.

<a id="week-85"></a>

#### Week 85 · part 13 of 13

Project week: no new videos.

- **Do:** Write a short README with a datapath diagram, CPI measurements and test results. Deliverable for Course 4: basic RV32I processor.

<a id="phase-cs61c"></a>

## UC Berkeley CS61C: hardware/software interface

*Course 5 · Intermediate · weeks 86–93 (8 weeks)*

**Deliverable:** You can follow a C program from source to linked binary to pipelined execution, and predict its cache, virtual-memory, I/O and parallel performance.

The Fall 2020 lecture videos, in short segments. You already watched its RISC-V and datapath lectures in Course 4, so this course covers the rest. Labs and projects are on the course site.

### C, memory, CALL, caches, VM, I/O and parallelism — weeks 86–93

- [CS61C course site (labs & projects)](https://cs61c.org/)
- [Full Fall 2020 lecture playlist](https://www.youtube.com/playlist?list=PL0j-r-omG7i0-mnsxN5T4UcVS1Di0isqf)

<a id="week-86"></a>

#### Week 86 · part 1 of 8

- [Lecture 03.1 - C Intro: Basics: Intro and Background](https://www.youtube.com/watch?v=p5QYzRGWGKo) — UC Berkeley · CS61C · 12 min
- [Lecture 03.2 - C Intro: Basics: Compile v. Interpret](https://www.youtube.com/watch?v=cFN0bX8mlmg) — UC Berkeley · CS61C · 13 min
- [Lecture 03.3 - C Intro: C v. Java and C Syntax](https://www.youtube.com/watch?v=A6ELzsvVEnE) — UC Berkeley · CS61C · 11 min
- [Lecture 03.4 - C Intro: Basics: C Syntax](https://www.youtube.com/watch?v=euf_2BqbdIw) — UC Berkeley · CS61C · 14 min
- [Lecture 04.1 - C Intro: Pointers, Arrays, Strings: Pointers and Bugs](https://www.youtube.com/watch?v=tS3MOTQraL4) — UC Berkeley · CS61C · 14 min
- [Lecture 04.2 - C Intro: Pointers, Arrays, Strings: Using Pointers Effectively](https://www.youtube.com/watch?v=LvewxVYZ2vg) — UC Berkeley · CS61C · 9 min
- [Lecture 04.3 - C Intro: Pointers, Arrays, Strings: Arrays](https://www.youtube.com/watch?v=hJNoW4hlZDg) — UC Berkeley · CS61C · 13 min
- [Lecture 04.4 - C Intro: Pointers, Arrays, Strings: Function Pointer Example](https://www.youtube.com/watch?v=PlIYbp0fgY4) — UC Berkeley · CS61C · 2 min
- [Lecture 05.1 - C Memory Management: Dynamic Memory Allocation](https://www.youtube.com/watch?v=J6mhHw7UTPM) — UC Berkeley · CS61C · 15 min
- [Binky Pointer Fun Video C (High Quality 640x560)](https://www.youtube.com/watch?v=5VnDaHBi8dM) — UC Berkeley · CS61C · 3 min
- [Lecture 05.2 - C Memory Management: Linked List Example](https://www.youtube.com/watch?v=sJaSIlZzBPk) — UC Berkeley · CS61C · 4 min
- [Lecture 05.3 - C Memory Management: Memory Locations](https://www.youtube.com/watch?v=Keducx5bp-g) — UC Berkeley · CS61C · 13 min
- [Lecture 05.4 - C Memory Management: Memory Management](https://www.youtube.com/watch?v=Sq5tSeWfnGY) — UC Berkeley · CS61C · 9 min
- [Lecture 05.5 - C Memory Management: When Memory Goes Bad](https://www.youtube.com/watch?v=f7KHu6KvO_g) — UC Berkeley · CS61C · 10 min
- [Lecture 06.1 - Floating Point: Basics & Fixed Point](https://www.youtube.com/watch?v=-nB32FCrlTA) — UC Berkeley · CS61C · 8 min

*2 h 30 min of video this week (≈ 2 h at 1.25×)*

- **Do:** Write C with pointers, arrays and malloc/free; run it under Valgrind until it reports no errors.

<a id="week-87"></a>

#### Week 87 · part 2 of 8

- [Lecture 06.2 - Floating Point: Floating Point](https://www.youtube.com/watch?v=GzOMIRj1yO0) — UC Berkeley · CS61C · 15 min
- [Lecture 06.3 - Floating Point: Special Numbers](https://www.youtube.com/watch?v=Gs0ARZzY-gM) — UC Berkeley · CS61C · 27 min
- [Lecture 06.4 - Floating Point: Examples, Discussion](https://www.youtube.com/watch?v=7MRtSYK1IOI) — UC Berkeley · CS61C · 5 min
- [Lecture 06.5 - Floating Point: Floating Point Discussion](https://www.youtube.com/watch?v=VkLcogCQAho) — UC Berkeley · CS61C · 13 min
- [Lecture 06.6 - Floating Point: Other Floating Point Representations](https://www.youtube.com/watch?v=DkGTIhH_s7g) — UC Berkeley · CS61C · 10 min
- [Lecture 13.1 - Compilation, Assembly, Linking, Loading: Interpretation vs Translation](https://www.youtube.com/watch?v=DFEe0uRAm7o) — UC Berkeley · CS61C · 9 min
- [Lecture 13.2 - Compilation, Assembly, Linking, Loading: Compiler](https://www.youtube.com/watch?v=QrRbiNPz-Kw) — UC Berkeley · CS61C · 5 min
- [Lecture 13.3 - Compilation, Assembly, Linking, Loading: Assembler](https://www.youtube.com/watch?v=87YbZ9x8QEY) — UC Berkeley · CS61C · 17 min
- [Lecture 13.4 - Compilation, Assembly, Linking, Loading: Linker](https://www.youtube.com/watch?v=2lVYrK7spaw) — UC Berkeley · CS61C · 13 min
- [Lecture 13.5 - Compilation, Assembly, Linking, Loading: Loader](https://www.youtube.com/watch?v=E9zh8pobPNw) — UC Berkeley · CS61C · 4 min
- [Lecture 13.6 - Compilation, Assembly, Linking, Loading: Example](https://www.youtube.com/watch?v=ZG8CSM0CaM4) — UC Berkeley · CS61C · 13 min
- [Lecture 24.1 - Caches I: Binary Prefix](https://www.youtube.com/watch?v=IObh0p5Qe_A) — UC Berkeley · CS61C · 10 min
- [Lecture 24.2 - Caches I: Library Analogy](https://www.youtube.com/watch?v=Daj8eXa1mA0) — UC Berkeley · CS61C · 5 min

*2 h 27 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Floating point: decode 5 IEEE-754 floats by hand. Trace compile → assemble → link → load for a two-file C program.

<a id="week-88"></a>

#### Week 88 · part 3 of 8

- [Lecture 24.3 - Caches I: Memory Hierarchy](https://www.youtube.com/watch?v=7Lk5UacJeYA) — UC Berkeley · CS61C · 16 min
- [Lecture 24.4 - Caches I: Locality, Design, Management](https://www.youtube.com/watch?v=xrCp6DKazuk) — UC Berkeley · CS61C · 12 min
- [Lecture 25.1 - Caches II: Direct Mapped Caches](https://www.youtube.com/watch?v=wF3Ekt-ZHdg) — UC Berkeley · CS61C · 28 min
- [Lecture 25.2 - Caches II: Direct Mapped Example](https://www.youtube.com/watch?v=rgLEf_mIW8Y) — UC Berkeley · CS61C · 16 min
- [Lecture 25.3 - Caches II: Cache Terminology](https://www.youtube.com/watch?v=lGp8FK1NW_k) — UC Berkeley · CS61C · 11 min
- [Weekly Lecture 10.LIVE - Cache](https://www.youtube.com/watch?v=onXu1hSr6Hs) — UC Berkeley · CS61C · 1 h 2 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Caches: use Venus’s cache simulator to compare direct-mapped and set-associative caches on a matrix transpose.

<a id="week-89"></a>

#### Week 89 · part 4 of 8

- [Lecture 26.1 - Caches III: Direct Mapped Example](https://www.youtube.com/watch?v=-OtUM6j6_xE) — UC Berkeley · CS61C · 15 min
- [Lecture 26.2 - Caches III: Writes, Block Sizes, Misses](https://www.youtube.com/watch?v=DiH8xtQeCJA) — UC Berkeley · CS61C · 25 min
- [Lecture 26.3 - Caches III: Fully Associative Caches](https://www.youtube.com/watch?v=-7TxNYUeFng) — UC Berkeley · CS61C · 10 min
- [Lecture 27.1 - Caches IV: Set-Associative Caches](https://www.youtube.com/watch?v=B4XiuH0kdEk) — UC Berkeley · CS61C · 9 min
- [Lecture 27.2 - Caches IV: Block Replacement with Example](https://www.youtube.com/watch?v=a-ejTer1Ijg) — UC Berkeley · CS61C · 16 min
- [Lecture 27.3 - Caches IV: Average Memory Access Time (AMAT)](https://www.youtube.com/watch?v=pCZUG0TzwjE) — UC Berkeley · CS61C · 15 min
- [Lecture 27.4 - Caches IV: Actual CPUs](https://www.youtube.com/watch?v=isEHXkkPtE4) — UC Berkeley · CS61C · 9 min
- [Lecture 28.1 - OS & Virtual Memory Intro: Intro](https://www.youtube.com/watch?v=wyIVDnsG8g0) — UC Berkeley · CS61C · 11 min
- [Lecture 28.2 - OS & Virtual Memory Intro: Operating System Basics](https://www.youtube.com/watch?v=1mZ-ztcwbZk) — UC Berkeley · CS61C · 21 min
- [Lecture 28.3 - OS & Virtual Memory Intro: Operating System Functions](https://www.youtube.com/watch?v=NeGAhZzmCVg) — UC Berkeley · CS61C · 25 min

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Cache-block a matrix multiply in C and measure the speed-up.

<a id="week-90"></a>

#### Week 90 · part 5 of 8

- [Lecture 29.1 - Virtual Memory I: Virtual Memory Concepts](https://www.youtube.com/watch?v=GxVWKgQsNBU) — UC Berkeley · CS61C · 16 min
- [Lecture 29.2 - Virtual Memory I: Physical Memory and Storage](https://www.youtube.com/watch?v=MJwBmN8L2Lo) — UC Berkeley · CS61C · 16 min
- [Lecture 29.3 - Virtual Memory I: Memory Manager](https://www.youtube.com/watch?v=jpMigarDfh4) — UC Berkeley · CS61C · 7 min
- [Lecture 29.4 - Virtual Memory I: Paged Memory](https://www.youtube.com/watch?v=0VQu0e8A8e4) — UC Berkeley · CS61C · 13 min
- [Lecture 29.5 - Virtual Memory I: Page Faults](https://www.youtube.com/watch?v=Rc73MpGzZuM) — UC Berkeley · CS61C · 13 min
- [Lecture 30.1 - Virtual Memory II: Hierarchical Page Tables](https://www.youtube.com/watch?v=GProRp1gjj0) — UC Berkeley · CS61C · 13 min
- [Lecture 30.2 - Virtual Memory II: Translation Lookaside Buffers (TLB)](https://www.youtube.com/watch?v=FAonDF1VgUQ) — UC Berkeley · CS61C · 14 min
- [Lecture 30.3 - Virtual Memory II: TLBs in Datapath](https://www.youtube.com/watch?v=eVIsejli9hU) — UC Berkeley · CS61C · 11 min
- [Lecture 30.4 - Virtual Memory II: VM Performance](https://www.youtube.com/watch?v=TO_oTALe3KM) — UC Berkeley · CS61C · 11 min
- [Lecture 31.1 - I/O: I/O Devices](https://www.youtube.com/watch?v=RwF5xnx5Bxo) — UC Berkeley · CS61C · 9 min
- [Lecture 31.2 - I/O: I/O Polling](https://www.youtube.com/watch?v=YAGUDlm4Vpw) — UC Berkeley · CS61C · 9 min
- [Lecture 31.3 - I/O: I/O Interrupts](https://www.youtube.com/watch?v=742FE56AIoA) — UC Berkeley · CS61C · 6 min
- [Lecture 31.4 - I/O: DMA](https://www.youtube.com/watch?v=AyohCIDXjhg) — UC Berkeley · CS61C · 9 min

*2 h 28 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Virtual memory: translate 5 addresses through a 2-level page table; explain what the OS does on a page fault.

<a id="week-91"></a>

#### Week 91 · part 6 of 8

- [Lecture 31.5 - I/O: Networking](https://www.youtube.com/watch?v=f15aji-T0Iw) — UC Berkeley · CS61C · 9 min
- [Lecture 32.1 - Flynn Taxonomy, SIMD Instructions: Parallelism](https://www.youtube.com/watch?v=e9wOiuF6R7U) — UC Berkeley · CS61C · 8 min
- [Lecture 32.2 - Flynn Taxonomy, SIMD Instructions: Matrix Multiplication](https://www.youtube.com/watch?v=_z_0l6FmnbU) — UC Berkeley · CS61C · 8 min
- [Lecture 32.3 - Flynn Taxonomy, SIMD Instructions: Flynn's Taxonomy](https://www.youtube.com/watch?v=sbXviUwXRxA) — UC Berkeley · CS61C · 10 min
- [Lecture 32.4 - Flynn Taxonomy, SIMD Instructions: SIMD Architectures](https://www.youtube.com/watch?v=pSkO2Fi9Q0o) — UC Berkeley · CS61C · 13 min
- [Lecture 32.5 - Flynn Taxonomy, SIMD Instructions: SIMD Array Processing](https://www.youtube.com/watch?v=MHIrM4VFzBk) — UC Berkeley · CS61C · 8 min
- [Lecture 32.6 - Flynn Taxonomy, SIMD Instructions: Matrix Multiply Example](https://www.youtube.com/watch?v=V-uBL49SFK0) — UC Berkeley · CS61C · 9 min
- [Lecture 33.1 - Thread-Level Parallelism I: Parallel Computer Architectures](https://www.youtube.com/watch?v=iPRzpX4MKj8) — UC Berkeley · CS61C · 12 min
- [Lecture 33.2 - Thread-Level Parallelism I: Multicore](https://www.youtube.com/watch?v=Fern5BEcdlg) — UC Berkeley · CS61C · 16 min
- [Lecture 33.3 - Thread-Level Parallelism I: Threads](https://www.youtube.com/watch?v=86m2GDIlcxA) — UC Berkeley · CS61C · 18 min
- [Lecture 33.4 - Thread-Level Parallelism I: Multithreading](https://www.youtube.com/watch?v=_ZL8Z81yI5w) — UC Berkeley · CS61C · 12 min
- [Lecture 34.1 - Thread-Level Parallelism II: Parallel Programming Languages](https://www.youtube.com/watch?v=vyTwKNWKpLw) — UC Berkeley · CS61C · 5 min
- [Lecture 34.2 - Thread-Level Parallelism II: OpenMP](https://www.youtube.com/watch?v=--GhW3gvalE) — UC Berkeley · CS61C · 12 min

*2 h 21 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** I/O: compare polling, interrupts and DMA for a 1 GB/s device. Write a SIMD (Intel intrinsics) dot product.

<a id="week-92"></a>

#### Week 92 · part 7 of 8

- [Lecture 34.3 - Thread-Level Parallelism II: Computing Pi](https://www.youtube.com/watch?v=bqdaOK9mHeU) — UC Berkeley · CS61C · 15 min
- [Lecture 34.4 - Thread-Level Parallelism II: Synchronization](https://www.youtube.com/watch?v=Eumrdr9Oqys) — UC Berkeley · CS61C · 7 min
- [Lecture 35.1 - Thread-Level Parallelism III: Hardware Synchronization](https://www.youtube.com/watch?v=tJ9dqPYGb4E) — UC Berkeley · CS61C · 22 min
- [Lecture 35.2 - Thread-Level Parallelism III: Shared Memory and Caches](https://www.youtube.com/watch?v=zSONGMSsMgM) — UC Berkeley · CS61C · 7 min
- [Lecture 35.3 - Thread-Level Parallelism III: Cache Coherency](https://www.youtube.com/watch?v=tf3rSHDsevM) — UC Berkeley · CS61C · 19 min
- [Lecture 36.1 - MapReduce, Spark: Amdahl's Law](https://www.youtube.com/watch?v=QS9b7UDSXr4) — UC Berkeley · CS61C · 9 min
- [Lecture 36.2 - MapReduce, Spark: Request-Level and Data-Level Parallelism](https://www.youtube.com/watch?v=Z2K9ftXtrBU) — UC Berkeley · CS61C · 9 min
- [Lecture 36.3 - MapReduce, Spark: MapReduce](https://www.youtube.com/watch?v=reRH2593ONc) — UC Berkeley · CS61C · 23 min
- [Lecture 36.4 - MapReduce, Spark: Spark](https://www.youtube.com/watch?v=FGIyKRHb8yk) — UC Berkeley · CS61C · 12 min
- [Lecture 37.1 - Data Centers, Cloud Computing (WSC): Eras of Computing Hardware](https://www.youtube.com/watch?v=y6hecE4q5j8) — UC Berkeley · CS61C · 6 min
- [Lecture 37.2 - Data Centers, Cloud Computing (WSC): Warehouse Scale Computers](https://www.youtube.com/watch?v=E6BjeWvwVVo) — UC Berkeley · CS61C · 26 min

*2 h 34 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Parallelise the dot product with OpenMP; avoid false sharing; measure speed-up against Amdahl’s law.

<a id="week-93"></a>

#### Week 93 · part 8 of 8

- [Lecture 37.3 - Data Centers, Cloud Computing (WSC): Power Usage Effectiveness (PUE)](https://www.youtube.com/watch?v=ahMEJs3pa3Q) — UC Berkeley · CS61C · 18 min
- [Lecture 38.1 - Dependability- Parity, ECC, RAID: Intro](https://www.youtube.com/watch?v=WF98cOaPRbE) — UC Berkeley · CS61C · 7 min
- [Lecture 38.2 - Dependability- Parity, ECC, RAID: Dependability Metrics](https://www.youtube.com/watch?v=XE3C-F_VrTc) — UC Berkeley · CS61C · 16 min
- [Lecture 38.3 - Dependability- Parity, ECC, RAID: Error Detection](https://www.youtube.com/watch?v=ZNyAHSSaFTo) — UC Berkeley · CS61C · 15 min
- [Lecture 38.4 - Dependability- Parity, ECC, RAID: Error Detection and Correction](https://www.youtube.com/watch?v=G6ZJGTjp5j0) — UC Berkeley · CS61C · 7 min
- [Lecture 38.5 - Dependability- Parity, ECC, RAID: ECC Example](https://www.youtube.com/watch?v=_vRmS2Zarxg) — UC Berkeley · CS61C · 10 min
- [Lecture 38.6 - Dependability- Parity, ECC, RAID: Redundancy with RAID](https://www.youtube.com/watch?v=6Ui12_GUikU) — UC Berkeley · CS61C · 15 min
- [Lecture 39.LIVE - GPU Guest Lecture with James Percy ](https://www.youtube.com/watch?v=xdcW52tEPfE) — UC Berkeley · CS61C · 51 min

*2 h 18 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Hamming ECC and RAID: encode and correct a single-bit error by hand. Deliverable for Course 5: a written walk-through of how one C program executes on the hardware.

<a id="phase-deep"></a>

## Deep dives: memory, multicore, I/O & SoC, reliability, security

*Checklist topics · weeks 94–110 (17 weeks)*

**Deliverable:** You have covered the checklist topics that the eight courses only touch on: memory technologies, cache coherence, multicore, I/O, SoC integration, reliability and hardware security.

Each block builds on the RV32I core you finished in Course 4: by the end it has memory-mapped peripherals, interrupts and ECC.

### Memory technologies: SRAM, DRAM, flash, HBM — weeks 94–96

<a id="week-94"></a>

#### Week 94 · part 1 of 3

- [How does computer memory work?](https://www.youtube.com/watch?v=7J7X7aZvMXQ) — Branch Education · 36 min
- [Lecture 8a: SRAM - Introduction](https://www.youtube.com/watch?v=Ji2Tu7Oktaw) — Adi Teman · Digital Integrated Circuits · 20 min
- [Lecture 8b: The 6T SRAM Bitcell](https://www.youtube.com/watch?v=P78GNkk_00s) — Adi Teman · Digital Integrated Circuits · 23 min
- [Lecture 8c: 6T SRAM Operation](https://www.youtube.com/watch?v=leosGXihlVI) — Adi Teman · Digital Integrated Circuits · 23 min
- [Lecture 11b: Read Only Memory (ROM)](https://www.youtube.com/watch?v=jhgiGfb6-ew) — Adi Teman · Digital Integrated Circuits · 16 min

*1 h 58 min of video this week (≈ 1 h 34 min at 1.25×)*

- **Do:** Draw a 6T SRAM cell and explain read stability vs. write ability. Write a byte-enabled synchronous SRAM model in Verilog.

<a id="week-95"></a>

#### Week 95 · part 2 of 3

- [Lecture 11c: Dynamic RAM (DRAM)](https://www.youtube.com/watch?v=mFF5bd_7dlw) — Adi Teman · Digital Integrated Circuits · 19 min
- [Lecture 11d: Non-Volatile Memory (NVM)](https://www.youtube.com/watch?v=Vxo66KoyxNM) — Adi Teman · Digital Integrated Circuits · 22 min
- [How do SSDs work? (NAND flash inside)](https://www.youtube.com/watch?v=5Mh3o886qpg) — Branch Education · 18 min
- [The Special Memory Powering the AI Revolution](https://www.youtube.com/watch?v=yAw63F1W_Us) — Asianometry · 13 min
- [Lecture 16: Flash Memory and Solid-State Drives](https://www.youtube.com/watch?v=3QxunKWbNiI) — ETH Zürich · Computer Architecture 2025 · 49 min · watch 0:00 → 49:00

*2 h 1 min of video this week (≈ 1 h 37 min at 1.25×)*

- **Do:** DRAM: sketch activate → read → precharge and look up tRCD, CL and tRP for one DDR4 or DDR5 part. Explain why DRAM needs refresh.

<a id="week-96"></a>

#### Week 96 · part 3 of 3

- [Lecture 16: Flash Memory and Solid-State Drives](https://www.youtube.com/watch?v=3QxunKWbNiI&t=2940s) — ETH Zürich · Computer Architecture 2025 · 2 h 1 min · watch 49:00 → 2:50:22

*2 h 1 min of video this week (≈ 1 h 37 min at 1.25×)*

- **Do:** Flash and HBM: make a table comparing DDR5, GDDR6, HBM3 and NAND flash (bandwidth, latency, capacity, interface width).

### Cache coherence & multicore: MESI/MOESI, synchronisation, interconnects, NUMA — weeks 97–101

- [Stanford CS149 2023 playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rMp7MTFr4hQsDEcX7Bx6Odp)

<a id="week-97"></a>

#### Week 97 · part 1 of 5

- [Lecture 2 - A Modern Multi-Core Processor](https://www.youtube.com/watch?v=CKmNpAO5rS4) — Stanford · CS149 · 1 h 16 min
- [Lecture 11 - Cache Coherence](https://www.youtube.com/watch?v=lrCfG2CPDEw) — Stanford · CS149 · 1 h · watch 0:00 → 1:00:00

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Explain why a multicore needs coherence, with a two-core example that breaks without it.

<a id="week-98"></a>

#### Week 98 · part 2 of 5

- [Lecture 11 - Cache Coherence](https://www.youtube.com/watch?v=lrCfG2CPDEw&t=3600s) — Stanford · CS149 · 21 min · watch 1:00:00 → 1:20:37
- [Lecture 12 - Memory Consistency](https://www.youtube.com/watch?v=nFXWmo9MFiY) — Stanford · CS149 · 1 h 19 min
- [Lecture 13 - Fine-Grained Synchronization and Lock-Free Programming](https://www.youtube.com/watch?v=GA1ObImqaMo) — Stanford · CS149 · 36 min · watch 0:00 → 36:00

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Draw the MSI, MESI and MOESI state diagrams; trace a shared counter bouncing between two cores.

<a id="week-99"></a>

#### Week 99 · part 3 of 5

- [Lecture 13 - Fine-Grained Synchronization and Lock-Free Programming](https://www.youtube.com/watch?v=GA1ObImqaMo&t=2160s) — Stanford · CS149 · 40 min · watch 36:00 → 1:15:48
- [4 2 4 MESI and MOESI Protocols](https://www.youtube.com/watch?v=nrzT044qNIc) — Prof. Dr. Ben H. Juurlink · 10 min
- [Lecture 21: Multiprocessors II, Memory Ordering and Cache Coherence](https://www.youtube.com/watch?v=T2LxWfefhsc) — ETH Zürich · Computer Architecture 2025 · 1 h 26 min · watch 0:00 → 1:26:00

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Memory consistency: show a litmus test that sequential consistency forbids but TSO allows.

<a id="week-100"></a>

#### Week 100 · part 4 of 5

- [Lecture 21: Multiprocessors II, Memory Ordering and Cache Coherence](https://www.youtube.com/watch?v=T2LxWfefhsc&t=5160s) — ETH Zürich · Computer Architecture 2025 · 1 h 24 min · watch 1:26:00 → 2:50:07
- [Lecture 23: Interconnects](https://www.youtube.com/watch?v=yDnAJfiPY-E) — ETH Zürich · Computer Architecture 2025 · 52 min · watch 0:00 → 52:00

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Write a spinlock with test-and-set and a ticket lock in C with atomics; measure them with 1–8 threads.

<a id="week-101"></a>

#### Week 101 · part 5 of 5

- [Lecture 23: Interconnects](https://www.youtube.com/watch?v=yDnAJfiPY-E&t=3120s) — ETH Zürich · Computer Architecture 2025 · 1 h 55 min · watch 52:00 → 2:47:20
- [What is NUMA?](https://www.youtube.com/watch?v=M-Q02b5uvfY) — Level1Techs · 22 min

*2 h 17 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** Interconnects and NUMA: compare a bus, ring, mesh and crossbar. On any Linux machine run lscpu and numactl --hardware and explain the output.

### I/O architecture & SoC design: buses, MMIO, interrupts, DMA, peripherals — weeks 102–105

- [ZipCPU: Building an AXI-Lite slave the easy way](https://zipcpu.com/blog/2020/03/08/easyaxil.html)
- [Adi Teman SoC 101 full playlist](https://www.youtube.com/playlist?list=PLZU5hLL_713ygweO3b_9KiZUJuEI7I5yK)

<a id="week-102"></a>

#### Week 102 · part 1 of 4

- [Lecture 4a: On-Chip Interconnect](https://www.youtube.com/watch?v=fNs4I78YLng) — Adi Teman · SoC 101 · 8 min
- [Lecture 4b: Connecting with Peripherals](https://www.youtube.com/watch?v=24MRbfxmyvw) — Adi Teman · SoC 101 · 19 min
- [Lecture 4c: Simple Bus Operation](https://www.youtube.com/watch?v=EZrl33ZeOKI) — Adi Teman · SoC 101 · 15 min
- [Lecture 4d: Higher Performance Buses](https://www.youtube.com/watch?v=Njvk_YuqIiE) — Adi Teman · SoC 101 · 21 min
- [Lecture 5a: Communicating with Peripherals (or "How to build a router")](https://www.youtube.com/watch?v=dKc0DwbAXjI) — Adi Teman · SoC 101 · 16 min
- [Lecture 5b: Offloading the CPU](https://www.youtube.com/watch?v=GHFrt55Q7Ls) — Adi Teman · SoC 101 · 10 min
- [Lecture 5c: Dealing with Faster Interfaces](https://www.youtube.com/watch?v=8c-YmCHkG0Y) — Adi Teman · SoC 101 · 10 min
- [Lecture 5d: More Offloading](https://www.youtube.com/watch?v=ltM8HL_DSnI) — Adi Teman · SoC 101 · 12 min
- [Lecture 5e: Memory](https://www.youtube.com/watch?v=CBTmPL7CPb0) — Adi Teman · SoC 101 · 11 min
- [Lecture 5f: Finishing our Design](https://www.youtube.com/watch?v=8n-O6Z8LIVk) — Adi Teman · SoC 101 · 9 min
- [Lecture 7c: Interrupt Handling](https://www.youtube.com/watch?v=hP_s07YZK8s) — Adi Teman · SoC 101 · 15 min

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Memory-mapped I/O: add a UART, GPIO and timer to your RV32I at fixed addresses; print "hello" from C.

<a id="week-103"></a>

#### Week 103 · part 2 of 4

- [Lecture 8b: The Boot Sequence](https://www.youtube.com/watch?v=GAQy1yfh5Uo) — Adi Teman · SoC 101 · 14 min
- [How CPUs Interact with So Many Different Devices](https://www.youtube.com/watch?v=tadUeiNe5-g) — Core Dumped · 23 min
- [Memory Mapped IO vs Port Mapped IO (Animation)](https://www.youtube.com/watch?v=bY6NQb10AaI) — BitLemon · 6 min
- [Hardware interrupts](https://www.youtube.com/watch?v=DlEa8kd7n3Q) — Ben Eater · 28 min
- [Arm training – Introduction to the AMBA AXI protocol](https://www.youtube.com/watch?v=fQc0YEAV6Dw) — Arm® · 3 min
- [AMBA Protocols APB, AHB, AXI, ACE, CHI \| Overview, Applications, Limitations](https://www.youtube.com/watch?v=xEKX5VRQrM4) — Explore VLSI · 12 min
- [Introduction to FPGA Part 11 - RISC-V Softcore Processor](https://www.youtube.com/watch?v=gJno9TloDj8) — DigiKey · Intro to FPGA · 23 min
- [Introduction to FPGA Part 12 - RISC-V Custom Peripheral](https://www.youtube.com/watch?v=DtAwbKqLA5Y) — DigiKey · Intro to FPGA · 24 min

*2 h 13 min of video this week (≈ 1 h 46 min at 1.25×)*

- **Do:** Interrupts: add mtvec, mepc, mcause and a timer interrupt to your core; handle it in an assembly trap handler.

<a id="week-104"></a>

#### Week 104 · part 3 of 4

Project week: no new videos.

- **Do:** Bus protocols: read the ZipCPU AXI-Lite article and build an AXI4-Lite slave register block in Verilog with a testbench.

<a id="week-105"></a>

#### Week 105 · part 4 of 4

Project week: no new videos.

- **Do:** SoC integration: put your core, a simple bus, RAM, UART and timer into one top level; add a simple DMA engine that copies a buffer and raises an interrupt when done.

### Reliability: error correction & fault tolerance — weeks 106–107

<a id="week-106"></a>

#### Week 106 · part 1 of 2

- [But what are Hamming codes? The origin of error correction](https://www.youtube.com/watch?v=X8jsijhllIA) — 3Blue1Brown · 20 min
- [Hamming codes part 2: The one-line implementation](https://www.youtube.com/watch?v=b3NxrZOu_CE) — 3Blue1Brown · 17 min
- [What is error correction? Hamming codes in hardware](https://www.youtube.com/watch?v=h0jloehRKas) — Ben Eater · 37 min
- [Lecture 12: Memory Robustness I](https://www.youtube.com/watch?v=uqV-43ysc44) — ETH Zürich · Computer Architecture 2025 · 39 min · watch 0:00 → 39:00

*1 h 53 min of video this week (≈ 1 h 30 min at 1.25×)*

- **Do:** Implement a SECDED Hamming (72,64) encoder/decoder in Verilog; a testbench flips every single bit and every pair and checks the results.

<a id="week-107"></a>

#### Week 107 · part 2 of 2

- [Lecture 12: Memory Robustness I](https://www.youtube.com/watch?v=uqV-43ysc44&t=2340s) — ETH Zürich · Computer Architecture 2025 · 1 h 52 min · watch 39:00 → 2:31:04

*1 h 52 min of video this week (≈ 1 h 30 min at 1.25×)*

- **Do:** Add ECC to your SRAM model. Implement a triple-modular-redundancy (TMR) voter and inject faults in simulation.

### Hardware security: side channels, isolation, secure architecture — weeks 108–110

- [Spectre & Meltdown papers](https://spectreattack.com/)
- [ChipWhisperer docs (power-analysis tutorials)](https://chipwhisperer.readthedocs.io/)

<a id="week-108"></a>

#### Week 108 · part 1 of 3

- [Spectre Attacks Exploiting Speculative Execution](https://www.youtube.com/watch?v=zOvBHxMjNls) — IEEE Symposium on Security and Privacy · 21 min
- [The Story of RowHammer — Onur Mutlu (UBC talk)](https://www.youtube.com/watch?v=kH-tx9Q4jhs) — Onur Mutlu Lectures · 1 h 28 min

*1 h 49 min of video this week (≈ 1 h 27 min at 1.25×)*

- **Do:** Read the Spectre paper (spectreattack.com) sections 1–4. Explain why speculative execution leaks through the cache.

<a id="week-109"></a>

#### Week 109 · part 2 of 3

- [Introduction to Side-Channel Power Analysis (SCA, DPA)](https://www.youtube.com/watch?v=OlX-p4AGhWs) — Colin O'Flynn · 1 h 9 min
- [Trusted Execution Environments: A Technical Overview of Intel SGX, Arm TrustZone, and RISC-V PMP](https://www.youtube.com/watch?v=MREwcSo0uz4) — The Linux Foundation · 30 min
- [Stanford Seminar - Thunderclap & CHERI (Capability Hardware-Enhanced RISC Instructions)](https://www.youtube.com/watch?v=I5Dfbh5Ni3k) — Stanford Online · 1 h 2 min

*2 h 41 min of video this week (≈ 2 h 9 min at 1.25×)*

- **Do:** Write a C password check that exits early and one that runs in constant time; measure the timing difference (a timing side channel).

<a id="week-110"></a>

#### Week 110 · part 3 of 3

Project week: no new videos.

- **Do:** Isolation: add machine and user privilege modes plus a simple physical-memory-protection (PMP-style) region check to your core; show that user code cannot touch the UART.

<a id="phase-cuda"></a>

## NVIDIA CUDA & AI hardware

*Course 6 · Advanced · weeks 111–124 (14 weeks)*

**Deliverable:** A parallel computing accelerator prototype: optimised CUDA kernels (GEMM or convolution) with roofline analysis, plus a systolic-array matrix engine in Verilog.

No GPU at home? Google Colab gives a free NVIDIA GPU for CUDA C via nvcc. The OLCF/NVIDIA CUDA Training Series adds official exercises.

### GPU programming with CUDA — weeks 111–120

- [Google Colab (free GPU)](https://colab.research.google.com/)
- [OLCF / NVIDIA CUDA Training Series (recordings, slides, exercises)](https://www.olcf.ornl.gov/cuda-training-series/)
- [CUDA documentation](https://docs.nvidia.com/cuda/)

<a id="week-111"></a>

#### Week 111 · part 1 of 10

- [Nvidia CUDA in 100 Seconds](https://www.youtube.com/watch?v=pPStdjuYzSI) — Fireship · 3 min
- [Lecture 7 - GPU architecture and CUDA Programming](https://www.youtube.com/watch?v=qQTDF0CBoxE) — Stanford · CS149 · 1 h 19 min
- [Lecture 8 - Data-Parallel Thinking](https://www.youtube.com/watch?v=Ba3TqxSgnTk) — Stanford · CS149 · 1 h 5 min · watch 0:00 → 1:05:00

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Set up Colab with a GPU runtime; compile and run a hello-world kernel with nvcc.

<a id="week-112"></a>

#### Week 112 · part 2 of 10

- [Lecture 8 - Data-Parallel Thinking](https://www.youtube.com/watch?v=Ba3TqxSgnTk&t=3900s) — Stanford · CS149 · 13 min · watch 1:05:00 → 1:17:49
- [CUDA Programming Course – High-Performance Computing with GPUs](https://www.youtube.com/watch?v=86FAWCzIe_4) — freeCodeCamp.org · 2 h 14 min · watch 0:00 → 2:14:00

*2 h 27 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Vector add and SAXPY; check results and time host↔device copies.

<a id="week-113"></a>

#### Week 113 · part 3 of 10

- [CUDA Programming Course – High-Performance Computing with GPUs](https://www.youtube.com/watch?v=86FAWCzIe_4&t=8040s) — freeCodeCamp.org · 2 h 27 min · watch 2:14:00 → 4:41:00

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Naive matrix multiply; compute its arithmetic intensity.

<a id="week-114"></a>

#### Week 114 · part 4 of 10

- [CUDA Programming Course – High-Performance Computing with GPUs](https://www.youtube.com/watch?v=86FAWCzIe_4&t=16860s) — freeCodeCamp.org · 2 h 27 min · watch 4:41:00 → 7:08:00

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Shared-memory tiled matrix multiply; measure GFLOP/s.

<a id="week-115"></a>

#### Week 115 · part 5 of 10

- [CUDA Programming Course – High-Performance Computing with GPUs](https://www.youtube.com/watch?v=86FAWCzIe_4&t=25680s) — freeCodeCamp.org · 2 h 27 min · watch 7:08:00 → 9:35:00

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Parallel reduction with warp shuffles (OLCF session “Atomics, Reductions, and Warp Shuffle”).

<a id="week-116"></a>

#### Week 116 · part 6 of 10

- [CUDA Programming Course – High-Performance Computing with GPUs](https://www.youtube.com/watch?v=86FAWCzIe_4&t=34500s) — freeCodeCamp.org · 2 h 20 min · watch 9:35:00 → 11:55:11

*2 h 20 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Streams and overlap of copy and compute (OLCF “CUDA Concurrency”).

<a id="week-117"></a>

#### Week 117 · part 7 of 10

- [Lecture 30: GPU Programming](https://www.youtube.com/watch?v=tS9LuF6-1-c) — ETH Zürich · Computer Architecture 2025 · 2 h 33 min

*2 h 33 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Compare your GEMM with cuBLAS; profile with Nsight Compute and place it on a roofline.

<a id="week-118"></a>

#### Week 118 · part 8 of 10

Project week: no new videos.

- **Do:** Prototype: pick GEMM or 2-D convolution and plan an optimised version (tiling, register blocking, vectorised loads).

<a id="week-119"></a>

#### Week 119 · part 9 of 10

Project week: no new videos.

- **Do:** Prototype: implement and verify against a CPU reference; sweep tile sizes.

<a id="week-120"></a>

#### Week 120 · part 10 of 10

Project week: no new videos.

- **Do:** Prototype: write up speed-ups, roofline position and bottlenecks. Deliverable for Course 6: parallel computing accelerator prototype.

### AI hardware: systolic arrays, matrix engines, dataflow — weeks 121–124

<a id="week-121"></a>

#### Week 121 · part 1 of 4

- [Lecture 28: Systolic Array Architectures](https://www.youtube.com/watch?v=jll-Xc9Gpnw) — ETH Zürich · Computer Architecture 2025 · 43 min
- [Lecture 10 - Efficiently Evaluating DNNs on GPUs](https://www.youtube.com/watch?v=qbKtU0X6-WU) — Stanford · CS149 · 1 h 20 min

*2 h 3 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** Simulate a 4×4 systolic array for matrix multiply on paper, cycle by cycle.

<a id="week-122"></a>

#### Week 122 · part 2 of 4

- [Lecture 18 - Hardware Specialization](https://www.youtube.com/watch?v=2tAb3EgyjNw) — Stanford · CS149 · 1 h 12 min
- [Efficient Computing for Deep Learning, Robotics, and AI — Vivienne Sze (MIT)](https://www.youtube.com/watch?v=WbLQqPw_n88) — Lex Fridman · 1 h 19 min

*2 h 31 min of video this week (≈ 2 h at 1.25×)*

- **Do:** Build a 4×4 output-stationary systolic array in Verilog; check it against numpy results.

<a id="week-123"></a>

#### Week 123 · part 3 of 4

- [Design for Highly Flexible and Energy-Efficient Deep Neural Network Accelerators \[Yu-Hsin Chen\]](https://www.youtube.com/watch?v=brhOo-_7NS4) — MIT EEMS Group - PI: Vivienne Sze · 1 h 9 min
- [How to Evaluate Efficient Deep Neural Network Approaches](https://www.youtube.com/watch?v=HTu7RokJsxc) — MIT EEMS Group - PI: Vivienne Sze · 40 min
- [TPU V4 and Trends in Accelerator Hardware - Mike Hutton](https://www.youtube.com/watch?v=osurjQmKrys) — Spatial ML Seminar Series · 46 min

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Compare weight-, output- and row-stationary dataflows for a 3×3 convolution: count memory reads for each.

<a id="week-124"></a>

#### Week 124 · part 4 of 4

Project week: no new videos.

- **Do:** Connect your systolic array to your SoC as a memory-mapped accelerator and drive it from C on your RV32I.

<a id="phase-verif"></a>

## SystemVerilog & verification

*Course 7 · Advanced engineering · weeks 125–135 (11 weeks)*

**Deliverable:** A verified processor: constrained-random testbench, assertions, functional coverage with a closure report, a UVM environment and formal proofs on your RV32I.

Icarus Verilog does not run UVM or most SystemVerilog classes. Use EDA Playground (free account, industry simulators) and SymbiYosys for formal.

### Testbenches, assertions, coverage, UVM and formal — weeks 125–135

- [ChipVerify SystemVerilog tutorial](https://www.chipverify.com/tutorials/systemverilog)
- [ChipVerify UVM tutorial](https://www.chipverify.com/tutorials/uvm)
- [EDA Playground](https://www.edaplayground.com/)
- [SymbiYosys (formal) docs](https://symbiyosys.readthedocs.io/)
- [Verification Academy (free account)](https://verificationacademy.com/)
- [RISC-V architecture tests](https://github.com/riscv-non-isa/riscv-arch-test)
- [riscv-dv random instruction generator](https://github.com/chipsalliance/riscv-dv)
- [cocotb (Python testbenches)](https://www.cocotb.org/)

<a id="week-125"></a>

#### Week 125 · part 1 of 11

- [SV in 5 min: 01 Introduction](https://www.youtube.com/watch?v=vdxLXnKyCTE) — Open Logic · 5 min
- [SV in 5 min: 01a Hello World](https://www.youtube.com/watch?v=OVUB785bdwY) — Open Logic · 5 min
- [SV in 5 min: 02 Hardware and Signal](https://www.youtube.com/watch?v=_QjZ06eg3cY) — Open Logic · 5 min
- [SV in 5 min: 03 Numerical Variables](https://www.youtube.com/watch?v=xVauZQLJtZs) — Open Logic · 5 min
- [SV in 5 min: 04 Enumeration](https://www.youtube.com/watch?v=nqMosyjoXNE) — Open Logic · 5 min
- [SV in 5 min: 05 String](https://www.youtube.com/watch?v=IeoYmCQE33Q) — Open Logic · 5 min
- [SV in 5 min: 06 Structure](https://www.youtube.com/watch?v=I-tTaHKdnD4) — Open Logic · 5 min
- [SV in 5 min: 07 Fixed Size Array](https://www.youtube.com/watch?v=nZVwtfyWaM8) — Open Logic · 5 min
- [SV in 5 min: 08 Variable Size Array](https://www.youtube.com/watch?v=VfqM99jFyeU) — Open Logic · 5 min
- [SV in 5 min: 09 Function and Task](https://www.youtube.com/watch?v=_50vBqfxoVM) — Open Logic · 5 min
- [SV in 5 min: 09a Function / Task Argument](https://www.youtube.com/watch?v=iXANm7mqhE4) — Open Logic · 5 min
- [SV in 5 min: 10 Threads, fork, join, join_any, join_none](https://www.youtube.com/watch?v=qXh0_Zovm5g) — Open Logic · 5 min
- [SV in 5 min: 11 Events](https://www.youtube.com/watch?v=yoQpeVo1k8w) — Open Logic · 5 min
- [SV in 5 min: 12 Class Basic](https://www.youtube.com/watch?v=Eqf1xDokm2Y) — Open Logic · 5 min
- [SV in 5 min: 12a Class Members Attribute](https://www.youtube.com/watch?v=WPBX2nmFuP0) — Open Logic · 5 min
- [SV in 5 min: 12b Class Pointer](https://www.youtube.com/watch?v=20zbe1dtjv4) — Open Logic · 5 min
- [SV in 5 min: 12c Class Randomization](https://www.youtube.com/watch?v=n1qcoE5fTEU) — Open Logic · 5 min
- [SV in 5 min: 12d Class Inheritance](https://www.youtube.com/watch?v=OpYPdGflV0s) — Open Logic · 5 min
- [SV in 5 min: 12e Class Polymorphism](https://www.youtube.com/watch?v=ChKNWUCsces) — Open Logic · 5 min
- [SV in 5 min: 13 covergroup and coverpoint](https://www.youtube.com/watch?v=iF2B0hcdbuU) — Open Logic · 5 min
- [SV in 5 min: 13a coverpoint bins](https://www.youtube.com/watch?v=ogKqZrwBv6Q) — Open Logic · 5 min
- [SV in 5 min: 14 interface](https://www.youtube.com/watch?v=i9YdkKJ2vl0) — Open Logic · 5 min
- [SV in 5 min: 15 virtual interface](https://www.youtube.com/watch?v=-QQuV23RWtM) — Open Logic · 5 min
- [SV in 5 min: 16 Program & Scheduling Semantics](https://www.youtube.com/watch?v=hYD7L27Wnbc) — Open Logic · 5 min
- [SV in 5 min: 16a - Non Blocking Assignment](https://www.youtube.com/watch?v=cnO7DfP8nA4) — Open Logic · 5 min
- [SV in 5 min: 17 Assertion and Property](https://www.youtube.com/watch?v=ysCU6wi_Uvc) — Open Logic · 5 min
- [SV in 5 min: 17a Concurrent Assertions](https://www.youtube.com/watch?v=LoSbhTDTvm8) — Open Logic · 5 min
- [SV in 5 min: 18 - Cross Modules Reference](https://www.youtube.com/watch?v=EQMxEvAaxV8) — Open Logic · 5 min

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** SystemVerilog data types, arrays, tasks and threads: rewrite one old Verilog testbench in SV on EDA Playground.

<a id="week-126"></a>

#### Week 126 · part 2 of 11

- [SV in 5 min: 19 - Compiler Directives](https://www.youtube.com/watch?v=OhgnHaUoVzg) — Open Logic · 5 min
- [SV in 5 min: 20 - Package](https://www.youtube.com/watch?v=zTTcIfwAsHk) — Open Logic · 4 min
- [SV in 5 min: 21 - Simulation Options](https://www.youtube.com/watch?v=0E_7l80NVYo) — Open Logic · 5 min
- [SystemVerilog Classes 1: Basics](https://www.youtube.com/watch?v=U18k9TDP5uw) — Cadence · 9 min
- [SystemVerilog Classes 2: Static Members](https://www.youtube.com/watch?v=f2y9ioY7dDQ) — Cadence · 5 min
- [SystemVerilog Classes 3: Aggregate Classes](https://www.youtube.com/watch?v=uXNpcXVTELQ) — Cadence · 5 min
- [SystemVerilog Classes 4: Inheritance](https://www.youtube.com/watch?v=h_nXBnHTR4Q) — Cadence · 7 min
- [SystemVerilog Classes 5: Polymorphism](https://www.youtube.com/watch?v=KWCOxI0mL80) — Cadence · 8 min
- [SystemVerilog Classes 6: Virtual Methods and Classes](https://www.youtube.com/watch?v=FeyF___rXb4) — Cadence · 7 min
- [SystemVerilog Classes 7: Class Randomization](https://www.youtube.com/watch?v=Sth7Jays94g) — Cadence · 8 min
- [SystemVerilog Classes 8: Constraints](https://www.youtube.com/watch?v=fBApIYoyx7E) — Cadence · 9 min
- [Formal Verification 3: SystemVerilog Assertions](https://www.youtube.com/watch?v=QEW4DFs-hj4) — VLSI From Zero · 52 min
- [Functional Coverage Explained: Why 100% Can Still Miss the Bug \| SystemVerilog Covergroups](https://www.youtube.com/watch?v=xgg3iVhlmJE) — Through Iris · 10 min

*2 h 15 min of video this week (≈ 1 h 48 min at 1.25×)*

- **Do:** Classes and randomisation: class-based constrained-random testbench for your ALU with a scoreboard.

<a id="week-127"></a>

#### Week 127 · part 3 of 11

- [SystemVerilog Functional Coverage Part1 \| GrowDV full course](https://www.youtube.com/watch?v=lAO-LORCgRY) — VerifSudha · 1 h 14 min
- [Introduction to UVM - The Universal Verification Methodology for SystemVerilog](https://www.youtube.com/watch?v=imH4CFmVGWE) — Doulos · 10 min
- [First Steps with UVM Part 1](https://www.youtube.com/watch?v=qLr8ayWM_Ww) — Doulos · 24 min
- [First Steps with UVM Part 2](https://www.youtube.com/watch?v=FkclDiK4Oco) — Doulos · 16 min

*2 h 4 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** Assertions: write SVA properties for your pipeline (e.g. no write to x0, a stall holds the PC).

<a id="week-128"></a>

#### Week 128 · part 4 of 11

- [First Steps with UVM Part 3](https://www.youtube.com/watch?v=aXhHW000IeI) — Doulos · 25 min
- [Introducing Easier UVM](https://www.youtube.com/watch?v=NlUii8N-VXc) — Doulos · 14 min
- [Easier UVM - The Big Picture](https://www.youtube.com/watch?v=QnDgrLa3ng8) — Doulos · 21 min
- [Key Concepts of the Easier UVM Code Generator](https://www.youtube.com/watch?v=GD-wB0YCqtw) — Doulos · 22 min
- [Running Easier UVM in EDA Playground](https://www.youtube.com/watch?v=I217bueCHik) — Doulos · 20 min
- [Easier UVM - Components and Phases](https://www.youtube.com/watch?v=cqttMQkyj1g) — Doulos · 24 min

*2 h 5 min of video this week (≈ 1 h 40 min at 1.25×)*

- **Do:** Functional coverage: covergroups for opcode × operand corner cases; push coverage up by adjusting constraints.

<a id="week-129"></a>

#### Week 129 · part 5 of 11

- [Easier UVM - Configuration](https://www.youtube.com/watch?v=htjV2wURAfw) — Doulos · 30 min
- [TLM Connections in UVM](https://www.youtube.com/watch?v=a_2uqhgJV3U) — Doulos · 26 min
- [Easier UVM - Transaction Classes](https://www.youtube.com/watch?v=PpxCIHDfStw) — Doulos · 25 min
- [Easier UVM - Sequences](https://www.youtube.com/watch?v=CN04CkXyBCk) — Doulos · 27 min
- [Easier UVM - Tests](https://www.youtube.com/watch?v=p5HMDvue2DE) — Doulos · 30 min

*2 h 18 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** UVM: run the Doulos Easier UVM example; build agent, driver, monitor and sequence for your UART.

<a id="week-130"></a>

#### Week 130 · part 6 of 11

- [Easier UVM - Reporting](https://www.youtube.com/watch?v=EpSEwgymhzs) — Doulos · 33 min
- [Easier UVM - Register Layer](https://www.youtube.com/watch?v=8F5nLB5zL-0) — Doulos · 28 min
- [Easier UVM - Parameterized Interfaces](https://www.youtube.com/watch?v=etmxjI2GTYA) — Doulos · 21 min
- [Easier UVM - Scoreboards](https://www.youtube.com/watch?v=jJ7-bTi2Eyk) — Doulos · 17 min
- [Very Basic Introduction to Formal Verification](https://www.youtube.com/watch?v=9e7F1XhjhKw) — Robert Baruch · 47 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** UVM: scoreboard, configuration and the register layer for your AXI-Lite block.

<a id="week-131"></a>

#### Week 131 · part 7 of 11

- [Formal Verification 1: Why formal verification?](https://www.youtube.com/watch?v=rM7Dezk4XHI) — VLSI From Zero · 49 min
- [Formal Verification 2: Inside a formal tool](https://www.youtube.com/watch?v=SjFaf0oJFO0) — VLSI From Zero · 51 min
- [Formal Verification 4: Formal property verification](https://www.youtube.com/watch?v=QLv2ZsuOeIM) — VLSI From Zero · 54 min

*2 h 34 min of video this week (≈ 2 h 3 min at 1.25×)*

- **Do:** Formal: prove a FIFO with SymbiYosys (no overflow, no underflow, data in order).

<a id="week-132"></a>

#### Week 132 · part 8 of 11

Project week: no new videos.

- **Do:** Processor verification: run the RISC-V architecture tests against your RV32I and fix every failure.

<a id="week-133"></a>

#### Week 133 · part 9 of 11

Project week: no new videos.

- **Do:** Generate random instruction streams with riscv-dv (or your own generator) and compare your core with a reference model (Spike or a simple Python ISS).

<a id="week-134"></a>

#### Week 134 · part 10 of 11

Project week: no new videos.

- **Do:** Formal on the core: prove register-file and x0 properties and pipeline-hazard invariants with SymbiYosys.

<a id="week-135"></a>

#### Week 135 · part 11 of 11

Project week: no new videos.

- **Do:** Coverage closure: list coverage holes, add directed tests until the plan is met, and write a verification report. Deliverable for Course 7: verified processor.

<a id="phase-vlsi"></a>

## VLSI & OpenROAD: RTL to GDSII

*Course 8 · Advanced engineering · weeks 136–148 (13 weeks)*

**Deliverable:** Your processor’s physical GDSII layout in the SkyWater 130 nm open PDK, with clean timing, DRC and LVS.

Adi Teman’s Digital VLSI Design lectures teach the full RTL-to-GDS flow (they demonstrate commercial tools; you do the same steps in the open-source OpenROAD flow). Chip-engineering topics — power, thermal and timing closure — are included.

### Synthesis, timing, floorplan, placement, CTS, routing and sign-off — weeks 136–148

- [OpenROAD project](https://theopenroadproject.org/)
- [OpenROAD-flow-scripts documentation](https://openroad-flow-scripts.readthedocs.io/)
- [SkyWater SKY130 PDK documentation](https://skywater-pdk.readthedocs.io/)
- [KLayout (view GDS, DRC)](https://www.klayout.de/)
- [Tiny Tapeout (manufacture a small design)](https://tinytapeout.com/)

<a id="week-136"></a>

#### Week 136 · part 1 of 13

- [Lecture 1b: Introduction - The World of Chip Design](https://www.youtube.com/watch?v=s_PxDkRYHi4) — Adi Teman · Digital Integrated Circuits · 35 min
- [Lecture 1c: Introduction - How a Chip is Born](https://www.youtube.com/watch?v=cjKi2tpvszE) — Adi Teman · Digital Integrated Circuits · 20 min
- [Lecture 1a: Introduction](https://www.youtube.com/watch?v=GIPhBfenqMc) — Adi Teman · Digital VLSI Design · 10 min
- [Lecture 1b: Building a Chip](https://www.youtube.com/watch?v=4SsMrvnZN_c) — Adi Teman · Digital VLSI Design · 14 min
- [Lecture 1c: Design Automation](https://www.youtube.com/watch?v=cL7Ag6Mvjr8) — Adi Teman · Digital VLSI Design · 6 min
- [Lecture 1d: The Chip Design Flow](https://www.youtube.com/watch?v=uBGgaTDBv4E) — Adi Teman · Digital VLSI Design · 18 min
- [Lecture 3a: Logic Synthesis - Part 1](https://www.youtube.com/watch?v=9qBno2XhZnM) — Adi Teman · Digital VLSI Design · 13 min
- [Lecture 3b: HDL Compilation](https://www.youtube.com/watch?v=eNz6v2ir3Sk) — Adi Teman · Digital VLSI Design · 3 min

*1 h 59 min of video this week (≈ 1 h 35 min at 1.25×)*

- **Do:** Install OpenROAD-flow-scripts (Docker or prebuilt) and run the gcd example on sky130hd to the end.

<a id="week-137"></a>

#### Week 137 · part 2 of 13

- [Lecture 3c: Library Definition](https://www.youtube.com/watch?v=akD4lC0deMk) — Adi Teman · Digital VLSI Design · 32 min
- [Lecture 3d: LEF](https://www.youtube.com/watch?v=vVqPg8CddUQ) — Adi Teman · Digital VLSI Design · 12 min
- [Lecture 3e: Liberty (.lib)](https://www.youtube.com/watch?v=-NgWsQJCGls) — Adi Teman · Digital VLSI Design · 14 min
- [Lecture 3f: Contents of Standard Cell Libraries](https://www.youtube.com/watch?v=dLwycksjziE) — Adi Teman · Digital VLSI Design · 4 min
- [Lecture 4a: Logic Synthesis - Part 2](https://www.youtube.com/watch?v=yJ5CaAk7Nq8) — Adi Teman · Digital VLSI Design · 18 min
- [Lecture 4b: BDDs and Boolean Minimization](https://www.youtube.com/watch?v=m9X0kIh9LuE) — Adi Teman · Digital VLSI Design · 16 min
- [Lecture 4c: Constraint Definition](https://www.youtube.com/watch?v=cLHpMexIeCM) — Adi Teman · Digital VLSI Design · 2 min
- [Lecture 4d: Technology Mapping](https://www.youtube.com/watch?v=y5HPuV1ax3U) — Adi Teman · Digital VLSI Design · 21 min
- [Lecture 4e: Verilog for Synthesis - revisited](https://www.youtube.com/watch?v=3jGsUCQUQHg) — Adi Teman · Digital VLSI Design · 17 min

*2 h 16 min of video this week (≈ 1 h 48 min at 1.25×)*

- **Do:** Synthesise your ALU with Yosys; read the standard-cell .lib and .lef for a few cells.

<a id="week-138"></a>

#### Week 138 · part 3 of 13

- [Lecture 4f: Timing Optimization](https://www.youtube.com/watch?v=XhQqD9cKDkI) — Adi Teman · Digital VLSI Design · 9 min
- [Lecture 5a: Timing Analysis](https://www.youtube.com/watch?v=KuBKnGT337o) — Adi Teman · Digital VLSI Design · 11 min
- [Lecture 5b: Timing Constraints](https://www.youtube.com/watch?v=XRab0mCGBdw) — Adi Teman · Digital VLSI Design · 15 min
- [Lecture 5c: Static Timing Analysis (STA)](https://www.youtube.com/watch?v=c3aQmRZYePY) — Adi Teman · Digital VLSI Design · 18 min
- [Lecture 5d: STA Example](https://www.youtube.com/watch?v=VUy9mKShteM) — Adi Teman · Digital VLSI Design · 13 min
- [Lecture 5e: Design Constraints (SDC)](https://www.youtube.com/watch?v=ig9s0fGMr1k) — Adi Teman · Digital VLSI Design · 9 min
- [Lecture 5f: SDC Continued](https://www.youtube.com/watch?v=v4ad5e9wQ44) — Adi Teman · Digital VLSI Design · 23 min
- [Lecture 5g: Timing Reports](https://www.youtube.com/watch?v=iuKyVUEv4kQ) — Adi Teman · Digital VLSI Design · 19 min
- [Lecture 5h: Multi-Mode Multi-Corner (MMMC)](https://www.youtube.com/watch?v=zy5crzoN2ro) — Adi Teman · Digital VLSI Design · 16 min
- [Lecture 6a: Moving to the Physical Domain](https://www.youtube.com/watch?v=fbShoB08GlY) — Adi Teman · Digital VLSI Design · 7 min

*2 h 20 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Write an SDC (clock, I/O delays) for your RV32I; synthesise it and read the timing report.

<a id="week-139"></a>

#### Week 139 · part 4 of 13

- [Lecture 6b: Multiple Voltage Domains](https://www.youtube.com/watch?v=5R4eEOT9rRk) — Adi Teman · Digital VLSI Design · 7 min
- [Lecture 6c: Floorplanning](https://www.youtube.com/watch?v=1DuKHpgX4iA) — Adi Teman · Digital VLSI Design · 22 min
- [Lecture 6d: Hierarchical Design](https://www.youtube.com/watch?v=y7JtZd-3uOA) — Adi Teman · Digital VLSI Design · 10 min
- [Lecture 6e: Power Planning](https://www.youtube.com/watch?v=FI3Qvpj8_eY) — Adi Teman · Digital VLSI Design · 20 min
- [Lecture 7a: Standard Cell Placement](https://www.youtube.com/watch?v=s6ZvwAAzQMI) — Adi Teman · Digital VLSI Design · 7 min
- [Lecture 7b: Random Placement](https://www.youtube.com/watch?v=jqAZ2wCUG_k) — Adi Teman · Digital VLSI Design · 15 min
- [Lecture 7c: Analytic Placement](https://www.youtube.com/watch?v=X4q5gwMGjoU) — Adi Teman · Digital VLSI Design · 15 min
- [Lecture 7d: Analytic Placement Example](https://www.youtube.com/watch?v=oAZGvrfHTrE) — Adi Teman · Digital VLSI Design · 15 min
- [Lecture 7e: Placement in Practice](https://www.youtube.com/watch?v=1Y-rQCs3ZNE) — Adi Teman · Digital VLSI Design · 12 min
- [Lecture 8a: Clock Tree Synthesis (CTS)](https://www.youtube.com/watch?v=vd9mrab7vyU) — Adi Teman · Digital VLSI Design · 19 min

*2 h 22 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Static timing analysis in OpenSTA: find the critical path and explain setup and hold slack.

<a id="week-140"></a>

#### Week 140 · part 5 of 13

- [Lecture 8b: Clock Distribution](https://www.youtube.com/watch?v=3MhUh4XOUb0) — Adi Teman · Digital VLSI Design · 17 min
- [Lecture 8c: Clock Concurrent Optimization (CCOpt)](https://www.youtube.com/watch?v=D6dfxc4LKM4) — Adi Teman · Digital VLSI Design · 10 min
- [Lecture 8d: Clock Tree Synthesis in EDA Tools](https://www.youtube.com/watch?v=hXkPDaP-Abo) — Adi Teman · Digital VLSI Design · 11 min
- [Lecture 8e: Clock Routing and Clock Tree Analysis](https://www.youtube.com/watch?v=OyVSTJSH_Zk) — Adi Teman · Digital VLSI Design · 12 min
- [Lecture 8f: Clock Generation](https://www.youtube.com/watch?v=Zg6XfwfSl8o) — Adi Teman · Digital VLSI Design · 5 min
- [Lecture 8g: Clock Domain Crossing (CDC)](https://www.youtube.com/watch?v=qKja2L6fDpM) — Adi Teman · Digital VLSI Design · 8 min
- [Lecture 9a: Routing](https://www.youtube.com/watch?v=mwFcfLmm6o0) — Adi Teman · Digital VLSI Design · 3 min
- [Lecture 9b: Maze Routing](https://www.youtube.com/watch?v=m8_CDRZHnI8) — Adi Teman · Digital VLSI Design · 12 min
- [Lecture 9c: Maze Routing (continued)](https://www.youtube.com/watch?v=a1auecsxdkI) — Adi Teman · Digital VLSI Design · 13 min
- [Lecture 9d: Routing in Practice](https://www.youtube.com/watch?v=ieKT0jDUiVY) — Adi Teman · Digital VLSI Design · 11 min
- [Lecture 9e: Signal Integrity (SI) and Design for Manufacturing (DFM)](https://www.youtube.com/watch?v=bx14B4oSGEA) — Adi Teman · Digital VLSI Design · 19 min
- [Lecture 10a: Packaging](https://www.youtube.com/watch?v=ZBljnhAxZkc) — Adi Teman · Digital VLSI Design · 17 min

*2 h 18 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Floorplan and power grid for your core: core utilisation, aspect ratio, pin placement.

<a id="week-141"></a>

#### Week 141 · part 6 of 13

- [Lecture 10b: I/O Circuits - Digital IOs](https://www.youtube.com/watch?v=iacofpObIKY) — Adi Teman · Digital VLSI Design · 16 min
- [Lecture 10c: I/O Circuits - Analog IOs, ESD Protection, Pad Configurations](https://www.youtube.com/watch?v=7t8ohGSxrko) — Adi Teman · Digital VLSI Design · 15 min
- [Lecture 10d: System-in-Package (SiP)](https://www.youtube.com/watch?v=POaSKErcoeU) — Adi Teman · Digital VLSI Design · 7 min
- [Lecture 11a: Sign-off Timing](https://www.youtube.com/watch?v=AMnWr7y2fcQ) — Adi Teman · Digital VLSI Design · 13 min
- [Lecture 11b: Additional issues in Sign-off Timing](https://www.youtube.com/watch?v=HCSX9qz1qcI) — Adi Teman · Digital VLSI Design · 11 min
- [Lecture 11c: Chip Finishing, including Density Fill and Antenna Fixes](https://www.youtube.com/watch?v=da9_1-eyJnY) — Adi Teman · Digital VLSI Design · 11 min
- [Lecture 11d: Sign-off Validation, including IR Drop and EM Analysis, LEC, and DRC/LVS/ERC](https://www.youtube.com/watch?v=lISgUxCjcxw) — Adi Teman · Digital VLSI Design · 19 min
- [Introduction to Tcl: The tool command language - Part 1](https://www.youtube.com/watch?v=o_mhSa5HQCc) — Adi Teman · Digital VLSI Design · 18 min
- [Introduction to Tcl: The tool command language - Part 2](https://www.youtube.com/watch?v=T_4Bvg6np08) — Adi Teman · Digital VLSI Design · 15 min

*2 h 6 min of video this week (≈ 1 h 41 min at 1.25×)*

- **Do:** Placement and clock tree synthesis: compare clock skew before and after CTS.

<a id="week-142"></a>

#### Week 142 · part 7 of 13

- [Lecture 3e: MOSFET Modeling - Leakages in NanoScaled Transistors](https://www.youtube.com/watch?v=nGJ_g5gblrc) — Adi Teman · Digital Integrated Circuits · 36 min
- [Lecture 4: Design Metrics](https://www.youtube.com/watch?v=_sT7hXS0gnA) — Adi Teman · Digital Integrated Circuits · 43 min
- [Dark Silicon and its Implication on Server Design](https://www.youtube.com/watch?v=mIGyBgn5vKQ) — Microsoft Research · 1 h 11 min

*2 h 30 min of video this week (≈ 2 h at 1.25×)*

- **Do:** Routing: check congestion maps; fix DRC errors.

<a id="week-143"></a>

#### Week 143 · part 8 of 13

- [What Is Dynamic Voltage Frequency Scaling](https://www.youtube.com/watch?v=smWHcSAyMA8) — Cadence Design Systems · 3 min
- [What is Clock Gating and How to Reduce Clock Power](https://www.youtube.com/watch?v=wIDsx4yRKIk) — Cadence Design Systems · 1 min
- [Timing Closure: How Engineers Fix a Chip That Fails Timing \| STA Series Finale](https://www.youtube.com/watch?v=CH89i4leVVc) — Abhijit Pethe · 18 min
- [Setting up an OpenROAD based Design Project](https://www.youtube.com/watch?v=uBrdLmqPv0E) — OpenROAD EDA · 7 min
- [Autonomous Flow from RTL-GDS](https://www.youtube.com/watch?v=iesdHyAnQ5o) — OpenROAD EDA · 9 min
- [Using the OpenROAD GUI to inspect your ASIC designs](https://www.youtube.com/watch?v=NuFJLy9ywVg) — Zero To ASIC Course · 30 min
- [From RTL to GDSII: VSDBabySoC Physical Design in OpenROAD (Floorplan → CTS → Route → STA)](https://www.youtube.com/watch?v=6FVPsZFDK-c) — VLSI System Design · 38 min
- [Tim Ansell — SkyWater PDK: fully open-source manufacturable 130 nm PDK](https://www.youtube.com/watch?v=EczW2IWdnOM) — FOSSi Foundation · 37 min · watch 0:00 → 37:00

*2 h 22 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Power, thermal and timing closure: read the power report, then try upsizing, buffering and pipelining to close timing.

<a id="week-144"></a>

#### Week 144 · part 9 of 13

- [Tim Ansell — SkyWater PDK: fully open-source manufacturable 130 nm PDK](https://www.youtube.com/watch?v=EczW2IWdnOM&t=2220s) — FOSSi Foundation · 59 min · watch 37:00 → 1:35:45
- [Tim Edwards - what happens between ASIC submission and sending to Skywater?](https://www.youtube.com/watch?v=tc4iPFeFLzQ) — Zero To ASIC Course · 26 min
- [Webinar - Build Your First Chip with Tiny Tapeout](https://www.youtube.com/watch?v=UVZK-kmN7wc) — Efabless · 57 min

*2 h 22 min of video this week (≈ 1 h 53 min at 1.25×)*

- **Do:** Sign-off: IR drop, DRC and LVS in the flow; view the layout in KLayout.

<a id="week-145"></a>

#### Week 145 · part 10 of 13

Project week: no new videos.

- **Do:** Final project: harden your verified RV32I (with SRAM macros or a small register-based memory) in OpenROAD at a realistic clock.

<a id="week-146"></a>

#### Week 146 · part 11 of 13

Project week: no new videos.

- **Do:** Final project: iterate floorplan and constraints until timing meets at all corners.

<a id="week-147"></a>

#### Week 147 · part 12 of 13

Project week: no new videos.

- **Do:** Final project: clean DRC and LVS; run gate-level simulation of the routed netlist with your testbench.

<a id="week-148"></a>

#### Week 148 · part 13 of 13

Project week: no new videos.

- **Do:** Final project: export the GDSII, take layout screenshots and write up area, power and Fmax. Deliverable for Course 8: your processor’s GDSII. Optional: submit a small design to Tiny Tapeout.

## Reference resources

### RISC-V hardware, software & verification

- [RISC-V ratified specifications](https://riscv.org/specifications/ratified/)
- [RISC-V ISA manual source](https://github.com/riscv/riscv-isa-manual)
- [riscv-tests](https://github.com/riscv-software-src/riscv-tests)
- [RISC-V architecture test suite](https://github.com/riscv-non-isa/riscv-arch-test)
- [riscv-dv instruction generator](https://github.com/chipsalliance/riscv-dv)
- [Venus simulator](https://venus.cs61c.org/)

### OpenROAD ecosystem

- [The OpenROAD Project](https://theopenroadproject.org/)
- [OpenROAD-flow-scripts docs](https://openroad-flow-scripts.readthedocs.io/)
- [OpenROAD-flow-scripts source](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts)
- [OpenLane 2 docs](https://openlane2.readthedocs.io/)
- [Yosys synthesis](https://yosyshq.net/yosys/)

### SkyWater open-source PDK

- [SKY130 PDK documentation](https://skywater-pdk.readthedocs.io/)
- [SKY130 PDK source](https://github.com/google/skywater-pdk)
- [Tiny Tapeout](https://tinytapeout.com/)
- [KLayout](https://www.klayout.de/)

### Icarus Verilog & simulation

- [Icarus Verilog documentation](https://steveicarus.github.io/iverilog/)
- [Icarus Verilog source](https://github.com/steveicarus/iverilog)
- [Verilator](https://verilator.org/)
- [EDA Playground](https://www.edaplayground.com/)

---

Videos are free on YouTube. The Nand2Tetris YouTube links are a fan upload of the official lectures, which are on Coursera. The only paid item is the Patterson & Hennessy textbook (try a library); an FPGA board is optional.
