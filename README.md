# Pocket Analog Synth

A battery-powered, monophonic analogue stylus synthesizer inspired by the original 20-note Stylophone. Target enclosure: approximately **155 × 96 × 35 mm**. Twenty chromatic copper touch pads span A3–E5 and are played with a wired conductive stylus.

## Intended features
- 20 chromatic notes, A3–E5
- Two AA cells in a replaceable holder
- Low-noise regulated 5V boost rail for the analogue circuit
- 3.5mm stereo headphone jack (mono duplicated to L/R)
- LM386N-1 DIP-8 headphone amplifier with master level control
- Delay, chorus, phaser and overdrive
- DIP ICs, axial resistors, radial capacitors, TO-92 transistors and through-hole connectors for hand assembly

## Design files
- [Design brief](docs/DESIGN.md)
- [Connection plan](hardware/NETLIST.md)
- [BOM](hardware/BOM.csv)
- [PCB status](hardware/PCB_STATUS.md)
- [KiCad PCB placement concept](hardware/pocket_analog_synth.kicad_pcb)
- [KiCad project](hardware/pocket_analog_synth.kicad_pro)

## Production warning
**Not production-ready. Do not order this PCB yet.** The KiCad file is a component-placement concept, not a routed board; there is no completed schematic, verified netlist, ERC/DRC report, or measured audio/battery test. The earlier TL074/9V implementation has been superseded by a proposed 5V architecture using MCP6004 low-voltage op-amps and a 2-AA boost converter. The PCB footprint/placement and circuit must still be brought into agreement.

The power converter must be filtered and physically separated from the high-impedance VCO and audio input to avoid switching whine. The 20-note resistor ladder must be calibrated. Headphone output must be tested with real 32-ohm and 64-ohm headphones, including clipping and output level. Production release requires a completed schematic, routed copper, KiCad ERC/DRC clean, BOM sourcing, prototype measurements and a mechanical fit check.

Bare PCB cost under $30 is a target only, not a verified quote.