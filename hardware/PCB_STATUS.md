# PCB status — routed prototype, fabrication hold

## Generated board set

Both boards are generated from the current KiCad schematic/netlist by CI and are two-layer, 1.6mm FR-4 boards sized 151×92mm.

- Main board: 108 footprints, 783 routed track segments and 40 vias.
- Keyboard board: 64 footprints, 165 routed track segments and 20 vias. It carries 20 front-side exposed touch pads, 40 rear-side 0805 SMD precision resistors and four underside male headers.
- The battery input is a JST-PH 2-pin PCB header (BT1) for an Adafruit 4194 2×AA series holder (58.2×32×13.6mm). With the 16.54mm board gap and two 1.6mm PCBs, the nominal electronics-plus-holder stack is 33.34mm before holder standoffs, solder-tail clearance and enclosure walls; the 40mm case still needs a real fit check.\n- Main-board female sockets and keyboard-board underside headers are paired at J10–J13. J10 carries +5V_A, AGND, AMP_OUT and KEY_DISCH; J11–J13 are unconnected mechanical supports. E-tec BE1-004-S161-55 / BE1-002-S161-55 female sockets and Harwin M20-9990445 / M20-9990245 male headers provide a manufacturer-listed 16.54mm board gap.
- An automated KiCad check compares every connector pad position by reference and pin number; all four pairs pass.
- Both boards pass KiCad DRC with zero violations, zero unconnected pads and zero footprint errors. ERC reports zero schematic errors and zero warnings. The schematic includes a series SS14 reverse-polarity diode and a bounded 250kΩ BBD delay control.
- CI exports Gerber copper/mask/silkscreen/Fab layers and separate PTH/NPTH drill files.

## Mechanical / production hold

Do not order until:
1. The selected E-tec elevated sockets (16.13mm body) and Harwin male headers (2.54mm housing, 6.1mm mating pins) give a nominal 16.54mm board gap. Verify insertion depth and retention with physical samples.
2. A 3D assembly check must confirm that the rear keyboard resistors clear every main-board component with the 16.54mm stack and that the assembly fits the 155×96×40mm enclosure.
3. Battery holder, switch, panel pots, stylus connector and headphone jack are checked against the enclosure openings.
4. BOM quantities and all connector parts are checked against the selected suppliers.
5. A physical prototype is measured for all 20 notes, battery sag/runtime, boost ripple, LFO/LDR modulation, BBD clock range, audio noise, headphone output and turn-on/off transients.

DRC proves electrical connectivity and rule compliance for the modeled geometry. It does not validate analog performance, connector retention strength, 3D clearance or enclosure fit.
