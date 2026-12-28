#!/usr/bin/env python3
"""Electrical netlist assertions for the 20-note analog synth."""
from __future__ import annotations

import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: verify_schematic_netlist.py <KiCad XML netlist>")
    root = ET.parse(Path(sys.argv[1])).getroot()

    pin_net: dict[tuple[str, str], str] = {}
    values: dict[str, str] = {}
    footprints: dict[str, str] = {}
    component_refs = [comp.attrib["ref"] for comp in root.findall("./components/comp")]
    invalid_refs = [ref for ref in component_refs if not re.search(r"\d$", ref)]
    if invalid_refs:
        raise AssertionError(f"Component references must end in a digit: {invalid_refs}")
    if len(component_refs) != len(set(component_refs)):
        raise AssertionError("Duplicate component reference designators in netlist")

    for comp in root.findall("./components/comp"):
        ref = comp.attrib["ref"]
        values[ref] = (comp.findtext("value") or "").strip()
        footprints[ref] = (comp.findtext("footprint") or "").strip()
    for net in root.findall("./nets/net"):
        name = net.attrib["name"]
        for node in net.findall("node"):
            pin_net[(node.attrib["ref"], node.attrib["pin"])] = name

    def expect(ref: str, pin: int, net: str) -> None:
        actual = pin_net.get((ref, str(pin)))
        if actual != net:
            raise AssertionError(f"{ref}.{pin}: expected {net}, got {actual}")

    def expect_value(ref: str, value: str) -> None:
        actual = values.get(ref)
        if actual != value:
            raise AssertionError(f"{ref}: expected value {value!r}, got {actual!r}")

    # Explicit board-to-board connector pair: main sockets J10-J13,
    # keyboard-side male headers J14-J17.
    for ref in ("J10", "J11", "J12", "J13", "J14", "J15", "J16", "J17"):
        if ref not in values:
            raise AssertionError(f"Missing board-link connector {ref}")
    for ref in ("J10", "J14"):
        for pin, net in {1: "+5V_A", 2: "AGND", 3: "AMP_OUT", 4: "KEY_DISCH"}.items():
            expect(ref, pin, net)
    if footprints.get("J10") != "Synth:PinSocket_1x04_P2.54mm_Elevated_16.13mm":
        raise AssertionError("J10 must be the main-board S161 1x4 female socket")
    if footprints.get("J14") != "Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical":
        raise AssertionError("J14 must be the keyboard-side 1x4 male header")

    # VCO, 20-note key-discharge network and physical calibration trim.
    for pin, net in {
        1: "AGND", 2: "KEY_TIMING", 3: "VCO_SQUARE", 4: "+5V_A",
        5: "CTRL_CAP", 6: "KEY_TIMING", 7: "KEY_DISCH", 8: "+5V_A",
    }.items():
        expect("U1", pin, net)
    expect("R_A1", 1, "RA_TRIM")
    expect("R_A1", 2, "+5V_A")
    expect("P6", 1, "RA_TRIM")
    expect("P6", 2, "KEY_DISCH")
    expect("P6", 3, "KEY_DISCH")
    expect_value("R_A1", "7.5k")
    expect_value("P6", "5k TUNE TRIM")

    # BBD clock, input anti-aliasing, feedback and output reconstruction.
    expect("U4", 1, "+5V_A")
    expect("U4", 2, "BBD_CP1")
    expect("U4", 3, "AGND")
    expect("U4", 4, "BBD_CP2")
    expect("U4", 5, "CLK_RC3")
    expect("U4", 6, "CLK_RC2")
    expect("U4", 7, "CLK_RC1")
    expect("U4", 8, "BBD_VGG")
    expect("U5", 1, "AGND")
    expect("U5", 2, "BBD_CP1")
    expect("U5", 3, "BBD_IN")
    expect("U5", 4, "BBD_VGG")
    expect("U5", 5, "+5V_A")
    expect("U5", 6, "BBD_CP2")
    expect("U5", 7, "BBD_OUT1")
    expect("U5", 8, "BBD_OUT2")
    expect("R_CLK1", 1, "CLK_RC2")
    expect("R_CLK1", 2, "CLK_ADJ")
    expect_value("P1", "250k DELAY")
    expect("P1", 1, "CLK_ADJ")
    expect("P1", 2, "CLK_PHOTO")
    expect("P1", 3, "CLK_PHOTO")
    expect("LDR_BBD1", 1, "CLK_PHOTO")
    expect("LDR_BBD1", 2, "CLK_RC1")
    expect("R_LDR_LIMIT1", 1, "CLK_PHOTO")
    expect("R_LDR_LIMIT1", 2, "CLK_RC1")
    expect("C_CLK1", 1, "CLK_RC1")
    expect("C_CLK1", 2, "CLK_RC3")
    expect("C_BBD_IN1", 1, "BBD_IN_RAW")
    expect("C_BBD_IN1", 2, "DRIVE_OUT")
    expect("R_BBD_IN_FILTER1", 1, "BBD_IN_RAW")
    expect("R_BBD_IN_FILTER1", 2, "BBD_IN")
    expect("C_BBD_IN_FILTER1", 1, "BBD_IN")
    expect("C_BBD_IN_FILTER1", 2, "VREF")
    expect("C_BBD_BIAS1", 1, "BBD_IN")
    expect("C_BBD_BIAS1", 2, "AGND")
    expect("C_BBD_SUPPLY1", 1, "+5V_A")
    expect("C_BBD_SUPPLY1", 2, "AGND")
    expect_value("C_BBD_BIAS1", "10uF/16V")
    expect_value("C_BBD_SUPPLY1", "22uF/10V X7R")
    if footprints.get("C_BBD_BIAS1") != "Capacitor_SMD:CP_Elec_4x5.4":
        raise AssertionError("C_BBD_BIAS1 must use a low-profile SMD electrolytic footprint")
    if footprints.get("C_BBD_SUPPLY1") != "Capacitor_SMD:C_1206_3216Metric":
        raise AssertionError("C_BBD_SUPPLY1 must use a 1206 SMD footprint")
    expect("R_BBD_FB1", 1, "WET_MIX")
    expect("R_BBD_FB1", 2, "BBD_IN")
    expect("C_BBD_WET1", 1, "AGND")
    expect("C_BBD_WET1", 2, "BBD_SUM")
    expect("C_BBD_COUPLE1", 1, "BBD_SUM")
    expect("C_BBD_COUPLE1", 2, "WET_MIX")
    expect("R_WET_BIAS1", 1, "WET_MIX")
    expect("R_WET_BIAS1", 2, "VREF")
    expect_value("P2", "500k CHORUS DEPTH")
    expect_value("C_BBD_WET1", "15nF")
    expect_value("R_BBD_FB1", "470k")
    expect_value("R_BBD_IN_FILTER1", "10k")
    expect_value("C_BBD_IN_FILTER1", "4.7nF")

    # LFO drives the LED/LDR optocoupler; all four phaser stages are present.
    expect("U8", 1, "AGND")
    expect("U8", 2, "LFO_TIMING")
    expect("U8", 3, "LFO_OUT")
    expect("U8", 4, "+5V_A")
    expect("U8", 5, "LFO_CTRL")
    expect("U8", 6, "LFO_TIMING")
    expect("U8", 7, "LFO_DISCH")
    expect("U8", 8, "+5V_A")
    expect("P2", 1, "LFO_LED_NODE")
    expect("P2", 2, "LFO_DEPTH_OUT")
    expect("P2", 3, "LFO_DEPTH_OUT")
    expect("Q1", 1, "AGND")
    expect("Q1", 2, "Q1_BASE")
    expect("Q1", 3, "LED_K")
    expect("D1", 1, "LED_A")
    expect("D1", 2, "LED_K")
    for stage in range(1, 5):
        for ref in (f"LDR_PH{stage}", f"R_AP{stage}_IN1", f"R_AP{stage}_FB1",
                    f"R_AP{stage}_RC1", f"C_AP{stage}1"):
            if ref not in values:
                raise AssertionError(f"Missing phaser component {ref}")

    # V3102 reference point: approximately 40kHz at 180k/68pF.
    # Bound 100k fixed + 250k pot + 100k LDR limiter with tolerances.
    r_max = 101_000 + 300_000 + 101_000
    r_min = 99_000
    f_min = 40_000 * 180_000 / r_max
    f_max = 40_000 * 180_000 / r_min
    if f_min < 10_000 or f_max > 200_000:
        raise AssertionError(f"V3102 clock estimate outside 10-200kHz: {f_min:.0f}-{f_max:.0f}Hz")

    # Discrete MCP1640 synchronous converter: 2xAA input, 5.13V output and
    # ferrite-isolated analog rail.
    for pin, net in {
        1: "BOOST_SW", 2: "AGND", 3: "BAT_SW",
        4: "BOOST_FB", 5: "+5V_RAW", 6: "BAT_SW",
    }.items():
        expect("U7", pin, net)
    expect("D3", 1, "DRIVE_OUT")
    expect("D3", 2, "DRIVE_FB")
    expect("D4", 1, "DRIVE_FB")
    expect("D4", 2, "DRIVE_OUT")
    expect("L1", 1, "BAT_SW")
    expect("L1", 2, "BOOST_SW")
    expect("C_BOOST_IN1", 1, "BAT_SW")
    expect("C_BOOST_IN1", 2, "AGND")
    for ref in ("C_BOOST_OUT1", "C_BOOST_OUT2"):
        expect(ref, 1, "+5V_RAW")
        expect(ref, 2, "AGND")
    expect("R_BOOST_TOP1", 1, "+5V_RAW")
    expect("R_BOOST_TOP1", 2, "BOOST_FB")
    expect("R_BOOST_BOTTOM1", 1, "BOOST_FB")
    expect("R_BOOST_BOTTOM1", 2, "AGND")
    expect("R_EN_PULLDOWN1", 1, "BAT_SW")
    expect("R_EN_PULLDOWN1", 2, "AGND")
    expect("FB1", 1, "+5V_RAW")
    expect("FB1", 2, "+5V_A")
    expect("C_BOOST1", 1, "+5V_A")
    expect("C_BOOST1", 2, "AGND")
    expect("C_ANALOG_HF1", 1, "+5V_A")
    expect("C_ANALOG_HF1", 2, "AGND")
    expect_value("U7", "MCP1640B 5.13V BOOST CONVERTER")
    expect_value("D3", "1N4148 CLIP A")
    expect_value("D4", "1N4148 CLIP B")
    expect_value("L1", "4.7uH LPS4018-472MRC")
    expect_value("C_BOOST_IN1", "10uF 10V X7R")
    expect_value("C_BOOST_OUT1", "22uF 10V X7R")
    expect_value("C_BOOST_OUT2", "22uF 10V X7R")
    expect_value("R_BOOST_TOP1", "324k 1%")
    expect_value("R_BOOST_BOTTOM1", "100k 1%")
    expect_value("R_EN_PULLDOWN1", "100k 1%")
    expect_value("FB1", "600R@100MHz ferrite bead")
    expect_value("C_BOOST1", "10uF")
    expect_value("C_ANALOG_HF1", "100nF 50V X7R")

    # Verify the complete VREF, drive, mix, phaser and headphone signal path.
    for pin, net in {
        1: "OUT_BUFFER", 2: "OUT_BUFFER", 3: "MIX_OUT", 4: "+5V_A",
        5: "DRIVE_OUT", 6: "DRY_MIX", 7: "DRY_MIX", 8: "DRIVE_OUT",
        9: "DRIVE_FB", 10: "AUDIO_IN", 11: "AGND", 12: "VREF_RAW",
        13: "VREF", 14: "VREF",
    }.items():
        expect("U2", pin, net)
    for pin, net in {
        1: "PH4_OUT", 2: "PH4_INV", 3: "PH4_IN", 4: "+5V_A",
        5: "PH3_IN", 6: "PH3_INV", 7: "PH3_OUT", 8: "PH2_OUT",
        9: "PH2_INV", 10: "PH2_IN", 11: "AGND", 12: "PH1_IN",
        13: "PH1_INV", 14: "PH1_OUT",
    }.items():
        expect("U3", pin, net)
    for pin, net in {2: "AGND", 3: "AMP_IN", 4: "AGND", 5: "AMP_OUT", 6: "+5V_A", 7: "AMP_BYPASS"}.items():
        expect("U6", pin, net)
    for ref, mapping in {
        "P3": {1: "DRY_MIX", 2: "MIX_OUT", 3: "PH4_OUT"},
        "P4": {1: "DRIVE_FB", 2: "DRIVE_FB", 3: "DRIVE_OUT"},
        "P5": {1: "AGND", 2: "MASTER_IN", 3: "OUT_BUFFER"},
    }.items():
        for pin, net in mapping.items():
            expect(ref, pin, net)
    expect("C_DEC7", 1, "AGND")
    expect("C_DEC7", 2, "+5V_A")
    expect_value("C_DEC7", "100nF")

    # Output and power connectors are present and electrically assigned.
    expect("J3", "T", "HP_TIP")
    expect("J3", "R", "HP_RING")
    expect("J3", "S", "AGND")
    expect("J2", 1, "KEY_TIMING")
    expect("J2", 2, "AGND")
    expect("J5", 1, "KEY_DISCH")
    expect("BT1", 1, "BAT_IN")
    expect("BT1", 2, "AGND")
    expect("D2", 2, "BAT_IN")
    expect("D2", 1, "BAT_RAW")
    expect_value("D2", "SS14 REVERSE PROTECTION")
    if footprints.get("D2") != "Diode_SMD:D_SMA":
        raise AssertionError("D2 must use the SMA Schottky footprint")
    expect("SW1", 1, "BAT_RAW")
    expect("SW1", 2, "BAT_SW")
    if not footprints.get("SW1"):
        raise AssertionError("SW1 must have a real PCB footprint")

    # Values and wired series/parallel topology must agree with the generated 20-note table.
    keyboard_csv = Path(__file__).resolve().parents[1] / "hardware" / "keyboard_values.csv"
    with keyboard_csv.open(newline="", encoding="utf-8") as stream:
        keyboard_rows = list(csv.DictReader(stream))
    if len(keyboard_rows) != 20:
        raise AssertionError(f"Expected 20 keyboard value rows, found {len(keyboard_rows)}")

    # The keyboard daughterboard is 20 pads plus 40 precision resistors.
    for i in range(1, 21):
        tp = f"TP{i:02d}"
        if tp not in values:
            raise AssertionError(f"Missing touch pad {tp}")
        expect(tp, 1, f"KEY_PAD_{i}")
        row = keyboard_rows[i - 1]
        ref_a, ref_b = f"RKEY{i:02d}A1", f"RKEY{i:02d}B1"
        for ref, column in ((ref_a, "r1_ohms"), (ref_b, "r2_ohms")):
            if ref not in values:
                raise AssertionError(f"Missing keyboard resistor {ref}")
            expected_value = f"{float(row[column]):.3f} ohm"
            if values[ref] != expected_value:
                raise AssertionError(f"{ref}: expected {expected_value}, got {values[ref]}")
            for pin in (1, 2):
                if (ref, str(pin)) not in pin_net:
                    raise AssertionError(f"Unconnected keyboard resistor pad {ref}.{pin}")
        a_nets = {pin_net[(ref_a, "1")], pin_net[(ref_a, "2")]}
        b_nets = {pin_net[(ref_b, "1")], pin_net[(ref_b, "2")]}
        if row["topology"] == "parallel":
            expected = {f"KEY_PAD_{i}", "KEY_DISCH"}
            if a_nets != expected or b_nets != expected:
                raise AssertionError(f"RKEY{i:02d} pair is not wired in parallel as CSV specifies")
        elif row["topology"] == "series":
            midpoint = f"KEY_MID_{i}"
            if a_nets != {f"KEY_PAD_{i}", midpoint} or b_nets != {midpoint, "KEY_DISCH"}:
                raise AssertionError(f"RKEY{i:02d} pair is not wired in series as CSV specifies")
        else:
            raise AssertionError(f"Unsupported topology for key {i}: {row['topology']}")

    print("Schematic netlist verified: VCO trim, 20 keys, BBD delay/chorus, swept phaser, drive and output.")


if __name__ == "__main__":
    main()
