#!/usr/bin/env python3
"""Build the 20-note stylus keyboard board and export it for FreeRouting.

The daughterboard is deliberately left unrouted here. FreeRouting routes the
actual schematic nets in CI; KiCad DRC then verifies the imported result.
"""
from __future__ import annotations

import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pcbnew

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware"
OUT = HW / "keyboard_frontend.kicad_pcb"
DSN_OUT = Path("/tmp/keyboard_frontend.dsn")
FP_ROOT = Path("/usr/share/kicad/footprints")
TOUCH_LIB = HW / "Synth.pretty"
KEY_LIB = HW / "Synth.pretty"
HEADER_LIB = FP_ROOT / "Connector_PinHeader_2.54mm.pretty"
RES_LIB = FP_ROOT / "Resistor_SMD.pretty"
RES_FP = "R_0805_2012Metric"


def mm(value: float) -> int:
    return pcbnew.FromMM(float(value))


def vec(x: float, y: float):
    return pcbnew.VECTOR2I(mm(x), mm(y))


def net_for(board, nets, name):
    if name not in nets:
        net = pcbnew.NETINFO_ITEM(board, name)
        board.Add(net)
        nets[name] = net
    return nets[name]


def load_fp(lib: Path, name: str):
    fp = pcbnew.FootprintLoad(str(lib), name)
    if fp is None:
        raise RuntimeError(f"Cannot load footprint {lib}/{name}")
    return fp


def add_edge(board, a, b):
    shape = pcbnew.PCB_SHAPE(board)
    shape.SetShape(pcbnew.SHAPE_T_SEGMENT)
    shape.SetStart(vec(*a))
    shape.SetEnd(vec(*b))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(mm(0.05))
    board.Add(shape)


def assign_pad_nets(board, fp, ref, pin_nets, nets):
    for pad in fp.Pads():
        name = pin_nets.get((ref, pad.GetNumber()))
        if name:
            pad.SetNetCode(net_for(board, nets, name).GetNetCode())


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: build_keyboard_pcb.py <KiCad XML netlist>")
    netlist_path = Path(sys.argv[1])
    root = ET.parse(netlist_path).getroot()

    pin_nets = {}
    for net in root.findall("./nets/net"):
        name = net.attrib["name"]
        for node in net.findall("node"):
            pin_nets[(node.attrib["ref"], node.attrib["pin"])] = name

    values_path = HW / "keyboard_values.csv"
    with values_path.open(newline="", encoding="utf-8") as stream:
        values = list(csv.DictReader(stream))
    if len(values) != 20:
        raise RuntimeError(f"Expected 20 keyboard rows, found {len(values)}")

    board = pcbnew.BOARD()
    board.SetCopperLayerCount(2)
    board.GetDesignSettings().SetBoardThickness(mm(1.6))
    nets = {}

    # 151 x 92 mm board leaves 2 mm clearance inside the 155 x 96 mm case.
    corners = [(0, 0), (151, 0), (151, 92), (0, 92), (0, 0)]
    for a, b in zip(corners, corners[1:]):
        add_edge(board, a, b)

    # The four corner pin headers mate directly with sockets on the main PCB.
    # J10 carries +5V_A, AGND, audio out and KEY_DISCH; J11-J13 are
    # intentionally unconnected mechanical supports. Headers are fitted on
    # the rear face so the 20 exposed touch pads remain unobstructed.
    # Two rows of ten large, exposed stylus pads. Precision resistors sit on
    # the rear face so the front remains a clean, playable touch surface.
    for i, row in enumerate(values, start=1):
        col = (i - 1) % 10
        group = (i - 1) // 10
        x = 20 + 12.5 * col
        pad_y = 10 if group == 0 else 25
        r1_y, r2_y = ((44, 56) if group == 0 else (68, 77))

        tp_ref = f"TP{i:02d}"
        tp = load_fp(TOUCH_LIB, "TouchPad")
        tp.SetFPIDAsString("Synth:TouchPad")
        tp.SetReference(tp_ref)
        tp.SetValue(row["note"])
        tp.SetPosition(vec(x, pad_y))
        board.Add(tp)
        assign_pad_nets(board, tp, tp_ref, pin_nets, nets)

        for suffix, cy in (("A", r1_y), ("B", r2_y)):
            ref = f"RKEY{i:02d}{suffix}1"
            resistor = load_fp(RES_LIB, RES_FP)
            resistor.SetFPIDAsString(f"Resistor_SMD:{RES_FP}")
            resistor.SetReference(ref)
            resistor.SetValue(row["r1_ohms"] if suffix == "A" else row["r2_ohms"])
            # 0805 origin is centered between pads. Keep the resistor body
            # centered at the former DIN0204 body position and mount it on
            # the underside to reduce the inter-board clearance requirement.
            resistor.SetPosition(vec(x + 3.81, cy))
            resistor.SetOrientationDegrees(0)
            board.Add(resistor)
            resistor.Flip(resistor.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
            assign_pad_nets(board, resistor, ref, pin_nets, nets)

    # Matching male headers. Flip them to the underside to mate with the
    # female sockets on the main board while leaving the touch surface clear.
    interboard_nets = {
        "1": "+5V_A", "2": "AGND", "3": "AMP_OUT", "4": "KEY_DISCH",
    }
    for ref, fp_name, x, y, rotation in (
        ("J10", "PinHeader_1x04_P2.54mm_Vertical", 12.0, 8.0, 90),
        ("J11", "PinHeader_1x02_P2.54mm_Vertical", 144.5, 8.0, 0),
        ("J12", "PinHeader_1x02_P2.54mm_Vertical", 12.0, 86.5, 90),
        ("J13", "PinHeader_1x02_P2.54mm_Vertical", 144.5, 84.0, 0),
    ):
        header = load_fp(HEADER_LIB, fp_name)
        header.SetFPIDAsString(f"Connector_PinHeader_2.54mm:{fp_name}")
        header.SetReference(ref)
        header.SetValue("BOARD LINK HEADER" if ref == "J10" else "MECHANICAL HEADER")
        header.SetPosition(vec(x, y))
        header.SetOrientationDegrees(rotation)
        # Add the footprint to the board before flipping it. pcbnew's Flip()
        # can segfault on a detached footprint in KiCad 9's SWIG bindings.
        board.Add(header)
        header.Flip(header.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
        for pad in header.Pads():
            net_name = interboard_nets.get(pad.GetNumber()) if ref == "J10" else None
            if net_name:
                pad.SetNetCode(net_for(board, nets, net_name).GetNetCode())

    pcbnew.SaveBoard(str(OUT), board)
    if not hasattr(pcbnew, "ExportSpecctraDSN"):
        raise RuntimeError("This KiCad pcbnew build lacks ExportSpecctraDSN")
    result = pcbnew.ExportSpecctraDSN(board, str(DSN_OUT))
    if result is False:
        raise RuntimeError("KiCad failed to export keyboard Specctra DSN")

    print(f"Generated {OUT}")
    print(f"Exported {DSN_OUT}")
    print(f"Footprints: {len(list(board.GetFootprints()))}; nets: {len(nets)}")
    print("20 exposed stylus pads, 40 precision resistors and four rear-side corner pin headers.")
    print("J10 carries +5V_A, AGND, AMP_OUT and KEY_DISCH; J11-J13 are mechanical.")


if __name__ == "__main__":
    main()
