"""Channel router for the interface board - Rev B, 4 layers, in/out halves.

Run with KiCad's bundled Python, from anywhere - the board is found beside
this file:
  Windows  & 'C:\\Program Files\\KiCad\\10.0\\bin\\python.exe' route.py
  macOS    /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 route.py

Owns ALL copper on this board (there is no hand routing): strips every track,
via and zone from the file, then regenerates:

  - F.Cu: vertical escapes and short jogs only;
  - In1.Cu: solid GND plane (every GND pad is through-hole, so GND needs no
    routing at all - thermal relief on the plane);
  - In2.Cu: solid +12V plane (same trick: all nine Mini-Fit pin 1s tap it
    directly, the 12 V in and out connectors included);
  - B.Cu: horizontal lanes, interval-packed, in two corridors.

Topology (board 121 x 104.5 at origin 5,5), top half IN / bottom half OUT:
  - Five axis columns at 24 mm pitch (x 15/39/63/87/111): RJ45 (y=16) over
    its limit 3P (y=31).
  - THE BUNDLE: all five of a column's nets drop in ONE street east of the
    column, 0.70 apart - LIM at col+10.5, STEP +11.2, EN +11.9, DIR +12.6,
    AL +13.3. The jack pins reach their slots through four nested mini-
    corridor levels under the jack (deepest horizontal = westmost pad, so
    nothing crosses); LIM slides out at y 32.6, under its own 3P's pads and
    over its peg, west of the channel verticals.
  - NO 36 V ON THIS BOARD - his, 2026-11-14. Stepper power is distributed
    on the DIN rail beside the supply. The five power jacks, the input
    connector, both pours and the east channel are gone, and with them
    27.5 mm of height and 12 mm of width. remove-36v.py is the record.
  - Misc input rows 3 and 4 (y ~40..68): one part per inter-bundle zone, so
    the bundles never pierce a connector - the v4 lesson, inverted: give
    every fixed vertical a street at placement time.
  - Corridor R (y 68.3..78.1): STEP / DIR / AL lanes.
  - Row A (y ~79..90): alarm + stepper ribbons, Teensy headers, and the two
    12 V feeds - in and out, both Mini-Fit Jr. Their lock pegs are 3 mm NPTH
    and block three x columns per part, so row A is the tightest row for
    crossings even though it looks open.
  - Corridor S (y 90.6..100.1): EN (header pin 4 and the ribbon back row are
    served from below), LIM, and every terminal-block net.
  - Row B (y ~100.5..108.6): signal TBs on the bottom edge, wires south.

A vertical crosses a connector row at a column found by search: full-row
clear of pads and pegs, 0.70 mm from every other claimed column (0.70 covers
track-past-via), jogging in the corridor above the row when its x is blocked.
Dest-side via columns are pre-claimed so later crossers keep that distance.

Every emitted segment and via is clearance-checked against every pad (NPTH
pegs included) and all other-net copper before the board is saved; a violation
aborts the save and prints the geometry. kicad-cli DRC remains the real gate.
"""

import sys
from pathlib import Path

import pcbnew

BOARD = str(Path(__file__).resolve().parent / "interface-board.kicad_pcb")

SIG_W = 0.3
CLEAR = 0.22
CLEAR_RUN = 0.205         # runtime search tolerance: candidates sit at exact
                          # boundaries and float noise must not reject them;
                          # the final check() and kicad-cli DRC stay the gates
VIA_SIZE = 0.6
VIA_DRILL = 0.3
COL_SEP = 0.70            # column-to-column: track past a via on an adjacent lane

R_LANES = (68.3, 78.1, 0.675)      # STEP / DIR / AL
S_LANES = (90.6, 100.1, 0.675)     # EN + LIM + every TB net
PACK_MARGIN = 3.0

X_MIN, X_MAX = 5.65, 125.35
EDGE = (5.0, 5.0, 126.0, 109.5)

# jack ref -> (prox 3P ref, column center x)
AXIS = {"J1": ("J6", 15.0), "J2": ("J7", 39.0), "J3": ("J8", 63.0),
        "J4": ("J9", 87.0), "J5": ("J10", 111.0)}
# jack pad -> (bundle slot dx from column, mini-corridor level y). Deepest
# level belongs to the westmost pad so no horizontal crosses another pin's
# vertical; every slot is 0.70 from its neighbor.
JACK_CHANNELS = {"1": (11.2, 22.8), "3": (11.9, 22.1), "5": (12.6, 21.4), "7": (13.3, 20.7)}
PIN1_SIDESTEP = 0.945     # past the jack's own left peg before descending
LIM_DX = 10.5             # LIM's bundle slot, west of the four channels
LIM_EXIT_Y = 32.6         # under the 3P's pads (y 31 r1.1), over its peg2
                          # (y 34.85 r1.5): the one strip that crosses neither

# Teensy headers: ref -> x; pad y from placement. Split 2+3, clear of the
# bundle columns and the EN/LIM continuations.
HDR = {"J40": 31.5, "J41": 36.1, "J42": 78.6, "J43": 83.2, "J44": 87.8}
HDR_STEP_DX = 1.22        # drop column east of the header, jog west into pad 2
HDR_DIR_DX = -2.28        # drop column west, jog east into pad 3
HDR_Y = {"1": 80.45, "2": 82.99, "3": 85.53, "4": 88.07}

# J37, the UART1 output header, stands in row A since Rev C - served from
# corridor S below with the Teensy headers' side-jog trick: each pad gets its
# own clear column beside the stack, a vertical, and a short horizontal into
# the pad. Pad 4 is GND and takes the plane.
# Nesting rule, learned the hard way: the dest verticals rise FROM BELOW, so
# the SHALLOWEST pad (3V3, nearest corridor S) takes the NEAREST column and
# the deepest (TX) the farthest - the other way round, a deeper pad's
# horizontal crosses a shallower pad's vertical inside its span.
UART_X = 112.1
UART_DX = {"1": 3.34, "2": 2.28, "3": 1.22}
UART_Y = {"1": 81.10, "2": 83.64, "3": 86.18}

# the Rev C alarm-OR jumpers: five 1x2s, ONE PER AXIS COLUMN, in the strip
# between input rows 3 and 4, each 2.5 mm west of its column's bundle. Pin 1
# (that axis's AL) reaches the AL street through a short B.Cu stub ending in
# a via ON the street line - a via fits the 0.70 bundle pitch where a 1.7 mm
# pad does not. Pin 2 is AL_X: the rail, one B.Cu run across the top half
# (nothing else uses B.Cu above corridor R), jogging over each foreign stub.
# Streets are F.Cu verticals, stubs and rail are B.Cu horizontals - they
# cross freely. Three earlier designs failed; rev-c-changes.py has the list.
# (tap via x = the AL street, pin1 x, pad y, net). JP1 does NOT live in the
# X zone: the CONTROL quartet's ROW4 jogs weave through y 53-55 at x 17-25,
# and pads there starve FEED_HOLD - Rev B's own route went straight through
# JP1's first spot. It stacks ABOVE JP2 in the Y zone instead, its stub
# running west on B.Cu all the way to the AL_X street's via.
# Pad row y 50.9, NOT 54.05: a pad at 54.05 sits dead-center in ROW4's jog
# band (53.05..55.25) and needs 1.2 mm of clearance either side - the first
# cut at 54.05 made every ROW4 jog near a jumper impossible and SPIN_0_10V
# could no longer reach its eastern crossing. At 50.9 the pads live inside
# ROW3's band, whose own jog corridor (37.4..39.3) is nowhere near.
# The jumpers stand VERTICAL (pin 1 over pin 2) in pockets verified against
# the dumped pads, 3 mm pegs and courtyards: x 47.4 between J12's courtyard
# and the Y bundle (JP1 at y 44.5, JP2 stacked below at 52.9), 78.9 east of
# the A bundle, 92.5 east of the J60 fan wall, 118.9 east of J11. Pin 1
# carries the axis's AL via a B.Cu stub to a via ON the AL street; pin 2 is
# the AL_X rail. Each tap: polyline, via at its last point.
JP_TAPS = [
    ("AL_X", [(47.9, 44.5), (28.3, 44.5)]),
    ("AL_Y", [(47.9, 52.9), (52.3, 52.9)]),
    ("AL_A", [(78.9, 44.5), (76.3, 44.5)]),
    ("AL_Z", [(92.5, 44.5), (100.3, 44.5)]),
    ("AL_B", [(118.9, 44.5), (124.3, 44.5)]),
]
# The rail, all B.Cu, all AL_X: a west branch down to JP2's rail pad, and
# the main run east through every other rail pad, threading between J15's
# pad rows at y 45.3 (its pegs at 47.43 want 1.9), dropping to 53.6 to pass
# the J60 fan's pad column at x 87, and to 53.1 to pass under J11's pads
# and peg. Every ordinate here was checked against the dump before it was
# written down.
JP_RAIL_PATHS = [
    [(47.9, 55.44), (46.65, 55.44), (46.65, 47.04), (47.9, 47.04)],
    [(47.9, 44.5), (47.9, 47.04), (54.0, 47.04), (54.0, 45.3), (77.35, 45.3),
     (77.35, 47.04), (78.9, 47.04), (81.9, 47.04), (81.9, 53.6),
     (91.0, 53.6), (91.0, 47.04), (92.5, 47.04), (101.5, 47.04),
     (101.5, 53.1), (117.6, 53.1), (117.6, 47.04), (118.9, 47.04)],
]

RIBBON_N_Y = 82.35        # ribbon front row (served from corridor R above)
RIBBON_S_Y = 84.89        # ribbon back row (EN rises from corridor S below;
                          # J17's AL_Z / AL_B thread from R between front pads)
RIBBON_SPLIT_Y = 83.6
THREAD_JOG_Y = 83.62      # between the two ribbon pad rows
TB_Y = 104.47             # row B terminal block pads

# obstacle rows a vertical must cross on one clear column
# (name, y0, y1, jog band above it on F.Cu, or None = must pass as-is)
BAND_DEFS = [
    ("ROW2", 24.0, 36.8, None),
    ("ROW3", 39.5, 52.7, (37.40, 39.30)),
    ("ROW4", 55.4, 67.8, (53.05, 55.25)),
    ("ROWA", 78.75, 90.05, (68.40, 77.60)),
]

mm = pcbnew.FromMM


def to_mm(v):
    return pcbnew.ToMM(v)


def frange(a, b, step):
    out = []
    x = a
    while x <= b + 1e-9:
        out.append(round(x, 3))
        x += step
    return out


def pad_radius(pad):
    try:
        sz = pad.GetSize()
    except TypeError:
        sz = pad.GetSize(pcbnew.PADSTACK.ALL_LAYERS)
    return max(to_mm(sz.x), to_mm(sz.y)) / 2.0


class Router:
    def __init__(self, board):
        self.board = board
        self.segs = []      # (x1, y1, x2, y2, width, layer, netname)
        self.vias = []      # (x, y, netname)
        self.pads = []      # (x, y, radius, netname or None for NPTH, ref)
        for fp in board.GetFootprints():
            ref = fp.GetReference()
            for pad in fp.Pads():
                pos = pad.GetPosition()
                name = pad.GetNetname() if pad.GetNumber() else None
                pr = pad_radius(pad)
                if name is None:
                    pr += 0.06   # NPTH: hole-clearance rule is 0.25, not CLEAR
                self.pads.append((to_mm(pos.x), to_mm(pos.y), pr, name, ref))

    def seg(self, x1, y1, x2, y2, net, layer, width=SIG_W):
        if abs(x1 - x2) < 1e-6 and abs(y1 - y2) < 1e-6:
            return
        self.segs.append((x1, y1, x2, y2, width, layer, net))

    def via(self, x, y, net):
        self.vias.append((x, y, net))

    @staticmethod
    def _pt_seg_dist(px, py, x1, y1, x2, y2):
        dx, dy = x2 - x1, y2 - y1
        ll = dx * dx + dy * dy
        if ll == 0:
            return ((px - x1) ** 2 + (py - y1) ** 2) ** 0.5
        t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / ll))
        cx, cy = x1 + t * dx, y1 + t * dy
        return ((px - cx) ** 2 + (py - cy) ** 2) ** 0.5

    @classmethod
    def _seg_seg_dist(cls, a, b):
        ax1, ay1, ax2, ay2 = a
        bx1, by1, bx2, by2 = b

        def ccw(ax, ay, bx, by, cx, cy):
            return (cy - ay) * (bx - ax) - (by - ay) * (cx - ax)

        d1 = ccw(bx1, by1, bx2, by2, ax1, ay1)
        d2 = ccw(bx1, by1, bx2, by2, ax2, ay2)
        d3 = ccw(ax1, ay1, ax2, ay2, bx1, by1)
        d4 = ccw(ax1, ay1, ax2, ay2, bx2, by2)
        if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)):
            return 0.0
        return min(
            cls._pt_seg_dist(ax1, ay1, *b), cls._pt_seg_dist(ax2, ay2, *b),
            cls._pt_seg_dist(bx1, by1, *a), cls._pt_seg_dist(bx2, by2, *a))

    def path_blocker(self, pts, net, width, layer):
        """First thing that blocks this path, as text - or None if clear."""
        for i in range(len(pts) - 1):
            x1, y1 = pts[i]
            x2, y2 = pts[i + 1]
            for (px, py, pr, pname, ref) in self.pads:
                if pname == net and pname is not None:
                    continue
                if self._pt_seg_dist(px, py, x1, y1, x2, y2) - pr - width / 2.0 < CLEAR_RUN:
                    return f"pad {ref}/{pname} ({px:.2f},{py:.2f})"
            for (sx1, sy1, sx2, sy2, w, slayer, sname) in self.segs:
                if sname == net or slayer != layer:
                    continue
                if self._seg_seg_dist((x1, y1, x2, y2), (sx1, sy1, sx2, sy2)) \
                        - width / 2.0 - w / 2.0 < CLEAR_RUN:
                    return f"seg {sname} ({sx1:.2f},{sy1:.2f})-({sx2:.2f},{sy2:.2f})"
            for (vx, vy, vname) in self.vias:
                if vname == net:
                    continue
                if self._pt_seg_dist(vx, vy, x1, y1, x2, y2) - VIA_SIZE / 2.0 - width / 2.0 < CLEAR_RUN:
                    return f"via {vname} ({vx:.2f},{vy:.2f})"
        return None

    def path_clear(self, pts, net, width, layer):
        for i in range(len(pts) - 1):
            x1, y1 = pts[i]
            x2, y2 = pts[i + 1]
            for (px, py, pr, pname, ref) in self.pads:
                if pname == net and pname is not None:
                    continue
                if self._pt_seg_dist(px, py, x1, y1, x2, y2) - pr - width / 2.0 < CLEAR_RUN:
                    return False
            for (sx1, sy1, sx2, sy2, w, slayer, sname) in self.segs:
                if sname == net or slayer != layer:
                    continue
                if self._seg_seg_dist((x1, y1, x2, y2), (sx1, sy1, sx2, sy2)) \
                        - width / 2.0 - w / 2.0 < CLEAR_RUN:
                    return False
            for (vx, vy, vname) in self.vias:
                if vname == net:
                    continue
                if self._pt_seg_dist(vx, vy, x1, y1, x2, y2) - VIA_SIZE / 2.0 - width / 2.0 < CLEAR_RUN:
                    return False
        return True

    def via_clear(self, x, y, net):
        for (sx1, sy1, sx2, sy2, w, slayer, sname) in self.segs:
            if sname == net:
                continue
            if self._pt_seg_dist(x, y, sx1, sy1, sx2, sy2) - VIA_SIZE / 2.0 - w / 2.0 < CLEAR_RUN:
                return False
        for (px, py, pr, pname, ref) in self.pads:
            if pname == net and pname is not None:
                continue
            if ((x - px) ** 2 + (y - py) ** 2) ** 0.5 - pr - VIA_SIZE / 2.0 < CLEAR_RUN:
                return False
        for (vx, vy, vname) in self.vias:
            if vname == net:
                continue
            if ((x - vx) ** 2 + (y - vy) ** 2) ** 0.5 - VIA_SIZE < CLEAR_RUN:
                return False
        return True

    def emit_pts(self, pts, net, layer, width=SIG_W):
        for i in range(len(pts) - 1):
            self.seg(*pts[i], *pts[i + 1], net, layer, width)

    def check(self):
        problems = []
        for (x1, y1, x2, y2, w, layer, net) in self.segs:
            for (px, py, pr, pname, ref) in self.pads:
                if pname == net and pname is not None:
                    continue
                d = self._pt_seg_dist(px, py, x1, y1, x2, y2) - pr - w / 2.0
                if d < CLEAR - 0.03:
                    problems.append(
                        f"seg {net} ({x1:.2f},{y1:.2f})-({x2:.2f},{y2:.2f}) vs pad {ref}/{pname} "
                        f"({px:.2f},{py:.2f}) gap {d:.3f}")
        for i in range(len(self.segs)):
            for j in range(i + 1, len(self.segs)):
                a, b = self.segs[i], self.segs[j]
                if a[6] == b[6] or a[5] != b[5]:
                    continue
                d = self._seg_seg_dist(a[:4], b[:4]) - a[4] / 2.0 - b[4] / 2.0
                if d < CLEAR - 0.03:
                    problems.append(
                        f"seg {a[6]} ({a[0]:.2f},{a[1]:.2f})-({a[2]:.2f},{a[3]:.2f}) vs "
                        f"seg {b[6]} ({b[0]:.2f},{b[1]:.2f})-({b[2]:.2f},{b[3]:.2f}) gap {d:.3f}")
        for (vx, vy, vnet) in self.vias:
            for (px, py, pr, pname, ref) in self.pads:
                if pname == vnet and pname is not None:
                    continue
                d = ((vx - px) ** 2 + (vy - py) ** 2) ** 0.5 - pr - VIA_SIZE / 2.0
                if d < CLEAR - 0.03:
                    problems.append(f"via {vnet} ({vx:.2f},{vy:.2f}) vs pad {ref}/{pname} gap {d:.3f}")
            for (x1, y1, x2, y2, w, layer, net) in self.segs:
                if net == vnet:
                    continue
                d = self._pt_seg_dist(vx, vy, x1, y1, x2, y2) - w / 2.0 - VIA_SIZE / 2.0
                if d < CLEAR - 0.03:
                    problems.append(f"via {vnet} ({vx:.2f},{vy:.2f}) vs seg {net} "
                                    f"({x1:.2f},{y1:.2f})-({x2:.2f},{y2:.2f}) gap {d:.3f}")
        for i in range(len(self.vias)):
            for j in range(i + 1, len(self.vias)):
                a, b = self.vias[i], self.vias[j]
                if a[2] == b[2]:
                    continue
                d = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 - VIA_SIZE
                if d < CLEAR - 0.03:
                    problems.append(f"via {a[2]} ({a[0]:.2f},{a[1]:.2f}) vs via {b[2]} "
                                    f"({b[0]:.2f},{b[1]:.2f}) gap {d:.3f}")
        return problems

    def netcode(self, name):
        net = self.board.FindNet(name)
        if net is None:
            raise RuntimeError(f"net {name} not on board")
        return net.GetNetCode()

    def emit(self):
        for (x1, y1, x2, y2, w, layer, net) in self.segs:
            t = pcbnew.PCB_TRACK(self.board)
            t.SetStart(pcbnew.VECTOR2I(mm(x1), mm(y1)))
            t.SetEnd(pcbnew.VECTOR2I(mm(x2), mm(y2)))
            t.SetWidth(mm(w))
            t.SetLayer(layer)
            t.SetNetCode(self.netcode(net))
            self.board.Add(t)
        for (x, y, net) in self.vias:
            v = pcbnew.PCB_VIA(self.board)
            v.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
            v.SetDrill(mm(VIA_DRILL))
            try:
                v.SetWidth(mm(VIA_SIZE))
            except TypeError:
                v.SetWidth(pcbnew.PADSTACK.ALL_LAYERS, mm(VIA_SIZE))
            v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            v.SetNetCode(self.netcode(net))
            self.board.Add(v)


class Band:
    """One connector row. A vertical crosses it on a column clear of every pad
    and peg for the full row height, COL_SEP from every other claimed column."""

    def __init__(self, name, y0, y1, jog):
        self.name = name
        self.y0 = y0
        self.y1 = y1
        self.jog = jog
        self.blocked = []
        self.cols = []

    def build(self, pads):
        raw = sorted((px - pr, px + pr) for (px, py, pr, pname, ref) in pads
                     if py + pr > self.y0 and py - pr < self.y1)
        merged = []
        for lo, hi in raw:
            if merged and lo <= merged[-1][1] + 0.74:
                merged[-1][1] = max(merged[-1][1], hi)
            else:
                merged.append([lo, hi])
        self.blocked = [(lo, hi) for lo, hi in merged]

    def ok(self, x):
        if not (X_MIN <= x <= X_MAX):
            return False
        for (lo, hi) in self.blocked:
            if lo - 0.365 < x < hi + 0.365:
                return False
        for c in self.cols:
            if abs(x - c) < COL_SEP - 0.005:
                return False
        return True

    def candidates(self, x, limit=8, prefer=None):
        if prefer is None:
            prefer = x
        cand = set()
        for (lo, hi) in self.blocked:
            cand.add(round(lo - 0.38, 3))
            cand.add(round(hi + 0.38, 3))
        for c in self.cols:
            cand.add(round(c - COL_SEP, 3))
            cand.add(round(c + COL_SEP, 3))
        valid = sorted((c for c in cand if self.ok(c) and abs(c - x) < 16.0),
                       key=lambda c: abs(c - prefer))
        out = [x] if self.ok(x) else []
        return out + [c for c in valid if abs(c - x) > 1e-6][:limit]

    def claim(self, x):
        self.cols.append(x)

    def col_ok(self, x):
        return all(abs(x - c) >= COL_SEP - 0.005 for c in self.cols)

    def crossed_by(self, y_from, y_to):
        return y_from <= self.y0 and y_to >= self.y1


def route_down(r, bands, x, y, stop_y, net, width=SIG_W, prefer=None):
    """Vertical from (x, y) down to (xf, stop_y) on F.Cu, jogging above any
    band that blocks the current column. Claims every band column it uses.
    Returns the point list, or None."""
    crossing = [b for b in bands if b.crossed_by(y, stop_y)]

    def attempt(pts, cx, idx):
        if idx == len(crossing):
            tail = pts + [(cx, stop_y)]
            if r.path_clear(tail[-2:], net, width, pcbnew.F_Cu):
                return tail
            return None
        b = crossing[idx]
        for xc in b.candidates(cx, prefer=prefer):
            if abs(xc - cx) < 1e-6:
                res = attempt(pts, cx, idx + 1)
                if res:
                    b.claim(cx)
                    return res
            else:
                if b.jog is None:
                    continue
                for jy in reversed(frange(*b.jog, 0.52)):
                    if jy <= pts[-1][1] + 0.2:
                        continue
                    hop = [pts[-1], (cx, jy), (xc, jy)]
                    if not r.path_clear(hop, net, width, pcbnew.F_Cu):
                        continue
                    res = attempt(pts + [(cx, jy), (xc, jy)], xc, idx + 1)
                    if res:
                        b.claim(xc)
                        return res
        return None

    res = attempt([(x, y)], x, 0)
    if res is not None and __import__("os").environ.get("ROUTE_DEBUG"):
        cols = [p[0] for p in res]
        print(f"   [down] {net} from ({x:.2f},{y:.2f}) -> cols {sorted(set(cols))}")
    if res is None:
        print(f"-- route_down failed: net {net} from ({x:.2f},{y:.2f}) to {stop_y}")
        for b in crossing:
            near_b = [iv for iv in b.blocked if abs((iv[0] + iv[1]) / 2 - x) < 8]
            near_c = sorted(c for c in b.cols if abs(c - x) < 8)
            print(f"   {b.name} blocked {near_b} cols {near_c} "
                  f"candidates {b.candidates(x)}")
        if not crossing:
            # a source that crosses no band (row B area) has no columns to
            # search - print what blocks the straight run and let the
            # caller's sidesteps retry
            why = r.path_blocker([(x, y), (x, stop_y)], net, SIG_W, pcbnew.F_Cu)
            print(f"   no bands crossed; straight run: {why}")
            return None
        last = crossing[-1]
        for c in last.candidates(x)[:6]:
            why = r.path_blocker([(c, last.y0 - 1.0), (c, stop_y)],
                                 net, SIG_W, pcbnew.F_Cu)
            jog_why = None
            if last.jog is not None:
                jys = list(reversed(frange(*last.jog, 0.52)))
                hops = [r.path_blocker([(x, jy), (c, jy)], net, SIG_W,
                                       pcbnew.F_Cu) for jy in jys]
                clear_jys = [jy for jy, h in zip(jys, hops) if h is None]
                jog_why = (f"jog clear at {len(clear_jys)}/{len(jys)} ys"
                           if clear_jys else f"all jogs blocked, e.g. {hops[0]}")
            print(f"   {last.name} cand {c}: tail "
                  f"{'clear' if why is None else why}; {jog_why}")
    return res


# The middle of ROWA - J16's column forest from x 45.1 to 68 - offers exactly
# four crossings and Rev B used all four. Which net grabs which is decided by
# candidate ordering, and a tie that breaks differently strands the last net:
# in Rev C's first routing runs SPIN_0_10V took SPIN_EN's western gap and
# SPIN_EN had nowhere left. These preferences pin each net to its proven
# Rev B crossing so the fit never depends on tie-breaks again.
SRC_PREFER = {
    "MIST_A": 59.15,
    "MIST_B": 61.69,
    "SPIN_EN": 56.61,
    "SPIN_0_10V": 69.3,
}


def descend_from_pad(r, bands, x, y, stop_y, net, below_block):
    """Leave a pad (diagonal sidestep if its own footprint blocks the straight
    drop) and descend to stop_y, retrying other sidesteps when the descent
    cannot clear the rows below. A source INSIDE a band still respects and
    claims that band's columns. Returns the full point list."""
    if below_block:
        dxs = (2.1, -2.1, 2.8, -2.8, 3.4, -3.4, 4.2, -4.2, 4.9, -4.9,
               5.6, -5.6, 6.3, -6.3)
    else:
        dxs = (0.0, 1.1, -1.1, 2.1, -2.1, 2.8, -2.8, 3.4, -3.4)
    inside = [b for b in bands if b.y0 < y < b.y1]
    for dx in dxs:
        if dx == 0.0:
            nx, ny, pre = x, y, [(x, y)]
        else:
            nx, ny = x + dx, y + abs(dx)
            pre = [(x, y), (nx, ny)]
            if not r.path_clear(pre, net, SIG_W, pcbnew.F_Cu):
                continue
        if any(not b.col_ok(nx) for b in inside):
            continue
        pts = route_down(r, bands, nx, ny, stop_y, net,
                         prefer=SRC_PREFER.get(net))
        if pts:
            for b in inside:
                b.claim(pts[-1][0])
            return pre[:-1] + pts
    raise RuntimeError(f"no descent from pad ({x:.2f},{y:.2f}) net {net}")


class PackedLanes:
    """First-fit interval packing: nets whose x spans don't overlap share a lane."""

    def __init__(self, start, stop, pitch):
        self.start = start
        self.stop = stop
        self.pitch = pitch
        self.lanes = []

    def take(self, x_min, x_max):
        iv = (x_min - PACK_MARGIN, x_max + PACK_MARGIN)
        for i, occupied in enumerate(self.lanes):
            if all(iv[1] <= lo or iv[0] >= hi for (lo, hi) in occupied):
                occupied.append(iv)
                return round(self.start + i * self.pitch, 3)
        y = self.start + len(self.lanes) * self.pitch
        if y > self.stop + 1e-9:
            raise RuntimeError("corridor out of lanes")
        self.lanes.append([iv])
        return round(y, 3)


def strip_copper(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    out = []
    i = 0
    n = len(text)
    while i < n:
        hit = False
        for key in ("\t(segment", "\t(via", "\t(zone"):
            if text.startswith(key, i):
                hit = True
                break
        if hit:
            depth = 0
            j = i
            while j < n:
                c = text[j]
                if c == "(":
                    depth += 1
                elif c == ")":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            i = j + 1
            if i < n and text[i] == "\n":
                i += 1
            continue
        out.append(text[i])
        i += 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("".join(out))


def add_zone(board, netname, layer, rect=None, solid=False, priority=0):
    """A filled zone. Default outline is the whole board (the two inner
    planes); `rect` and `solid` are for a local pour with no thermal relief -
    nothing uses them since the 36 V bus left the board, 2026-11-14."""
    net = board.FindNet(netname)
    if net is None:
        raise RuntimeError(f"net {netname} not on board")
    z = pcbnew.ZONE(board)
    z.SetLayer(layer)
    z.SetNetCode(net.GetNetCode())
    x0, y0, x1, y1 = rect if rect else EDGE
    chain = pcbnew.SHAPE_LINE_CHAIN()
    for (px, py) in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        chain.Append(mm(px), mm(py))
    chain.SetClosed(True)
    z.Outline().AddOutline(chain)
    try:
        z.SetLocalClearance(mm(0.3))
    except TypeError:
        pass
    z.SetMinThickness(mm(0.25))
    # overlapping zones need distinct priorities, same net or not
    try:
        z.SetAssignedPriority(priority)
    except AttributeError:
        z.SetPriority(priority)
    if solid:
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL)
    else:
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
        z.SetThermalReliefGap(mm(0.4))
        z.SetThermalReliefSpokeWidth(mm(0.5))
    board.Add(z)


def main():
    strip_copper(BOARD)
    board = pcbnew.LoadBoard(BOARD)
    r = Router(board)

    bands = {name: Band(name, y0, y1, jog) for (name, y0, y1, jog) in BAND_DEFS}
    for b in bands.values():
        b.build(r.pads)
    band_list = [bands[n] for n in ("ROW2", "ROW3", "ROW4", "ROWA")]

    fp_pads = {}
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        for pad in fp.Pads():
            if not pad.GetNumber():
                continue
            p = pad.GetPosition()
            fp_pads.setdefault(ref, {})[pad.GetNumber()] = (
                to_mm(p.x), to_mm(p.y), pad.GetNetname())

    # dest-side via columns, pre-claimed so crossers keep COL_SEP from them,
    # and the fixed horizontal entry jogs (header pads 2/3, the J17 threads)
    # blocked outright - a crossing column through a jog's x-span collides
    # with it no matter which corridor it jogged in
    for ref, hx in HDR.items():
        bands["ROWA"].claim(hx + HDR_STEP_DX)
        bands["ROWA"].claim(hx + HDR_DIR_DX)
        bands["ROWA"].blocked.append((hx - abs(HDR_DIR_DX) - 0.155,
                                      hx + HDR_STEP_DX + 0.155))
    for num, (px, py, pname) in fp_pads["J17"].items():
        if pname != "GND" and py > RIBBON_SPLIT_Y:
            bands["ROWA"].claim(px + 1.27)          # AL_Z / AL_B threads
            bands["ROWA"].blocked.append((px - 0.16, px + 1.43))
    # J37's three side-jog columns - all EAST of the header, nested so the
    # longest horizontal (pad 1, the top) takes the farthest column. The
    # west side stays open: J33's own descents and J11's PROBE need it.
    for dx in UART_DX.values():
        bands["ROWA"].claim(UART_X + dx)
    bands["ROWA"].blocked.append((UART_X - 0.155,
                                  UART_X + max(UART_DX.values()) + 0.155))
    tb_refs = {"J21", "J22", "J23", "J34", "J35", "J36"}
    for ref in tb_refs:
        for num, (px, py, pname) in fp_pads[ref].items():
            if pname != "GND":
                bands["ROWA"].claim(px)             # future S-corridor vias

    # (v4 reserved each sidestep-escape column here; in this layout every
    # jack-side vertical lives in a fixed bundle street far from the parts,
    # so escapes claim their columns at routing time instead)

    r_lanes = PackedLanes(*R_LANES)
    s_lanes = PackedLanes(*S_LANES)

    nets = {}
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        for pad in fp.Pads():
            if not pad.GetNumber():
                continue
            name = pad.GetNetname()
            # GND and +12V are planes - every pad on both is through-hole,
            # so neither routes. An "unconnected-(...)" net is a pad the
            # schematic marks no-connect (the fan headers' tach and PWM pins):
            # it carries the name for the parity check and gets no copper
            if not name or name in ("GND", "+12V") or name.startswith("unconnected-"):
                continue
            p = pad.GetPosition()
            nets.setdefault(name, []).append(
                (ref, pad.GetNumber(), to_mm(p.x), to_mm(p.y)))

    def corridor_of(net):
        fam = net.split("_")[0]
        return "R" if fam in ("STEP", "DIR", "AL") else "S"

    def src_depth(n):
        # dest-side pads do not count as sources: the TBs never did, and
        # J37's row-A pads and the alarm jumpers joined them in Rev C -
        # counting J37 made the UART nets look 28 mm deeper than their real
        # source (J33) and reshuffled the S order, which the middle of ROWA
        # cannot absorb: its crossings fit Rev B's order exactly, slack zero
        ys = [p[3] for p in nets[n]
              if p[0] not in tb_refs and p[0] != "J37"
              and not p[0].startswith("JP")]
        return max(ys) if ys else 0.0

    # Within corridor S: LIM and EN first - their descent columns are the
    # fixed bundle slots, and a wandering escape claimed next door walls them
    # out. Then deepest source pad first: a bottom-row Mini-Fit pin is hemmed
    # in by its neighbors' escapes, so it picks its exit before they wall it
    # off. Corridor R keeps plain west-to-east order.
    def s_rank(n):
        return 0 if n.split("_")[0] in ("LIM", "EN") else 1

    order = sorted(nets, key=lambda n: (
        corridor_of(n),
        s_rank(n) if corridor_of(n) == "S" else 0,
        -src_depth(n) if corridor_of(n) == "S" else 0.0,
        min(p[2] for p in nets[n])))

    lanes_for = {"R": r_lanes, "S": s_lanes}
    stop_at = {"R": R_LANES[0], "S": S_LANES[0]}

    for name in order:
        cor = corridor_of(name)
        lanes = lanes_for[cor]
        stop_y = stop_at[cor]
        sources = []
        dests = []

        for (ref, num, x, y) in sorted(nets[name], key=lambda p: (p[2], p[3])):
            if ref in AXIS:
                col = AXIS[ref][1]
                dx, level = JACK_CHANNELS[num]
                cx = col + dx
                pre = []
                sx = x
                if num == "1":
                    sx = x + PIN1_SIDESTEP
                    pre.append((x, y))
                    y = y + PIN1_SIDESTEP
                pre += [(sx, y), (sx, level), (cx, level)]
                crossed = [bands["ROW2"], bands["ROW3"], bands["ROW4"]]
                if cor == "S":
                    crossed.append(bands["ROWA"])
                pts = route_down(r, crossed, cx, level, stop_y, name)
                if pts is None:
                    raise RuntimeError(f"jack descent failed: {name} from {ref}")
                sources.append((pre[:-1] + pts, pts[-1][0]))
            elif ref in ("J6", "J7", "J8", "J9", "J10"):
                # LIM: out under its own 3P's pads at y 32.6, into the
                # bundle's west slot, then straight down the street
                cx = x + LIM_DX
                pre = [(x, y), (x, LIM_EXIT_Y), (cx, LIM_EXIT_Y)]
                pts = route_down(r, band_list, cx, LIM_EXIT_Y, stop_y, name)
                if pts is None:
                    raise RuntimeError(f"LIM descent failed: {name}")
                sources.append((pre[:-1] + pts, pts[-1][0]))
            elif ref in ("J11", "J12", "J13", "J14", "J30", "J31",
                         "J15", "J32", "J33", "JP6"):
                # JP6, the over-travel bypass, descends like a misc input:
                # unlike JP1-JP5 neither of its pads sits on a street, so
                # both ESTOP and ESTOP_OUT drop from it to corridor S
                own = fp_pads[ref]
                below = any(abs(ox - x) < 1.0 and oy > y + 1.0
                            for (ox, oy, on) in own.values())
                pts = descend_from_pad(r, band_list, x, y, stop_y, name, below)
                sources.append((pts, pts[-1][0]))
            elif ref in HDR:
                hx = HDR[ref]
                if num == "2":
                    dests.append(("hdr_step", hx))
                elif num == "3":
                    dests.append(("hdr_dir", hx))
                elif num == "4":
                    dests.append(("hdr_en", hx))
            elif ref == "J16":
                dests.append(("rib_north" if y < RIBBON_SPLIT_Y
                              else "rib_south_rise", x))
            elif ref == "J17":
                dests.append(("rib_north" if y < RIBBON_SPLIT_Y
                              else "rib_thread", x))
            elif ref == "J37":
                dests.append((f"uart{num}", UART_X))
            elif ref.startswith("JP"):
                # pin 1 sits on its axis's street, which passes through the
                # pad; the rail pads get the post-loop B.Cu rail. No dests.
                pass
            elif ref in tb_refs:
                dests.append(("tb_rise", x))
            else:
                raise RuntimeError(f"no routing rule for {ref} net {name}")

        xs = [vx for (_, vx) in sources]
        for kind, data in dests:
            if kind == "hdr_step":
                xs.append(data + HDR_STEP_DX)
            elif kind == "hdr_dir":
                xs.append(data + HDR_DIR_DX)
            elif kind == "rib_thread":
                xs.append(data + 1.27)
            elif kind.startswith("uart"):
                xs.append(data + UART_DX[kind[-1]])
            else:
                xs.append(data)
        lane_y = lanes.take(min(xs), max(xs))

        for (pts, vx) in sources:
            r.emit_pts(pts + [(vx, lane_y)], name, pcbnew.F_Cu)
            r.via(vx, lane_y, name)

        for kind, data in dests:
            if kind == "hdr_step":
                cx = data + HDR_STEP_DX
                r.via(cx, lane_y, name)
                r.emit_pts([(cx, lane_y), (cx, HDR_Y["2"]), (data, HDR_Y["2"])],
                           name, pcbnew.F_Cu)
            elif kind == "hdr_dir":
                cx = data + HDR_DIR_DX
                r.via(cx, lane_y, name)
                r.emit_pts([(cx, lane_y), (cx, HDR_Y["3"]), (data, HDR_Y["3"])],
                           name, pcbnew.F_Cu)
            elif kind == "hdr_en":
                r.via(data, lane_y, name)
                r.emit_pts([(data, lane_y), (data, HDR_Y["4"])], name, pcbnew.F_Cu)
            elif kind == "rib_north":
                r.via(data, lane_y, name)
                r.emit_pts([(data, lane_y), (data, RIBBON_N_Y)], name, pcbnew.F_Cu)
            elif kind == "rib_south_rise":
                r.via(data, lane_y, name)
                r.emit_pts([(data, lane_y), (data, RIBBON_S_Y)], name, pcbnew.F_Cu)
            elif kind == "rib_thread":
                tx = data + 1.27
                r.via(tx, lane_y, name)
                r.emit_pts([(tx, lane_y), (tx, THREAD_JOG_Y),
                            (data, THREAD_JOG_Y), (data, RIBBON_S_Y)],
                           name, pcbnew.F_Cu)
            elif kind == "tb_rise":
                r.via(data, lane_y, name)
                r.emit_pts([(data, lane_y), (data, TB_Y)], name, pcbnew.F_Cu)
            elif kind.startswith("uart"):
                num = kind[-1]
                cx = data + UART_DX[num]
                r.via(cx, lane_y, name)
                r.emit_pts([(cx, lane_y), (cx, UART_Y[num]), (data, UART_Y[num])],
                           name, pcbnew.F_Cu)

        lane_xs = [vx for (vx, vy, vn) in r.vias
                   if vn == name and abs(vy - lane_y) < 1e-6]
        if len(lane_xs) >= 2:
            r.seg(min(lane_xs), lane_y, max(lane_xs), lane_y, name,
                  pcbnew.B_Cu, SIG_W)

    # the alarm-OR taps and rail, all B.Cu. Per jumper: stub from pin 1 to a
    # via sitting on that axis's AL street (same net, so the street's F.Cu
    # vertical and the via join). The rail: one horizontal at JP_RAIL_Y -
    # clear of every stub, every pin-1 pad and every tap via by over a
    # millimetre - with a short drop into each rail pad; the drop at 44.46
    # runs pad-to-pad through both JP1's and JP2's.
    if "AL_X" in nets:
        for (al, pts) in JP_TAPS:
            for i in range(len(pts) - 1):
                (x1, y1), (x2, y2) = pts[i], pts[i + 1]
                r.seg(x1, y1, x2, y2, al, pcbnew.B_Cu, SIG_W)
            r.via(*pts[-1], al)
        for pts in JP_RAIL_PATHS:
            for i in range(len(pts) - 1):
                (x1, y1), (x2, y2) = pts[i], pts[i + 1]
                r.seg(x1, y1, x2, y2, "AL_X", pcbnew.B_Cu, SIG_W)

    # planes: GND on In1, +12V on In2 - every pad of both nets is through-hole
    add_zone(board, "GND", pcbnew.In1_Cu)
    add_zone(board, "+12V", pcbnew.In2_Cu)
    problems = r.check()
    if problems:
        print(f"{len(problems)} clearance problem(s); NOT saved:")
        for p in problems[:40]:
            print(" ", p)
        sys.exit(1)

    r.emit()
    pcbnew.SaveBoard(BOARD, board)
    print(f"routed {len(nets)} nets: {len(r.segs)} segments, {len(r.vias)} vias, "
          f"{len(r_lanes.lanes)} R lanes, {len(s_lanes.lanes)} S lanes, "
          f"GND plane In1, +12V plane In2 (unfilled - kicad-cli drc "
          f"--refill-zones --save-board). Saved.")


if __name__ == "__main__":
    main()
