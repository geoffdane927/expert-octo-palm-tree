# 2×AA / 5V connection plan (engineering proposal, not a production netlist)

## Power
- BT1: two AA cells in series, nominal 3.0V alkaline / 2.4V NiMH.
- SW1 in series with battery positive.
- U7: low-noise boost converter, input covering depleted two-cell voltage, regulated 5.0V output. Select the exact IC/module only after load-current and efficiency calculations. The 5V rail must not sag below 4V at the BBD/LM386 during headphone peaks.
- Add input/output bulk capacitors and high-frequency bypass per converter datasheet. Validate an LC/ferrite post-filter; avoid placing switching node under the VCO/audio area.
- U1 CD40106B, U2/U5 MCP6004-I/P, U3 MN3102 or V3102D, U4 MN3207 or V3207D, U6 LM386N-1 all use the specified 5V rail within their ratings.
- Create VREF≈2.5V using a low-noise divider and buffered reference. All single-supply audio stages bias around VREF. AGND remains the actual return, not VREF.
- 100nF at every IC supply pin pair; bulk 100uF near BBD and headphone amplifier.

## Oscillator and 20-key pitch ladder
- U1A CD40106B RC oscillator. Use C0G/NP0 timing capacitor and 1% resistors.
- Each key pad connects through the wired stylus to the selected pitch resistance. Add a defined idle bias and series protection.
- Keys A3, A#3, B3, C4, C#4, D4, D#4, E4, F4, F#4, G4, G#4, A4, A#4, B4, C5, C#5, D5, D#5, E5.
- Use a global tune trim and individual calibration provisions. Do not publish nominal resistor values as final until calibrated on assembled prototypes. Target ±10 cents after calibration.

## Effects
- DRIVE: MCP6004 gain stage followed by antiparallel 1N4148 soft/hard clipping network; limit current.
- PHASER: four all-pass sections with LFO sweep and wet/dry mix. Bias all audio nodes to VREF.
- BBD: U3 clock driver generates the two phases for U4. U4 runs from 5V (MN3207 operating range 4–10V). Use datasheet bias and VGG connection. Add input anti-alias/pre-emphasis and output reconstruction/de-emphasis filters.
- DELAY adjusts wet/feedback path; a fixed resistor limits feedback. CHORUS modulates clock frequency with bounded depth. Confirm clock remains within 10–200kHz MN3207 operating range.

## Headphones
- P5 MASTER feeds LM386N-1 input. Follow TI datasheet for bypass, gain and output stability components.
- Output coupling capacitor selected from 32Ω load and required bass cutoff; do not blindly reuse 220uF without calculation.
- Mono to TRS tip and ring through separate isolation resistors; sleeve AGND.
- Verify clipping, oscillation, noise, and safe maximum listening level with 32Ω and 64Ω headphones.

## Important
This file is a block-level connection plan, not a complete pin-by-pin netlist. The production schematic must be generated and checked against the exact selected device datasheets.