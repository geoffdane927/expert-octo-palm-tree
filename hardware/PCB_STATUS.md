# PCB status — 2×AA revision

## Target
- Approximate enclosure: 155 × 96 × 35 mm.
- 20 exposed-copper keys, A3–E5.
- Two AA cells in series.
- Adafruit MiniBoost TPS61023 module, nominal 5.2 V output.
- MCP6004-I/P low-voltage op-amps, V3102D/V3207D BBD pair and LM386N-1 headphone stage.
- Five panel controls and 3.5 mm TRS headphone output.
- Through-hole solderable ICs/passives wherever practical.

## Current board state
The KiCad PCB remains a component-placement concept. It contains a 20-key layout and component footprints/labels for the revised low-voltage architecture, including a generic 1×4 boost-module connector. That connector's pin mapping and mechanical fit have not been validated against the selected Adafruit MiniBoost module. The PCB has no completed electrical connectivity or routed copper. It does not have a matching completed schematic.

## Production gate — NOT CLEARED
Do not order this PCB as a finished design. Missing:
- Complete pin-by-pin KiCad schematic and verified netlist.
- Confirmed module connector pad order, footprint, mechanical placement and power wiring.
- Complete oscillator/key selection circuit and calibrated resistor network.
- Final MCP6004 channel allocation, VREF implementation and filter values.
- V3102D/V3207D reference circuit, BBD filters and bounded clock modulation.
- Complete LM386N-1 headphone coupling/stability network and measured 32 Ω performance.
- Routed copper, reviewed ground/return strategy, test points and ERC/DRC reports.
- Complete production BOM with manufacturer part numbers and approved alternates.
- Fabrication outputs, assembly drawing and mechanical fit verification.
- Prototype bench measurements, audio play test and battery-runtime test.

## Required release tests
1. ERC/DRC with zero errors and all warnings reviewed.
2. Boost startup, ripple and transient response at depleted AA voltage and maximum audio load.
3. All 20 notes measured within ±10 cents after calibration.
4. No audible converter whine, BBD clock bleed, oscillation or contact dropout.
5. Headphone output checked into 32 Ω and 64 Ω dummy loads.
6. Battery runtime measured with alkaline and NiMH cells.
7. Enclosure, battery holder, controls, jack and stylus fit verified.
8. Prototype play test documented.

This is a documented engineering direction and development package, not a manufacturing release.