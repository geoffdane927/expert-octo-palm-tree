#!/usr/bin/env python3
"""Generate the main analog-synth PCB placement and Specctra routing input.

Placement uses each loaded KiCad footprint's real geometric bounding box,
including pads and courtyard graphics, rather than guessed package sizes.
"""
from __future__ import annotations

import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pcbnew

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware"
FP_ROOT = Path(os.environ.get("KICAD9_FOOTPRINT_DIR", "/usr/share/kicad/footprints"))
OUT = HW / "pocket_analog_synth.kicad_pcb"
DSN_OUT = Path("/tmp/pocket_analog_synth.dsn")
BOARD_W, BOARD_H = 151.0, 92.0
CLEARANCE = 1.0
EDGE_MARGIN = 2.5


def mm(value: float) -> int:
    return pcbnew.FromMM(float(value))


def to_mm(value: int) -> float:
    return pcbnew.ToMM(value)


def vec(x: float, y: float):
    return pcbnew.VECTOR2I(mm(x), mm(y))


def add_edge(board, a, b):
    shape = pcbnew.PCB_SHAPE(board)
    shape.SetShape(pcbnew.SHAPE_T_SEGMENT)
    shape.SetStart(vec(*a))
    shape.SetEnd(vec(*b))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(mm(0.05))
    board.Add(shape)


def library_path(lib_name: str) -> Path:
    if lib_name == "Synth":
        return HW / "Synth.pretty"
    return FP_ROOT / f"{lib_name}.pretty"


def load_footprint(footprint_id: str):
    if ":" not in footprint_id:
        raise RuntimeError(f"Invalid footprint ID: {footprint_id!r}")
    lib_name, fp_name = footprint_id.split(":", 1)
    fp = pcbnew.FootprintLoad(str(library_path(lib_name)), fp_name)
    if fp is None:
        raise RuntimeError(f"Cannot load footprint {footprint_id}")
    fp.SetFPIDAsString(footprint_id)
    return fp


def is_keyboard_component(ref: str) -> bool:
    return ref in ("J4", "J5") or ref.startswith("TP") or ref.startswith("RKEY")


def passive_group(ref: str) -> tuple[float, float]:
    if ref in ("D3", "D4"):
        return 60.0, 30.0
    if ref.startswith(("R_A", "C_TIMING", "C_CTRL")):
        return 30.0, 30.0
    if ref.startswith(("R_VREF", "C_VREF", "R_DRIVE", "C_AUDIO", "R_AUDIO")):
        return 60.0, 30.0
    if ref.startswith(("R_AP", "C_AP")):
        return 100.0, 30.0
    if ref.startswith(("R_CLK", "C_CLK", "C_BBD", "R_BBD")):
        return 50.0, 58.0
    if ref.startswith(("R_HP", "C_HP", "C_AMP", "R_ZOBEL", "C_ZOBEL", "C_BYPASS")):
        return 110.0, 58.0
    if ref.startswith(("R_LFO", "C_LFO", "R_BASE", "R_LED")):
        return 132.0, 48.0
    if ref.startswith(("R_LDR", "LDR_")):
        return 116.0, 80.0
    if ref.startswith("C_DEC"):
        return 75.0, 50.0
    return 75.0, 48.0


def overlaps(a, b) -> bool:
    ax1, ay1, ax2, ay2 = a
    bx1, by1, bx2, by2 = b
    return not (
        ax2 + CLEARANCE <= bx1 or bx2 + CLEARANCE <= ax1
        or ay2 + CLEARANCE <= by1 or by2 + CLEARANCE <= ay1
    )


def relative_bounds(footprint_id: str, rotation: int, cache):
    key = (footprint_id, rotation)
    if key in cache:
        return cache[key]
    fp = load_footprint(footprint_id)
    fp.SetOrientationDegrees(rotation)
    fp.SetPosition(vec(0, 0))
    box = fp.GetBoundingBox(False, False)
    bounds = (
        to_mm(box.GetLeft()), to_mm(box.GetTop()),
        to_mm(box.GetRight()), to_mm(box.GetBottom()),
    )
    if bounds[0] >= bounds[2] or bounds[1] >= bounds[3]:
        raise RuntimeError(f"Invalid footprint geometry for {footprint_id}: {bounds}")
    cache[key] = bounds
    return bounds


def box_at_center(bounds, x, y):
    left, top, right, bottom = bounds
    anchor_x = x - (left + right) / 2.0
    anchor_y = y - (top + bottom) / 2.0
    return (
        anchor_x + left, anchor_y + top,
        anchor_x + right, anchor_y + bottom,
    ), (anchor_x, anchor_y)


def inside_board(box):
    return (
        box[0] >= EDGE_MARGIN and box[1] >= EDGE_MARGIN
        and box[2] <= BOARD_W - EDGE_MARGIN
        and box[3] <= BOARD_H - EDGE_MARGIN
    )


def place_component(fp, ref, footprint_id, x, y, rotation, occupied, bounds_cache):
    bounds = relative_bounds(footprint_id, rotation, bounds_cache)
    box, anchor = box_at_center(bounds, x, y)
    if not inside_board(box):
        raise RuntimeError(f"{ref} placement outside board: {box}")
    for other_ref, other_box in occupied:
        if overlaps(box, other_box):
            raise RuntimeError(f"Footprint overlap: {ref} with {other_ref} at {(x, y)}")
    fp.SetOrientationDegrees(rotation)
    fp.SetPosition(vec(*anchor))
    occupied.append((ref, box))


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: build_main_pcb.py <KiCad XML netlist>")
    root = ET.parse(Path(sys.argv[1])).getroot()

    components = {}
    for comp in root.findall("./components/comp"):
        ref = comp.attrib["ref"]
        if is_keyboard_component(ref):
            continue
        footprint_id = (comp.findtext("footprint") or "").strip()
        if not footprint_id:
            raise RuntimeError(f"{ref} has no PCB footprint assigned")
        components[ref] = {
            "value": (comp.findtext("value") or "").strip(),
            "footprint": footprint_id,
        }

    pin_nets = {}
    for net in root.findall("./nets/net"):
        net_name = net.attrib["name"]
        for node in net.findall("node"):
            ref = node.attrib["ref"]
            if ref in components:
                pin_nets[(ref, node.attrib["pin"])] = net_name

    board = pcbnew.BOARD()
    board.SetCopperLayerCount(2)
    board.GetDesignSettings().SetBoardThickness(mm(1.6))
    try:
        board.GetDesignSettings().SetDefaultTrackWidth(mm(0.30))
        board.GetDesignSettings().SetDefaultViaSize(mm(0.80))
        board.GetDesignSettings().SetDefaultViaDrill(mm(0.40))
    except AttributeError:
        pass

    corners = [(0, 0), (BOARD_W, 0), (BOARD_W, BOARD_H), (0, BOARD_H), (0, 0)]
    for a, b in zip(corners, corners[1:]):
        add_edge(board, a, b)

    nets = {}
    footprints = {}
    occupied = []
    bounds_cache = {}

    def add_net(name):
        if name not in nets:
            net = pcbnew.NETINFO_ITEM(board, name)
            board.Add(net)
            nets[name] = net
        return nets[name]

    def add_fp(ref, x, y, rotation=0):
        data = components[ref]
        fp_id = data["footprint"]
        fp = load_footprint(fp_id)
        fp.SetReference(ref)
        fp.SetValue(data["value"])
        # Keep assembly references on Fab rather than crowding the solder-mask
        # and component outlines on the silk layer. Values remain on Fab too.
        fp.Reference().SetLayer(pcbnew.F_Fab)
        fp.Value().SetLayer(pcbnew.F_Fab)
        place_component(fp, ref, fp_id, x, y, rotation, occupied, bounds_cache)
        board.Add(fp)
        footprints[ref] = fp
        for pad in fp.Pads():
            net_name = pin_nets.get((ref, pad.GetNumber()))
            if net_name:
                pad.SetNetCode(add_net(net_name).GetNetCode())
        return fp

    fixed = {
        "U1": (30, 30, 0), "U2": (60, 30, 0), "U3": (100, 30, 0),
        "U4": (30, 58, 0), "U5": (60, 58, 0), "U6": (110, 58, 0),
        "U8": (135, 30, 0),
        "P1": (25, 8, 0), "P2": (45, 8, 0), "P3": (70, 8, 0),
        "P4": (95, 8, 0), "P5": (120, 8, 0),
        "J2": (8, 18, 0), "J3": (134, 55, 90),
        "BT1": (12, 80.5, 0), "SW1": (30, 82, 0),
        "U7": (50, 82, 0), "L1": (56, 82, 0),
        "C_BOOST_IN": (43, 82, 0), "C_BOOST_OUT1": (62, 82, 0),
        "C_BOOST_OUT2": (68, 82, 0), "R_BOOST_TOP": (74, 88, 0),
        "R_BOOST_BOTTOM": (80, 88, 0), "R_EN_PULLDOWN": (45, 88, 0),
        "FB1": (74, 82, 0), "C_BOOST": (82, 82, 0),
        "C_ANALOG_HF": (88, 82, 0), "P6": (15, 52, 0),
        "Q1": (96, 80, 0), "D1": (116, 78, 0),
        "LDR_BBD": (106, 70, 0), "LDR_PH1": (116, 70, 0),
        "LDR_PH2": (126, 70, 0), "LDR_PH3": (106, 84, 0),
        "LDR_PH4": (126, 84, 0),
        "C_DEC1": (20, 42, 0), "C_DEC2": (50, 42, 0),
        "C_DEC3": (90, 42, 0), "C_DEC4": (20, 70, 0),
        "C_DEC5": (50, 70, 0), "C_DEC6": (85, 70, 0),
        "C_DEC7": (142, 38, 0),
    }

    missing_fixed = set(fixed) - set(components)
    if missing_fixed:
        raise RuntimeError(f"Missing required fixed components: {sorted(missing_fixed)}")

    for ref, (x, y, rotation) in fixed.items():
        add_fp(ref, x, y, rotation)

    # Four mating board-to-board connectors replace screw/standoff hardware.
    # J10 carries analog power, ground, audio and the keyboard discharge bus.
    # J11-J13 are deliberately unconnected 2-pin mechanical supports.
    socket4 = "Connector_PinSocket_2.54mm:PinSocket_1x04_P2.54mm_Vertical"
    socket2 = "Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical"
    interboard_nets = {
        "1": "+5V_A", "2": "AGND", "3": "AMP_OUT", "4": "KEY_DISCH",
    }
    for ref, fp_id, x, y, header_rotation in (
        ("J10", socket4, 12.0, 8.0, 90),
        ("J11", socket2, 144.5, 8.0, 0),
        ("J12", socket2, 12.0, 86.5, 90),
        ("J13", socket2, 144.5, 84.0, 0),
    ):
        fp = load_footprint(fp_id)
        fp.SetReference(ref)
        fp.SetValue("BOARD LINK SOCKET" if ref == "J10" else "MECHANICAL SOCKET")
        fp.Reference().SetLayer(pcbnew.F_Fab)
        fp.Value().SetLayer(pcbnew.F_Fab)

        # The keyboard header is mounted on the underside and mirrored.
        # Rotate the top-side socket 180 degrees relative to that header so
        # numbered pads occupy the same XY coordinates after the stack is
        # assembled. x/y are the actual pad-1 coordinates, not body centers.
        socket_rotation = (-header_rotation) % 360
        fp.SetOrientationDegrees(socket_rotation)
        # E-tec BE1-xxx-S131-55 elevated socket body is 13.59mm high;
        # scale the stock 8.5mm KiCad socket model to match the selected part.
        for model in fp.Models():
            scale = model.m_Scale
            model.m_Scale = pcbnew.VECTOR3D(scale.x, scale.y, scale.z * (13.59 / 8.5))
        fp.SetPosition(vec(x, y))
        bbox = fp.GetBoundingBox(False, False)
        box = (
            to_mm(bbox.GetLeft()), to_mm(bbox.GetTop()),
            to_mm(bbox.GetRight()), to_mm(bbox.GetBottom()),
        )
        if not inside_board(box):
            raise RuntimeError(f"{ref} socket placement outside board: {box}")
        for other_ref, other_box in occupied:
            if overlaps(box, other_box):
                raise RuntimeError(f"Footprint overlap: {ref} with {other_ref} at {(x, y)}")
        occupied.append((ref, box))
        board.Add(fp)
        for pad in fp.Pads():
            net_name = interboard_nets.get(pad.GetNumber()) if ref == "J10" else None
            if net_name:
                pad.SetNetCode(add_net(net_name).GetNetCode())

    # Use the actual package geometry for every candidate; the 2.54mm grid
    # provides enough placement choices for through-hole pads without guessing
    # the footprint origin or body dimensions.
    candidates = [
        (x, y)
        for y in [7.62 + 2.54 * i for i in range(31)]
        for x in [7.62 + 2.54 * j for j in range(55)]
    ]
    remaining = [r for r in components if r not in footprints]
    remaining.sort(key=lambda r: (
        0 if components[r]["footprint"].startswith("Capacitor_THT:CP_Radial") else 1,
        r,
    ))

    for ref in remaining:
        fp_id = components[ref]["footprint"]
        target_x, target_y = passive_group(ref)
        choices = []
        for x, y in candidates:
            for rotation in (0, 90):
                bounds = relative_bounds(fp_id, rotation, bounds_cache)
                box, _ = box_at_center(bounds, x, y)
                if not inside_board(box):
                    continue
                if any(overlaps(box, other_box) for _, other_box in occupied):
                    continue
                score = (x - target_x) ** 2 + (y - target_y) ** 2 + (0 if rotation == 0 else 1.5)
                choices.append((score, x, y, rotation))
        if not choices:
            raise RuntimeError(f"No collision-free placement found for {ref} ({fp_id})")
        _, x, y, rotation = min(choices)
        add_fp(ref, x, y, rotation)

    for ref, fp in footprints.items():
        for pad in fp.Pads():
            expected = pin_nets.get((ref, pad.GetNumber()))
            if expected and pad.GetNetCode() == 0:
                raise RuntimeError(f"Failed to assign net {expected} to {ref}.{pad.GetNumber()}")

    pcbnew.SaveBoard(str(OUT), board)
    if not hasattr(pcbnew, "ExportSpecctraDSN"):
        raise RuntimeError("This KiCad pcbnew build lacks ExportSpecctraDSN")
    result = pcbnew.ExportSpecctraDSN(board, str(DSN_OUT))
    if result is False:
        raise RuntimeError("KiCad failed to export main-board Specctra DSN")

    print(f"Generated {OUT}")
    print(f"Exported {DSN_OUT}")
    print(f"Main-board footprints: {len(footprints)}; nets: {len(nets)}")
    print("Keyboard daughterboard-only components (TPxx, RKEYxx, J4/J5) excluded.")
    print("Four corner sockets installed; J10 carries +5V_A, AGND, AMP_OUT and KEY_DISCH.")


if __name__ == "__main__":
    main()
