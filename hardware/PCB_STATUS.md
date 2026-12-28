# PCB status — routed prototype, fabrication hold

## Generated board set

Both boards are generated from the current KiCad schematic/netlist by CI. They are two-layer, 1.6mm FR-4 boards sized 151×92mm.

- Main board: 108 footprints; autorouted and DRC-checked.
- Keyboard board: 64 footprints; 20 front-side exposed touch pads, 40 rear-side 0805 precision resistors and four underside male headers; autorouted and DRC-checked.
- The main-board female sockets and keyboard-board underside headers are paired at J10–J13 on the main board mate with J14–J17 on the keyboard board. J10/J14 carry +5V_A, AGND, AMP_OUT and KEY_DISCH; J11–J13/J15–J17 are unconnected mechanical supports.
- Female sockets: E-tec BE1-004-S161-55 (1×4) and BE1-002-S161-55 (1×2). The S161 style has a 16.13mm dimension A and 2.30mm dimension B; E-tec specifies compatibility with 0.64mm square pins. Male headers: Harwin M20-9990445 and M20-9990245, with 6.1mm mating pins and 2.54mm housing.
- Harwin lists a 16.54mm mated stacking height for the M20 family. The E-tec and Harwin parts are cross-brand, so insertion depth, retention and the actual board gap still require a physical sample test. The previous 13.59mm stack calculation was not valid and has been replaced.
- The battery input is a JST-PH 2-pin PCB header (BT1) for an Adafruit 4194 2×AA series holder (58.2×32×13.6mm). Using the 16.54mm mated stack, two 1.6mm PCBs and the holder gives a raw 33.34mm height budget. The enclosure target is now 155×96×42mm, leaving 5.66mm including a 3mm nominal holder standoff, before insulation and enclosure walls.
- An automated KiCad check compares every connector pad position by reference and pin number. It also checks the component-envelope clearance and the nominal 42mm enclosure stack; these are still estimates until real supplier samples and the physical holder are tested.
- CI exports Gerber copper/mask/silkscreen/Fab layers and separate PTH/NPTH drill files.

## Mechanical / production hold

Do not order production quantities until:
1. E-tec BE1 S161 sockets and Harwin M20 headers are physically mated and the measured stack height is confirmed.
2. Run a full 3D assembly check for rear keyboard resistor clearance and verify the 155×96×42mm enclosure.
3. The battery holder, switch, panel pots, stylus connector and headphone jack are checked against enclosure openings and internal obstructions.
4. Battery-holder insulation and solder-tail clearance are verified so the holder cannot contact exposed joints.
5. A physical prototype is measured for all 20 notes, battery sag/runtime, boost ripple, LFO/LDR modulation, BBD clock range, audio noise, headphone output and turn-on/off transients.

DRC proves electrical connectivity and rule compliance for the modeled geometry. It does not validate analog performance, connector retention strength, actual mated stack height or enclosure fit.
