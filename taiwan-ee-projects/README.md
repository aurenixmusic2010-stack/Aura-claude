# Taiwan EE Scholarship: Build Projects

Hands-on projects to back up an application for a fully funded electrical engineering / semiconductor scholarship in Taiwan.

**Ground rules for every project**
- Following a tutorial is fine. Say whose tutorial you followed in the application.
- Add one measurement of your own to each build (listed under "Your twist"). That is what turns a copied build into your work.
- Document everything: photos, your data, what failed, how you fixed it. Put a short video of yourself explaining it in your own words.

**Scholarship timeline (check before applying)**
- MOE Taiwan Scholarship (India) is applied for through TECC India.
- The 2026 window was 1 February to 31 March. The 2027 guide had not been published as of mid-November 2026, so check the TECC India site in January.
- You also need proof that you have applied to a Taiwanese university, plus transcripts and a language score.

---

## Part 1: Five innovative semiconductor projects

### 1. Solar cell dyed with Himachal flowers
**What it is:** a dye-sensitized solar cell (Graetzel cell). A coloured dye soaked into titanium dioxide catches light and passes electrons into the circuit.
**Why it stands out:** most tutorials use raspberries. You test local plant dyes (burans/rhododendron, hibiscus, jamun, beetroot) side by side and measure which gives the most voltage. That makes it a small original research project.
**Cost:** low. The conductive glass slides (FTO or ITO) are the one pricier part.
**Videos:**
- https://www.youtube.com/watch?v=tnK3z6s21j4
- https://www.youtube.com/watch?v=Qbsl1NP5uZI
**Written guide:** https://www.cei.washington.edu/lesson-plans/nanocrystalline-dye-solar-cell/
**Your twist:** one cell per flower dye, same light, record voltage and current for each.
**Safety:** gloves and eye protection. Iodine and berry juice stain everything.
**Rating:** 8/10 for uniqueness

### 2. Design your own computer chip
**What it is:** design digital logic in the free Wokwi simulator, then optionally have it manufactured on a real chip through Tiny Tapeout.
**Why it stands out:** this is the closest link to TSMC and the Taiwan semiconductor industry.
**Cost:** design and simulation are free. Manufacturing is paid (their online workshop is EUR 150 without a physical chip, EUR 250 with one).
**Video:** How to Design and Manufacture Your Own Chip, Robert Feranec (about 2 hours): https://fedevel.com/blog/how-to-design-and-manufacture-your-own-chip
**Written tutorial:** https://tinytapeout.com/digital_design/
**Your twist:** build a design that does something you chose yourself, then write its datasheet.
**Rating:** 9/10 for Taiwan relevance

### 3. Arduino LED tester plus measuring Planck's constant
**What it is:** an Arduino circuit that plots the current/voltage curve of LEDs and diodes, then uses the turn-on voltage of different coloured LEDs to estimate Planck's constant.
**Why it stands out:** it shows semiconductors don't follow Ohm's law, and you measure a constant of physics with cheap parts.
**Cost:** about Rs 600 to 1,000 (Arduino clone, LEDs, resistors).
**Videos:**
- 7-LED Planck experiment: https://www.youtube.com/watch?v=JZ7XW-BfPa4
- Analysing the results: https://www.youtube.com/watch?v=etsxej_nTGI
**Written guide (Arduino tester):** https://www.instructables.com/Measuring-the-IV-Curve-of-Semiconductors-With-an-A
**Your twist:** report how far your value is from the real one (expect 10 to 20 percent) and explain why.
**Rating:** 8/10

### 4. Solar cell made from a copper sheet
**What it is:** heat a copper sheet until a copper oxide layer forms. That layer is a semiconductor you made yourself, and it produces electricity in light.
**Why it stands out:** you make the semiconductor material in a kitchen instead of buying it.
**Cost:** very low (copper sheet, salt water, a clear container).
**Videos:**
- Full process demo: https://www.youtube.com/watch?v=L9jEjSWzCjk
- DIY tutorial: https://youtube.com/watch?v=tkoEOtgecRo
**Your twist:** make three cells with different heating times and compare the voltage of each.
**Safety:** the copper gets extremely hot. Tongs, open window, no water near the hot plate.
**Rating:** 9/10 for semiconductor relevance

### 5. Battery-free radio with a homemade diode comparison
**What it is:** a crystal radio that runs only on the energy of radio waves, built mostly from junk.
**Why it stands out:** you swap in a germanium diode, a silicon diode and a diode you make from a razor blade and pencil, then compare how well each detects the signal. That is a real semiconductor experiment.
**Cost:** very low (1N34 germanium diode, magnet wire, earpiece, cardboard rolls, foil).
**Videos:**
- Step-by-step build: https://youtube.com/watch?v=VqdcU9ULAlA
- Theory, germanium vs silicon: https://m.youtube.com/watch?v=x9pV6-pk7lk
- Razor blade diode: https://www.youtube.com/watch?v=eIdHsjfbckw
**Your twist:** rate the reception of each diode on the same station.
**Caveat:** needs a strong AM station in range. Try at night. Ground to a metal water pipe, never to a mains socket.
**Rating:** 7/10

---

## Part 2: The big one, an 8-bit computer from scratch

**Series:** Build an 8-bit computer from scratch, Ben Eater (44 videos)
**Playlist:** https://www.youtube.com/playlist?list=PLowKtXNTBypGqImE405J2565dvjafglHU
**Parts list:** https://eater.net/8bit/parts

**What it is:** a fully programmable 8-bit computer built from simple logic chips on breadboards. Every chip and wire is explained before it goes in.

**Build order:**
1. Clock (videos 2 to 5)
2. Latches and flip-flops
3. Registers
4. ALU, the part that does the maths
5. RAM
6. Program counter and output display
7. Control logic

**Cost:** roughly USD 250 to 300 for everything (about Rs 21,000 to 25,000). Sourcing chips in India may be cheaper.
**How to afford it:** buy one module at a time. Start with only the clock module (a 555 timer, a breadboard and a few parts, a few hundred rupees). Finish it, film it, then buy the next module.
**Warm-up:** Ben Eater's 4-bit adder (one 14-minute video): https://www.youtube.com/watch?v=wvJc9CZcvBc
**Rating:** 10/10 for impact, 4/10 for cheapness

---

## Part 3: Mechatronics project, a self-balancing robot

**Video:** Build a Self-Balancing Robot with Arduino for Beginners, Rachel De Barros
https://www.youtube.com/watch?v=eud5v0AUQew
**Full written tutorial and code:** https://racheldebarros.com/project/build-a-self-balancing-robot-with-arduino/

**What it is:** a two-wheeled robot that keeps itself upright, like a mini Segway. A gyro sensor feels the tilt and the Arduino drives the motors to catch it before it falls.
**Why this one:** it combines all three parts of mechatronics: mechanical (the body), electronics (sensor, motor driver, wiring) and control (the PID code that keeps it balanced). The body is foam board and hot glue, so no 3D printer is needed.
**What the video covers:** body template, wiring the MPU6050 sensor, wiring the L298N motor driver and motors, powering the robot, the PID code, tuning and troubleshooting.

**Parts:**
- Arduino Uno
- MPU6050 gyro/accelerometer module
- L298N motor driver
- 2 geared DC motors with wheels
- Battery pack
- Foam board, hot glue, jumper wires

**Cost:** roughly Rs 1,500 to 2,500 if you buy from Robu.in or Amazon India. Check current prices.
**Your twist:** record how long it stays balanced with different PID settings and plot the results. That shows you understand the control part, not just the wiring.
**Rating:** 8/10

---

## Suggested plan
1. Start the copper solar cell and the crystal radio (cheapest, fastest, most semiconductor-focused).
2. Do the chip design in Wokwi in parallel (free).
3. Build the self-balancing robot as your mechatronics piece.
4. Start the 8-bit computer clock module and add modules as money allows.
5. Write up each project properly before the application window opens.
