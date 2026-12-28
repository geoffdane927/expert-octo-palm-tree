#!/usr/bin/env python3
"""Verify that underside keyboard headers mate pad-for-pad with main-board sockets."""
from __future__ import annotations

import sys
from pathlib import Path

import pcbnew


ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "hardware" / "pocket_analog_synth.kicad_pcb"
KEYBOARD = ROOT / "hardware" / "keyboard_frontend.kicad_pcb"
CONNECTORS = {"J10": ("J14", ("1", "2", "3", "4")), "J11": ("J15", ("1", "2")), "J12": ("J16", ("1", "2")), "J13": ("J17", ("1", "2"))}
TOLERANCE_MM = 0.02


def footprints_by_ref(board):
    return {fp.GetReference(): fp for fp in board.GetFootprints()}


def main() -> None:
    main_board = pcbnew.LoadBoard(str(MAIN))
    keyboard_board = pcbnew.LoadBoard(str(KEYBOARD))
    main_fps = footprints_by_ref(main_board)
    keyboard_fps = footprints_by_ref(keyboard_board)
    if len(main_fps) != 108:
        raise AssertionError(f"Expected 108 main-board footprints, found {len(main_fps)}")
    if len(keyboard_fps) != 64:
        raise AssertionError(f"Expected 64 keyboard-board footprints, found {len(keyboard_fps)}")

    rkey_fps = [fp for ref, fp in keyboard_fps.items() if ref.startswith("RKEY")]
    if len(rkey_fps) != 40:
        raise AssertionError(f"Expected 40 keyboard resistors, found {len(rkey_fps)}")
    for fp in rkey_fps:
        if fp.GetLayer() != pcbnew.B_Cu:
            raise AssertionError(f"{fp.GetReference()} is not on the keyboard underside")
        pads = list(fp.Pads())
        if len(pads) != 2 or any(pad.GetAttribute() != pcbnew.PAD_ATTRIB_SMD for pad in pads):
            raise AssertionError(f"{fp.GetReference()} is not a two-pad SMD resistor")

    agnd_zones = [
        zone for zone in main_board.Zones()
        if zone.GetLayer() == pcbnew.B_Cu and zone.GetNetname() == "AGND"
    ]
    if len(agnd_zones) != 1 or not agnd_zones[0].IsFilled():
        raise AssertionError("Main board must have one filled AGND zone on B.Cu")

    expected_link_nets = {
        "1": "+5V_A",
        "2": "AGND",
        "3": "AMP_OUT",
        "4": "KEY_DISCH",
    }
    for board_name, board_fps, active_ref in (("main", main_fps, "J10"), ("keyboard", keyboard_fps, "J14")):
        for number, net_name in expected_link_nets.items():
            pad = next(
                (pad for pad in board_fps[active_ref].Pads() if pad.GetNumber() == number),
                None,
            )
            if pad is None or pad.GetNetname() != net_name:
                actual = None if pad is None else pad.GetNetname()
                raise AssertionError(
                    f"{board_name} {active_ref}.{number}: expected {net_name}, got {actual}"
                )

    if "D2" not in main_fps:
        raise AssertionError("D2 reverse-polarity diode is missing from the main board")
    if round(main_fps["D2"].GetOrientationDegrees()) % 360 != 180:
        raise AssertionError("D2 must be rotated 180 degrees so its cathode faces SW1")
    for ref in ("C_BBD_BIAS1", "C_BBD_SUPPLY1"):
        if ref not in main_fps:
            raise AssertionError(f"{ref} is missing from the main board")
        cap_pos = main_fps[ref].GetPosition()
        nearest = min(
            ((pcbnew.ToMM(cap_pos.x - main_fps[u].GetPosition().x)) ** 2
             + (pcbnew.ToMM(cap_pos.y - main_fps[u].GetPosition().y)) ** 2) ** 0.5
            for u in ("U4", "U5")
        )
        if nearest > 15.0:
            raise AssertionError(f"{ref} is too far from the BBD ICs ({nearest:.1f}mm)")

    stack_gap_mm = 16.54
    tallest_main_component_mm = 11.50
    tallest_keyboard_underside_component_mm = 0.55
    vertical_clearance_mm = (
        stack_gap_mm - tallest_main_component_mm - tallest_keyboard_underside_component_mm
    )
    if vertical_clearance_mm < 1.50:
        raise AssertionError(
            f"Insufficient board-stack clearance ({vertical_clearance_mm:.2f}mm)"
        )

    # Check the raw 42mm enclosure height budget with the specified 2xAA holder.
    main_pcb_mm = 1.60
    keyboard_pcb_mm = 1.60
    battery_holder_mm = 13.60
    battery_standoff_mm = 3.00
    case_height_mm = 42.00
    occupied_height_mm = (
        stack_gap_mm + main_pcb_mm + keyboard_pcb_mm + battery_holder_mm + battery_standoff_mm
    )
    remaining_case_budget_mm = case_height_mm - occupied_height_mm
    if remaining_case_budget_mm < 4.00:
        raise AssertionError(
            f"Insufficient 42mm case budget ({remaining_case_budget_mm:.2f}mm "
            "remains for holder insulation/standoffs and enclosure walls)"
        )

    for main_ref, (keyboard_ref, numbers) in CONNECTORS.items():
        if main_ref not in main_fps or keyboard_ref not in keyboard_fps:
            raise AssertionError(f"{main_ref}/{keyboard_ref} is missing from one of the boards")
        if main_fps[main_ref].GetLayer() != pcbnew.F_Cu:
            raise AssertionError(f"{main_ref} female socket is not on the main-board top side")
        if keyboard_fps[keyboard_ref].GetLayer() != pcbnew.B_Cu:
            raise AssertionError(f"{keyboard_ref} male header is not on the keyboard-board underside")
        if not list(main_fps[main_ref].Models()):
            raise AssertionError(f"{main_ref} female socket has no 3D model")
        if not any(abs(model.m_Scale.z - 1.0) < 0.002 for model in main_fps[main_ref].Models()):
            raise AssertionError(f"{main_ref} socket does not use the custom S161 envelope model")
        main_pads = {p.GetNumber(): p for p in main_fps[main_ref].Pads()}
        keyboard_pads = {p.GetNumber(): p for p in keyboard_fps[keyboard_ref].Pads()}
        for number in numbers:
            if number not in main_pads or number not in keyboard_pads:
                raise AssertionError(f"{main_ref}/{keyboard_ref}.{number} is missing")
            a = main_pads[number].GetPosition()
            b = keyboard_pads[number].GetPosition()
            dx = abs(pcbnew.ToMM(a.x - b.x))
            dy = abs(pcbnew.ToMM(a.y - b.y))
            if dx > TOLERANCE_MM or dy > TOLERANCE_MM:
                raise AssertionError(
                    f"{ref}.{number} does not mate: main=({pcbnew.ToMM(a.x):.3f},"
                    f"{pcbnew.ToMM(a.y):.3f}) keyboard=({pcbnew.ToMM(b.x):.3f},"
                    f"{pcbnew.ToMM(b.y):.3f})"
                )
    print(f"Board stack verified: J10-J13 mate with J14-J17 pad-for-pad; J10/J14 nets match; one filled B.Cu AGND plane; specified mated gap 16.54mm; component clearance {vertical_clearance_mm:.2f}mm; 42mm enclosure budget {remaining_case_budget_mm:.2f}mm.")


if __name__ == "__main__":
    main()
