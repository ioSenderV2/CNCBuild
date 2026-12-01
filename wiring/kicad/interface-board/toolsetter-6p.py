"""The 6P toolsetter connector onto Rev C - 2026-12-01.

Run with KiCad's bundled Python, from anywhere:
  Windows  & 'C:\\Program Files\\KiCad\\10.0\\bin\\python.exe' toolsetter-6p.py

Why, in one line: the DM26 toolsetter in hand is the 6-wire powered build -
supply pair, output pair, and a separate NC over-travel pair that belongs in
series in the e-stop loop - and the 3P socket covered only half of that, so
the first machine wiring ran on field splices (wiring/dm26-toolsetter.md).

What this does:

  1. J12 (Mini-Fit 3P - toolsetter) becomes a Mini-Fit Jr 2x3, six circuits:
         row N (pins 1-3):  +12V      TS    GND      (red  brown gray)
         row S (pins 4-6):  GND    ESTOP    ESTOP_OUT (orange green blue)
     The DOOR net renames to TS everywhere - the firmware never had a door
     input on this run; the RP23 end lands on the B limit terminal.
  2. The e-stop loop now runs THROUGH the board in series:
     J32.3 (DVRD contact in) -- net ESTOP -- J12.5 | toolsetter's NC
     over-travel contact | J12.6 -- net ESTOP_OUT (new) -- J36.3 (out to the
     RP23). J36.3 leaves the ESTOP net for ESTOP_OUT.
  3. JP6 - the bypass jumper, ESTOP to ESTOP_OUT: shunt fitted = no
     toolsetter plugged, loop closed; shunt off = the over-travel contact is
     live in the chain. Unplugged-with-shunt-off asserts e-stop: fails safe.

PLACEMENT, measured against the dumped board (dump in the session log):

  - J12 goes PEGLESS (5566-06A, not 06A2). The pegged part cannot exist in
    this slot: its courtyard (21.89 wide) pins pad 1 to x 30.0..30.95
    between J32's courtyard (ends 23.25) and JP1's (starts 46.09), which
    puts the west peg at 25.8..26.25 - dead on the X bundle streets
    (LIM/STEP/EN/DIR/AL at x 25.5..28.3). The pegless body is 14.9 wide;
    at pad 1 = (34.0, 42.39) the west pad edge (32.65) clears the AL_X
    street by 1.5 mm and the courtyard (30.75..45.65) clears both
    neighbors. The streets run UNDER the west edge of the body - tracks
    under a THT body are fine, and route.py only ever checks pads.
    Order the 6-circuit 5566 WITHOUT pegs (the -06A drawing row), or clip
    the pegs off a pegged one.
  - Rows land at y 42.39 / 47.89, the same rows as J15 - the courtyard
    fills the ROW3 band exactly as the 4P does.
  - J14 (touch probe 2) moves WEST to (31.0, 58.34) and ALSO goes pegless
    (5566-02A): three descents now leave J12 where DOOR's one used to, and
    with J14 in its old slot they strangle each other - ROW4's only free
    gaps (35.8..37.2 and 45.2..47.0) plus PROBE's old sidestep vertical at
    x 41.0 left corridors for two nets, not three. J14 out of the way
    opens the whole 37..46 window. In the western gap a PEGGED 2P cannot
    exist for the same reason as J12's pegs: pads or pegs always land on
    the X streets. The first Molex order's 10 spare 39-31-0027 are 2-ckt
    WITHOUT pegs and fit this footprint - the stock problem solves itself.
  - JP6 lies HORIZONTAL at (15.5, 103.5)-(18.04, 103.5), west end of row
    B: its risers reach corridor S crossing no connector row at all.
    TWO PLACEMENTS FAILED ROUTING FIRST, kept so nobody re-walks them:
    vertical at (30.0, 57.5) in ROW4's western gap - every sidestep east
    crosses the X bundle streets and every one west lands in J13's peg
    shadow, and its descents starve the CONTROL quartet's ROWA crossings;
    and horizontal at (12.0, 103.5) - the south-west mounting hole's
    washer pad (MH3 at 10.0, 104.8) blocks the riser. Row B east of J19
    also routes if this spot is ever needed for something else.

ONE-SHOT: refuses a schematic or board that already carries ESTOP_OUT / JP6.
After it: route.py, silk.py, ERC, DRC with parity, make-netlist.py, BOM,
make-fab-revc.ps1.
"""

import re
import sys
import uuid
from pathlib import Path

import pcbnew

HERE = Path(__file__).resolve().parent
BOARD = str(HERE / "interface-board.kicad_pcb")
SCH = HERE / "interface-board.kicad_sch"

FP_LIBS_ROOT = (
    r"C:\Program Files\KiCad\10.0\share\kicad\footprints",
    "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints",
)

J12_LIB = "Connector_Molex"
J12_FP = "Molex_Mini-Fit_Jr_5566-06A_2x03_P4.20mm_Vertical"
J12_VALUE = "Mini-Fit 2x3 - toolsetter + over-travel"
J12_POS = (34.0, 42.39)          # pad 1; rows y 42.39 / 47.89 like J15
J12_PADS = {"1": (34.0, 42.39), "2": (38.2, 42.39), "3": (42.4, 42.39),
            "4": (34.0, 47.89), "5": (38.2, 47.89), "6": (42.4, 47.89)}
J12_NETS = {"1": "+12V", "2": "TS", "3": "GND",
            "4": "GND", "5": "ESTOP", "6": "ESTOP_OUT"}

JP6_LIB = "Connector_PinHeader_2.54mm"
JP6_FP = "PinHeader_1x02_P2.54mm_Vertical"
JP6_VALUE = "jumper - TS over-travel bypass, shunt when unplugged"
JP6_POS = (15.5, 103.5)          # pin 1; horizontal, pin 2 east of it
JP6_PADS = {"1": (15.5, 103.5), "2": (18.04, 103.5)}
JP6_NETS = {"1": "ESTOP", "2": "ESTOP_OUT"}

J14_LIB = "Connector_Molex"
J14_FP = "Molex_Mini-Fit_Jr_5566-02A_2x01_P4.20mm_Vertical"  # pegless
J14_OLD_FP = "Connector_Molex:Molex_Mini-Fit_Jr_5566-02A2_2x01_P4.20mm_Vertical"
J14_POS = (31.0, 58.34)
J14_PADS = {"1": (31.0, 58.34), "2": (31.0, 63.84)}
J14_NETS = {"1": "PROBE", "2": "GND"}

# schematic geometry, read off the file:
# old J12 (cnc:CONN_1x03) at (124.46, 271.78); pins at x 118.11,
# y 269.24 / 271.78 / 274.32, each wired 3.81 west to its label at x 114.3
OLD_J12_PIN_X = "118.11"
OLD_J12_LBL_X = "114.3"
OLD_J12_PIN_YS = ("269.24", "271.78", "274.32")
# new J12 reuses the anchor; CONN_2x03_OE pins end at x +/-7.62, odds west
NEW_J12_AT = (124.46, 271.78)
NEW_J12_LBLS = [  # pin -> (net, x, y, angle, justify)
    ("1", "+12V", 116.84, 269.24, 180, "right"),
    ("3", "GND", 116.84, 271.78, 180, "right"),
    ("5", "ESTOP", 116.84, 274.32, 180, "right"),
    ("2", "TS", 132.08, 269.24, 0, "left"),
    ("4", "GND", 132.08, 271.78, 0, "left"),
    ("6", "ESTOP_OUT", 132.08, 274.32, 0, "left"),
]
SYM_TEMPLATE = "J17"             # the schematic's own CONN_2x03_OE instance
J17_FP_STR = '"Connector_IDC:IDC-Header_2x03_P2.54mm_Vertical"'
J17_VALUE_STR = '"IDC 2x3 - ribbon to RP23 J24 alarms"'

JP_TEMPLATE = "J13"              # cnc:CONN_1x02, pins end 6.35 west
JP6_SCH = (299.72, 480.99)       # below JP5's row
JP6_PIN_DX = -6.35
JP6_PIN_DY = {"1": -1.27, "2": 1.27}

# J36.3's ESTOP label - the one that becomes ESTOP_OUT. J32.3's (at
# 175.26 302.26) keeps the name.
J36_ESTOP_AT = "(at 175.26 341.63 180)"


def top_level_spans(text):
    spans, depth, start, in_str, esc = [], 0, None, False, False
    for i, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "(":
            depth += 1
            if depth == 2:
                start = i
        elif ch == ")":
            if depth == 2:
                spans.append((start, i + 1))
            depth -= 1
    return spans


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def span_of_ref(text, ref):
    for (a, b) in top_level_spans(text):
        item = text[a:b]
        if item.startswith("(symbol") and f'(property "Reference" "{ref}"' in item:
            return a, b
    raise RuntimeError(f"symbol {ref} not found in schematic")


def cut(text, a, b):
    """Remove text[a:b] plus the leading tab and trailing newline."""
    while a > 0 and text[a - 1] in "\t ":
        a -= 1
    if b < len(text) and text[b] == "\n":
        b += 1
    return text[:a] + text[b:]


def label_block(net, x, y, angle, justify):
    return (
        f'\t(global_label "{net}"\n\t\t(shape passive)\n\t\t(at {fmt(x)} {fmt(y)} {angle})\n'
        f"\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1.27 1.27)\n\t\t\t)\n"
        f"\t\t\t(justify {justify} bottom)\n\t\t)\n"
        f'\t\t(uuid "{uuid.uuid4()}")\n\t)\n')


def edit_schematic():
    with open(SCH, encoding="utf-8", newline="") as f:
        text = f.read()
    if "ESTOP_OUT" in text or '"JP6"' in text:
        raise RuntimeError("schematic already carries ESTOP_OUT/JP6 - one-shot")

    n = text.count('"DOOR"')
    if n != 2:
        raise RuntimeError(f'expected exactly 2 "DOOR" in schematic, found {n}')
    text = text.replace('"DOOR"', '"TS"')

    # J36.3: ESTOP -> ESTOP_OUT, found by its label's exact position
    hit = None
    for (a, b) in top_level_spans(text):
        item = text[a:b]
        if item.startswith('(global_label "ESTOP"') and J36_ESTOP_AT in item:
            hit = (a, b)
            break
    if hit is None:
        raise RuntimeError("J36.3's ESTOP label not found at " + J36_ESTOP_AT)
    a, b = hit
    text = text[:a] + text[a:b].replace('"ESTOP"', '"ESTOP_OUT"', 1) + text[b:]

    # old J12 out: symbol, three labels, three wire stubs
    a, b = span_of_ref(text, "J12")
    text = cut(text, a, b)
    for y in OLD_J12_PIN_YS:
        lbl_at = f"(at {OLD_J12_LBL_X} {y} 180)"
        wire_a = f"(xy {OLD_J12_LBL_X} {y})"
        wire_b = f"(xy {OLD_J12_PIN_X} {y})"
        found_lbl = found_wire = False
        for (a, b) in top_level_spans(text):
            item = text[a:b]
            if item.startswith("(global_label") and lbl_at in item:
                text = cut(text, a, b)
                found_lbl = True
                break
        for (a, b) in top_level_spans(text):
            item = text[a:b]
            if item.startswith("(wire") and wire_a in item and wire_b in item:
                text = cut(text, a, b)
                found_wire = True
                break
        if not (found_lbl and found_wire):
            raise RuntimeError(f"old J12 label/wire at y {y} not found "
                               f"(label {found_lbl}, wire {found_wire})")

    # J14's footprint goes pegless - the move itself is board-side
    a, b = span_of_ref(text, "J14")
    j14 = text[a:b]
    if f'"{J14_OLD_FP}"' not in j14:
        raise RuntimeError("J14 footprint anchor missing")
    j14 = j14.replace(f'"{J14_OLD_FP}"', f'"{J14_LIB}:{J14_FP}"', 1)
    text = text[:a] + j14 + text[b:]

    # new J12: clone the schematic's own CONN_2x03_OE instance (J17)
    a, b = span_of_ref(text, SYM_TEMPLATE)
    tmpl = text[a:b]
    m = re.search(r"\(at ([-0-9.]+) ([-0-9.]+) 0\)", tmpl)
    tx, ty = float(m.group(1)), float(m.group(2))
    dx, dy = NEW_J12_AT[0] - tx, NEW_J12_AT[1] - ty

    def shift(mm_):
        return (f"(at {fmt(float(mm_.group(1)) + dx)} "
                f"{fmt(float(mm_.group(2)) + dy)} {mm_.group(3)})")

    sym = re.sub(r"\(at ([-0-9.]+) ([-0-9.]+) (\d+)\)", shift, tmpl)
    sym = sym.replace(f'"{SYM_TEMPLATE}"', '"J12"')
    if J17_VALUE_STR not in sym or J17_FP_STR not in sym:
        raise RuntimeError("J17 template anchors missing")
    sym = sym.replace(J17_VALUE_STR, f'"{J12_VALUE}"')
    sym = sym.replace(J17_FP_STR, f'"{J12_LIB}:{J12_FP}"')
    sym = re.sub(r'\(uuid "[^"]*"\)', lambda _m: f'(uuid "{uuid.uuid4()}")', sym)

    new = ["\t" + sym + "\n"]
    for (_pin, net, x, y, angle, justify) in NEW_J12_LBLS:
        new.append(label_block(net, x, y, angle, justify))

    # JP6, cloned from J13 the way the alarm jumpers were
    a, b = span_of_ref(text, JP_TEMPLATE)
    tmpl = text[a:b]
    m = re.search(r"\(at ([-0-9.]+) ([-0-9.]+) 0\)", tmpl)
    tx, ty = float(m.group(1)), float(m.group(2))
    tmpl_value = re.search(r'\(property "Value" "([^"]*)"', tmpl).group(1)
    tmpl_fp = re.search(r'\(property "Footprint" "([^"]*)"', tmpl).group(1)
    sx, sy = JP6_SCH
    dx, dy = sx - tx, sy - ty
    sym = re.sub(r"\(at ([-0-9.]+) ([-0-9.]+) (\d+)\)", shift, tmpl)
    sym = sym.replace(f'"{JP_TEMPLATE}"', '"JP6"')
    sym = sym.replace(f'"{tmpl_value}"', f'"{JP6_VALUE}"')
    sym = sym.replace(f'"{tmpl_fp}"', f'"{JP6_LIB}:{JP6_FP}"')
    sym = re.sub(r'\(uuid "[^"]*"\)', lambda _m: f'(uuid "{uuid.uuid4()}")', sym)
    new.append("\t" + sym + "\n")
    for pin, net in (("1", "ESTOP"), ("2", "ESTOP_OUT")):
        new.append(label_block(net, sx + JP6_PIN_DX, sy + JP6_PIN_DY[pin],
                               180, "right"))

    anchor = text.index("\t(sheet_instances")
    text = text[:anchor] + "".join(new) + text[anchor:]
    with open(SCH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("schematic: DOOR -> TS, J36.3 -> ESTOP_OUT, J12 is the 2x3 with six "
          "labels, JP6 added.")


def rename_net_on_board_text():
    with open(BOARD, encoding="utf-8", newline="") as f:
        text = f.read()
    n = text.count('"DOOR"')
    if n == 0:
        raise RuntimeError("no DOOR on the board - already renamed?")
    text = text.replace('"DOOR"', '"TS"')
    with open(BOARD, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"board text: DOOR -> TS ({n} occurrences).")


def lib_dir(name):
    for root in FP_LIBS_ROOT:
        p = Path(root) / f"{name}.pretty"
        if p.is_dir():
            return str(p)
    raise RuntimeError(f"{name}.pretty not found under KiCad's footprint roots")


def pad_mm(fp):
    out = {}
    for pad in fp.Pads():
        if pad.GetNumber():
            p = pad.GetPosition()
            out[pad.GetNumber()] = (round(pcbnew.ToMM(p.x), 3),
                                    round(pcbnew.ToMM(p.y), 3))
    return out


def place(fp, x, y, rot):
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    fp.SetOrientationDegrees(rot)


def expect(fp, want, what):
    got = pad_mm(fp)
    for num, (ex, ey) in want.items():
        gx, gy = got[num]
        if abs(gx - ex) > 0.01 or abs(gy - ey) > 0.01:
            raise RuntimeError(
                f"{what}: pad {num} at ({gx},{gy}), wanted ({ex},{ey})")


def set_net(board, fp, num, name):
    net = board.FindNet(name)
    if net is None:
        raise RuntimeError(f"net {name} not on board")
    [p for p in fp.Pads() if p.GetNumber() == num][0].SetNet(net)


def edit_board():
    board = pcbnew.LoadBoard(BOARD)
    if board.FindFootprintByReference("JP6") is not None:
        raise RuntimeError("JP6 is already on this board - one-shot")
    if board.FindNet("ESTOP_OUT") is None:
        board.Add(pcbnew.NETINFO_ITEM(board, "ESTOP_OUT"))

    old = board.FindFootprintByReference("J12")
    if old is None:
        raise RuntimeError("J12 not found")
    board.Remove(old)
    fp = pcbnew.FootprintLoad(lib_dir(J12_LIB), J12_FP)
    fp.SetReference("J12")
    fp.SetValue(J12_VALUE)
    fp.SetFPID(pcbnew.LIB_ID(J12_LIB, J12_FP))
    board.Add(fp)
    place(fp, *J12_POS, 0)
    expect(fp, J12_PADS, "J12 2x3")
    for num, net in J12_NETS.items():
        set_net(board, fp, num, net)

    j36 = board.FindFootprintByReference("J36")
    set_net(board, j36, "3", "ESTOP_OUT")

    # J14 west and pegless, so the three J12 descents get the ROW4 window
    old14 = board.FindFootprintByReference("J14")
    val14 = old14.GetValue()
    board.Remove(old14)
    f14 = pcbnew.FootprintLoad(lib_dir(J14_LIB), J14_FP)
    f14.SetReference("J14")
    f14.SetValue(val14)
    f14.SetFPID(pcbnew.LIB_ID(J14_LIB, J14_FP))
    board.Add(f14)
    place(f14, *J14_POS, 0)
    expect(f14, J14_PADS, "J14 pegless")
    for num, net in J14_NETS.items():
        set_net(board, f14, num, net)

    jp = pcbnew.FootprintLoad(lib_dir(JP6_LIB), JP6_FP)
    jp.SetReference("JP6")
    jp.SetValue(JP6_VALUE)
    jp.SetFPID(pcbnew.LIB_ID(JP6_LIB, JP6_FP))
    board.Add(jp)
    placed = False
    for rot in (0, 90, 180, 270):
        place(jp, *JP6_POS, rot)
        got = pad_mm(jp)
        if all(abs(got[n][0] - w[0]) < 0.01 and abs(got[n][1] - w[1]) < 0.01
               for n, w in JP6_PADS.items()):
            placed = True
            break
    if not placed:
        expect(jp, JP6_PADS, "JP6")
    for num, net in JP6_NETS.items():
        set_net(board, jp, num, net)

    pcbnew.SaveBoard(BOARD, board)
    print("board: J12 is the pegless 2x3 at (34, 42.39), J14 pegless at "
          "(31, 58.34), J36.3 on ESTOP_OUT, JP6 horizontal at (15.5, 103.5). "
          "Saved - now route.py, then silk.py.")


if __name__ == "__main__":
    edit_schematic()
    rename_net_on_board_text()
    edit_board()
    sys.exit(0)
