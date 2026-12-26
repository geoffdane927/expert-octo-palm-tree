# PCB status — HOLD / redesign required

## New design direction
The obsolete placement-only board is not used as the basis for manufacturing. The current schematic-led design is in `hardware/pocket_analog_synth.kicad_sch` and includes named nets for U1–U7, the 20 individual exposed touch pads, and the 40 keyboard resistor components.

The keyboard is being split into a two-layer daughterboard: 20 front-side copper pads, 40 rear-side precision through-hole resistors, a shared KEY_DISCH bus and one KEY_DISCH output connector. The board generator is `tools/build_keyboard_pcb.py`; it consumes the KiCad XML netlist and the 20-key resistor table. Its output is `hardware/keyboard_frontend.kicad_pcb`.

## Required board layout
- Board target: approximately 151 × 92 mm, two-layer FR-4.
- Keyboard: 20 exposed copper touch pads on the top/front side; each pad routes to its dedicated two-resistor network and then to KEY_DISCH.
- Keep U1 TLC555 and its 10nF timing capacitor, R_A and key network physically close; keep KEY_TIMING short and isolated from boost switching nodes.
- Place the TPS61023 module at the far power edge. Keep its input/output capacitor loops short and keep boost switch-current return away from AGND/VREF and BBD input.
- Put U2/U3 audio op-amps and their local decoupling in the quiet analog zone.
- Place U4/U5 clock/BBD together; keep CP1/CP2 traces short and separated from the high-impedance input and VREF.
- Place U6/3.5mm jack at the audio edge; keep LM386 output and headphone return away from the VCO and BBD input.
- Use through-hole DIN0207 resistors and DIP packages as currently selected. Verify the exact Adafruit module pad spacing/order and the chosen headphone jack footprint before routing.
- Use a continuous AGND return plane with a single controlled connection to the boost power return; no arbitrary split-plane cuts under signals.

## Release gate
The current `hardware/pocket_analog_synth.kicad_pcb` remains the old placement-only concept and is **obsolete**. Do not order it. A new board must be generated from the current schematic, fully routed, and pass KiCad DRC with zero unconnected items and no clearance/short/open errors. Gerbers, drill files, BOM/position exports and mechanical fit check are still outstanding.

The schematic itself is being validated with KiCad CLI in GitHub Actions. A successful schematic parse/netlist export is not a PCB DRC pass and does not validate the analog circuit or a physical prototype.
