# 2×AA / boost / audio connection plan

**This is an architecture and connection checklist, not a pin-by-pin netlist.** The repository still needs a complete schematic and verified connectivity.

## Power
- BT1: two AA cells in series; nominal 3.0 V alkaline or 2.4 V NiMH.
- SW1: battery-positive disconnect.
- U7: Adafruit MiniBoost 5V / TPS61023, product 4654. Module pads are labelled VIN, GND, 5V and EN. Its output is approximately 5.2 V. Verify the physical pad order and module revision before connecting the generic 1×4 PCB header.
- Check the boost module's loaded output and ripple with two AA cells, including depleted cells. Do not assume its advertised 1 A rating is available from a 2×AA pack.
- Use local decoupling at every IC and bulk capacitance near the BBD and headphone stage. Validate any post-filter experimentally and keep switching current loops away from sensitive audio nodes.
- U1 CD40106BE, U2/U5 MCP6004-I/P, U3 V3102D, U4 V3207D and U6 LM386N-1 are intended for the boosted rail. Check all device limits at the actual module output.
- Generate a buffered VREF near half the rail (about 2.6 V at 5.2 V). VREF biases single-supply audio signals; it is not AGND.

## Oscillator and keyboard
- U1A CD40106BE is the proposed RC oscillator element. The exact feedback and key-selection topology must be drawn and pin-checked before layout.
- The 20 chromatic key targets are A3, A#3, B3, C4, C#4, D4, D#4, E4, F4, F#4, G4, G#4, A4, A#4, B4, C5, C#5, D5, D#5 and E5.
- hardware/pitch_targets.csv is a 2.2RC first-pass calculation only. Calibrate the actual oscillator with a frequency counter/audio analyser; target ±10 cents after global and per-note adjustment.
- Define the stylus idle state, input impedance, protection and key-contact topology in the schematic.

## Effects
- DRIVE: op-amp gain followed by antiparallel 1N4148 clipping diodes and current limiting.
- PHASER: four all-pass stages with bounded LFO sweep and wet/dry mix; bias signal nodes around VREF.
- BBD: V3102D generates the two-phase clock for V3207D. Follow the Coolaudio V3207D/V3102D application circuit and verify clock pin assignments. Keep clock within the V3207D 10–200 kHz range. Include input anti-alias/pre-emphasis and output reconstruction/de-emphasis filters.
- DELAY: wet/feedback control with a fixed resistor limiting maximum feedback.
- CHORUS: bounded clock modulation; verify that the clock remains in range at all control extremes.

## Headphones
- P5 MASTER feeds the LM386N-1 through the final input coupling/bias network.
- Follow the TI LM386 datasheet for bypass, gain and output stability components.
- Calculate output coupling capacitance for the selected low-frequency cutoff and headphone load.
- Duplicate mono to TRS tip and ring through separate isolation resistors; sleeve is AGND.
- Verify DC offset, clipping, oscillation, noise and safe maximum level into 32 Ω and 64 Ω dummy loads.

## Required before PCB release
Create the full pin-by-pin schematic, annotate all passives and values, assign verified footprints, generate a netlist, and reconcile every net with the PCB. Do not treat this connection plan as manufacturing data.