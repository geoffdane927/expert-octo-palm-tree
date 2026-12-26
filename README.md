# Pocket Analog Synth

A low-cost monophonic analogue synth concept with a piano-layout conductive keyboard, BBD delay/chorus, analogue phaser, diode overdrive and headphone output.

## Repository layout
- [Design brief](docs/DESIGN.md)
- [First-pass netlist / wiring plan](hardware/NETLIST.md)
- [BOM](hardware/BOM.csv)
- [PCB status](hardware/PCB_STATUS.md)
- [KiCad PCB placement concept](hardware/pocket_analog_synth.kicad_pcb)
- [KiCad project settings](hardware/pocket_analog_synth.kicad_pro)

## Important
This is **not a production-ready PCB**. The board currently contains the outline and component/key-pad placement only; it has no routed copper, and there is no completed KiCad schematic yet. Do not upload it to PCBWay for fabrication. Finish the schematic, confirm exact BBD datasheets/parts, route all nets, and pass KiCad ERC/DRC first.

The under-$30 target refers to bare-board fabrication only. Components, assembly, shipping and taxes are additional. The single MN3207 provides short BBD delay/chorus rather than long echo.
