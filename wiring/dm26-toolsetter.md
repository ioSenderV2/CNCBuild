# DM26 toolsetter

The toolsetter that stands on the apron (placement:
[`cabinet-power-and-grounding.md`](cabinet-power-and-grounding.md), his 2026-11-07 siting note):
a **DM26 contact tool-setting probe**, Shenzhen Pei Hai Chuan, in the **powered 6-wire
normally-open build** - counted on the cable in hand, 2026-12-01. Everything below is
transcribed from the paper sheet in the box ("DM26 Structure and Electrical Wiring Diagram"),
because datasheets are committed, not linked.

## The device, off the sheet

| | |
|---|---|
| Travel | 5 mm, pre-set 0 mm |
| Repeat accuracy | 0.001 at an approach of 50-200 mm/min |
| Contact force | 1.0 N - **installation must be vertical** |
| Contact life | 3 million operations |
| Protection | IP67; a blow port on the side takes a Ø4 air pipe |
| Output rating | DC5-24V, 20 mA max, 10 mA recommended, resistance load |
| Cable | 5 m oil-resistant; the first 1.5 m in 8 mm stainless sheath (30 N tensile, R7 bend) |
| Body | Ø50 base, Ø38 body, 71 tall; two Ø4.5 mounting holes on a Ø40 circle |
| LED | the NO build has one, lit when working |

## The six wires and where they land

The sheet's "normally open type 6 lines" diagram. Board side is the interface board's
toolsetter 3P **J12** (1 = 12 V, 2 = signal, 3 = GND); the signal rides the board's DOOR net
to the DR output terminal. ⚠ **At the RP23 the DR run lands on the B LIMIT input, not the
Door terminal - see "Where DR lands at the RP23" below.** Cable-end housing is the 3P 5557,
39-01-4031, with the stocked 5556 terminals.

| Wire | The sheet says | Lands on |
|---|---|---|
| Red | DC24V supply | **J12 pin 1** (+12 V - see the rail flag) |
| Gray | 0V | **J12 pin 3** (GND) |
| Brown | NO (inverse output) - with orange, the output pair, "Type: AC/DC" | **J12 pin 2** (signal) |
| Orange | the output's other leg | **J12 pin 3**, spliced with gray to one tail - two wires do not crimp into one 5556 |
| Green | over-travel pair, NC | **in series with the DVRD-36 contact** - next section |
| Blue | over-travel pair, NC | **CONTROL J32 pin 3** |

MEASURED, his bench, 2026-12-01: **it runs at 12 V.** Red/gray on 12 V, the LED is off at
rest and comes on when the puck is pressed - normally open, closed on press, exactly the
sheet's NO build. The sheet's DC24V label on the powered diagram was the worry (the rail is
12 V, and there is no 24 V in the cabinet); the output rating line's DC5-24V turned out to
be the truth.

MEASURED, his bench, 2026-12-01: **brown carries no voltage against gray, pressed or not,
with red/gray powered** - the output pair is a volt-free contact, as the sheet's "Type:
AC/DC" wording said, so leg order is free. And the stakes were lower than this file first
claimed anyway: per the committed RP23 manual extraction
([`../manufacturer-assets/`](../manufacturer-assets/index.html), RP23U5XBB V2.02 row), the
board's **limit, control and probe inputs are opto-isolated and 12/24 V powered** - not bare
3.3 V pins - so even a leg carrying 12 V could not have hurt the input this signal lands on.

## Where DR lands at the RP23 - the Door terminal is motor fault in this build

Found the hard way, 2026-12-01. First plug-in went DR -> RP23 Door terminal, as the
interface board's design always said - and a puck press threw **Motor fault**, while the
toolsetter indicator sat asserted no matter what. Both symptoms have one cause, read
straight off the committed schematic
(`RP23U5XBB-V2.02-Schematic.pdf`, MCU sheet's pin-assignment table):

| Terminal | GPIO | What this firmware build calls it ($pins, 2026-11-30) |
|---|---|---|
| Door | GPIO8 | **Motor fault** |
| B limit (LIMB) | GPIO2 | **Toolsetter** |

Every other $pins number cross-checks against the same table (limits X/Y/Z = 6/5/4 =
LIMX/LIMY/LIMZ, probe 7 = PRB, cycle start 9, feed hold 10, e-stop 11), so the pin numbers
are GPIOs and the mapping is airtight. The build freed LIMB when it went 3-axis and
reassigned it as the toolsetter input; the Door pin is its motor-fault input. So: the puck
on the Door terminal reported Motor fault, and the toolsetter function was reading the
open LIMB terminal - which reads asserted at default sense, like every open input on this
chain.

SETTLED: **the DR run's RP23 end moves to the B limit input terminal, by silk name.**
Nothing changes at the interface board, in J12, or in the firmware. Same lesson as the
limits columns: wire by NAME at the controller end - and now also by the BUILD's name for
the pin, which $pins gives and the terminal silk does not.

FLAG, for when the drive-alarm ribbon lands: **motor fault = GPIO8 means the J24 alarm
chain is meant to arrive on the Door net - a solder-jumper choice on the RP23**
(servo_error sheet: JP4 ties the chain to e-stop, the factory default; JP6 ties it to
Door). Check which jumper is actually closed on this board then, or the drive alarms will
assert e-stop instead of motor fault.

MEASURED, at the machine, 2026-12-01 - **the move works.** With DR on the B limit terminal:
press the puck and the toolsetter input indicates pressed; select the probe input and press,
nothing - the toolsetter and the probe are cleanly separate inputs, which was the whole
point of the split. **$6=3 is the keeper** - his, same day: the invert setting is a mask in
this build, bit 0 the probe (the touch-plate keeper from 2026-11-30), bit 1 the toolsetter.

## Rev C formalizes all of this - designed in 2026-12-01, not ordered

Everything below describes the wiring on the boards in hand (Rev A/B), which runs on two
field splices. **The Rev C board design now carries the whole device properly**, his call
2026-12-01: J12 is a **Mini-Fit Jr 2x3** taking all six DM26 conductors in one plug -
north row 12V / TS / GND (red, brown, gray), south row GND / OT / OT (orange, green,
blue) - the DOOR net is renamed **TS**, and the **over-travel pair runs in series through
the board's e-stop path** with a bypass jumper (**JP6**: shunt fitted = no toolsetter,
loop closed; shunt off = the NC contact live in the chain; a half-seated plug asserts
e-stop, failing safe). The board-side record, the pegless-connector reasoning and the
routing story are in the interface board's
[`README`](kicad/interface-board/README.md) and `toolsetter-6p.py`. Until a Rev C board
is ordered and built, the splice wiring below stays what the machine runs.

## Over-travel into the e-stop loop

His call, 2026-12-01: **the green/blue pair goes in series with the DVRD-36's contact on the
controller's e-stop input.** Both contacts are closed-when-healthy, so the series pair keeps
the loop's proven sense - either one opening reads as e-stop, and **$14=262 stays as set**.
The sheet's own words for the pair: NC, "emergency stop after signal is broken."

The splice is at the board end, where both cables already arrive: the 22/2's working
conductor from DVRD terminal 15 joins **green**, and **blue** takes its place in the CONTROL
plug's position 3 (J32 - the loop's panel end, the terminal-18 jumper to the 12 V supply's
0 V, and the loop's history are in
[`cabinet-power-and-grounding.md`](cabinet-power-and-grounding.md)).

The pair is rated **DC24V 20 mA** - fine for the logic loop it is joining, which carries only
the controller input's pull-up. 🔴 **It must never switch the contactor coil chain.**

OWED - after the splice, re-prove the loop end to end: rail up, DVRD NORM, toolsetter at
rest, E clear from Pn; then press the toolsetter past its 5 mm and watch E assert.
