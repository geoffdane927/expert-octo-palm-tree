# Pocket Analog Synth

A battery-powered, monophonic analogue stylus synthesizer inspired by the original 20-note Stylophone. Target enclosure: **155 × 96 × 35 mm**. Twenty chromatic copper touch pads span A3–E5 and are played with a wired conductive stylus.

## Intended product
- 20 chromatic notes, A3–E5
- Two replaceable AA cells (alkaline or NiMH)
- Adafruit MiniBoost TPS61023 module, nominal 5.2V output
- 3.5mm stereo headphone jack (mono duplicated to L/R)
- LM386N-1 headphone amplifier and master level control
- Delay, chorus, phaser and overdrive
- Through-hole parts and hand-solderable connectors wherever practical

## Project files
- [Design brief](docs/DESIGN.md)
- [Parts selection and power integration](hardware/PARTS_SELECTION.md)
- [Connection plan](hardware/NETLIST.md)
- [BOM](hardware/BOM.csv)
- [Pitch target table](hardware/pitch_targets.csv)
- [Pitch table generator](tools/pitch_table.py)
- [Assembly guide](docs/ASSEMBLY.md)
- [Prototype test plan](docs/TEST_PLAN.md)
- [Manufacturing release checklist](docs/RELEASE_CHECKLIST.md)
- [PCB status](hardware/PCB_STATUS.md)
- [Current KiCad PCB placement concept](hardware/pocket_analog_synth.kicad_pcb)
- [KiCad project](hardware/pocket_analog_synth.kicad_pro)

## Important status

<mark>Engineering package in progress — NOT production-ready.</mark>

The current KiCad PCB is still a component-placement concept. It is not a routed circuit board, and this repository still lacks a completed pin-by-pin schematic, verified netlist, ERC/DRC report and measured prototype results. The new parts guide, assembly procedure, test plan, release checklist and pitch-calculation utility make the intended design more explicit, but they do not turn the existing PCB into a manufacturing release.

The selected Adafruit MiniBoost module produces a nominal 5.2V rail, not exactly 5.0V. The exact connector pad order and physical fit must be checked against the module revision. The 20-note pitch CSV is a first-pass mathematical estimate only; the CD40106 oscillator must be calibrated on hardware. MCP6004 channel allocation, BBD filters/clock, headphone stability and the complete power budget still require a verified schematic and prototype.

**Do not order the existing PCB as a finished product.** Bare PCB cost below $30 remains an unverified target.
