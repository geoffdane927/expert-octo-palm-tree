# Main PCB audit — generated routed prototype

The current CI-generated `hardware/pocket_analog_synth.kicad_pcb` is a new netlist-driven layout, not the obsolete placement-only file previously audited on the main branch.

## Current structural result

| Check | Result |
|---|---:|
| Board size | 151 × 92 mm |
| Copper layers | 2 |
| Footprints | 108 |
| Routed track segments | 837 |
| Vias | 34 |
| Copper zones | 1 (B.Cu AGND plane) |
| KiCad DRC violations | 0 |
| Unconnected pads | 0 |
| Footprint errors | 0 |

The board contains the current TLC555 VCO and LFO, MCP6004 stages, V3102/V3207 BBD with local bias/supply capacitors, LM386 output, MCP1640 boost circuit, SS14 reverse-polarity protection, controls and four female board-link sockets. FreeRouting routes the exported schematic nets; KiCad DRC checks the imported result.

## Interpretation

This is a routed, DRC-clean prototype layout. It is not yet production-approved: the board now has a filled bottom-layer AGND plane, the selected E-tec S161 elevated sockets using the Harwin-listed 16.54mm mated stack and 2.54mm Harwin male headers still need cross-brand sample and 3D clearance verification, and no 3D enclosure clearance or physical analog test has been completed. A zero-violation DRC report does not certify analog noise, audio quality, battery runtime or mechanical fit.
