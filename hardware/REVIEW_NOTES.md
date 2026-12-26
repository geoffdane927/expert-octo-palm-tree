# Independent design review — 2026-12-26

## Repository state inspected

The current main branch contains a native KiCad schematic draft and a generated keyboard daughterboard workflow. The latest GitHub Actions run (run 82, commit 03048ff5c231c4e9f1bf7bb5ee9d975b8d5291eb) completed successfully. That run confirms schematic parsing/netlist/PDF export, keyboard-board generation and the workflow's DRC command, unit tests, and regeneration of the 20-key resistor table. It does **not** certify the main PCB or the analog circuit.

## Confirmed progress

- TLC555 astable keyboard model uses RA=10kΩ and C=10nF.
- Twenty chromatic notes A3–E5 have E96 two-resistor networks; the software tests verify order, range, monotonic frequency and nominal model error below 0.2 cents.
- The native schematic draft exports an XML netlist and PDF in CI.
- The keyboard daughterboard generator creates a 151 × 96 mm, two-layer layout with 20 front copper pads, 40 rear-mounted through-hole resistors and a KEY_DISCH connector.
- The latest CI job reports success for its keyboard DRC command. Review the attached DRC report itself before treating the daughterboard as fabrication-ready; a successful command exit is not a substitute for reviewing violations and board connectivity.

## Main PCB audit — blocking

The checked-in `hardware/pocket_analog_synth.kicad_pcb` is not a routed implementation of the current design:

- It contains 48 footprints but **zero copper track segments, zero vias and zero copper zones**.
- It still has obsolete CD40106B and MN3102/MN3207-era placement/value choices, while the current design uses a TLC555 VCO and V3102D/V3207D.
- It does not contain the 40 current key resistors or the complete passive audio/power networks.
- It therefore cannot be used to manufacture the current design and is not a valid basis for a DRC sign-off.

The PCB must be replaced with a new main-board layout generated from the finalized, fully connected schematic/netlist. The existing file should remain clearly labelled obsolete until that replacement is complete.

## Electrical and production blockers

1. **Schematic completeness:** the current schematic is an interface/keyboard draft, not a fully captured component-level circuit. The exact drive/clipper feedback, all-pass stages, BBD input and reconstruction filters, V3102 timing/control network, wet/dry mix, master control, LM386 application circuit and decoupling must all be drawn and pin-checked.
2. **Effects behaviour:** the four-stage phaser described in the reference is fixed, not swept. The CHORUS control has no finalized bounded LFO-to-clock circuit. Do not advertise these as functioning swept effects until implemented and measured.
3. **Power:** add and verify reverse-polarity protection, battery switch wiring, battery-current budget, converter input/output decoupling and boost-noise containment. Verify the exact TPS61023 module pad order and mechanical footprint against the purchased module revision.
4. **Mechanical/electrical interface:** verify the actual battery holder, panel switch, five potentiometers, stylus connector and PJ-320A jack footprints and mounting clearances against the enclosure.
5. **Main-board layout:** place all current components, route every net, add a controlled analog ground return, isolate the boost switching loop and BBD clock from the VCO/high-impedance input, and run KiCad ERC/DRC with reviewed reports.
6. **Manufacturing package:** generate Gerbers, drill files, BOM with exact manufacturer part numbers, pick/place if applicable, assembly drawings and test-point map from the released board revision.
7. **Physical validation:** measure all 20 notes and calibrate to the required tolerance; test alkaline and NiMH battery behaviour, boost ripple, BBD feedthrough/clock range, headphone output into 32Ω and 64Ω dummy loads, transients, thermal behaviour and enclosure fit.

## Release decision

**HOLD — not approved for fabrication.** The latest CI success is limited to the checks listed above. No complete, routed main PCB, full analog netlist, reviewed main-board DRC report, Gerber package or physical prototype results are present. Do not order either board as a finished instrument until the release checklist is satisfied.
