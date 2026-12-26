# PCB status — 2×AA revision

## Target
- Enclosure approximately 155 × 96 × 35 mm.
- 20 exposed-copper keys A3–E5.
- Two AA cells in series.
- Regulated 5V boost rail; low-voltage MCP6004 op-amps replace TL074.
- LM386N-1 DIP-8 headphone amplifier and 3.5mm TRS output.
- Through-hole solderable ICs/passives wherever practical.

## Current state
The repository KiCad PCB remains an incomplete placement concept. It does not yet represent the revised 2×AA/5V circuit correctly: the existing board has old TL074 labels, a PP3 battery connector label, and no complete converter/power layout. It has no routed copper or completed schematic.

## Production gate — NOT CLEARED
Do not order this PCB or call it production-ready. Missing:
- Complete pin-by-pin KiCad schematic and verified netlist.
- Exact boost converter selection, layout and filter design.
- Final op-amp allocation and VREF implementation.
- BBD reference circuit, filters and clock modulation values.
- Calibrated 20-note pitch resistor values and tuning process.
- Complete headphone coupling/stability network and measured 32Ω performance.
- Routed copper, ground strategy, ERC/DRC reports and test points.
- Mechanical fit check with holder, jack, pots, switch and stylus.
- Prototype bench measurements, audio play test and battery-runtime test.

## Required release tests
1. ERC/DRC with zero errors and reviewed warnings.
2. Boost ripple and transient response at depleted AA voltage and max audio load.
3. All 20 notes measured within ±10 cents after calibration.
4. No audible converter whine, BBD clock bleed, oscillation or contact dropout.
5. Headphone output checked into 32Ω and 64Ω.
6. Battery runtime measured using alkaline and NiMH cells.
7. Enclosure and hand-solder assembly fit verified.

This is a documented engineering direction, not a manufacturing release.