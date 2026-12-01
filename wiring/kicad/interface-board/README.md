# Interface board - KiCad

The termination board that replaces the DB37 breakout: machine cables in through the
enclosure lid, RP23U5XBB controller fed out the other side. All connectors, no actives -
the 12 V arrives regulated from **its own mains-fed 12 V supply**, on the fourth pair off
the E-stop contactor's block. See
[`../../cabinet-power-and-grounding.md`](../../cabinet-power-and-grounding.md).

> FLAG: **NOT a 36 V -> 12 V buck.** This line said so until 2026-11-05 and it was wrong
> in a way nothing on the board shows: a buck off the motor rail ties logic ground to the
> motor return and throws away the drives' measured per-signal isolation. The board's
> 12 V input connector does not care where the 12 V comes from, so **nothing ordered is
> affected** - only what gets wired into it.

| File | |
|---|---|
| `interface-board.kicad_sch` | The schematic. Symbols are **embedded** (`lib_symbols`), so it needs no external libraries. |
| `interface-board.kicad_pcb` | **REV C, this branch: 121 x 104.5 mm, FOUR layers** - same outline, stackup and corner M3 holes as Rev B (22,4 / 117.3,4 / 5,99.8 / 117.3,99.8 from the top-left; [`../../../docs/drawings/board-mounting.html`](../../../docs/drawings/board-mounting.html) is the drilling drawing). **Top half MACHINE IN, bottom half RP23 OUT; no 36 V on it.** Rev C adds the five alarm-OR jumpers, swaps 12 V OUT and the UART1 header, renames SPIN_PWM - and since 2026-12-01 carries the toolsetter as a 6-circuit Mini-Fit with the over-travel pair in series in the e-stop run (JP6 bypass) - the Rev C section below is the record. **The rev-b branch holds Rev B as ordered; main still holds Rev A** (210 x 94, 2 layers) - the boards in hand. |
| `interface-board.pretty/` | Project footprints for the two parts KiCad's libraries lack: the 85508 jack and the 3P single-row header, both taken from the committed Molex drawings. |
| `route.py` | Regenerates ALL copper from the placed footprints - the Rev B rewrite of the channel router. Owns every track on the board; re-run it after moving a part, then refill zones via the DRC command below. GND and +12V are inner-plane zones and route themselves (every pad on both nets is through-hole); signals run as F.Cu verticals into packed B.Cu lane corridors. **Finds the board beside itself** - it carried a hard-coded Windows path until 2026-11-14 and now runs from either machine. Verticals cross a connector row on searched columns, 0.70 mm apart - track-past-via, not just track-track - with jogs in the gap above the row. |
| `fab/oshpark/` | Manufacturing outputs for **OSH Park**: gerbers (Protel extensions), Excellon drill, and `interface-board-oshpark.zip` - the one file their upload takes. Board is 210 x 94, 2 layers; their standard 1.6 mm matches the 85508 jack's 1.57 tooling. **Rev A ordered 2026-11-03**, OSH Park order xPBWS3rt, $164.95 for 3 with FedEx 2 Day - this zip is what was uploaded; the order is recorded in [`orders/`](../../../orders/README.md), where the invoice PDF is kept out of git. Regenerate after any board change with the two kicad-cli export commands, then re-zip. |
| `fab/oshpark-revc/` | **Rev C quote package - built 2026-11-26, NOT ordered.** `interface-board-revc-oshpark.zip`, 13 files, same layer set and framing as Rev B's package; regenerate with `make-fab-revc.ps1`. |
| `make-fab-revc.ps1` | Builds the Rev C quote package - DRC with refill and parity first, refuses to build if it is not clean, keeps the drill map out of the zip. |
| `rev-c-changes.py` | **The Rev C one-shot, 2026-11-26**: J19 to a row-B terminal block, J37 stood up in row A, the SPIN_0_10V rename, and JP1-JP5 placed. Refuses a board that already carries JP1. Kept as the record, including the three jumper placements that failed routing and why. |
| `toolsetter-6p.py` | **The toolsetter one-shot, 2026-12-01**: J12 to a pegless Mini-Fit 2x3 carrying the DM26's six conductors, DOOR renamed TS, the over-travel pair in series in the e-stop run (new net ESTOP_OUT), JP6 the bypass jumper in row B, and J14 west and pegless to open the routing window. Refuses a board that already carries JP6. Kept as the record, including the two JP6 placements that failed routing and the peg arithmetic. |
| `fab/oshpark-revb/` | **Rev B manufacturing outputs - ORDERED 2026-11-15**, OSH Park order G6Jj6s46, 3 boards on Four Layer Super Swift, $429.80 with UPS Next Day Air - this zip is what was uploaded; the order is recorded in [`orders/`](../../../orders/README.md), invoice kept out of git. `interface-board-revb-oshpark.zip` is the single file their upload takes: 13 files, all four copper layers (`.gtl` `.g1` `.g2` `.gbl`), masks, silks, `.gm1` outline and the Excellon drill. The drill **map** is written alongside but deliberately kept **out of the zip** - it is a `.gbr` and their uploader can mistake it for a copper layer. Outline read from the plotted gerber: **x 5..126 by y 5..109.5 - 121.00 x 104.50 mm, 19.6 sq in.** Regenerate after any board change **with `make-fab-revb.ps1`**, which keeps the refill and the map-exclusion from being forgotten. **Rev A's order record in `fab/oshpark/` is not touched by this.** |
| `silk.py` | Regenerates every free silkscreen label (function names, per-terminal signal names). Owns all board text - edit its tables, not the board. |
| `interface-board.kicad_pro` | Project wrapper. |
| `netlist.txt` | The connection list. **Generated from the routed board by `make-netlist.py`** - not hand-kept, and not from the seed. |
| `make-netlist.py` | Writes `netlist.txt` from the board. Run after any net change. |
| `interface-board-bom.csv` | **Generated** - kicad-cli sch export bom, one row per part with its board function as the value. Regenerate after any schematic change; the sensor and controller boards carry the same file beside their schematics. |
| `rev-a-validation.md` | The meter checkout for the three **Rev A** boards in hand - footprint fit, bridge sweep, net-by-net continuity against the Rev A netlist, jack-face map, first 12 V. Run it before the board meets the RP23. Its tables are from **main's** routed board, not this branch's. |
| `make-fab-revb.ps1` | Builds the whole Rev B quote package - DRC with refill, both exports, the zip. Refuses to build if DRC is not clean. Run this rather than the export commands by hand. |
| `swap-power-connectors.py` | Placed the three cabinet power feeds as Mini-Fit Jr. Kept because it carries the courtyard arithmetic for row A, which is the tightest row on the board. The 36 V one of the three has since gone. |
| `make-mech.py` | **The board as mechanical drawings, 2026-11-14**, for laying out the enclosure in Fusion. Writes `mech/interface-board-revc.dxf` (Rev C names since 2026-11-26) - perimeter, the four mounting holes at drilled diameter, and one rectangle per connector, on separate layers (`BOARD`, `HOLES`, `BODY_TOP`, `BODY_BOTTOM`, plus `FAB_DETAIL`, `COURTYARD` and `REFS` for reference). Millimetres, origin at the board's bottom-left corner, y up, seen from the component side. **The rectangles are the headers on the board - the mating plugs are bigger.** Also writes `mech/interface-board-revc.step`, untracked: the board with its connectors standing on it. The Molex bodies appear only on a machine that has the untracked `manufacturer-assets/3d/` downloads; the terminal blocks have no model anywhere. |
| `attach-models.py` | **Molex's own 3D models on the Molex connectors, 2026-11-14** - the RJ45 jacks and all three Mini-Fit Jr headers, which KiCad ships nothing for. The four STEP files are his download and sit **untracked** in `manufacturer-assets/3d/`; a clone without them still opens and passes DRC, and just lacks those parts in 3D. Each model was aligned by slicing it under the housing and matching its pins and pegs to the footprint's holes, then checked by exporting one connector alone and measuring where it landed. Re-runnable. |
| `add-fan-headers.py` | **The two fan headers, 2026-11-14**: adds J60 and J61 to the schematic and the board and slides 12 V OUT 0.4 mm west. One-shot - it refuses a board that already has J60. Kept as the record, with the two placements that were tried first and why they failed. |
| `remove-36v.py` | **The strip-down, 2026-11-14**: took J50-J55 and both 36 V nets off the schematic and the board, moved everything under the limit row up 27.5 mm, brought the east mounting holes in and redrew the outline. One-shot - it refuses a board with no J50. Kept as the record. |
| `generate.py` | **The seed that produced the first version - not the live source once KiCad has touched the file.** See the warning below. |

> FLAG: **`generate.py` is a SEED, not the source of truth once the schematic has been
> opened and re-saved by KiCad.** Re-running it overwrites hand edits and layout work.
> Same rule as the two linear-encoder boards. If the design changes, edit in Eeschema.
>
> FLAG: **AND `netlist.txt` IS NO LONGER ITS OUTPUT.** It used to be, which meant the
> only way to refresh the netlist was to run the seed - which would have destroyed the
> board. So it was hand-edited instead, and had already lost its trailer that way.
> `make-netlist.py` now derives it from the routed board, and
> `drc --schematic-parity` is what makes "from the board" and "from the schematic" the
> same statement.

## What is on it

| Machine side (top-entry, through the lid) | Controller side |
|---|---|
| 5x RJ45 vertical, one cat6 per stepper - column order **X, Y1, Y2, Z, B**, each with its limit 3P stacked below it | 2x10 IDC ribbon to RP23 **J20** (pin-for-pin), middle of row A |
| Mini-Fit Jr 3P - 3D probe (12 V); **Mini-Fit Jr 2x3 - toolsetter, since the toolsetter-6p change**: north row 12V / TS / GND, south row GND / OT / OT - all six DM26 conductors in one plug, no field splices | 2x3 IDC ribbon to RP23 **J24** servo alarms, west end of row A |
| 2x Mini-Fit Jr 2P - touch probes | Mini-Fit Jr 2P - 12 V IN (latched, so a pulled feed has no bare conductor); **12 V OUT is a 3.5 mm 2P TB on the bottom edge since Rev C**, +12V / G on its silk |
| 2x Mini-Fit Jr 2P - mist, flood | 3.5 mm TBs, one position per signal with silk names: limits 5P, VFD 4P (EN / G / G / 0-10V), probe + door 2P |
| Mini-Fit Jr 4P - VFD (Enable, GND, GND, 0-10 V) | 3.5 mm TBs passing the new inputs through: mist 2P, flood 2P, control 4P; UART1 leaves on a **1x4 2.54 mm header standing at the east end of row A since Rev C** - dupont jumpers straight to the RP23's 4-pin UART header |
| **JP1-JP5 - the alarm wire-OR jumpers**, one per axis zone in X / Y / A / Z / B order: all five shunts fitted ties the five AL lines together and **J17 pin 1 is the one alarm out for a Teensy's single motor-fault input**; shunts off = five separate alarms on the ribbon, as the RP23 expects | **JP6 - the toolsetter over-travel bypass**, west end of row B: the e-stop run goes J32.3 - J12's OT pair - J36.3 in series through the board; **shunt fitted = no toolsetter plugged, loop closed; shunt off = the DM26's NC over-travel contact is live in the chain.** Unplugged with the shunt off asserts e-stop - it fails safe |
| Mini-Fit Jr 4P - cycle start / feed hold / e-stop / spare | 5x 2.54 mm header, **GND / Step / Dir / Enable** per axis - jumper to a Teensy T41U5XBB instead of the ribbon |
| Mini-Fit Jr 4P - UART1 for CAN, **TX / RX / 3.3V / GND** | |
| **4-pin fan header - RAD FAN (J60)**, always-on 12 V: the external fan on the coolant radiator. In the top half, under the Z column, because its lead comes in through the lid like a machine cable | **4-pin fan header - CASE FAN (J61)**, always-on 12 V: the 40 mm Noctua inside the case. East end of row A, beside the 12 V pair - its lead never leaves the enclosure |

**Y1 drives the controller's Y, Y2 drives A.** The three touch/3D probe signals are
wired-OR onto one PROBE net; **the toolsetter net is TS since the toolsetter-6p change**
(it was DOOR, and the firmware never had a door input on this run) - ⚠ at the RP23 the TS
output's run lands on the **B LIMIT input, not the Door terminal**: in the ganged-Y build
Door's GPIO8 is the motor-fault input and the toolsetter is GPIO2, the freed LIMB pin -
proven 2026-12-01 when a puck press on Door threw Motor fault, see
[`../../dm26-toolsetter.md`](../../dm26-toolsetter.md). Mist, flood, control and
UART1 pass straight through, connector to output terminal, position for position -
UART1's output being the 1x4 header rather than a screw block.

**RJ45 pin map** (striped conductor = signal, solid = return):
1 Step, 3 Enable, 5 Dir, 7 Alarm; evens GND. Step and Alarm sit on opposite edges of
the jack - Step is the aggressor and Alarm feeds EStop. Signals on odds is correct on
the twists by construction: in T568 every odd pin's twist partner is an even pin.

**"Evens GND" does not say WHICH even pin, and that is where a split pair comes from.**
The twists are **1-2, 3-6, 4-5, 7-8**. So each signal's return leg must land on its
own twist partner: Step 1-2, Enable **3-6**, Dir **5-4**, Alarm 7-8. Wiring it as the
numbers read - 3 with 4, 5 with 6 - puts Enable and Dir in each other's twists. The
board cannot catch it, because all four evens are the same GND net: it passes
continuity and works, and costs only signal integrity. Drive-end terminals and the
reasoning are in [`../../hbt57112c-drives.md`](../../hbt57112c-drives.md).

**3P pin order**: 1 = 12 V, 2 = signal, 3 = GND - matches the SN04's brown/black/blue.

**Toolsetter 2x3 pin order** (J12, DM26 wire colors): north row **1 = 12 V (red),
2 = TS (brown), 3 = GND (gray)**; south row **4 = GND (orange), 5 = ESTOP in (green),
6 = ESTOP out (blue)** - each supply-row conductor sits over its return-row partner.
The over-travel pair is a floating series link in the e-stop loop, not a
ground-referenced input - see the JP6 row above and
[`../../dm26-toolsetter.md`](../../dm26-toolsetter.md).

⚠ **The limits TB and the RP23 disagree on column order - proven the hard way, 2026-11-30.**
The interface board's limit terminal blocks run **X Y A Z** (the board's column order), the
RP23's limit inputs run **X Y Z A** - land the wires position-for-position and the A and Z
columns cross: Y2's sensor reads as the controller's Z limit, and homing fails whenever the
gantry nears the back corner. Wire by NAME at the controller end, never by position, and
prove the landing with a wrench on each sensor against the live status report's Pn field.

**Touch probe 2P pin order**: 1 = PROBE, 2 = GND - and **pin 2 stays empty by design, his,
2026-11-29.** Field side is a USB-C panel pigtail in the e-stop button's flange: the cable's
red and black are tied together at the touch plate, and the pair lands together on pin 1 at
this end. The plate's return is the machine itself - tool, spindle, frame, PE bar, and home
through the 12 V supply's 0 V. The spindle-bearing link in that chain is proven in service:
the same spindle conducts through its bearings on the Mega V today. Mind the 3P sockets when
wiring: their pin 1 is 12 V, not the signal - a plate wire belongs only on a 2P's pin 1.

**The two fan headers - his, 2026-11-14.** Standard 4-pin PC fan headers, keyed, taking a
3-pin or a 4-pin plug: **pin 1 GND, pin 2 +12 V, pin 3 tach and pin 4 PWM not connected.**
**Both are always on** - the board has no actives, so nothing here switches or reads a fan,
and a PWM fan with pin 4 open runs at full speed. They run whenever the 12 V supply is up,
which includes through an e-stop. Both pins are the inner planes, so the headers took no
routing. **The case fan's pin 1 is at the BOTTOM of its header and the radiator fan's is at
the TOP** - the key on the housing is what matters, not the position. The fans come off the
12 V supply's budget: the MDR is 40 W, 3.3 A, and a 40 mm Noctua is about 0.05 A - the
radiator fan's draw is whatever that fan's label says, and it has not been read.
[`add-fan-headers.py`](add-fan-headers.py) is the record of how they went on.

🔴 **THERE IS NO 36 V ON THIS BOARD - his, 2026-11-14.** Stepper power is distributed on
the DIN rail beside the supply, on Phoenix PT 4-QUATTRO blocks, and the 18/2 motor supply
cables land there. This board carries logic and 12 V only. Three things decided it, in the
order they turned up:

- **The supply grew to 26.6 A** (XDR-960-36) under pours sized for 16.5.
- **The input connector could never carry it.** Molex PS-5556-001 table 3: a 4-circuit
  Mini-Fit Jr is **8 A per circuit** on 16 or 18 AWG with brass terminals, 7 A with phosphor
  bronze - so the doubled legs were 16 A, not the 18 this file claimed. And drawing
  55660021-SD note 10: **"parts are not designed for current sharing"**, which is what
  doubling a leg is.
- **45 cm2 of 36 V pour sat 0.2 mm over the logic planes** - roughly 0.9 nF between the
  motor bus and logic ground, calculated not measured, on a board whose whole point is
  keeping the two apart.

The rule the pours were built around still stands, and is now kept by absence: **the motor
return is not a ground and never meets logic GND on this board.**

**THIS BOARD HAS NO PE CONNECTION AT ALL, AND THAT IS DELIBERATE.** There is no earth
or chassis net on it - 42 nets and four named no-connects, none of them PE - **all four mounting holes are
unplated NPTH with no net**, and its enclosure is 3D printed, so there is no chassis
to bond. **Its GND arrives on one pad, J18.2 of the 12 V IN connector**, and leaves on
J19.2 to the RP23. The In1 plane distributes it from there.

✅ **THE TWO RULES ARE THE SAME RULE: SEPARATE EVERYWHERE, JOINED AT ONE POINT.** Logic
GND and the 36 V return do meet - **back at the cabinet's PE bar**, which carries
*12 V supply 0 V* and *motor supply 0 V* as two of its eight named conductors, see
[`../../cabinet-power-and-grounding.md`](../../cabinet-power-and-grounding.md).
**That bar is the single point, and the board staying isolated is what keeps it
single.** A second meeting anywhere - a jumper here, a shared terminal out at a
drive - turns one bond into a loop and puts chopped motor return current through
the logic ground plane. 🔴 **So do not "helpfully" tie the motor return to GND anywhere** - not at a drive, not
at the DIN blocks.

**J20 is a skipped reference.** On this bench "J20" means the RP23's stepper header;
two J20s in one enclosure invites miswiring.

## Status: verified against KiCad 10.0.8, Rev C + toolsetter-6p, 2026-12-01

| Check | Result |
|---|---|
| ERC | **0 errors.** Warnings are library-not-configured notices - the symbols and footprints are embedded, so they carry nothing |
| `netlist.txt` | **All 43 nets, plus the four no-connect pads of the fan headers** - 47 entries, 177 pads, planes included, written straight from the routed board. TS carries the toolsetter (DOOR's old run, renamed), ESTOP stops at J12.5/JP6.1 and **ESTOP_OUT** carries the far side of the series pair to J36.3. FLAG: **this is no longer an independent check.** It was one while `generate.py` produced both; now that KiCad owns the schematic the file can only be derived from it, so it is documentation, not corroboration. |
| PCB DRC with schematic parity, **all severities** | **0 errors, 0 unconnected, 0 parity issues.** 79 warnings: 50 silk over copper, 13 text-height notes on the small 0.7 mm labels, 7 silk-on-silk touches, 5 silk clipped at the board edge, 4 library notices - the same cosmetic classes Rev C carried at 74. FLAG (kept from Rev B): **a "0 parity issues" at error severity once hid 178 net-name warnings** - the labels are global now, so run it at all severities to keep the zero honest |

Reproduce with:

```
kicad-cli sch erc --severity-error --exit-code-violations interface-board.kicad_sch
kicad-cli sch export netlist --format kicadsexpr --output kicad-export.net interface-board.kicad_sch
kicad-cli pcb drc --schematic-parity --severity-all --refill-zones --save-board interface-board.kicad_pcb
```

## Open items

1. **J17 alarm pin -> RP23 LED mapping.** All five alarm pins join one net on the RP23,
   so the wiring works regardless; which pin lights which axis LED is unlabelled in the
   RP23 schematic. SETTLED off the two boards' silk - his, 2026-11-20: **the orders differ.**
   RP23 J24 reads **X Z B** top row, **Y A GND** bottom; this board's J17 reads **A Y X** top,
   **B Z GND** bottom. FLAG: **a straight ribbon therefore lands each axis on a pin the other
   board names differently - harmless electrically (one net), but an axis LED on the RP23 can
   name a different axis than the wire feeding it.** Not a fault to chase at commissioning;
   the silk, not the LED label, is the truth at each end.
2. **Footprints.** All 37 assigned and the board is placed and routed. The IDC headers
   are the standard shrouded 2.54 mm pattern (any vendor fits); the signal terminal
   blocks are 3.5 mm on the 4Ucon pattern (KF350 class fits), and the **two 12 V feeds** -
   in and out - are **Mini-Fit Jr** like the signal connectors. Board-side parts:

   | Position | Part | Qty |
   |---|---|---|
   | RJ45 vertical (J1-J5) | Molex **85508-5001** - top entry, THT, Cat5e, shielded (the tab holes are **unplated with no net** - read off the board file, both revs - so the shield floats; the patch cables are UTP, so it carries nothing), no magnetics, 16.85 mm tall. 10 ordered 2026-11-03, Mouser order 40971773. NOT the sensor board's jack - that stays the unshielded 69255-004LF, whose end must float | 5 |
   | 3P single row (J6-J11) | Molex **39-30-1039** - 5566, vertical, peg lock. 20 ordered 2026-11-03, Mouser order 40971773. **J12 left this row in the toolsetter-6p change** | 6 |
   | 2x3 dual row, **PEGLESS** (J12 toolsetter) | 5566 6-circuit **without pegs** (the -06A drawing row) - pegged pegs land dead on the X bundle streets at every legal position, `toolsetter-6p.py` has the arithmetic. Exact Molex number picked at order time, or clip the pegs off a pegged part - **to order** | 1 |
   | 4P dual row 2x2 (J15, J32, J33) | Molex **39-29-9047** (5566-04A2, tin, with pegs) - **10 ordered from Digi-Key 2026-11-20**, after the bag proved the 46999-0621s are 1x2: Molex drawing 55660021-SD was right, 46999-0621 is 5566-02A2MS-210, 2 circuits, and all 30 bought (10 on 2026-11-02, 20 on 2026-11-13) miss the 04A2 footprint - peg holes 13.60 apart against the 2-circuit part's 9.40. Matte tin 46999-0502 stayed a non-option at Mouser minimum 4800 | 3 |
   | 2P dual row (J13, J30, J31, **J18 12 V in**) | Molex **39-29-9027** - 2 ckt vertical with peg, tin. 10 ordered 2026-11-02 (Mouser 40971389), 25 more 2026-11-13. **J19 left this row in Rev C** - 12 V OUT is a TB now, so one fewer housing-and-terminals set gets made up | 4 |
   | 2P dual row, **PEGLESS** (J14 touch probe 2) | **39-31-0027, the 10 spares from the first order** - J14 moved west into the row-4 gap in the toolsetter-6p change, where pegs land on the X streets; the pegless spares fit the 5566-02A footprint exactly - from stock | 1 |
   | 3.5 mm TB 2P (J23, J34, J35, **J19 12 V out** - Rev C) | KF350-class screw block, 4Ucon pattern - **to order** | 4 |
   | 3.5 mm TB 4P (J22, J36) | same family - **to order** | 2 |
   | 3.5 mm TB 5P (J21) | same family - **to order** | 1 |
   | Pin header 1x04 2.54 mm (J40-J44, J37 UART1 out) | any breakaway header - **to order or from stock** | 6 |
   | 4-pin fan header (J60 radiator fan, J61 case fan) | Molex **47053-1000** class - the keyed 2.54 mm PC fan header, KiCad's `FanPinHeader_1x04`. The footprint drills a 1.1 mm locating hole beside pin 3; a part with no peg simply leaves it empty - **to order** | 2 |
   | Pin header 1x02 2.54 mm (JP1-JP5 alarm-OR, **JP6 over-travel bypass**) | any breakaway header, plus **6 standard 2.54 mm shunts** - from stock | 6 |

   Cable-end housings (5557, take the 5556 terminals already in stock): 3P single row
   **39-01-4031**, 4P single row **39-01-4041**, 2P dual row **39-01-2025** family, and
   **one 6-circuit dual row for the toolsetter's DM26 cable** - exact number picked at
   order time with the pegless header. There is no 2P in the 5566 single-row range - it
   starts at 3 circuits, which is why the touch probes are dual-row and self-key by
   shape against the 3P sockets.

   NOTE: **THE TWO 12 V FEEDS NEED CABLE-END HOUSINGS, WHICH SCREW BLOCKS DID NOT** - two
   more 2P dual-row. That is the whole ordering consequence of the connector change.
3. **RP23 header state, from his board in hand:** J24 already carries a bare 2x3 header,
   and **it stays bare - his, 2026-11-20: the RP23 PCB has no room for a keyed socket in
   its place.** J20 is open with plenty of room, so it gets a **shrouded** 2x10 (Digi-Key:
   CNC Tech / On Shore class, 2.54 mm vertical THT). The alarm ribbon's RP23 end therefore
   lands on an unkeyed header - mark pin 1 against the silkscreen; this board's J17 can
   still be shrouded so the interface end is foolproof.

---

## Rev C - change list, opened 2026-11-25; IN COPPER 2026-11-26

**His call, 2026-11-25: Rev C starts as a design pass on this branch (rev-c).** Nothing is
ordered. SETTLED 2026-11-26, extended 2026-12-01: **all five changes are designed in** -
placed, routed, silkscreened, ERC and DRC clean, and the quote package is built in
[`fab/oshpark-revc/`](fab/oshpark-revc). [`rev-c-changes.py`](rev-c-changes.py) is the
one-shot record of how they went on. **No order has gone out.** Rev B's fab package in
`fab/oshpark-revb/` is an order record and is not touched. Still owed before the alarm-OR
jumpers are *trusted* (not before ordering): watching a provoked fault actually close an
HBT alarm output - bench-session §6's stall.

1. SETTLED: **12 V OUT and the UART1 output header swap places.** J19 (12 V OUT) is now a
   3.5 mm 2P terminal block in J37's old bottom-edge slot, terminals silked +12V / G. J37
   (UART1 out, 1x4 2.54 mm) stands vertical at J19's old spot at the east end of row A -
   pin names TX / RX / 3V3 / G run down its east side, served by the same side-jog trick
   as the Teensy headers.
2. SETTLED: **Both SPINDLE silk labels read VFD.** J15 (the Mini-Fit Jr 4P the VFD control
   run lands on) and the bottom-edge TB J22, in `silk.py`'s tables and on the board.
3. SETTLED: **J22's fourth terminal label reads 0-10V, not PWM.** The signal is the 0-10 V
   analog speed command; PWM is a separate controller pin this board does not use.
   The net renamed to match - **`SPIN_PWM` is `SPIN_0_10V`** in the schematic's global
   labels, the board, and `netlist.txt`; `rev-a-validation.md`'s table stays as Rev A's
   record.
4. SETTLED: **the alarm wire-OR jumpers, JP1-JP5 - five shunts, one per axis, and J17
   pin 1 is the single output for the Teensy path.** The T41U5XBB runs grblHAL's single
   combined motor-fault input, and the Teensy jumper headers J40-J44 carry no alarm at
   all - so in Teensy mode this is the only alarm route: **fit all five shunts** and the
   five AL lines tie onto the AL_X rail; one dupont from J17 pin 1 to the Teensy.
   **Shunts off and the straight ribbon to the RP23 behaves exactly as today.** Each
   jumper stands in its own axis's zone between input rows 3 and 4, in J40-J44's
   X / Y / A / Z / B naming, with X OR .. B OR silked beside them and the rule printed
   once across the board. The electrical gate opened on the bench 2026-11-25: the
   machine's HBT drives measured **released when healthy** - they assert on fault, so
   the parallel OR is natively the right combination, no config flip needed - see
   [`../../hbt57112c-drives.md`](../../hbt57112c-drives.md). A broken alarm wire reads
   healthy on these drives (fails silent) - a cabling fact to know, not a reason
   against the jumpers. Routing-wise the jumpers cost zero crossings: pin 1 taps its
   AL bundle street through a B.Cu stub and a via on the street line, and the AL_X
   rail threads the top half on B.Cu, which nothing else uses up there.
5. SETTLED, IN COPPER 2026-12-01: **the toolsetter formalized - J12 is a Mini-Fit Jr 2x3
   and the DM26's over-travel pair runs in series through the board.** His call,
   2026-12-01, after the DM26 landed on splices (the field story is
   [`../../dm26-toolsetter.md`](../../dm26-toolsetter.md)). The DOOR net renamed to TS;
   a new ESTOP_OUT net carries the far side of the series pair: J32.3 (DVRD in) - ESTOP -
   J12.5 | over-travel contact | J12.6 - ESTOP_OUT - J36.3 (out to the RP23), with **JP6**
   bridging ESTOP to ESTOP_OUT at the west end of row B - shunt on with no toolsetter,
   off with one plugged; a half-seated plug asserts e-stop, failing safe. Fallout, all
   designed in: **J12 and J14 go pegless** (pegged bodies put pegs on the X bundle
   streets), **J14 slid west to x 31** so J12's three descents got the row-4 window -
   the pegless 2P spares from the first order fit it - and the limits/PRB-TS silk reads
   TS. [`toolsetter-6p.py`](toolsetter-6p.py) is the one-shot record, including the two
   JP6 placements that failed routing. ERC/DRC clean, quote package rebuilt. **The
   enclosure lid follows the board**: TOUCH 2's cutout moved with J14 and the toolsetter
   cutout grew to the 2x3 - `mech/` regenerated.

---

## Rev B - designed on this branch, 2026-11-09; 36 V stripped 2026-11-14

**His call, 2026-11-09: "proceed with this alternate design and see how it shakes out."**
This branch is that design: placed, routed, ERC/DRC clean, silkscreened, mounting sheet
regenerated. ~~🔴 **THE FAB STILL WAITS** until Rev A's lessons are in - no order goes out on
the back of this branch alone.~~ SETTLED: **ORDERED 2026-11-15** - OSH Park **G6Jj6s46**, 3
boards, Four Layer Super Swift, $391.80 + $38.00 UPS Next Day Air = **$429.80**, recorded in
[`orders/`](../../../orders/README.md). The gate did its job: the one Rev A lesson so far,
the J16/J17-first silk relabel, went in before the gerbers. Anything Rev A teaches from here
lands in a Rev C.

**In production since 2026-11-17 04:57** (OSH Park's status, read 2026-11-20). If fab
finishes 2026-11-21 it ships for Saturday delivery on the Next Day Air; otherwise the
boards land Monday or Tuesday.

### What it came out as

| | |
|---|---|
| **Board** | **121 x 104.5 mm, 4 layers** - 19.6 sq in, ~$196 at his $10/sq in 4-layer rate, against Rev A's $153. It was 133 x 132 / ~$272 with the stepper power row; taking the 36 V off gave back **27.5 mm of height** (the bus band) and **12 mm of width** (its east channel). |
| **The halves** | **Top half MACHINE IN** (jacks + limit 3Ps, then the misc inputs), **bottom half RP23 OUT** (ribbons + Teensy headers + the two 12 V feeds, then the signal TBs on the bottom edge, field wiring off the south side). A heavy silk divider with MACHINE SIDE - IN / RP23 SIDE - OUT names them - one silk color is all OSH Park prints, so the zoning does what color coding would have. |
| **Stepper power** | **Not here.** DIN rail, beside the supply - see the 36 V note above. |
| **Stackup** | F.Cu signal / In1.Cu **solid GND plane** / In2.Cu **solid +12V plane** / B.Cu signal. Every GND and +12V pad is through-hole, so **both nets routed themselves** - zero GND or 12 V copper on the signal layers. That plane pair is what deleted Rev A's 24 mm corridor. |
| **What bought the clean halves** | Jack pitch opens 18 -> 24 mm, and each column's five nets (LIM, STEP, EN, DIR, AL) drop in **one bundle street** east of the column. The misc inputs tile one per inter-bundle zone, so no fixed vertical ever pierces a connector. The first Rev B cut proved the packed version of this order unroutable - 25 verticals cannot pierce two Mini-Fit rows at 18 mm pitch - which is why that cut interleaved the rows; the wider pitch is what undoes it. |
| **Zone balance** | Control 2x2 sits in the X column's zone and the 3D probe 3P in the B column's zone - a 2x2 beside the UART 2x2 outruns the crossing columns one zone can hold. Row B follows its sources: CONTROL, LIMITS, PRB/DR, SPINDLE, MIST, FLOOD, UART, west to east. |
| **Mounting holes** | All four at the corners. The UART output header slid 7 mm west along row B to free the south-east one. |
| **Fan headers** | Two, added 2026-11-14, one per half. The radiator fan took the one empty zone in input row 3, so the board's title moved to the south-west corner; the case fan fits at the east end of row A because 12 V OUT slid 0.4 mm west. No change to the outline or the area. |

### Cost, against his settled rates

SETTLED: **THE RATES ARE HIS, OFF OSH PARK, 2026-11-09.**

| Prototype service | Rate | Ships |
|---|---|---|
| **2 layer** | **$5 / sq in** | **9-12 days** |
| **4 layer** | **$10 / sq in** | **9-14 days** |

✅ **NO BARGAIN TIER IS LOST BY GOING TO 4 LAYERS - that was the open worry and it is closed.**
Both are the **same prototype service**. The whole cost of the fourth and fifth copper layers
is **double the rate and up to two more days**; there is no minimum area to clear and no
different class of service to fall into.

NOTE: **And the 2 layer rate checks against his own order** - 30.6 sq in at $5 is **$152.99**,
the order came to **$164.95** with FedEx 2 Day, leaving **$11.96** of shipping.

**Rev B lands at 19.6 sq in: ~$196 at the prototype rate against Rev A's $153.** How it
got there is the table below. NOTE: **the order itself went out on a different service** -
the G6Jj6s46 invoice reads **Four Layer Super Swift at $391.80** for the set of 3, which
is $19.99/sq in against the prototype table's $10, plus $38.00 UPS Next Day Air: the
expedited tier, bought for speed. The $10 prototype table above stays the reference for
any board that can wait.

| Cut | sq in | ~cost | What bought it |
|---|---|---|---|
| Packed, rows interleaved | 17.3 | $173 | the first attempt |
| Clean IN / OUT halves | 19.6 | $196 | 24 mm jack pitch, so every vertical gets a street |
| Plus stepper power | 27.2 | $272 | the 36 V band and its east channel - **withdrawn 2026-11-14** |
| **36 V back off** | **19.6** | **$196** | DIN rail distribution, his, 2026-11-14 |

FLAG: **THE INVOICE CANNOT SERVE AS RATE EVIDENCE TO A SCRIPT.** It moved to
[`orders/`](../../../orders/README.md) on 2026-11-14 and is no longer tracked - it carries a home
address and this repo is public. Read by eye it says $152.95 per set of 3 plus $12.00 FedEx 2 Day.
`oshpark-order-invoice-xPBWS3rt.pdf` is **image-only** - there is no extractable
text in it, so no rate or line item can be read back out. It records that the order happened,
not what it cost per unit area. **A text PDF or a saved quote page would.**

### The order gate, as it closed - and what stays open

1. **Rev A's lessons.** He is wiring Rev A now; the Rev B order went out 2026-11-15 with
   the one lesson collected so far folded in. Anything Rev A teaches from here is a Rev C
   note - keep collecting them in this list.

   The first one, from the bench 2026-11-15: **the bold destination labels under the
   ribbon headers - RP23 J20 STEPPERS, RP23 J24 ALARMS - get read as the part's own
   reference**, RP23 prefix or not, because J16/J17 sit small out at the board edge where
   nothing draws the eye. It cost a false alarm chasing a dead AL_X that was a wrong pad.
   SETTLED: **folded into Rev B 2026-11-15** - the labels now lead with the part:
   **J17 - RP23 J24 ALARMS** and **J16 - RP23 J20 STEPPERS**, in `silk.py` and on the
   board, DRC clean, and the quote package in `fab/oshpark-revb/` carries it.
2. **Lid cutout and mounting.** 121 x 104.5 against Rev A's 210 x 94, M3 at the four
   corners - 22,4 / 117.3,4 / 5,99.8 / 117.3,99.8 - the regenerated
   [`board-mounting.html`](../../../docs/drawings/board-mounting.html) has the drawing.
3. **4-layer gerber export.** Done, and ordered as G6Jj6s46 - `fab/oshpark-revb/` holds the
   package and the zip, now an order record like `fab/oshpark/`. **Neither gets overwritten**
   by later board work; a Rev C gets its own folder.
4. SETTLED: **the 36 V input and the supply that outgrew it - both closed by taking the 36 V off the board, his, 2026-11-14.** The history, shortest form: a 5.08 screw block, then Mini-Fit Jr with doubled legs so a pulled feed had no bare conductor, then an XDR-960-36 at 26.6 A against pours sized for 16.5 and a connector good for 16. Distribution is on the DIN rail now, and what bounds the fault current there is a cabinet question, in [`../../cabinet-power-and-grounding.md`](../../cabinet-power-and-grounding.md).
