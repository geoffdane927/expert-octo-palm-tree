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

    components = {comp.attrib["ref"]: {"value": (comp.findtext("value") or "").strip(), "footprint": (comp.findtext("footprint") or "").strip()} for comp in root.findall("./components/comp")}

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

    # Keyboard-side male headers are explicit schematic components J14-J17.
    # Their pin nets and footprints come from the same netlist as the main PCB.
    for ref, x, y, rotation in (
        ("J14", 12.0, 8.0, 90),
        ("J15", 144.5, 8.0, 0),
        ("J16", 12.0, 86.5, 90),
        ("J17", 144.5, 84.0, 0),
    ):
        data = components[ref]
        lib_name, fp_name = data["footprint"].split(":", 1)
        header_lib = FP_ROOT / f"{lib_name}.pretty"
        header = load_fp(header_lib, fp_name)
        header.SetFPIDAsString(data["footprint"])
        header.SetReference(ref)
        header.SetValue(data["value"])
        header.SetPosition(vec(x, y))
        header.SetOrientationDegrees(rotation)
        board.Add(header)
        header.Flip(header.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
        assign_pad_nets(board, header, ref, pin_nets, nets)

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
    print("J14 carries +5V_A, AGND, AMP_OUT and KEY_DISCH; J15-J17 are mechanical.")


if __name__ == "__main__":
    main()
