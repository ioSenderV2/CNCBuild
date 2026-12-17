# Machining: finished at home, on the mag drill

> Split out of `end-plates-risers-and-spindle.md` on 2026-10-02 - the section below is
> **verbatim**, nothing was re-decided in the move. Its nine siblings are listed in
> [`README.md`](README.md).

---

SETTLED: **There is no mill trip - his, 2026-11-28.** Every remaining accurate hole is drilled at
home on the **mag drill**. **The Z plate is machined** - drilled, counterbored at 6.2 under the
bigger bit, done 2026-12-07. The **X carriage plate** is in hand and being finished: holes to
open to 5.2 and counterbore (X1-X16), 4.2 and tap M5 (the 24), and counterbores on XD1/XD4. The
**Z stop block** and the **two X gantry shelf supports** are still to be machined. **The STRETCHED
Z plate joined the list 2026-12-16** - 216 x 170 x 1/2" per the regenerated Sheet 4, waterjet
outline and rough holes like the last one, then the same open-to-6.35, two-depth counterbores and
M8 taps at home; the installed 180 plate comes off at the swap and its blocks, spacers, nut and
clamps transfer bolt for bolt. Why: the spindle's oversize rear collar parks the collet 50 above
the vacuum table at full down, and the stretch puts it 10 over - the registry's Z_SPINDLE_DROP
carries the chain. **Until it arrives, the installed 180 plate carries the workaround**: the top
clamp drops 35 onto four new M8 taps, collet to ~15 over the table -
[`../commissioning/z-clamp-workaround.md`](../commissioning/z-clamp-workaround.md) is the
drilling sheet (make-pdf -Doc zclamp prints it).

**THE NUT DOUBLER WAS REMADE - Sheet 2d's face-hole positions missed the as-built nut by
roughly the registry's open 8.** Bolted to the drawn XD1-XD4 the doubler sat 10 above the upper
blocks where the sheet says 3, and flat against the plate the drawn holes showed raw aluminium.
The method that worked, and the instruction for any repeat: build the doubler-and-sole-plate
stack first (end-face row 4.2 tapped M5, 14 deep max, spotted through the sole plate's own
holes), let the ball nut place it - the sole plate sits tipped about a degree, which is free
nut rotation, not an error - then spot the four face holes through the plate's o6 and drill
4.2 / tap M5 at the spots. As built it carries a 0.5 shim between doubler and plate, full
footprint, with the four holes through it. OPEN: **two measurements still owed off the
machine**: the ball nut housing's height across its mounting face (settles NUT_AXIS_TO_FACE's
open 8 in the registry), and the old-to-new face-hole offset with direction. Sheets 2d and 3a
still carry the drawn positions until those land.

SETTLED: ~~**THE X CARRIAGE PLATE CAME BACK AS THE RETIRED REVISION - found 2026-12-04, tape on
the part.**~~ **The shop recut it - the replacement arrived 2026-12-07, one-day turnaround.** It
came back spot-piloted throughout with only the four doubler holes (XD1-XD4) drilled through;
everything else finishes at home per Sheet 3a. What follows stands as the record of the
miscut: the delivered plate measured **154 across: the 2026-10-26 drawing (407 x 154, rail rows 20/134,
holes drawn at finished 4.2/5.2)**, not the 430 x 170 that was ordered. The order email
(W054286, 2026-11-02) attached the CORRECT new DXF - byte-identical to the repo's - and the
shop's own work order receipt reads 16.929 x 6.693 in, which IS 430 x 170; the part matches
neither, only the file from the October quoting round that carried the same name. So the shop
cut from the file they already had, against their own work order. **The Z plate in the same
order was cut to the CURRENT drawing** (180 x 170), which assumes the new Z rail pitch of 116;
the old carriage revision puts the rails at 114, so the two delivered parts disagree by 2 mm
across the rail pair. The tell on the bench: the old revision has **no o2 pilots at all** -
its small holes were drawn at 4.2 and 5.2. The two **front fins**, the two **X end plates** and
the three **interposer bars** are made and **bolted on the machine**. The Lagun material below
stands as the record of the plan the waterjet and the mag drill overtook.

~~Accurate holes are drilled on **a single visit to a friend's shop**~~ (no longer - see above) -
a **Lagun** mill, 4' × 1' bed, **manual X and Y**, DRO to be confirmed. **Not Laguna**, which is a woodworking brand and is what
this file said until the maker's plate was photographed: **Republic Lagun Machine Tool Co, 1000 E.
Carson, Carson CA 90749, and the casting says MADE IN SPAIN** - a Spanish knee mill badged by the US
arm. Recorded because the name is what a future session would search on.

**Two different companies carry the name and only one built this machine.** Lagun Machine Tools SL of
Azkoitia, in the Basque country, has been building milling machines since 1954 and is part of the
Maher group; Republic Lagun was founded in California in 1968 as the US arm and trades today as Lagun
Engineering. The castings are Spanish, the badge is American.

**The FTV-2 manual and the FTV-2F brochure are committed**, not linked - see
[`../manufacturer-assets/index.html`](../manufacturer-assets/index.html). SETTLED: ~~**Garen's exact model
is not confirmed and the two differ in travel** - the FTV-2F is 977 x 406 of X by Y manual, the plain
FTV-2 is listed at 838 of X.~~ Dead with the trip, 2026-11-28 - nothing is going to that mill.

SETTLED: ~~**Every plate needing accurate holes must be fully dimensioned before that trip**, including
assemblies that will not be built for months: **X carriage plate, Z plate, two X end plates**. One
more plate on the visit costs an hour; a second trip costs a weekend.~~ The one-trip discipline died
with the trip, 2026-11-28.

SETTLED: ~~**The trip is ALUMINIUM ONLY now. Only steel went to the waterjet service.**~~ Then the
waterjet took the aluminium too - the Z plate and X carriage plate came back rough-holed, 2026-11-28.

FLAG: **The 2026-10-02 rework put three more parts on this trip.** The list had been shrinking; it is
not any more:

| Part | Why the mill |
|---|---|
| **Two Y front plates**, 1/2" | the 8-bolt corner-bore pattern. **No window** — they are solid |
| ~~**The rear plate**, 1/4" steel, {{REAR_PLATE_L_ORDERED}} long~~ **OFF THE TRIP - the waterjet cut it** | It was here for two 8-bolt patterns a metre apart that must match extruded bores, and because the part may exceed the machine's X travel. **Both patterns came cut, and the near one fits: all eight bolts enter a Y beam end with the extrusion's bottom face flush with the casting opening.** The Y2 end is untried |
| **Interposer bars**, 60 × 150 × 3/8" - two for Y, plus X | six tapped M5 under a bearing face and six flange clearance holes, all in a small part |

SETTLED: **All six bolt-on plates are DONE and off the trip.** Two **11 7/8" × 39 5/16" × 10
gauge steel** outboard plates, three **45 mm × 1 m × 4 mm 6061** front strips, and the **4 11/16" ×
39 5/16" × 1/4"** X back joining plate. **The three front strips and the X back joiner were
machined at home and are installed on their beams.** The two steel outboard plates came back from
the waterjet with every hole cut, and an M8 passes a random sample of them.

They had been "no mill needed" on a sound argument: every hole is a ø9 clearance into a T-slot and
the nut slides to meet the bolt, so an individual hole's position hardly matters. **His call
overrules it on a different one** - 14 holes on a strip and 28 on a back plate, 126 across the six,
is more hand layout than comes out straight. A wandered row still bolts up and merely fights for an afternoon - the
holes are not needed perfect for the joint, they are wanted perfect for the assembly.

REJECTED: **A sharper reason stood here for the front strips and the 2" stock removed it.** While they were
45 wide they filled the block gap exactly, so a row wandering in Y drove the strip into a bearing
block. At 50.8 the strip runs *under* the blocks and the next obstruction is the rail, 9.6 away.

SETTLED: **The X-traverse question that gated this group is dead**, along with the rear plate's.
**Nothing a metre long is going on the mill.** The hand-layout worry the group was put on the trip
for - 126 holes across the six, more than comes out straight by hand - was answered the other way:
the strips and the joiner came out at home, and the jet did the rest.

SETTLED: **The two X end plates are specified** - one drawing, one setup, with the stepper holes omitted
on the idle end.

**Triage - not everything needs the mill:**

| Home drill press | The mill |
|---|---|
| Beam joining plates - 9 mm clearance into T-slots at 150 mm, and the T-nut moves to meet the bolt | Rail mounting patterns |
| | Bearing block and nut housing patterns, with counterbores |
| | The 8-bolt end plate patterns that must match the extrusion corner bores |

## The two Z rails need nothing special

Two rails parallel and coplanar over 407 mm is what decides whether the Z runs sweetly or binds, and
it is tempting to try to buy that at the mill. **There is nothing to buy.** Both rails tap **M5
straight into the plate**, so both patterns are fixed — drill them to the sheet and move on.

**The adjustment is the rail's own and it happens at assembly**, not here: HGR20's mounting holes are
**ø6 through under a ø9.5 counterbore** on an M5, about a millimetre of float. The procedure for
using it — lock rail one, then set rail two one fastener at a time — is an assembly step and lives in
[`assembly.md`](assembly.md).

## Scribe the extrusion bolt patterns; do not punch them

**Scribe two lines and tick four stations along each** - that is the eight-hole pattern at a beam
end, and it is quicker and more accurate than the alternative. **Punching through an offcut of the
`30-6060` is the less accurate of the two**: you are working off that offcut's own bores, which are
extruded features, and their error comes with you.

It costs nothing to be approximate here in any case. Every one of these holes is **ø9 clearance on
an M8** - about a millimetre of float, which this joint wants because it works by friction rather
than bearing.

**Take instead:** a scriber and a centre punch.

## Each plate only has one WCS origin for the holes to be drilled

Pick a corner, dimension every hole from it, **never chain dimensions**. On a manual mill with a DRO
the operator types absolute coordinates; chained dimensions accumulate error and invite arithmetic
slips.

---
