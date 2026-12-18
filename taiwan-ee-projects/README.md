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

## Part 3: Mechatronics from absolute zero (Paul McWhorter)

The most complete free path, nothing skipped. Two series, watched in order.

**Step 1. Arduino Tutorials (68 lessons, roughly 32 hours)**
Starts from setting up the board and writing your first program, then covers LEDs, breadboards, binary, analog reading, loops, buttons, pull-up/pull-down resistors, servos, motors, sensors and remote control. Each lesson ends with a homework build.
- Full ordered list: https://www.classcentral.com/classroom/youtube-new-arduino-tutorials-53893
- Lesson 1 page with code: https://toptechboy.com/arduino-tutorial-1-getting-started-with-the-arduino-for-beginners/
- Rule: watch in order, do every homework, do not skip lessons.

**Step 2. Robotics Training (18 lessons)**
Builds and programs a robot car from the box: mechanical build of both decks, motor control with the L298N driver, speed control, calibrating distance and speed, calibrating turn angles with linear regression, IR remote control, ultrasonic distance sensing, and obstacle avoidance.
- Full ordered list: https://classcentral.com/classroom/youtube-introduction-to-robotics-and-robots-for-beginners-tutorial-46791
- Lesson index with code: https://toptechboy.com/?p=1877

**Parts:** an Arduino starter kit for Step 1, then the Elegoo Smart Robot Car kit for Step 2. Paul uses version 3.0 of the car; the kit sold now is version 4.0, so a few mechanical steps will differ. Check Amazon India prices before buying.
**Your twist:** after lesson 18, add one feature he did not cover (line following, a phone app, a gripper) and document it.
**Rating:** 9/10 for completeness

### Follow-on build: self-balancing robot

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

## Part 4: Bionic hand controlled by your own muscle signals

**Tutorial:** Controlling Prosthetic Hand (cardboard version) Using EMG Sensor, Upside Down Labs (New Delhi)
https://www.instructables.com/Controlling-Prosthetic-Hand-cardboard-Version-Usin

**What it is:** a cardboard hand with thread tendons and straws for finger channels, pulled by a servo. Electrodes on your forearm pick up muscle signals (EMG), the Muscle BioAmp Shield amplifies and filters them, and the Arduino moves the hand when you flex. This is the same principle real myoelectric prosthetic hands use.
**Why it stands out:** it touches biology, electronics and mechanics at once, and the kit maker says it teaches instrumentation amplifiers, active band-pass filtering, soldering and programming.
**What it covers:** building the cardboard hand, assembling the shield (separate soldering video if you buy the DIY kit), placing electrodes, the Arduino code, and controlling the hand.

**Parts:**
- Muscle BioAmp Shield kit (Upside Down Labs store or Amazon India)
- Arduino Uno
- Servo motor
- BioAmp cable, gel electrodes, skin prep gel, wet wipe
- Cardboard, 5 straws, thick thread, a pencil, glue gun

**Safety:** keep the laptop unplugged from its charger, running on battery, whenever electrodes are on your skin. Never connect anything on your body to mains power. This is an educational build, not a medical device.
**Your twist:** record your EMG signal at different grip strengths and set the hand's threshold from your own data. Then upgrade to individual fingers.
**Cheaper alternative (no EMG):** a glove with flex sensors that controls 5 servos. Low-cost version with homemade flex sensors and a foam hand: https://www.instructables.com/Arduino-Make-a-Robotic-Hand-Low-Cost
**Rating:** 9/10 for uniqueness

---

## Suggested plan
1. Start Paul McWhorter's Arduino Tutorials now. Everything else gets easier after it.
2. In parallel, do the copper solar cell and the crystal radio (cheapest, most semiconductor-focused).
3. Do the chip design in Wokwi (free).
4. After about lesson 30 of the Arduino series, build the EMG bionic hand.
5. Finish the Robotics Training series, then the self-balancing robot.
6. Start the 8-bit computer clock module and add modules as money allows.
7. Write up each project properly before the application window opens.
