# The spoilboard and the Z envelope

Where the work surface sits, and what that costs at both ends of Z travel. This is the file that
closes the **Z travel floor** item the Z carriage budget waited on: the question was never "how much
travel can we get" but "where does the travel sit relative to the spoilboard", and the answer turns
out to be set by the spoilboard rather than by the machine.

> **Read the direction of the trade first, because it is counter-intuitive.** Thinning the spoilboard
> does not buy cut depth, it *loses* it. The tool's reach downward is fixed by the gantry; the work
> surface is what moves. Every millimetre taken out of the stack lowers the surface **away** from the
> tool, and every millimetre added lifts it into reach.

---

## SETTLED: The Mega V tee track spoilboard is carried over - settled 2026-10-11

The 1 m square T-track spoilboard was a Mega V addon, and used listings split about evenly between
machines with and without it, so parting with it costs nothing on the sale. The four **16 mm
aluminium tee track extrusions** are the expensive part of it and the new machine needs a tee-slot
fixturing surface regardless. There is no case for selling aluminium that would then be re-bought.

FLAG: **The profile is non-standard, so every figure for it is his.** 2026-10-11: **16 thick, 250 deep,
47" wide, eight slots, 8 mm opening.** Across the 250 that is **2 × 16 end flats, 7 × 22 inner flats
and 8 × 8 slots**, which sums to exactly 250 - his breakdown, and `TT_PLATE_W_CHECK` is in the
registry to hold it closed.

OPEN: **Two figures in this profile were wrong before that breakdown arrived.** The plate was carried at
**20 thick** for one commit, off his first description of the Mega V stack - the 4 mm comes straight
off the bed's top. And the slot pitch was given as **40**, which needs 280 mm of span across a 250
plate; the flats make it **30**. `TT_SLOT_PITCH` is therefore derived from the flats rather than
stated, because the flats are what he measured and a stated pitch is what went wrong.

**What does not come across is the three 2040 extrusions.** On the Mega V they are the only support
under the rest of the stack, at **500 mm centres**, and that is why the board springs under the
cutter. Laid flat on a continuous plywood top skin the aluminium is supported everywhere and the
spring problem disappears - so the 2040s have no job left, and putting them back under the plates
would re-create exactly the spans being got rid of.

| The Mega V stack, his measurement | mm |
|---|---|
| Three 2040 extrusions, **laid flat** | 20 |
| Four tee track plates, 250 mm × 47" | 16 |
| One 3/8" MDF sheet | 9.5 |
| Six 19 mm MDF strips between the tracks | 19 |
| **Layer sum** | **64.5** |
| **Measured total, and the figure the Z chain uses** | **67.5** |

OPEN: **The sum and the measurement are 3 mm apart and I cannot reconcile them.** The measured 67.5 is
the one the envelope runs on - it is the figure off the real board - but a 3 mm gap is more than MDF
nominal-against-actual accounts for, so one of the layer figures is loose. It changes nothing that
gets built, because the stack on this machine is made up in MDF to suit; it is recorded so nobody
later reads the layer sum as a check on the total.

## FLAG: The height trap - a thinner stack cannot be surfaced

Bed the tee tracks straight on the box and keep only the 19 mm strips and the surface lands at
**39 mm** above the top skin. The tool tip floor is **45.2 mm**. The surface is then below the tool's
reach entirely, so it cannot be surfaced - which is the one job the sacrificial layer exists for.

**So any stack that drops the 2040s has to put that 20 mm back above the aluminium** - and with the
plate at 16 rather than 20 there is 4 mm more to find. The MDF above is what makes it up, and it is a
build-time choice rather than a dimension: aim the **surface at 67.5**, which is what the Z envelope
below is worked against.

| The stack as built on this machine - his, measured on the real board 2026-12-16 | mm |
|---|---|
| 1/2" T-slot plate, bedded directly on the box's top skin | 12.7 |
| Two 1" MDF sheets | 50.8 |
| 3/4" vacuum table on top | 19 |
| **Measured total - the WORK SURFACE above the top skin** | **87** |

NOTE: The nominal layer sum is 82.5 against the measured 87 - the same looseness the Mega V table
above carries, and the measurement is the figure to use, for the same reason.

FLAG: **This table supersedes the two-sheet ultra lite plan it carried before** (tee tracks at 16
plus 2 x 25 MDF, surface at 66). `MDF_LAYER_T`, `MDF_LAYERS` and `SPOIL_SURFACE` in the registry
still describe that older stack's layers; the 3D model draws those layers with the **vacuum table
(VAC_TABLE_W x VAC_TABLE_T) on top**, centred on the MDF as a stand-in for wherever it sits.

🔴 **THE Z ENVELOPE BELOW IS WORKED ON A 67.5 SURFACE AND THE 180 Z PLATE - both superseded.** The
measured anchors now are: on the installed 180 plate the **collet nut face sat 50 above the 87
surface at the hard bottom** - the spindle bottoms on its oversize rear collar and cannot slide
lower, see [`spindle-and-mount.md`](spindle-and-mount.md) - and the **stretched 216 plate drops the
spindle 40**, putting the collet about **10 over the vacuum table** at the hard bottom. Every
figure below that is measured from the surface or quotes the 45.2 tool tip floor predates both
measurements; re-derive from the registry's Z_SPINDLE_DROP chain before leaning on one.

**Surface the MDF, never the aluminium.** Bedded on the box the remaining problem is flatness and
tram, not stiffness, and a sacrificial layer the machine can skim solves both. Tee nuts in the
tracks hold the MDF down, counterbored well below the surface so there is depth to skim into.

## The MDF's own footprint - his, 2026-10-11

**The board only has to cover the range the tool can reach**, which is smaller than the aluminium
under it, so it is cut back on three sides:

| Edge | Where it lands |
|---|---|
| Front | **flush with the tee track bed's front edge** |
| Back | `SPOIL_BACK_SHY` = **200** short of the rear plate |
| Each side | `SPOIL_SIDE_SHY` = **150** short of the side plate's inside face |

That puts it at X 153.43-1057.81 and 206.35-1006.35 fore-aft - **904.38 × 800**.

SETTLED: **It covers the sweep.** The tool tip runs X 192.62-1018.62, inside the board by **39.19 each
side**, and reaches back to 221.95, inside by **15.60**. **The tool overruns the FRONT edge by
45.00** - and that is the aluminium's own edge, so the bed stops there too.

SETTLED: **The front overrun is the TOOLSETTER's approach, not lost cutting area - his, 2026-10-13,
and it is not a worry.** Nothing is worked out there. The toolsetter is the only thing in front of
the tee track, standing on the apron - BOX_FRONT_OVERHANG, {{BOX_FRONT_OVERHANG}} - and what the overrun has to
buy is **reach to the probe's centre**. On the Mega V that centre sits **60 past the front**;
**40 to centre works**, and the model's own DRO gives 49. FLAG: **THE FIGURE TO CHECK IS REACH TO
THE PROBE CENTRE, NOT THE EDGE.** Whether the file's 45.00 or the DRO's 49 is right does not
matter at this margin, and neither does the sacrificial layer stopping at the aluminium.

SETTLED: **The fore-aft travel is 829.4 in the model and 820 measured, and the 9.4 is not chased -
his, 2026-10-13.** They are two different stops wearing one name. `CARRIAGE_TRAVEL` was measured on
the rail with a bearing block at each end, its zerks against the end plates; the model's Y limits
are **5 mm standoffs off parts** - the end plates' back edge off the rear plate at the back, and the
**Z plate's front face** off the front fin at the front, which is what the envelope sweep found
arrives first. 829.4 therefore sits between the measured 820 and `TRAVEL_RAIL_LIMITED`'s
{{TRAVEL_RAIL_LIMITED}}, which is where a plate-to-fin limit belongs. FLAG: **The Z plate only leads the X end plates by
6.6**, so the margin being argued over is smaller than the thing that would stop the axis next.
Nothing is bought by pursuing it and a wrong answer puts a plate into a fin.

FLAG: **The setback also killed a clash the full-footprint board had.** Eight tongue bolt heads stand
**4 mm proud of the bed's back edge** at z 21.35-38.65, which is straight through a lower sheet that
runs to the back. The fix being considered was trimming 4 mm off that edge; 200 makes the question
go away.

## Holding the MDF down - four M8 drop-in T-bolts

**His scheme, 2026-10-11.** Drill 8 mm through both sheets at the four corners, counterbore from the
top for the washer and nut, preinstall the bolts in the holes, set the sandwich on the aluminium,
turn each bolt so its T lines up with its slot, let it drop and tighten.

| | |
|---|---|
| Hole centres, across | **173.43** and **1037.81** - `SPOIL_BOLT_INSET` = 20 in from each MDF edge |
| Hole centres, fore-aft | **236.35** and **986.35** |
| Clearance hole | 8 through both sheets, z 16 to 57.9 |
| Counterbore | 16 diameter, floor at `SPOIL_CBORE_Z` = **57.9**, so 8.1 deep |
| Bolt | thread stands `SPOIL_BOLT_RISE` = 50 above the aluminium, topping out level with the 66 surface |
| Washer | **plain M8, 16 OD** - his, 2026-10-11, not the fender |
| Nut | plain M8, finishing **at** the surface and never proud of it |

FLAG: **A MULTIPLE OF 30 ONLY WALKS SLOTS WITHIN ONE 250 PANEL** - his catch. Across a panel join the
step is **40**: 16 of end flat, the 8 slot, 16 more. His rule - 20 in from the front corner, then
back in multiples of 30 while staying 20 clear of the back edge - lands both rows on real slots
anyway, and only because **25 × 30 is 750, which is also 3 × 250**: the back hole is the *same slot*
three panels along. SETTLED: **`tools/make-3d.py` builds the real slot-centre list and fails the build** if
either row misses one, or if the back row comes inside the 20. A coincidence that is checked every
run can stop being one safely.

OPEN: **The 50 is his pick, not a measurement.** A 40 photographed beside the sandwich tops out around
the seam between the two sheets, dying inside the board with nothing to put a nut on. The rise, the
washer thickness and the nut height are all still to be caliper'd - see the open item - and the
counterbore moves with them.

## SETTLED: Four corner bolts are enough, and the sheets are NOT glued - settled 2026-10-11

**There is no span to spring.** The MDF sits on aluminium over its whole footprint - the board runs
X 153.43-1057.81 and 206.35-1006.35, the bed runs 8.72-1202.52 and 6.35-1006.35 - so the **largest
unsupported span under it is the 8 mm slot opening**. Cutting force goes straight down into
continuous metal. It is the same argument that dropped the three 2040s: the Mega V board sprang
because it bridged 500 mm centres, and the cure was removing the span, not stiffening the board.

So the four bolts carry no bending. They stop the sandwich walking and hold it down. **Two things
they do not cover**, both cheap to fix later because the slot grid takes a bolt anywhere along X:

1. A **cupped or bowed sheet** stays bowed in the middle under corner-only clamping, and will
   deflect and spring back under the cutter after being skimmed flat.
2. Anything **pulling up in the middle** - a workpiece clamped to the surface, a climb cut lifting -
   is resisted only by the board's own stiffness back to the corners.

NOTE: **The first skim is the test.** If it cleans up over the whole board at a shallow depth, the
sheets were lying flat and four bolts is the answer. If it does not, add bolts rather than
re-thinking the stack.

FLAG: **DO NOT GLUE THE TWO SHEETS TOGETHER.** Glued, they bend as one 50 and the stiffness goes up
about fourfold - and that stiffness is doing **no work**, because the support underneath is
continuous. What it costs is the whole reason for two sheets: the top one is sacrificial, and
unglued it gets skimmed until it is used up and replaced on its own. Glued, replacing it means
scrapping the lower sheet too, so every renewal buys **50 mm of MDF to use up 25**. The T-bolts
already clamp the pair together at the corners, which is all the acting-as-one this needs.

## How it is anchored

The tee track sections are **47" = 1193.8 mm**, and the clear span between the side plates' inside
faces is **1211.238 − 2 × 3.429 = 1204.38 mm**. The tracks are therefore **10.58 mm short** of the
span - there is nothing to cut off. **Two M5 screws into each end of each panel** pass through the
side plate, each carrying **one 5 mm aluminium spacer** to fill the 5.29. That is **16 screws, eight
through each side plate**.

SETTLED: **The ends are drilled and tapped M5, done 2026-10-11.** 4.2 drill, M5 tap, **15 mm of thread
engagement** gauged off the hole - three diameters, into real depth rather than through a skin, which
closes the question of what the wall thickness at the panel end was. The Mega V's own fixing was two **M4 self-tapping**
screws per end, and none of that carries over.

FLAG: **M4 was recommended here and M4 was wrong.** The advice was to drill 3.3 and tap M4, reasoning
that three in-and-out cycles is light duty. **A 3.3 drill entered the existing hole with no
resistance** - his measurement - so the hole was already at or above the M4 tapping size and an M4
tap would have had almost nothing to cut. The cycle count was the wrong thing to judge it on; the
hole size was, and it was measurable the whole time.

SETTLED: **Buy M5 × 20.** Each screw passes through {{T_SIDE_PLATE}} of side plate plus 5 of spacer before it reaches
aluminium, so a 20 reaches 11.57 into a hole tapped 15 and clamps with 3.4 of hole to spare. **Not a
25** - that wants 16.57 and would bottom out 1.57 short, tight to the wrist and holding nothing.

NOTE: **An 18 was the answer an hour earlier, on a depth of 10 rather than 15.** The two
recommendations are opposite off a 5 mm difference in one measurement, which is the argument for
gauging the hole rather than taking the first figure for it.

SETTLED: **The gap and the part are different numbers on purpose.** The gap is 5.29 and the spacer is 5,
which leaves **0.29 per end, 0.58 across the bed** - and that float does not matter, because the
aluminium is not a reference surface and the MDF above it is surfaced in place. FLAG: **The gap was
first written as a spacer thickness**, and 5.29 is not a flat bar anybody stocks, which is exactly
how a part that cannot be bought gets onto a list. The standoff has one job: keep the bolt from
drawing the side plate inward as it tightens.

SETTLED: **Those screws only stop it walking.** Bedded flat on the box, gravity holds the stack down and
the end fixing has no hold-down duty.

FLAG: **Nothing in the bed's fixing touches the torsion box.** Both ends land in the **side plates**,
steel to aluminium, and the bed simply rests on the top skin. OPEN: **This file claimed threaded
inserts in the top skin until 2026-10-11** - an invented detail, from reading his "anchor in either
end with bracket" as a bracket reaching down to the box. Once the scheme became screws through the
side plate into the panel ends there was nothing landing in plywood, and the sentence should have
gone with the bracket. It was then quoted back at him as an argument for a thicker top skin, which
is how an invented detail earns compound interest.

NOTE: **Hold the stack a few millimetres short of the side plates' inside faces** and the tongue bolt
heads at Y 30 live in a relief gap, with no plate geometry changed. That is cheaper than moving the
bolt line - see below.

## FLAG: A tee track panel cannot come out of the assembled machine

**His catch, 2026-10-14, and it is worth more than the question that found it.** The fixings come
undone easily - four M8 T-bolts and sixteen M5 screws, nothing glued, nothing into the box - but the
**panel has nowhere to go**:

| Way out | What stops it |
|---|---|
| **Straight up** | Each panel is **1193.8** wide and the gap between the two Y beams' inner faces is **1084.38**, so about **55 of each edge sits under a beam**. There is 166 of air above the bed and none of it helps |
| **Up, tilted** | Getting the panel's across-machine span down to 1084.38 takes **24.7°**, which leaves **zero** clearance and stands the far corner **499** up into the gantry |
| **Forward** | The two fins stand on the skin at Y 1006.35, **200 wide** each, leaving about **811** between them |
| **Back** | The rear plate, full width |

**So the bed is single-fit, and a damaged panel means taking a Y beam off.** It also means the
**sand ports in the top skin are fill-only**: they are used once, at assembly, before the bed goes
down. Draining does not need them - the plug comes out downward, see
[`assembly.md`](assembly.md#sand-ports--one-per-bay-through-both-skins).

SETTLED: **No holes in the tee track plates - his call 2026-10-14, flatly.** Porting the aluminium on
the same grid would have made a refill a half-hour job instead of a strip-down, and it is rejected:
a 25.4 hole at an arbitrary X cuts across the slots, and the plate is the fixturing surface the whole
machine works against. **Do not raise it again.**

**So the top ports are fill-once.** Fill every bay at assembly, before the bed goes down. A refill
means lifting a Y beam, which is the price of keeping the plates whole.

## The Z envelope, both ends

Everything here hangs off one figure: **the tool tip's lowest point is 45.2 mm above the box's top
skin**, with the 2" stickout the model carries as a stand-in (`TOOL_L`,
[`../dimensions/VALUES.md`](../dimensions/VALUES.md)). He gave it as 45 and `tools\make-3d.py`
independently puts the tip at Z 197.20 with the down stop 152 below, which is 45.20 - two routes to
the same number. With that stickout the **collet nut face at the bottom of travel is at 96.0 mm**,
and that is the figure that does not move with tool choice.

FLAG: **The travel to use here is 226 mm, not the rail-limited 235.91.** The 226 is what the two
mechanical stops leave with the 5 mm standoffs he set on 2026-10-10 - the nut 5 above BF12's face
going down, 5 below the stop block going up - and it is what an operator actually gets.
`Z_TRAVEL`'s {{Z_TRAVEL}} is the rail-and-block figure, and it is the wrong one for an envelope
question.
OPEN: **An earlier pass of this file used the 235.91 and put the ceiling 9.7 mm too high**; every
figure below is on the 226.

| | mm above the box top skin |
|---|---|
| Tool tip, bottom of travel | **45.2** |
| Work surface | **66** - was 67.5, see the stack table above |
| Collet nut face, bottom of travel | **96.0** |
| **Y sole plate underside** - the lowest thing that sweeps | **113.15** |
| Dust shroud frame bottom, bottom of travel | **129.0** |
| Tool tip, top of travel | **271.2** |

**The sole plate figure** comes off the Y beam top at **302** and the sole plate's top face at
**−182.5** from it, level with the inverted Y nut's mounting face, less the 1/4" plate. The spoilboard
runs under it - the sole plate reaches outboard from the X end plate toward the side plate while the
tracks span nearly plate to plate - so this is the swept clearance that matters: **45.65 mm** over a
67.5 surface, or **~41 mm** allowing for the nut bolt heads on the plate's underside. OPEN: **On the 66
surface it is 47.15**, and the same 1.5 is owed to every other figure here that is measured from the
surface - the four cases below included, where each spare is 1.5 smaller than it says. SETTLED: **The
spoilboard no longer runs under the sole plate at all.** The brackets sit at X 7.43-105.62 and
1105.62-1203.81 in the model; the MDF spans 153.43-1057.81, so they sweep over bare aluminium and
the clearance that matters there is over the **16**, not over the surface.

**The shroud frame** comes down to the top of the threads on the 23 mm shaft, his. The thread starts
**12 mm** below the nose shoulder and the shoulder is 15 below the barrel face, so the frame bottom
is 27 below the barrel face against the collet nut's 60 - **33 mm above the nut face**. At the bottom
of travel that is 129.0, which is **15.85 mm higher than the sole plate**, so the shroud never
becomes the low point.

OPEN: **The sole plate also sets a ceiling on the stack.** The surface could rise to roughly 100 mm
before the sole plate becomes the limit - well past anything the Z envelope wants, but it is the
number to check against before thickening the stack.

### The four fixturing cases

| Case | What the envelope gives |
|---|---|
| Wood, 2" stock + 1/4" waste board, through-cut | Tip must reach **73.85**; floor is 45.2, so **28.65 mm spare** |
| Vacuum table, 1" + 1/4" waste board, through-cut | Tip must reach **99.25**; **54.05 mm spare** |
| Machinist vice **on** the rotating base, 5.5" | Jaw tops at **207.2**; **64.0 mm** above them for stock and tool |
| Machinist vice **off** the base, 4" | Jaw tops at **169.1**; **102.1 mm** above them |

NOTE: **Two consequences of the shroud geometry, both checks rather than changes.** The brush skirt has
to reach **61 mm** down from the frame to seal on the surface at full Z down. And frame-to-tip is
33 + 50.8 = **83.8 mm**, so the frame clears the top of any stock thinner than that - 33 mm to spare
on the 2" wood case, and no clearance at all over the vice, which comes off with the shroud.

## SETTLED: The X carriage does not move down - settled 2026-10-11

Dropping the X carriage **20-25 mm** was on the table, which would have meant flipping the X doubler
and fitting the X sole plate to its bottom edge **before** the carriage went onto its bearing blocks
- an ordering that is irreversible once bolted up.

FLAG: **It is the wrong lever, and it makes the machine worse.** A 25 mm drop lowers the floor to 20.2
and the ceiling to 246.2. The floor gains nothing, because the deepest wood through-cut already
clears by 28.65 mm. The ceiling loss takes vice headroom from **64.0 mm to 39.0 mm** - straight out
of the one case the travel was built for, and 39 mm is not much once a tool is in the collet.

SETTLED: **The spoilboard is the adjustable element, and it moves in both directions.** Add layers if wood
depth ever gets tight; strip the MDF and bolt a vice down to the tee track to get the jaws lower for
metal. Reversible in an afternoon, where the doubler flip is not.

## SETTLED: The Y 30 bolt line holds - settled 2026-10-11

Raising `BOX_TONGUE_BOLT_Y` to clear spoilboard work was considered and rejected.

**It cannot clear the spoilboard.** The tongue stands **60 mm** proud of the top skin and the work
surface is at 67.5, so every bolt on that line is below the surface wherever it sits on the tongue.
Moving 30 to 45 changes which layer sits in front of the head, not whether one does; access still
means pulling spoilboard either way.

**And it costs edge distance.** At 30 the bolt is also exactly 30 below the tongue's top edge, which
is why the tongue came off 61 to 60. At 45 there would be 15 mm above a 9 mm hole - **1.7 × D**,
under the 2 × D confirmed on the template for T2. 40 would still clear at 2.2 × D and buys almost
nothing.

NOTE: **The 145 mm couple is not in this at all.** T1 and T2 both sit at Y 30 and the 145 is **fore-aft,
in plan** - it is not a vertical lever, so the bolt height does not touch it.

## It is in the 3D model

The four plates and the two end spacers are drawn as the **Tee track bed** group in
[`drawings/Interactive_Model.html`](../docs/drawings/Interactive_Model.html), 16 thick, z 0 to 16 on the top skin, and the
group toggles off like any other assembly. **The end gaps are deliberately empty** - what fills them
is one 5 mm spacer per bolt, which has no footprint across the bed, and the model briefly drew a
5.29 × 1000 bar there that does not exist.

**The slots are drawn as 8 x 10 pockets.** Each flat is a full-thickness bar and a bar
`TT_BED_T` - `TT_SLOT_DEPTH` = 6 thick carries the plate's bottom across under each gap, so the
slot reads as the pocket it is rather than a hole through the plate. OPEN: **The undercut is still not
a figure we have**, so the lips that make it a tee slot are not drawn. The generator also checks the
flats and slots sum to the plate's 250 and fails loudly if they ever stop.

**The MDF and its four T-bolts are drawn too**, as the **MDF spoilboard** group - two 25 sheets on
his footprint, and each bolt as five parts: the clearance hole, the counterbore, the bolt, the
washer and the nut. FLAG: **The bolts are drawn on figures that are not measured yet** - the rise, the
washer and the nut - so the counterbore in the model will move when they are. The hole POSITIONS are
checked against the real slot grid on every run.

SETTLED: **The envelope sweep clears it at all eight corners of travel**, which is the check that the bed
does not foul the gantry anywhere. (The model now reports NO overlaps at all at the drawn
pose - the six block-against-front-strip pairs it used to carry were an artifact of drawing the
bearing block as a solid box, closed 2026-10-11 with his gauge-block measurement of the 4.2 under
the block's wings.)

SETTLED: **The bed is captured in both directions, and there is nothing to place.** Fore-aft that is
exact and free: the clear run from the **rear plate's front face at 6.35** to the **front fin's back
face at 1006.35** is exactly **1000 - BEAM_LEN** - and four 250 plates are exactly 1000. It butts the
rear plate and finishes on the fin.

FLAG: **Across the machine the capture is a part, not the geometry.** The bed is **1193.8** into the
**1204.38** between the side plates, so there is {{TT_BED_END_GAP}} spare and the two directions are
not the same kind of fit. **The bed butts the Y1 plate and one cut-to-fit hard maple bar takes the
whole gap at Y2** - see the as-built note. Reading the across fit as free the way fore-aft is free is
the mistake this flag exists to stop.

OPEN: **This was briefly recorded as a free choice and it never was one.** `TT_BED_Y0` carried a note
saying he had not placed the bed fore-aft; his answer, 2026-10-11, is that the geometry had already
placed it. `TT_BED_FORE_AFT_CHECK` now subtracts the bed's depth from the beam length and must read
**zero**, so if either figure moves the registry says so rather than the drawing quietly going wrong.

## SETTLED: The end gap is a maple bar, and that closed three things at once

**The bed butts the Y1 side plate, and ONE hard maple bar takes the whole gap at Y2** -
{{TT_BED_END_GAP}} of it, {{TT_BED_T}} tall, running the bed's {{TT_BED_FORE_AFT}}, standing on the
top skin. His. 🔴 **Cut to fit:** {{TT_BED_BAR_T}} is the gap rounded up, so the bar starts a hair
proud and is planed in. It replaces sixteen M5 screws through the side plates, each on a 5 mm
aluminium spacer.

| What it replaced | Why it is gone |
|---|---|
| **Sixteen M5 screws** | They only stopped the bed walking. A bar does that on the same axis without fastening anything to anything |
| **Sixteen 14 mm access bores** through the {{T_BOX_TONGUE}} tongue | The tongue is the outermost layer, so no screw could be driven without one - and the bores had to be cut before the side plate went on with its beam attached. The whole forced order goes with them |
| **A 1 mm relief groove** routed in the top skin | It existed because an 8 OD spacer on a hole centred 4 above the skin was exactly tangent to it, and a spacer riding on the skin lifts the panel end off its bedding. A bar stands ON the skin, so there is nothing to clear |

**The bar is milled, not bought**, which is what reopened an option already rejected: the objection
to a bar was that 5.29 is not a stocked flat-bar thickness. A ripped maple strip has no stock
thickness to miss. **Grain along the length** - the 5 is across the grain, where seasonal movement is
a few hundredths, and a bar that swells only wedges tighter.

**The bed ends stay drilled 4.2 and tapped M5, {{TT_BED_END_ENGAGE}} deep.** Nothing uses them. They
are recorded so finding them later does not start an investigation.

## Still to measure

- FLAG: **The 58 mm** that the whole 242.5 mm end-plate chain hangs on - an as-built measurement off the
  Mega V, and the file already says the chain is only as good as it. The sole plate clearance above
  derives straight through it, so re-check it on the real gantry before a stack height spends the
  margin.
- **Whether the four tee track plates' top faces come out coplanar** when laid on something flat, or
  need shimming where they meet the box.
- **Whether the vice can bolt straight down to the tee track** with the MDF layers off.
- OPEN: **The T-bolt's rise above the aluminium, the washer thickness and the nut height** - three
  caliper readings off the drawer. They set the counterbore depth, and the 50 the model draws is
  his pick rather than a measurement.
- NOTE: **Whether four corner bolts hold the sheets flat.** The first skim answers it: clean over the
  whole board at a shallow depth and four is enough. See the section above.
- OPEN: **Whether the 8 mm OD spacer clears the top skin** - ordered to test, and tangent on paper. See
  the section above.
