# Wiring

How the boxes connect to each other and to the machine. Decisions, not measurements - anything
metered off the machine belongs in [`../commissioning/`](../commissioning).

| | |
|---|---|
| [`db37-axis-interconnect.md`](db37-axis-interconnect.md) | Controller box ↔ remote breakout box: one 1.5 m DB37 carrying Step/Dir/EN/GND/AL/Limit for five axis blocks, plus the 5 V and 12 V pairs beside it |
| [`breakout-box.md`](breakout-box.md) | What is in the breakout box, the Mini-Fit Jr back panel, the SN04-N limit sensors and the SN04-N2 that replace them, and the one ground arrangement that matters out at the machine |
| [`cabinet-power-and-grounding.md`](cabinet-power-and-grounding.md) | The two incoming circuits, the two E-stop switches in series - a mushroom at the bed and the magnetic paddle below - and the contactor they drive, the 2 x 8 block's four pairs, the separate mains-fed 12 V logic supply, the 36 V 600 W motor supply and why its variable output is a hazard, the single bar every ground lands on, and why the USB cable defeats the isolation |
| [`dm26-toolsetter.md`](dm26-toolsetter.md) | The DM26 contact toolsetter on the apron - the 6-wire powered NO build in hand: the sheet's numbers transcribed, the six wires onto J12 and the CONTROL plug, the over-travel pair in series with the DVRD-36's e-stop contact, proven end to end 2026-12-01 - runs at 12 V, and on the machine a press asserts the toolsetter input with the probe input quiet, after the one surprise: the RP23's Door terminal is motor fault in this build, so DR lands on the B limit input |
| [`hbt57112c-drives.md`](hbt57112c-drives.md) | The four HBT57C-family all-in-one closed-loop steppers - three HBT57112C, an HBT5776C on Z (his, 2026-11-25/26; the IG57 they replaced stays in the file as the IG57 record): the part table off the committed manual, the measured alarm sense, the Cat 6 and 18/2 cabling, and both controllers' 5 V buffered stepper outputs meeting the 4.5 V input floor |
| [`panel-schematic.html`](../docs/panel-schematic.html) | **The drawing.** Six sheets of hand-authored SVG: the 220 V power chain, the two control circuits, the 110 V side, the PE bar, and the DC side off the supply outputs - with wire colour and gauge on every run. **Derived, never authoritative** - `cabinet-power-and-grounding.md` is where the decisions live. Not a DIN rail layout; that gets done with the real components |
| [`kicad/interface-board/`](kicad/interface-board) | The termination board replacing the DB37 breakout: 5 RJ45 + 5 prox pairs, probes and spindle in Mini-Fit Jr, ribbons and terminal blocks out to the RP23U5XBB controller |
