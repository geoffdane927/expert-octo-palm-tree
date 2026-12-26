# PCB status — HOLD / superseded placement concept

## Target
- 155 × 96 × 35mm approximate enclosure.
- 20 stylus touch pads A3–E5.
- Two AA cells.
- 5.2V nominal TPS61023 boost module.
- TLC555CP keyboard oscillator, MCP6004 audio stages, V3102D/V3207D BBD and LM386N-1 headphone stage.
- Five panel controls and 3.5mm TRS output.

## Existing board status

hardware/pocket_analog_synth.kicad_pcb is an earlier **placement-only concept** built around the now-superseded CD40106 idea. It has no routed electrical connections and no matching schematic. It does not implement the TLC555 timing node, 40-resistor key network, verified boost pinout, complete BBD application circuit, phaser, chorus or headphone stage. It is not safe to manufacture.

## Work completed in repository

- Revised architecture to TLC555 key-selectable astable oscillator.
- Added a pin-level reference circuit and 20-note precision resistor calculations.
- Added revised parts selection, build sequence and prototype test documentation.
- Added unit tests and GitHub Actions checks for the resistor generator.

## Required before a board can be released

1. Draw a complete native KiCad schematic with verified symbol pins and values.
2. Add all key pads and 40 resistor footprints; connect the probe to KEY_TIMING.
3. Add the full VREF, audio, phaser, BBD clock/filter, LM386, power and protection circuits.
4. Assign verified footprints, including the exact Adafruit module connector footprint/pad order.
5. Place battery holder, jack, pots, switch and stylus connector against a dimensioned enclosure.
6. Generate netlist from schematic and reconcile every pad/net.
7. Route both copper layers, review return currents, clearances, thermal reliefs and test points.
8. Run KiCad ERC/DRC; resolve every error and review all warnings.
9. Generate Gerbers, drill files, BOM and assembly drawings from the release revision.
10. Fabricate and bench-test a prototype before production.

**Release state: NOT APPROVED. Do not order the existing PCB.**
