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
toolsetter 3P **J12** (1 = 12 V, 2 = signal, 3 = GND); the signal rides the DOOR net, and the
firmware reads it as **Toolsetter - proven by $pins on the live board, 2026-11-30, pin 2**
([`../commissioning/panel-power-up.md`](../commissioning/panel-power-up.md)). Cable-end housing
is the 3P 5557, 39-01-4031, with the stocked 5556 terminals.

| Wire | The sheet says | Lands on |
|---|---|---|
| Red | DC24V supply | **J12 pin 1** (+12 V - see the rail flag) |
| Gray | 0V | **J12 pin 3** (GND) |
| Brown | NO (inverse output) - with orange, the output pair, "Type: AC/DC" | **J12 pin 2** (signal) |
| Orange | the output's other leg | **J12 pin 3**, spliced with gray to one tail - two wires do not crimp into one 5556 |
| Green | over-travel pair, NC | **in series with the DVRD-36 contact** - next section |
| Blue | over-travel pair, NC | **CONTROL J32 pin 3** |

FLAG: **THE RAIL IS 12 V AND THE SHEET'S POWERED DIAGRAM SAYS DC24V.** The output rating line
reads DC5-24V, which says the electronics likely run down here, but nothing proves it yet -
the first OWED check below settles it before anything else is trusted. Applying 12 V to a
24 V-rated device risks nothing; trusting an untested one does.

OWED - bench, before the plug meets the board:

1. **Power red/gray at 12 V** (bench supply or the board's own socket with the output legs
   unconnected) and watch the LED and the output with a meter. No life at 12 V is a decision
   point - there is no 24 V rail in the cabinet.
2. **Meter the brown/orange pair's actual behaviour.** "Type: AC/DC" reads as an isolated
   solid-state contact, in which case leg order is free - but confirm neither leg carries
   supply volts against gray, and which way it switches on a press: "inverse output" could
   mean closed at rest, open on touch. The firmware sense setting follows what the meter
   says, not what this file guesses.
3. **Trigger direction on the live board**: press the plunger and watch the status report's
   toolsetter bit, same drill as the probe's owed $6 check.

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
