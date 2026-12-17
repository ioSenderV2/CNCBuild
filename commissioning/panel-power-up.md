# Panel power-up - measured on the bench

The electronics panel standing alone, off the machine, through 2026-11-28; it went into the
machine 2026-11-29. Everything here is a meter reading
taken on the real panel; the wiring design it validates is
[`../wiring/cabinet-power-and-grounding.md`](../wiring/cabinet-power-and-grounding.md).

## 2026-11-28 - the 110 V side and the 12 V path

110 V pigtail only; the 220 V pigtail not connected.

- **12 V present on the correct pins at every point checked**: all limit-sense sockets,
  the 3D probe socket, the tool setter socket, and both fan headers (J60 radiator,
  J61 case - pins 1/2).
- **MDR-40-12 output trimmed from 12.125 V to 12.02 V** at the supply's pot.
- **Paddle and main contactor, coil chain - PASSED**, still on 110 V alone, 220 pigtail
  not connected:
  - Green button: audible pull-in, the contactor's window shows **red**.
  - Red stop paddle: window goes **blank** (not green - blank is this part's released state).
  - Mushroom: same drop-out - and **resetting the mushroom does NOT restore power; only the
    green button does.** That observed behaviour proves the mushroom sits **upstream** of the
    paddle's feed - the wiring direction the design file flagged as silently invertible is
    confirmed right on the real panel.

## 2026-11-28 - the 220 V side, first branches

- **XDR-960-36 checks out at 36 V** - which also proves the whole 220 path by operation:
  pigtail, breaker, and both poles of the main contactor under the paddle.
- **The FBS bridges on the Phoenix 36 V groups must be driven fully flush** - sitting loose
  in the shafts they conduct NOTHING, and the first meter pass showed voltage only on the
  fed block. Seated flush (they take real force), **36 V reads across all six blocks** of
  the bridged group. A loose bridge looks installed and is open - check flushness by eye
  on any future group.

- **DVRD-36 window set on the live rail**: overvolt **39 V** (that knob's floor), undervolt
  **33 V** (knob reaches 30). Out of the box it sat in TRIP with a healthy 36 on the rail -
  the factory knob positions put 36 outside the window; TRIP red with rail voltage present
  means the window is wrong, not the rail. The undervolt stays well below nominal on purpose:
  a threshold at 36 would e-stop on ordinary sag. ⚠ Watch during the stepper session: the
  rail lifts on braking, and if hard decels blink TRIP past 39, the overvolt knob has room
  above.
- **With the window at 33/39, NORM lights green.** Edge proven by moving the threshold across
  the fixed rail: undervolt knob wound to 42 with the rail at 36 gives **blinking red TRIP
  for ~10 s, then solid red** - a trip delay, which means a powered transient (a braking
  lift) has to outlast ~10 s to trip, while a real E-stop still drops the contact instantly
  because the DVRD loses its own power with the rail.

- **The 15-18 contact follows the trip, proven by tone**: continuity in NORM, continuity
  held through the whole blinking delay, open only at solid red. The loop stays closed for
  the entire delay window - downstream never sees a transient.

## 2026-11-28 - the controller is flashed and on the wire

- All four drives on the 36 V with green status; network cables to the interface board; the
  20-pin ribbon and the 6-pin alarm cable to the controller.
- **Flashed from the RP2040 fork** (core srw/combined - the iMXRT local changes ported),
  **ethernet live at 192.168.1.177**. Settings state is in the RP2040 project's notes:
  400 steps/mm, Mega V rapids/accels as a deliberately aggressive start, **$14=6 while the
  e-stop input is unwired** - revisit when the DVRD loop lands.

## 2026-11-28 - first motion

- **Jogging turns motors** - the whole signal chain works: controller, ribbon, interface
  board, Cat6, RJ45 breakout, drive. Homing/limits disabled for the bench ($22/$21/$20 off,
  no switches wired yet).
- **$1=255 cured the jog lag and the clicks** - confirmed on the bench: with 25 ms idle
  delay, every jog re-enabled the drive and the closed-loop HBT ate steps while engaging
  its servo loop. **255 is the keeper setting**: an enable-settle window that eats steps is
  position error every time it happens, so the drives stay energized. Worth baking into the
  firmware defaults so a settings reset cannot bring the hazard back.
- **A presents as its own axis in ioSender** - the build was 4-axis instead of ganged Y.
  LANDED 2026-11-28 in the RP2040 project: Y_GANGED, second Y motor = M3, N_AXIS back to 3,
  auto-square still deferred until the Y switches exist.
  [`shuttle-cycle.nc`](shuttle-cycle.nc) is rewritten to match - no A words. Fallout still
  carried: the stored A rows ($103/$113/$123) are orphaned and inert. ~~The toolsetter's input
  wants checking with $pins on the live board~~ - ANSWERED 2026-11-30, $pins over USB with the
  board in the machine: **Toolsetter = pin 2, Probe = pin 7, Motor fault = pin 8**, exactly the
  split the build intended. CORRECTED 2026-12-01: the split was right but the terminals were
  not read - those are GPIO numbers, and per the committed RP23 schematic **pin 2 is the B
  LIMIT terminal and pin 8 is the Door terminal**. The toolsetter therefore lands on B limit,
  not Door - proven when the first plug-in on Door threw Motor fault; see
  [`../wiring/dm26-toolsetter.md`](../wiring/dm26-toolsetter.md).
- **Homing without switches, as the ganged build behaves on a firmware settings reset**:
  $22=43, $44-$46=0, $20=1, $21=0 - jog anywhere unconstrained, then **$H moves nothing and
  declares the current position machine 0,0,0**, and soft limits then bound jogging to
  $130-$132 (1000/1000/400 defaults; machine space runs negative from the declared zero).
  The already-configured board does not pick these up on its own: set them by hand, or
  $RST=$ and redo $100-$103 and the rest.

## 2026-11-29 - the panel goes into the machine

Where the install stands, his report:

- **The board is mounted in the machine** - breakers, supplies and VFD with it. The paddle is
  hooked up, and all the Cat5s to the four stepper drives are connected.
- **All four steppers are mounted and connected to their cables.** The two Y steppers took a
  coupler swap to reach the shafts - 20 mm long couplers out, 30 mm in.
- **Not yet connected:** the drive power lines, the limit sensors, the probe, the tool
  setter - and the incoming power, which goes last.
- The plan from here: finish the wiring, power up, prove motion - the ganged Y pair's
  direction per [`first-power-up.md`](first-power-up.md) before the first Y jog - then the
  shuttle test.

## 2026-11-30 - first look over USB, board in the machine

Queried read-only on COM3 (network not up yet; [IP:] empty, $302 still the default
192.168.5.1 against the .177 the bench had). All observations, machine live:

- **Build confirms the ganged Y on the real board**: AXS:3:XYZ, Y2 step/dir pins present as
  Y's twin, BUILD 2026-11-28 drv master@a70c4e0 grbl srw/combined@a567696, board RP23U5XBB.
- **Pin map read live ($pins)**: Toolsetter pin 2, Probe pin 7, Motor fault pin 8, limits
  X/Y/Z = pins 6/5/4, e-stop pin 11, feed hold 10, cycle start 9.
- **Rapids and accels read back as recorded**: $110/$111=16510, $112=4570, $120/$121=500,
  $122=300; $100-$102=400; $130-$132=1000/1000/400; $20=1, $21=0, $22=43.
- **State: Alarm, Pn:EP** - both the e-stop and probe inputs read asserted. ~~The 3D probe
  is connected~~ - corrected later the same day: **nothing is plugged into any probe jack.**
  The probe line runs from the interface board to a USB-C panel connector with an open end;
  the toolsetter is not connected either. The P that stood in Pn all day was **an open
  probe line reading asserted at default sense**. ~~**$6=1 is the keeper**~~ - SUPERSEDED
  2026-12-01: **$6=3 is the keeper** - $6 is a mask in this build, bit 0 the probe (the
  2026-11-30 proof stands: set and proven at rest, P cleared with the line open, the right
  rest state for the touch-plate scheme), bit 1 the toolsetter, set and proven when the
  DM26 landed ([`../wiring/dm26-toolsetter.md`](../wiring/dm26-toolsetter.md)). Still
  owed: the trigger direction - short a plate to the frame and watch P appear - and a
  re-check of $6 against the 3D probe's idle output polarity when one actually lands on
  the shared PROBE net.
- Two settings read against the record; his calls, 2026-11-30: **$14=262 is deliberate and
  stays** - **the e-stop loop is wired now** (his report, same day), so the e-stop bit's
  invert is on for the real DVRD contact. **MEASURED, same day: with the rail down E read
  asserted; the 36 V came up, DVRD NORM green, and E cleared from Pn** - the loop's healthy
  direction is proven through the real wiring. What remains is the paddle press itself:
  item 3 below. **$1=25 was
  drift**: set back to **255**, the step-loss keeper, written over USB and read back.

- **Homing and soft limits off for the in-machine direction test** - his call, 2026-11-30:
  $22=0, $20=0 written over USB for small Y and X jogs (Z not installed yet). Put both back
  ($22=43, $20=1) once directions are proven and homing is in play. And one more code-read
  claim observed live: **after booting with E asserted, $X alone is refused (error 79) -
  a soft reset first, then $X, unlocks.** The e-stop latch is real on this board.
- **First in-machine jogs, directions - 2026-11-30, his readings at the machine. Y PASSES:
  both motors move together and the right way** (Y- to the back, Y+ to the front). **X was
  reversed and $3=1 fixed it** - confirmed at the machine, $8 untouched. **$3=1 is the
  keeper.** Z waits on its install. Directions done.
- **The X limit sensor came good on a re-seat of its plug** - same day. It had sat stuck
  red, blind to metal, whenever it was connected to the interface board; unplugged,
  re-plugged, works. Cause never proven - his read is a half-seated plug. If it sticks
  again, the meter checks stand: brown-blue for 12 V at the sensor, black-blue toggling
  with a target, plug pinout against 1=12V / 2=signal / 3=GND.
- **First homing run reached the back wall before the sensors**: the Y drag chain support
  hit the back steel wall just short of full travel. **Fixed at the machine - the drag
  chain lifted about 5 mm** and Y now runs all the way to the limit sensors. Both Y sensors
  then adjusted to trip about 1 mm short of the wall.
- **Y+ is toward the BACK** - his correction after the first jogs, and it is the standard
  right-hand convention for a gantry machine, so nothing flips. Y homes positive, to the
  back sensors. **X homes negative, to its sensor at the left end: $23=1, $45=1 (cycle 2) -
  X HOMING PASSED 2026-11-30**, machine X zero at the left. Homing order is Y then X ($44
  then $45). Z carries a homed FLAG after $H without ever moving - the manual-homing bit
  in $22 declares axes that are in no cycle - so Z's flag is bookkeeping, not a position,
  until the axis exists.
- **THE PADDLE TEST PASSED - by accident, mid-X-homing, 2026-11-30.** The paddle went in
  during the X seek: step generation died, ALARM:6 then ALARM:10, "Emergency stop - clear,
  then reset to continue", input held asserted until the green button restored the rail.
  Recovery exactly per the firmware code-read: paddle clear, soft reset, homed flags
  found cleared, full $H re-homed Y and X clean. The e-stop chain is proven end to end:
  paddle -> contactor -> rail -> DVRD -> controller -> alarm -> recovery.
- **First Y homing cycle PASSED, 2026-11-30**: $HY with $22=43, $44=2 (Y-only cycle),
  $20=1, $131=900. Controller side: Home state, clean ok, machine Y zeroed at the sensors,
  homed flag set (H:1,2). At the machine: the trip and the ~1 mm back-off were heard; the
  gantry started about 1 mm off the sensors, so the first pass never showed the seek.
  **The seek phase ran on the second cycle**: jogged to Y-500, $HY drove the full 500 mm
  back, tripped and re-zeroed clean. Auto-square is not in this build
  (one Y limit input in $pins); the pair homes as one axis.

- **The steps/mm were wrong on the real drives - measured and FIXED 2026-11-30**: X
  commanded 100.0 mm, tape measured **39 mm** as found. DIP row set to the manual's 2000
  row (SW1-4 OFF/ON/ON/OFF) on X, Y1, Y2 - the HBT manual's row map is right - and the
  drives read their switches at power-up, so a paddle power-cycle latches a change.
  **Re-tested by tape after the fix: X 100.0 commanded = 100 measured, Y 100.0 = 100
  measured.** $100-$102 stay 400. **Z PASSED THE SAME WAY, 2026-12-16**: the axis went in
  moving ~42 per commanded 100 as found - the same wrong factory row - and the HBT5776C's
  DIP row set to the 2000 row fixed it, **Z 100.0 commanded = 100 measured**, $102 still 400.
- **Z's hard bottom is the ball nut on BF12's face, at about -230 from a top-of-travel
  zero** - measured 2026-12-16, against the rails' computed 233.5. At that bottom **about
  10 mm of rail shows below the lower bearing block**, so the screw and the rails run out
  nearly together, nut first.
- ⚠ **DIP WORK FLIPS DIRECTIONS TOO - a near-crash, 2026-11-30, stopped by the paddle.**
  After the switch work, a Y homing seek ran with the Y motors' physical direction
  reversed: the gantry drove toward the FRONT while the counter climbed toward the back
  sensors - about 1300 mm of bookkeeping before the paddle killed it short of contact.
  SW5 on this family is the direction switch. **The standing rule from it: any change to
  drive DIP switches voids every direction proof - re-verify every axis with small jogs
  before any homing cycle or long move.** Both of today's paddle hits were real mid-motion
  saves; the e-stop chain is as proven as it gets.
- **SW5 back ON on all three drives restored the proven directions** - re-verified by jog
  after the power-cycle: X+ right, Y+ back, $3=1 untouched. During the recovery a scale
  jog was sent toward the front with the gantry already parked near the front fin - the
  position counter was fiction after the paddled seek - and it pressed into the fin at
  F1000; drives power-cycled clear, no damage reported. The lesson is the same one as the
  seek: **after any paddle or DIP work, the counter lies until re-homing - move toward
  proven open space only.**
- **Re-homed clean with everything proven** - full $H, Y then X to the sensors, machine
  zero set, soft limits back on ($20=1, Y bound 900). **Homing seek raised to $25=2000**
  mm/min - his call; the fine locate pass stays $24=25.

- **The Y travel hunt found the front stop early - a thunk, no damage, 2026-11-30**: Y
  commanded to the 900 soft-limit edge hit the front fin short of it, so **real Y travel
  is under 900** - every pre-DIP-fix travel impression (the "900 plus maybe 30") was
  eyeballed in 39%-scale units and is void. Drives cleared by power cycle. The hunt
  restarts as a creep from proven-clear space; $131 comes DOWN to the measured stop.
- **The ALARM:8 homing failures traced to a crossed limit column - found and fixed
  2026-11-30**: the interface board's limit terminal blocks run **X Y A Z** while the
  RP23's limit inputs run **X Y Z A**, so Y2's sensor landed on the controller's Z input -
  "Z limit" asserted whenever the gantry neared the back corner, and homing died on it.
  Proven both ways by wrench-against-live-status: before the fix Y2 lit Z; after
  re-landing the wires, **Y1 lights Y, X lights X, Z lights Z, and Y2 lights nothing** -
  it sits on the A/M3 limit input, invisible to the 3-axis build, waiting for the
  auto-square firmware. Polarity right on all visible inputs: wrench on = asserted.
- The racked-gantry suspicion was retracted and then **confirmed the right way - measured,
  2026-11-30**: with the gantry at the back, the end gaps to the back wall read **Y1 11 mm,
  Y2 10 mm** - 1 mm of rack, Y2 leading, which is why Y2's end thunked the wall while Y1's
  sensor (the only one homing can see) had not tripped. **Squared by hand**: drives off at
  the paddle, Y2's coupler turned until its gap read 11 mm. The next Y homing cycle ran
  clean, no contact.
- **$27 pull-off raised 1.0 -> 2.5 - the X sensor's release hysteresis is wider than
  1 mm.** X homing found the sensor, pulled off 1 mm and ALARM:8'd on a switch that
  released only after the check; inductive sensors release at a bigger gap than they trip.
  At 2.5 the **full homing cycle passes end to end** - Y then X, machine zeroed, flags up.
  **$27=2.5 is the keeper.**

- **Y TRAVEL MEASURED, 2026-11-30 - $131=814 is the keeper.** The creep hunt from Y-400:
  tape said 280 to go at -550, first contact (the rail bearing blocks' grease nipples,
  not the fin face) sits near -825 to -830 by his eye from the counter's -820. His call: 814 for
  even, 11-16 mm of margin. Proven live: with $40=1 a jog past the limit clamps at
  exactly -814, and a G53 G1 past it raises ALARM:2 before moving.
- 🔴 **MACHINE SPACE LATCHES AT HOMING - a $130-$132 change protects NOTHING until the
  next $H.** Found live: with $131 freshly set to 814 but the last homing run at 900, a
  jog to -820 was accepted and executed; after re-homing the same jog clamped at -814.
  Cousin of the $130=889-vs-860 story in the root README. **Rule: change a travel
  setting, re-home before trusting it.** Also: **$40=1 is the keeper** (jogs clamped to
  machine space) - it read 0 mid-day, possibly written by the sender; without it jogs
  ignore machine space entirely.

- **THE SHUTTLE RUN PASSED - 2026-11-30, in the machine, X and the ganged Y, Z not
  installed.** 50 cycles of 20 mm G0 out-and-back from mid-table (410, -407), full rapids
  config ($110/$111=16510, $120/$121=500), 42 seconds. Peak commanded speed ~8500 mm/min -
  the strokes are accel-limited, as intended. No alarm, no motor fault from the
  closed-loop drives, and the counter closed back on exactly 410.000 / -407.000. His
  verdict at the machine: ran fine; plenty of mechanical noise - lubrication is next.
  The drives sustained the aggressive Mega-V-copied rapids at bench stroke lengths; the
  loaded-gantry long-stroke verdict still waits on real cutting travel.

- **First lubrication, 2026-11-30**: ball screws greased by rag (lithium NLGI 2), worked
  in by a six-round-trip full-travel pass at F4000 inside the soft limits - ran clean,
  grease distributed. **The rail blocks' zerk fittings rejected the grease gun's standard
  coupler at full force - they want a small-head or needle adapter; do not force.** The
  blocks are still owed their grease once the adapter exists.

- **Both touch-plate USB-C jacks VERIFIED with plates plugged in, 2026-11-30** - the
  trigger direction works through the machine ground, completing on the gantry and the
  front fin. **Finding: the T-slot bed does NOT participate in the ground** - a plate
  laid on the bed completes nothing; his read is the anodized coating insulating the
  extrusion. Normal probing is unaffected (the circuit closes through the tool touching
  the plate), but nothing may ever assume the bed is bonded.
- 🔴 **THE SCREAM AT FULL RAPID IS THE WHIP TABLE COMING TRUE.** A full-travel rapid to
  the back-left corner screamed; [`../machine/stepper-sizing.md`](../machine/stepper-sizing.md)
  put the screws' derated first mode at **1510 rpm = 7.6 m/min** and the Mega-V-copied
  16510 mm/min spins them at 3302 rpm - the audible-whip prediction in that file, heard.
  **Rapids capped: $110/$111 = 7600** (the file's working figure; Z's 4570 = 914 rpm was
  never near the ceiling). Headroom toward 11.8 m/min exists only if the BK12 proves to
  be a true fixed end - by ear, in steps, later.
- **The 7600 run recorded and analyzed** - [`../machine/audio/Ball Screw Noise.m4a`](../machine/audio/Ball%20Screw%20Noise.m4a),
  2026-11-30, spectrogram over the corner-to-corner moves. Measured: energy spread
  150-1000 Hz, loudest tone (342 Hz) only 6-10 dB over the field, peaks NOT on the
  25.3 Hz screw-rotation ladder, character steady through the long diagonal. Read as the
  ball trains circulating (~340 Hz at 1520 rpm) plus the frame ringing - no whip or
  resonance tower at 7600. Watch for: noise growing run over run, or one tone jumping
  with a small speed increase - that is the whip fingerprint, absent here.

## Still to run, in order

1. **The drive bench session**, [`bench-session.md`](bench-session.md) - sections 1-2 are the
   power readings, then jogging from section 3.
2. **Rest of the 220 branches**: the VFD powering (controller driving FOR and the 0-10 V),
   the pump contactor.
3. ~~**The e-stop loop to the controller**~~ **DONE 2026-11-30** - wired, $14=262, and the
   paddle test passed mid-motion (see above). The firmware side was proven by code-read (RP2040 project,
   2026-11-28, not hardware-tested): the input is a true e-stop - step generation killed at
   interrupt level with the position counter stopping where the steppers do, Alarm 10 latched
   into a dedicated ESTOP state, $X refused while asserted, everything but status reports
   blocked until the input clears AND a reset arrives. After that reset the homed flags are
   cleared, so with homing enabled motion waits on re-homing - **but with $22 off the
   controller unlocks onto a stale position after a mid-move e-stop. Enable homing before
   gantry work.** The test when the loop is wired: jog, hit the paddle, expect ALARM:10 and
   ESTOP state; clear the paddle, reset, re-home. Meter the relay contact's rest state
   against $14 ($pins shows the input live) - expect the e-stop bit back on ($14=70) if the
   contact makes the input rest asserted.
