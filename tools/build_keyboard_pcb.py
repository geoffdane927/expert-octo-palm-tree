#!/usr/bin/env python3
"""Generate the routed keyboard daughterboard from the KiCad schematic netlist.

Run with the system Python that has pcbnew installed:
  /usr/bin/python3 tools/build_keyboard_pcb.py /tmp/pocket_synth.net
"""
from __future__ import annotations

import csv
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pcbnew

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware"
OUT = HW / "keyboard_frontend.kicad_pcb"
TOUCH_LIB = HW / "Synth.pretty"
RES_LIB = Path(os.environ.get("KICAD9_FOOTPRINT_DIR", "/usr/share/kicad/footprints")) / "Resistor_THT.pretty"
KEY_LIB = TOUCH_LIB
RES_FP = "R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal"
TRACK_W = pcbnew.FromMM(0.30)
VIA_D = pcbnew.FromMM(0.80)
VIA_DRILL = pcbnew.FromMM(0.40)

def mm(v: float) -> int:
    return pcbnew.FromMM(float(v))

def vec(x: float, y: float):
    return pcbnew.VECTOR2I(mm(x), mm(y))

def net_for(board, nets, name):
    if name not in nets:
        n = pcbnew.NETINFO_ITEM(board, name)
        board.Add(n)
        nets[name] = n
    return nets[name]

def load_fp(lib: Path, name: str):
    fp = pcbnew.FootprintLoad(str(lib), name)
    if fp is None:
        raise RuntimeError(f"Cannot load footprint {lib}/{name}")
    return fp

def pad(fp, number: str):
    for p in fp.Pads():
        if p.GetNumber() == str(number):
            return p
    raise RuntimeError(f"{fp.GetReference()}: missing pad {number}")

def xy(p):
    pos = p.GetPosition()
    return pcbnew.ToMM(pos.x), pcbnew.ToMM(pos.y)

def assign_pad_nets(board, fp, ref, pin_nets, nets):
    for p in fp.Pads():
        name = pin_nets.get((ref, p.GetNumber()))
        if name:
            p.SetNetCode(net_for(board, nets, name).GetNetCode())

def add_track(board, net, layer, points):
    pts = [(float(x), float(y)) for x, y in points]
    for a, b in zip(pts, pts[1:]):
        if abs(a[0]-b[0]) < 0.001 and abs(a[1]-b[1]) < 0.001:
            continue
        t = pcbnew.PCB_TRACK(board)
        t.SetStart(vec(*a))
        t.SetEnd(vec(*b))
        t.SetWidth(TRACK_W)
        t.SetLayer(layer)
        t.SetNetCode(net.GetNetCode())
        board.Add(t)

def add_via(board, net, x, y):
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(vec(x, y))
    v.SetWidth(VIA_D)
    v.SetDrill(VIA_DRILL)
    v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
    v.SetNetCode(net.GetNetCode())
    board.Add(v)

def add_edge(board, a, b):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(vec(*a))
    s.SetEnd(vec(*b))
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(pcbnew.FromMM(0.05))
    board.Add(s)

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

    values = list(csv.DictReader((HW / "keyboard_values.csv").open(newline="", encoding="utf-8")))
    if len(values) != 20:
        raise RuntimeError(f"Expected 20 keyboard rows, found {len(values)}")

    board = pcbnew.BOARD()
    board.GetDesignSettings().SetBoardThickness(mm(1.6))
    nets = {}

    # Board outline: 151 x 92 mm, sized to fit inside the 155 x 96 x 35 mm enclosure.
    corners = [(0, 0), (151, 0), (151, 92), (0, 92), (0, 0)]
    for a, b in zip(corners, corners[1:]):
        add_edge(board, a, b)

    touch_fps = {}
    resistor_fps = {}
    keydisch_net = net_for(board, nets, "KEY_DISCH")

    # The two rows of touch pads and the two resistor pairs per key are placed
    # on opposite sides of the keyboard panel. Resistors are mounted on B.Cu.
    for i, row in enumerate(values, start=1):
        col = (i - 1) % 10
        group = (i - 1) // 10
        x = 12 + 14 * col
        pad_y = 10 if group == 0 else 25
        r1_y, r2_y = ((40, 52) if group == 0 else (68, 80))

        tp_ref = f"TP{i:02d}"
        tp = load_fp(TOUCH_LIB, "TouchPad")
        tp.SetFPIDAsString("Synth:TouchPad")
        tp.SetReference(tp_ref)
        tp.SetValue(row["note"])
        tp.SetPosition(vec(x, pad_y))
        board.Add(tp)
        assign_pad_nets(board, tp, tp_ref, pin_nets, nets)
        touch_fps[i] = tp

        pair = []
        for suffix, cy in (("A", r1_y), ("B", r2_y)):
            ref = f"RKEY{i:02d}{suffix}"
            r = load_fp(RES_LIB, RES_FP)
            r.SetFPIDAsString(f"Resistor_THT:{RES_FP}")
            r.SetReference(ref)
            r.SetValue(row["r1_ohms"] if suffix == "A" else row["r2_ohms"])
            r.SetPosition(vec(x, cy))
            r.SetOrientationDegrees(90)
            # Put the resistor bodies on the rear of the keyboard board.
            r.SetLayer(pcbnew.B_Cu)
            r.Reference().SetLayer(pcbnew.B_SilkS)
            r.Value().SetLayer(pcbnew.B_Fab)
            p1, p2 = pad(r, "1"), pad(r, "2")
            if xy(p1)[1] > xy(p2)[1]:
                r.SetOrientationDegrees(270)
                p1, p2 = pad(r, "1"), pad(r, "2")
            board.Add(r)
            assign_pad_nets(board, r, ref, pin_nets, nets)
            pair.append(r)
        resistor_fps[i] = pair

    # One-wire output from the keyboard board to the main board.
    j4 = load_fp(KEY_LIB, "KeyDisch")
    j4.SetFPIDAsString("Synth:KeyDisch")
    j4.SetReference("J4")
    j4.SetValue("KEY_DISCH")
    j4.SetPosition(vec(142, 88))
    board.Add(j4)
    assign_pad_nets(board, j4, "J4", pin_nets, nets)

    # Route each pad to its resistor network. Group 1 uses B.Cu from a via;
    # group 2 uses F.Cu, offset around the first group’s through-hole pads.
    for i, row in enumerate(values, start=1):
        col = (i - 1) % 10
        group = (i - 1) // 10
        x = 12 + 14 * col
        pad_y = 10 if group == 0 else 25
        r1, r2 = resistor_fps[i]
        tp = touch_fps[i]
        tp_pos = xy(pad(tp, "1"))
        r1p1 = xy(pad(r1, "1"))
        r1p2 = xy(pad(r1, "2"))
        r2p1 = xy(pad(r2, "1"))
        r2p2 = xy(pad(r2, "2"))
        pad_net = net_for(board, nets, f"KEY_PAD_{i}")
        topology = row["topology"].strip().lower()

        if group == 0:
            via_x, via_y = x - 3, pad_y + 7
            add_via(board, pad_net, via_x, via_y)
            add_track(board, pad_net, pcbnew.F_Cu, [tp_pos, (via_x, via_y)])
            add_track(board, pad_net, pcbnew.B_Cu, [(via_x, via_y), (via_x, r1p1[1]), r1p1])
        else:
            offset = x + 3
            add_track(board, pad_net, pcbnew.F_Cu, [tp_pos, (offset, pad_y), (offset, r1p1[1]), r1p1])

        if topology == "series":
            mid = net_for(board, nets, f"KEY_MID_{i}")
            add_track(board, mid, pcbnew.B_Cu, [r1p2, r2p1])
        elif topology == "parallel":
            if group == 0:
                add_track(board, pad_net, pcbnew.B_Cu,
                          [(x - 3, r1p1[1]), (x - 3, r2p1[1]), r2p1])
            else:
                add_track(board, pad_net, pcbnew.B_Cu,
                          [r1p1, (x - 3, r1p1[1]), (x - 3, r2p1[1]), r2p1])
            add_track(board, keydisch_net, pcbnew.B_Cu,
                      [r1p2, (x + 3, r1p2[1]), (x + 3, r2p2[1]), r2p2])
        else:
            raise RuntimeError(f"Unknown topology for note {row['note']}: {topology}")

        bus_y = 60 if group == 0 else 88
        add_track(board, keydisch_net, pcbnew.B_Cu, [r2p2, (x, bus_y)])

    # Common KEY_DISCH buses, joined at the right edge and brought to J4.
    add_track(board, keydisch_net, pcbnew.B_Cu, [(12, 60), (148, 60)])
    add_track(board, keydisch_net, pcbnew.B_Cu, [(12, 88), (148, 88)])
    add_track(board, keydisch_net, pcbnew.B_Cu, [(148, 60), (148, 88)])
    add_track(board, keydisch_net, pcbnew.B_Cu, [(148, 88), xy(pad(j4, "1"))])

    pcbnew.SaveBoard(str(OUT), board)
    print(f"Generated {OUT}")
    print(f"Footprints: {20 + 40 + 1}; nets: {len(nets)}")
    print("Keyboard topology: 20 exposed pads, 40 precision resistors, one KEY_DISCH output.")

if __name__ == "__main__":
    main()
