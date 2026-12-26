# Pocket Analog Synth

A compact, battery-powered monophonic analogue stylus synth inspired by the original 20-note Stylophone. Target enclosure/PCB envelope: approximately **155 × 96 mm** footprint (the original instrument's overall thickness was about 35 mm). The keyboard has 20 chromatic copper contact pads from A3 to E5, played with a wired metal stylus.

## Features
- 20-note A3–E5 chromatic keyboard (12 white-note pads, 8 upper-row black-note pads)
- Replaceable 9V PP3 battery; no boost converter
- 3.5 mm stereo headphone socket carrying mono audio on left and right
- LM386N-1 DIP-8 headphone output amplifier and master volume control
- Four analogue effects: delay, chorus, phaser and overdrive
- Through-hole DIP ICs, leaded resistors/capacitors, and 2.54 mm headers for hand assembly

## Repository layout
- [Design brief](docs/DESIGN.md)
- [First-pass netlist / wiring plan](hardware/NETLIST.md)
- [BOM](hardware/BOM.csv)
- [PCB status](hardware/PCB_STATUS.md)
- [KiCad PCB placement concept](hardware/pocket_analog_synth.kicad_pcb)
- [KiCad project settings](hardware/pocket_analog_synth.kicad_pro)

## Important
**This is still a placement concept, not a fabrication-ready PCB.** It has no routed copper and there is no completed schematic. The key pads are surface copper, while all soldered electronic components are intended to be through-hole. Do not upload the board to PCBWay yet. Complete the schematic, verify exact BBD parts and headphone amplifier stability, route all nets, and pass KiCad ERC/DRC first.

The under-$30 goal refers only to bare PCB fabrication, not parts, assembly, shipping or taxes. The MN3207 gives short BBD delay/chorus rather than long echo.