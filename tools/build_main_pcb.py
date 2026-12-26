#!/usr/bin/env python3
"""Generate the routed analog-synth main PCB from the KiCad schematic netlist.

All main-board components are placed on F.Cu. The separate stylus keyboard
daughterboard owns TPxx, RKEYxx and J4; J5 is the matching KEY_DISCH pad.
The script exports an unrouted DSN for FreeRouting, then CI imports the SES
and requires a clean KiCad DRC report.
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


def mm(value: float) -> int:
    return pcbnew.FromMM(float(value))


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


def size_for(footprint_id: str) -> tuple[float, float]:
    if footprint_id == "Package_TO_SOT_SMD:SOT-563":
        return 3.0, 2.5
    if footprint_id == "Inductor_SMD:L_Coilcraft_XxL4030":
        return 5.0, 5.0
    if footprint_id == "Inductor_SMD:L_0805_2012Metric":
        return 2.2, 1.5
    if footprint_id == "Capacitor_SMD:C_1206_3216Metric":
        return 3.2, 1.8
    if footprint_id == "Capacitor_SMD:C_0603_1608Metric":
        return 1.8, 1.0
    if footprint_id == "Resistor_SMD:R_0603_1608Metric":
        return 1.8, 1.0
    if footprint_id.startswith("Package_DIP:DIP-14"):
        return 10.5, 20.5
    if footprint_id.startswith("Package_DIP:DIP-8"):
        return 10.5, 11.5
    if footprint_id.startswith("Resistor_THT:"):
        return 11.5, 3.5
    if footprint_id.startswith("Capacitor_THT:CP_Radial_D8"):
        return 10.0, 12.0
    if footprint_id.startswith("Capacitor_THT:CP_Radial_D6.3"):
        return 8.0, 9.5
    if footprint_id.startswith("Capacitor_THT:CP_Radial"):
        return 7.0, 8.0
    if footprint_id.startswith("Capacitor_THT:C_Disc"):
        return 6.0, 6.0
    if footprint_id.startswith("Connector_Audio:"):
        return 16.0, 12.0
    if footprint_id.startswith("Potentiometer_THT:"):
        return 10.0, 6.5
    if footprint_id.startswith("Connector_PinHeader_2.54mm:PinHeader_1x04"):
        return 3.5, 12.0
    if footprint_id.startswith("Connector_PinHeader_2.54mm:PinHeader_1x03"):
        return 3.5, 8.0
    if footprint_id.startswith("Connector_PinHeader_2.54mm:PinHeader_1x02"):
        return 3.5, 5.5
    if footprint_id == "Synth:KeyDisch":
        return 4.0, 4.0
    if footprint_id == "Synth:Photoresistor_5mm":
        return 6.0, 6.0
    if footprint_id == "Synth:LED_D5mm":
        return 6.0, 6.0
    if footprint_id == "Synth:TO92_Inline":
        return 6.0, 7.0
    raise RuntimeError(f"No placement envelope defined for {footprint_id}")


def is_keyboard_component(ref: str) -> bool:
    return ref == "J4" or ref.startswith("TP") or ref.startswith("RKEY")


def passive_group(ref: str) -> tuple[float, float]:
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


def make_box(x, y, w, h):
    return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)


def place_component(fp, ref, footprint_id, x, y, rotation, occupied):
    w, h = size_for(footprint_id)
    if rotation % 180:
        w, h = h, w
    box = make_box(x, y, w, h)
    if box[0] < 2.5 or box[1] < 2.5 or box[2] > BOARD_W - 2.5 or box[3] > BOARD_H - 2.5:
        raise RuntimeError(f"{ref} placement outside board: {box}")
    for other_ref, other_box in occupied:
        if overlaps(box, other_box):
            raise RuntimeError(f"Footprint overlap: {ref} with {other_ref} at {(x, y)}")
    fp.SetPosition(vec(x, y))
    fp.SetOrientationDegrees(rotation)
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
        place_component(fp, ref, fp_id, x, y, rotation, occupied)
        board.Add(fp)
        footprints[ref] = fp
        for pad in fp.Pads():
            net_name = pin_nets.get((ref, pad.GetNumber()))
            if net_name:
                pad.SetNetCode(add_net(net_name).GetNetCode())
        return fp

    fixed = {
        # Core ICs
        "U1": (30, 30, 0), "U2": (60, 30, 0), "U3": (100, 30, 0),
        "U4": (30, 58, 0), "U5": (60, 58, 0), "U6": (110, 58, 0),
        "U8": (135, 30, 0),
        # Panel and external connectors
        "P1": (20, 8, 0), "P2": (45, 8, 0), "P3": (70, 8, 0),
        "P4": (95, 8, 0), "P5": (120, 8, 0),
        "J2": (8, 18, 0), "J3": (142, 15, 180),
        "BT1": (10, 82, 0), "SW1": (30, 82, 0), "U7": (50, 82, 0), "L1": (56, 82, 0),
        "C_BOOST_IN": (45, 82, 0), "C_BOOST_OUT1": (62, 82, 0),
        "C_BOOST_OUT2": (68, 82, 0), "R_BOOST_TOP": (74, 88, 0),
        "R_BOOST_BOTTOM": (80, 88, 0), "R_EN_PULLDOWN": (45, 88, 0),
        "FB1": (74, 82, 0), "C_ANALOG_BULK": (82, 82, 0),
        "C_ANALOG_HF": (88, 82, 0),
        "P6": (15, 52, 0), "J5": (142, 88, 0),
        # Light-coupled LFO depth network
        "Q1": (96, 80, 0), "D1": (116, 78, 0),
        "LDR_BBD": (109, 71, 0), "LDR_PH1": (116, 71, 0),
        "LDR_PH2": (123, 71, 0), "LDR_PH3": (109, 85, 0),
        "LDR_PH4": (123, 85, 0),
        # Local supply decoupling at each IC
        "C_DEC1": (20, 42, 0), "C_DEC2": (50, 42, 0),
        "C_DEC3": (90, 42, 0), "C_DEC4": (20, 70, 0),
        "C_DEC5": (50, 70, 0), "C_DEC6": (100, 70, 0),
    }

    missing_fixed = set(fixed) - set(components)
    if missing_fixed:
        raise RuntimeError(f"Missing required fixed components: {sorted(missing_fixed)}")

    for ref, (x, y, rotation) in fixed.items():
        add_fp(ref, x, y, rotation)

    # Place the remaining passives close to their functional blocks using a
    # collision-checked grid. Each candidate is tested at 0 and 90 degrees.
    candidates = [
        (x, y)
        for y in [17.78 + 5.08 * i for i in range(15)]
        for x in [10.16 + 5.08 * j for j in range(27)]
    ]
    remaining = [r for r in components if r not in footprints]
    remaining.sort(key=lambda r: (0 if components[r]["footprint"].startswith("Capacitor_THT:CP_Radial") else 1, r))

    for ref in remaining:
        fp_id = components[ref]["footprint"]
        target_x, target_y = passive_group(ref)
        w, h = size_for(fp_id)
        choices = []
        for x, y in candidates:
            for rotation in (0, 90):
                rw, rh = (h, w) if rotation else (w, h)
                box = make_box(x, y, rw, rh)
                if box[0] < 2.5 or box[1] < 2.5 or box[2] > BOARD_W - 2.5 or box[3] > BOARD_H - 2.5:
                    continue
                if any(overlaps(box, other_box) for _, other_box in occupied):
                    continue
                score = (x - target_x) ** 2 + (y - target_y) ** 2 + (0 if rotation == 0 else 1.5)
                choices.append((score, x, y, rotation))
        if not choices:
            raise RuntimeError(f"No collision-free placement found for {ref} ({fp_id})")
        _, x, y, rotation = min(choices)
        add_fp(ref, x, y, rotation)

    # Ensure every schematic pad that has a net is represented on the PCB.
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
    print("Keyboard daughterboard-only components (TPxx, RKEYxx, J4) excluded.")


if __name__ == "__main__":
    main()
